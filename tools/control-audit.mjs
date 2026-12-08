// Every page, laptop size: controls that still show the browser's default look.
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';

import { fileURLToPath } from 'node:url';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const [base = 'http://127.0.0.1:5501', conc = '8', W = '1366', H = '800'] = process.argv.slice(2);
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
const paths = pages(ROOT);
const PORT = 9341;
const chrome = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe', ['--headless=new', '--disable-gpu', `--remote-debugging-port=${PORT}`, '--user-data-dir=' + (process.env.TEMP || '/tmp') + '/aviv-control-audit', '--no-first-run', 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let ver;
for (let i = 0; i < 50; i++) { try { ver = await (await fetch(`http://127.0.0.1:${PORT}/json/version`)).json(); break; } catch { await sleep(200); } }
const ws = new WebSocket(ver.webSocketDebuggerUrl);
await new Promise(r => ws.addEventListener('open', r));
let id = 0; const pending = new Map(); const listeners = [];
ws.addEventListener('message', e => { const m = JSON.parse(e.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); } else listeners.forEach(l => l(m)); });
const send = (method, params = {}, sessionId) => new Promise(res => { const i = ++id; pending.set(i, res); ws.send(JSON.stringify({ id: i, method, params, sessionId })); });

const MEASURE = `(() => {
  const out = [];
  const nm = el => el.tagName.toLowerCase() + (el.type && el.tagName !== 'BUTTON' ? '[' + el.type + ']' : '') + (typeof el.className === 'string' && el.className.trim() ? '.' + el.className.trim().split(/\\s+/).join('.') : '');
  for (const el of document.querySelectorAll('button, select, textarea, input')) {
    const t = el.type;
    if (el.tagName === 'INPUT' && ['hidden', 'radio', 'checkbox', 'range', 'color'].includes(t)) continue;
    const c = getComputedStyle(el);
    if (c.position === 'absolute' && parseFloat(c.width) <= 1) continue;
    if (c.opacity === '0') continue;
    const why = [];
    const bs = c.borderTopStyle;
    if (bs === 'outset' || bs === 'inset') why.push('border ' + bs);
    if (c.borderTopColor === 'rgb(118, 118, 118)' || c.borderTopColor === 'rgb(133, 133, 133)' || c.borderTopColor === 'rgb(0, 0, 0)' && bs === 'solid' && el.tagName === 'BUTTON') why.push('ua border colour');
    if (c.backgroundColor === 'rgb(239, 239, 239)') why.push('ua grey fill');
    if (/^Arial/.test(c.fontFamily) || c.fontSize === '13.3333px') why.push('ua font');
    if (t === 'file') { const f = getComputedStyle(el, '::file-selector-button'); if (f.backgroundColor === 'rgb(239, 239, 239)') why.push('ua file button'); }
    if (why.length) out.push(nm(el) + ' :: ' + why.join(', '));
  }
  return [...new Set(out)];
})()`;

const results = [];
async function check(p) {
  const { result: { targetId } } = await send('Target.createTarget', { url: 'about:blank' });
  const { result: { sessionId } } = await send('Target.attachToTarget', { targetId, flatten: true });
  await send('Emulation.setDeviceMetricsOverride', { width: +W, height: +H, deviceScaleFactor: 1, mobile: false }, sessionId);
  await send('Page.enable', {}, sessionId);
  const loaded = new Promise(r => { const l = m => { if (m.sessionId === sessionId && m.method === 'Page.loadEventFired') { listeners.splice(listeners.indexOf(l), 1); r(); } }; listeners.push(l); setTimeout(r, 10000); });
  await send('Page.navigate', { url: base + encodeURI(p) }, sessionId);
  await loaded; await sleep(150);
  const r = await send('Runtime.evaluate', { expression: MEASURE, returnByValue: true }, sessionId);
  await send('Target.closeTarget', { targetId });
  const v = r.result?.result?.value;
  if (v && v.length) results.push({ page: p, items: v });
}
let next = 0, done = 0;
await Promise.all(Array.from({ length: +conc }, async () => { while (next < paths.length) { const p = paths[next++]; try { await check(p); } catch (e) { results.push({ page: p, items: ['ERR ' + e] }); } if (++done % 300 === 0) console.error('done', done, '/', paths.length); } }));
const by = {};
for (const r of results) for (const i of r.items) (by[i] ??= []).push(r.page);
const rows = Object.entries(by).sort((a, b) => b[1].length - a[1].length);
console.log('pages', paths.length, 'with problems', results.length, 'distinct', rows.length);
for (const [k, v] of rows) console.log(String(v.length).padStart(5), k, ' e.g.', v[0]);
chrome.kill(); process.exit(0);
