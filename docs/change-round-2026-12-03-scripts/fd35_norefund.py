"""Item 284: Advance Deposits (FD-35) – deposits can be taken for future bookings as well as today's arrivals (the
receipt form says so with a 'Deposit for' choice), and there is no Refund option on this screen: the refund buttons,
the 'Refunded' tile and filter are removed; the second tab is 'Applied & closed'. Idempotent."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr

D = 'front-desk/fd-35-advance-deposit-ledger/'
for f in ('index.html', 'applied.html'):
    P = D + f
    s = rd(P)
    o = s
    s = re.sub(r'\s*<a class="btn btn--ghost" href="/reservation/rs-10-payments-and-deposits/[^"]*" data-leads-to="RS-10" aria-label="Refund via the reservation \(RS-10\)"[^>]*>\s*<svg[^>]*><use href="/assets/icons/sprite.svg#undo"/></svg>\s*</a>', '', s)
    s = re.sub(r'\s*<option[^>]*>Refunded</option>', '', s)
    s = s.replace('>Applied / refunded<', '>Applied &amp; closed<')
    # the Refunded tile
    s = re.sub(r'\s*<div class="st-tile[^"]*"[^>]*>\s*<span class="st-tile__ic">\s*<svg[^>]*><use href="/assets/icons/sprite.svg#undo"/></svg>\s*</span>\s*<span class="st-tile__l">Refunded</span>.*?</div>', '', s, count=1, flags=re.S)
    s = s.replace('Advances held for future and in-house bookings, GST on advance, applied and refunded',
                  'Advances held for future and in-house bookings, GST on advance, applied to the folio – no refunds here')
    if s != o:
        wr(P, s)
    print(f, 'refund buttons left', s.count('aria-label="Refund via'), 'tile', s.count('st-tile__l">Refunded'))

P = D + 'index.html'
s = rd(P)
if 'name="dfor"' not in s:
    k = s.find('<label class="field__label" for="f11">Reservation')
    k = s.rfind('<div class="field">', 0, k)
    add = ('<fieldset class="field fd-fieldset" style="grid-column:1/-1"><legend class="field__label">Deposit for <span class="field__req" title="Required">*</span></legend>'
           '<div class="row fd-multi"><label class="check check--radio"><input class="check__input" type="radio" name="dfor" value="Future booking" checked required><span class="check__box"></span>Future booking – held until arrival</label>'
           '<label class="check check--radio"><input class="check__input" type="radio" name="dfor" value="Today\'s arrival" required><span class="check__box"></span>Today\'s arrival – applied at check-in</label></div>'
           '<span class="field__hint">No refunds from this screen – a cancelled booking\'s advance is refunded or forfeited in Reservations by its cancellation policy</span></fieldset>\n')
    s = s[:k] + add + s[k:]
    wr(P, s)
    print('deposit-for added')

# tile count after removing the Refunded tile
P = D + 'index.html'; s = rd(P)
s = s.replace('class="st-tiles" data-n="5" aria-label="Summary"', 'class="st-tiles" data-n="4" aria-label="Summary"', 1); wr(P, s)
