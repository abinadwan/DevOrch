'use strict';
const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { readPreview } = require('../skills/brainstorming/scripts/server.cjs');

function check(html, accepted) {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'p9-preview-'));
  try {
    fs.writeFileSync(path.join(dir, 'preview.html'), html, {mode: 0o600});
    if (accepted) assert.equal(readPreview(dir), html);
    else assert.throws(() => readPreview(dir), /unsafe preview markup/);
  } finally { fs.rmSync(dir, {recursive: true, force: true}); }
}
const allowed = [
  '<h1>معاينة &amp; design</h1>',
  '<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><style>.card { color: red; }</style></head><body><main class="card"><h2>Design</h2><a>Mock link</a><button type="button">Choose</button><input type="radio" name="choice" checked><img src="data:image/png;base64,iVBORw0KGgo=" alt="Sample"></main></body></html>',
  '<div style="display:grid" data-choice="a" aria-label="Choice"><details open><summary>Details</summary><p>Text &lt; example</p></details></div>',
];
const denied = [
  '<a href="https://example.invalid/">External</a>',
  '<A HREF="//example.invalid/">Mixed case</A>',
  '<a href="&#x68;ttps://example.invalid/">Encoded</a>',
  '<a href="/local">Relative</a>',
  '<a href="#fragment">Fragment</a>',
  '<a target="_blank">Popup</a>',
  '<area href="https://example.invalid/">',
  '<meta http-equiv="refresh" content="0;url=https://example.invalid/">',
  '<base href="https://example.invalid/">',
  '<iframe src="https://example.invalid/"></iframe>',
  '<svg><a href="https://example.invalid/">Link</a></svg>',
  '<math><mtext><a href="https://example.invalid/">Link</a></mtext></math>',
  '<form action="https://example.invalid/"><button>Send</button></form>',
  '<button formaction="https://example.invalid/">Send</button>',
  '<img src="https://example.invalid/">',
  '<img srcset="https://example.invalid/ 1x">',
  '<img src="data:image/svg+xml;base64,PHN2Zz4=">',
  '<div onclick="location.href=1">Click</div>',
  '<script>location.href="https://example.invalid/"</script>',
  '<style></style><a href="https://example.invalid/">Link</a>',
  '<style><!--</style><a href="https://example.invalid/">Link</a>',
  '<!-- comment --><a href="https://example.invalid/">Link</a>',
  '<div title="broken><a href=\'https://example.invalid/\'>Link</a></div>',
  '<input type="file">',
  '<a href=https://example.invalid/>Link</a>',
  '<div\u0000>Malformed</div>',
  '<div class="a" class="b">Duplicate</div>',
  '<div><span>Unbalanced</div>',
];
for (const [i, html] of allowed.entries()) test(`static fixture ${i + 1} preserved`, () => check(html, true));
for (const [i, html] of denied.entries()) test(`unsafe fixture ${i + 1} rejected`, () => check(html, false));
