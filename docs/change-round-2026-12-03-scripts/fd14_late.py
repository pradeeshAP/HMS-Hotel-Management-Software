"""Item 275: Departures (FD-14) – guests still in house after the 12:00 check-out time.
A red tile 'Not out after 12:00' opens a list (pop-up FD-14-late) of every guest due out today who has not checked out
after 12:00 and has no approved late check-out; guests with an approved late check-out are shown apart. Idempotent."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr

P = 'front-desk/fd-14-departures/index.html'
s = rd(P)
NL = '\r\n' if '\r\n' in s else '\n'
I = lambda n, w=16: '<svg class="icon" width="%d" height="%d" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#%s"/></svg>' % (w, w, n)

LATE = [  # booking, guest, rooms, balance
    ('FK10102', 'Ms Remya Kurian', '319', '₹28,984.20'),
    ('FK10104', 'Mr Amit Chirag', '207', '₹0.00'),
    ('FK10108', 'Ms Anna Schneider', '205', '₹24,623.45'),
    ('FK10123', 'Mrs Isha Neil', '416 · 505', '₹30,011.54'),
    ('FK10142', 'Mrs Maya Mohan', '517', '₹0.00'),
    ('FK10187', 'Mrs Kavita Ranjan', '406 · 503 · 404', '₹67,808.22'),
    ('FK10193', 'Mrs Sindhu Wilson', '216 · 305', '₹0.00'),
]

if 'id="FD-14-late"' not in s:
    # 1. tile
    old = '<section class="st-tiles" data-n="5" data-code="FD-14-kpis" aria-label="Departures today">'
    assert old in s
    tile = NL.join([
        '<section class="st-tiles" data-n="6" data-code="FD-14-kpis" aria-label="Departures today">',
        '            <a class="st-tile st-tile--bad" href="#FD-14-late" title="Due out today, still in house after the 12:00 check-out time and no late check-out approved">',
        '              <span class="st-tile__ic">',
        '                ' + I('clock'),
        '              </span>',
        '              <span class="st-tile__l">Not out after 12:00</span>',
        '              <span class="st-tile__v">',
        '                <b class="st-tile__n">%d</b>' % len(LATE),
        '                <small class="st-tile__u">view list</small>',
        '              </span>',
        '            </a>',
    ])
    s = s.replace(old, tile, 1)
    # 2. pop-up, placed before the first late check-out pop-up
    rows = []
    for bk, g, rm, bal in LATE:
        due = ' class="fd-money--due"' if bal != '₹0.00' else ''
        rows.append(
            '<tr><td class="dt__td"><a class="fd-link" href="/reservation/rs-07-reservation-details/#%s" data-leads-to="RS-07">%s</a></td>'
            '<td class="dt__td">%s</td><td class="dt__td">%s</td><td class="dt__td">12:00</td>'
            '<td class="dt__td"><span class="pill pill--cancelled">%sNot checked out</span></td>'
            '<td class="dt__td dt__td--right"><span%s>%s</span></td>'
            '<td class="dt__td"><span class="fd14-late__a"><a class="btn btn--primary btn--xs" href="/front-desk/fd-15-check-out-settlement/#%s" data-leads-to="FD-15">Check-out</a>'
            '<a class="btn btn--xs" href="#FD-P18-%s" title="Late check-out (FD-P18)">Late C/O</a></span></td></tr>'
            % (bk, bk, g, rm, I('alert', 13), due, bal, bk, bk))
    modal = NL.join([
        '          <div class="modal modal--lg" id="FD-14-late" data-code="FD-14-late" role="dialog" aria-modal="true" aria-labelledby="FD-14-late-t">',
        '            <a class="modal__backdrop" href="#main" aria-label="Close" tabindex="-1"></a>',
        '            <div class="modal__box">',
        '              <div class="modal__head">',
        '                <div>',
        '                  <h2 class="modal__title" id="FD-14-late-t">Not checked out after 12:00</h2>',
        '                  <p class="modal__desc">Guests due out today who are still in house after the 12:00 check-out time (Front Desk Setup) and have no approved late check-out. The list fills from 12:00; Front Desk Home and the Room Board show the same rooms in red.</p>',
        '                </div>',
        '                <a class="modal__close" href="#main" aria-label="Close">',
        '                  ' + I('x', 18),
        '                </a>',
        '              </div>',
        '              <div class="modal__body">',
        '                <div class="s-scroll">',
        '                  <table class="dt__table" data-nosort data-code="FD-14-late-table">',
        '                    <caption class="sr-only">Guests not checked out after 12:00</caption>',
        '                    <thead><tr><th scope="col">Booking no.</th><th scope="col">Guest name</th><th scope="col">Room no.</th><th scope="col">Check-out time</th><th scope="col">Status</th><th scope="col" class="dt__th--right">Balance</th><th scope="col"></th></tr></thead>',
        '                    <tbody>',
    ] + ['                      ' + r for r in rows] + [
        '                    </tbody>',
        '                  </table>',
        '                </div>',
        '                <p class="field__hint">Late check-out approved – not listed: Ms Shruti Siddharth (FK10172, rooms 415 · 316) until 15:00.</p>',
        '              </div>',
        '              <div class="modal__foot">',
        '                <a class="btn" href="#main">Close</a>',
        '                <a class="btn btn--primary" href="/front-desk/fd-15-check-out-settlement/#FK10102" data-leads-to="FD-15">Start check-out</a>',
        '              </div>',
        '            </div>',
        '          </div>',
        '',
    ])
    anchor = '          <div class="modal modal--lg" id="FD-P18-FK10108"'
    assert anchor in s
    s = s.replace(anchor, modal + anchor, 1)
    wr(P, s)
    print('FD-14 late tile + list added')
else:
    print('FD-14 already done')
