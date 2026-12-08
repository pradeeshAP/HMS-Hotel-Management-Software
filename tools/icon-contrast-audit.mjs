// tools/icon-contrast-audit.mjs – finds icons and button text that melt into their background (headless Chrome, Node 22+, no packages).
// Reads computed colours, so icons inside closed pop-ups are checked as well. Results are grouped by where they sit.
// usage: serve the project (python -m http.server 5501), then
//   node tools/icon-contrast-audit.mjs http://127.0.0.1:5501 8 > docs/checks/icon-contrast.json
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const [base, conc = '8', W = '1440', H = '900'] = process.argv.slice(2);
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SKIP = new Set(['docs', 'PMS_Claude_Code_Build_Prompts', 'tools', 'dev-tools', 'node_modules', '.git', 'assets', 'css', 'js']);

function pages(dir, rel = '') {
  const out = [];
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    if (!rel && SKIP.has(e.name)) continue;
    const r = rel + '/' + e.name;
    if (e.isDirectory()) out.push(...pages(path.join(dir, e.name), r));
    else if (e.name.endsWith('.html')) out.push(r.endsWith('/index.html') ? r.slice(0, -10) : r);
  }
  return out;
}
const paths = pages(ROOT).filter(p => p !== '/');

const PORT = 9336;
const profile = (process.env.TEMP || '/tmp') + '/aviv-contrast-audit-profile';
const chrome = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe', [
  '--headless=new', '--disable-gpu', `--remote-debugging-port=${PORT}`, '--user-data-dir=' + profile, '--no-first-run', 'about:blank'
], { stdio: 'ignore' });

const sleep = ms => new Promise(r => setTimeout(r, ms));
let ver;
for (let i = 0; i < 50; i++) {
  try { ver = await (await fetch(`http://127.0.0.1:${PORT}/json/version`)).json(); break; } catch { await sleep(200); }
}
const ws = new WebSocket(ver.webSocketDebuggerUrl);
await new Promise(r => ws.addEventListener('open', r));
let id = 0; const pending = new Map(); const listeners = [];
ws.addEventListener('message', e => {
  const m = JSON.parse(e.data);
  if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); }
  else listeners.forEach(l => l(m));
});
const send = (method, params = {}, sessionId) => new Promise(res => {
  const i = ++id; pending.set(i, res);
  ws.send(JSON.stringify({ id: i, method, params, sessionId }));
});

// runs inside the page
const MEASURE = String.raw`(() => {
  const parse = s => {
    let m = s.match(/^rgba?\(\s*([\d.]+)[ ,]+([\d.]+)[ ,]+([\d.]+)(?:\s*[,/]\s*([\d.]+))?/);
    if (m) return [+m[1], +m[2], +m[3], m[4] === undefined ? 1 : +m[4]];
    m = s.match(/^color\(srgb\s+([\d.e-]+)\s+([\d.e-]+)\s+([\d.e-]+)(?:\s*\/\s*([\d.]+))?/);
    if (m) return [m[1] * 255, m[2] * 255, m[3] * 255, m[4] === undefined ? 1 : +m[4]];
    return null;
  };
  const stops = img => {
    const out = [], re = /(rgba?\([^)]*\)|color\(srgb[^)]*\))/g; let m;
    while ((m = re.exec(img))) { const c = parse(m[1]); if (c) out.push(c); }
    return out;
  };
  const over = (top, under) => {
    const a = top[3];
    return [0, 1, 2].map(i => top[i] * a + under[i] * (1 - a)).concat(1);
  };
  const lum = c => { const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4; }; return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2]); };
  const ratio = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
  const hex = c => '#' + c.slice(0, 3).map(v => Math.round(v).toString(16).padStart(2, '0')).join('');
  // the layers behind an element, nearest first, flattened onto white
  const behind = el => {
    const layers = [];
    for (let p = el; p; p = p.parentElement) {
      const c = getComputedStyle(p);
      if (c.backgroundImage !== 'none') {
        // soft translucent glows are ignored: only stops that really cover what is behind them count
        const s = stops(c.backgroundImage).filter(x => x[3] >= 0.6);
        if (s.length) { const a = s.reduce((t, x) => [t[0] + x[0], t[1] + x[1], t[2] + x[2], t[3] + x[3]], [0, 0, 0, 0]).map(v => v / s.length); layers.push(a); }
      }
      const b = parse(c.backgroundColor);
      if (b && b[3] > 0) layers.push(b);
      if (layers.length && layers[layers.length - 1][3] >= 0.99) break;
    }
    let out = [255, 255, 255, 1];
    for (const l of layers.reverse()) out = over(l, out);
    return out;
  };
  const cls = el => { if (!el) return ''; const k = el.getAttribute('class'); return el.tagName.toLowerCase() + (k ? '.' + k.trim().split(/\s+/)[0] : ''); };
  const darkHost = el => { for (let p = el.parentElement; p; p = p.parentElement) { const c = getComputedStyle(p); if (c.backgroundImage !== 'none' || (parse(c.backgroundColor) || [0, 0, 0, 0])[3] > 0.5) return cls(p); } return 'body'; };
  const found = {};
  const add = (kind, el, col, bg, r) => {
    const key = kind + ' | ' + cls(el.parentElement) + ' | on ' + darkHost(el) + ' | ' + hex(col) + ' on ' + hex(bg);
    (found[key] = found[key] || { r: +r.toFixed(2), n: 0 }).n++;
  };
  for (const el of document.querySelectorAll('svg')) {
    if (el.closest('[hidden], template, .sr-only, .zf, .theme-studio')) continue;
    const c = getComputedStyle(el);
    if (parseFloat(c.opacity) === 0 || c.visibility === 'hidden') continue;
    const col = parse(c.stroke !== 'none' ? c.stroke : c.fill === 'none' ? c.color : c.fill);
    if (!col || col[3] === 0) continue;
    const bg = behind(el);
    const seen = over([col[0], col[1], col[2], col[3] * parseFloat(c.opacity)], bg);
    const r = ratio(seen, bg);
    if (r < 2.6) add('icon', el, seen, bg, r);
    // a button whose icon is far from its own text colour: readable text, lost icon
    const btn = el.parentElement && el.parentElement.closest('.btn');
    if (btn && r >= 2.6) {
      const tc = parse(getComputedStyle(btn).color);
      if (tc && ratio(seen, over(tc, bg)) > 5 && r < 3.5) add('icon-vs-text', el, seen, bg, r);
    }
  }
  for (const el of document.querySelectorAll('.btn, button, a[class]')) {
    const text = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
    if (!text || el.closest('[hidden], template, .sr-only')) continue;
    const c = getComputedStyle(el);
    if (parseFloat(c.opacity) === 0) continue;
    const col = parse(c.color); if (!col) continue;
    const bg = behind(el), seen = over(col, bg), r = ratio(seen, bg);
    if (r < 3) add('text', el, seen, bg, r);
  }
  return found;
})()`;

const groups = {};
let errs = 0;
async function check(p) {
  const { result: { targetId } } = await send('Target.createTarget', { url: 'about:blank' });
  const { result: { sessionId } } = await send('Target.attachToTarget', { targetId, flatten: true });
  await send('Emulation.setDeviceMetricsOverride', { width: +W, height: +H, deviceScaleFactor: 1, mobile: false }, sessionId);
  await send('Page.enable', {}, sessionId);
  await send('Network.enable', {}, sessionId);
  await send('Network.setCacheDisabled', { cacheDisabled: true }, sessionId);
  const loaded = new Promise(r => { const l = m => { if (m.sessionId === sessionId && m.method === 'Page.loadEventFired') { listeners.splice(listeners.indexOf(l), 1); r(); } }; listeners.push(l); setTimeout(r, 10000); });
  await send('Page.navigate', { url: base + encodeURI(p) }, sessionId);
  await loaded; await sleep(350);
  const r = await send('Runtime.evaluate', { expression: MEASURE, returnByValue: true }, sessionId);
  await send('Target.closeTarget', { targetId });
  const v = r.result?.result?.value;
  if (!v) { errs++; return; }
  for (const [k, x] of Object.entries(v)) {
    const g = (groups[k] = groups[k] || { ratio: x.r, count: 0, pages: [] });
    g.count += x.n;
    if (g.pages.length < 3) g.pages.push(p);
    g.pageCount = (g.pageCount || 0) + 1;
  }
}

let next = 0, done = 0;
await Promise.all(Array.from({ length: Number(conc) }, async () => {
  while (next < paths.length) {
    const p = paths[next++];
    try { await check(p); } catch { errs++; }
    if (++done % 300 === 0) console.error('done', done, '/', paths.length);
  }
}));
const sorted = Object.entries(groups).sort((a, b) => a[1].ratio - b[1].ratio).map(([k, g]) => ({ where: k, ...g }));
console.log(JSON.stringify({ pages: paths.length, errors: errs, groups: sorted.length, results: sorted }, null, 1));
chrome.kill(); process.exit(0);
