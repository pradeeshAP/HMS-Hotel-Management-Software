"""Housekeeping items 59, 63, 65, 66, 67, 69 (68 Key Control Log report and the menu items 61, 62, 64 go in later passes).
59  HK-01: "Generate task sheets" -> "Room Service Allocation".
63  HK-08 Inspection queue: public areas waiting for inspection (cleaned areas of HK-15) with the checklist HK-O07.
65  HK-R01 Room status report: every status in full form, and the rooms floor by floor (from HK-02).
66  HK-R10 Staffing forecast: premium, interactive (view switch, series toggles, day tooltips – CSS only).
67  HK-R11 DND and refused service: guest name.
69  HK-R13 Room history: one or more rooms, a date or a range (quick 7 / 30 days), daily who cleaned, inspected, released.
Idempotent."""
import os, re, sys, datetime as dt
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr, span
import fdrooms

SVG = '<svg class="icon" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#%s"/></svg>'
FULL = {'VI': 'Vacant inspected', 'VC': 'Vacant clean', 'VD': 'Vacant dirty', 'OD': 'Occupied dirty', 'OC': 'Occupied clean', 'OOO': 'Out of order', 'OOS': 'Out of service'}

# ---------------------------------------------------------------- 59
P = 'housekeeping/hk-01-housekeeping-dashboard/index.html'
s = rd(P); o = s
s = re.sub(r'(data-leads-to="HK-04">(?:<svg.*?</svg>)?)Generate task sheets', r'\1Room Service Allocation', s, flags=re.S)
if s != o:
    wr(P, s); print('HK-01 button renamed')

# ---------------------------------------------------------------- 63
P = 'housekeeping/hk-08-inspection-queue/index.html'
s = rd(P); o = s
if 'iq-pa' not in s:
    AREAS = [('Lobby', 'Floor mopping', 'Biju K', '07:00', 'Done 07:40'), ('Public washrooms', 'Washroom check', 'Ajith M', '08:00', 'Done 08:20'),
             ('Car park', 'Sweep and empty bins', 'Satheesan', '07:30', 'Done 08:05'), ('Pool deck', 'Deck wash and furniture wipe', 'Satheesan', '08:30', 'Done 09:10'),
             ('Spa', 'Reception and corridor clean', 'Prasad V', '09:30', 'Done 09:55')]
    lis = ''.join('<li class="iq-pa__r"><span class="iq-pa__a"><b>%s</b><small>%s · %s · %s</small></span><a class="btn btn--sm btn--primary" href="/housekeeping/hk-o07-public-area-checklist/" data-leads-to="HK-O07">Inspect</a></li>' % (a, t, who, d) for a, t, who, _, d in AREAS)
    sec = ('<section class="la-card iq-pa" aria-labelledby="iq-pa-t" data-code="HK-08-public"><h2 class="iq-h" id="iq-pa-t">Public areas waiting for inspection <span>cleaned today – from Public Area Cleaning (HK-15)</span></h2>'
           '<ul class="iq-pa__l">' + lis + '</ul><a class="lad-more" href="/housekeeping/hk-15-public-area-cleaning/" data-leads-to="HK-15">Open public area cleaning</a></section>')
    k = s.find('<div class="iq-cols">')
    s = s[:k] + sec + s[k:]
    s = s.replace('<li><b>41</b>inspected today</li>', '<li><b>41</b>inspected today</li><li><b>5</b>public areas</li>', 1)
    c = rd('housekeeping/hk-08-inspection-queue/hk-08-inspection-queue.css')
    c += ('\n/* 2026-12-06 – public area inspection */\n.iq-pa{margin:0 0 16px}\n.iq-pa__l{list-style:none;margin:8px 0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:8px}\n'
          '.iq-pa__r{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:10px 12px;border:1px solid var(--line);border-radius:12px;background:#fff}\n'
          '.iq-pa__a{display:grid;gap:2px;min-width:0}.iq-pa__a small{color:var(--ink-3);font-size:12px}\n')
    wr('housekeeping/hk-08-inspection-queue/hk-08-inspection-queue.css', c)
if s != o:
    wr(P, s); print('HK-08 public areas added')

# ---------------------------------------------------------------- 65 HK-R01
P = 'housekeeping/hk-r01-room-status-report/index.html'
s = rd(P); o = s
for k, v in FULL.items():
    s = s.replace('>%s</label>' % k, '>%s</label>' % v).replace('aria-label="Sort by %s,' % k, 'aria-label="Sort by %s,' % v)
if 'hkr01-floors' in s and '<td data-label="Guest">–</td><td data-label="Stay">Occupied' in s:   # first run had no guest names
    a0 = s.find('<h2 class="hkr01-floors">'); b0 = s.find('<p class="o3-foot">', a0)
    s = s[:a0] + s[b0:]
if 'hkr01-floors' not in s:
    hk = rd('housekeeping/hk-02-room-status-board/index.html')
    arts = re.findall(r'<article class="rt rx[^"]*" id="r-(\d+)" aria-label="Room \d+, ([^,]+), ([^"]+)">(.*?)</article>', hk, re.S)
    G = fdrooms.load()
    floors = {}
    for no, typ, st, body in arts:
        txt = [x.strip() for x in re.sub(r'<details.*?</details>', '', re.sub(r'<svg.*?</svg>', '', body, flags=re.S), flags=re.S).split('<') if x.strip()]
        plain = [re.sub(r'^[^>]*>', '', x).strip() for x in txt]
        plain = [p for p in plain if p]
        occ = next((p for p in plain if p.startswith(('Occupied', 'Vacant', 'Due out', 'Out of'))), '')
        att = next((p for p in plain if re.match(r'^[A-Z][a-z]+ [A-Z]', p) and p not in (typ,) and 'Room' not in p), '')
        last = next((p for p in plain if p.startswith(('Serviced', 'Started', 'Inspected', 'Cleaned'))), '')
        g = (G.get(no) or {}).get('guest', '')
        floors.setdefault(no[0], []).append((no, typ, st, g, occ, last))
    NAMES = {'1': 'First floor', '2': 'Second floor', '3': 'Third floor', '4': 'Fourth floor', '5': 'Fifth floor'}
    html = '<h2 class="hkr01-floors">Rooms by floor</h2>'
    for f in sorted(floors):
        rows = ''.join('<tr><td data-label="Room" data-t>%s</td><td data-label="Room type">%s</td><td data-label="Status">%s</td><td data-label="Guest">%s</td><td data-label="Stay">%s</td><td data-label="Last service">%s</td></tr>'
                       % (no, typ, st, g or '–', occ or '–', last or '–') for no, typ, st, g, occ, last in sorted(floors[f]))
        html += ('<h3>%s <small>%d rooms</small></h3><table data-mc><thead><tr><th>Room</th><th>Room type</th><th>Status</th><th>Guest</th><th>Stay</th><th>Last service</th></tr></thead><tbody>%s</tbody></table>'
                 % (NAMES[f], len(floors[f]), rows))
    k = s.find('<p class="o3-foot">', s.find('<article class="paper"'))
    if k < 0:
        k = s.find('</article>', s.find('<article class="paper"'))
    s = s[:k] + html + s[k:]
if s != o:
    wr(P, s); print('HK-R01 full forms + rooms by floor')

# ---------------------------------------------------------------- 67 HK-R11 guest name
P = 'housekeeping/hk-r11-dnd-and-refused-service/index.html'
s = rd(P); o = s
if 'Vacant – last guest checked out</td>' in s and s.count('Vacant – last guest checked out') >= 4:   # first run had no guest names
    s = re.sub(r'<td data-label="Guest" data-w2>Vacant – last guest checked out</td>', '', s)
    s = s.replace('<th>Guest</th>', '', 1)
if 'data-label="Guest"' not in s:
    G = fdrooms.load()
    def addg(m):
        r = m.group(0); no = m.group(1)
        name = (G.get(no) or {}).get('guest', '')
        return r.replace('</td>', '</td><td data-label="Guest" data-w2>%s</td>' % (name or 'Vacant – last guest checked out'), 1)
    a = s.find('<article class="paper"'); b = s.find('</article>', a)
    body = re.sub(r'<tr style="[^"]*"><td data-label="Room" data-t>(\d+)</td>.*?</tr>', addg, s[a:b], flags=re.S)
    body = re.sub(r'(<th>(?:(?!</th>).)*?>Room</label>(?:(?!</th>).)*</th>)', r'\1<th>Guest</th>', body, count=1, flags=re.S)
    s = s[:a] + body + s[b:]
if s != o:
    wr(P, s); print('HK-R11 guest names')

# ---------------------------------------------------------------- 69 HK-R13 room history
P = 'housekeeping/hk-r13-room-history/index.html'
s = rd(P); o = s
if 'hkr13-daily' not in s:
    ATT = ['Shiny Joseph', 'Lissy George', 'Rani V', 'Mariamma Varghese', 'Rekha S']
    SUP = ['Beena Thomas', 'Joseph Paul', 'Latha Nathan']
    rows = ''
    for i in range(10):
        d = dt.date(2026, 10, 22) - dt.timedelta(days=i)
        for j, room in enumerate(('308', '214')):
            k = (i * 3 + j * 7)
            dep = (k % 4 == 0)
            if room == '214' and d >= dt.date(2026, 10, 20):
                rows += '<tr><td data-label="Date" data-t>%s</td><td data-label="Room">%s</td><td data-label="Cleaned by" colspan="1">Out of order – AC compressor (WO-2201)</td><td data-label="Inspected by">–</td><td data-label="Released by">–</td><td data-label="Status at night">Out of order</td></tr>' % (d.strftime('%a %d %b'), room)
                continue
            if room == '308' and i == 0:
                rows += '<tr><td data-label="Date" data-t>%s</td><td data-label="Room">%s</td><td data-label="Cleaned by">Shiny Joseph · 08:50 – in progress</td><td data-label="Inspected by">waiting</td><td data-label="Released by">–</td><td data-label="Status at night">–</td></tr>' % (d.strftime('%a %d %b'), room)
                continue
            t1 = '%02d:%02d' % (8 + k % 3, (k * 7) % 60)
            t2 = '%02d:%02d' % (9 + k % 3, (k * 11 + 20) % 60)
            score = 88 + (k * 5) % 12
            rel = 'Front desk – %s' % ('arrival assigned' if dep else 'room released') if dep else SUP[(k + 1) % 3]
            rows += ('<tr><td data-label="Date" data-t>%s</td><td data-label="Room">%s</td><td data-label="Cleaned by">%s · %s%s</td><td data-label="Inspected by">%s · %s · %d %%</td>'
                     '<td data-label="Released by">%s · %s</td><td data-label="Status at night">%s</td></tr>') % (
                d.strftime('%a %d %b'), room, ATT[k % 5], t1, ' (departure)' if dep else ' (stay-over)', SUP[k % 3], t2, score, rel, t2, 'Vacant inspected' if dep else 'Occupied clean')
    daily = ('<h2 class="hkr13-daily">Daily activity – who cleaned, inspected and released</h2><p class="o3-foot" style="margin-top:0">Rooms 308, 214 · 13–22 Oct 2026 (10 days). Choose one or more rooms and any date or range in the filters (Today, Last 7 days, Last 30 days or From – To); earlier days stay in the history.</p>'
             '<table data-mc><thead><tr><th>Date</th><th>Room</th><th>Cleaned by</th><th>Inspected by</th><th>Released by</th><th>Status at night</th></tr></thead><tbody>' + rows + '</tbody></table>')
    a = s.find('<article class="paper"')
    k = s.find('<h2', a)
    s = s[:k] + daily + s[k:]
    s = re.sub(r'(<div class="paper__meta"><strong>Room history</strong><br>)Room 308 · 1–22 Oct 2026', r'\1Rooms 308, 214 · 13–22 Oct 2026', s)
    # filters: rooms (several) and a quick period
    rooms = sorted(set(re.findall(r'id="r-(\d{3})"', rd('housekeeping/hk-02-room-status-board/index.html'))))
    i = s.find('id="rep-filters"')
    m = re.search(r'<div class="field" data-fw="s"><label class="field__label" for="rf-hk-r13-0">From</label>', s[i:])
    if m:
        k = i + m.start()
        extra = ('<div class="field" data-fw="m"><label class="field__label" for="rf-hk-r13-r">Rooms</label><select class="field__input hkr13-rooms" id="rf-hk-r13-r" name="rooms" multiple size="5">'
                 + ''.join('<option%s>%s</option>' % (' selected' if r in ('308', '214') else '', r) for r in rooms) + '</select><span class="field__hint">One or more rooms – Ctrl / ⌘ + click to add</span></div>'
                 '<div class="field" data-fw="s"><label class="field__label" for="rf-hk-r13-p">Period</label><select class="field__input field__input--select" id="rf-hk-r13-p" name="period"><option>Custom (From – To)</option><option>Today</option><option>Last 7 days</option><option selected>Last 10 days</option><option>Last 30 days</option></select></div>')
        s = s[:k] + extra + s[k:]
        s = s.replace('id="rf-hk-r13-0" type="date" name="from" value="2026-10-01"', 'id="rf-hk-r13-0" type="date" name="from" value="2026-10-13"')
    s = s.replace('Any room: choose it in the filter. Same events as Room Detail (HK-03).', 'Any rooms and days: choose them in the filters. Same events as Room Detail (HK-03); kept for every day, so earlier activity can be traced.')
if s != o:
    wr(P, s); print('HK-R13 daily history + filters')
c = rd('housekeeping/hk-r13-room-history/hk-r13-room-history.css')
if '.hkr13-rooms' not in c:
    c += '\n/* 2026-12-06 – rooms multi-select */\n.hkr13-rooms{height:auto;min-height:120px;padding:6px}\n'
    wr('housekeeping/hk-r13-room-history/hk-r13-room-history.css', c)

# ---------------------------------------------------------------- 66 HK-R10 interactive forecast
P = 'housekeeping/hk-r10-staffing-forecast/index.html'
s = rd(P); o = s
if 'sfx' not in s:
    a = s.find('<article class="paper"'); b = s.find('</article>', a)
    rows = []
    for r in re.findall(r'<tr[^>]*>(<td.*?)</tr>', s[a:b], re.S):
        cells = [re.sub(r'<[^>]+>', '', c).strip() for c in re.findall(r'<td[^>]*>(.*?)</td>', r, re.S)]
        if len(cells) >= 9 and re.match(r'\w{3} \d\d \w{3}', cells[0]):
            rows.append(cells)
    occ = [int(r[1].rstrip(' %')) for r in rows]
    need = [int(r[5]) for r in rows]; ros = [int(r[6]) for r in rows]
    dep = [int(r[2]) for r in rows]; stay = [int(r[3]) for r in rows]; arr = [int(r[4]) for r in rows]
    mx = max(max(ros), max(need)); mw = max(d + s_ for d, s_ in zip(dep, stay))
    cols = ''
    for i, r in enumerate(rows):
        cols += ('<div class="sfx-col%s" tabindex="0"><div class="sfx-bars">'
                 '<i class="sfx-b sfx-b--occ" style="--h:%d%%"></i>'
                 '<i class="sfx-b sfx-b--dep" style="--h:%.1f%%"></i><i class="sfx-b sfx-b--stay" style="--h:%.1f%%"></i>'
                 '<i class="sfx-b sfx-b--need" style="--h:%.1f%%"></i><i class="sfx-b sfx-b--ros" style="--h:%.1f%%"></i></div>'
                 '<span class="sfx-d">%s<b>%s</b></span>'
                 '<div class="sfx-tip" role="tooltip"><b>%s</b><span>Occupancy %s · departures %s · stay-overs %s · arrivals %s</span><span>Attendants needed %s · rostered %s · gap %s</span>%s</div></div>') % (
            ' is-wk' if r[0].startswith(('Sat', 'Sun')) else '', occ[i], dep[i] * 100 / mw, stay[i] * 100 / mw, need[i] * 100 / mx, ros[i] * 100 / mx,
            r[0][:3], r[0][4:], r[0], r[1], r[2], r[3], r[4], r[5], r[6], r[7], ('<em>%s</em>' % r[8]) if r[8] else '')
    avg_occ = sum(occ) / len(occ)
    peak = rows[occ.index(max(occ))]
    band = ('<section class="sfx" aria-label="Interactive staffing forecast">'
            + '<ul class="sfx-k"><li><b>%.0f %%</b>average occupancy</li><li><b>%s</b>peak day · %s</li><li><b>%d</b>departures in 14 days</li><li><b>%d</b>attendant shifts rostered</li><li><b>+%d</b>shifts above need</li></ul>' % (
                avg_occ, peak[1], peak[0], sum(dep), sum(ros), sum(ros) - sum(need)) +
            '<div class="sfx-ctl" role="group" aria-label="Chart view">'
            '<input type="radio" name="sfx-v" id="sfx-v1" checked><label for="sfx-v1">Staffing</label>'
            '<input type="radio" name="sfx-v" id="sfx-v2"><label for="sfx-v2">Workload</label>'
            '<input type="radio" name="sfx-v" id="sfx-v3"><label for="sfx-v3">Occupancy</label>'
            '<span class="sfx-sep"></span>'
            '<label class="sfx-tg"><input type="checkbox" id="sfx-wk" checked> Weekends highlighted</label></div>'
            '<div class="sfx-legend"><span class="l-need">Needed</span><span class="l-ros">Rostered</span><span class="l-dep">Departures</span><span class="l-stay">Stay-overs</span><span class="l-occ">Occupancy</span></div>'
            '<div class="sfx-chart">' + cols + '</div>'
            '<p class="sfx-hint">Point at a day (or tab to it) to see its figures and events. Switch the view above; the table below has every number and sorts by any column.</p></section>')
    k = s.find('</header>', a) + len('</header>')
    s = s[:k] + band + s[k:]
    css = r'''
/* 2026-12-06 – interactive staffing forecast (CSS only) */
.sfx{margin:14px 0 18px;padding:16px;border:1px solid var(--line);border-radius:14px;background:linear-gradient(180deg,color-mix(in srgb,var(--em-600) 4%,#fff),#fff)}
.sfx-k{list-style:none;margin:0 0 14px;padding:0;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:8px}
.sfx-k li{display:grid;gap:2px;padding:10px 12px;border-radius:12px;background:#fff;box-shadow:inset 0 0 0 1px var(--line);font-size:11.5px;color:var(--ink-3)}
.sfx-k b{font-size:20px;color:var(--ink);font-variant-numeric:tabular-nums}
.sfx-ctl{display:flex;flex-wrap:wrap;align-items:center;gap:6px;margin-bottom:10px}
.sfx-ctl input[type=radio]{position:absolute;opacity:0;pointer-events:none}
.sfx-ctl label{cursor:pointer;padding:6px 14px;border-radius:999px;font-size:12.5px;font-weight:600;color:var(--ink-2,#374151);box-shadow:inset 0 0 0 1px var(--line);background:#fff}
.sfx-ctl input[type=radio]:checked + label{background:var(--em-600);color:#fff;box-shadow:none}
.sfx-ctl input[type=radio]:focus-visible + label{outline:2px solid rgb(var(--gold-rgb,200 169 106));outline-offset:2px}
.sfx-sep{flex:1}
.sfx-ctl .sfx-tg{box-shadow:none;background:none;font-weight:500;display:flex;align-items:center;gap:6px}
.sfx-legend{display:flex;flex-wrap:wrap;gap:14px;margin:0 0 8px;font-size:12px;color:var(--ink-3)}
.sfx-legend span::before{content:"";display:inline-block;width:10px;height:10px;border-radius:3px;margin-right:6px;vertical-align:-1px;background:var(--c)}
.l-need{--c:var(--em-600)}.l-ros{--c:rgb(var(--gold-rgb,200 169 106))}.l-dep{--c:#C05621}.l-stay{--c:#2B6CB0}.l-occ{--c:var(--em-600)}
.sfx-chart{display:grid;grid-template-columns:repeat(14,minmax(0,1fr));gap:6px;height:220px;align-items:end;padding:8px 4px 0;border-bottom:1px solid var(--line);
  background:repeating-linear-gradient(to top,transparent 0 43px,color-mix(in srgb,var(--line) 70%,transparent) 43px 44px)}
.sfx-col{position:relative;display:grid;grid-template-rows:1fr auto;height:100%;border-radius:8px;outline:none;cursor:default}
.sfx-col.is-wk{background:color-mix(in srgb,rgb(var(--gold-rgb,200 169 106)) 10%,transparent)}
.sfx:has(#sfx-wk:not(:checked)) .sfx-col.is-wk{background:none}
.sfx-bars{display:flex;align-items:flex-end;justify-content:center;gap:3px;padding:0 3px}
.sfx-b{display:none;width:12px;height:var(--h);border-radius:5px 5px 2px 2px;transition:height .25s ease-out,filter .15s}
.sfx:has(#sfx-v1:checked) .sfx-b--need{display:block;background:var(--em-600)}
.sfx:has(#sfx-v1:checked) .sfx-b--ros{display:block;background:rgb(var(--gold-rgb,200 169 106))}
.sfx:has(#sfx-v2:checked) .sfx-b--dep{display:block;background:#C05621}
.sfx:has(#sfx-v2:checked) .sfx-b--stay{display:block;background:#2B6CB0}
.sfx:has(#sfx-v3:checked) .sfx-b--occ{display:block;width:22px;background:linear-gradient(180deg,var(--em-600),color-mix(in srgb,var(--em-600) 55%,#fff))}
.sfx:has(#sfx-v1:checked) .sfx-legend :is(.l-dep,.l-stay,.l-occ),.sfx:has(#sfx-v2:checked) .sfx-legend :is(.l-need,.l-ros,.l-occ),.sfx:has(#sfx-v3:checked) .sfx-legend :is(.l-need,.l-ros,.l-dep,.l-stay){display:none}
.sfx-d{display:grid;justify-items:center;padding:6px 0 4px;font-size:10.5px;color:var(--ink-3);line-height:1.2}
.sfx-d b{font-size:12px;color:var(--ink)}
.sfx-col:hover .sfx-b,.sfx-col:focus-visible .sfx-b{filter:brightness(1.12)}
.sfx-col:focus-visible{box-shadow:0 0 0 2px rgb(var(--gold-rgb,200 169 106))}
.sfx-tip{position:absolute;bottom:calc(100% + 6px);left:50%;transform:translate(-50%,4px);z-index:5;width:220px;display:grid;gap:3px;padding:10px 12px;border-radius:10px;
  background:var(--em-900,#0E1A2B);color:#fff;font-size:11.5px;line-height:1.4;opacity:0;pointer-events:none;transition:opacity .15s,transform .15s;box-shadow:0 10px 24px rgb(0 0 0 / .18)}
.sfx-tip b{font-size:12.5px}.sfx-tip em{font-style:normal;color:rgb(var(--gold-rgb,200 169 106))}
.sfx-col:first-child .sfx-tip,.sfx-col:nth-child(2) .sfx-tip{left:0;transform:translate(0,4px)}
.sfx-col:last-child .sfx-tip,.sfx-col:nth-last-child(2) .sfx-tip{left:auto;right:0;transform:translate(0,4px)}
.sfx-col:hover .sfx-tip,.sfx-col:focus-visible .sfx-tip{opacity:1;transform:translate(-50%,0)}
.sfx-col:is(:first-child,:nth-child(2),:last-child,:nth-last-child(2)):is(:hover,:focus-visible) .sfx-tip{transform:translate(0,0)}
.sfx-hint{margin:8px 0 0;font-size:11.5px;color:var(--ink-3)}
@media (prefers-reduced-motion:reduce){.sfx-b,.sfx-tip{transition:none}}
@media print{.sfx-ctl,.sfx-hint,.sfx-tip{display:none}}
@media (max-width:760px){.sfx-k{grid-template-columns:repeat(2,minmax(0,1fr))}.sfx-chart{height:180px;gap:2px}.sfx-b{width:7px}}
'''
    c = rd('housekeeping/hk-r10-staffing-forecast/hk-r10-staffing-forecast.css')
    wr('housekeeping/hk-r10-staffing-forecast/hk-r10-staffing-forecast.css', c + css)
if s != o:
    wr(P, s); print('HK-R10 interactive forecast')
