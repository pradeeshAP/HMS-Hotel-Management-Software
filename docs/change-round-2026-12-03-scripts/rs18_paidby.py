"""Item 222: Guest profile – stay history never keeps a card (ATM / debit / credit) number.
Every past stay shows how it was paid with only the last 4 digits and the payment-gateway token; the Stays block
says card numbers are never saved. Also: past-stay booking numbers that pointed to '#' now open the folio history
(FD-34, the booking's folio where it has one). Idempotent."""
import os, re, sys, glob, zlib
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr, ROOT

f34 = rd('front-desk/fd-34-folio-history-tracking/index.html')
NOTE = ('<p class="field__hint gw-pci">Card numbers (ATM, debit or credit) are never saved – only the payment method, the last 4 digits '
        'and the payment-gateway token are kept with a stay.</p>')


def paid(fk, src):
    h = zlib.crc32(fk.encode())
    if src in ('Company booking', 'Travel agent'):
        return 'Bill to company'
    if src in ('Agoda', 'Booking.com', 'Expedia', 'MakeMyTrip / Goibibo', 'EaseMyTrip', 'Trip.com'):
        return 'OTA virtual card ••••%04d' % (h % 10000)
    return ['Card ••••%04d' % (h % 10000), 'UPI', 'Cash', 'Debit card ••••%04d' % (h // 7 % 10000)][h % 4]


n = 0
for f in glob.glob(os.path.join(ROOT, 'reservation/rs-18-guest-profile/gp-*.html')):
    p = os.path.relpath(f, ROOT).replace(os.sep, '/')
    s = rd(p)
    o = s

    def row(m):
        r = m.group(0)
        fk = re.search(r'FK\d+', r).group(0)
        if 'href="#"' in r:
            dest = '/front-desk/fd-34-folio-history-tracking/' + ('#f-%s' % fk if 'id="f-%s"' % fk in f34 else '')
            r = r.replace('class="gw-row__no" href="#" data-leads-to="RS-07"', 'class="gw-row__no" href="%s" data-leads-to="FD-34"' % dest, 1)
        if 'gw-c--paid' not in r:
            src = re.search(r'<small>Source</small><b>([^<]*)</b>', r)
            r = r.replace('<div class="gw-c gw-c--st">', '<div class="gw-c gw-c--paid"><small>Paid by</small><b>%s</b></div><div class="gw-c gw-c--st">'
                          % paid(fk, src.group(1) if src else ''), 1)
        return r
    s = re.sub(r'<li class="gw-row">.*?</li>', row, s, flags=re.S)
    if 'gw-pci' not in s and 'id="sec-stays"' in s:
        s = re.sub(r'(<div class="gw-sub"><h4>Past stays</h4></div>)', r'\1' + NOTE, s, count=1)
    if s != o:
        wr(p, s)
        n += 1
print('profiles changed', n)
c = 'reservation/rs-18-guest-profile/guest-profile-v4.css'
t = rd(c)
if '.gw-pci' not in t:
    wr(c, t + '\n/* 2026-12-03 (client 222): card numbers are never saved */\n.gw-pci { margin: 0 0 8px; }\n')
