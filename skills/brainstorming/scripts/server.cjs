'use strict';
// Local-only preview for explicitly reviewed HTML. No browser launch, tracking,
// file writes, arbitrary file routes, external requests or process signaling.
const fs = require('node:fs');
const path = require('node:path');
const http = require('node:http');
const crypto = require('node:crypto');

const LIMIT = 2 * 1024 * 1024;
const CSP = "default-src 'none'; style-src 'unsafe-inline'; img-src data:; base-uri 'none'; form-action 'none'; frame-src 'none'; frame-ancestors 'none'; script-src 'none'; connect-src 'none'; object-src 'none'";
function requireCondition(ok, message) { if (!ok) throw new Error(message); }
// Deliberately narrow static HTML grammar, not an arbitrary HTML sanitizer.
// Refuse unknown syntax rather than attempting to remove dangerous fragments.
const STATIC_TAGS = new Set('html head body title style meta main header footer nav section article aside div span p h1 h2 h3 h4 h5 h6 ul ol li dl dt dd table caption colgroup col thead tbody tfoot tr th td figure figcaption blockquote pre code strong em b i u s small mark sub sup br hr wbr a img button input label select option optgroup textarea details summary progress meter fieldset legend'.split(' '));
const VOID_TAGS = new Set('meta col br hr wbr img input'.split(' '));
const RAW_TAGS = new Set('style title textarea'.split(' '));
const GLOBAL_ATTRIBUTES = new Set('class id style title lang dir role hidden tabindex'.split(' '));
const TAG_ATTRIBUTES = {
  meta: 'charset', img: 'src alt width height', button: 'type disabled name value',
  input: 'type name value checked disabled readonly placeholder min max step size maxlength minlength',
  label: 'for', select: 'name disabled multiple size', option: 'value selected disabled',
  optgroup: 'label disabled', textarea: 'name rows cols placeholder disabled readonly maxlength minlength',
  details: 'open', progress: 'value max', meter: 'value min max low high optimum',
  fieldset: 'disabled', th: 'colspan rowspan scope', td: 'colspan rowspan', col: 'span',
  ol: 'start reversed', li: 'value'
};
const BOOLEAN_ATTRIBUTES = new Set('hidden disabled checked readonly multiple selected open reversed'.split(' '));
const INPUT_TYPES = new Set('text search email tel url password number range checkbox radio color date time datetime-local month week button reset hidden'.split(' '));
function validateStaticPreview(html) {
  const safe = ok => requireCondition(ok, 'unsafe preview markup');
  safe(!/[\x00-\x08\x0b\x0e-\x1f\x7f]/.test(html));
  const stack = [];
  const ws = /[ \t\n\r\f]*/y;
  const open = /<([a-z][a-z0-9]*)/iy;
  const close = /<\/([a-z][a-z0-9]*)[ \t\n\r\f]*>/iy;
  const attr = /([a-z][a-z0-9_-]*)(?:[ \t\n\r\f]*=[ \t\n\r\f]*(?:"([^"<]*)"|'([^'<]*)'))?/iy;
  const doctype = /^[ \t\n\r\f]*<!doctype[ \t\n\r\f]+html[ \t\n\r\f]*>/i.exec(html);
  let i = doctype ? doctype[0].length : 0;
  while (i < html.length) {
    const next = html.indexOf('<', i);
    if (next === -1) break;
    i = next;
    close.lastIndex = i;
    const end = close.exec(html);
    if (end) {
      safe(stack.pop() === end[1].toLowerCase());
      i = close.lastIndex;
      continue;
    }
    safe(!RAW_TAGS.has(stack[stack.length - 1]));
    open.lastIndex = i;
    const start = open.exec(html);
    safe(start);
    const tag = start[1].toLowerCase();
    safe(STATIC_TAGS.has(tag));
    i = open.lastIndex;
    const seen = new Set();
    for (;;) {
      ws.lastIndex = i;
      ws.exec(html);
      const separated = ws.lastIndex > i;
      i = ws.lastIndex;
      if (html[i] === '>') { i++; break; }
      if (html.startsWith('/>', i)) { safe(VOID_TAGS.has(tag)); i += 2; break; }
      safe(separated);
      attr.lastIndex = i;
      const match = attr.exec(html);
      safe(match);
      const name = match[1].toLowerCase();
      const value = match[2] ?? match[3];
      safe(!seen.has(name));
      seen.add(name);
      safe(GLOBAL_ATTRIBUTES.has(name) || /^(?:aria|data)-[a-z0-9_-]+$/.test(name) ||
        (TAG_ATTRIBUTES[tag] || '').split(' ').includes(name));
      safe(value !== undefined || BOOLEAN_ATTRIBUTES.has(name));
      if (name === 'src') safe(/^data:image\/(?:png|jpeg|gif|webp);base64,[A-Za-z0-9+/]+={0,2}$/.test(value));
      if (name === 'charset') safe(value.toLowerCase() === 'utf-8');
      if (name === 'type' && tag === 'input') safe(INPUT_TYPES.has(value.toLowerCase()));
      if (name === 'type' && tag === 'button') safe(value.toLowerCase() === 'button');
      i = attr.lastIndex;
    }
    if (tag === 'meta') safe(seen.size === 1 && seen.has('charset'));
    if (tag === 'img') safe(seen.has('src'));
    if (!VOID_TAGS.has(tag)) { safe(stack.length < 256); stack.push(tag); }
  }
  safe(stack.length === 0);
  return html;
}
function privateDirectory(dir) {
  requireCondition(typeof process.getuid === 'function' && fs.constants.O_NOFOLLOW, 'private POSIX filesystem required');
  requireCondition(path.isAbsolute(dir) && fs.realpathSync(dir) === dir, 'canonical directory required');
  const st = fs.lstatSync(dir);
  requireCondition(st.isDirectory() && st.uid === process.getuid() && !(st.mode & 0o077), 'private owned directory required');
  requireCondition(!dir.split(path.sep).includes('.git'), 'Git metadata excluded');
  return dir;
}
function readPreview(dir) {
  privateDirectory(dir);
  const filename = path.join(dir, 'preview.html');
  const fd = fs.openSync(filename, fs.constants.O_RDONLY | fs.constants.O_NOFOLLOW | fs.constants.O_NONBLOCK);
  try {
    const st = fs.fstatSync(fd);
    requireCondition(st.isFile() && st.nlink === 1 && st.uid === process.getuid()
      && !(st.mode & 0o077) && st.size <= LIMIT, 'unsafe preview file');
    const bytes = Buffer.alloc(LIMIT + 1);
    let n = 0;
    while (n < bytes.length) {
      const count = fs.readSync(fd, bytes, n, bytes.length - n, null);
      if (!count) break;
      n += count;
    }
    requireCondition(n <= LIMIT, 'preview too large');
    return validateStaticPreview(bytes.subarray(0, n).toString('utf8'));
  } finally { fs.closeSync(fd); }
}
function escapeHtml(s) {
  return s.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
}
function localLogo() {
  const bytes = fs.readFileSync(path.join(__dirname, '../../../assets/avatar.png'));
  requireCondition(bytes.length <= 5 * 1024 * 1024 &&
    bytes.subarray(0, 8).equals(Buffer.from([137,80,78,71,13,10,26,10])), 'invalid bundled logo');
  return 'data:image/png;base64,' + bytes.toString('base64');
}
function start(dir) {
  privateDirectory(dir);
  const template = fs.readFileSync(path.join(__dirname, 'frame-template.html'), 'utf8');
  const logo = localLogo();
  const token = crypto.randomBytes(32).toString('hex');
  let port;
  const route = '/' + token + '/';
  const server = http.createServer({maxHeaderSize: 8192}, (req, res) => {
    const headers = {
      'Cache-Control': 'no-store', 'Referrer-Policy': 'no-referrer',
      'X-Content-Type-Options': 'nosniff', 'X-Frame-Options': 'DENY',
      'Content-Security-Policy': CSP, 'Content-Type': 'text/html; charset=utf-8'
    };
    function reply(status, body) {
      res.writeHead(status, headers);
      res.end(req.method === 'HEAD' ? undefined : body);
    }
    if (req.socket.remoteAddress !== '127.0.0.1' ||
        req.headers.host !== '127.0.0.1:' + port ||
        !['GET', 'HEAD'].includes(req.method) || req.url !== route) {
      return reply(403, 'Not authorized');
    }
    try {
      const fragment = readPreview(dir);
      // The strict grammar rejects navigation markup before srcdoc is constructed.
      // Sandbox and CSP remain independent defense-in-depth; browser acceptance is separate.
      const content = '<meta http-equiv="Content-Security-Policy" content="' +
        escapeHtml(CSP.replace("frame-ancestors 'none'; ", "")) +
        '">' + fragment;
      const iframe = '<iframe sandbox="" referrerpolicy="no-referrer" title="Design preview" srcdoc="' +
        escapeHtml(content) + '"></iframe>';
      reply(200, template.replace('<!-- BRANDING -->', () => '<div class="brand"><img alt="" src="' + logo + '"> Design preview</div>')
        .replace('<!-- CONTENT -->', () => iframe));
    } catch {
      reply(400, 'Preview unavailable or unsafe');
    }
  });
  server.requestTimeout = 5000;
  server.headersTimeout = 5000;
  server.keepAliveTimeout = 1000;
  server.maxConnections = 16;
  server.listen(0, '127.0.0.1', () => {
    port = server.address().port;
    process.stdout.write(JSON.stringify({url: 'http://127.0.0.1:' + port + route}) + '\n');
  });
  const expiry = setTimeout(() => server.close(), 30 * 60 * 1000);
  expiry.unref();
  server.on('close', () => clearTimeout(expiry));
  return server;
}
if (require.main === module) {
  try {
    requireCondition(process.argv.length === 4 && process.argv[2] === '--directory', 'usage: server.cjs --directory CANONICAL_PRIVATE_DIRECTORY');
    const server = start(process.argv[3]);
    process.once('SIGINT', () => server.close());
    process.once('SIGTERM', () => server.close());
  } catch (e) {
    console.error('Preview refused:', e.message);
    process.exitCode = 2;
  }
}
module.exports = { start, readPreview };
