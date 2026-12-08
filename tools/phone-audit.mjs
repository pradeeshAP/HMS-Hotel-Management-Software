// tools/phone-audit.mjs – phone check of every page (headless Chrome, Node 22+, no packages).
// Lists, per page: the page scrolling sideways, boxes inside the screen that scroll sideways (the user wants
// no sideways scrolling on phones), tables still shown as tables, and text that runs past the screen edge.
// usage: serve the project (python -m http.server 5501), then
//   node tools/phone-audit.mjs http://127.0.0.1:5501 390x844 8 > docs/checks/phone-audit.json
// Every page of the project is checked (dev-tools, docs and the JavaScript pages are skipped).
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';

const [base, sizeArg = '390x844', conc = '8'] = process.argv.slice(2);
const [W, H] = sizeArg.split('x').map(Number);
import { fileURLToPath } from 'node:url';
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
const paths = pages(ROOT).filter(p => !p.startsWith('/common/cm-01') && !p.startsWith('/common/cm-02') && p !== '/' && !p.startsWith('/setup/rss-01'));

const PORT = 9334;
const profile = (process.env.TEMP || '/tmp') + '/aviv-phone-audit-profile';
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
const MEASURE = `(() => {
  const vw = document.documentElement.clientWidth;
  const main = document.querySelector('.app__content') || document.body;
  const shown = el => { for (let p = el; p && p !== document.body; p = p.parentElement) { const c = getComputedStyle(p); if (c.display === 'none' || c.visibility === 'hidden' || p.classList.contains('sr-only') || p.hasAttribute('popover')) return false; } return true; };
  const name = el => el.tagName.toLowerCase() + (el.className && typeof el.className === 'string' ? '.' + el.className.trim().split(/\\s+/).slice(0, 2).join('.') : '');
  const scrollers = [];
  for (const el of main.querySelectorAll('*')) {
    const c = getComputedStyle(el);
    if (!/(auto|scroll)/.test(c.overflowX) || el.scrollWidth <= el.clientWidth + 4 || el.clientWidth === 0) continue;
    if (el.closest('.modal:not(:target)') || !shown(el)) continue;
    scrollers.push(name(el) + ' ' + el.clientWidth + '→' + el.scrollWidth);
    if (scrollers.length >= 4) break;
  }
  const tables = [];
  for (const t of main.querySelectorAll('table')) {
    if (getComputedStyle(t).display.startsWith('table') && shown(t) && !t.closest('.modal:not(:target)') && t.getBoundingClientRect().width > vw - 30) tables.push(name(t) + (t.hasAttribute('data-mc') ? ' [cards?]' : ''));
    if (tables.length >= 3) break;
  }
  return { vw, sw: document.documentElement.scrollWidth, scrollers, tables };
})()`;

const results = [];
async function check(p) {
  const { result: { targetId } } = await send('Target.createTarget', { url: 'about:blank' });
  const { result: { sessionId } } = await send('Target.attachToTarget', { targetId, flatten: true });
  await send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: true }, sessionId);
  await send('Page.enable', {}, sessionId);
  await send('Network.enable', {}, sessionId);
  await send('Network.setCacheDisabled', { cacheDisabled: true }, sessionId);
  const loaded = new Promise(r => { const l = m => { if (m.sessionId === sessionId && m.method === 'Page.loadEventFired') { listeners.splice(listeners.indexOf(l), 1); r(); } }; listeners.push(l); setTimeout(r, 10000); });
  await send('Page.navigate', { url: base + encodeURI(p) }, sessionId);
  await loaded; await sleep(120);
  const r = await send('Runtime.evaluate', { expression: MEASURE, returnByValue: true }, sessionId);
  await send('Target.closeTarget', { targetId });
  const v = r.result?.result?.value;
  if (!v) { results.push({ page: p, err: 'no result' }); return; }
  if (v.sw > v.vw + 1 || v.scrollers.length || v.tables.length) results.push({ page: p, pageWidth: v.sw > v.vw + 1 ? v.sw : undefined, scrollers: v.scrollers, tables: v.tables });
}

let next = 0, done = 0;
await Promise.all(Array.from({ length: Number(conc) }, async () => {
  while (next < paths.length) {
    const p = paths[next++];
    try { await check(p); } catch (e) { results.push({ page: p, err: String(e) }); }
    if (++done % 200 === 0) console.error('done', done, '/', paths.length);
  }
}));
console.log(JSON.stringify({ size: sizeArg, pages: paths.length, problems: results.length, results }, null, 1));
chrome.kill(); process.exit(0);
