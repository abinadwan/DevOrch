"""Targeted CI checks; write only to a new runner scratch directory."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tarfile
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
PY = [sys.executable, '-B']


def require(ok, message):
    if not ok:
        raise ValueError(message)


def run(*args, cwd=ROOT):
    subprocess.run(args, cwd=cwd, check=True)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--candidate', required=True)
    p.add_argument('--source', required=True)
    p.add_argument('--output', type=Path, required=True)
    a = p.parse_args()
    import yaml
    require(f'PyYAML=={yaml.__version__}' == (ROOT / 'packaging/requirements.txt').read_text().strip(),
            'build parser does not match the pinned requirement')
    head = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip()
    require(head == a.candidate, 'wrong execution candidate')
    run('git', 'diff', '--exit-code', a.source, head, '--', 'skills', 'plugin.json')
    out = a.output.resolve()
    require(not out.is_relative_to(ROOT), 'output must be outside the checkout')
    out.mkdir(exist_ok=False)
    run(*PY, 'packaging/build_candidate.py', '--output', str(out / 'zip'))
    run(*PY, 'packaging/build_dsh.py', '--source', a.source, '--output', str(out / 'tgz'))
    version = json.loads((ROOT / 'plugin.json').read_bytes())['version']
    ids = set(json.loads((ROOT / 'packaging/skill-registry.json').read_bytes())['skills'])
    zip_path = out / 'zip' / f'devorch-{version}.zip'
    zip_evidence = json.loads((out / 'zip/candidate-evidence.json').read_bytes())
    require(zip_evidence['candidate'] == head and zip_evidence['sha256'] == digest(zip_path.read_bytes()), 'ZIP evidence mismatch')
    with ZipFile(zip_path) as z:
        names = z.namelist()
        require(not any(n in ('package.json', 'cordis.patch.yml') or n.startswith('dsh/') for n in names), 'DSH files in OpenAI ZIP')
        require(len(ids) == 26 and {n.split('/')[1] for n in names if re.fullmatch(r'skills/[^/]+/SKILL\.md', n)} == ids, 'ZIP skill IDs')
    inventory = out / 'tgz/inventory.json'
    record = json.loads(inventory.read_bytes())
    require(record['sourceCommit'] == a.source and record['version'] == version, 'TGZ provenance mismatch')
    tgz = out / 'tgz' / record['archive']
    run(*PY, 'packaging/verify_dsh.py', str(tgz), str(inventory), '--source', a.source)
    with tarfile.open(tgz) as tar:
        names = tar.getnames()
        require({n.split('/')[2] for n in names if re.fullmatch(r'package/skills/[^/]+/SKILL\.md', n)} == ids, 'TGZ skill IDs')
        if sys.platform.startswith('linux'):
            # The independent verifier has already rejected unsafe archive members.
            # Avoid extraction APIs altogether: copy the verified regular entries.
            fixture = out / 'fixture'
            for member in tar.getmembers():
                target = fixture / member.name
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(tar.extractfile(member).read())
            root = fixture / 'package'
            subject = root / 'skills/triage/SKILL.md'
            outside = out / 'outside.md'
            outside.write_bytes(subject.read_bytes())
            # The unchanged bytes make link containment the differentiating variable.
            run('node', '--input-type=module', '-e', '''
import { lstatSync, realpathSync, renameSync, symlinkSync } from 'node:fs';
import { pathToFileURL } from 'node:url';
const [adapter, subject, outside] = process.argv.slice(1);
const { resolveProviderConfig } = await import(pathToFileURL(adapter));
resolveProviderConfig();
renameSync(subject, outside + '.original');
symlinkSync(outside, subject);
if (!lstatSync(subject).isSymbolicLink() || realpathSync(subject) !== realpathSync(outside)) throw Error('Wrong symlink fixture');
try { resolveProviderConfig(); } catch (error) {
  if (!/link not allowed|non-canonical or escaping path/.test(error.message)) throw error;
  console.log('Linux external symlink rejected by adapter');
  process.exit(0);
}
throw Error('Adapter accepted external symlink');
''', str(root / 'dsh/adapter.mjs'), str(subject), str(outside), cwd=out)
    print(json.dumps({'candidate': head, 'skillSource': a.source, 'platform': os.name,
                      'zipSha256': zip_evidence['sha256'], 'zipFiles': zip_evidence['files'],
                      'tgzSha256': record['archiveSha256'], 'tgzFiles': len(record['entries']),
                      'skills': len(ids)}, sort_keys=True), flush=True)


if __name__ == '__main__':
    main()
