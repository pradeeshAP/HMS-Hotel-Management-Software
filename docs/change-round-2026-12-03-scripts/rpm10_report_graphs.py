"""Item 10: Monthly reputation (R01), Department scorecard (R02), Reply performance (R03) and Survey & NPS (R04) reports
are made more illustrative: each report opens with a summary band (KPI chips), charts (bars, trend line, donut / gauge)
and a short "what it says" analysis, above the existing tables. Added to the A4 previews in Reports (RPM-15) and to the
report pages RPM-R01 … R04. Print-friendly SVG (no script). Styles at the end of css/aviv/reputation.css (prefix ra-). Idempotent."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr

esc = lambda t: t.replace('&', '&amp;')


def kpis(items):
    return '<div class="ra-kpis">' + ''.join(
        '<div class="ra-kpi"><span class="ra-kpi__l">%s</span><span class="ra-kpi__v">%s</span><span class="ra-kpi__d ra-%s">%s</span></div>' % (l, v, t, d)
        for l, v, d, t in items) + '</div>'


def hbars(title, rows, mx, unit='', tone=None, note=''):
    """rows: (label, value, shown)"""
    li = ''
    for lab, v, shown in rows:
        t = tone(v) if tone else 'a'
        li += ('<li><span class="ra-hb__l">%s</span><span class="ra-hb__b"><i class="ra-%s" style="width:%.0f%%"></i></span><b>%s%s</b></li>'
               % (esc(lab), t, max(2, v / mx * 100), shown, unit))
    return '<figure class="ra-fig"><figcaption>%s</figcaption><ul class="ra-hb">%s</ul>%s</figure>' % (title, li, ('<p class="ra-note">%s</p>' % note) if note else '')


def line(title, labels, vals, lo, hi, fmt='%.1f'):
    W, H, L, B = 420, 150, 34, 124
    X = lambda i: L + 14 + i * (W - L - 28) / (len(vals) - 1)
    Y = lambda v: B - (v - lo) / (hi - lo) * (B - 14)
    grid = ''.join('<line x1="%d" x2="%d" y1="%.1f" y2="%.1f" class="ra-g"/><text x="%d" y="%.1f" class="ra-ax" text-anchor="end">%d</text>' % (L, W - 6, Y(v), Y(v), L - 4, Y(v) + 3, v)
                   for v in range(lo, hi + 1, (hi - lo) // 4))
    pts = ' '.join('%.1f,%.1f' % (X(i), Y(v)) for i, v in enumerate(vals))
    dots = ''.join('<circle cx="%.1f" cy="%.1f" r="3.5" class="ra-dot"/><text x="%.1f" y="%.1f" class="ra-val" text-anchor="middle">%s</text>' % (X(i), Y(v), X(i), Y(v) - 8, fmt % v) for i, v in enumerate(vals))
    lab = ''.join('<text x="%.1f" y="%d" class="ra-ax" text-anchor="middle">%s</text>' % (X(i), B + 16, t) for i, t in enumerate(labels))
    return ('<figure class="ra-fig"><figcaption>%s</figcaption><svg class="ra-svg" viewBox="0 0 %d %d" role="img" aria-label="%s">%s<polyline points="%s" class="ra-line"/>%s%s</svg></figure>'
            % (title, W, H, title, grid, pts, dots, lab))


def donut(title, parts, centre, sub):
    """parts: (label, value, cls)"""
    tot = sum(p[1] for p in parts); r = 38; c = 2 * math.pi * r; off = 0; arcs = ''
    for lab, v, cls in parts:
        arcs += '<circle cx="50" cy="50" r="%d" class="ra-arc ra-%s" stroke-dasharray="%.1f %.1f" stroke-dashoffset="-%.1f" transform="rotate(-90 50 50)"/>' % (r, cls, v / tot * c, c, off)
        off += v / tot * c
    leg = ''.join('<li><i class="ra-%s"></i>%s <b>%s</b></li>' % (cls, lab, v) for lab, v, cls in parts)
    return ('<figure class="ra-fig ra-fig--d"><figcaption>%s</figcaption><div class="ra-dn"><svg class="ra-donut" viewBox="0 0 100 100" role="img" aria-label="%s">%s'
            '<text x="50" y="50" text-anchor="middle" class="ra-dn__v">%s</text><text x="50" y="63" text-anchor="middle" class="ra-dn__s">%s</text></svg><ul class="ra-leg">%s</ul></div></figure>'
            % (title, title, arcs, centre, sub, leg))


def analysis(points):
    return '<div class="ra-say"><h3>What the report says</h3><ul>' + ''.join('<li>%s</li>' % p for p in points) + '</ul></div>'


score_tone = lambda v: 'g' if v >= 85 else ('a' if v >= 75 else 'r')

R = {}
R['RPM-R01'] = ('<section class="ra" aria-label="Summary and charts">' + kpis([
    ('Reputation score', '80.3<small>/100</small>', '+1.4 vs Aug', 'up'), ('Average rating', '4.02<small>/5</small>', '+0.07', 'up'),
    ('Reviews', '59', '+7 (+13 %)', 'up'), ('Reply rate', '64 %', '+3 pts · target 90 %', 'dn'), ('Avg reply time', '31 h', '−3 h', 'up'), ('NPS', '+54', '+6', 'up')]) +
    '<div class="ra-grid">' +
    line('Reputation score – last 6 months', ['Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep'], [76.2, 77.0, 77.8, 78.4, 78.9, 80.3], 72, 84) +
    hbars('Score by website (/100)', [('Google', 90, 90), ('Agoda', 88, 88), ('Tripadvisor', 87, 87), ('Booking.com', 75, 75), ('Goibibo', 73, 73), ('MakeMyTrip', 65, 65), ('Expedia / Hotels.com', 62, 62)], 100, tone=score_tone) +
    donut('Reviews by website', [('Google', 18, 's1'), ('Booking.com', 14, 's2'), ('Tripadvisor', 9, 's3'), ('Expedia', 6, 's4'), ('Agoda', 5, 's5'), ('MakeMyTrip', 4, 's6'), ('Goibibo', 3, 's7')], '59', 'reviews') +
    hbars('Top topics – % good mentions', [('Staff', 96, '96'), ('Pool', 92, '92'), ('Wi-Fi', 89, '89'), ('Bathroom', 86, '86'), ('Cleanliness', 56, '56')], 100, ' %', tone=lambda v: 'g' if v >= 85 else ('a' if v >= 70 else 'r')) +
    '</div>' + analysis([
        'The score rose for the sixth month running – 80.3, the best this year; Google (90) and Agoda (88) lead.',
        'Expedia / Hotels.com (62) and MakeMyTrip (65) pull the average down – both have the lowest reply rates.',
        'Cleanliness is the weak topic: only 56 % of 9 mentions are good – shared with Housekeeping (see Department scorecard).',
        'Reply rate 64 % is 26 points below the 90 % target; 21 reviews are still without a reply.']) + '</section>')
R['RPM-R02'] = ('<section class="ra" aria-label="Summary and charts">' + kpis([
    ('Best department', 'Security 92', 'no complaints', 'up'), ('Lowest', 'IT 70', '5 complaints', 'dn'), ('Complaints', '35', '+4 vs Aug', 'dn'),
    ('Open cases', '8', '2 overdue', 'dn'), ('Fastest fix', 'Front Office 4 h', '', 'up'), ('Slowest fix', 'IT 18 h', '', 'dn')]) +
    '<div class="ra-grid">' +
    hbars('Department score (/100)', [('Security', 92, 92), ('Recreation', 90, 90), ('Front Office', 88, 88), ('Management', 86, 86), ('F&B', 84, 84), ('Housekeeping', 79, 79), ('Engineering', 74, 74), ('IT', 70, 70)], 100, tone=score_tone) +
    hbars('Complaints by department', [('Engineering', 11, 11), ('Housekeeping', 9, 9), ('Front Office', 6, 6), ('IT', 5, 5), ('F&B', 4, 4)], 11, tone=lambda v: 'r' if v >= 9 else 'a') +
    hbars('Average time to fix (hours)', [('IT', 18, 18), ('Engineering', 9, 9), ('Housekeeping', 6, 6), ('F&B', 5, 5), ('Front Office', 4, 4)], 18, ' h', tone=lambda v: 'r' if v > 8 else 'g') +
    donut('Open cases by department', [('Front Office', 2, 's1'), ('Housekeeping', 2, 's2'), ('Engineering', 2, 's3'), ('IT', 1, 's4'), ('F&B', 1, 's5')], '8', 'open') +
    '</div>' + analysis([
        'Engineering has the most complaints (11 – mostly AC and hot water) and IT the slowest fixes (18 h, Wi-Fi).',
        'Housekeeping is at 79 with 9 complaints – cleanliness and bathroom; 2 cases open.',
        'Security, Recreation and Management have no complaints this month.']) + '</section>')
R['RPM-R03'] = ('<section class="ra" aria-label="Summary and charts">' + kpis([
    ('Reply rate', '64 %', 'target 90 %', 'dn'), ('Reviews replied', '38', 'of 59 this month', 'up'), ('On time', '27', '71 % of replies', 'up'),
    ('Late', '11', 'past the time limit', 'dn'), ('Not replied', '21', '', 'dn'), ('Avg reply time', '31 h', '−3 h', 'up')]) +
    '<div class="ra-grid">' +
    donut('Reviews by reply status', [('On time', 27, 'g'), ('Late', 11, 'a'), ('Not replied', 21, 'r')], '64 %', 'replied') +
    hbars('Reply rate by website', [('MakeMyTrip', 100, '100'), ('Google', 83, '83'), ('Booking.com', 67, '67'), ('Tripadvisor', 56, '56'), ('Goibibo', 50, '50'), ('Agoda', 40, '40'), ('Expedia / Hotels.com', 33, '33')], 100, ' %', tone=lambda v: 'g' if v >= 80 else ('a' if v >= 50 else 'r')) +
    hbars('Average reply time by website (hours)', [('Goibibo', 50, 50), ('MakeMyTrip', 45, 45), ('Agoda', 40, 40), ('Tripadvisor', 35, 35), ('Expedia / Hotels.com', 30, 30), ('Booking.com', 25, 25), ('Google', 20, 20)], 50, ' h', tone=lambda v: 'r' if v > 36 else ('a' if v > 24 else 'g')) +
    hbars('Replies by person (incl. older reviews)', [('Neha Mathew', 38, 38), ('Anita Menon', 6, 6), ('Vikram Nair', 2, 2)], 38, note='From December 2026 only the GM, Front Office Manager, Operations Manager or a department head send replies (RPS-03); Guest Relations writes the drafts.') +
    '</div>' + analysis([
        'Google gets the fastest replies (20 h); Goibibo and MakeMyTrip wait two days.',
        'Expedia / Hotels.com has the lowest reply rate (33 %) and the lowest score – reply first there.',
        '46 replies were sent in September, 38 of them to this month’s reviews.']) + '</section>')
R['RPM-R04'] = ('<section class="ra" aria-label="Summary and charts">' + kpis([
    ('NPS', '+54', '+6 vs Aug', 'up'), ('Surveys sent', '275', '', 'up'), ('Answered', '116', '42 %', 'up'),
    ('Promoters', '67 %', '58 of 87', 'up'), ('Detractors', '13 %', '11 of 87', 'dn'), ('Low-score cases', '3', 'all open', 'dn')]) +
    '<div class="ra-grid">' +
    donut('NPS – post-stay answers', [('Promoters (9–10)', 58, 'g'), ('Passives (7–8)', 18, 'n'), ('Detractors (0–6)', 11, 'r')], '+54', 'NPS') +
    hbars('Answer rate by survey', [('In-stay check', 50, '50'), ('Post-stay 2026', 42, '42'), ('Restaurant feedback', 35, '35')], 100, ' %') +
    hbars('Score per question (of 5)', [('Overall stay', 4.6, '4.6'), ('Check-in', 4.5, '4.5'), ('Room cleanliness', 4.4, '4.4'), ('Bed and sleep', 4.4, '4.4'), ('Bathroom', 4.3, '4.3'),
                                         ('Breakfast', 4.2, '4.2'), ('Staff', 4.1, '4.1'), ('Value for money', 4.0, '4.0'), ('Wi-Fi', 4.0, '4.0')], 5, tone=lambda v: 'g' if v >= 4.4 else ('a' if v >= 4.1 else 'r')) +
    line('NPS – last 6 months', ['Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep'], [41, 44, 46, 45, 48, 54], 30, 60, '%+d') +
    '</div>' + analysis([
        'NPS +54 is the best of the year; two in three guests who answered are promoters.',
        'Wi-Fi and value for money score lowest (4.0) – the same topics appear in online reviews.',
        '3 low scores (2 / 5 or less) opened cases automatically; all three are still open.']) + '</section>')

CSS = r'''
/* ---- 2026-12-04 report analytics (item 10) – prefix ra- ---- */
.ra{display:flex;flex-direction:column;gap:14px;margin:4px 0 18px}
.ra-kpis{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:8px}
.ra-kpi{display:flex;flex-direction:column;gap:2px;padding:9px 11px;border:1px solid #E5E7EB;border-radius:10px;background:#FAFAF8}
.ra-kpi__l{font-size:11px;color:#6B7280}.ra-kpi__v{font:600 17px/1.2 var(--font-display);color:var(--em-900)}.ra-kpi__v small{font:500 11px var(--font-ui);color:#6B7280}
.ra-kpi__d{font-size:11px;font-weight:600}.ra-up{color:#2F855A}.ra-dn{color:#C53030}
.ra-grid{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.ra-fig{margin:0;padding:12px 14px;border:1px solid #E5E7EB;border-radius:10px;break-inside:avoid}
.ra-fig figcaption{font:600 12.5px var(--font-ui);color:var(--em-900);margin-bottom:8px}
.ra-hb{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:6px}
.ra-hb li{display:grid;grid-template-columns:minmax(90px,38%) 1fr 44px;gap:8px;align-items:center;font-size:12px}
.ra-hb__l{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.ra-hb__b{height:9px;border-radius:999px;background:#F1F2F4;overflow:hidden}.ra-hb__b i{display:block;height:100%;border-radius:inherit;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.ra-hb b{text-align:right;font-variant-numeric:tabular-nums}
.ra-g,.ra-hb__b i.ra-g{background:#2F855A;stroke:#EDEFF2}.ra-a{background:#B7791F}.ra-r{background:#C53030}.ra-n{background:#CBD5E0}
line.ra-g{stroke:#EDEFF2;stroke-width:1}
.ra-svg{width:100%;height:auto}.ra-ax{font:500 9.5px var(--font-ui);fill:#6B7280}.ra-val{font:600 9.5px var(--font-ui);fill:var(--em-900)}
.ra-line{fill:none;stroke:var(--em-600);stroke-width:2.5;stroke-linejoin:round}.ra-dot{fill:#fff;stroke:var(--em-600);stroke-width:2}
.ra-dn{display:flex;align-items:center;gap:16px}.ra-donut{width:120px;height:120px;flex:none}
.ra-arc{fill:none;stroke-width:16}
.ra-arc.ra-g{stroke:#2F855A}.ra-arc.ra-a{stroke:#B7791F}.ra-arc.ra-r{stroke:#C53030}.ra-arc.ra-n{stroke:#CBD5E0}
.ra-s1{stroke:#1f5c4b;background:#1f5c4b}.ra-s2{stroke:#2b7561;background:#2b7561}.ra-s3{stroke:#C8A96A;background:#C8A96A}.ra-s4{stroke:#2B6CB0;background:#2B6CB0}.ra-s5{stroke:#B7791F;background:#B7791F}.ra-s6{stroke:#C05621;background:#C05621}.ra-s7{stroke:#718096;background:#718096}
.ra-dn__v{font:600 17px var(--font-display);fill:var(--em-900)}.ra-dn__s{font:500 8.5px var(--font-ui);fill:#6B7280}
.ra-leg{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:4px;font-size:12px}
.ra-leg li{display:flex;align-items:center;gap:6px}.ra-leg i{width:10px;height:10px;border-radius:3px;flex:none;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.ra-leg b{margin-left:auto;padding-left:8px}
.ra-note{margin:6px 0 0;font-size:11px;color:#6B7280}
.ra-say{padding:12px 14px;border-radius:10px;background:#F6F7F4;border:1px solid #E5E7EB}
.ra-say h3{margin:0 0 6px;font:600 12.5px var(--font-ui);color:var(--em-900)}.ra-say ul{margin:0;padding-left:18px;display:flex;flex-direction:column;gap:3px;font-size:12.5px}
@media (max-width:1024px){.ra-kpis{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media (max-width:760px){.ra-grid{grid-template-columns:1fr}.ra-kpis{grid-template-columns:1fr 1fr}.ra-dn{flex-direction:column;align-items:flex-start}}
'''
c = rd('css/aviv/reputation.css')
if 'prefix ra-' not in c:
    wr('css/aviv/reputation.css', c + CSS)

# 1) RPM-15 previews
p = 'reputation-manager/rpm-15-reports/index.html'
s = rd(p)
for code, html in R.items():
    k = s.find('data-code="%s-paper"' % code)
    if k < 0 or s.find('<section class="ra"', k, k + 3000) > 0:
        continue
    e = s.find('</header>', k) + len('</header>')
    s = s[:e] + html + s[e:]
wr(p, s)
# 2) report pages
PAGES = {'RPM-R01': 'rpm-r01-monthly-reputation-report', 'RPM-R02': 'rpm-r02-department-scorecard',
         'RPM-R03': 'rpm-r03-reply-performance-report', 'RPM-R04': 'rpm-r04-survey-and-nps-report'}
for code, d in PAGES.items():
    p = 'reputation-manager/%s/index.html' % d
    s = rd(p)
    if '<section class="ra"' in s:
        continue
    k = s.find('<article class="paper')
    if k < 0:
        print('no paper in', d); continue
    e = s.find('</header>', k) + len('</header>')
    s = s[:e] + R[code] + s[e:]
    wr(p, s)
print('report graphs added')
