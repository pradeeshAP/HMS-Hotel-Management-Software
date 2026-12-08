// tools/layout-audit.mjs – two layout checks on every page (headless Chrome, Node 22+, no packages).
//   gap:   two outlined / filled boxes one above the other with less than 6 px between them (tabs touching a panel …)
//   stack: three or more short items stacked in one column, each using little of its width (blank on both sides)
// usage: serve the project (python -m http.server 5501), then
//   node tools/layout-audit.mjs http://127.0.0.1:5501 1440x900 8 > docs/checks/layout-laptop.json
//   node tools/layout-audit.mjs http://127.0.0.1:5501 390x844 8 > docs/checks/layout-phone.json
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const [base, sizeArg = '1440x900', conc = '8'] = process.argv.slice(2);
const [W, H] = sizeArg.split('x').map(Number);
const phone = W <= 760;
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
const paths = pages(ROOT).filter(p => p !== '/' && !p.startsWith('/common/cm-01') && !p.startsWith('/common/cm-02') && !p.startsWith('/setup/rss-01'));

const PORT = W <= 760 ? 9338 : 9337;
const profile = (process.env.TEMP || '/tmp') + '/aviv-layout-audit-' + W;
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
  const main = document.querySelector('.app__content');
  if (!main) return {};
  const found = {};
  const add = (k) => { found[k] = (found[k] || 0) + 1; };
  const cls = el => { const k = el.getAttribute('class'); return el.tagName.toLowerCase() + (k ? '.' + k.trim().split(/\s+/)[0] : ''); };
  const visible = el => { const r = el.getBoundingClientRect(); const c = getComputedStyle(el); return r.width > 0 && r.height > 0 && c.visibility !== 'hidden' && c.display !== 'none' && c.position !== 'absolute' && c.position !== 'fixed'; };
  const paint = c => /rgba?\(/.test(c) && !/,\s*0\)$|\/\s*0\)$/.test(c);
  const boxed = el => {
    const c = getComputedStyle(el);
    if (['Top', 'Bottom', 'Left', 'Right'].every(s => parseFloat(c['border' + s + 'Width']) > 0 && c['border' + s + 'Style'] !== 'none')) return true;
    if (c.boxShadow !== 'none' && /0px 0px 0px 1px/.test(c.boxShadow)) return true;
    return paint(c.backgroundColor) && c.backgroundColor !== 'rgb(255, 255, 255)' ;
  };
  const tabby = el => /tab|(^|\s)hv(\s|$)|pm--v/.test(el.getAttribute('class') || '') || el.querySelector(':scope > [aria-current], :scope > .is-on');
  // gap check
  for (const parent of main.querySelectorAll('*')) {
    if (parent.closest('table, svg, .modal:not(:target), .sidebar, nav.breadcrumb')) continue;
    const kids = [...parent.children].filter(visible);
    for (let i = 0; i + 1 < kids.length; i++) {
      const a = kids[i], b = kids[i + 1];
      const ra = a.getBoundingClientRect(), rb = b.getBoundingClientRect();
      const g = rb.top - ra.bottom;
      if (g < -1 || g >= 6) continue;
      if (Math.min(ra.right, rb.right) - Math.max(ra.left, rb.left) < 60) continue;
      const tabA = tabby(a);
      if (!(tabA || (boxed(a) && boxed(b)))) continue;
      if (!tabA && !boxed(b)) continue;
      if (tabA && !(boxed(b) || b.querySelector('table'))) continue;
      add('gap | ' + cls(parent) + ' > ' + cls(a) + ' + ' + cls(b) + ' | ' + Math.round(g) + 'px');
    }
  }
  // stack check
  const textWidth = el => { const r = document.createRange(); r.selectNodeContents(el); return r.getBoundingClientRect().width; };
  for (const parent of main.querySelectorAll('tr, div, section, ul, dl, article, li')) {
    if (parent.closest('.modal:not(:target), svg')) continue;
    const kids = [...parent.children].filter(visible);
    if (kids.length < 3) continue;
    const pw = parent.getBoundingClientRect().width;
    if (pw < 240) continue;
    let run = 0, best = 0, sample = '';
    for (let i = 0; i < kids.length; i++) {
      const k = kids[i], r = k.getBoundingClientRect();
      const prev = kids[i - 1] && kids[i - 1].getBoundingClientRect();
      const full = r.width > pw * 0.8;
      const short = full && r.height < 90 && textWidth(k) < r.width * 0.55 && !k.matches('table, img, canvas, h1, h2, h3, h4, a.btn, button, .btn, summary, hr') && !k.querySelector('table, input, select, textarea, a.btn, button, .btn, img') ;
      if (short && (!prev || r.top >= prev.bottom - 1)) { run++; if (run > best) { best = run; sample = cls(k); } }
      else run = 0;
    }
    if (best >= 3) add('stack | ' + cls(parent) + ' > ' + sample);
  }
  return found;
})()`;

const groups = {};
let errs = 0;
async function check(p) {
  const { result: { targetId } } = await send('Target.createTarget', { url: 'about:blank' });
  const { result: { sessionId } } = await send('Target.attachToTarget', { targetId, flatten: true });
  await send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: phone }, sessionId);
  await send('Page.enable', {}, sessionId);
  await send('Network.enable', {}, sessionId);
  await send('Network.setCacheDisabled', { cacheDisabled: true }, sessionId);
  const loaded = new Promise(r => { const l = m => { if (m.sessionId === sessionId && m.method === 'Page.loadEventFired') { listeners.splice(listeners.indexOf(l), 1); r(); } }; listeners.push(l); setTimeout(r, 10000); });
  await send('Page.navigate', { url: base + encodeURI(p) }, sessionId);
  await loaded; await sleep(300);
  const r = await send('Runtime.evaluate', { expression: MEASURE, returnByValue: true }, sessionId);
  await send('Target.closeTarget', { targetId });
  const v = r.result?.result?.value;
  if (!v) { errs++; return; }
  for (const [k, n] of Object.entries(v)) {
    const g = (groups[k] = groups[k] || { pageCount: 0, count: 0, pages: [] });
    g.pageCount++; g.count += n;
    if (g.pages.length < 3) g.pages.push(p);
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
const sorted = Object.entries(groups).sort((a, b) => b[1].pageCount - a[1].pageCount).map(([k, g]) => ({ where: k, ...g }));
console.log(JSON.stringify({ size: sizeArg, pages: paths.length, errors: errs, groups: sorted.length, results: sorted }, null, 1));
chrome.kill(); process.exit(0);
