"""Item 261: Group requests waiting for approval (RV-10) – 'View request' opens the whole request: guest and contact, every
night with rooms and rates, meals, hall and extras, value, displacement, advance and the requester's note. Idempotent."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr

P = 'revenue-management/rv-10-group-evaluation/index.html'
s = rd(P)
X = '<svg class="icon" width="20" height="20" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#x"/></svg>'
EYE = '<svg class="icon" width="14" height="14" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#eye"/></svg>'


def inr(v):
    t = str(int(v))
    if len(t) <= 3:
        return t
    h, tl = t[:-3], t[-3:]
    return re.sub(r'(\d)(?=(\d\d)+$)', r'\1,', h) + ',' + tl


REQ = [
    dict(id='GRP-0004', name='Kerala Pharma dealers meet', company='Kerala Pharma Distributors Pvt Ltd', contact='Suresh Varma · +91 98470 21455 · suresh.varma@keralapharma.example',
         by='Anita Mohan (Reservations)', sent='22-10-2026 08:40', dates='Sat 05 – Mon 07 Dec 2026 · 2 nights', meal='MAP (breakfast and dinner)', seg='Corporate group (MICE)',
         nights=[('Sat 05 Dec', 'GDLX', 15, 'Single', 7400), ('Sat 05 Dec', 'GDLX', 10, 'Double', 7900), ('Sun 06 Dec', 'GDLX', 15, 'Single', 7400), ('Sun 06 Dec', 'GDLX', 10, 'Double', 7900)],
         extras=[('Dinner for 35 guests × 2 nights (₹1,399)', 97930), ('Periyar hall, 2 days', 60000), ('Projector, sound and stage', 17070)],
         displ=245000, adv='25 % (₹1,38,750) by 20 Nov', note='Dealers arrive by bus at 14:00; one complimentary room for the tour leader asked.'),
    dict(id='GRP-0001', name='Vijay–Nathan wedding (rate change)', company='Private – Vijay family', contact='Meera Vijay · +91 94460 77812 · meera.vijay@mail.example',
         by='Rohit Kumar (Sales)', sent='22-10-2026 09:55', dates='Sun 22 – Wed 25 Nov 2026 · 3 nights', meal='CP (breakfast)', seg='Social group (wedding)',
         nights=[('Sun 22 Nov', 'GDLX', 12, 'Single', 8000), ('Sun 22 Nov', 'PDLX', 10, 'Double', 8500), ('Mon 23 Nov', 'GDLX', 12, 'Single', 8000), ('Mon 23 Nov', 'PDLX', 10, 'Double', 8500),
                 ('Tue 24 Nov', 'GDLX', 12, 'Single', 8000), ('Tue 24 Nov', 'PDLX', 10, 'Double', 8500)],
         extras=[('Wedding banquet, Meenachil hall (BQ)', 900000), ('Welcome drinks and mehendi dinner', 141000)],
         displ=1182000, adv='50 % (₹7,92,000) paid · balance on arrival', note='Rate change asked: ₹8,000 instead of ₹8,600 for the single rooms; the banquet stays as booked.'),
    dict(id='GRP-0005', name='Sharma wedding', company='Private – Sharma family', contact='Rakesh Sharma · +91 98950 33410 · rakesh.sharma@mail.example',
         by='Anita Mohan (Reservations)', sent='22-10-2026 05:10', dates='Fri 20 – Sun 22 Nov 2026 · 2 nights', meal='CP (breakfast)', seg='Social group (wedding)',
         nights=[('Fri 20 Nov', 'GDLX', 40, 'Single', 8000), ('Fri 20 Nov', 'PDLX', 30, 'Single', 8000), ('Sat 21 Nov', 'GDLX', 40, 'Single', 8000), ('Sat 21 Nov', 'PDLX', 30, 'Single', 8000)],
         extras=[], displ=1400000, adv='25 % (₹2,80,000) on confirmation', note='Rooming list in two weeks; ₹8,500 for rooms with two adults. 2-night retail guests cannot book Sat.'),
]

if 'rv10-view-' not in s:
    mods = ''
    for r in REQ:
        rows = ''
        rooms_val = 0
        for n, rt, k, occ, rate in r['nights']:
            v = k * rate
            rooms_val += v
            rows += ('<tr><td class="dt__td nw" data-label="Night">%s</td><td class="dt__td" data-label="Room type"><span class="code-chip">%s</span></td>'
                     '<td class="dt__td dt__td--right num" data-label="Rooms">%d</td><td class="dt__td" data-label="Occupancy">%s</td>'
                     '<td class="dt__td dt__td--right num" data-label="Rate">₹%s</td><td class="dt__td dt__td--right num" data-label="Value">₹%s</td></tr>') % (n, rt, k, occ, inr(rate), inr(v))
        ex = sum(v for _, v in r['extras'])
        total = rooms_val + ex
        exrows = ''.join('<dt>%s</dt><dd class="num">₹%s</dd>' % (t, inr(v)) for t, v in r['extras'])
        net = total - r['displ']
        mods += ('<div class="modal modal--lg" id="rv10-view-%s" role="dialog" aria-modal="true" aria-labelledby="rv10-view-%s-t"><a class="modal__backdrop" href="#main" aria-label="Close" tabindex="-1"></a>'
                 '<div class="modal__box"><div class="modal__head"><div><h2 class="modal__title" id="rv10-view-%s-t">%s · %s</h2><p class="modal__desc">The whole request as sent from New group (RS-14b) – read only.</p></div>'
                 '<a class="modal__close" href="#main" aria-label="Close">%s</a></div><div class="modal__body">'
                 '<dl class="s-kv rv10-kv"><dt>Company / guest</dt><dd>%s</dd><dt>Contact</dt><dd>%s</dd><dt>Requested by</dt><dd>%s · sent %s</dd><dt>Dates</dt><dd>%s</dd>'
                 '<dt>Segment</dt><dd>%s</dd><dt>Meal plan</dt><dd>%s</dd><dt>Advance</dt><dd>%s</dd></dl>'
                 '<h3 class="rv-h3">Rooms by night</h3><div class="s-scroll"><table class="dt__table dt--hug" data-nosort data-mc><caption class="sr-only">Rooms by night</caption>'
                 '<thead><tr><th scope="col">Night</th><th scope="col">Room type</th><th scope="col" class="dt__th--right">Rooms</th><th scope="col">Occupancy</th><th scope="col" class="dt__th--right">Rate</th><th scope="col" class="dt__th--right">Value</th></tr></thead>'
                 '<tbody>%s</tbody></table></div>'
                 '<h3 class="rv-h3">Value</h3><dl class="s-kv rv10-kv"><dt>Rooms</dt><dd class="num">₹%s</dd>%s<dt><b>Group value</b></dt><dd class="num"><b>₹%s</b></dd>'
                 '<dt>Retail revenue displaced</dt><dd class="num">−₹%s</dd><dt><b>Net of displacement</b></dt><dd class="num %s"><b>%s₹%s</b></dd></dl>'
                 '<p class="field__hint"><b>Note from the requester:</b> %s</p></div>'
                 '<div class="modal__foot"><a class="btn" href="/reservation/rs-14-group-reservation/new-group.html" data-leads-to="RS-14b">Open the group form</a>'
                 '<a class="btn" href="#rv10-dec">Decline</a><a class="btn" href="#rv10-counter">Counter-offer</a><a class="btn btn--primary" href="#rv10-acc">Accept</a></div></div></div>') % (
            r['id'], r['id'], r['id'], r['id'], r['name'], X, r['company'], r['contact'], r['by'], r['sent'], r['dates'], r['seg'], r['meal'], r['adv'], rows,
            inr(rooms_val), exrows, inr(total), inr(r['displ']), 'rv-up' if net >= 0 else 'rv-dn', '+' if net >= 0 else '−', inr(abs(net)), r['note'])
        # the list row: a View button and the figures of the request
        rid = r['id']
        a = s.index('<b>%s</b>' % rid, s.index('id="rv10-req"'))
        b = s.index('</tr>', a)
        row = s[a:b]
        row2 = row.replace('<td class="dt__td nw"><a class="btn btn--xs btn--primary" href="#rv10-acc">Accept</a>',
                           '<td class="dt__td nw"><a class="btn btn--xs" href="#rv10-view-%s">%sView request</a> <a class="btn btn--xs btn--primary" href="#rv10-acc">Accept</a>' % (rid, EYE), 1)
        row2 = re.sub(r'(<td class="dt__td dt__td--right num">)₹[\d,]+(</td><td class="dt__td dt__td--right num">)[+−-]₹[\d,]+',
                      lambda m: m.group(1) + '₹' + inr(total) + m.group(2) + ('+' if net >= 0 else '−') + '₹' + inr(abs(net)), row2, count=1)
        s = s[:a] + row2 + s[b:]
    i = s.index('<div class="modal modal--sm" id="rv10-acc"')
    s = s[:i] + mods + s[i:]
    wr(P, s)
    print('RV-10 views', s.count('href="#rv10-view-'))
c = 'revenue-management/rv-10-group-evaluation/rv-10-group-evaluation.css'
t = rd(c)
if '.rv10-kv' not in t:
    wr(c, t + '\n/* 2026-12-03 (client 261): the whole group request */\n.rv10-kv { margin: 0 0 12px; }\n')
