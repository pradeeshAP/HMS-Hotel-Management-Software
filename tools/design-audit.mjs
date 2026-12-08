// tools/design-audit.mjs – measures seven design faults on every page, with every tab, add panel and pop-up opened in turn
// (headless Chrome, Node 22+, no packages). Read-only.
//   clip      text that runs past the edge of its box
//   cut       a field whose value or chosen option is wider than the field
//   escape    a box that sticks out of the box around it
//   touch     two boxes / a button and a box one above the other with less than 8 px between them
//   top       a panel of form fields whose content starts under 16 px from its top edge
//   blank     a boxed strip of two or more items that leaves over 30 % of its width empty
//   stack     a value + unit pair (input + select) stacked in two rows instead of one
//   orphan    a row of form fields that leaves over 22 % of the form's width empty beside its last field
//   ring      a card whose 1 px outline is cut off by a scroll box around it
// usage: serve the project (python -m http.server 5501), then
//   node tools/design-audit.mjs http://127.0.0.1:5501 1440x900 8 out.json [pathPrefix]
// With 1700 pages at 30 stylesheets each python's http.server falls behind (unstyled pages): tools/fast-serve.mjs 5533 keeps up.
// out.json groups the faults by check + class so that one CSS rule shows up as one line, with sample pages.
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

// runs inside the page; returns [{check, sig, detail, state}]
const MEASURE = String.raw`(() => {
  const out = new Map();
  const cls = el => { if (!el || !el.tagName) return ''; const k = (el.getAttribute('class') || '').trim().split(/\s+/).filter(Boolean).slice(0, 2).join('.'); return el.tagName.toLowerCase() + (k ? '.' + k : ''); };
  const add = (check, el, other, detail, state) => { const sig = check + ' | ' + cls(el) + ' < ' + cls(other || el.parentElement); if (!out.has(sig)) out.set(sig, { check, sig, detail, state, n: 0 }); out.get(sig).n++; };
  const seen = new WeakSet();
  const canvas = document.createElement('canvas').getContext('2d');
  const hasRing = cs => /(^|,\s*)rgba?\([^)]*\)\s0px\s0px\s0px\s[1-9]/.test(cs.boxShadow) || /0px 0px 0px [1-9]\S* (?!inset)/.test(cs.boxShadow) && !/inset/.test(cs.boxShadow.split(',').find(s => /0px 0px 0px [1-9]/.test(s)) || '');
  const hasInsetRing = cs => /inset/.test(cs.boxShadow) && /0px 0px 0px [1-9]/.test(cs.boxShadow);
  const hasBorder = cs => ['Top','Right','Bottom','Left'].filter(s => parseFloat(cs['border'+s+'Width']) > 0 && cs['border'+s+'Style'] !== 'none' && !/rgba\(\d+, \d+, \d+, 0\)|transparent/.test(cs['border'+s+'Color'])).length >= 3;
  const hasFill = cs => { const b = cs.backgroundColor; return b && !/rgba\(\d+, \d+, \d+, 0\)|transparent/.test(b) && b !== 'rgb(255, 255, 255)'; };
  const isBox = (el, cs) => { cs = cs || getComputedStyle(el); return hasRing(cs) || hasInsetRing(cs) || hasBorder(cs) || (hasFill(cs) && parseFloat(cs.borderRadius) > 0); };
  const shown = (el, cs) => { cs = cs || getComputedStyle(el); if (cs.display === 'none' || cs.visibility === 'hidden' || +cs.opacity === 0) return false; const r = el.getBoundingClientRect(); return r.width > 2 && r.height > 2; };
  const skipTag = /^(SCRIPT|STYLE|OPTION|OPTGROUP|DATALIST|SVG|USE|PATH|TEMPLATE|TITLE)$/i;

  const run = (root, state) => {
    const all = [root, ...root.querySelectorAll('*')].filter(el => !skipTag.test(el.tagName) && !el.closest('svg') && !seen.has(el) && shown(el) && !el.closest('.sr-only'));
    for (const el of all) {
      seen.add(el);
      const cs = getComputedStyle(el), r = el.getBoundingClientRect();
      const tag = el.tagName;

      // ── field value wider than the field
      if ((tag === 'INPUT' && /^(text|email|tel|url|search|number|date|)$/.test(el.type)) || tag === 'SELECT') {
        const txt = tag === 'SELECT' ? (el.selectedOptions[0]?.text || '') : (el.value || el.placeholder || '');
        if (txt && el.type !== 'date') {
          canvas.font = cs.fontWeight + ' ' + cs.fontSize + ' ' + cs.fontFamily;
          const room = el.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
          const need = canvas.measureText(txt).width;
          if (room > 0 && need > room + 2 && !el.matches('.hsearch__input')) add('cut', el, el.closest('.field') || el.parentElement, txt.slice(0, 50) + ' need ' + Math.round(need) + ' room ' + Math.round(room), state);
        }
      }

      // ── clipped or escaping text
      for (const n of el.childNodes) {
        if (n.nodeType !== 3 || !n.nodeValue.trim()) continue;
        const g = document.createRange(); g.selectNodeContents(n);
        const t = g.getBoundingClientRect();
        if (!t.width) continue;
        if (cs.textOverflow === 'ellipsis') continue;
        for (let p = el, d = 0; p && p !== document.body && d < 7; p = p.parentElement, d++) {
          const pc = getComputedStyle(p);
          if (/auto|scroll/.test(pc.overflowX)) break;
          if (isBox(p, pc) || /hidden|clip/.test(pc.overflowX)) {
            const b = p.getBoundingClientRect();
            if (t.right > b.right + 1.5 || t.left < b.left - 1.5) { add('clip', el, p, n.nodeValue.trim().slice(0, 50) + ' over by ' + Math.round(Math.max(t.right - b.right, b.left - t.left)), state); }
            break;
          }
        }
      }

      const box = isBox(el, cs);

      // ── a box sticking out of the box around it
      if (box && cs.position !== 'absolute' && cs.position !== 'fixed') {
        for (let p = el.parentElement, d = 0; p && p !== document.body && d < 6; p = p.parentElement, d++) {
          const pc = getComputedStyle(p);
          if (/auto|scroll/.test(pc.overflowX)) break;
          if (isBox(p, pc)) {
            const b = p.getBoundingClientRect();
            if (r.right > b.right + 1.5 || r.left < b.left - 1.5) add('escape', el, p, 'over by ' + Math.round(Math.max(r.right - b.right, b.left - r.left)), state);
            break;
          }
        }
      }

      // ── outline cut off by a scroll / clip box
      if (hasRing(cs) && !el.closest('table') && cs.position !== 'fixed') {
        const m = cs.boxShadow.match(/0px 0px 0px ([\d.]+)px/);
        const sp = m ? parseFloat(m[1]) : 1;
        for (let p = el.parentElement, d = 0; p && p !== document.body && d < 8; p = p.parentElement, d++) {
          const pc = getComputedStyle(p);
          if (pc.overflowX === 'visible' && pc.overflowY === 'visible') continue;
          if (p === document.documentElement || p.classList.contains('app__content')) break;
          const b = p.getBoundingClientRect();
          const bl = b.left + p.clientLeft, br = bl + p.clientWidth;
          const sides = [r.left - bl < sp - .1 && 'left', br - r.right < sp - .1 && 'right'].filter(Boolean);
          // a scroller that really holds wider content (tables, tab strips) is fine
          if (sides.length && p.scrollWidth <= p.clientWidth + 1) add('ring', el, p, sides.join('+'), state);
          break;
        }
      }

      // ── content too near the top edge of a panel
      if (box && r.height >= 56 && r.width >= 240 && !/^(TD|TH|TR|TABLE|INPUT|SELECT|TEXTAREA|BUTTON|A|LABEL)$/.test(tag)) {
        let top = Infinity, left = Infinity;
        for (const c of el.querySelectorAll('label, input, select, textarea, button, h1, h2, h3, h4, h5, p, .btn, .field__label, li, dt, strong, b')) {
          if (c.closest('.sr-only') || !shown(c)) continue;
          const cr = c.getBoundingClientRect();
          if (cr.top - r.top < top) { top = cr.top - r.top; }
          if (cr.left - r.left < left) left = cr.left - r.left;
        }
        // only panels of form fields: banners and button bars carry their own rhythm
        const firstCtl = el.querySelector('input:not([type=hidden]):not([type=checkbox]):not([type=radio]), select, textarea, .field__label');
        if (firstCtl && top !== Infinity && top >= 2 && top < 16 && r.height >= 76 && !el.matches('.fd-banner, .fd-formfoot, .s-note, .hr-save, .hr-bar-btn') && el.querySelector('.field__label, label.field')) add('top', el, null, 'top ' + Math.round(top) + ' side ' + Math.round(left), state);
      }

      // ── boxed strip with a lot of blank on the right
      if (box && r.width >= 560 && r.height <= 140 && !/^(TD|TH|TR|TABLE|TBODY|THEAD|INPUT|SELECT|TEXTAREA|FORM)$/.test(tag)) {
        const inner = [...el.children].filter(c => shown(c));
        const row = inner.length === 1 && inner[0].children.length >= 2 ? [...inner[0].children].filter(c => shown(c)) : inner;
        if (row.length >= 2 && row.every(c => { const a = c.getBoundingClientRect(), f = row[0].getBoundingClientRect(); return a.top < f.bottom && a.bottom > f.top || row.length > 4; })) {
          let right = 0;
          for (const c of row) { const g = document.createRange(); g.selectNodeContents(c); right = Math.max(right, g.getBoundingClientRect().right, getComputedStyle(c).backgroundColor !== 'rgba(0, 0, 0, 0)' || isBox(c) ? c.getBoundingClientRect().right : 0); }
          const blank = (r.right - right) / r.width;
          if (blank > .3) add('blank', el, null, 'blank ' + Math.round(blank * 100) + '% of ' + Math.round(r.width), state);
        }
      }

      // ── value + unit stacked
      if (!/^(TD|TH|TR|TBODY|TABLE)$/.test(tag)) {
        const kids = [...el.children].filter(c => shown(c) && !c.classList.contains('sr-only'));
        const ctl = kids.filter(c => /^(INPUT|SELECT)$/.test(c.tagName) && c.type !== 'checkbox' && c.type !== 'radio' && c.type !== 'hidden');
        if (ctl.length === 2 && kids.length === 2) {
          const [a, b] = ctl.map(c => c.getBoundingClientRect());
          if (b.top >= a.bottom - 1 && Math.abs(a.left - b.left) < 4) add('stack', el, null, ctl.map(c => c.name || c.id).join(' + '), state);
        }
      }

      // ── form row with a lone field and empty space beside it
      const flds = [...el.children].filter(c => c.classList.contains('field') && shown(c));
      if (flds.length >= 1 && r.width > 300 && [...el.children].filter(c => shown(c) && !c.matches('.sr-only')).length >= 2 && /grid|flex/.test(cs.display)) {
        const rows = new Map();
        for (const c of [...el.children].filter(c => shown(c) && !/absolute|fixed/.test(getComputedStyle(c).position))) { const k = Math.round(c.getBoundingClientRect().top); if (!rows.has(k)) rows.set(k, []); rows.get(k).push(c); }
        if (rows.size >= 1) for (const row of rows.values()) {
          if (!row.some(c => c.classList.contains('field'))) continue;
          const right = Math.max(...row.map(c => c.getBoundingClientRect().right));
          const blank = (r.right - parseFloat(cs.paddingRight) - right) / r.width;
          if (blank > .22) { add('orphan', el, null, Math.round(blank * 100) + '% empty beside: ' + row.map(c => (c.querySelector('label, .field__label')?.textContent || '').trim().slice(0, 18)).join(', '), state); }
        }
      }

      // ── touching neighbours
      if (cs.display !== 'inline' && cs.display !== 'contents' && !/^(TR|TBODY|THEAD|TABLE|UL|OL)$/.test(tag) && !el.closest('table')) {
        const kids = [...el.children].filter(c => !skipTag.test(c.tagName) && !c.classList.contains('sr-only') && !/absolute|fixed/.test(getComputedStyle(c).position) && shown(c));
        const edge = (c, side) => {
          const cr = c.getBoundingClientRect();
          if (isBox(c) || c.matches('.btn, button, table')) return cr[side];
          let best = null;
          for (const d of c.querySelectorAll('.btn, button, input:not([type=checkbox]):not([type=radio]), select, textarea, table, .card, .s-scroll')) {
            if (!shown(d) || /absolute|fixed/.test(getComputedStyle(d).position) || d.closest('.sr-only')) continue;
            const v = d.getBoundingClientRect()[side];
            if (side === 'bottom' ? (best === null || v > best) : (best === null || v < best)) best = v;
          }
          return best !== null && Math.abs(best - cr[side]) < 3 ? best : null;
        };
        for (let i = 0; i + 1 < kids.length; i++) {
          const a = kids[i], b = kids[i + 1];
          const ar = a.getBoundingClientRect(), br = b.getBoundingClientRect();
          if (br.top < ar.top + ar.height * .6) continue;            // same row
          if (Math.min(ar.right, br.right) - Math.max(ar.left, br.left) < 20) continue;
          const ae = edge(a, 'bottom'), be = edge(b, 'top');
          if (ae === null || be === null) continue;
          const gap = be - ae;
          if (gap < 7.5 && gap > -60) add('touch', a, b, 'gap ' + Math.round(gap), state);
        }
      }
    }
  };

  const main = document.querySelector('.app__content') || document.body;
  document.querySelectorAll('input.add-sw').forEach(c => { c.checked = true; });
  main.querySelectorAll('details').forEach(d => { if (!d.closest('.s-more') && !/menu|dd|more|pick|cal/i.test(d.className)) d.open = true; });
  run(main, 'page');
  // every tab of every radio group
  const radios = [...main.querySelectorAll('input[type=radio]')].filter(x => !x.closest('.field, .modal, label, .fd-multi, td')).slice(0, 24);
  for (const x of radios) { x.checked = true; run(main, 'radio ' + (x.id || x.name)); }
  // every pop-up
  const mods = [...main.querySelectorAll('.modal[id]')].slice(0, 40);
  for (const m of mods) { location.hash = m.id; run(m, 'popup ' + m.id); }
  return [...out.values()];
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
      if (e.samples.length < 4) e.samples.push({ page: p, state: f.state, detail: f.detail });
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
