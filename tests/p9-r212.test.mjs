// Run with Node 22.16+ using --experimental-strip-types --test; no new dependencies.
import assert from 'node:assert/strict';
import { test } from 'node:test';
import { spawnSync } from 'node:child_process';
import { mkdtempSync, mkdirSync, writeFileSync, existsSync, readFileSync, rmSync, symlinkSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { waitFor } from '../skills/systematic-debugging/condition-based-waiting-example.ts';

const options = { timeoutMs: 1000, intervalMs: 5 };
test('wait: fresh state and false/zero/null are legitimate results', async () => {
  let count = 0;
  assert.equal(await waitFor(() => ++count === 2 ? 'ready' : undefined, options), 'ready');
  for (const value of [false, 0, null, '']) assert.equal(await waitFor(() => value, options), value);
});
test('wait: result observed after deadline is rejected', async () => {
  await assert.rejects(waitFor(() => {
    const end = performance.now() + 20;
    while (performance.now() < end) { /* synthetic synchronous work */ }
    return 'late';
  }, { timeoutMs: 5, intervalMs: 1 }), /timeout/);
});
test('wait: abort during sleep promptly clears timer', async () => {
  const controller = new AbortController();
  const pending = waitFor(() => undefined, { timeoutMs: 5000, intervalMs: 500, signal: controller.signal });
  controller.abort();
  const result = await Promise.race([
    pending.then(() => 'resolved', e => e.message),
    new Promise(resolve => setTimeout(() => resolve('not promptly cancelled'), 150)),
  ]);
  assert.equal(result, 'Wait cancelled');
});
test('wait: cancel in read, pre-abort, timeout, bad bounds, read error', async () => {
  const controller = new AbortController();
  await assert.rejects(waitFor(() => { controller.abort(); return 'ready'; }, { ...options, signal: controller.signal }), /cancelled/);
  await assert.rejects(waitFor(() => assert.fail('must not read'), { ...options, signal: controller.signal }), /cancelled/);
  await assert.rejects(waitFor(() => undefined, { timeoutMs: 10, intervalMs: 2 }), /timeout/);
  for (const bounds of [{ ...options, timeoutMs: 0 }, { ...options, intervalMs: Infinity }]) {
    await assert.rejects(waitFor(() => 'ready', bounds), RangeError);
  }
  await assert.rejects(waitFor(() => { throw new Error('read failure'); }, options), /read failure/);
});

const helper = fileURLToPath(new URL('../skills/systematic-debugging/find-polluter.sh', import.meta.url));
function fixture(t) {
  const root = mkdtempSync(join(tmpdir(), 'polluter-fixture-'));
  t.after(() => rmSync(root, { recursive: true, force: true }));
  const put = (name, value) => writeFileSync(join(root, name), value);
  put('package.json', JSON.stringify({ scripts: { test: 'node other.cjs', pretest: 'node other.cjs' } }));
  put('other.cjs', "require('node:fs').writeFileSync('unexpected', 'other');");
  const run = (target, ...files) => {
    const r = spawnSync('bash', [helper, '--fixture', root, target, ...files], { encoding: 'utf8', timeout: 10000 });
    assert.ifError(r.error);
    return r;
  };
  return { root, put, run };
}
test('polluter: explicit file only, no npm lifecycle or unrelated test', t => {
  const { root, put, run } = fixture(t);
  put('clean.cjs', 'process.exit(0);');
  assert.equal(run('unexpected', 'clean.cjs').status, 0);
  assert.equal(existsSync(join(root, 'unexpected')), false);
});
test('polluter: successful creator preserved and identified after clean test', t => {
  const { root, put, run } = fixture(t);
  put('package.json', JSON.stringify({ scripts: { test: 'node creator.cjs' } }));
  put('clean.cjs', 'process.exit(0);');
  put('creator.cjs', "require('node:fs').writeFileSync('target', 'evidence');");
  const r = run('target', 'clean.cjs', 'creator.cjs');
  assert.equal(r.status, 1);
  assert.match(r.stdout, /after test 2/);
  assert.equal(readFileSync(join(root, 'target'), 'utf8'), 'evidence');
  assert.equal(run('target', 'clean.cjs').status, 2);
});
test('polluter: failed creator is inconclusive; preserve evidence; no later tests', t => {
  const { root, put, run } = fixture(t);
  put('package.json', JSON.stringify({ scripts: { test: 'node failed.cjs' } }));
  put('failed.cjs', "require('node:fs').writeFileSync('target', 'evidence'); process.exit(4);");
  put('later.cjs', "require('node:fs').writeFileSync('later', 'bad');");
  const r = run('target', 'failed.cjs', 'later.cjs');
  assert.equal(r.status, 2);
  assert.match(r.stdout, /inconclusive/);
  assert.equal(readFileSync(join(root, 'target'), 'utf8'), 'evidence');
  assert.equal(existsSync(join(root, 'later')), false);
});
test('polluter: reject failed clean test, traversal, duplicate, symlink and repository fixture', t => {
  const { root, put, run } = fixture(t);
  put('package.json', JSON.stringify({ scripts: { test: 'node failed.cjs' } }));
  put('failed.cjs', 'process.exit(4);');
  put('clean.cjs', 'process.exit(0);');
  assert.equal(run('target', 'failed.cjs').status, 2);
  assert.equal(run('../outside', 'clean.cjs').status, 2);
  assert.equal(run('target', 'clean.cjs', 'clean.cjs').status, 2);
  symlinkSync(join(root, 'clean.cjs'), join(root, 'link.cjs'));
  assert.equal(run('target', 'link.cjs').status, 2);
  mkdirSync(join(root, '.git'));
  assert.equal(run('target', 'clean.cjs').status, 2);
});
