// tools/filterbar-audit.mjs – finds filter and report bars whose action buttons (Run report, Apply, Excel, PDF …)
// drop onto a row of their own below the fields, on every page, with every pop-up and sheet opened. Read-only.
// usage: node tools/fast-serve.mjs 5533, then
//   node tools/filterbar-audit.mjs http://127.0.0.1:5533 1366x768 6 out.json [pathPrefix]
// out.json groups by the bar's class, so one CSS rule shows up as one line, with sample pages.
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const [base, sizeArg = '1366x768', conc = '6', outFile = 'filterbar-audit.json', prefix = ''] = process.argv.slice(2);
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
const PORT = 9800 + Math.floor(Math.random() * 90);
const chrome = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe', ['--headless=new', '--disable-gpu', `--remote-debugging-port=${PORT}`, '--user-data-dir=' + (process.env.TEMP || '/tmp') + '/aviv-fb-audit-' + PORT, '--no-first-run', 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let ver; for (let i = 0; i < 50; i++) { try { ver = await (await fetch(`http://127.0.0.1:${PORT}/json/version`)).json(); break; } catch { await sleep(200); } }
const ws = new WebSocket(ver.webSocketDebuggerUrl); await new Promise(r => ws.addEventListener('open', r));
let id = 0; const pending = new Map(); const listeners = [];
ws.addEventListener('message', e => { const m = JSON.parse(e.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); } else listeners.forEach(l => l(m)); });
const send = (method, params = {}, sessionId) => new Promise(res => { const i = ++id; pending.set(i, res); ws.send(JSON.stringify({ id: i, method, params, sessionId })); });

const MEASURE = String.raw`(() => {
  const out = new Map();
  const style = document.createElement('style');
  style.textContent = '*,*::before,*::after{animation:none!important;transition:none!important}';
  document.head.append(style);
  const cls = el => el.tagName.toLowerCase() + ((el.getAttribute('class') || '').trim() ? '.' + el.getAttribute('class').trim().split(/\s+/).slice(0, 2).join('.') : '');
  const ACT = /^(run|run report|apply|show|search|go|generate|filter|view|excel|pdf|export|print|refresh|preview|load|find|csv|download|clear|reset)\b/i;
  const CTL = '.field, .field__input, select, input:not([type=hidden]):not([type=radio]):not([type=checkbox])';
  const check = state => {
    const btns = [...document.querySelectorAll('a.btn, button.btn, a.fd-btn, button')].filter(b => ACT.test((b.textContent || '').trim()) && b.getClientRects().length && !b.closest('.hfilter, .dpk-pop, .sidebar, .topbar, table, .modal__foot, .page-header__actions, .theme-studio, nav'));
    const seen = new Set();
    for (const b of btns) {
      // the smallest box that holds this button and form fields
      let bar = b.parentElement;
      while (bar && bar !== document.body && !bar.querySelector(CTL)) bar = bar.parentElement;
      if (!bar || bar === document.body || bar.matches('main, .app__content, .modal__body, .modal__box') || seen.has(bar)) continue;
      seen.add(bar);
      const fields = [...bar.querySelectorAll(CTL)].filter(f => f.getClientRects().length && !f.closest('.dpk-pop, table') && f.getBoundingClientRect().height > 0);
      if (!fields.length || fields.length > 14) continue;
      const acts = [...bar.querySelectorAll('.btn, button')].filter(x => x.getClientRects().length && !x.closest('.dpk-pop, table, .field') );
      if (!acts.length) continue;
      const fb = Math.max(...fields.map(f => f.getBoundingClientRect().bottom));
      const at = Math.min(...acts.map(a => a.getBoundingClientRect().top));
      if (at < fb - 4) continue;                 // already beside the fields
      const lastTop = Math.max(...fields.map(f => f.getBoundingClientRect().top));
      const last = fields.filter(f => Math.abs(f.getBoundingClientRect().top - lastTop) < 30 || f.getBoundingClientRect().bottom > fb - 4);
      const key = cls(bar);
      if (!out.has(key)) out.set(key, { sig: key, state, n: 0, detail: acts.map(a => a.textContent.trim().slice(0, 16)).join(' + ') + ' under ' + fields.length + ' fields, ' + Math.round(bar.getBoundingClientRect().width) + ' wide' });
      out.get(key).n++;
    }
  };
  check('page');
  const ms = [...document.querySelectorAll('.modal[id]')];
  // full sheets and pop-ups that carry an action button: open each once
  for (const m of ms) {
    if (!m.querySelector(CTL) || !m.querySelector('.btn, button')) continue;
    if (![...m.querySelectorAll('a.btn, button')].some(b => ACT.test((b.textContent || '').trim()) && !b.closest('.modal__foot'))) continue;
    const undo = [];
    for (let p = m.parentElement; p && p !== document.body; p = p.parentElement) if (getComputedStyle(p).display === 'none') { undo.push([p, p.getAttribute('style')]); p.style.setProperty('display', 'block', 'important'); }
    location.hash = m.id;
    check('popup ' + m.id);
    for (const [p, s] of undo) { if (s === null) p.removeAttribute('style'); else p.setAttribute('style', s); }
  }
  location.hash = '';
  return [...out.values()];
})()`;
const results = new Map(); let done = 0, failed = 0;
const worker = async q => {
  for (;;) {
    const p = q.shift(); if (!p) return;
    const { result: { targetId } } = await send('Target.createTarget', { url: 'about:blank' });
    const { result: { sessionId } } = await send('Target.attachToTarget', { targetId, flatten: true });
    await send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: false }, sessionId);
    await send('Network.setCacheDisabled', { cacheDisabled: true }, sessionId);
    await send('Page.enable', {}, sessionId);
    const loaded = new Promise(r => { const l = m => { if (m.sessionId === sessionId && m.method === 'Page.loadEventFired') { listeners.splice(listeners.indexOf(l), 1); r(); } }; listeners.push(l); setTimeout(r, 15000); });
    await send('Page.navigate', { url: base + encodeURI(p) }, sessionId);
    await loaded; await sleep(300);
    const res = await Promise.race([send('Runtime.evaluate', { expression: MEASURE, returnByValue: true }, sessionId), sleep(300000).then(() => null)]);
    const v = res?.result?.result?.value;
    if (!v) { failed++; console.error('no result', p, JSON.stringify(res?.result?.exceptionDetails?.exception?.description || '').slice(0, 160)); }
    for (const f of v || []) {
      if (!results.has(f.sig)) results.set(f.sig, { sig: f.sig, pages: 0, n: 0, samples: [] });
      const e = results.get(f.sig); e.pages++; e.n += f.n;
      if (e.samples.length < 4) e.samples.push({ page: p, state: f.state, detail: f.detail });
    }
    await send('Target.closeTarget', { targetId });
    if (++done % 200 === 0) console.error(done + ' / ' + paths.length);
  }
};
const q = paths.slice();
await Promise.all(Array.from({ length: Number(conc) }, () => worker(q)));
const list = [...results.values()].sort((a, b) => b.pages - a.pages);
fs.writeFileSync(outFile, JSON.stringify(list, null, 1));
console.log(paths.length + ' pages, ' + failed + ' failed, ' + list.length + ' bar types, ' + list.reduce((a, x) => a + x.pages, 0) + ' page hits');
chrome.kill(); process.exit(0);
