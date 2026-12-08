// @ts-check
/* RS-14b New group: live prices (user request 2026-11-16; premium layout 2026-12-04; tabs 2026-12-05).
   Rooms (single / double / triple split per category; all nights the same, or custom for each night) → meals for each night → extras → tax → grand total → advance.
   A small script like rs05-calc.js: a sum that follows every field cannot be done in CSS.
   Tax rules: room rate up to ₹7,500 a night 5 %, above 18 %; meals and every service 18 % (Setup → Taxes, RSS-06).
   A company or travel agent brings its tax profile (SL-01); a new group has none until a tax treatment is picked. */
(() => {
  const form = /** @type {HTMLFormElement | null} */ (document.querySelector('form.rs14-new'));
  if (!form) return;

  const SLAB = 7500, LOW = 5, HIGH = 18, HOTEL_STATE = '32';
  const MEAL = { EP: 0, CP: 799, MAP: 2198, AP: 3397 };   // per guest a night
  const INCLUDED = MEAL.CP;                                  // the room rates already hold the CP breakfast
  const TRANSFER = 1940;                                     // one way per vehicle
  const DAYS = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'];
  const MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];

  /** @type {(s: string, r?: ParentNode) => any} */
  const $ = (s, r = form) => r.querySelector(s);
  /** @type {(s: string, r?: ParentNode) => any[]} */
  const $$ = (s, r = form) => Array.from(r.querySelectorAll(s));
  /** @param {any} s */
  const num = (s) => { const n = parseFloat(String(s ?? '').replace(/[^\d.-]/g, '')); return Number.isFinite(n) ? n : 0; };
  const r2 = (/** @type {number} */ n) => Math.round((n + Number.EPSILON) * 100) / 100;
  const inr = (/** @type {number} */ n) => r2(n).toLocaleString('en-IN', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  const rup = (/** @type {number} */ n) => (n < 0 ? '−' : '') + '₹' + inr(Math.abs(n));
  /** @param {any} el @param {string} t */
  const put = (el, t) => { if (el && el.textContent !== t) el.textContent = t; };

  /** @param {string} id @returns {Date | null} */
  const dateOf = (id) => {
    const d = $(`input[name="${id}"]:checked`), m = $(`[name="${id}-month"]`), y = $(`[name="${id}-year"]`);
    if (!d || !m || !y) return null;
    return new Date(Number(y.value), Number(m.value) - 1, Number(d.value));
  };
  const dayName = (/** @type {Date} */ d) => `${DAYS[d.getDay()]} ${d.getDate()} ${MONTHS[d.getMonth()]}`;

  // ---------- how many nights ----------
  const nightsInput = $('[name="nights"]');
  const nightsNow = () => {
    const a = dateOf('g111'), b = dateOf('g112');
    if (a && b) {
      const n = Math.round((+b - +a) / 86400000);
      if (n >= 1) { if (nightsInput && num(nightsInput.value) !== n) nightsInput.value = String(n); return Math.min(n, 60); }
    }
    const typed = nightsInput ? Math.floor(num(nightsInput.value)) : 0;
    return typed >= 1 ? Math.min(typed, 60) : 3;
  };

  /** keep one row for each night in a table; new rows copy the last night */
  const syncRows = (/** @type {string} */ tbl, /** @type {number} */ n, /** @type {string} */ labCls, /** @type {Date | null} */ arrival) => {
    const body = $(`${tbl} .ng-rows`) || $(`${tbl} tbody`); if (!body) return [];
    let rows = $$(':scope > [data-night]', body);
    const total = $(':scope > [data-total]', body);
    while (rows.length < n) {
      const src = rows[rows.length - 1], k = rows.length + 1;
      const c = src.cloneNode(true);
      c.dataset.night = String(k);
      c.querySelectorAll('[aria-label]').forEach((/** @type {Element} */ e) => e.setAttribute('aria-label', (e.getAttribute('aria-label') || '').replace(/night \d+/, 'night ' + k)));
      c.querySelectorAll('input[name^="mp-n"]').forEach((/** @type {HTMLInputElement} */ e) => { e.name = 'mp-n' + k; });
      body.insertBefore(c, total); rows.push(c);
    }
    while (rows.length > n) { rows.pop().remove(); }
    rows.forEach((tr, i) => {
      const day = arrival ? dayName(new Date(arrival.getFullYear(), arrival.getMonth(), arrival.getDate() + i)) : '';
      put($(labCls, tr), `Night ${i + 1}` + (day ? ' · ' + day : (i === 0 ? ' · arrival' : '')));
    });
    return rows;
  };

  // ---------- tax profile of the company / agent ----------
  const taxSel = $('#g-tax'), taxHint = $('#g-tax-hint'), gstin = $('[name="gstin"]'), pos = $('[name="placeOfSupply"]');
  const taxHintDefault = taxHint ? taxHint.textContent : '';
  const onCompany = () => {
    const sel = $('[name="company"]'); if (!sel || !taxSel) return;
    const o = sel.selectedOptions[0];
    if (o && o.dataset.tax === 'gst') {
      taxSel.value = 'slab'; taxSel.disabled = true; taxSel.dataset.auto = '1';
      if (gstin) { gstin.value = o.dataset.gstin || ''; gstin.dataset.auto = '1'; }
      if (pos && o.dataset.state && Array.from(pos.options).some((/** @type {HTMLOptionElement} */ x) => x.value === o.dataset.state)) pos.value = o.dataset.state;
      const intra = (o.dataset.state || HOTEL_STATE) === HOTEL_STATE;
      put(taxHint, `From ${o.textContent.trim()}: GST registered (${o.dataset.gstin}) · ${intra ? 'CGST + SGST' : 'IGST'} · room rate up to ₹7,500 a night 5 %, above 18 %; meals and services 18 %.`);
    } else {
      taxSel.disabled = false;
      if (taxSel.dataset.auto) { taxSel.value = 'none'; delete taxSel.dataset.auto; }
      if (gstin && gstin.dataset.auto) { gstin.value = ''; delete gstin.dataset.auto; }
      put(taxHint, taxHintDefault);
    }
  };

  // ---------- the sums ----------
  const recalc = () => {
    const arrival = dateOf('g111');
    const N = nightsNow();
    const custom = !!($('#g-custom') && $('#g-custom').checked);
    const catRows = $$('.ng-rc[data-cat]');
    const nrRows = syncRows('.rs14-nr', N, '.nr-lab', arrival);
    const mpRows = syncRows('.rs14-mp', N, '.mp-lab', arrival);

    const inclusive = /^Tax inclusive/.test(($('[name="taxMode"]') || {}).value || '');
    const baseOf = (/** @type {number} */ p) => inclusive ? (p / (1 + LOW / 100) <= SLAB ? p / (1 + LOW / 100) : p / (1 + HIGH / 100)) : p;

    // per category: single / double / triple split (client notes 84), base rate and slab of each
    const cats = catRows.map((tr) => {
      const code = tr.dataset.cat;
      const subs = [1, 2, 3].map((o) => {
        const i = $(`.rt-n${o}`, tr), price = num(($(`.rt-p${o}`, tr) || {}).value), base = r2(baseOf(price));
        return { occ: o, n: i ? Math.max(0, Math.floor(num(i.value))) : 0, base, slab: base <= SLAB ? LOW : HIGH };
      });
      const std = subs.reduce((t, x) => t + x.n, 0);
      return { tr, code, subs, std };
    });

    // custom: copy the standard rooms into the night grid the first time it is switched on
    if (custom && !form.dataset.customSeeded) {
      form.dataset.customSeeded = '1';
      nrRows.forEach((tr) => $$('.nr-in', tr).forEach((i) => { const c = cats.find((x) => x.code === i.dataset.cat); if (c) i.value = String(c.std); }));
    }

    /** rooms of a category on night k (0-based) */
    const roomsOn = (/** @type {typeof cats[0]} */ c, /** @type {number} */ k) => {
      if (custom) { const i = $(`.nr-in[data-cat="${c.code}"]`, nrRows[k]); return Math.max(0, Math.floor(num(i && i.value))); }
      return c.std;
    };

    let base5 = 0, base18 = 0, roomBase = 0, roomNightsAll = 0, peak = 0, night1Incl = 0, night1Base = 0;
    /** @type {number[]} */ const guests = [], nightRooms = [];
    const perCat = cats.map((c) => ({ c, nights: 0, amt: 0, slabs: new Set() }));
    for (let k = 0; k < N; k++) {
      let rooms = 0, amt = 0, g = 0;
      perCat.forEach((p) => {
        const r = roomsOn(p.c, k);
        // the split of the category, scaled to the rooms of this night (a custom night may differ)
        const parts = p.c.std ? p.c.subs.map((x) => ({ x, n: x.n * r / p.c.std })) : [{ x: p.c.subs[1], n: r }];
        let a = 0;
        parts.forEach(({ x, n }) => {
          const v = r2(n * x.base); a += v; g += n * x.occ;
          if (n) p.slabs.add(x.slab);
          if (x.slab === LOW) base5 += v; else base18 += v;
          if (k === 0) { night1Base += v; night1Incl += v + r2(v * x.slab / 100); }
        });
        a = r2(a); rooms += r; amt += a;
        p.nights += r; p.amt += a;
      });
      guests.push(Math.round(g)); nightRooms.push(rooms); roomNightsAll += rooms; roomBase += amt;
      peak = Math.max(peak, rooms);
      const tr = nrRows[k];
      if (tr) { put($('.nr-sum', tr), String(rooms)); put($('.nr-amt', tr), rup(amt)); }
    }
    // category rows
    perCat.forEach((p) => {
      put($('.rt-rn', p.c.tr), String(p.nights));
      put($('.rt-gst', p.c.tr), p.slabs.size ? Array.from(p.slabs).sort((a, b) => a - b).join(' / ') + ' %' : '–');
      put($('.rt-tot', p.c.tr), rup(p.amt));
      p.c.tr.classList.toggle('is-on', p.nights > 0);
      const rooms = $('.rt-rooms', p.c.tr);
      const most = custom ? Math.max(...Array.from({ length: N }, (_, k) => roomsOn(p.c, k))) : p.c.std;
      if (rooms) rooms.value = String(most);
      // share of the category's rooms taken, rows in use, share of the room charge
      p.c.tr.style.setProperty('--fill', Math.min(100, most / (num(p.c.tr.dataset.inv) || 1) * 100) + '%');
      $$('.ng-step', p.c.tr).forEach((st) => {
        const n = num($('input', st).value);
        st.closest('.ng-o').classList.toggle('is-on', n > 0);
        $('[data-step="-1"]', st).disabled = n <= 0;
      });
      const share = roomBase ? p.amt / roomBase * 100 : 0;
      $$(`[data-mix="${p.c.code}"]`).forEach((e) => {
        if (e.tagName === 'LI') { e.hidden = !share; put($('b', e), Math.round(share) + '%'); } else e.style.flexGrow = String(share);
      });
    });
    put($('[data-ng="avg"]'), '₹' + Math.round(roomNightsAll ? roomBase / roomNightsAll : 0).toLocaleString('en-IN'));
    put($('.rt-sumrooms'), String(peak));
    put($('.rt-sumrn'), String(roomNightsAll));
    put($('.rt-sumtot'), rup(roomBase));
    $$('.nr-c').forEach((e) => put(e, String(nrRows.reduce((t, tr) => t + num(($(`.nr-in[data-cat="${e.dataset.cat}"]`, tr) || {}).value), 0))));
    put($('.nr-sumrn'), String(roomNightsAll)); put($('.nr-sumamt'), rup(roomBase));

    // the block size follows the busiest night until the user types it
    const block = $('[name="blockRooms"]');
    if (block && !block.dataset.touched && String(peak) !== block.value) block.value = String(peak);

    // meals
    // meal element (fixed, from the plan) and meal selling price (typed) are kept apart (client notes 215–219)
    let mealCost = 0, mealAdded = 0, guestNights = 0;
    mpRows.forEach((tr, k) => {
      const plan = /** @type {keyof typeof MEAL} */ ($('.mp-def', tr).value), g = guests[k] || 0;
      const sell = /** @type {HTMLInputElement | null} */ ($('.mp-sell', tr));
      const dflt = (MEAL[plan] ?? 0) - INCLUDED;
      if (sell && (!sell.dataset.touched || sell.dataset.plan !== plan)) { sell.value = String(dflt); sell.dataset.plan = plan; delete sell.dataset.touched; }
      const price = sell ? num(sell.value) : dflt;
      const cost = r2(g * (MEAL[plan] ?? 0)), added = r2(g * price);
      mealCost += cost; mealAdded += added; guestNights += g;
      put($('.mp-g', tr), String(g)); put($('.mp-pp', tr), rup(MEAL[plan] ?? 0)); put($('.mp-cost', tr), rup(cost)); put($('.mp-add', tr), rup(added));
    });
    put($('.mp-sumg'), String(guestNights)); put($('.mp-sumcost'), rup(mealCost)); put($('.mp-sumadd'), rup(mealAdded));

    // extras
    let extras = 0, extraCount = 0;
    $$('.ng-x').forEach((tr) => {
      const box = $('input[type="checkbox"]', tr), price = $('[name$="_price"]', tr), qty = $('[name$="_qty"]', tr), out = $('.ex-tot', tr);
      if (!box || !price || !qty || !out) return;
      const t = box.checked ? r2(num(price.value) * Math.max(0, num(qty.value))) : 0;
      if (t > 0) extraCount++;
      tr.classList.toggle('is-on', !!box.checked);
      $('[data-step="-1"]', tr).disabled = num(qty.value) <= 0;
      extras += t; put(out, inr(t));
    });
    const ways = { 'Arrival only': 1, 'Departure only': 1, 'Both ways': 2 }[($('[name="transfer"]') || {}).value] || 0;
    const transfer = r2(ways * Math.max(0, num(($('[name="vehicles"]') || {}).value)) * TRANSFER);
    extras = r2(extras + transfer);
    put($('#ex-sum'), inr(extras));
    put($('[data-ng="xn"]'), String($$('.ng-x input[type="checkbox"]:checked').length));

    // tax
    const mode = taxSel ? taxSel.value : 'none';
    const taxOn = mode === 'slab';
    const roomTax5 = taxOn ? r2(base5 * LOW / 100) : 0, roomTax18 = taxOn ? r2(base18 * HIGH / 100) : 0;
    const mealTax = taxOn ? r2(mealAdded * HIGH / 100) : 0, extraTax = taxOn ? r2(extras * HIGH / 100) : 0;
    const roomTax = r2(roomTax5 + roomTax18);
    const taxAll = r2(roomTax + mealTax + extraTax);
    const baseAll = r2(roomBase + mealAdded + extras);
    const grand = r2(baseAll + taxAll);
    const state = pos && pos.value ? pos.value : HOTEL_STATE, intra = state === HOTEL_STATE;

    const row = (/** @type {string} */ k, /** @type {number} */ b, /** @type {number} */ t, /** @type {string} */ det) => {
      const tr = $(`.rs14-sum tr[data-row="${k}"]`); if (!tr) return;
      const bold = k === 'all';
      const set = (/** @type {string} */ c, /** @type {number} */ v) => { const e = $(c, tr), t2 = inr(v); if (bold && e.firstElementChild) put(e.firstElementChild, t2); else put(e, t2); };
      set('.sm-b', b); set('.sm-t', t); set('.sm-g', r2(b + t));
      if (det !== '') put($('.sm-det', tr), det);
    };
    row('rooms', roomBase, roomTax, `${roomNightsAll} room nights over ${N} nights · up to ${peak} rooms · ${guestNights} guest nights`);
    row('meals', mealAdded, mealTax, `Meal selling price over ${guestNights} guest nights · meal element ${rup(mealCost)} (plans, unchanged)`);
    row('extras', extras, extraTax, `${extraCount} extra${extraCount === 1 ? '' : 's'}${transfer ? ' · airport transfer ' + rup(transfer) : ''}`);
    row('all', baseAll, taxAll, '');
    put($('#sm-taxnote'), mode === 'none' ? 'Tax: not set yet – pick a tax treatment under Block & rates, or a company / travel agent'
      : mode === 'exempt' ? 'Tax: exempt'
      : `GST by slab · ${intra ? 'CGST + SGST (Kerala)' : 'IGST (state ' + state + ')'}`);

    const slabRow = (/** @type {string} */ k, /** @type {number} */ b, /** @type {number} */ t) => {
      const tr = $(`.rs14-tax tr[data-slab="${k}"]`); if (!tr) return;
      put($('.tx-base', tr), inr(b));
      const c = intra ? r2(t / 2) : 0, s = intra ? r2(t - c) : 0, i = intra ? 0 : t;
      put($('.tx-cgst', tr), inr(c)); put($('.tx-sgst', tr), inr(s)); put($('.tx-igst', tr), inr(i)); put($('.tx-tot', tr), inr(t));
      return [c, s, i];
    };
    const a = slabRow('5', base5, roomTax5) || [0, 0, 0], b = slabRow('18', r2(base18 + mealAdded + extras), r2(roomTax18 + mealTax + extraTax)) || [0, 0, 0];
    put($('.tx-sumbase'), inr(r2(base5 + base18 + mealAdded + extras)));
    put($('.tx-sumcgst'), inr(r2(a[0] + b[0]))); put($('.tx-sumsgst'), inr(r2(a[1] + b[1]))); put($('.tx-sumigst'), inr(r2(a[2] + b[2]))); put($('.tx-sumtot'), inr(taxAll));

    // advance
    const adv = $('[name="advDue"]'), pct = adv ? adv.value : '25';
    const advance = pct === 'night' ? r2(taxOn ? night1Incl : night1Base) : r2(grand * num(pct) / 100);
    const advText = pct === 'night' ? 'One night per room, with tax' : `${pct} % of the total amount`;
    put($('#sm-advnote'), advText);
    put($('#sm-adv'), rup(Math.min(advance, grand) || 0)); put($('#sm-bal'), rup(Math.max(0, r2(grand - advance))));

    // live figures in the hero strip and the action bar
    const ng = (/** @type {string} */ k, /** @type {string} */ t) => document.querySelectorAll(`[data-ng="${k}"]`).forEach((e) => put(e, t));
    const dep = dateOf('g112');
    const weekday = (/** @type {Date} */ d) => d.toLocaleDateString('en-GB', { weekday: 'long' });
    ng('arrDay', arrival ? weekday(arrival) : '');
    ng('depDay', !dep ? '' : arrival && +dep <= +arrival ? 'Must be after arrival' : weekday(dep));
    ng('peak', String(peak)); ng('rn', String(roomNightsAll));
    ng('g1', String(guests[0] || 0)); ng('gn', String(guestNights));
    ng('grand', rup(grand)); ng('adv', rup(Math.min(advance, grand) || 0));
  };

  // ---------- events ----------
  // − / + beside the number of rooms
  form.addEventListener('click', (e) => {
    const b = e.target instanceof Element ? /** @type {HTMLElement | null} */ (e.target.closest('.ng-step [data-step]')) : null;
    if (!b) return;
    const i = $('input', b.parentElement);
    i.value = String(Math.max(0, Math.floor(num(i.value)) + Number(b.dataset.step)));
    const x = b.closest('.ng-x');
    if (x && num(i.value) === 0) $('input[type="checkbox"]', x).checked = false;
    i.dispatchEvent(new Event('input', { bubbles: true }));
  });
  form.addEventListener('input', (e) => {
    const t = /** @type {HTMLInputElement} */ (e.target);
    if (t && t.name === 'blockRooms' && e.isTrusted) t.dataset.touched = '1';
    if (t && t.classList && t.classList.contains('mp-sell') && e.isTrusted) t.dataset.touched = '1';
    if (t && /_qty$/.test(t.name || '')) { const row = t.closest('.ng-x'), box = row && $('input[type="checkbox"]', row); if (box && num(t.value) > 0) box.checked = true; }
    recalc();
  });
  form.addEventListener('change', (e) => {
    const t = /** @type {HTMLInputElement} */ (e.target);
    if (t && t.name === 'company') onCompany();
    if (t && t.type === 'checkbox' && /^ex\d+$/.test(t.name || '')) { const q = $(`[name="${t.name}_qty"]`); if (q && t.checked && num(q.value) < 1) q.value = '1'; }
    recalc();
  });

  // started from RS-05 with more than 5 rooms
  const want = Math.floor(num(new URLSearchParams(location.search).get('rooms')));
  if (want > 5) {
    $$('.rt-n1, .rt-n2, .rt-n3').forEach((i) => { i.value = '0'; });
    const g = $('[data-cat="GDLX"] .rt-n2'); if (g) g.value = String(want);
    $$('.nr-in').forEach((i) => { i.value = '0'; });
    const b = $('[name="blockRooms"]'); if (b) { b.value = String(want); b.dataset.touched = '1'; }
    const note = document.createElement('div');
    note.className = 's-note rs14-from05';
    note.innerHTML = '<svg class="icon" width="18" height="18" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#info"/></svg>';
    const sp = document.createElement('span');
    sp.textContent = `A booking of ${want} rooms is a group booking (one booking takes up to 5 rooms). The rooms are entered on the Rooms tab – choose the room categories and the nights.`;
    note.appendChild(sp);
    form.parentNode && form.parentNode.insertBefore(note, form);
  }

  onCompany();
  recalc();

  // ---------- tabs: a Back / Next press further down brings the top of the new page into view ----------
  const tabs = document.querySelector('.ng-tabs');
  const bar = document.querySelector('.ng-bar');
  if (tabs && bar) bar.addEventListener('click', (e) => {
    if (!(e.target instanceof Element) || !e.target.closest('.ng-bar__step label')) return;
    requestAnimationFrame(() => {
      const page = /** @type {Element} */ (document.querySelector('.ng-layout'));
      const top = page.getBoundingClientRect().top - tabs.getBoundingClientRect().height - 88;   // top bar, tabs, gap
      if (top < 0) window.scrollTo({ top: scrollY + top, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' });
    });
  });
})();
