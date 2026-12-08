"""HK-01 dashboard + section names (client notes 85, 87, 88, 90, 98).
* Ready to Sell = only rooms inspected and approved by the supervisor (16), not clean-uninspected rooms.
* Arrival-ready rooms come from the same 16 (so the two match).
* Occupied dirty = occupied rooms not yet cleaned (guest in house / check-out not done).
* Sections are floor / room-range based (no east / west wing); Progress by floor or by section.
* "Alerts" card is called "Housekeeping Requests"."""
import re, glob, os
from cr import *

SEC = {'Floor 1 east': 'Floor 1 · 101–113', 'Floors 1–2 link': 'Floors 1–2 · 114–207', 'Floor 2 west': 'Floor 2 · 208–301',
       'Floor 3 east': 'Floor 3 · 302–314', 'Floors 3–4 link': 'Floors 3–4 · 315–408', 'Floor 4 west': 'Floor 4 · 409–503', 'Floor 4 north': 'Floor 4 · 501–506',
       'Floor 5 ·': 'Floor 5 ·'}
n = 0
for fp in glob.glob(os.path.join(ROOT, 'housekeeping*', '**', '*.html'), recursive=True) + glob.glob(os.path.join(ROOT, 'front-desk*', '**', '*.html'), recursive=True):
    rel = os.path.relpath(fp, ROOT).replace(os.sep, '/')
    s = rd(rel)
    t = s
    for a, b in SEC.items():
        t = t.replace(a, b)
    t = re.sub(r'\b(east|west) wing\b', 'floor', t)
    if t != s:
        wr(rel, t); n += 1
print('section names on', n, 'pages')

f = 'housekeeping/hk-01-housekeeping-dashboard/index.html'
s = rd(f)
s = s.replace('<p class="hkx-lead"><b class="num">20</b> rooms are ready to sell', '<p class="hkx-lead"><b class="num">16</b> rooms are ready to sell (inspected)')
s = s.replace('<strong class="hkx-tile__n num">20</strong>               <span class="hkx-tile__line">4 clean (not inspected) · 16 inspected</span>',
              '<strong class="hkx-tile__n num">16</strong>               <span class="hkx-tile__line">Inspected and approved by the supervisor · 4 clean rooms wait for inspection</span>')
s = s.replace('<span class="hkx-tile__s">Vacant clean + vacant inspected</span>', '<span class="hkx-tile__s">Only inspected rooms are ready to sell (HKS-02)</span>')
s = s.replace('--w:21.7%', '--w:17.4%')
s = s.replace('<span class="hkx-tile__line">3 with a ready room · 6 without</span>', '<span class="hkx-tile__line">3 with a ready-to-sell room · 6 without</span>')
s = s.replace('<span class="hkx-tile__s">7 rooms assigned + 2 in the queue</span>', '<span class="hkx-tile__s">ready rooms are taken from the 16 ready to sell</span>')
s = s.replace('<span class="hkx-tile__l">Occupied dirty / clean</span>', '<span class="hkx-tile__l">Occupied dirty / clean</span>')
s = s.replace('<span class="hkx-tile__line">4 stayover rooms to service</span>', '<span class="hkx-tile__line">4 occupied rooms not cleaned yet (guest in house or check-out not done)</span>')
s = re.sub(r'20 ready of 92', '16 ready of 92', s)
s = s.replace('<h2 class="hkx-card__t" id="hkx-al-t">Alerts</h2>', '<h2 class="hkx-card__t" id="hkx-al-t">Housekeeping Requests</h2>')
s = s.replace('aria-label="Alerts and work queue"', 'aria-label="Housekeeping requests and work queue"')
# progress by floor (no wings) above the section list
if 'HK-01-floors' not in s:
    floors = [('Floor 1', 13, 11, 9), ('Floor 2', 19, 15, 13), ('Floor 3', 19, 12, 10), ('Floor 4', 18, 10, 8), ('Floor 5', 13, 8, 6)]
    li = ''.join(f'<li><b>{fl}</b><span class="hkx-fl__bar"><i style="--w:{round(d / tot * 100)}%"></i></span><span class="num">{d} / {tot}</span><span class="fd-muted">{ins} inspected</span></li>' for fl, tot, d, ins in floors)
    block = (f'<div class="hkx-fl" data-code="HK-01-floors"><h3 class="hkx-fl__t">By floor</h3><ul class="hkx-fl__l">{li}</ul>'
             '<p class="fd-muted">Below: by section – a section is a range of rooms on a floor (e.g. 101–113), set in Sections (HKS-03).</p></div>')
    s = s.replace('<h2 class="hkx-card__t" id="hkx-sec-t">Progress by section</h2>', '<h2 class="hkx-card__t" id="hkx-sec-t">Progress by floor and section</h2>')
    i = s.find('</header>', s.find('id="hkx-sec-t"')) + len('</header>')
    s = s[:i] + block + s[i:]
    cf = 'housekeeping/hk-01-housekeeping-dashboard/hk-01-housekeeping-dashboard.css'
    wr(cf, rd(cf) + '\n/* 2026-11-24 progress by floor (client notes 90) */\n.hkx-fl { margin: 4px 0 12px; }\n.hkx-fl__t { margin: 0 0 6px; font-size: 14px; }\n.hkx-fl__l { list-style: none; margin: 0; padding: 0; display: grid; gap: 6px; }\n.hkx-fl__l li { display: grid; grid-template-columns: 70px 1fr auto auto; gap: 10px; align-items: center; }\n.hkx-fl__bar { height: 8px; border-radius: 999px; background: var(--em-50); overflow: hidden; }\n.hkx-fl__bar i { display: block; height: 100%; width: var(--w); background: var(--em-600); border-radius: inherit; }\n')
wr(f, s)
print('hk01 ok', s.count('16 ready of 92'))
