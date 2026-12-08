// @ts-check
/* RS-05 rooms, guests and price (rebuilt 2026-11-30).
   One booking, up to 5 rooms – NO section per room. Step 3 shows two cards (merged 2026-11-30):
     Rooms & guests .. ONE row per room: room · category · rate plan · adults · children · child ages · extra bed · guests
                       (+ account for CORP / AGENT); the number of rooms is picked in the card header
     Price per night . ONE row per room: rate · discount · reason · extra person · GST · grand total, then the total of all rooms
   The first room's values come from the page itself (each of the 17 copies of the form carries its own guest, room and
   plan), the cards are built from them and the old single room card is removed.
   Rules (unchanged): rate → GST → grand total and grand total → rate; GST room charge up to ₹7,500 a night 5 %, above 18 %
   (Setup → Taxes, RSS-06); extra person = each adult above 2 × the extra-bed price; GST on the room rate only.
   The rate of a room follows its category and rate plan (Rate Calendar) until the rate is typed by hand.
   2026-12-03 (client 252): the fetched rate is the single (1 adult) rate of the Rate Grid (RV-06); with 2 adults or more the
   double-occupancy amount of the room type is added (read from [data-occ-add] on the page, set in RV-06 rate rules).
   Group, corporate, agent and complimentary plans keep their own rate (client 253).
   "6 or more" opens the group booking form (RS-14b) with the room count carried over. The Booking summary follows every room. */
(() => {
  const SLAB = 7500, LOW = 5, HIGH = 18, MAX_ROOMS = 5;
  const GROUP_URL = '/reservation/rs-14-group-reservation/new-group.html';
  /** @param {any} s */
  const num = (s) => { const n = parseFloat(String(s).replace(/[^\d.-]/g, '')); return Number.isFinite(n) ? n : 0; };
  /** @param {number} n */
  const inr = (n) => n.toLocaleString('en-IN', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  /** @param {number} n */
  const r2 = (n) => Math.round(n * 100) / 100;
  /** @param {string} h @returns {HTMLElement} */
  const make = (h) => { const t = document.createElement('template'); t.innerHTML = h.trim(); return /** @type {HTMLElement} */ (t.content.firstElementChild); };
  const CHEV = '<svg class="icon field__chevron" viewBox="0 0 24 24" aria-hidden="true"><use href="/assets/icons/sprite.svg#chevron-down"/></svg>';

  document.querySelectorAll('form.rs05').forEach((form) => {
    const first = /** @type {HTMLElement | null} */ (form.querySelector('.rs05-line'));
    if (!first || !first.parentElement) return;
    const stay = first.parentElement;
    /** @type {(s: string, r?: ParentNode) => any} */
    const q = (s, r) => (r || first).querySelector(s);
    const uid = Math.random().toString(36).slice(2, 6);

    // ---------- what the page already knows about room 1 ----------
    const rtOpts = q('.rb__rt').innerHTML, rpOpts = q('.rb__rp').innerHTML;
    const rnSel = q('.rb__roomno select'), rnOpts = rnSel ? rnSel.innerHTML : '<option value="">Not chosen – Front Desk allocates on arrival</option>';
    const rnHint = rnSel ? ((rnSel.closest('.field').querySelector('.field__hint') || { textContent: '' }).textContent) : '';
    const acctSel = q('.rb__acs'), acctOpts = acctSel ? acctSel.innerHTML : '<option value="">Choose the account</option>';
    const dtypeOpts = q('[name$="_discountType"]').innerHTML, reasonOpts = q('[name$="_discountReason"]').innerHTML;
    const planHint = (q('.rb__rp').closest('.field').querySelector('.field__hint') || { textContent: '' }).textContent;
    const rateHint = (q('.rb__ratef .field__hint') || { textContent: '' }).textContent;
    const acctHint = acctSel ? ((acctSel.closest('.field').querySelector('.field__hint') || { textContent: '' }).textContent) : '';
    const xbedHint = (q('[name$="_extraBedPrice"]').closest('.field').querySelector('.field__hint') || { textContent: '' }).textContent;
    const adHint = (q('.rb__ch').closest('.field').querySelector('.field__hint') || { textContent: '' }).textContent;
    const memHint = form.querySelector('.rs05-mem__h .field__hint');
    const guestHint = memHint ? memHint.textContent : '';
    const link = (/** @type {string} */ c) => { const a = first.querySelector(`a[data-opens="${c}"]`); return a ? a.getAttribute('href') : '#'; };
    /** @type {Record<string, number>} */ const fetchedRate = {};
    first.querySelectorAll('.rb__r[data-k]').forEach((s) => { const st = s.querySelector('strong'); if (st) fetchedRate[/** @type {string} */ (s.getAttribute('data-k'))] = num(st.textContent); });
    /** double-occupancy amount per room type, from the Rate Grid rules (RV-06) @type {Record<string, number>} */
    const OCC_ADD = {};
    const occEl = document.querySelector('[data-occ-add]');
    String(occEl ? occEl.getAttribute('data-occ-add') : '').split(/\s+/).forEach((p) => { const [k, v] = p.split(':'); if (k && v) OCC_ADD[k] = num(v); });
    const NO_ADJ = /^(GROUP|CORP|AGENT|COMP)/;
    /** @type {Record<string, string>} */ const capText = {};
    first.querySelectorAll('.rb__capx').forEach((s) => { const m = /rb__cap--(\w+)/.exec(s.className); if (m) capText[m[1]] = s.textContent || ''; });
    const init = {
      rt: q('.rb__rt').value, rp: q('.rb__rp').value, acct: acctSel ? acctSel.value : '',
      rate: q('.rb-calc__rate').value, ad: q('.rb__ad').value, ch: q('.rb__ch').value,
      ages: (q('input[type="text"]:not([name])', first) || { value: '' }).value,
      disc: q('[name$="_discount"]').value, dtype: q('[name$="_discountType"]').value, reason: q('[name$="_discountReason"]').value,
      xbed: q('[name$="_extraBedPrice"]').value, xbedOn: !!(q('.rs05-xbed input[type="checkbox"]') || { checked: false }).checked,
    };

    // ---------- the two cards (rooms + guests in one, price in one) ----------
    const addId = `rs05-addons-${uid}`;
    const addSec = Array.from(form.querySelectorAll('section.rs05-sec')).find((x) => { const t = x.querySelector('.rs05-sec__t'); return !!t && /^Add-ons/.test((t.textContent || '').trim()); });
    const roomsSec = make(`<section class="rs05-card rs05-rooms" data-code="RS-05-C-rooms">
      <header class="rs05-card__h"><h3 class="rs05-sec__t">Rooms &amp; guests</h3><span class="field__hint">Up to ${MAX_ROOMS} rooms on one booking – each room has its own category, rate plan, guests and extra bed. For 6 rooms or more (Rooms treated as a group, Reservation Parameters RSS-14) pick “6 or more”: the group booking form opens.</span>
        <label class="rs05-ncount"><span class="rs05-ncount__l">Number of rooms</span><span class="field__wrap"><select class="field__input field__input--select rs05-nr__sel" id="cnt-${uid}" name="roomCount">${Array.from({ length: MAX_ROOMS }, (_, i) => `<option value="${i + 1}">${i + 1} room${i ? 's' : ''}</option>`).join('')}<option value="more">6 or more – group booking</option></select>${CHEV}</span></label>
      </header>
      <div class="rs05-rr rs05-rr--head" aria-hidden="true"><span>Room</span><span>Room category</span><span>Rate plan</span><span>Adults</span><span>Children</span><span>Child ages</span><span>Extra bed (₹ a night)</span><span class="rs05-c">Guests</span></div>
      <div class="rs05-rr-list"></div>
      <p class="field__hint rs05-rr__hint">${planHint} · ${adHint} · ${xbedHint} · Room no.: ${rnHint}</p>
      <details class="rs05-rr__cap"><summary>About the chosen room categories</summary><div class="rs05-rr__capb" aria-live="polite"></div></details>
    </section>`);
    const priceSec = make(`<section class="rs05-card rs05-psec" data-code="RS-05-C-price">
      <header class="rs05-card__h"><h3 class="rs05-sec__t">Price per night</h3><span class="rs05-card__a"><a class="btn btn--xs" href="${link('RS-05c')}" data-opens="RS-05c">Daily rate breakdown</a><a class="btn btn--xs" href="${link('RS-05d')}" data-opens="RS-05d">Add sharer</a>${addSec ? `<a class="btn btn--xs rs05-addbtn" href="#${addId}"><svg class="icon" width="14" height="14" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#package"/></svg>Add-ons &amp; extras</a>` : ''}</span></header>
      <div class="rs05-ptab" role="group" aria-label="Rate, discount, extra person, GST and grand total of every room">
        <div class="rs05-pr rs05-pr--head" aria-hidden="true"><span>Room</span><span>Rate per night (₹)</span><span>Discount</span><span>Reason (if price or discount changed)</span><span>Extra person (₹)</span><span class="rs05-r">GST</span><span>Grand total (₹)</span></div>
        <div class="rs05-pr-list"></div>
        <div class="rs05-pr rs05-pr--all"><span class="rs05-pr__all"><b>All rooms</b></span><span class="rs05-pr__e"></span><span class="rs05-pr__e"></span><span class="rs05-pr__e"></span><span class="rs05-pr__e"></span><span class="rs05-r rs05-pr__ta num"><b class="rs05-pt__tax">₹0.00</b></span><span class="rs05-pr__tg num"><b class="rs05-pt__gt">₹0.00</b></span></div>
      </div>
      <p class="field__hint">${rateHint}. The rate follows the Rate Grid (RV-06): single rate for 1 adult, plus the double-occupancy amount for 2 adults (not for group, corporate or agent rates). Type the <b>rate</b> and the tax and grand total follow; or type the <b>grand total</b> and the rate is worked back. GST 5 % up to ₹7,500 a night, 18 % above (Setup → Taxes); the extra person charge is not taxed. A discount above 5 % needs approval.</p>
    </section>`);
    stay.insertBefore(roomsSec, stay.firstChild);
    stay.insertBefore(priceSec, first);
    first.remove();
    const oldMem = form.querySelector('.rs05-mem'); if (oldMem) oldMem.remove();

    // ---------- Add-ons & extras: a pop-up opened from the button next to "Add sharer" ----------
    /** @type {HTMLElement | null} */ let addModal = null;
    const nightAdj = { tot: 0, tax: 0 };            // change of the night rates typed in "Rate for each night"
    if (addSec) {
      const x = '<svg class="icon" width="18" height="18" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#x"/></svg>';
      const modal = make(`<div class="modal modal--lg rs05-addmodal" id="${addId}" data-code="RS-05-C-addons" role="dialog" aria-modal="true" aria-labelledby="${addId}-t">
        <a class="modal__backdrop" href="#" aria-label="Close" tabindex="-1"></a>
        <div class="modal__box">
          <div class="modal__head"><div><h2 class="modal__title" id="${addId}-t">Add-ons &amp; extras</h2><p class="modal__desc">Tick an extra to add it to this booking.</p></div><a class="modal__close" href="#" aria-label="Close">${x}</a></div>
          <div class="modal__body"></div>
          <div class="modal__foot"><a class="btn btn--primary" href="#">Done</a></div>
        </div>
      </div>`);
      const body = /** @type {HTMLElement} */ (modal.querySelector('.modal__body'));
      const inner = addSec.querySelector('.rs05-sec__b');
      body.append(...Array.from((inner || addSec).childNodes));
      const c = form.querySelector('a[data-opens="RS-05c"]');
      const cm = c ? document.getElementById((c.getAttribute('href') || '').replace('#', '')) : null;
      (cm && cm.parentElement ? cm.parentElement : form.parentElement || document.body).appendChild(modal);
      addSec.remove();
      addModal = modal;
    }

    // ---------- Rate for each night: the room rate of a night is typed right in the table ----------
    const nightT = form.querySelector('.rs05-nights[data-code="RS-05-C-nights"] table');
    if (nightT) {
      const trs = Array.from(nightT.querySelectorAll('tbody tr'));
      const totRow = nightT.querySelector('tr.rs05-tot');
      const rows = trs.filter((t) => t !== totRow);
      rows.forEach((t) => {
        const td = t.children[3]; if (!td) return;
        const night = (t.children[0].textContent || '').trim();
        td.innerHTML = `<span class="field__wrap field__wrap--money rs05-nrate"><span class="field__prefix">₹</span><input class="field__input num rs05-nrate__in" inputmode="decimal" aria-label="Room rate for ${night}" value="${inr(num(td.textContent))}"></span>`;
      });
      const recalc = () => {
        let sr = 0, sg = 0, st = 0;
        rows.forEach((t) => {
          const inp = /** @type {HTMLInputElement | null} */ (t.querySelector('.rs05-nrate__in')); if (!inp) return;
          const rate = num(inp.value), tax = r2(rate * (rate <= SLAB ? LOW : HIGH) / 100);
          t.children[4].textContent = '₹' + inr(tax); t.children[5].textContent = '₹' + inr(r2(rate + tax));
          sr += rate; sg += tax; st += rate + tax;
        });
        if (totRow) { totRow.children[3].innerHTML = '<b></b>'; totRow.children[4].innerHTML = '<b></b>'; totRow.children[5].innerHTML = '<b></b>';
          /** @type {HTMLElement} */ (totRow.children[3].firstElementChild).textContent = '₹' + inr(r2(sr));
          /** @type {HTMLElement} */ (totRow.children[4].firstElementChild).textContent = '₹' + inr(r2(sg));
          /** @type {HTMLElement} */ (totRow.children[5].firstElementChild).textContent = '₹' + inr(r2(st)); }
        if (!base) base = { tot: r2(st), tax: r2(sg) };
        nightAdj.tot = r2(st - base.tot); nightAdj.tax = r2(sg - base.tax);
      };
      /** @type {{tot: number, tax: number} | null} */ let base = null;
      nightT.addEventListener('input', () => { recalc(); updateSummary(); });
      nightT.addEventListener('change', (e) => { const t = /** @type {HTMLInputElement} */ (e.target); if (t.classList && t.classList.contains('rs05-nrate__in')) { t.value = inr(num(t.value)); recalc(); updateSummary(); } });
      recalc();
    }


    // ---------- Extras & final price ----------
    const totSec = make(`<section class="rs05-card rs05-tsec" data-code="RS-05-C-total">
      <header class="rs05-card__h"><h3 class="rs05-sec__t">Extras &amp; final price</h3><span class="field__hint">Extras ticked in Add-ons &amp; extras are added to the room price. Change a price or quantity here or in the pop-up – both stay the same.</span>${addSec ? `<span class="rs05-card__a"><a class="btn btn--xs rs05-addbtn" href="#${addId}">Add-ons &amp; extras</a></span>` : ''}</header>
      <div class="rs05-xt">
        <div class="rs05-xr rs05-xr--head" aria-hidden="true"><span>Extra</span><span>Price (₹)</span><span>Qty</span><span>Charged</span><span class="rs05-r">GST</span><span class="rs05-r">Amount incl. GST</span></div>
        <div class="rs05-xr-list"></div>
        <p class="field__hint rs05-xr__none">No extras added yet – tick them in “Add-ons &amp; extras”.</p>
      </div>
      <dl class="rs05-fin">
        <div><dt>Rooms · before GST</dt><dd class="num rs05-fin__rn">₹0.00</dd></div>
        <div class="rs05-fin__adj" hidden><dt>↳ includes changed night rates · incl. GST</dt><dd class="num rs05-fin__adj-v">₹0.00</dd></div>
        <div><dt>GST on rooms</dt><dd class="num rs05-fin__rt">₹0.00</dd></div>
        <div class="rs05-fin__ex"><dt>Extras · before GST</dt><dd class="num rs05-fin__en">₹0.00</dd></div>
        <div class="rs05-fin__ex"><dt>GST on extras</dt><dd class="num rs05-fin__et">₹0.00</dd></div>
        <div class="rs05-fin__g"><dt>Final price · incl. all GST</dt><dd class="num rs05-fin__gt">₹0.00</dd></div>
      </dl>
    </section>`);
    stay.insertBefore(totSec, priceSec.nextSibling);
    const xList = /** @type {HTMLElement} */ (totSec.querySelector('.rs05-xr-list'));
    const xNone = /** @type {HTMLElement} */ (totSec.querySelector('.rs05-xr__none'));
    const fin = (/** @type {string} */ c) => /** @type {HTMLElement} */ (totSec.querySelector('.rs05-fin__' + c));

    /** @type {{chk: HTMLInputElement, price: HTMLInputElement, qty: HTMLInputElement, name: () => string, pct: number, perNight: boolean, row: HTMLElement, pIn: HTMLInputElement, qIn: HTMLInputElement, times: HTMLElement, gst: HTMLElement, amt: HTMLElement}[]} */
    const extras = [];
    if (addModal) {
      addModal.querySelectorAll('tbody tr').forEach((tr) => {
        const chk = /** @type {HTMLInputElement | null} */ (tr.querySelector('td[data-sel] input[type="checkbox"]'));
        const price = /** @type {HTMLInputElement | null} */ (tr.querySelector('input[name$="_price"]'));
        const qty = /** @type {HTMLInputElement | null} */ (tr.querySelector('input[name$="_qty"]'));
        if (!chk || !price || !qty) return;
        const nameIn = /** @type {HTMLInputElement | null} */ (tr.querySelector('input[name$="_name"]'));
        const hint = (tr.querySelector('.field__hint') || { textContent: '' }).textContent || '';
        const g = /GST (\d+(?:\.\d+)?)\s*%/.exec(hint);
        const nameTd = tr.querySelector('td[data-t]');
        const name = () => nameIn ? (nameIn.value.trim() || 'Other extra') : (nameTd && nameTd.firstChild ? (nameTd.firstChild.textContent || '').trim() : 'Extra');
        const row = make(`<div class="rs05-xr" hidden>
          <span class="rs05-xr__n"><b></b></span>
          <label class="rs05-pr__f"><span class="rs05-pr__lab">Price (₹)</span><span class="field__wrap field__wrap--money"><span class="field__prefix">₹</span><input class="field__input num rs05-xr__p" inputmode="decimal" value=""></span></label>
          <label class="rs05-pr__f"><span class="rs05-pr__lab">Qty</span><input class="field__input num rs05-xr__q" type="number" min="1" value="1"></label>
          <span class="rs05-xr__t"><span class="rs05-pr__lab">Charged</span><span class="rs05-xr__tv"></span></span>
          <span class="rs05-r rs05-xr__g"><span class="rs05-pr__lab">GST</span><span class="rs05-xr__gv num"></span></span>
          <span class="rs05-r rs05-xr__a"><span class="rs05-pr__lab">Amount incl. GST</span><b class="num rs05-xr__av"></b></span>
        </div>`);
        xList.appendChild(row);
        extras.push({ chk, price, qty, name, pct: g ? parseFloat(g[1]) : 18, perNight: /per night/i.test(hint), row,
          pIn: /** @type {HTMLInputElement} */ (row.querySelector('.rs05-xr__p')), qIn: /** @type {HTMLInputElement} */ (row.querySelector('.rs05-xr__q')),
          times: /** @type {HTMLElement} */ (row.querySelector('.rs05-xr__tv')), gst: /** @type {HTMLElement} */ (row.querySelector('.rs05-xr__gv')), amt: /** @type {HTMLElement} */ (row.querySelector('.rs05-xr__av')) });
      });
      // a price or quantity typed in the list goes back into the pop-up, and the other way round
      xList.addEventListener('input', (e) => {
        const t = /** @type {HTMLInputElement} */ (e.target);
        extras.forEach((x) => { if (t === x.pIn) { x.price.value = x.pIn.value; if (!x.chk.checked) x.chk.checked = true; } if (t === x.qIn) { x.qty.value = x.qIn.value; } });
        updateSummary();
      });
      xList.addEventListener('change', (e) => { const t = /** @type {HTMLInputElement} */ (e.target); extras.forEach((x) => { if (t === x.pIn) { x.pIn.value = inr(num(x.pIn.value)); x.price.value = x.pIn.value; updateSummary(); } }); });
      const fromModal = () => updateSummary();
      addModal.addEventListener('input', fromModal); addModal.addEventListener('change', fromModal);
    }
    /** shows the ticked extras and returns their total before / GST for the whole stay @param {number} nights */
    const extrasCalc = (nights) => {
      let net = 0, tax = 0, n = 0;
      extras.forEach((x) => {
        const on = x.chk.checked;
        x.row.hidden = !on;
        if (!on) return;
        n++;
        const price = num(x.price.value), qty = Math.max(0, num(x.qty.value)), times = x.perNight ? nights : 1;
        const a = r2(price * qty * times), t = r2(a * x.pct / 100);
        net += a; tax += t;
        const nm = x.row.querySelector('.rs05-xr__n b'); if (nm) nm.textContent = x.name();
        if (document.activeElement !== x.pIn) x.pIn.value = x.price.value;
        if (document.activeElement !== x.qIn) x.qIn.value = x.qty.value;
        x.times.textContent = x.perNight ? `${qty} × ${times} night${times === 1 ? '' : 's'}` : `${qty} × once`;
        x.gst.textContent = `${x.pct} % · ₹${inr(t)}`;
        x.amt.textContent = '₹' + inr(r2(a + t));
      });
      xNone.hidden = n > 0;
      return { net: r2(net), tax: r2(tax) };
    };

    const rrList = /** @type {HTMLElement} */ (roomsSec.querySelector('.rs05-rr-list'));
    const capDet = /** @type {HTMLDetailsElement} */ (roomsSec.querySelector('.rs05-rr__cap'));
    const capBox = /** @type {HTMLElement} */ (roomsSec.querySelector('.rs05-rr__capb'));
    const pBody = /** @type {HTMLElement} */ (priceSec.querySelector('.rs05-pr-list'));
    const ptTax = /** @type {HTMLElement} */ (priceSec.querySelector('.rs05-pt__tax'));
    const ptGt = /** @type {HTMLElement} */ (priceSec.querySelector('.rs05-pt__gt'));

    const more = /** @type {HTMLElement | null} */ (form.querySelector('.rs05-more'));
    const moreN = more && more.querySelector('.rs05-more__n');
    const addBtn = more && more.querySelector('a.btn');

    /** @type {{rr: HTMLElement, gr: HTMLElement, pr: HTMLElement, rateTouched: boolean, xpTouched: boolean}[]} */
    const rooms = [];

    /** @param {number} k */
    const buildRow = (k) => {
      const idp = `${uid}-${k}`, L = (/** @type {string} */ t) => `<span class="rs05-rr__l">${t}</span>`;
      const rr = make(`<div class="rs05-rr" data-room="${k}">
        <span class="rs05-rr__t"><b>Room ${k}</b></span>
        <div class="rs05-rr__c">${L('Room category')}<span class="field__wrap"><select class="field__input field__input--select rb__rt" id="rt-${idp}" name="room${k}_roomType" aria-label="Room ${k} category">${rtOpts}</select>${CHEV}</span></div>
        <div class="rs05-rr__c">${L('Rate plan')}<span class="field__wrap"><select class="field__input field__input--select rb__rp" id="rp-${idp}" name="room${k}_ratePlan" aria-label="Room ${k} rate plan">${rpOpts}</select>${CHEV}</span></div>
        <label class="rs05-rr__c">${L('Adults')}<input class="field__input num rb__ad" type="number" min="1" max="5" name="room${k}_adults" aria-label="Room ${k} adults" value="2"></label>
        <label class="rs05-rr__c">${L('Children')}<input class="field__input num rb__ch" type="number" min="0" max="3" name="room${k}_children" aria-label="Room ${k} children" value="0"></label>
        <label class="rs05-rr__c">${L('Child ages')}<input class="field__input rb__ages" type="text" name="room${k}_childAges" aria-label="Room ${k} child ages" placeholder="e.g. 4, 9" value=""></label>
        <span class="rs05-rr__c rs05-rr__x">${L('Extra bed (₹ a night)')}<span class="rs05-rr__xi"><label class="sw"><input type="checkbox" role="switch" name="room${k}_extraBed" aria-label="Room ${k} extra bed"><span class="sw__track"></span></label><span class="field__wrap field__wrap--money"><span class="field__prefix">₹</span><input class="field__input num rb__xbed" name="room${k}_extraBedPrice" inputmode="decimal" aria-label="Room ${k} extra bed price" value="${init.xbed}"></span></span></span>
        <span class="rs05-rr__c rs05-rr__g">${L('Guests')}<b class="num rs05-gr__tot">2</b></span>
        <div class="rs05-rr__c rs05-rr__rn">${L('Room no.')}<span class="field__wrap"><select class="field__input field__input--select rb__rn" id="rn-${idp}" name="room${k}_roomNo" aria-label="Room ${k} room number (Front Office only)" title="Only Front Office users can choose a room – others leave it for Front Desk">${rnOpts}</select>${CHEV}</span></div>
        <div class="field rs05-rr__acct" hidden><label class="field__label" for="ac-${idp}">Room ${k} · corporate / agent account</label><div class="field__wrap"><select class="field__input field__input--select rb__acs" id="ac-${idp}" name="room${k}_account">${acctOpts}</select>${CHEV}</div><span class="field__hint">${acctHint}</span></div>
      </div>`);
      const pr = make(`<div class="rs05-pr" data-room="${k}">
        <span class="rs05-pr__t"><b>Room ${k}</b><span class="rs05-pr__c"></span></span>
        <label class="rs05-pr__f"><span class="rs05-pr__lab">Rate per night (₹)</span><span class="field__wrap field__wrap--money"><span class="field__prefix">₹</span><input class="field__input num rb-calc__rate" name="room${k}_customRate" inputmode="decimal" aria-label="Room ${k} rate per night" value=""></span></label>
        <span class="rs05-pr__f"><span class="rs05-pr__lab">Discount</span><span class="rb__disc rs05-pr__d"><input class="field__input num" name="room${k}_discount" type="number" min="0" step="0.01" aria-label="Room ${k} discount" value="0"><select class="field__input field__input--select" name="room${k}_discountType" aria-label="Room ${k} discount type">${dtypeOpts}</select></span></span>
        <label class="rs05-pr__f"><span class="rs05-pr__lab">Reason</span><select class="field__input field__input--select rs05-pr__r" name="room${k}_discountReason" aria-label="Room ${k} reason for the price or discount">${reasonOpts}</select></label>
        <label class="rs05-pr__f"><span class="rs05-pr__lab">Extra person (₹)</span><span class="field__wrap field__wrap--money"><span class="field__prefix">₹</span><input class="field__input num rb-calc__xp" name="room${k}_extraPerson" inputmode="decimal" aria-label="Room ${k} extra person charge" value="0.00"></span></label>
        <span class="rs05-r rs05-pr__g"><span class="rs05-pr__lab">GST</span><span class="rb-calc__tax num">₹0.00</span><span class="rb-calc__slab">18 %</span></span>
        <label class="rs05-pr__f"><span class="rs05-pr__lab">Grand total (₹)</span><span class="field__wrap field__wrap--money"><span class="field__prefix">₹</span><input class="field__input num rb-calc__gt" name="room${k}_grandTotal" inputmode="decimal" aria-label="Room ${k} grand total" value=""></span></label>
      </div>`);
      // rooms and guests share one row, so the guest fields are looked up in the same element
      return { rr, gr: rr, pr, rateTouched: false, xpTouched: false };
    };

    // ---------- one room's numbers ----------
    /** @param {{rr: HTMLElement, gr: HTMLElement, pr: HTMLElement, rateTouched: boolean, xpTouched: boolean}} r */
    const handles = (r) => ({
      rate: /** @type {HTMLInputElement} */ (r.pr.querySelector('.rb-calc__rate')), xp: /** @type {HTMLInputElement} */ (r.pr.querySelector('.rb-calc__xp')),
      gt: /** @type {HTMLInputElement} */ (r.pr.querySelector('.rb-calc__gt')), tax: /** @type {HTMLElement} */ (r.pr.querySelector('.rb-calc__tax')),
      slab: /** @type {HTMLElement} */ (r.pr.querySelector('.rb-calc__slab')),
      disc: /** @type {HTMLInputElement} */ (r.pr.querySelector('[name$="_discount"]')), dtype: /** @type {HTMLSelectElement} */ (r.pr.querySelector('[name$="_discountType"]')),
      rt: /** @type {HTMLSelectElement} */ (r.rr.querySelector('.rb__rt')), rp: /** @type {HTMLSelectElement} */ (r.rr.querySelector('.rb__rp')),
      ad: /** @type {HTMLInputElement} */ (r.gr.querySelector('.rb__ad')), ch: /** @type {HTMLInputElement} */ (r.gr.querySelector('.rb__ch')),
      xbed: /** @type {HTMLInputElement} */ (r.gr.querySelector('.rb__xbed')),
    });
    const discounted = (/** @type {any} */ h, /** @type {number} */ rate) => {
      const d = num(h.disc.value);
      return h.dtype.value === 'amt' ? Math.max(0, rate - d) : rate * (1 - d / 100);
    };
    const undiscounted = (/** @type {any} */ h, /** @type {number} */ e) => {
      const d = num(h.disc.value);
      if (h.dtype.value === 'amt') return e + d;
      return d >= 100 ? e : e / (1 - d / 100);
    };
    const show = (/** @type {any} */ r, /** @type {any} */ h, /** @type {number} */ taxable, /** @type {number} */ g) => {
      const pct = taxable <= SLAB ? LOW : HIGH;
      const tax = r2(g - taxable - num(h.xp.value));
      h.slab.textContent = pct + ' %';
      h.tax.textContent = '₹' + inr(tax);
      r.pr.setAttribute('data-gt', String(g));
      r.pr.setAttribute('data-tax', String(tax));
    };
    const forward = (/** @type {any} */ r) => {
      const h = handles(r);
      if (!r.xpTouched) h.xp.value = inr(Math.max(0, num(h.ad.value) - 2) * num(h.xbed.value));
      const taxable = r2(discounted(h, num(h.rate.value)));
      const pct = taxable <= SLAB ? LOW : HIGH;
      const g = r2(taxable + r2(taxable * pct / 100) + num(h.xp.value));
      h.gt.value = inr(g);
      show(r, h, taxable, g);
    };
    const reverse = (/** @type {any} */ r) => {
      const h = handles(r);
      if (!r.xpTouched) h.xp.value = inr(Math.max(0, num(h.ad.value) - 2) * num(h.xbed.value));
      const g = num(h.gt.value);
      const roomG = Math.max(0, g - num(h.xp.value));
      const taxable = r2(roomG <= SLAB * (1 + LOW / 100) ? roomG / (1 + LOW / 100) : roomG / (1 + HIGH / 100));
      h.rate.value = inr(r2(undiscounted(h, taxable)));
      r.rateTouched = true;
      show(r, h, taxable, g);
    };
    const fetched = (/** @type {any} */ r) => {
      const h = handles(r);
      if (r.rateTouched) return;
      const v = fetchedRate[`${h.rt.value}-${h.rp.value}`];
      const add = num(h.ad.value) >= 2 && !NO_ADJ.test(h.rp.value) ? (OCC_ADD[h.rt.value] || 0) : 0;
      if (v !== undefined) h.rate.value = inr(v + add);
    };

    // ---------- the Booking summary ----------
    const nightsField = Array.from(form.querySelectorAll('.field__label')).filter((l) => /^Nights/.test((l.textContent || '').trim())).map((l) => l.closest('.field')).filter(Boolean)[0];
    const nightsIn = /** @type {HTMLInputElement | null} */ (nightsField ? nightsField.querySelector('input') : null);
    const typeText = (/** @type {any} */ r) => { const s = /** @type {HTMLSelectElement} */ (r.rr.querySelector('.rb__rt')); return s.selectedOptions[0] ? s.selectedOptions[0].text : ''; };
    const updateSummary = () => {
      const box = form.querySelector('.rs05-ticket'); if (!box) return;
      const nights = Math.max(1, Math.floor(num(nightsIn ? nightsIn.value : '1')));
      let perNight = 0, tax = 0;
      rooms.forEach((r) => { perNight += num(r.pr.getAttribute('data-gt') || '0'); tax += num(r.pr.getAttribute('data-tax') || '0'); });
      const ex = extrasCalc(nights);
      const roomTot = r2(perNight * nights + nightAdj.tot), roomTax = r2(tax * nights + nightAdj.tax), roomNet = r2(roomTot - roomTax);
      const total = r2(roomTot + ex.net + ex.tax), taxT = r2(roomTax + ex.tax), net = roomNet;
      const kv = box.querySelectorAll('dl.s-kv');
      const dd = (/** @type {Element | undefined} */ dl, /** @type {string} */ label) => {
        if (!dl) return null;
        const t = Array.from(dl.querySelectorAll('dt')).find((x) => (x.textContent || '').trim() === label);
        return t ? /** @type {HTMLElement | null} */ (t.nextElementSibling) : null;
      };
      /** @type {Record<string, number>} */ const byType = {};
      rooms.forEach((r) => { const h = handles(r); const key = `${typeText(r)} · ${h.rp.value}`; byType[key] = (byType[key] || 0) + 1; });
      const stayDd = dd(kv[0], 'Stay'); if (stayDd) stayDd.textContent = (stayDd.textContent || '').replace(/· \d+ nights?/, `· ${nights} night${nights === 1 ? '' : 's'}`);
      const roomsDd = dd(kv[0], 'Rooms'); if (roomsDd) roomsDd.textContent = Object.entries(byType).map(([k, c]) => `${c} × ${k}`).join(' · ');
      const gDd = dd(kv[0], 'Guests');
      if (gDd) { let ad = 0, ch = 0; rooms.forEach((r) => { const h = handles(r); ad += Math.max(0, Math.floor(num(h.ad.value))); ch += Math.max(0, Math.floor(num(h.ch.value))); }); gDd.textContent = `${ad} adult${ad === 1 ? '' : 's'}${ch ? ', ' + ch + ' child' + (ch === 1 ? '' : 'ren') : ''}${rooms.length > 1 ? ' · ' + (ad + ch) + ' in all' : ''}`; }
      const set = (/** @type {Element | null} */ e, /** @type {string} */ t) => { if (e) e.textContent = t; };
      set(dd(kv[1], 'Room charges'), '₹' + inr(net));
      // an "Extras" line of its own in the summary, shown only while an extra is ticked
      const rcDd = dd(kv[1], 'Room charges');
      if (rcDd && kv[1] && !kv[1].querySelector('.rs05-sum-ex')) {
        const dt = document.createElement('dt'); dt.className = 'rs05-sum-ex'; dt.textContent = 'Extras';
        const d2 = document.createElement('dd'); d2.className = 'rs05-sum-ex rs05-sum-ex__v';
        rcDd.after(dt, d2);
      }
      kv[1] && kv[1].querySelectorAll('.rs05-sum-ex').forEach((e) => { /** @type {HTMLElement} */ (e).hidden = ex.net === 0; if (e.classList.contains('rs05-sum-ex__v')) e.textContent = '₹' + inr(ex.net); });
      set(fin('rn'), '₹' + inr(net)); set(fin('rt'), '₹' + inr(roomTax));
      set(fin('en'), '₹' + inr(ex.net)); set(fin('et'), '₹' + inr(ex.tax)); set(fin('gt'), '₹' + inr(total));
      totSec.querySelectorAll('.rs05-fin__ex').forEach((e) => { /** @type {HTMLElement} */ (e).hidden = ex.net === 0; });
      const adjRow = /** @type {HTMLElement} */ (fin('adj')); adjRow.hidden = nightAdj.tot === 0; set(fin('adj-v'), (nightAdj.tot < 0 ? '− ' : '+ ') + '₹' + inr(Math.abs(nightAdj.tot)));
      set(dd(kv[1], 'CGST'), '₹' + inr(r2(taxT / 2))); set(dd(kv[1], 'SGST'), '₹' + inr(r2(taxT - r2(taxT / 2))));
      const tot = kv[1] && Array.from(kv[1].querySelectorAll('dt')).find((x) => /Total/.test(x.textContent || ''));
      if (tot && tot.nextElementSibling && tot.nextElementSibling.firstElementChild) set(tot.nextElementSibling.firstElementChild, '₹' + inr(total));
      set(box.querySelector('.rs05-ticket__tot strong'), '₹' + inr(total));
      set(box.querySelector('.rs05-ticket__tot small b'), '₹' + inr(r2(perNight)));
      ptTax.textContent = '₹' + inr(r2(tax)); ptGt.textContent = '₹' + inr(r2(perNight));
    };

    /** labels, guest totals, account pickers, capacity text, summary */
    const refresh = () => {
      const n = rooms.length;
      /** @type {Set<string>} */ const types = new Set();
      rooms.forEach((r, i) => {
        const k = i + 1, h = handles(r), type = typeText(r), tot = Math.max(0, num(h.ad.value)) + Math.max(0, num(h.ch.value));
        const pc = r.pr.querySelector('.rs05-pr__c'); if (pc) pc.textContent = `${type} · ${h.rp.value}`;
        const gt = r.gr.querySelector('.rs05-gr__tot'); if (gt) gt.textContent = String(tot);
        const acct = /** @type {HTMLElement | null} */ (r.rr.querySelector('.rs05-rr__acct'));
        if (acct) acct.hidden = !(h.rp.value === 'CORP' || h.rp.value === 'AGENT');
        types.add(h.rt.value);
        r.rr.dataset.room = String(k);
      });
      capBox.textContent = '';
      types.forEach((t) => {
        if (!capText[t]) return;
        const p = document.createElement('p'); p.className = 'field__hint';
        const opt = rooms.map((r) => /** @type {HTMLSelectElement} */ (r.rr.querySelector('.rb__rt'))).find((s) => s.value === t);
        const name = opt && opt.selectedOptions[0] ? opt.selectedOptions[0].text : t;
        p.innerHTML = `<b></b> `; /** @type {HTMLElement} */ (p.firstElementChild).textContent = name + ':'; p.append(capText[t]);
        capBox.appendChild(p);
      });
      updateSummary();
      if (moreN) moreN.innerHTML = `Rooms in this booking: <b>${n}</b> of ${MAX_ROOMS} · <a href="#RS-05-togroup" data-opens="RS-05-togroup">need more than 5? convert to a group</a>`;
      if (addBtn) addBtn.toggleAttribute('hidden', n >= MAX_ROOMS);
    };

    const selEl = () => /** @type {HTMLSelectElement} */ (roomsSec.querySelector('.rs05-nr__sel'));
    const setRooms = (/** @type {number} */ n) => {
      n = Math.max(1, Math.min(MAX_ROOMS, n));
      while (rooms.length < n) {
        const k = rooms.length + 1;
        const r = buildRow(k);
        if (k === 1) {
          // room 1 starts with the values of the page
          /** @type {HTMLSelectElement} */ (r.rr.querySelector('.rb__rt')).value = init.rt;
          /** @type {HTMLSelectElement} */ (r.rr.querySelector('.rb__rp')).value = init.rp;
          /** @type {HTMLSelectElement} */ (r.rr.querySelector('.rb__acs')).value = init.acct;
          /** @type {HTMLInputElement} */ (r.gr.querySelector('.rb__ad')).value = init.ad;
          /** @type {HTMLInputElement} */ (r.gr.querySelector('.rb__ch')).value = init.ch;
          /** @type {HTMLInputElement} */ (r.gr.querySelector('.rb__ages')).value = init.ages;
          /** @type {HTMLInputElement} */ (r.gr.querySelector('[name$="_extraBed"]')).checked = init.xbedOn;
          /** @type {HTMLInputElement} */ (r.pr.querySelector('[name$="_discount"]')).value = init.disc;
          /** @type {HTMLSelectElement} */ (r.pr.querySelector('[name$="_discountType"]')).value = init.dtype;
          /** @type {HTMLSelectElement} */ (r.pr.querySelector('[name$="_discountReason"]')).value = init.reason;
          /** @type {HTMLInputElement} */ (r.pr.querySelector('.rb-calc__rate')).value = init.rate;
          r.rateTouched = false;
        } else {
          const r1 = rooms[0], h1 = handles(r1);
          /** @type {HTMLSelectElement} */ (r.rr.querySelector('.rb__rt')).value = h1.rt.value;
          /** @type {HTMLSelectElement} */ (r.rr.querySelector('.rb__rp')).value = h1.rp.value;
          /** @type {HTMLSelectElement} */ (r.pr.querySelector('[name$="_discountType"]')).value = init.dtype;
          /** @type {HTMLSelectElement} */ (r.pr.querySelector('[name$="_discountReason"]')).value = '';
        }
        rrList.appendChild(r.rr); pBody.appendChild(r.pr);
        rooms.push(r);
        if (k > 1) fetched(r);
        forward(r);
      }
      while (rooms.length > n) {
        const r = /** @type {any} */ (rooms.pop());
        r.rr.remove(); r.pr.remove();
      }
      selEl().value = String(n);
      capDet.open = n === 1;
      refresh();
    };

    // ---------- events ----------
    /** @param {Event} e */
    const onField = (e) => {
      const t = /** @type {HTMLElement} */ (e.target);
      const host = /** @type {HTMLElement | null} */ (t.closest('[data-room]'));
      if (!host || !host.dataset.room) return;
      const r = rooms[Number(host.dataset.room) - 1]; if (!r) return;
      const h = handles(r);
      if (t === h.rt || t === h.rp) { fetched(r); forward(r); }
      else if (t === h.rate) { r.rateTouched = h.rate.value.trim() !== ''; forward(r); }
      else if (t === h.gt) reverse(r);
      else if (t === h.xp) { r.xpTouched = h.xp.value.trim() !== ''; forward(r); }
      else if (t === h.ad) { fetched(r); forward(r); }
      else if (t === h.xbed || t === h.disc || t === h.dtype) forward(r);
    };
    form.addEventListener('input', onField);
    form.addEventListener('change', (e) => { onField(e); refresh(); });
    form.addEventListener('input', refresh);
    if (addBtn) addBtn.addEventListener('click', (e) => { e.preventDefault(); setRooms(rooms.length + 1); roomsSec.scrollIntoView({ behavior: 'smooth', block: 'center' }); });
    window.addEventListener('pageshow', () => { const s = selEl(); if (s.value === 'more') s.value = String(rooms.length); });

    setRooms(1);
    selEl().addEventListener('change', () => {
      const s = selEl();
      if (s.value === 'more') { location.href = `${GROUP_URL}?rooms=${MAX_ROOMS + 1}`; return; }
      setRooms(Number(s.value));
    });
  });
})();
