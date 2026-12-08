// tools/screenshot-all.mjs – screenshots of EVERY screen of the project, sorted into one folder per module.
//   node tools/screenshot-all.mjs [--out <dir>] [--conc 4] [--only <url-prefix,url-prefix>] [--force] [--finalize]
// For every HTML page (headless Chrome, 1440 x 900):
//   page.png            the whole page
//   tabs/               every tab of the page (radio tabs, .stabs)
//   panels/             in-page panels opened by a button-like label (Add form, Filter panel ...)
//   popups/             every pop-up / side drawer (:target), plus the tabs inside it
//   sections/           in-page record views opened by a hash link (e.g. one reservation of RS-07) + their tabs
//   <module>/_shell/    top-bar menus (property, + New, notifications, user), the phone menu and the help panel (once per module)
// Writes <out>/_manifest.jsonl (resumable) and, at the end, <out>/INDEX.md and <out>/index.csv.
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const argv = process.argv.slice(2);
const opt = (n, d) => { const i = argv.indexOf('--' + n); return i < 0 ? d : (argv[i + 1] && !argv[i + 1].startsWith('--') ? argv[i + 1] : true); };
const OUT = path.resolve(opt('out', path.join(ROOT, '..', 'live screens_SCREENSHOTS')));
const CONC = Number(opt('conc', 4));
const ONLY = opt('only', '') ? String(opt('only', '')).split(',') : [];
const FORCE = !!opt('force', false);
const VTABS = !!opt('vtabs', false);        // also capture the tabs of every record view (RS-07 has 128 records x 9 tabs)
const TABS_ONLY = !!opt('tabs-only', false); // second pass: only the tabs of the record views
const FINALIZE = !!opt('finalize', false);
const W = 1440, H = 900, MAXH = 16000;

const MODULES = [
  ['common', '00 Common (CM)'], ['setup', '01 Reservation Setup (RSS)'], ['reservation', '02 Reservation (RS)'],
  ['front-desk-setup', '03 Front Desk Setup (FDS)'], ['front-desk', '04 Front Desk (FD)'],
  ['housekeeping-setup', '05 Housekeeping Setup (HKS)'], ['housekeeping', '06 Housekeeping (HK)'],
  ['laundry-setup', '07 Laundry Setup (LAS)'], ['laundry', '08 Laundry (LA)'],
  ['minibar-setup', '09 Minibar Setup (MBS)'], ['minibar', '10 Minibar (MB)'],
  ['linen-and-amenities-setup', '11 Linen and Amenities Setup (LNS)'], ['linen-and-amenities', '12 Linen and Amenities (LN)'],
  ['lost-and-found-setup', '13 Lost and Found Setup (LFS)'], ['lost-and-found', '14 Lost and Found (LF)'],
  ['engineering-setup', '15 Engineering Setup (MTS)'], ['engineering-and-maintenance', '16 Engineering and Maintenance (MT)'],
  ['restaurant-pos-setup', '17 Restaurant POS Setup (RTS)'], ['restaurant-pos', '18 Restaurant POS (RT)'],
  ['kitchen-display-setup', '19 Kitchen Display Setup (KTS)'], ['kitchen-display', '20 Kitchen Display (KT)'],
  ['banquets-and-events-setup', '21 Banquets and Events Setup (BQS)'], ['banquets-and-events', '22 Banquets and Events (BQ)'],
  ['purchase-setup', '23 Purchase Setup (PRS)'], ['purchase', '24 Purchase (PR)'],
  ['stores-setup', '25 Stores Setup (STS)'], ['stores-and-inventory', '26 Stores and Inventory (ST)'],
  ['cost-control-setup', '27 Cost Control Setup (CCS)'], ['cost-control', '28 Cost Control (CC)'],
  ['finance-setup', '29 Finance Setup (FNS)'], ['receivables-payables-and-banking', '30 Receivables, Payables and Banking (FN)'],
  ['general-ledger-setup', '31 General Ledger Setup (ACS)'], ['general-ledger', '32 General Ledger (AC)'],
  ['tax-setup', '33 Tax Setup (TXS)'], ['tax-and-compliance', '34 Tax and Compliance (TX)'],
  ['hr-and-payroll-setup', '35 HR and Payroll Setup (HRS)'], ['hr-and-payroll', '36 HR and Payroll (HR)'],
  ['revenue-management-setup', '37 Revenue Management Setup (RVS)'], ['revenue-management', '38 Revenue Management (RV)'],
  ['dashboards-and-approvals-setup', '39 Dashboards and Approvals Setup (DAS)'], ['dashboards-and-approvals', '40 Dashboards and Approvals (DA)'],
  ['analytics-and-reports-setup', '41 Analytics and Reports Setup (ANS)'], ['analytics-and-reports', '42 Analytics and Reports (AN)'],
  ['mis-and-budgeting-setup', '43 MIS and Budgeting Setup (MSS)'], ['mis-and-budgeting', '44 MIS and Budgeting (MS)'],
  ['owner-app-and-multi-property-setup', '45 Owner App Setup (OWS)'], ['owner-app-and-multi-property', '46 Owner App and Multi-property (OW)'],
  ['user-and-access-management', '47 User and Access Management (LG)'], ['property-administration', '48 Property Administration (AD)'],
  ['integrations', '49 Integrations (IN)'], ['system-and-audit', '50 System and Audit (SY)'],
  ['dev-tools', '51 Dev Tools'], ['(root)', '99 Project root'],
];
const MOD = new Map(MODULES);
const SKIP = new Set(['docs', 'PMS_Claude_Code_Build_Prompts', 'tools', 'node_modules', '.git', 'assets', 'css', 'js', '.claude', '.vscode']);

// ---------- pages ----------
function walk(dir, rel, o) {
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    const r = rel ? rel + '/' + e.name : e.name;
    if (e.isDirectory()) { if (!rel && SKIP.has(e.name)) continue; walk(path.join(dir, e.name), r, o); }
    else if (e.name.endsWith('.html')) o.push(r);
  }
}
function listPages() {
  const files = []; walk(ROOT, '', files);
  files.sort();
  return files.map(f => {
    const parts = f.split('/');
    const mod = parts.length === 1 ? '(root)' : parts[0];
    const fileName = parts[parts.length - 1].replace(/\.html$/, '');
    const screenParts = parts.slice(1, -1);
    const url = '/' + (fileName === 'index' ? parts.slice(0, -1).join('/') + (parts.length > 1 ? '/' : '') : f);
    return { f, mod, screenParts, file: fileName, url };
  }).filter(p => !ONLY.length || ONLY.some(o => p.url.startsWith(o)));
}
const prettyScreen = parts => {
  if (!parts.length) return '_module-root';
  return parts.map((s, i) => {
    const m = /^([a-z]{1,4}-[a-z]?\d+[a-z]?)-(.+)$/.exec(s);
    if (!m || i) return s;
    const ACR = new Set(['gst', 'hsn', 'sac', 'tds', 'tcs', 'hr', 'gl', 'pos', 'kot', 'ota', 'crs', 'kpi', 'mis', 'api', 'sms', 'pdf', 'csv', 'rs', 'fd', 'rss', 'cm', 'ui', 'ap', 'ar', 'ess', 'pf', 'esi', 'pt', 'lwf', 'tax', 'ev']);
    ACR.delete('tax');
    return m[1].toUpperCase() + ' ' + m[2].split('-').map(w => ACR.has(w) ? w.toUpperCase() : w[0].toUpperCase() + w.slice(1)).join(' ');
  }).join(' - ');
};
const safe = (s, n = 90) => String(s).replace(/[\\/:*?"<>|\r\n\t]+/g, '_').replace(/\s+/g, ' ').replace(/^\.+/, '').trim().slice(0, n) || 'x';

// ---------- in-page helpers (injected as source) ----------
function pageInit() {
  const GLOBAL_PV = new Set(['pv-prop', 'pv-new', 'pv-notif', 'pv-user']);
  const lab = r => {
    let t = r.getAttribute('aria-label') || '';
    if (!t && r.id) {
      const l = document.querySelector('label[for="' + CSS.escape(r.id) + '"]');
      if (l) { const c = l.cloneNode(true); c.querySelectorAll('.stabs__n').forEach(x => x.remove()); t = c.textContent.replace(/\s+/g, ' ').trim(); }
    }
    return t;
  };
  window.__done = new Set();
  window.__z = {
    height: () => Math.max(document.documentElement.scrollHeight, document.body ? document.body.scrollHeight : 0),
    targets: () => {
      const ids = new Set();
      for (const a of document.querySelectorAll('a[href^="#"]')) {
        let id = a.getAttribute('href').slice(1);
        try { id = decodeURIComponent(id); } catch { /* keep */ }
        if (id && id !== 'main' && id !== 'top' && !/^(zt-|hn-)/.test(id)) ids.add(id);
      }
      for (const e of document.querySelectorAll('.modal[id], dialog[id], [role="dialog"][id], [aria-modal="true"][id]')) ids.add(e.id);
      for (const e of document.querySelectorAll('.va[id]')) ids.add(e.id);
      const o = [];
      for (const id of ids) { const el = document.getElementById(id); if (el && !el.closest('[popover]')) o.push({ id, vis: window.__z.state(id).vis, record: el.classList.contains('va') }); }
      return o;
    },
    state: id => {
      const el = document.getElementById(id);
      if (!el) return null;
      if (el.classList.contains('va')) { // record view chosen by #id (.variants > .variant.v-<id>)
        const v = el.closest('.variants') && el.closest('.variants').querySelector(':scope > .variant.v-' + CSS.escape(id));
        return { vis: !!v && v.checkVisibility(), fixed: false, record: true };
      }
      const vis = el.checkVisibility();
      let fixed = false;
      for (let e = el; e && e !== document.body && e !== document.documentElement; e = e.parentElement) if (getComputedStyle(e).position === 'fixed') { fixed = true; break; }
      return { vis, fixed };
    },
    tabs: scope => {
      const root = scope ? document.getElementById(scope) : document;
      if (!root) return [];
      const groups = new Map();
      for (const r of root.querySelectorAll('.stabs > input[type="radio"]')) {
        const st = r.parentElement;
        if (!st || !st.checkVisibility()) continue;
        if (!groups.has(r.name)) groups.set(r.name, []);
        groups.get(r.name).push(r);
      }
      const o = [];
      for (const [name, rs] of groups) {
        if (rs.length < 2 || window.__done.has(name)) continue;
        window.__done.add(name);
        o.push({ name, items: rs.map((r, i) => { const k = 'g' + o.length + '_' + i + '_' + Math.random().toString(36).slice(2, 6); r.setAttribute('data-zshot', k); return { k, label: lab(r) || ('tab ' + (i + 1)), checked: r.checked }; }) });
      }
      return o;
    },
    click: k => { const r = document.querySelector('[data-zshot="' + k + '"]'); if (r) r.click(); return !!r; },
    panels: () => {
      const o = [];
      for (const i of document.querySelectorAll('input[type="checkbox"][id]')) {
        if (i.id === 'nav-toggle' || i.classList.contains('navtoggle')) continue;
        if (i.closest('.sw, .check, .chk')) continue;
        const l = document.querySelector('label[for="' + CSS.escape(i.id) + '"]');
        if (!l || !l.checkVisibility()) continue;
        const btnLike = l.matches('.btn, [role="button"], .hfilter__btn, .add-btn, [class*="btn"]');
        if (!btnLike) continue;
        o.push({ id: i.id, label: l.textContent.replace(/\s+/g, ' ').trim() || l.getAttribute('title') || i.id });
      }
      return o;
    },
    vis: () => { const m = document.querySelector('main') || document.body; let n = 0; for (const e of m.querySelectorAll('*')) if (e.checkVisibility()) n++; return n; },
    toggle: id => { const i = document.getElementById(id); if (i) i.click(); return !!i; },
    popBtns: () => {
      const o = [];
      for (const b of document.querySelectorAll('[popovertarget]')) {
        const t = b.getAttribute('popovertarget');
        if (!document.getElementById(t) || !b.checkVisibility()) continue;
        o.push({ target: t, global: GLOBAL_PV.has(t), label: (b.getAttribute('aria-label') || b.textContent || t).replace(/\s+/g, ' ').trim().slice(0, 40), i: [...document.querySelectorAll('[popovertarget]')].indexOf(b) });
      }
      return o;
    },
    clickPop: i => { document.querySelectorAll('[popovertarget]')[i].click(); return true; },
    closePop: () => { document.querySelectorAll('[popover]:popover-open').forEach(p => { try { p.hidePopover(); } catch { /* */ } }); },
    openHelp: () => { const h = document.querySelector('details.helpbox'); if (!h) return false; h.open = true; h.scrollIntoView({ block: 'center' }); return true; },
    closeHelp: () => { const h = document.querySelector('details.helpbox'); if (h) h.open = false; },
    reset: () => { location.hash = ''; window.scrollTo(0, 0); },
  };
  return true;
}

// ---------- Chrome ----------
const sleep = ms => new Promise(r => setTimeout(r, ms));
const CHROME = process.env.CHROME_PATH || 'C:/Program Files/Google/Chrome/Application/chrome.exe';
const PORT = 9700 + Math.floor(Math.random() * 90);
const SERVER_PORT = 5560 + Math.floor(Math.random() * 30);
let chrome, server, ws, id = 0;
const pending = new Map(); const listeners = [];
let lastActivity = Date.now();
const inflight = new Set();
function restartChrome() {
  try {
    const f = path.join(OUT, '_strikes.json'); let st = {};
    try { st = JSON.parse(fs.readFileSync(f, 'utf8')); } catch { /* */ }
    for (const u of inflight) st[u] = (st[u] || 0) + 1;
    fs.writeFileSync(f, JSON.stringify(st));
  } catch { /* */ }
  try { chrome.kill(); } catch { /* */ }
  process.exit(3);
}
// Chrome can hang on the very large pages: a wrapper loop restarts the script, which resumes from the manifest
setInterval(() => { if (Date.now() - lastActivity > 300000) { console.log('watchdog: Chrome stopped answering, restarting'); restartChrome(); } }, 30000);
const send = (method, params = {}, sessionId, timeout = 90000) => new Promise((res, rej) => {
  const i = ++id;
  const t = setTimeout(() => { pending.delete(i); rej(new Error('timeout ' + method)); }, timeout);
  pending.set(i, m => { lastActivity = Date.now(); clearTimeout(t); m.error ? rej(new Error(method + ': ' + m.error.message)) : res(m.result); });
  ws.send(JSON.stringify({ id: i, method, params, sessionId }));
});

class Tab {
  async open() {
    const { targetId } = await send('Target.createTarget', { url: 'about:blank' });
    this.targetId = targetId;
    const { sessionId } = await send('Target.attachToTarget', { targetId, flatten: true });
    this.sid = sessionId; this.tall = false;
    await this.viewport(H);
    await send('Page.enable', {}, sessionId);
    await send('Emulation.setEmulatedMedia', { features: [{ name: 'prefers-reduced-motion', value: 'reduce' }] }, sessionId);
  }
  async viewport(h, w = W, mobile = false) { await send('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: 1, mobile }, this.sid); }
  async close() { try { await send('Target.closeTarget', { targetId: this.targetId }, undefined, 15000); } catch { /* */ } }
  async goto(url) {
    const loaded = new Promise(r => { const l = m => { if (m.sessionId === this.sid && m.method === 'Page.loadEventFired') { listeners.splice(listeners.indexOf(l), 1); r(); } }; listeners.push(l); setTimeout(r, 45000); });
    await send('Page.navigate', { url }, this.sid);
    await loaded; await sleep(700);
    await this.ev(`(${pageInit})()`);
  }
  async ev(expr) {
    const r = await send('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true }, this.sid);
    if (r.exceptionDetails) throw new Error('eval: ' + (r.exceptionDetails.exception?.description || r.exceptionDetails.text));
    return r.result?.value;
  }
  z(call) { return this.ev(`window.__z.${call}`); }
  async shotView(file) {
    fs.mkdirSync(path.dirname(file), { recursive: true });
    const r = await send('Page.captureScreenshot', { format: 'png' }, this.sid);
    fs.writeFileSync(file, Buffer.from(r.data, 'base64'));
  }
  async shotFull(file) {
    fs.mkdirSync(path.dirname(file), { recursive: true });
    await this.viewport(H);
    const h = Math.min(Math.max(await this.z('height()'), H), MAXH);
    await this.viewport(h);
    await sleep(150);
    const r = await send('Page.captureScreenshot', { format: 'png', clip: { x: 0, y: 0, width: W, height: h, scale: 1 } }, this.sid);
    fs.writeFileSync(file, Buffer.from(r.data, 'base64'));
    await this.viewport(H);
    return h >= MAXH;
  }
}

// ---------- once: Theme Studio + horizontal mega-menu ----------
async function globalShell() {
  const dir = path.join(OUT, MOD.get('common'), '_shell (top bar menus, phone menu, help)');
  const base = `http://127.0.0.1:${SERVER_PORT}/front-desk/fd-01-front-desk-home/`;
  const rec = { page: '(global shell)', module: 'common', files: [], notes: [] };
  const tab = new Tab();
  try {
    await tab.open();
    const shot = async (name, kind = 'shell') => { const f = path.join(dir, name + '.png'); await tab.shotView(f); rec.files.push({ kind, name, rel: path.relative(OUT, f).replace(/\\/g, '/') }); };
    await tab.goto(base + '?zt=studio'); await sleep(1200); await shot('theme studio panel');
    await tab.goto(base + '?menu=horizontal'); await sleep(900); await shot('horizontal menu - page');
    const n = await tab.ev(`document.querySelectorAll('.hnav__tab').length`);
    for (let i = 0; i < n; i++) {
      await tab.ev(`document.querySelectorAll('.hnav__tab')[${i}].click()`); await sleep(500);
      const label = await tab.ev(`document.querySelectorAll('.hnav__tab')[${i}].textContent.trim()`);
      await shot('horizontal menu - ' + safe(label));
      await tab.ev(`document.querySelectorAll('.hnav__tab')[${i}].click()`); await sleep(200);
    }
    await tab.goto(base + '?menu=horizontal&zt=find'); await sleep(1200); await shot('horizontal menu - jump to screen finder');
  } catch (e) { rec.error = String(e.message || e); }
  await tab.close();
  fs.appendFileSync(path.join(OUT, '_manifest.jsonl'), JSON.stringify(rec) + '\n');
  console.log('global shell:', rec.files.length, 'files', rec.error || '');
}

// ---------- capture one page ----------
const shellDone = new Set();
async function doPage(tab, pg, rec) {
  const modLabel = MOD.get(pg.mod) || ('98 ' + pg.mod);
  const screenDir = path.join(OUT, modLabel, safe(prettyScreen(pg.screenParts), 120));
  const stem = pg.file === 'index' ? '' : safe(pg.file) + '--';
  const used = new Set();
  const out = (sub, name) => {
    let n = safe(name), f = path.join(screenDir, sub, stem + n + '.png'), k = 1;
    while (used.has(f)) f = path.join(screenDir, sub, stem + n + '~' + (++k) + '.png');
    used.add(f);
    return f;
  };
  const add = (kind, name, file) => rec.files.push({ kind, name, rel: path.relative(OUT, file).replace(/\\/g, '/') });
  const url = `http://127.0.0.1:${SERVER_PORT}${pg.url}`;
  await tab.open();
  await tab.goto(url);

  // 1. the page itself
  if (!TABS_ONLY) { const f = path.join(screenDir, stem + 'page.png'); used.add(f); if (await tab.shotFull(f)) rec.notes.push('page taller than 16000px: cut'); add('page', pg.file, f); }

  // tabs (generic: for the base page or inside an opened target)
  const captureTabs = async (scope, sub, prefix, fullPage) => {
    const groups = await tab.z(`tabs(${JSON.stringify(scope)})`);
    for (const g of groups) {
      const def = g.items.find(i => i.checked) || g.items[0];
      for (const it of g.items) {
        if (it === def) continue;
        await tab.z(`click(${JSON.stringify(it.k)})`); await sleep(120);
        const f = out(sub, `${prefix}tab - ${g.name} - ${it.label}`);
        if (fullPage) await tab.shotFull(f); else await tab.shotView(f);
        add('tab', `${prefix}${g.name} - ${it.label}`, f);
      }
      await tab.z(`click(${JSON.stringify(def.k)})`);
    }
  };
  if (!TABS_ONLY) await captureTabs(null, 'tabs', '', true);

  // 2. in-page panels (Add form, Filter panel ...)
  for (const p of TABS_ONLY ? [] : await tab.z('panels()')) {
    const before = await tab.z('vis()');
    await tab.z(`toggle(${JSON.stringify(p.id)})`); await sleep(150);
    const after = await tab.z('vis()');
    if (after - before >= 3) {
      const f = out('panels', p.label);
      await tab.shotFull(f); add('panel', p.label, f);
    }
    await tab.z(`toggle(${JSON.stringify(p.id)})`); await sleep(60);
    if ((await tab.z('vis()')) !== before) { await tab.z(`toggle(${JSON.stringify(p.id)})`); await sleep(60); }
  }

  // 3. page-specific pop-overs
  const pops = await tab.z('popBtns()');
  for (const b of TABS_ONLY ? [] : pops.filter(x => !x.global)) {
    await tab.z(`clickPop(${b.i})`); await sleep(150);
    const f = out('popups', 'popover - ' + b.target);
    await tab.shotView(f); add('popover', b.target, f);
    await tab.z('closePop()');
  }

  // 4. hash targets: pop-ups, drawers, in-page record views
  const targets = await tab.z('targets()');
  let unreachable = 0;
  for (const t of targets) {
    if (t.vis) continue;
    if (TABS_ONLY && !t.record) continue;
    await tab.ev(`location.hash = ${JSON.stringify(t.id)}`);
    await sleep(110);
    const st = await tab.z(`state(${JSON.stringify(t.id)})`);
    if (!st || !st.vis) { unreachable++; (rec.unreachable ||= []).push(t.id); await tab.z('reset()'); continue; }
    if (TABS_ONLY && !st.record) { await tab.z('reset()'); continue; }
    if (st.fixed) {
      const f = out('popups', t.id);
      await tab.shotView(f); add('popup', t.id, f);
      await captureTabs(t.id, 'popups', t.id + ' - ', false);
    } else {
      if (!TABS_ONLY) { const f = out('sections', t.id); await tab.shotFull(f); add('section', t.id, f); }
      if (VTABS || TABS_ONLY) await captureTabs(null, 'sections', t.id + ' - ', true);
    }
    await tab.z('reset()');
  }
  rec.targets = targets.length; rec.unreachableCount = unreachable;

  // 5. shell of the module (once per module): top-bar menus, phone menu, help panel
  if (!TABS_ONLY && !shellDone.has(pg.mod)) {
    shellDone.add(pg.mod);
    const sdir = path.join(OUT, modLabel, '_shell (top bar menus, phone menu, help)');
    const sf = n => path.join(sdir, n + '.png');
    await tab.z('reset()'); await sleep(80);
    const names = { 'pv-prop': 'top bar - property switcher', 'pv-new': 'top bar - New menu', 'pv-notif': 'top bar - notifications', 'pv-user': 'top bar - user menu' };
    for (const b of pops.filter(x => x.global)) {
      await tab.z(`clickPop(${b.i})`); await sleep(200);
      await tab.shotView(sf(names[b.target] || b.target)); add('shell', names[b.target] || b.target, sf(names[b.target] || b.target));
      await tab.z('closePop()'); await sleep(80);
    }
    if (await tab.z('openHelp()')) { await sleep(150); const f = sf('help panel'); await tab.shotView(f); add('shell', 'help panel', f); await tab.z('closeHelp()'); }
    await tab.viewport(844, 390, true); await sleep(250);
    if (await tab.z('toggle("nav-toggle")')) { await sleep(300); const f = sf('phone - menu open (390px)'); await tab.shotView(f); add('shell', 'phone menu', f); await tab.z('toggle("nav-toggle")'); }
    await tab.viewport(H);
  }
}

async function worker(queue, done, errLog) {
  while (queue.length) {
    const pg = queue.shift();
    const rec = { page: pg.url + (TABS_ONLY ? '#vtabs' : ''), module: pg.mod, files: [], notes: [] };
    const tab = new Tab();
    const t0 = Date.now();
    inflight.add(pg.url);
    try { await doPage(tab, pg, rec); }
    catch (e) {
      rec.error = String(e.message || e); errLog.write(`${pg.url}\t${rec.error}\n`);
      if (/timeout (Target|Page|Emulation|Runtime)/.test(rec.error)) { console.log('Chrome not answering: ' + pg.url + ' - restarting'); restartChrome(); }
    }
    inflight.delete(pg.url);
    await tab.close();
    rec.ms = Date.now() - t0;
    fs.appendFileSync(path.join(OUT, '_manifest.jsonl'), JSON.stringify(rec) + '\n');
    done.n++;
    console.log(`[${done.n}/${done.total}] ${pg.url}  files=${rec.files.length}${rec.unreachableCount ? ' unreachable=' + rec.unreachableCount : ''}${rec.error ? '  ERROR ' + rec.error : ''}  ${(rec.ms / 1000).toFixed(1)}s`);
  }
}

// ---------- index ----------
function finalize() {
  const mf = path.join(OUT, '_manifest.jsonl');
  const recs = new Map();
  for (const l of fs.readFileSync(mf, 'utf8').split('\n')) if (l.trim()) { const r = JSON.parse(l); recs.set(r.page, r); }
  const rows = []; const perMod = new Map(); let errors = 0;
  for (const r of recs.values()) {
    if (r.error) errors++;
    for (const f of r.files) {
      const parts = f.rel.split('/');
      rows.push([parts[0], parts[1], f.kind, f.name, f.rel, r.page]);
      const m = perMod.get(parts[0]) || { pages: new Set(), n: 0, kinds: {} };
      m.n++; m.kinds[f.kind] = (m.kinds[f.kind] || 0) + 1; if (f.kind === 'page') m.pages.add(r.page);
      perMod.set(parts[0], m);
    }
  }
  rows.sort((a, b) => a[4].localeCompare(b[4]));
  fs.writeFileSync(path.join(OUT, 'index.csv'), 'module,screen,kind,name,file,page url\n' + rows.map(r => r.map(c => '"' + String(c).replace(/"/g, '""') + '"').join(',')).join('\n'));
  let md = `# Aviv PMS – screenshot index\n\n${rows.length} screenshots, ${recs.size} pages. Folder = module > screen (code and name).\n\nInside a screen folder: \`page.png\` (the screen), \`tabs/\`, \`panels/\` (Add form, filter panel), \`popups/\` (pop-ups, side drawers, and their tabs), \`sections/\` (record views opened inside the page). Each module folder also has \`_shell/\` (top-bar menus, phone menu, help panel).\n\n| Module | Pages | Screenshots | Pop-ups | Tabs | Panels | Sections | Shell |\n|---|---:|---:|---:|---:|---:|---:|---:|\n`;
  for (const [m, v] of [...perMod].sort((a, b) => a[0].localeCompare(b[0]))) md += `| ${m} | ${v.pages.size} | ${v.n} | ${(v.kinds.popup || 0) + (v.kinds.popover || 0)} | ${v.kinds.tab || 0} | ${v.kinds.panel || 0} | ${v.kinds.section || 0} | ${v.kinds.shell || 0} |\n`;
  if (errors) md += `\n${errors} pages had errors – see _errors.log.\n`;
  fs.writeFileSync(path.join(OUT, 'INDEX.md'), md);
  console.log(md);
}

// ---------- main ----------
fs.mkdirSync(OUT, { recursive: true });
if (FINALIZE) { finalize(); process.exit(0); }
let pages = listPages();
const manifest = path.join(OUT, '_manifest.jsonl');
if (fs.existsSync(manifest) && !FORCE) {
  const ok = new Set(); const mods = new Set();
  for (const l of fs.readFileSync(manifest, 'utf8').split('\n')) if (l.trim()) { const r = JSON.parse(l); if (!r.error) ok.add(r.page); if (r.files.some(f => f.kind === 'shell')) mods.add(r.module); }
  if (TABS_ONLY) {
    const withSections = new Set();
    for (const l of fs.readFileSync(manifest, 'utf8').split('\n')) if (l.trim()) { const r = JSON.parse(l); if (r.files.some(f => f.kind === 'section')) withSections.add(r.page); }
    pages = pages.filter(p => withSections.has(p.url) && !ok.has(p.url + '#vtabs'));
  } else pages = pages.filter(p => !ok.has(p.url));
  mods.forEach(m => shellDone.add(m));
  console.log(`resuming: ${ok.size} pages already done`);
}
pages.sort((x, y) => fs.statSync(path.join(ROOT, y.f)).size - fs.statSync(path.join(ROOT, x.f)).size); // the heaviest pages first
{
  let st = {}; try { st = JSON.parse(fs.readFileSync(path.join(OUT, '_strikes.json'), 'utf8')); } catch { /* */ }
  const skip = pages.filter(p => (st[p.url] || 0) >= 4);
  for (const p of skip) { const rec = { page: p.url, module: p.mod, files: [], notes: [], error: 'skipped: crashed Chrome ' + st[p.url] + ' times (too heavy)' }; fs.appendFileSync(manifest, JSON.stringify(rec) + '\n'); fs.appendFileSync(path.join(OUT, '_errors.log'), p.url + '\t' + rec.error + '\n'); }
  pages = pages.filter(p => (st[p.url] || 0) < 4);
  const late = pages.filter(p => (st[p.url] || 0) >= 2), early = pages.filter(p => (st[p.url] || 0) < 2);
  pages = early.concat(late); // pages that already took Chrome down go last
  if (skip.length || late.length) console.log(`strikes: ${late.length} pages deferred, ${skip.length} skipped`);
}
console.log(`${pages.length} pages to capture -> ${OUT}`);
server = spawn('node', [path.join(ROOT, 'tools', 'fast-serve.mjs'), String(SERVER_PORT)], { stdio: 'ignore' });
chrome = spawn(CHROME, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1', `--remote-debugging-port=${PORT}`, '--user-data-dir=' + (process.env.TEMP || '/tmp') + '/aviv-shotall-' + PORT, '--no-first-run', 'about:blank'], { stdio: 'ignore' });
let ver; for (let i = 0; i < 60; i++) { try { ver = await (await fetch(`http://127.0.0.1:${PORT}/json/version`)).json(); break; } catch { await sleep(250); } }
ws = new WebSocket(ver.webSocketDebuggerUrl);
await new Promise(r => ws.addEventListener('open', r));
ws.addEventListener('message', e => { const m = JSON.parse(e.data); if (m.id && pending.has(m.id)) { const f = pending.get(m.id); pending.delete(m.id); f(m); } else listeners.forEach(l => l(m)); });
const errLog = fs.createWriteStream(path.join(OUT, '_errors.log'), { flags: 'a' });
const done = { n: 0, total: pages.length };
if ((!ONLY.length || opt('global', false)) && !(fs.existsSync(manifest) && fs.readFileSync(manifest, 'utf8').includes('(global shell)'))) await globalShell();
await Promise.all(Array.from({ length: CONC }, () => worker(pages, done, errLog)));
errLog.end();
try { chrome.kill(); server.kill(); } catch { /* */ }
finalize();
process.exit(0);
