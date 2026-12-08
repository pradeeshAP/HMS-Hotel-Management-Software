"""Item 91 – RT-10 Day close is outlet-wise: a card lists every outlet with its open checks, cash, covers and state;
the three steps below are the steps of the outlet being closed (Travancore Restaurant)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr
from ui import svg
import tbl

P = 'restaurant-pos/rt-10-day-close/index.html'
s = rd(P)
if 'data-code="RT-10-out"' not in s:
    rows = [('Travancore Restaurant', 'TRV', 'Open – breakfast', 5, '₹4,930.00', 18, '₹6,678.00', 'bad', '5 open checks – settle first'),
            ('Seafood Grill', 'SFG', 'Opens 19:00', 0, '₹0.00', 0, '₹5,000.00', 'ok', 'Nothing to close yet'),
            ('Cochin Trade Bar', 'BAR', 'Opens 11:00', 0, '₹0.00', 0, '₹5,000.00', 'ok', 'Nothing to close yet'),
            ('Pool Café', 'POOL', 'Opens 10:00', 0, '₹0.00', 0, '₹2,000.00', 'ok', 'Nothing to close yet'),
            ('In-room Dining', 'IRD', 'Open – 24 hours', 4, '₹0.00', 0, '₹1,500.00', 'bad', '4 room-service orders not settled')]
    body = ''
    for n, c, st, o, sale, cov, cash, k, why in rows:
        pill = '<span class="pill pill--%s">%s</span>' % ('cancelled' if k == 'bad' else 'ready', 'Blocked' if k == 'bad' else 'Nothing open')
        act = ('<a class="btn btn--xs btn--primary" href="#st-1">Close day</a>' if c == 'TRV' else
               '<a class="btn btn--xs" href="/restaurant-pos/rt-09-open-checks/" data-leads-to="RT-09">Open checks</a>' if k == 'bad' else
               '<a class="btn btn--xs" href="#flow-done">Close day</a>')
        body += ('<tr><td class="dt__td" data-label="Outlet" data-t><strong>%s</strong><span class="fd-sub">%s · %s</span></td>'
                 '<td class="dt__td dt__td--right num" data-label="Open checks">%d</td><td class="dt__td dt__td--right num" data-label="Sales today">%s</td>'
                 '<td class="dt__td dt__td--right num" data-label="Covers">%d</td><td class="dt__td dt__td--right num" data-label="Expected cash">%s</td>'
                 '<td class="dt__td" data-label="State" data-s>%s<span class="fd-sub">%s</span></td><td class="dt__td" data-a>%s</td></tr>'
                 % (n, c, st, o, sale, cov, cash, pill, why, act))
    card = ('<section class="lf-card" data-code="RT-10-out"><h3 class="lf-card__t">%sDay close by outlet <small>each outlet closes its own business day</small></h3>'
            '<div class="s-scroll"><table class="dt__table" data-code="RT-10-out-t"><caption class="sr-only">Day close by outlet</caption><thead><tr>'
            '<th scope="col">Outlet</th><th scope="col" class="dt__th--right">Open checks</th><th scope="col" class="dt__th--right">Sales today</th>'
            '<th scope="col" class="dt__th--right">Covers</th><th scope="col" class="dt__th--right">Expected cash</th><th scope="col">State</th><th scope="col"><span class="sr-only">Actions</span></th>'
            '</tr></thead><tbody>%s</tbody></table></div>'
            '<p class="field__hint">An outlet can close its day only when all its checks are settled, transferred (with approval) or voided. The steps below are those of <b>Travancore Restaurant</b> – the outlet selected.</p></section>'
            % (svg('building', 16), body))
    k = s.find('<div class="law dcw">')
    s = s[:k] + card + '\n          ' + s[k:]
    s = s.replace('Step 1 · Checks <small>must be zero before closing</small>', 'Step 1 · Checks <small>Travancore Restaurant · must be zero before closing</small>', 1)
    s = s.replace('Close outlet day</a>', 'Close Travancore day</a>', 1) if False else s
    wr(P, s)
    tbl.tool_run(P)
print('RT-10 done')
from ui import ensure_flow_done
s = rd(P)
s = ensure_flow_done(s, 'The outlet day is closed: revenue, tax and payments go to the General Ledger and the outlet\u2019s business date is locked.')
wr(P, s)
