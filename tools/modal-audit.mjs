// tools/modal-audit.mjs – opens every pop-up on every page in headless Chrome and measures whether its content fits. Read-only.
//   stray      something other than head / body / foot sits directly in .modal__box (it pushes the body flat)
//   squeezed   the scrolling body is under 140 px high and has more content than that
//   hscroll    a table or box inside the pop-up scrolls sideways (over 8 px is hidden)
//   nested     a scroll box with its own vertical scrollbar inside a body that scrolls too
//   clipped    the box itself cuts content off (no scrollbar reaches it)
//   offscreen  the pop-up is taller or wider than the window
//   tall       the content is over 2.5 times the visible body: too long for a pop-up, make it a page
// usage: node tools/fast-serve.mjs 5533, then
//   node tools/modal-audit.mjs http://127.0.0.1:5533 1366x768 8 out.json [pathPrefix]
// Date pickers and other floating lists are left out. Exit prints a tally; out.json has one row per fault.
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const [base, sizeArg = '1366x768', conc = '8', outFile = 'modal-audit.json', prefix = ''] = process.argv.slice(2);
const [W, H] = sizeArg.split('x').map(Number);
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SKIP = new Set(['docs', 'PMS_Claude_Code_Build_Prompts', 'tools', 'node_modules', '.git', 'assets', 'css', 'js', '.claude', '.vscode']);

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
const paths = pages(ROOT).filter(p => p !== '/' && (!prefix || p.startsWith(prefix)));

const PORT = 9600 + Math.floor(Math.random() * 90);
const profile = (process.env.TEMP || '/tmp') + '/aviv-modal-audit-' + PORT;
const chrome = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe', [
  '--headless=new', '--disable-gpu', `--remote-debugging-port=${PORT}`, '--user-data-dir=' + profile, '--no-first-run', 'about:blank'
], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let ver;
for (let i = 0; i < 50; i++) { try { ver = await (await fetch(`http://127.0.0.1:${PORT}/json/version`)).json(); break; } catch { await sleep(200); } }
const ws = new WebSocket(ver.webSocketDebuggerUrl);
await new Promise(r => ws.addEventListener('open', r));
let id = 0; const pending = new Map(); const listeners = [];
ws.addEventListener('message', e => {
  const m = JSON.parse(e.data);
  if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); } else listeners.forEach(l => l(m));
});
const send = (method, params = {}, sessionId) => new Promise(res => { const i = ++id; pending.set(i, res); ws.send(JSON.stringify({ id: i, method, params, sessionId })); });

const MEASURE = String.raw`(() => {
  const out = [];
  const style = document.createElement('style');
  style.textContent = '*,*::before,*::after{animation:none!important;transition:none!important}';
  document.head.append(style);
  const cls = el => el.tagName.toLowerCase() + ((el.getAttribute('class') || '').trim() ? '.' + el.getAttribute('class').trim().split(/\s+/).slice(0, 2).join('.') : '');
  const FLOAT = '.dpk-pop, .hfilter, select, option, datalist, svg';
  let count = 0, unmeasured = 0;
  // pages with hundreds of pop-ups: find every scroll box once, overflow is known even while a pop-up is closed
  const scrollers = new Map();
  for (const m of document.querySelectorAll('.modal[id]')) for (const el of m.querySelectorAll('*')) {
    if (el.closest(FLOAT)) continue;
    const cs = getComputedStyle(el);
    if (/auto|scroll/.test(cs.overflowX + cs.overflowY)) { if (!scrollers.has(m)) scrollers.set(m, []); scrollers.get(m).push(el); }
  }
  for (const m of document.querySelectorAll('.modal[id]')) {
    count++;
    // a pop-up inside a hidden tab: show its ancestors just for the measurement
    const undo = [];
    for (let p = m.parentElement; p && p !== document.body; p = p.parentElement) if (getComputedStyle(p).display === 'none') { undo.push([p, p.getAttribute('style')]); p.style.setProperty('display', 'block', 'important'); }
    location.hash = m.id;
    const box = m.querySelector(':scope > .modal__box, :scope > form > .modal__box') || m.querySelector('.modal__box');
    if (!box || getComputedStyle(m).display === 'none') { unmeasured++; }
    else {
      const body = box.querySelector(':scope > .modal__body') || box.querySelector('.modal__body');
      const title = (m.querySelector('.modal__title')?.textContent || '').trim().slice(0, 60);
      const kind = [...m.classList].filter(c => c !== 'modal').join(' ');
      const add = (check, detail) => out.push({ check, modal: m.id, title, kind, detail });
      for (const c of box.children) if (!c.matches('.modal__head, .modal__body, .modal__foot, input, .sr-only, script, style')) add('stray', cls(c));
      const br = box.getBoundingClientRect();
      if (br.bottom > innerHeight + 1 || br.right > innerWidth + 1 || br.top < -1) add('offscreen', Math.round(br.width) + 'x' + Math.round(br.height));
      for (const c of box.children) { const r = c.getBoundingClientRect(); if (r.height && (r.bottom > br.bottom + 2 || r.right > br.right + 2) && !/auto|scroll/.test(getComputedStyle(box).overflowY)) add('clipped', cls(c) + ' past the box by ' + Math.round(Math.max(r.bottom - br.bottom, r.right - br.right))); }
      if (body) {
        const bodyScrolls = body.scrollHeight > body.clientHeight + 2;
        if (bodyScrolls && body.clientHeight < 140) add('squeezed', 'body ' + body.clientHeight + ' of ' + body.scrollHeight);
        if (bodyScrolls && body.scrollHeight > body.clientHeight * 2.5) add('tall', 'body ' + body.clientHeight + ' of ' + body.scrollHeight);
        if (body.scrollWidth > body.clientWidth + 8) add('hscroll', 'body itself, ' + (body.scrollWidth - body.clientWidth) + ' px');
      }
      for (const el of scrollers.get(m) || []) {
        if (el === body || !box.contains(el) || !el.getClientRects().length) continue;
        const cs = getComputedStyle(el);
        if (cs.display === 'none' || cs.visibility === 'hidden') continue;
        if (/auto|scroll/.test(cs.overflowX) && el.scrollWidth > el.clientWidth + 8 && el.clientWidth > 0) add('hscroll', cls(el) + ', ' + (el.scrollWidth - el.clientWidth) + ' px of ' + el.scrollWidth);
        if (/auto|scroll/.test(cs.overflowY) && el.scrollHeight > el.clientHeight + 8 && el.clientHeight > 0 && body && body.contains(el) && (body.scrollHeight > body.clientHeight + 2 || box.scrollHeight > box.clientHeight + 2 && /auto|scroll/.test(getComputedStyle(box).overflowY))) add('nested', cls(el) + ', ' + el.clientHeight + ' of ' + el.scrollHeight);
      }
    }
    for (const [p, s] of undo) { if (s === null) p.removeAttribute('style'); else p.setAttribute('style', s); }
  }
  location.hash = '';
  return { count, unmeasured, out };
})()`;

const rows = [];
let done = 0, totalModals = 0, totalUnmeasured = 0, failed = 0;
const worker = async queue => {
  for (;;) {
    const p = queue.shift();
    if (!p) return;
    const { result: { targetId } } = await send('Target.createTarget', { url: 'about:blank' });
    const { result: { sessionId } } = await send('Target.attachToTarget', { targetId, flatten: true });
    await send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: false }, sessionId);
    await send('Network.setCacheDisabled', { cacheDisabled: true }, sessionId);
    await send('Page.enable', {}, sessionId);
    const loaded = new Promise(r => { const l = m => { if (m.sessionId === sessionId && m.method === 'Page.loadEventFired') { listeners.splice(listeners.indexOf(l), 1); r(); } }; listeners.push(l); setTimeout(r, 15000); });
    await send('Page.navigate', { url: base + encodeURI(p) }, sessionId);
    await loaded; await sleep(300);
    const res = await Promise.race([send('Runtime.evaluate', { expression: MEASURE, returnByValue: true }, sessionId), sleep(Number(process.env.MODAL_TIMEOUT || 300) * 1000).then(() => null)]);
    const v = res?.result?.result?.value;
    if (!v) { failed++; console.error('no result', p, JSON.stringify(res?.result?.exceptionDetails?.exception?.description || '').slice(0, 200)); }
    else { totalModals += v.count; totalUnmeasured += v.unmeasured; for (const f of v.out) rows.push({ page: p, ...f }); }
    await send('Target.closeTarget', { targetId });
    if (++done % 100 === 0) { console.error(done + ' / ' + paths.length); fs.writeFileSync(outFile, JSON.stringify(rows, null, 1)); }
  }
};
const q = paths.slice();
await Promise.all(Array.from({ length: Number(conc) }, () => worker(q)));
fs.writeFileSync(outFile, JSON.stringify(rows, null, 1));
const tally = {}; for (const r of rows) tally[r.check] = (tally[r.check] || 0) + 1;
console.log(paths.length + ' pages, ' + totalModals + ' pop-ups, ' + totalUnmeasured + ' not measured, ' + failed + ' pages failed', JSON.stringify(tally));
chrome.kill(); process.exit(0);
