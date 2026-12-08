// tools/width-audit.mjs – finds pages whose content leaves blank space at the left and right of the monitor.
// Measures, in headless Chrome, how much of the width of .app__body the content actually fills.
// usage: node tools/fast-serve.mjs 5533   then   node tools/width-audit.mjs http://127.0.0.1:5533 1920x1080 8 out.json [pathPrefix]
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const [base, sizeArg = '1920x1080', conc = '8', outFile = 'width-audit.json', prefix = ''] = process.argv.slice(2);
const [W, H] = sizeArg.split('x').map(Number);
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SKIP = new Set(['docs', 'PMS_Claude_Code_Build_Prompts', 'tools', 'dev-tools', 'node_modules', '.git', 'assets', 'css', 'js', '.claude', '.vscode']);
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
const paths = pages(ROOT).filter(p => p !== '/' && !p.startsWith('/common/cm-06') && !p.startsWith('/common/cm-01') && !p.startsWith('/common/cm-02') && (!prefix || p.startsWith(prefix)));
const PORT = 9600 + Math.floor(Math.random() * 90);
const profile = (process.env.TEMP || '/tmp') + '/aviv-width-audit-' + PORT;
const chrome = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe', ['--headless=new', '--disable-gpu', `--remote-debugging-port=${PORT}`, '--user-data-dir=' + profile, '--no-first-run', 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let ver;
for (let i = 0; i < 50; i++) { try { ver = await (await fetch(`http://127.0.0.1:${PORT}/json/version`)).json(); break; } catch { await sleep(200); } }
const ws = new WebSocket(ver.webSocketDebuggerUrl);
await new Promise(r => ws.addEventListener('open', r));
let id = 0; const pending = new Map(); const listeners = [];
ws.addEventListener('message', e => { const m = JSON.parse(e.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); } else listeners.forEach(l => l(m)); });
const send = (method, params = {}, sessionId) => new Promise(res => { const i = ++id; pending.set(i, res); ws.send(JSON.stringify({ id: i, method, params, sessionId })); });

const MEASURE = String.raw`(() => {
  const main = document.querySelector('.app__content');
  const body = document.querySelector('.app__body');
  if (!main || !body) return null;
  const b = body.getBoundingClientRect();
  const cs = getComputedStyle(main);
  const mr = main.getBoundingClientRect();
  const cls = el => el.tagName.toLowerCase() + ((el.getAttribute('class') || '').trim().split(/\s+/).filter(Boolean).slice(0, 2).map(c => '.' + c).join(''));
  const kids = [...main.children].filter(k => { const r = k.getBoundingClientRect(); const s = getComputedStyle(k); return r.width > 0 && r.height > 0 && s.position !== 'fixed' && s.display !== 'none'; });
  let L = 1e9, R = -1e9;
  const info = [];
  for (const k of kids) { const r = k.getBoundingClientRect(); L = Math.min(L, r.left); R = Math.max(R, r.right); info.push(cls(k) + ' ' + Math.round(r.width)); }
  // look one level deeper when the page is a single wrapper that fills the pane
  let deepL = L, deepR = R;
  for (const k of kids) for (const c of k.children) { const r = c.getBoundingClientRect(); const s = getComputedStyle(c); if (r.width > 0 && r.height > 0 && s.position !== 'fixed' && s.position !== 'absolute') { deepL = Math.min(deepL, r.left); deepR = Math.max(deepR, r.right); } }
  // union of every visible boxed element (border, background, shadow, table, svg, img) that is not full width of the pane
  let bL = 1e9, bR = -1e9, bn = 0;
  const hasBox = (e, s) => /^(table|svg|img|canvas|iframe)$/i.test(e.tagName) || (parseFloat(s.borderTopWidth) > 0 && s.borderTopStyle !== 'none') || (parseFloat(s.borderLeftWidth) > 0 && s.borderLeftStyle !== 'none') || (s.backgroundColor !== 'rgba(0, 0, 0, 0)' && s.backgroundColor !== 'transparent') || s.boxShadow !== 'none' || s.backgroundImage !== 'none';
  for (const e of main.querySelectorAll('*')) {
    if (e.closest('.modal, dialog, [hidden], template, .help-drawer')) continue;
    const r = e.getBoundingClientRect(); if (r.width < 24 || r.height < 12) continue;
    const s = getComputedStyle(e); if (s.visibility === 'hidden' || s.display === 'none' || s.position === 'fixed') continue;
    if (e.closest('.modal')) continue;
    if (!hasBox(e, s)) continue;
    bL = Math.min(bL, r.left); bR = Math.max(bR, r.right); bn++;
  }
  const availL = b.left + parseFloat(cs.paddingLeft), availR = b.right - parseFloat(cs.paddingRight);
  return { avail: Math.round(availR - availL), mainW: Math.round(mr.width), maxW: cs.maxWidth, L: Math.round(L - availL), R: Math.round(availR - R), bL: bn ? Math.round(bL - availL) : null, bR: bn ? Math.round(availR - bR) : null, bn, fillW: Math.round(R - L), kids: info.slice(0, 8), sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth };
})()`;


const INK = String.raw`(() => {
  const main = document.querySelector('.app__content'); if (!main) return null;
  const mr = main.getBoundingClientRect(); const cs = getComputedStyle(main);
  const aL = mr.left + parseFloat(cs.paddingLeft), aR = mr.right - parseFloat(cs.paddingRight), aW = aR - aL;
  const top = mr.top + window.scrollY;
  const rects = [];
  const add = (r) => { if (r.width > 1 && r.height > 1) rects.push([r.left, r.right, r.top + window.scrollY, r.bottom + window.scrollY]); };
  const w = document.createTreeWalker(main, NodeFilter.SHOW_TEXT);
  const rg = document.createRange();
  for (let n; (n = w.nextNode());) {
    if (!n.nodeValue.trim()) continue; const e = n.parentElement;
    if (e.closest('.modal, dialog, [hidden], template, script, style, .no-print, details:not([open]) > :not(summary)')) continue;
    const s = getComputedStyle(e); if (s.display === 'none' || s.visibility === 'hidden') continue;
    rg.selectNodeContents(n); for (const r of rg.getClientRects()) add(r);
  }
  for (const e of main.querySelectorAll('img, svg, canvas, input, select, textarea, button, table, .pill, progress')) {
    if (e.closest('.modal, dialog, [hidden], template, .no-print')) continue;
    const s = getComputedStyle(e); if (s.display === 'none' || s.visibility === 'hidden') continue;
    if (e.tagName === 'table') { add(e.getBoundingClientRect()); } else add(e.getBoundingClientRect());
  }
  if (!rects.length) return null;
  const y0 = Math.min(...rects.map(r => r[2])), y1 = Math.max(...rects.map(r => r[3]));
  const BAND = 40; let bands = 0, rightEmpty = 0, midGap = 0;
  for (let y = y0; y < y1; y += BAND) {
    const row = rects.filter(r => r[3] > y && r[2] < y + BAND).sort((a, b) => a[0] - b[0]);
    if (!row.length) continue; bands++;
    const maxR = Math.max(...row.map(r => r[1]));
    if (aR - maxR > aW * 0.4) rightEmpty++;
    let reach = row[0][1], gap = 0;
    for (const r of row.slice(1)) { gap = Math.max(gap, r[0] - reach); reach = Math.max(reach, r[1]); }
    if (gap > aW * 0.3) midGap++;
  }
  return { aW: Math.round(aW), h: Math.round(y1 - y0), bands, rightEmpty, midGap, fr: +(rightEmpty / bands).toFixed(2), fm: +(midGap / bands).toFixed(2) };
})()`;

const res = [];
const EXPR = process.env.MODE === 'ink' ? INK : MEASURE;
let done = 0;
const worker = async queue => {
  for (;;) {
    const p = queue.shift(); if (!p) return;
    const { result: { targetId } } = await send('Target.createTarget', { url: 'about:blank' });
    const { result: { sessionId } } = await send('Target.attachToTarget', { targetId, flatten: true });
    await send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: false }, sessionId);
    await send('Page.enable', {}, sessionId);
    const loaded = new Promise(r => { const l = m => { if (m.sessionId === sessionId && m.method === 'Page.loadEventFired') { listeners.splice(listeners.indexOf(l), 1); r(); } }; listeners.push(l); setTimeout(r, 12000); });
    await send('Page.navigate', { url: base + encodeURI(p) + (process.env.QS || '') }, sessionId);
    await loaded; await sleep(350);
    const styled = async () => (await send('Runtime.evaluate', { expression: "getComputedStyle(document.querySelector('.app__content')||document.body).boxSizing==='border-box' && !!document.querySelector('link[href*=\"aviv.css\"]')?.sheet", returnByValue: true }, sessionId)).result?.result?.value;
    if (!(await styled())) { await send('Page.reload', {}, sessionId); await sleep(3000); if (!(await styled())) { console.error('no styles', p); await send('Target.closeTarget', { targetId }); continue; } }
    const r = await Promise.race([send('Runtime.evaluate', { expression: EXPR, returnByValue: true }, sessionId), sleep(30000).then(() => null)]);
    const v = r?.result?.result?.value;
    res.push({ page: p, ...(v || { none: true }) });
    await send('Target.closeTarget', { targetId });
    if (++done % 100 === 0) console.error(done + ' / ' + paths.length);
  }
};
console.error("paths", paths.length);
const q = paths.slice();
await Promise.all(Array.from({ length: Number(conc) }, () => worker(q)));
fs.writeFileSync(outFile, JSON.stringify(res, null, 1));
const bad = res.filter(x => !x.none && (x.bL > 40 && x.bR > 40));
console.log('pages', res.length, 'with side blank >40px:', bad.length);
chrome.kill(); process.exit(0);
