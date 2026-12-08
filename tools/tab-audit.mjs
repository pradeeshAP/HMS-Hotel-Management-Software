// tools/tab-audit.mjs – finds tab bars whose picked tab is built differently from the other tabs (headless Chrome, read-only)
//   height  tabs of one bar have different heights     top   tabs of one bar do not start on the same line
//   fill    the other tabs are tiles but the picked one has no fill      radius  corner radius differs
//   line    the picked tab carries an underline bar while the others are tiles
// usage: node tools/fast-serve.mjs 5533, then  node tools/tab-audit.mjs http://127.0.0.1:5533 1440x900 8 out.json [pathPrefix]
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const [base, sizeArg = '1440x900', conc = '8', outFile = 'design-audit.json', prefix = ''] = process.argv.slice(2);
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

const PORT = 9500 + Math.floor(Math.random() * 90);
const profile = (process.env.TEMP || '/tmp') + '/aviv-design-audit-' + PORT;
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

// runs inside the page
const MEASURE = String.raw`(() => {
  const out = [];
  const code = document.body.getAttribute('data-code') || '';
  const groups = document.querySelectorAll('.stabs__list, .ltabs__list, .pq-tabs, .hv, .hv__g, [role=tablist]');
  const cls = el => (el.getAttribute('class') || '').trim().split(/\s+/).filter(Boolean).slice(0, 2).join('.') || el.tagName.toLowerCase();
  for (const g of groups) {
    const gr = g.getBoundingClientRect(); if (gr.width < 40 || gr.height < 10) continue;
    const items = [...g.children].filter(c => { const r = c.getBoundingClientRect(); const cs = getComputedStyle(c); return r.width > 10 && r.height > 10 && cs.display !== 'none' && cs.position !== 'absolute' && !['INPUT','STYLE','SCRIPT'].includes(c.tagName); });
    if (items.length < 2) continue;
    let picked = -1;
    const stabs = g.closest('.stabs');
    if (stabs && g.classList.contains('stabs__list')) {
      const ins = [...stabs.querySelectorAll(':scope > input[type=radio]')]; picked = ins.findIndex(i => i.checked);
    } else picked = items.findIndex(c => c.matches('[aria-current], [aria-selected=true], .is-on, .on, .active, .is-active, .is-current'));
    const info = items.map(c => { const r = c.getBoundingClientRect(), cs = getComputedStyle(c); const af = getComputedStyle(c, '::after');
      const solid = !/rgba\(0, 0, 0, 0\)|transparent/.test(cs.backgroundColor) || cs.backgroundImage !== 'none';
      const line = af.content !== 'none' && af.position === 'absolute' && parseFloat(af.height) <= 4 && parseFloat(af.height) > 0 && parseFloat(af.width) > 12;
      return { top: Math.round(r.top), h: Math.round(r.height), rad: cs.borderTopLeftRadius, solid, shadow: cs.boxShadow !== 'none', line, txt: (c.textContent || '').trim().slice(0, 18) }; });
    const sig = c => c + ' | ' + cls(g) + ' | ' + code;
    const hs = info.map(i => i.h); if (Math.max(...hs) - Math.min(...hs) > 2) out.push({ check: 'height', sig: sig('height'), detail: info.map(i => i.txt + ':' + i.h).join(', '), state: '' });
    const rows = info.filter(i => Math.abs(i.top - info[0].top) < 20); const ts = rows.map(i => i.top);
    if (Math.max(...ts) - Math.min(...ts) > 1) out.push({ check: 'top', sig: sig('top'), detail: rows.map(i => i.txt + ':' + i.top).join(', '), state: '' });
    if (picked >= 0 && info.length > 1) {
      const others = info.filter((_, k) => k !== picked); const p = info[picked];
      const tiles = others.filter(o => o.solid || o.shadow).length;
      if (tiles >= Math.ceil(others.length / 2) && !p.solid) out.push({ check: 'fill', sig: sig('fill'), detail: 'picked "' + p.txt + '" has no fill', state: '' });
      if (tiles >= Math.ceil(others.length / 2) && p.line) out.push({ check: 'line', sig: sig('line'), detail: 'picked "' + p.txt + '" has underline bar', state: '' });
      const rs = new Set(info.map(i => i.rad)); if (rs.size > 1) out.push({ check: 'radius', sig: sig('radius'), detail: [...rs].join(' / '), state: '' });
    }
  }
  return out.map(o => ({ ...o, n: 1 }));
})()`;

const results = new Map();
let done = 0;
const worker = async queue => {
  for (;;) {
    const p = queue.shift();
    if (!p) return;
    const { result: { targetId } } = await send('Target.createTarget', { url: 'about:blank' });
    const { result: { sessionId } } = await send('Target.attachToTarget', { targetId, flatten: true });
    await send('Emulation.setDeviceMetricsOverride', { width: W, height: H, deviceScaleFactor: 1, mobile: false }, sessionId);
    await send('Page.enable', {}, sessionId);
    const loaded = new Promise(r => { const l = m => { if (m.sessionId === sessionId && m.method === 'Page.loadEventFired') { listeners.splice(listeners.indexOf(l), 1); r(); } }; listeners.push(l); setTimeout(r, 12000); });
    await send('Page.navigate', { url: base + encodeURI(p) }, sessionId);
    await loaded; await sleep(350);
    // a page whose stylesheets did not arrive gives nonsense: reload it once, then report it
    const styled = async () => (await send('Runtime.evaluate', { expression: "getComputedStyle(document.querySelector('.app__content')||document.body).boxSizing==='border-box' && !!document.querySelector('link[href*=\"aviv.css\"]')?.sheet", returnByValue: true }, sessionId)).result?.result?.value;
    if (!(await styled())) { await send('Page.reload', {}, sessionId); await sleep(4000); if (!(await styled())) { console.error('no styles', p); await send('Target.closeTarget', { targetId }); continue; } }
    const res = await Promise.race([send('Runtime.evaluate', { expression: MEASURE, returnByValue: true }, sessionId), sleep(45000).then(() => null)]);
    const v = res?.result?.result?.value;
    if (!v) console.error('no result', p, JSON.stringify(res?.result?.exceptionDetails?.exception?.description || '').slice(0, 200));
    for (const f of v || []) {
      if (!results.has(f.sig)) results.set(f.sig, { check: f.check, sig: f.sig, pages: 0, n: 0, samples: [] });
      const e = results.get(f.sig); e.pages++; e.n += f.n;
      if (e.samples.length < 80) e.samples.push({ page: p, state: f.state, detail: f.detail });
    }
    await send('Target.closeTarget', { targetId });
    if (++done % 100 === 0) console.error(done + ' / ' + paths.length);
  }
};
const q = paths.slice();
await Promise.all(Array.from({ length: Number(conc) }, () => worker(q)));
const list = [...results.values()].sort((a, b) => a.check.localeCompare(b.check) || b.pages - a.pages);
fs.writeFileSync(outFile, JSON.stringify(list, null, 1));
const tally = {}; for (const x of list) { tally[x.check] = tally[x.check] || { groups: 0, pages: 0 }; tally[x.check].groups++; tally[x.check].pages += x.pages; }
console.log(paths.length + ' pages', JSON.stringify(tally));
chrome.kill(); process.exit(0);
