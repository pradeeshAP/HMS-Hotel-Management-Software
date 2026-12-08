"""Items 40, 41 – minibar billing in Front Office.
FD-08 Guest folio: a Minibar button beside Post charge on every folio opens one Minibar posting pop-up (FD-P09M):
room, items with the selling prices of Minibar Setup (MBS-02), quantity -> posts code MB to the folio.
FD-15 Check-out: every check-out summary shows the minibar (departure check, amount on the bill, link to bill the minibar).
Idempotent."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr

SVG = '<svg class="icon" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#%s"/></svg>'

# minibar items and selling prices (MB-05 = MBS-02)
mb = rd('minibar/mb-05-minibar-store-and-cart-stock/index.html')
ITEMS = []
for r in re.findall(r'<tr class="ms-r[^"]*" id="ms-mi-\d+">.*?</tr>', mb, re.S):
    cells = [re.sub(r'<[^>]+>', ' ', c) for c in re.findall(r'<td\b[^>]*>(.*?)</td>', r, re.S)]
    name = re.sub(r'\s+', ' ', re.sub(r'MI-\d+.*', '', cells[0])).strip()
    price = re.search(r'₹[\d,]+\.\d\d', cells[2])
    if price:                                   # an item still waiting for its price is not sold
        ITEMS.append((name, price.group(0)))
print(len(ITEMS), 'minibar items', ITEMS[:2])

# ---------------------------------------------------------------- FD-08
P = 'front-desk/fd-08-guest-folio/index.html'
s = rd(P)
if 'id="FD-P09M"' not in s:
    n = 0
    def btn(m):
        global n
        n += 1
        return m.group(0) + ' <a class="btn" href="#FD-P09M" data-leads-to="FD-P09M">' + SVG % 'receipt' + 'Minibar</a>'
    s = re.sub(r'<a class="btn btn--primary" href="#FD-P09(?:-[A-Za-z0-9-]+)?">(?:\s*<svg.*?</svg>)?\s*Post charge</a>', btn, s, flags=re.S)
    rooms = re.findall(r'<option[^>]*>(\d{3} · [^<]+)</option>', s)
    guests = []
    for m in re.finditer(r'<h2 class="modal__title" id="FD-P09-(FK\d+)-t">Post charge – ([^<]+)</h2>', s):
        guests.append((m.group(1), m.group(2)))
    rows = ''.join('<tr><td class="dt__td" data-label="Item">%s</td><td class="dt__td dt__td--right num" data-label="Price">%s</td>'
                   '<td class="dt__td" data-label="Quantity"><input class="field__input num" type="number" name="q%d" min="0" value="0" aria-label="Quantity of %s" style="width:72px"></td></tr>'
                   % (nm, pr, i, nm) for i, (nm, pr) in enumerate(ITEMS))
    modal = ('<div class="modal modal--lg" id="FD-P09M" data-code="FD-P09M" role="dialog" aria-modal="true" aria-labelledby="FD-P09M-t"><a class="modal__backdrop" href="#main" aria-label="Close without saving" tabindex="-1"></a>'
             '<form class="modal__box" action="#fd-mb-posted" method="get"><div class="modal__head"><div><h2 class="modal__title" id="FD-P09M-t">Minibar bill <span class="code-chip">FD-P09M</span></h2>'
             '<p class="modal__desc">Post the minibar to the guest folio (charge code MB, prices from Minibar Setup MBS-02). Use it when the guest reports the minibar at the desk or at check-out; the minibar stock is reduced as a room count (MB-02).</p></div>'
             '<a class="modal__close" href="#main" aria-label="Close">' + SVG % 'x' + '</a></div><div class="modal__body"><div class="s-grid2">'
             '<div class="field" data-fw="l"><label class="field__label" for="mbp-g">Guest / booking <span class="field__req">*</span></label><select class="field__input field__input--select" id="mbp-g" name="booking" required>'
             + ''.join('<option>%s · %s</option>' % (fk, g) for fk, g in guests) + '</select></div>'
             '<div class="field" data-fw="m"><label class="field__label" for="mbp-s">Source</label><select class="field__input field__input--select" id="mbp-s" name="source"><option>Guest declared at the desk</option><option>Departure check by Housekeeping</option><option>Late charge after check-out</option></select></div>'
             '<div class="field field--wide"><span class="field__label">Items</span><div class="s-scroll"><table class="dt__table dt--hug" data-nosort><caption class="sr-only">Minibar items</caption><thead><tr><th scope="col">Item</th><th scope="col" class="dt__th--right">Price</th><th scope="col">Quantity</th></tr></thead><tbody>'
             + rows + '</tbody></table></div><span class="field__hint">Prices include GST (SAC 996331). Allowance for a delayed or disputed payment: Corrections → Allowance on the folio.</span></div>'
             '</div></div><div class="modal__foot"><a class="btn" href="#main">Cancel</a><a class="btn" href="/minibar/mb-02-room-minibar-status/" data-leads-to="MB-02">Room minibar status</a><button class="btn btn--primary" type="submit">Post to folio</button></div></form></div>'
             '<div class="fd-toast" id="fd-mb-posted" role="status" aria-live="polite"><div class="fd-toast__text">Minibar posted to the folio<small>Code MB with GST; the room minibar count (MB-02) and the minibar stock are updated.</small></div><a class="fd-toast__x" href="#main" aria-label="Dismiss">' + SVG % 'x' + '</a></div>')
    k = s.find('</main>')
    s = s[:k] + modal + s[k:]
    wr(P, s)
    print('FD-08 minibar buttons', n, 'guests', len(guests))

# ---------------------------------------------------------------- FD-15
P = 'front-desk/fd-15-check-out-settlement/index.html'
s = rd(P)
if 'fd15-mb' not in s:
    out, pos, n = [], 0, 0
    for m in re.finditer(r'<section class="card " data-code="FD-15-summary-([A-Za-z0-9-]+)">', s):
        fk = m.group(1)
        start = s.rfind('<h2 class="s-card-title">Bill</h2>', 0, m.start())
        bill = s[start:m.start()]
        amts = re.findall(r'<strong>MB</strong> · Minibar</td>\s*<td class="dt__td dt__td--right num" data-label="Amount">₹([\d,]+\.\d\d)</td>', bill)
        tot = sum(float(a.replace(',', '')) for a in amts)
        end = s.find('</dl>', m.start())
        room = re.search(r'<span class="fd-rm[^"]*"[^>]*>(\d{3})</span>', s[m.start():end])
        room = room.group(1) if room else ''
        if tot:
            txt = '₹{:,.2f} on the bill'.format(tot)
            # Indian grouping
            whole = '%d' % int(tot)
            if len(whole) > 3:
                h, t3 = whole[:-3], whole[-3:]
                parts = []
                while len(h) > 2:
                    parts.insert(0, h[-2:]); h = h[:-2]
                if h: parts.insert(0, h)
                whole = ','.join(parts) + ',' + t3
            txt = '₹%s.%02d on the bill' % (whole, round((tot - int(tot)) * 100))
        else:
            txt = 'nothing consumed'
        dd = ('<dt>Minibar</dt><dd class="fd15-mb">%s<span class="fd-sub">departure check done · <a class="fd-link" href="/minibar/mb-02-room-minibar-status/%s" data-leads-to="MB-02">room minibar</a> · '
              '<a class="fd-link" href="/front-desk/fd-08-guest-folio/#FD-P09M" data-leads-to="FD-P09M">bill minibar</a></span></dd>') % (txt, ('#r' + room) if room else '')
        out.append(s[pos:end]); out.append(dd); pos = end; n += 1
    out.append(s[pos:]); s = ''.join(out)
    wr(P, s)
    print('FD-15 minibar rows', n)
