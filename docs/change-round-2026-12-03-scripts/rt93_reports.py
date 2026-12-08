"""Items 93–98 (POS reports).
93 Voids and cancellations -> Cancelled Order Report; 94 new Complimentary Bill Report (RT-R11); 95 Discounts and complimentary -> Discount Report;
96 Room postings -> Settlement Summary (+ mode of settlement, MOD); 97 Not-billed KOTs -> KOT Report;
98 Steward performance (RT-R08) and GST outlet sales register (RT-R10) removed."""
import os, re, sys, shutil
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import ROOT, rd, wr, cut
from retire import retire
import rep

LIB = 'restaurant-pos/rt-11-outlet-reports/index.html'
FILES = [LIB, rep.AN01, rep.ANS01]


def rn(old, new, extra=()):
    for p in list(FILES) + list(extra):
        s = rd(p)
        if old in s:
            wr(p, s.replace(old, new))


# ---- 93 ------------------------------------------------------------------------------------------------
P = 'restaurant-pos/rt-r04-voids-and-cancellations/index.html'
rn('Voids and cancellations', 'Cancelled Order Report', [P])

# ---- 95 ------------------------------------------------------------------------------------------------
P5 = 'restaurant-pos/rt-r05-discounts-and-complimentary/index.html'
s = rd(P5)
if 'Discounts and complimentary' in s:
    s, n = re.subn(r'\s*<div class="field"><label class="field__label" for="rf-rt-r05-3">Type</label>.*?</div></div>', '', s, flags=re.S)
    wr(P5, s)
rn('Discounts and complimentary', 'Discount Report', [P5])

# ---- 94: new report RT-R11 -------------------------------------------------------------------------------
NEW = 'restaurant-pos/rt-r11-complimentary-bill-report'
if not os.path.isdir(os.path.join(ROOT, NEW)):
    os.makedirs(os.path.join(ROOT, NEW))
    src = rd(P5)
    css = rd('restaurant-pos/rt-r05-discounts-and-complimentary/rt-r05-discounts-and-complimentary.css')
    wr(NEW + '/rt-r11-complimentary-bill-report.css', css.replace('rt-r05', 'rt-r11').replace('RT-R05', 'RT-R11'))
    t = src.replace('rt-r05-discounts-and-complimentary', 'rt-r11-complimentary-bill-report').replace('RT-R05', 'RT-R11').replace('rt-r05', 'rt-r11').replace('Discount Report', 'Complimentary Bill Report')
    t = re.sub(r'<ul class="o3-sum rp-sum".*?</ul>', '<ul class="o3-sum rp-sum" style="grid-template-columns:repeat(2,minmax(0,1fr))"><li><b>1</b>complimentary bills</li><li><b>₹740.00</b>value waived (before GST)</li></ul>', t, count=1, flags=re.S)
    t = re.sub(r'<h2>Discounts</h2><table.*?</table>',
               '<h2>Complimentary bills</h2><table data-mc><thead><tr><th>Check</th><th>KOT</th><th>Table · outlet</th><th>Items</th><th>Value waived</th><th>Authorised by</th><th>Reason</th></tr></thead><tbody>'
               '<tr><td data-label="Check" data-t>4616</td><td data-label="KOT">HOT-261022-052</td><td data-label="Table · outlet" data-w2>T10 · Travancore Restaurant</td>'
               '<td data-label="Items" data-w2>2 × Masala omelette, 2 × South Indian filter coffee</td><td data-label="Value waived">₹740.00</td>'
               '<td data-label="Authorised by" data-w2>General Manager</td><td data-label="Reason" data-w2>Service recovery – breakfast delayed by 25 minutes</td></tr></tbody></table>'
               '<p class="o3-foot">The KOT is printed Complimentary / Non-chargeable (RT-O01); the check carries no charge. Rules and authorisers: Discounts &amp; complimentary (RTS-08).</p>', t, count=1, flags=re.S)
    t = t.replace('<p class="o3-foot"></p>', '')
    wr(NEW + '/index.html', t)
    # library tile + registry
    s = rd(LIB)
    m = re.search(r'\s*<article class="rep-row" data-code="RT-R05-tile">.*?</article>', s, re.S)
    tile = m.group(0).replace('RT-R05', 'RT-R11').replace('rt-r05-discounts-and-complimentary', 'rt-r11-complimentary-bill-report').replace('Discount Report', 'Complimentary Bill Report')
    s = s[:m.end()] + tile + s[m.end():]
    wr(LIB, s)
    rep.add('RT-R11', 'Complimentary Bill Report', '/restaurant-pos/rt-r11-complimentary-bill-report/', 'RT-R05')

# ---- 97 ------------------------------------------------------------------------------------------------
P6 = 'restaurant-pos/rt-r06-not-billed-kots/index.html'
s = rd(P6)
if 'Not-billed KOTs' in s:
    s = re.sub(r'<ul class="o3-sum rp-sum".*?</ul>', '<ul class="o3-sum rp-sum" style="grid-template-columns:repeat(3,minmax(0,1fr))"><li><b>6</b>KOTs</li><li><b>5</b>billed or on an open check</li><li><b>1</b>not billed</li></ul>', s, count=1, flags=re.S)
    rows = [('HOT-261022-047', '4607', 'T9 · Travancore', 'Masala dosa ×2, filter coffee ×2', 'Billed', 'Bill printed on check 4607'),
            ('HOT-261022-048', '4608', 'T4 · Travancore', 'Appam and stew ×2', 'Open check', 'Food served – check 4608 open'),
            ('HOT-261022-049', '4611', 'Room 305 · In-room Dining', 'Grilled pomfret ×1', 'Open check', 'Cooking – check 4611 open'),
            ('HOT-261022-050', '4611', 'Room 305 · In-room Dining', 'Burger ×1', 'Open check', 'Cooking – check 4611 open'),
            ('HOT-261022-051', '4609', 'B2 · Cochin Trade Bar', 'Fresh lime soda ×2', 'Open check', 'Sent – check 4609 open'),
            ('HOT-261022-044', '4604', 'T2 · Travancore', '2 × breakfast buffet', 'Not billed', 'Bill void – guests left (not prepared)')]
    body = ''.join('<tr><td data-label="KOT" data-t>%s</td><td data-label="Check">%s</td><td data-label="Table · outlet" data-w2>%s</td><td data-label="Items" data-w2>%s</td>'
                   '<td data-label="Billing">%s</td><td data-label="Explanation" data-w2>%s</td></tr>' % r for r in rows)
    s = re.sub(r'<h2>KOTs</h2><table.*?</table>',
               '<h2>KOTs</h2><table data-mc><thead><tr><th>KOT</th><th>Check</th><th>Table · outlet</th><th>Items</th><th>Billing</th><th>Explanation</th></tr></thead><tbody>' + body + '</tbody></table>', s, count=1, flags=re.S)
    s = s.replace('From RT-X05.', 'All KOTs of the period; the not-billed ones come from the monitor RT-X05 for the income audit.')
    # filter: billing status
    if 'name="billing"' not in s:
        s = s.replace('</select><svg class="icon" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#chevron-down"/></svg></div></div>\n              </div></div>',
                      '</select><svg class="icon" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#chevron-down"/></svg></div></div>\n'
                      '<div class="field"><label class="field__label" for="rf-rt-r06-3">Billing</label><div class="field__wrap"><select class="field__input field__input--select" id="rf-rt-r06-3" name="billing"><option>All</option><option>Billed</option><option>Open check</option><option>Not billed</option></select>'
                      '<svg class="icon" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#chevron-down"/></svg></div></div>\n              </div></div>', 1)
    wr(P6, s)
rn('Not-billed KOTs', 'KOT Report', [P6, 'restaurant-pos/rt-10-day-close/index.html'])
rn('Not-billed KOT', 'KOT Report', [P6, 'restaurant-pos/rt-10-day-close/index.html'])

# ---- 96 ------------------------------------------------------------------------------------------------
P7 = 'restaurant-pos/rt-r07-room-postings/index.html'
s = rd(P7)
if 'MOD' not in s:
    s = re.sub(r'<ul class="o3-sum rp-sum".*?</ul>', '<ul class="o3-sum rp-sum" style="grid-template-columns:repeat(3,minmax(0,1fr))"><li><b>₹4,930.00</b>settled today (Travancore)</li><li><b>4</b>room postings</li><li><b>3</b>modes of settlement (MOD)</li></ul>', s, count=1, flags=re.S)
    mod = ('<h2>By mode of settlement (MOD)</h2><table data-mc><thead><tr><th>Mode of settlement</th><th>Bills</th><th>Amount</th><th>Share</th></tr></thead><tbody>'
           '<tr><td data-label="Mode of settlement" data-t>Cash</td><td data-label="Bills">1</td><td data-label="Amount">₹1,678.00</td><td data-label="Share">34 %</td></tr>'
           '<tr><td data-label="Mode of settlement" data-t>UPI</td><td data-label="Bills">1</td><td data-label="Amount">₹2,706.00</td><td data-label="Share">55 %</td></tr>'
           '<tr><td data-label="Mode of settlement" data-t>Room posting</td><td data-label="Bills">1</td><td data-label="Amount">₹546.00</td><td data-label="Share">11 %</td></tr>'
           '<tr><td data-label="Mode of settlement" data-t><b>Total</b></td><td data-label="Bills"><b>3</b></td><td data-label="Amount"><b>₹4,930.00</b></td><td data-label="Share"><b>100 %</b></td></tr></tbody></table>')
    s = s.replace('<h2>Postings</h2>', mod + '<h2>Room postings</h2>', 1)
    s = s.replace('Same postings as the guest folios (FD-08).', 'Room postings are the same as on the guest folios (FD-08). Modes are those accepted by each outlet (RTS-09).')
    opt = ''.join('<option>%s</option>' % o for o in ['All', 'Cash', 'Card', 'UPI', 'Room posting', 'City ledger', 'Staff meal', 'House use', 'Voucher', 'Foreign currency'])
    fld = ('<div class="field"><label class="field__label" for="rf-rt-r07-3">Mode of settlement (MOD)</label><div class="field__wrap"><select class="field__input field__input--select" id="rf-rt-r07-3" name="mod">%s</select>'
           '<svg class="icon" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#chevron-down"/></svg></div></div>\n' % opt)
    k = s.find('</div></div>\n              <div class="modal__foot">', s.find('id="rep-filters"'))
    assert k > 0
    s = s[:k] + fld + s[k:]
    wr(P7, s)
rn('Room postings', 'Settlement Summary', [P7])
# the h2 "Room postings" inside the report stays: put it back after the global rename
s = rd(P7)
s = s.replace('<h2>Settlement Summary</h2>', '<h2>Room postings</h2>')
wr(P7, s)

# ---- 98: removed -----------------------------------------------------------------------------------------
for c in ('RT-R08', 'RT-R10'):
    s = rd(LIB)
    s = re.sub(r'\s*<article class="rep-row" data-code="%s-tile">.*?</article>' % c, '', s, flags=re.S)
    wr(LIB, s)
    rep.drop(c)
s = rd(LIB)
n = len(re.findall(r'<article class="rep-row"', s))
s = re.sub(r'(<label for="rp-1">All reports<span class="stabs__n">)\d+', lambda m: m.group(1) + str(n), s)
wr(LIB, s)
if os.path.isdir(os.path.join(ROOT, 'restaurant-pos/rt-r08-steward-performance')) or os.path.isdir(os.path.join(ROOT, 'restaurant-pos/rt-r10-gst-outlet-sales-register')):
    retire({'/restaurant-pos/rt-r08-steward-performance/': None, '/restaurant-pos/rt-r10-gst-outlet-sales-register/': None}, tag='2026-12-06')
print('POS reports done; library shows', n)
