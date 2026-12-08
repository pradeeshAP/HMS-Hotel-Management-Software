"""Items 24, 25, 26: one heading "Laundry Management" (LA-12) for house linen, vendor laundry and uniforms.
LA-12 is the daily register of everything sent to the main (in-house) laundry or to an outsourced laundry: an order is
for a Guest, a Hotel unit or a Staff unit; anything can be sent (uniforms too); returns can be partial or full; an order
cannot be closed while anything is still out. House linen exchange (LA-06), vendor challans (LA-08) and uniform exchange
(LA-09) become tabs of the same heading. Idempotent (LA-12 is rebuilt from LA-09's shell each run)."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr, ROOT, fix_tiles

SRC = 'laundry/la-09-uniform-exchange/index.html'
DST = 'laundry/la-12-laundry-management/'
os.makedirs(os.path.join(ROOT, DST), exist_ok=True)
SV = lambda ic, w=16: '<svg class="icon" width="%d" height="%d" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#%s"/></svg>' % (w, w, ic)
X = SV('x', 18)

TABS = [('/laundry/la-12-laundry-management/', 'Daily register', 'LA-12'), ('/laundry/la-06-house-linen-exchange/', 'House linen exchange', 'LA-06'),
        ('/laundry/la-08-vendor-laundry-challans/', 'Outsourced laundry (challans)', 'LA-08'), ('/laundry/la-09-uniform-exchange/', 'Uniform exchange', 'LA-09')]


def tabs(cur):
    return ('<nav class="ltabs lm-tabs" aria-label="Laundry Management"><div class="ltabs__list">' +
            ''.join('<a href="%s"%s>%s</a>' % (h, ' aria-current="page"' if c == cur else '', t) for h, t, c in TABS) + '</div></nav>')


# order no, time, for, unit, sent to, vendor, [(item, sent, back)], due, note
O = [
    ('LM-20261022-01', '22 Oct 07:10', 'Hotel unit', 'Housekeeping – rooms (floors 1–5)', 'Main laundry', '', [('Bed sheet king', 60, 60), ('Pillow case', 80, 80), ('Bath towel', 70, 70)], '22 Oct 14:00', ''),
    ('LM-20261022-02', '22 Oct 07:40', 'Hotel unit', 'Travancore Restaurant', 'Main laundry', '', [('Table cloth', 24, 0), ('Napkin', 120, 120)], '22 Oct 16:00', 'table cloths still in the ironer'),
    ('LM-20261022-03', '22 Oct 08:05', 'Staff unit', 'Housekeeping uniforms', 'Main laundry', '', [('Housekeeping tunic', 18, 18), ('Housekeeping trousers', 18, 18)], '22 Oct 13:00', ''),
    ('LM-20261022-04', '22 Oct 08:20', 'Guest', 'Room 101 · Mr Rohit Neil (LDY-20261022-009)', 'Outsourced', 'Kochi Dry Cleaners', [('Trousers – dry clean', 1, 0)], '24 Oct 12:00', ''),
    ('LM-20261022-05', '22 Oct 08:30', 'Hotel unit', 'Banquets – Periyar', 'Outsourced', 'Sparkle Linen Services', [('Table cloth', 40, 0), ('Chair cover', 120, 0)], '23 Oct 12:00', ''),
    ('LM-20261022-06', '22 Oct 08:45', 'Staff unit', 'Kitchen uniforms', 'Main laundry', '', [('Chef coat', 22, 16), ('Chef trousers', 22, 14)], '22 Oct 15:00', '14 pieces still out'),
    ('LM-20261022-07', '22 Oct 09:00', 'Hotel unit', 'Pool', 'Main laundry', '', [('Pool towel', 90, 90)], '22 Oct 12:00', ''),
    ('LM-20261022-08', '22 Oct 09:20', 'Guest', 'Room 504 · Dr Claire Dubois (LDY-20261022-004)', 'Main laundry', '', [('Guest laundry – 4 pieces', 4, 0)], '22 Oct 19:00', ''),
    ('LM-20261021-11', '21 Oct 17:30', 'Hotel unit', 'Housekeeping – rooms (overflow)', 'Outsourced', 'Sparkle Linen Services', [('Bed linen (mixed, kg)', 55, 0), ('F&B linen (kg)', 18, 0)], '22 Oct 16:00', 'due back today'),
    ('LM-20261020-07', '20 Oct 11:15', 'Staff unit', 'Front office sarees', 'Outsourced', 'Kochi Dry Cleaners', [('Front office saree', 6, 4)], '22 Oct 11:00', 'overdue – 2 sarees not returned'),
]


def status(lines):
    sent = sum(x[1] for x in lines); back = sum(x[2] for x in lines)
    if back == 0:
        return 'sent', 'Sent', 'pill--occupied'
    if back < sent:
        return 'part', 'Partly returned', 'pill--tentative'
    return 'closed', 'Fully returned · closed', 'pill--ready'


rows, mods = [], []
tot = dict(sent=0, out=0, part=0, closed=0, over=0)
for i, (no, at, who, unit, to, ven, lines, due, note) in enumerate(O):
    key, lab, pc = status(lines)
    sent = sum(x[1] for x in lines); back = sum(x[2] for x in lines); pend = sent - back
    over = 'overdue' in note or ('due back today' in note)
    tot['sent'] += 1 if at.startswith('22 Oct') else 0
    tot['out'] += 1 if key != 'closed' else 0; tot['part'] += 1 if key == 'part' else 0; tot['closed'] += 1 if key == 'closed' else 0
    tot['over'] += 1 if 'overdue' in note else 0
    items = ''.join('<span class="lm-it">%s <b>%d / %d</b></span>' % (n, b, a) for n, a, b in lines)
    where = to + (' – ' + ven if ven else '')
    mid = 'lm-r-%d' % i
    if key == 'closed':
        act = '<span class="btn btn--sm is-disabled" aria-disabled="true" title="Closed – everything returned">Closed</span>'
    else:
        act = ('<a class="btn btn--sm btn--primary" href="#%s" data-leads-to="LA-P20">Receive return</a> '
               '<span class="btn btn--sm is-disabled" aria-disabled="true" title="%d piece%s not returned – the order cannot be closed">Close</span>' % (mid, pend, '' if pend == 1 else 's'))
        lis = ''.join('<tr><td class="dt__td" data-label="Item">%s</td><td class="dt__td num" data-label="Sent">%d</td><td class="dt__td num" data-label="Back so far">%d</td>'
                      '<td class="dt__td" data-label="Returned now"><input class="field__input lm-q" type="number" min="0" max="%d" value="%d" aria-label="%s returned now"></td></tr>'
                      % (n, a, b, a - b, a - b, n) for n, a, b in lines)
        mods.append(
            '<div class="modal" id="%s" data-code="LA-P20" role="dialog" aria-modal="true" aria-labelledby="%s-t"><a class="modal__backdrop" href="#main" aria-label="Close without saving" tabindex="-1"></a>'
            '<form class="modal__box" action="#lm-received" method="get"><div class="modal__head"><div><h2 class="modal__title" id="%s-t">Receive return · %s</h2><p class="modal__desc">%s · %s · sent %s</p></div>'
            '<a class="modal__close" href="#main" aria-label="Close">%s</a></div><div class="modal__body"><table class="dt__table dt--hug" data-nosort data-mc><caption class="sr-only">Items</caption>'
            '<thead><tr><th scope="col">Item</th><th scope="col">Sent</th><th scope="col">Back so far</th><th scope="col">Returned now</th></tr></thead><tbody>%s</tbody></table>'
            '<fieldset class="field fd-fieldset"><legend class="field__label">Return <span class="field__req" title="Required">*</span></legend><div class="row fd-multi">'
            '<label class="check check--radio"><input class="check__input" type="radio" name="kind" value="Full" checked required><span class="check__box"></span>Full – everything is back (the order closes)</label>'
            '<label class="check check--radio"><input class="check__input" type="radio" name="kind" value="Partial" required><span class="check__box"></span>Partial – the rest stays open</label></div>'
            '<span class="field__hint">An order closes only when every piece is back; damaged or missing pieces go to a claim with the vendor (LA-08) or the department head.</span></fieldset>'
            '<div class="s-grid2"><div class="field"><label class="field__label" for="%s-by">Received by <span class="field__req" title="Required">*</span></label><input class="field__input" id="%s-by" type="text" value="Mini C (linen room)" required></div>'
            '<div class="field"><label class="field__label" for="%s-dm">Damaged / torn</label><input class="field__input" id="%s-dm" type="number" min="0" value="0"></div></div></div>'
            '<div class="modal__foot"><a class="btn" href="#main">Cancel</a><button class="btn btn--primary" type="submit">Save return</button></div></form></div>'
            % (mid, mid, mid, no, unit, where, at, X, lis, mid, mid, mid, mid))
    rows.append('<tr class="lm-row lm--%s"><td class="dt__td" data-label="Order"><strong>%s</strong><span class="fd-sub">%s</span></td>'
                '<td class="dt__td" data-label="For"><span class="chip lm-for">%s</span><span class="fd-sub">%s</span></td>'
                '<td class="dt__td" data-label="Sent to">%s<span class="fd-sub">back by %s</span></td><td class="dt__td" data-label="Items">%s</td>'
                '<td class="dt__td num" data-label="Sent">%d</td><td class="dt__td num" data-label="Back">%d</td><td class="dt__td num%s" data-label="Pending">%d</td>'
                '<td class="dt__td" data-label="Status"><span class="pill %s">%s</span>%s</td><td class="dt__td" data-label="Actions">%s</td></tr>'
                % (key, no, at, who, unit, where, due, items, sent, back, ' lm-pend' if pend else '', pend, pc, lab,
                   ('<span class="fd-sub%s">%s</span>' % (' la-late' if 'overdue' in note else '', note)) if note else '', act))

table = ('<div class="pgw"><div class="s-scroll"><table class="dt__table" data-code="LA-12-1" data-mc><caption class="sr-only">Daily laundry register</caption>'
         '<thead><tr><th scope="col">Order</th><th scope="col">For</th><th scope="col">Sent to</th><th scope="col">Items (back / sent)</th><th scope="col">Sent</th><th scope="col">Back</th>'
         '<th scope="col">Pending</th><th scope="col">Status</th><th scope="col"></th></tr></thead><tbody>' + ''.join(rows) + '</tbody></table></div>'
         '<div class="pager"><span class="pager__info">Showing 1–%d of %d · today and older orders still open</span></div></div>' % (len(rows), len(rows)))
tiles = ('<div class="st-tiles" data-n="5" aria-label="Summary">'
         '<div class="st-tile"><span class="st-tile__l">Sent today</span><span class="st-tile__v">%d</span></div>'
         '<div class="st-tile st-tile--warn"><span class="st-tile__l">Open – not fully back</span><span class="st-tile__v">%d</span></div>'
         '<div class="st-tile"><span class="st-tile__l">Partly returned</span><span class="st-tile__v">%d</span></div>'
         '<div class="st-tile st-tile--bad"><span class="st-tile__l">Overdue</span><span class="st-tile__v">%d</span></div>'
         '<div class="st-tile st-tile--good"><span class="st-tile__l">Closed today</span><span class="st-tile__v">%d</span></div></div>') % (tot['sent'], tot['out'], tot['part'], tot['over'], tot['closed'])

ITEMS = ['Bed sheet king', 'Bed sheet single', 'Duvet cover', 'Pillow case', 'Bath towel', 'Hand towel', 'Bath mat', 'Bathrobe', 'Table cloth', 'Napkin', 'Chair cover',
         'Pool towel', 'Spa towel', 'Housekeeping tunic', 'Housekeeping trousers', 'Front office saree', 'F&amp;B shirt', 'Chef coat', 'Chef trousers', 'Engineering coverall',
         'Guest garment (by order)', 'Curtain', 'Other']
opt = lambda xs, sel=None: ''.join('<option%s>%s</option>' % (' selected' if x == sel else '', x) for x in xs)
CH = SV('chevron-down', 16).replace('class="icon"', 'class="icon field__chevron"')
line_rows = ''.join('<tr><td class="dt__td" data-label="Item"><div class="field__wrap"><select class="field__input field__input--select" aria-label="Item %d">%s</select>%s</div></td>'
                    '<td class="dt__td" data-label="Quantity"><input class="field__input lm-q" type="number" min="1" value="%d" aria-label="Quantity %d"></td>'
                    '<td class="dt__td" data-label="Unit"><div class="field__wrap"><select class="field__input field__input--select" aria-label="Unit %d"><option>pcs</option><option>kg</option><option>set</option></select>%s</div></td></tr>'
                    % (k + 1, opt(ITEMS, d), CH, q, k + 1, k + 1, CH) for k, (d, q) in enumerate((('Table cloth', 30), ('Napkin', 100), ('Chair cover', 60))))
new = ('<div class="modal modal--lg" id="lm-new" data-code="LA-P19" role="dialog" aria-modal="true" aria-labelledby="lm-new-t"><a class="modal__backdrop" href="#main" aria-label="Close without saving" tabindex="-1"></a>'
       '<form class="modal__box" action="#lm-sent" method="get"><div class="modal__head"><div><h2 class="modal__title" id="lm-new-t">New send order</h2><p class="modal__desc">LM-20261022-09 · anything can be sent – linen, uniforms, guest items</p></div>'
       '<a class="modal__close" href="#main" aria-label="Close">' + X + '</a></div><div class="modal__body">'
       '<fieldset class="field fd-fieldset"><legend class="field__label">Order for <span class="field__req" title="Required">*</span></legend><div class="row fd-multi">'
       '<label class="check check--radio"><input class="check__input" type="radio" name="for" value="Guest" required><span class="check__box"></span>Guest</label>'
       '<label class="check check--radio"><input class="check__input" type="radio" name="for" value="Hotel unit" checked required><span class="check__box"></span>Hotel unit</label>'
       '<label class="check check--radio"><input class="check__input" type="radio" name="for" value="Staff unit" required><span class="check__box"></span>Staff unit (uniforms)</label></div>'
       '<span class="field__hint">Make separate orders for guest, hotel unit and staff unit items – costs are booked to each.</span></fieldset>'
       '<div class="s-grid2"><div class="field"><label class="field__label" for="lm-unit">Department / unit / room <span class="field__req" title="Required">*</span></label><div class="field__wrap"><select class="field__input field__input--select" id="lm-unit" required>'
       + opt(['Housekeeping – rooms', 'Travancore Restaurant', 'Seafood Grill', 'Cochin Trade Bar', 'Banquets – Periyar', 'Banquets – Meenachil', 'Kitchen', 'Pool', 'Ayurvedic Centre (spa)', 'Front office',
              'Housekeeping uniforms', 'Kitchen uniforms', 'F&amp;B uniforms', 'Front office uniforms', 'Engineering uniforms', 'Guest room (choose the order)'], 'Banquets – Meenachil') + '</select>' + CH + '</div>'
       '<span class="field__hint">Locations of Laundry Setup (LAS-09) and in-house rooms</span></div>'
       '<fieldset class="field fd-fieldset"><legend class="field__label">Sent to <span class="field__req" title="Required">*</span></legend><div class="row fd-multi">'
       '<label class="check check--radio"><input class="check__input" type="radio" name="to" value="Main laundry" checked required><span class="check__box"></span>Main laundry (in-house)</label>'
       '<label class="check check--radio"><input class="check__input" type="radio" name="to" value="Outsourced" required><span class="check__box"></span>Outsourced laundry</label></div></fieldset>'
       '<div class="field"><label class="field__label" for="lm-ven">Vendor (outsourced)</label><div class="field__wrap"><select class="field__input field__input--select" id="lm-ven"><option>–</option><option>V-1021 Kochi Dry Cleaners</option><option>V-1034 Sparkle Linen Services Pvt Ltd</option></select>' + CH + '</div>'
       '<span class="field__hint">Rate card and cost price from Laundry vendors &amp; rate cards (LAS-06)</span></div>'
       '<div class="field"><label class="field__label" for="lm-due">Expected back <span class="field__req" title="Required">*</span></label><input class="field__input" id="lm-due" type="datetime-local" value="2026-10-23T12:00" required></div></div>'
       '<table class="dt__table dt--hug" data-nosort data-mc><caption class="sr-only">Items sent</caption><thead><tr><th scope="col">Item</th><th scope="col">Quantity</th><th scope="col">Unit</th></tr></thead><tbody>' + line_rows + '</tbody></table>'
       '<a class="btn btn--sm" href="#lm-new">' + SV('plus') + 'Add item</a>'
       '<div class="field"><label class="field__label" for="lm-note">Remarks</label><textarea class="field__input" id="lm-note" rows="2" maxlength="300">Wedding reception linen</textarea></div></div>'
       '<div class="modal__foot"><a class="btn" href="#main">Cancel</a><button class="btn btn--primary" type="submit">Send and print challan</button></div></form></div>')
toasts = ''.join('<div class="fd-toast" id="%s" role="status" aria-live="polite"><div class="fd-toast__text">%s<small>%s</small></div><a class="fd-toast__x" href="#main" aria-label="Dismiss">%s</a></div>' % (i, t, d, SV('x'))
                 for i, t, d in (('lm-sent', 'Send order saved', 'Added to today\'s register; the challan is printed for an outsourced laundry (LA-O03).'),
                                 ('lm-received', 'Return saved', 'The order closes when every piece is back; otherwise it stays open as partly returned.')))
intro = ('<div class="fd-banner fd-banner--info" role="status"><div class="fd-banner__t"><strong>Daily register of everything sent for washing.</strong> '
         'Linen, uniforms or guest items go to the main laundry or to an outsourced laundry with one send order; returns can be partial or full, and an order '
         'cannot be closed until everything is back. Make separate orders for a guest, a hotel unit and a staff unit.</div></div>')

src = rd(SRC)
m = src.find('<main'); h = src.find('</header>', m) + len('</header>'); e = src.find('</main>')
head = src[m:h]
head = head.replace('data-code="LA-09"', 'data-code="LA-12"').replace('<span aria-current="page">Uniform Exchange</span>', '<span aria-current="page">Laundry Management</span>')
head = head.replace('<h1 class="page-header__title">Uniform Exchange</h1>', '<h1 class="page-header__title">Laundry Management</h1>').replace('>LA-09</span>', '>LA-12</span>')
head = head.replace('la-09-f', 'la-12-f')
head = re.sub(r'<span class="hf-f__l">Department</span><select class="hf-f__c" name="department">.*?</select>',
              '<span class="hf-f__l">Order for</span><select class="hf-f__c" name="for"><option>All</option><option>Guest</option><option>Hotel unit</option><option>Staff unit</option></select>'
              '</label><label class="hf-f"><span class="hf-f__l">Sent to</span><select class="hf-f__c" name="to"><option>All</option><option>Main laundry</option><option>Outsourced</option></select>'
              '</label><label class="hf-f"><span class="hf-f__l">Status</span><select class="hf-f__c" name="st"><option>Open</option><option>Sent</option><option>Partly returned</option><option>Closed</option><option>All</option></select>', head, count=1, flags=re.S)
head = re.sub(r'<div class="page-header__actions">.*?</div>\s*</div>\s*</header>',
              '<div class="page-header__actions"><a class="btn" href="/laundry/la-08-vendor-laundry-challans/" data-leads-to="LA-08">' + SV('send') + 'Vendor challans</a>'
              '<a class="btn btn--primary" href="#lm-new" data-leads-to="LA-P19">' + SV('plus') + 'New send order</a></div>\n            </div>\n          </header>', head, count=1, flags=re.S)
help_ = ('<details class="helpbox"><summary>' + SV('help-circle') + ' Help for this screen <span class="code-chip">LA-12</span></summary><dl class="helpbox__body">'
         '<dt>What it is for</dt><dd>One register of everything sent for washing each day – house linen, uniforms and guest items – to the main laundry or an outsourced laundry.</dd>'
         '<dt>How it works</dt><dd>New send order: order for (guest, hotel unit, staff unit), department or room, sent to, items and quantities. Receive return: partial or full; the order closes only when every piece is back.</dd>'
         '<dt>Opened from</dt><dd>Laundry › Laundry Management</dd><dt>Leads to</dt><dd>LA-P19 send order, LA-P20 receive return, LA-06, LA-08, LA-09, LA-R10 – LA-R12 cost reports</dd></dl></details>')
main = (head + '\n' + tabs('LA-12') + '\n' + intro + '\n' + tiles + '\n' + table + '\n' + new + '\n' + '\n'.join(mods) + '\n' + toasts + '\n' + help_ + '\n        ')
page = src[:m] + main + src[e:]
page = page.replace('<title>Uniform Exchange · Aviv PMS</title>', '<title>Laundry Management · Aviv PMS</title>')
page = page.replace('data-screen="LA-09" data-code="LA-09"', 'data-screen="LA-12" data-code="LA-12"')
page = page.replace('href="la-09-uniform-exchange.css"', 'href="la-12-laundry-management.css"')
page = re.sub(r'<a class="nav__item is-active" (href="[^"]*" data-nav="[^"]*") aria-current="page"', r'<a class="nav__item" \1', page)
wr(DST + 'index.html', fix_tiles(page, ('send', 'layers', 'clock', 'alert', 'check-circle')))
wr(DST + 'la-12-laundry-management.css', '/* la-12-laundry-management.css: LA-12 Laundry Management – daily send / return register (2026-12-04). */\n'
   '.lm-for{font-weight:600}\n.lm-pend{color:#C05621;font-weight:600}\n.lm-q{max-width:96px}\n.lm-tabs{margin-bottom:12px}\n'
   'body[data-code="LA-12"] [data-code="LA-12-1"] td[data-label="Items"]{min-width:200px}\n'
   '.lm-it{display:flex;justify-content:space-between;gap:10px;line-height:1.55}.lm-it b{font-weight:600;font-variant-numeric:tabular-nums;color:var(--ink-3)}\n'
   'body[data-code="LA-12"] [data-code="LA-12-1"] td[data-label="Order"] strong{white-space:nowrap}\n'
   'body[data-code="LA-12"] [data-code="LA-12-1"] td[data-label="Actions"] .btn{justify-content:center;white-space:nowrap;margin:2px 0;display:flex}\n')

# the three old screens join the heading: tabs under their header
for code, d in (('LA-06', 'la-06-house-linen-exchange'), ('LA-08', 'la-08-vendor-laundry-challans'), ('LA-09', 'la-09-uniform-exchange')):
    p = 'laundry/%s/index.html' % d
    s = rd(p)
    if 'lm-tabs' not in s:
        k = s.find('</header>', s.find('<main')) + len('</header>')
        s = s[:k] + '\n' + tabs(code) + s[k:]
        s = s.replace('<a href="/laundry/la-01-laundry-dashboard/">Laundry</a>', '<a href="/laundry/la-12-laundry-management/">Laundry Management</a>', 1)
        wr(p, s)
    c = rd('laundry/%s/%s.css' % (d, d))
    if '.lm-tabs' not in c:
        wr('laundry/%s/%s.css' % (d, d), c + '\n.lm-tabs{margin-bottom:12px}\n')
print('LA-12 built', len(rows), 'orders', len(mods), 'return forms')
