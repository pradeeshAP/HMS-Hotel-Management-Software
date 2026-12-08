"""Item 19 follow-up: every LA-02 row's status cell shows only the three statuses (rows whose cell carried extra
attributes were missed by la19_guest_flow.py); LA-03 status log, hold banner and pick list use the same words. Idempotent."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr, span

PILL = {'recv': '<span class="pill hk-pill lo--recv">Laundry received</span>', 'ready': '<span class="pill hk-pill lo--ready">Ready</span>',
        'dlv': '<span class="pill hk-pill lo--billed">Delivered</span>'}
DEF = {'recv': 'Being washed and pressed', 'ready': 'Laundry associate told – collect, bill and deliver', 'dlv': 'Billed to the guest folio'}
P = 'laundry/la-02-guest-laundry-orders/index.html'
s = rd(P)
out, pos, n = [], 0, 0
for m in re.finditer(r'<tr class="lo-row st-([a-z]+)[^"]*"', s):
    a, b = span(s, m.start(), 'tr')
    if a < pos:
        continue
    row = s[a:b]; st = m.group(1)
    def cell(q):
        global n
        body = q.group(2)
        if re.fullmatch(r'%s<span class="fd-sub la-note">[^<]*</span>' % re.escape(PILL.get(st, '')), body):
            return q.group(0)
        notes = [x for x in re.findall(r'<span class="fd-sub la-note">([^<]*)</span>', body) if x.strip()]
        note = notes[0] if notes else DEF.get(st, '')
        if 'collection run' in note or 'not counted' in note:
            note = DEF[st]
        n += 1
        return q.group(1) + PILL.get(st, '') + '<span class="fd-sub la-note">%s</span>' % note + '</td>'
    row = re.sub(r'(<td class="dt__td" data-label="Status"[^>]*>)(.*?)</td>', cell, row, count=1, flags=re.S)
    row = row.replace('<span class="fd-sub">not counted yet</span>', '')
    out.append(s[pos:a]); out.append(row); pos = b
out.append(s[pos:]); s = ''.join(out)
s = s.replace('marks its order <b>Received</b>', 'marks its order <b>Laundry received</b>')
s = s.replace('creates the order as <b>Picked up</b>', 'creates the order as <b>Laundry received</b>')
s = s.replace('created – Picked up<small>', 'created – Laundry received<small>')
wr(P, s)
print('LA-02 status cells fixed:', n, '| old words left:', len(re.findall(r'lo--(?:proc|pick|hold|out)"', s)))

P = 'laundry/la-03-guest-laundry-order/index.html'
s = rd(P); o = s
s = re.sub(r'<li><b>Now</b><span>In process · ([A-Za-z ]+?) \(', lambda m: '<li><b>Now</b><span>Laundry received · %s (' % m.group(1).lower(), s)
s = s.replace('<strong>On hold</strong>', '<strong>Waiting for the guest</strong>')
s = re.sub(r'<li><b></b><span>On hold ([0-9:]+) by', r'<li><b>\1</b><span>Note by', s)
s = s.replace(' · Out for delivery</small>', ' · Ready</small>')
if s != o:
    wr(P, s)
print('LA-03 left:', len(re.findall(r'In process|Out for delivery|<strong>On hold', s)))
