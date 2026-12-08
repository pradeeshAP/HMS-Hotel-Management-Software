"""Items 282 / 283: Cashier Shift (FD-18).
282 – Shift activity is read only: it fills itself from the payments, paid-outs and exchanges taken at Front Office; a note
      says so and nothing can be added there.
283 – Petty cash payment: a 'Petty cash voucher' button (activity + main page) opens the voucher form (voucher no.
      PCV-26-27-nnnnnn, paid to, expense head, amount, approved by, received by); 'Save & print voucher' shows the A4/half
      voucher to be signed and kept with the cash. At close (close.html) and in the shift report the petty cash vouchers are
      shown separately (this shift: none yet, ₹0.00). Rules in FDS-13 (allowed, limit per voucher, approval above,
      expense heads). Idempotent."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr


def nl(t, x):
    return x.replace(chr(13) + chr(10), chr(10)).replace(chr(10), chr(13) + chr(10)) if chr(13) + chr(10) in t else x


I = lambda n, w=16: '<svg class="icon" width="%d" height="%d" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#%s"/></svg>' % (w, w, n)
CHEV = '<svg class="icon field__chevron" viewBox="0 0 24 24" aria-hidden="true"><use href="/assets/icons/sprite.svg#chevron-down"/></svg>'
HEADS = ['Stationery &amp; printing', 'Courier &amp; postage', 'Local conveyance', 'Small repairs', 'Staff welfare', 'Guest amenities – small purchase', 'Other']
D = 'front-desk/fd-18-cashier-shift/'


def sel(id_, name, opts, label, hint=None):
    o = ''.join('<option>%s</option>' % x for x in opts)
    h = '<span class="field__hint">%s</span>' % hint if hint else ''
    return ('<div class="field" data-fw="s"><label class="field__label" for="%s">%s <span class="field__req" title="Required">*</span></label>'
            '<div class="field__wrap"><select class="field__input field__input--select" id="%s" name="%s" required>%s</select>%s</div>%s</div>'
            % (id_, label, id_, name, o, CHEV, h))


FORM = '\n'.join([
    '<div class="modal modal--lg" id="pcv-new" data-code="FD-18-pcv" role="dialog" aria-modal="true" aria-labelledby="pcv-new-t">',
    '<a class="modal__backdrop" href="#main" aria-label="Close without saving" tabindex="-1"></a>',
    '<form class="modal__box" action="#pcv-print" method="get">',
    '<div class="modal__head"><div><h2 class="modal__title" id="pcv-new-t">Petty cash payment</h2>',
    '<p class="modal__desc">Cash paid from this counter for a small hotel expense. A voucher is printed, signed and kept with the cash; at close it is shown separately from the cash counted.</p></div>',
    '<a class="modal__close" href="#main" aria-label="Close">%s</a></div>' % I('x', 18),
    '<div class="modal__body"><div class="s-grid2">',
    '<div class="field" data-fw="s"><span class="field__label">Voucher no.</span><div class="fd-display">PCV2627000118</div><span class="field__hint">Next number from the number series (RSS-22)</span></div>',
    '<div class="field" data-fw="s"><span class="field__label">Counter · shift</span><div class="fd-display">Counter 1 · SH-0422-M · Sneha Joseph</div></div>',
    '<div class="field"><label class="field__label" for="pcv-to">Paid to <span class="field__req" title="Required">*</span></label><input class="field__input" id="pcv-to" type="text" name="to" required maxlength="60" placeholder="Person or shop, e.g. Willingdon Stationers"></div>',
    sel('pcv-head', 'head', HEADS, 'Expense head', 'Heads from Cashier Counters &amp; Shifts (FDS-13)'),
    '<div class="field" data-fw="s"><label class="field__label" for="pcv-amt">Amount <span class="field__req" title="Required">*</span></label><div class="field__wrap field__wrap--money"><span class="field__prefix">₹</span><input class="field__input num" id="pcv-amt" type="number" name="amt" required min="1" max="2000" step="0.01" value="350.00"></div><span class="field__hint">Up to ₹2,000 per voucher (FDS-13)</span></div>',
    sel('pcv-appr', 'appr', ['Meera Prem – Duty Manager', 'Front Office Manager'], 'Approved by', 'Above ₹1,000 the Front Office Manager approves'),
    '<div class="field" style="grid-column:1/-1"><label class="field__label" for="pcv-why">Purpose <span class="field__req" title="Required">*</span></label><input class="field__input" id="pcv-why" type="text" name="why" required maxlength="120" value="Printer paper and pens for the front desk"></div>',
    '<div class="field"><label class="field__label" for="pcv-rcv">Received by (name)</label><input class="field__input" id="pcv-rcv" type="text" name="rcv" maxlength="60" placeholder="Signs on the printed voucher"></div>',
    '<div class="field"><label class="field__label" for="pcv-bill">Bill / receipt no.</label><input class="field__input" id="pcv-bill" type="text" name="bill" maxlength="30" placeholder="If the shop gave a bill"></div>',
    '</div></div>',
    '<div class="modal__foot"><a class="btn" href="#main">Cancel</a><button class="btn btn--primary" type="submit">%sSave &amp; print voucher</button></div>' % I('printer'),
    '</form></div>',
    '<div class="modal modal--lg" id="pcv-print" data-code="FD-18-pcv-print" role="dialog" aria-modal="true" aria-labelledby="pcv-print-t">',
    '<a class="modal__backdrop" href="#main" aria-label="Close" tabindex="-1"></a>',
    '<div class="modal__box">',
    '<div class="modal__head"><div><h2 class="modal__title" id="pcv-print-t">Petty cash voucher PCV2627000118</h2><p class="modal__desc">Print, sign and keep the voucher with the cash in the drawer.</p></div>',
    '<a class="modal__close" href="#main" aria-label="Close">%s</a></div>' % I('x', 18),
    '<div class="modal__body"><article class="pcv-doc" data-doc-part>',
    '<header class="pcv-doc__h"><div><b>The Aviv Kochi</b><small>Bristow Road, Willingdon Island, Kochi 682 003 · GSTIN 32AACCE1226H1Z9</small></div><div class="pcv-doc__t">PETTY CASH VOUCHER<small>No. PCV2627000118 · 22 Oct 2026 09:30</small></div></header>',
    '<dl class="pcv-doc__g"><div><dt>Paid to</dt><dd>Willingdon Stationers</dd></div><div><dt>Expense head</dt><dd>Stationery &amp; printing</dd></div>',
    '<div><dt>Purpose</dt><dd>Printer paper and pens for the front desk</dd></div><div><dt>Amount</dt><dd><b>₹350.00</b> · Rupees three hundred and fifty only</dd></div>',
    '<div><dt>Paid from</dt><dd>Counter 1 · shift SH-0422-M · cashier Sneha Joseph</dd></div><div><dt>Approved by</dt><dd>Meera Prem – Duty Manager</dd></div></dl>',
    '<footer class="pcv-doc__s"><span>Cashier</span><span>Approved by</span><span>Received by</span></footer>',
    '</article></div>',
    '<div class="modal__foot"><a class="btn" href="#main">Close</a><button class="btn btn--primary" type="button" data-doc="print">%sPrint voucher</button></div>' % I('printer'),
    '</div></div>',
])
CSS = '''
/* 2026-12-04 (client 282 / 283): read-only activity note, petty cash voucher */
.sh-ro { display: flex; gap: 8px; align-items: flex-start; margin: 10px 0 0; padding: 8px 12px; border-radius: 10px; background: var(--surface-2, #f4f6f8); color: var(--ink-2); font-size: 12.5px; }
.sh-ro .icon { flex: none; margin-top: 2px; color: var(--em-600); }
.pcv-doc { padding: 18px 20px; border: 1px solid var(--line); border-radius: 10px; background: #fff; display: grid; gap: 14px; }
.pcv-doc__h { display: flex; justify-content: space-between; gap: 16px; padding-bottom: 10px; border-bottom: 1px solid var(--line); }
.pcv-doc__h b { font-family: var(--font-display); font-size: 17px; display: block; }
.pcv-doc__h small { display: block; color: var(--ink-3); font-size: 11.5px; }
.pcv-doc__t { text-align: right; font-weight: 700; letter-spacing: .06em; font-size: 13px; }
.pcv-doc__g { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px 22px; margin: 0; }
.pcv-doc__g dt { color: var(--ink-3); font-size: 10.5px; font-weight: 650; letter-spacing: .08em; text-transform: uppercase; }
.pcv-doc__g dd { margin: 1px 0 0; }
.pcv-doc__s { display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px; padding-top: 34px; }
.pcv-doc__s span { border-top: 1px solid var(--ink-3); padding-top: 4px; font-size: 11.5px; color: var(--ink-2); text-align: center; }
'''
BTN = '<a class="btn" href="#pcv-new">%sPetty cash voucher</a>' % I('receipt')

# ---- activity.html ----
P = D + 'activity.html'
s = rd(P)
if 'id="pcv-new"' not in s:
    s = s.replace(nl(s, '''<dd>EUR 300.00 · GBP 200.00</dd>
                    </div>
                  </dl>'''), nl(s, '''<dd>EUR 300.00 · GBP 200.00</dd>
                    </div>
                  </dl>
                  <p class="sh-ro">%sRead only – this activity fills itself from the payments, paid-outs and exchanges taken at Front Office (folio, check-out, advance deposits, paid-outs, foreign exchange). Nothing can be added here.</p>''' % I('lock', 14)), 1)
    s = s.replace(nl(s, '''<a class="btn" href="/front-desk/fd-27-front-office-log-book/#FD-P46" data-leads-to="FD-P46">
                      <svg class="icon" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#clipboard-list"/></svg>Handover note</a>'''),
                  nl(s, '''<a class="btn" href="/front-desk/fd-27-front-office-log-book/#FD-P46" data-leads-to="FD-P46">
                      <svg class="icon" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#clipboard-list"/></svg>Handover note</a>
                    ''') + BTN, 1)
    assert s.count('sh-ro') == 1 and s.count('#pcv-new') == 1, 'activity anchors'
    i = s.find('<details class="helpbox">')
    s = s[:i] + FORM + '\n' + s[i:]
    wr(P, s)
    c = D + 'activity.css'; wr(c, rd(c) + CSS)
    print('activity done')

# ---- close.html + report.html + index.html (shift report inside) ----
for f in ('close.html', 'report.html', 'index.html'):
    P = D + f
    s = rd(P)
    if 'etty cash vouchers' in s:
        continue
    n = 0
    if '₹5,000 float + ₹35,000 cash − ₹5,120 paid-outs − ₹28,800 exchange' in s:
        n += s.count('₹5,000 float + ₹35,000 cash − ₹5,120 paid-outs − ₹28,800 exchange')
        s = s.replace('₹5,000 float + ₹35,000 cash − ₹5,120 paid-outs − ₹28,800 exchange',
                      '₹5,000 float + ₹35,000 cash − ₹5,120 paid-outs − ₹28,800 exchange · petty cash vouchers ₹0.00 (none this shift) – kept with the cash, shown apart')
    # shift report reconciliation: a separate line after the refunds line
    m = re.search(r'(<tr[^>]*>\s*<t[dh][^>]*>\s*− Refunds\s*</t[dh]>\s*<t[dh][^>]*>[^<]*</t[dh]>\s*</tr>)', s)
    if m:
        row = m.group(1)
        new = row.replace('− Refunds', '− Petty cash vouchers (0) – shown apart, kept with the cash').replace('₹0.00', '₹0.00')
        s = s.replace(row, row + new, 1); n += 1
    if n:
        wr(P, s)
    print(f, 'lines', n)

# ---- index.html: button on the main page too ----
P = D + 'index.html'
s = rd(P)
if 'id="pcv-new"' not in s:
    i = s.find('<details class="helpbox">')
    s = s[:i] + FORM + '\n' + s[i:]
    wr(P, s)
    c = D + 'fd-18-cashier-shift.css'; wr(c, rd(c) + CSS)
    print('index form added')

# ---- FDS-13 rules ----
S = 'front-desk-setup/fds-13-cashier-counters-shifts/index.html'
t = rd(S)
if 'name="pc_on"' not in t:
    old = '''                      </span>Card batch settlement check</label>
                    <span class="field__hint">In night audit step 9</span>
                  </div>'''
    old = nl(t, old)
    assert old in t
    add = old + '''
                  <div class="field field--toggle">
                    <label class="sw" for="f246">
                      <input id="f246" type="checkbox" role="switch" name="pc_on" checked>
                      <span class="sw__track">
                      </span>Petty cash payments from the counter</label>
                    <span class="field__hint">Petty cash voucher on Cashier Shift (FD-18); shown apart at close</span>
                  </div>
                  <div class="field" data-fw="s">
                    <label class="field__label" for="f247">Petty cash limit per voucher</label>
                    <div class="field__wrap field__wrap--money"><span class="field__prefix">₹</span><input class="field__input num" id="f247" type="number" name="pc_max" value="2000" min="0" step="1"></div>
                  </div>
                  <div class="field" data-fw="s">
                    <label class="field__label" for="f248">Front Office Manager approves above</label>
                    <div class="field__wrap field__wrap--money"><span class="field__prefix">₹</span><input class="field__input num" id="f248" type="number" name="pc_appr" value="1000" min="0" step="1"></div>
                    <span class="field__hint">Below this the duty manager approves</span>
                  </div>
                  <div class="field" style="grid-column:1/-1">
                    <label class="field__label" for="f249">Petty cash expense heads</label>
                    <input class="field__input" id="f249" type="text" name="pc_heads" value="Stationery &amp; printing, Courier &amp; postage, Local conveyance, Small repairs, Staff welfare, Guest amenities – small purchase, Other">
                    <span class="field__hint">Offered on the petty cash voucher; each head posts to its expense account (FDS-29)</span>
                  </div>'''
    t = t.replace(old, nl(t, add), 1)
    wr(S, t)
    print('FDS-13 petty cash rules')

# ---- header button on every FD-18 page that has the form (index, activity already has it in the card) ----
P = D + 'index.html'
s = rd(P)
if 'href="#pcv-new"' not in s:
    k = s.find('Cash book</a>', s.find('page-header__actions')) + len('Cash book</a>')
    s = s[:k] + BTN + s[k:]
    wr(P, s); print('index button')
