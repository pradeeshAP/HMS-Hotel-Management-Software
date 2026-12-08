// tools/add-option-scan.mjs – lists every list (table) on the given pages and whether a way to add a new entry sits with it (headless Chrome, Node 22+). Read-only.
// usage: serve the project (node tools/fast-serve.mjs 5533), then
//   node tools/add-option-scan.mjs http://127.0.0.1:5533 out.json setup            (folders ending in -setup + setup/)
//   node tools/add-option-scan.mjs http://127.0.0.1:5533 out.json all              (every page)
// A list counts as covered if its tab panel / section / card has an Add / New control, or the page has one list and the header has one,
// or an Add control in the header names words of the list's title. Everything else is printed for review.
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const [base, outFile = 'add-scan.json', scope = 'setup'] = process.argv.slice(2);
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SKIP = new Set(['docs', 'PMS_Claude_Code_Build_Prompts', 'tools', 'dev-tools', 'node_modules', '.git', 'assets', 'css', 'js', '.claude', '.vscode']);
function pages(dir, rel = '') {
  const out = [];
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    if (!rel && SKIP.has(e.name)) continue;
    if (!rel && scope === 'setup' && e.isDirectory() && !(e.name === 'setup' || e.name.endsWith('-setup'))) continue;
    const r = rel + '/' + e.name;
    if (e.isDirectory()) out.push(...pages(path.join(dir, e.name), r));
    else if (e.name.endsWith('.html') && rel) out.push(r.endsWith('/index.html') ? r.slice(0, -10) : r);
  }
  return out;
}
const paths = pages(ROOT);
const PORT = 9600 + Math.floor(Math.random() * 90);
const chrome = spawn('C:/Program Files/Google/Chrome/Application/chrome.exe', ['--headless=new', '--disable-gpu', `--remote-debugging-port=${PORT}`, '--user-data-dir=' + (process.env.TEMP || '/tmp') + '/aviv-add-scan-' + PORT, '--no-first-run', 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let ver; for (let i = 0; i < 50; i++) { try { ver = await (await fetch(`http://127.0.0.1:${PORT}/json/version`)).json(); break; } catch { await sleep(200); } }
const ws = new WebSocket(ver.webSocketDebuggerUrl); await new Promise(r => ws.addEventListener('open', r));
let id = 0; const pending = new Map();
ws.addEventListener('message', e => { const m = JSON.parse(e.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); } });
const send = (method, params = {}, sessionId) => new Promise(res => { const i = ++id; pending.set(i, res); ws.send(JSON.stringify({ id: i, method, params, sessionId })); });

const MEASURE = String.raw`(() => {
  const main = document.querySelector('main') || document.body;
  const txt = n => (n.textContent || '').replace(/\s+/g, ' ').trim();
  const isAdd = /^(\+\s*)?(add|new|create|upload|import)\b/i;
  const controls = n => [...n.querySelectorAll('a, button, label, summary')].filter(a => !a.closest('.modal') && !a.closest('thead') && isAdd.test(txt(a))).map(txt);
  const header = main.querySelector('.page-header');
  const hdr = header ? controls(header) : [];
  const out = [];
  const seen = new Set();
  const tables = [...main.querySelectorAll('table')].filter(t => !t.closest('.modal') && !t.parentElement.closest('table') && t.querySelectorAll('tbody > tr').length >= 2);
  for (const t of tables) {
    const panel = t.closest('.stabs__panel, section, .card, article') || t.parentElement;
    if (seen.has(panel)) continue;
    seen.add(panel);
    const h = panel.querySelector('h1,h2,h3,h4,.fd-sec__title');
    const title = (panel.getAttribute('aria-label') || (h && txt(h)) || (t.caption && txt(t.caption)) || '').slice(0, 70);
    out.push({ title, code: panel.dataset.code || t.dataset.code || '', rows: t.querySelectorAll('tbody > tr').length,
      heads: [...t.querySelectorAll('thead th')].slice(0, 5).map(x => txt(x).slice(0, 14)),
      inside: controls(panel).slice(0, 2), panelRows: 0, editable: !!t.querySelector('tbody input:not([type=checkbox]):not([type=radio]), tbody select') });
  }
  return { code: document.body.dataset.code || document.body.dataset.screen || '', hdr, lists: out };
})()`;

const all = []; const q = paths.slice();
const worker = async () => {
  for (;;) {
    const p = q.shift(); if (!p) return;
    const { result: { targetId } } = await send('Target.createTarget', { url: 'about:blank' });
    const { result: { sessionId } } = await send('Target.attachToTarget', { targetId, flatten: true });
    await send('Page.enable', {}, sessionId);
    await send('Page.navigate', { url: base + encodeURI(p) }, sessionId);
    await sleep(700);
    const v = (await send('Runtime.evaluate', { expression: MEASURE, returnByValue: true }, sessionId)).result?.result?.value;
    if (v) all.push({ page: p, ...v });
    await send('Target.closeTarget', { targetId });
  }
};
await Promise.all(Array.from({ length: 6 }, worker));
all.sort((a, b) => a.page.localeCompare(b.page));
fs.writeFileSync(outFile, JSON.stringify(all, null, 1));
const words = s => s.toLowerCase().replace(/^(\+\s*)?(add|new|create)\s+/, '').split(/[^a-z]+/).filter(w => w.length > 3).map(w => w.replace(/s$/, ''));
let miss = 0;
for (const pg of all) {
  for (const l of pg.lists) {
    if (l.inside.length) continue;
    const named = pg.hdr.some(a => words(a).some(w => l.title.toLowerCase().includes(w)));
    if (named || (pg.lists.length === 1 && pg.hdr.length)) continue;
    miss++;
    console.log(`${pg.page.replace(/^\/[^/]+\//, '').slice(0, 44)} | ${l.title.slice(0, 40)} | ${l.rows} | ${l.editable ? 'edit' : 'read'} | ${l.heads.join(',').slice(0, 46)} | H: ${pg.hdr.join(';').slice(0, 40)}`);
  }
}
console.log(all.length + ' pages, ' + all.reduce((n, p) => n + p.lists.length, 0) + ' lists, ' + miss + ' with no add option');
chrome.kill(); process.exit(0);
