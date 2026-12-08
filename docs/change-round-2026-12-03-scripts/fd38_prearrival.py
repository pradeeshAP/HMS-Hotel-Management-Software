"""Items 279 / 281: Guest Communication (FD-38) – a 'Pre-arrival calls' tab built from the arrival list.
Each arrival shows ETA, room type, nights, mobile, requests already known and the call status; 'Call / notes' opens the
call sheet (outcome, notes, up to two written requests each assigned to Housekeeping, Front Office or F&B with a needed-by
time) and 'Save · pre-arrival done' marks the call done; 'Open booking' opens RS-07.
Front Desk Setup FDS-18 gets a 'Pre-arrival calls' card: call how many days before arrival (1), list built from,
departments a request can go to, retry rule. Idempotent."""
import os, sys, re
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr

I = lambda n, w=16: '<svg class="icon" width="%d" height="%d" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#%s"/></svg>' % (w, w, n)
CHEV = I('chevron-down', 20)

# booking, guest, arrival label, ETA, room, nights, pax, mobile, known request, status
ROWS = [
    ('FK10006', 'Mr Ravi Kabir', 'Thu 22 Oct', '23:40', 'PDLX', 4, '2 adults', '+91 6087734078', 'Late flight – keep the room, airport pick-up', 'done'),
    ('FK10013', 'Mrs Athira Nirav', 'Thu 22 Oct', '12:30', 'PRMS', 4, '2 adults', '+91 7033724972', 'GST invoice to the company email', 'done'),
    ('FK10015', 'Mr Dileep Kurian', 'Thu 22 Oct', '13:00', 'GDLX', 2, '1 adult', '+91 8052147906', '–', 'todo'),
    ('FK10022', 'Ms Lakshmi Mathew', 'Thu 22 Oct', '13:30', 'PDLX', 5, '1 adult', '+91 7075512688', '–', 'noans'),
    ('FK10034', 'Ms Pooja Neil', 'Thu 22 Oct', '14:00', 'GDLX', 5, '1 adult', '+91 9078326259', 'High floor', 'done'),
    ('FK10039', 'Mr Dileep Pranav', 'Thu 22 Oct', '14:30', 'PDLX', 1, '2 adults', '+91 9086966722', '–', 'todo'),
    ('FK10067', 'Mr Lukas Keller', 'Thu 22 Oct', '15:00', 'PDLX', 5, '2 adults + 1 child', '+41 720811894', 'Baby cot', 'todo'),
    ('FK10089', 'Dr Shruti Manav', 'Thu 22 Oct', '15:30', 'PDLX', 4, '1 adult', '+91 7079600624', 'Special diet – Jain meals (AP)', 'done'),
    ('FK10091', 'Mr Srinivas Manav', 'Thu 22 Oct', '09:35', 'GDLX', 5, '2 adults', '+91 7088495156', '–', 'todo'),
    ('FK10121', 'Ms Noura Al Saud', 'Thu 22 Oct', '16:30', 'GDLX', 5, '2 adults', '+966 729059763', 'Prayer mat in the room', 'todo'),
    ('FK10146', 'Mr Ganesh Mihir', 'Thu 22 Oct', '17:00', 'PDLX', 3, '1 adult', '+91 6046881212', '–', 'done'),
    ('FK10201', 'Mr Karthik Jatin', 'Thu 22 Oct', '17:30', 'PDLX', 2, '1 adult', '+91 8017357828', '–', 'todo'),
    ('FK10216', 'Mrs Swathi Sahil', 'Thu 22 Oct', '12:00', 'PDLX', 1, '1 adult', '+91 9095851502', 'Anniversary – cake and flowers before 12:00', 'done'),
    ('FK10233', 'Mr Imran Dhruv', 'Thu 22 Oct', '18:00', 'GDLX', 5, '2 adults', '+91 9079967739', '–', 'todo'),
    ('FK10239', 'Mr Rahul George', 'Thu 22 Oct', '19:00', 'GDLX', 3, '2 adults', '+91 6063768961', '–', 'todo'),
    ('FK10194', 'Mr Sandeep Shaan', 'Sat 24 Oct', '16:00', 'GDLX', 1, '2 adults', '+91 9092663957', '–', 'todo'),
]
PILL = {'done': '<span class="pill pill--ready">%sPre-arrival done</span>' % I('check-circle', 13),
        'noans': '<span class="pill pill--dirty">%sNo answer – call again</span>' % I('phone', 13),
        'todo': '<span class="pill pill--tentative">%sTo call</span>' % I('clock', 13)}
REQ = ['Flowers in room', 'Birthday / anniversary cake', 'Baby cot', 'Airport pickup', 'Early check-in', 'Late check-out', 'High floor',
       'Quiet room', 'Special diet', 'Honeymoon set-up', 'Adjoining rooms', 'Other – write in the note']
DEPT = ['Housekeeping', 'Front Office', 'F&amp;B']


def sel(id_, name, opts, label, req=False, first=None):
    o = ''.join('<option%s>%s</option>' % (' selected' if x == first else '', x) for x in opts)
    star = ' <span class="field__req" title="Required">*</span>' if req else ''
    return ('<div class="field" data-fw="s"><label class="field__label" for="%s">%s%s</label><div class="field__wrap">'
            '<select class="field__input field__input--select" id="%s" name="%s"%s>%s</select>%s</div></div>'
            % (id_, label, star, id_, name, ' required' if req else '', o, CHEV))


P = 'front-desk/fd-38-guest-communication/index.html'
s = rd(P)
if 'id="gctab-4"' not in s:
    n_todo = sum(1 for r in ROWS if r[-1] != 'done')
    # tab radio + label
    s = s.replace('<input type="radio" name="gctab" id="gctab-3" aria-label="Message templates">',
                  '<input type="radio" name="gctab" id="gctab-3" aria-label="Message templates"><input type="radio" name="gctab" id="gctab-4" aria-label="Pre-arrival calls">', 1)
    s = s.replace('<label for="gctab-3">Message templates <span class="stabs__n">8</span></label>',
                  '<label for="gctab-3">Message templates <span class="stabs__n">8</span></label><label for="gctab-4">Pre-arrival calls <span class="stabs__n">%d</span></label>' % n_todo, 1)
    trs, pops = [], []
    for bk, g, arr, eta, rt, n, pax, mob, rq, st in ROWS:
        trs.append(
            '<tr><td class="dt__td nw" data-label="Booking no." data-t><a class="fd-link" href="/reservation/rs-07-reservation-details/#%s" data-leads-to="RS-07">%s</a></td>'
            '<td class="dt__td nw" data-label="Guest"><strong>%s</strong><span class="fd-sub">%s</span></td>'
            '<td class="dt__td nw" data-label="Arrival">%s<span class="fd-sub">ETA %s</span></td>'
            '<td class="dt__td nw" data-label="Room · nights">%s · %d nights<span class="fd-sub">%s</span></td>'
            '<td class="dt__td" data-label="Requests known" data-w>%s</td>'
            '<td class="dt__td nw" data-label="Call status" data-s>%s</td>'
            '<td class="dt__td nw" data-a><span class="gc-pa__a"><a class="btn btn--primary btn--xs" href="#pa-%s">%sCall / notes</a>'
            '<a class="btn btn--xs" href="/reservation/rs-07-reservation-details/#%s" data-leads-to="RS-07">Open booking</a></span></td></tr>'
            % (bk, bk, g, mob, arr, eta, rt, n, pax, rq, PILL[st], bk, I('phone', 14), bk))
        k = bk.lower()
        pops.append('\n'.join([
            '<div class="modal modal--lg" id="pa-%s" data-code="FD-38-pa" role="dialog" aria-modal="true" aria-labelledby="pa-%s-t">' % (bk, bk),
            '<a class="modal__backdrop" href="#gc-pa" aria-label="Close without saving" tabindex="-1"></a>',
            '<form class="modal__box" action="/front-desk/fd-38-guest-communication/#pa-saved" method="get">',
            '<div class="modal__head"><div><h2 class="modal__title" id="pa-%s-t">Pre-arrival call – %s</h2>' % (bk, g),
            '<p class="modal__desc">%s · arrives %s, ETA %s · %s, %d nights · %s · %s</p></div>' % (bk, arr, eta, rt, n, pax, mob),
            '<a class="modal__close" href="#gc-pa" aria-label="Close">%s</a></div>' % I('x', 18),
            '<div class="modal__body"><div class="s-grid2">',
            sel('pa-%s-o' % k, 'outcome', ['Pre-arrival done – guest spoken to', 'No answer – call again', 'Message left (WhatsApp / voicemail)', 'Guest asked to call later'], 'Call outcome', True),
            '<div class="field"><span class="field__label">Requests already on the booking</span><div class="fd-display">%s</div></div>' % rq,
            '<div class="field" style="grid-column:1/-1"><label class="field__label" for="pa-%s-n">Notes</label><textarea class="field__input field__input--area" id="pa-%s-n" name="notes" rows="2" maxlength="500" placeholder="ETA confirmed, flight number, anything promised to the guest"></textarea></div>' % (k, k),
            '</div>',
            '<h3 class="gc-pa__h">Written requests</h3>',
            '<div class="gc-pa__req">',
            sel('pa-%s-r1' % k, 'req1', ['Choose…'] + REQ, 'Request 1'),
            sel('pa-%s-d1' % k, 'dept1', DEPT, 'Goes to'),
            '<div class="field" data-fw="s"><label class="field__label" for="pa-%s-t1">Needed by</label><input class="field__input num" id="pa-%s-t1" type="time" name="by1" value="%s"></div>' % (k, k, eta if eta < '23:00' else '14:00'),
            sel('pa-%s-r2' % k, 'req2', ['Choose…'] + REQ, 'Request 2'),
            sel('pa-%s-d2' % k, 'dept2', DEPT, 'Goes to', first='F&amp;B'),
            '<div class="field" data-fw="s"><label class="field__label" for="pa-%s-t2">Needed by</label><input class="field__input num" id="pa-%s-t2" type="time" name="by2"></div>' % (k, k),
            '</div>',
            '<p class="field__hint">Requests go to the department\'s queue (Housekeeping – HK-12, Front Office – FD-11, F&amp;B – Room Service RT-06) and are added to the booking (RS-07). Departments and the call day are set in Front Desk Setup (FDS-18).</p>',
            '</div>',
            '<div class="modal__foot"><a class="btn" href="#gc-pa">Cancel</a>'
            '<a class="btn" href="/reservation/rs-07-reservation-details/#%s" data-leads-to="RS-07">Open booking</a>' % bk,
            '<button class="btn btn--primary" type="submit">%sSave · pre-arrival done</button></div>' % I('check-circle'),
            '</form></div>']))
    panel = '\n'.join([
        '<section class="stabs__panel" aria-label="Pre-arrival calls"><section class="card gc-pa" id="gc-pa" data-code="FD-38-pa-list">',
        '<div class="fd-cardhead"><h2 class="s-card-title">Pre-arrival calls</h2>',
        '<span class="fd-muted">Built from the arrival list – call each guest the day before arrival (Front Desk Setup FDS-18), confirm the ETA and special requests, offer help</span></div>',
        '<div class="s-scroll"><table class="dt__table" data-code="FD-38-pa-table" data-nosort data-mc>',
        '<caption class="sr-only">Pre-arrival calls</caption>',
        '<thead><tr><th scope="col">Booking no.</th><th scope="col">Guest · mobile</th><th scope="col">Arrival</th><th scope="col">Room · nights</th><th scope="col">Requests known</th><th scope="col">Call status</th><th scope="col"></th></tr></thead>',
        '<tbody>'] + trs + ['</tbody></table></div>',
        '<p class="arl-foot"><span class="arl-hint">%s%d to call · %d done. The full arrival list is on <a href="/front-desk/fd-02-arrivals/" data-leads-to="FD-02">Arrivals (FD-02)</a>.</span></p>' % (I('info', 13), n_todo, len(ROWS) - n_todo),
        '</section></section>'])
    # close of the templates panel = last '</section>' before the tabs container ends: insert before '</div></div>' closing stabs__panels
    k1 = s.find('<section class="stabs__panel" aria-label="Message templates">')
    # find end of that panel section by counting <section / </section>
    d = 0
    for q in re.finditer(r'<section\b|</section>', s[k1:]):
        d += 1 if q.group(0) != '</section>' else -1
        if d == 0:
            e = k1 + q.end(); break
    s = s[:e] + panel + s[e:]
    # pop-ups + toast after the gc-saved toast
    toast = ('<div class="fd-toast" id="pa-saved" role="status" aria-live="polite">%s<div class="fd-toast__text">Pre-arrival call saved<small>Marked Pre-arrival done; '
             'written requests were sent to Housekeeping, Front Office or F&amp;B and added to the booking.</small></div><a class="fd-toast__x" href="#gc-pa" aria-label="Dismiss">%s</a></div>'
             % (I('check-circle', 20), I('x')))
    a = s.find('<div class="fd-toast" id="gc-saved"')
    s = s[:a] + '\n'.join(pops) + toast + s[a:]
    wr(P, s)
    C = 'front-desk/fd-38-guest-communication/fd-38-guest-communication.css'
    wr(C, rd(C) + '''
/* 2026-12-04 (client 279 / 281): Pre-arrival calls tab */
.app__content[data-code="FD-38"] .gc-tabs:has(#gc-pa:target) > input ~ .stabs__panels > .stabs__panel { display: none; }
.app__content[data-code="FD-38"] .gc-tabs:has(#gc-pa:target) > input ~ .stabs__panels > .stabs__panel:nth-child(4) { display: block; }
.app__content[data-code="FD-38"] .gc-tabs:has(#gc-pa:target) > input ~ .stabs__list label { background: transparent; color: var(--ink-3); box-shadow: none; }
.app__content[data-code="FD-38"] .gc-tabs:has(#gc-pa:target) > input ~ .stabs__list label:nth-child(4) { background: linear-gradient(180deg, var(--em-600), var(--em-800)); color: #fff; }
.gc-pa__a { display: inline-flex; gap: 6px; }
.gc-pa__h { margin: 14px 0 6px; font-size: 13px; font-weight: 650; color: var(--ink-2); }
.gc-pa__req { display: grid; grid-template-columns: minmax(0, 1.4fr) minmax(0, 1fr) minmax(0, .8fr); gap: 10px 14px; }
@media (max-width: 760px) { .gc-pa__req { grid-template-columns: 1fr; } }
''')
    print('FD-38 pre-arrival tab', len(ROWS))

# ---- FDS-18 setup card ----
S = 'front-desk-setup/fds-18-wake-up-call-message-settings/index.html'
t = rd(S)
if 'id="fds18-pa"' not in t:
    card = ('<section class="card" id="fds18-pa" data-code="FDS-18-pa"><div class="fd-cardhead"><h2 class="s-card-title">Pre-arrival calls</h2></div><div class="s-grid2">'
            '<div class="field field--toggle"><label class="sw" for="fds18-pa-on"><input id="fds18-pa-on" type="checkbox" role="switch" checked><span class="sw__track"></span>Call every guest before arrival (Guest Communication FD-38 › Pre-arrival calls)</label></div>'
            '<div class="field" data-fw="s"><label class="field__label" for="fds18-pa-days">Call how many days before arrival</label><input class="field__input num" id="fds18-pa-days" type="number" value="1" min="0" max="7"></div>'
            '<div class="field"><label class="field__label" for="fds18-pa-from">List built from</label><div class="field__wrap"><select class="field__input field__input--select" id="fds18-pa-from"><option selected>Arrival list – confirmed, guaranteed and tentative</option><option>Arrival list – confirmed and guaranteed only</option></select>' + CHEV + '</div></div>'
            '<div class="field" data-fw="s"><label class="field__label" for="fds18-pa-retry">Call again after (hours) if no answer</label><input class="field__input num" id="fds18-pa-retry" type="number" value="3" min="1" max="24"></div>'
            '<div class="field"><span class="field__label">Written requests can go to</span><div class="fd-display">Housekeeping · Front Office · F&amp;B</div><span class="field__hint">Departments from the request types (FDS-17)</span></div>'
            '<div class="field field--toggle"><label class="sw" for="fds18-pa-late"><input id="fds18-pa-late" type="checkbox" role="switch" checked><span class="sw__track"></span>Show calls not done by 18:00 in red on Front Desk Home</label></div>'
            '</div></section>')
    t = t.replace('<section class="card" id="fds18-chat"', card + '<section class="card" id="fds18-chat"', 1)
    wr(S, t)
    print('FDS-18 card')
