"""Item 8: Reputation Dashboard (RPM-01) redesigned – premium, modern look:
hero band (score ring, stars, rank, sparkline) + six KPI tiles, score-trend chart (12 weeks, score line + review bars),
rating distribution and sentiment, then websites, needs attention, topics (diverging bars), competitor rank and alerts.
All the old links and drawers (RPM-D02 …) are kept. Styles in rpm-01-reputation-dashboard.css (prefix rd-). Idempotent."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr, span

P = 'reputation-manager/rpm-01-reputation-dashboard/index.html'
CSS = 'reputation-manager/rpm-01-reputation-dashboard/rpm-01-reputation-dashboard.css'
s = rd(P)
if 'class="rd-hero"' in s:
    print('already done'); sys.exit()


def take(t, needle, tag):
    k = t.find(needle); assert k >= 0, needle
    i = t.rfind('<' + tag, 0, k); a, b = span(t, i, tag)
    return t[a:b]


m = s.find('<main'); h = s.find('</header>', m) + len('</header>')
banner = take(s, 'fd-banner fd-banner--warn', 'div')
sites = take(s, 'aria-labelledby="t-site"', 'section')
alerts = take(s, 'aria-labelledby="t-al"', 'section')
att = take(s, 'aria-labelledby="t-att"', 'section')
rank = take(s, 'data-code="RPM-01-comp"', 'a')
topics = take(s, 'aria-labelledby="t-top"', 'section')
end = s.find('<div class="fd-toast" id="downloaded"', h)
assert end > 0
SV = lambda ic, w=16: '<svg class="icon" width="%d" height="%d" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#%s"/></svg>' % (w, w, ic)

# ------------------------------------------------------------------ hero
score = 80.3
C = 2 * 3.14159 * 52
spark = [74, 76, 79, 77, 81, 79, 83, 80, 84, 82, 88, 78]
pts = ' '.join('%d,%d' % (i * 20, 40 - (v - 70) * 2) for i, v in enumerate(spark))
stars = ''.join(SV('star', 18) for _ in range(4)) + '<span class="rd-star-part" style="--p:2%">' + SV('star', 18) + '</span>'
hero = (
    '<section class="rd-hero" data-code="RPM-01-1" aria-label="Reputation at a glance">'
    '<a class="rd-hero__main" href="#rpm-d02-score" data-leads-to="RPM-D02">'
    '<svg class="rd-ring" viewBox="0 0 128 128" role="img" aria-label="Reputation score 80.3 of 100"><circle class="rd-ring__bg" cx="64" cy="64" r="52"/>'
    '<circle class="rd-ring__fg" cx="64" cy="64" r="52" stroke-dasharray="%.1f %.1f" transform="rotate(-90 64 64)"/>'
    '<text x="64" y="62" text-anchor="middle" class="rd-ring__v">80.3</text><text x="64" y="82" text-anchor="middle" class="rd-ring__s">out of 100</text></svg>'
    '<span class="rd-hero__txt"><span class="rd-hero__k">Reputation score · last 90 days</span>'
    '<span class="rd-hero__h">Very good <span class="rd-up">%s +1.4</span></span>'
    '<span class="rd-stars" aria-label="Average rating 4.02 of 5">%s<b class="num">4.02</b><small>/ 5 · 8.0 / 10</small></span>'
    '<span class="rd-hero__m">59 reviews on 7 websites · ranked <b>2 of 5</b> in the competitive set</span></span>'
    '<span class="rd-spark" aria-hidden="true"><svg viewBox="0 0 220 44" preserveAspectRatio="none"><polyline points="%s"/></svg><small>12 weeks</small></span>'
    '</a>' % (score / 100 * C, C, SV('trending-up', 14), stars, pts))
tiles = [
    ('#rpm-d02-rating', 'Average rating', '4.02', '/5', '+0.07', 'ok', 'star', '<span class="rd-bar"><i style="--v:80%"></i></span>8.0 / 10 across all websites'),
    ('#rpm-d02-reviews', 'Reviews', '59', '', '+8%', 'ok', 'message-square', '<span class="rd-mini">' + ''.join('<i style="--h:%d%%"></i>' % v for v in (55, 60, 70, 65, 80, 75, 90, 78, 92, 85, 100, 72)) + '</span>all from the last 90 days'),
    ('#rpm-d02-replyrate', 'Reply rate', '64', '%', '−4 pts', 'bad', 'send', '<span class="rd-bar rd-bar--t"><i style="--v:64%"></i><em style="--t:90%" title="Target 90 %"></em></span>target 90 % (RPS-03)'),
    ('#rpm-d02-replytime', 'Average reply time', '31', ' h', '−3 h', 'ok', 'clock', '<span class="rd-bar"><i style="--v:65%"></i></span>bad reviews: 24 h limit'),
    ('#rpm-d02-nps', 'NPS', '+54', '', '+6', 'ok', 'smile', '<span class="rd-nps"><i style="--w:67%" class="p"></i><i style="--w:20%" class="n"></i><i style="--w:13%" class="d"></i></span>67 % promoters · 13 % detractors'),
    ('#rpm-d02-cases', 'Open cases', '8', ' / 2 overdue', '+1', 'bad', 'alert', '<span class="rd-bar rd-bar--bad"><i style="--v:25%"></i></span>2 of 8 past their time limit'),
]
kp = ''.join('<a class="rd-kpi%s" href="%s" data-leads-to="RPM-D02"><span class="rd-kpi__top"><span class="rd-kpi__ic">%s</span><span class="rd-kpi__l">%s</span>'
             '<span class="rd-d rd-d--%s">%s</span></span><span class="rd-kpi__v num">%s<small>%s</small></span><span class="rd-kpi__s">%s</span></a>'
             % (' rd-kpi--bad' if href.endswith('cases') else '', href, SV(ic), l, tone, d, v, u, sub) for href, l, v, u, d, tone, ic, sub in tiles)
hero += '<div class="rd-kpis">' + kp + '</div></section>'

# ------------------------------------------------------------------ trend chart
weeks = ['6 Aug', '13 Aug', '20 Aug', '27 Aug', '3 Sep', '10 Sep', '17 Sep', '24 Sep', '1 Oct', '8 Oct', '15 Oct', '22 Oct']
revs = [8, 9, 10, 9, 11, 10, 12, 11, 13, 12, 14, 10]
X = lambda i: 48 + i * 50
Y = lambda v: 190 - (v - 60) * 4          # 60 -> 190, 100 -> 30
g = ['<line class="rd-ch__grid" x1="40" x2="610" y1="%d" y2="%d"/><text class="rd-ch__ax" x="34" y="%d" text-anchor="end">%d</text>' % (Y(v), Y(v), Y(v) + 4, v) for v in (60, 70, 80, 90, 100)]
bars = ''.join('<rect class="rd-ch__bar" x="%d" y="%d" width="22" height="%d" rx="4"><title>%s: %d reviews</title></rect>' % (X(i) - 11, 190 - r * 6, r * 6, weeks[i], r) for i, r in enumerate(revs))
line = ' '.join('%d,%d' % (X(i), Y(v)) for i, v in enumerate(spark))
area = '%d,190 ' % X(0) + line + ' %d,190' % X(11)
dots = ''.join('<circle class="rd-ch__dot%s" cx="%d" cy="%d" r="%d"><title>%s: score %d</title></circle>' % (' is-best' if v == 88 else (' is-now' if i == 11 else ''), X(i), Y(v), 5 if v == 88 or i == 11 else 3.5, weeks[i], v) for i, v in enumerate(spark))
lbl = ''.join('<text class="rd-ch__ax" x="%d" y="208" text-anchor="middle">%s</text>' % (X(i), w) for i, w in enumerate(weeks) if i % 2 == 1 or i == 11)
target = '<line class="rd-ch__tgt" x1="40" x2="610" y1="%d" y2="%d"/><text class="rd-ch__tgtl" x="606" y="%d" text-anchor="end">target 85</text>' % (Y(85), Y(85), Y(85) - 6)
chart = ('<svg class="rd-ch" viewBox="0 0 620 216" role="img" aria-label="Reputation score per week and reviews per week, last 12 weeks">'
         '<defs><linearGradient id="rdg" x1="0" x2="0" y1="0" y2="1"><stop offset="0" stop-color="currentColor" stop-opacity=".22"/><stop offset="1" stop-color="currentColor" stop-opacity="0"/></linearGradient></defs>'
         + ''.join(g) + bars + target + '<polygon class="rd-ch__area" points="%s" fill="url(#rdg)"/><polyline class="rd-ch__line" points="%s"/>' % (area, line) + dots + lbl + '</svg>')
trend = ('<section class="card rd-card rd-trend" data-code="RPM-01-2" aria-labelledby="t-trend"><div class="rd-card__h"><div><h2 class="s-card-title" id="t-trend">Score trend</h2>'
         '<p class="rd-card__d">Reputation score per week (line) and reviews per week (bars)</p></div>'
         '<label class="sw rpm-ov"><input type="checkbox" role="switch"><span class="sw__track"></span>Occupancy &amp; ADR</label></div>'
         '<dl class="rd-strip"><div><dt>This week</dt><dd class="num">78<small>/100</small></dd></div><div><dt>Best week</dt><dd class="num">88<small> · 15 Oct</small></dd></div>'
         '<div><dt>Reviews · 12 weeks</dt><dd class="num">129</dd></div><div><dt>vs 4 weeks ago</dt><dd class="num rd-d--bad">−2<small> pts</small></dd></div></dl>'
         + chart + '<p class="rd-legend"><span class="rd-lg rd-lg--line">Score</span><span class="rd-lg rd-lg--bar">Reviews</span><span class="rd-lg rd-lg--tgt">Target</span>'
         '<span class="fd-muted">Occupancy and ADR from <a class="fd-link" href="/revenue-management/rv-01-revenue-dashboard/" data-leads-to="RM">Revenue Management</a></span></p></section>')

# ------------------------------------------------------------------ rating distribution + sentiment
dist = [(5, 27), (4, 17), (3, 7), (2, 5), (1, 3)]
dl = ''.join('<li><span class="rd-dist__s">%d %s</span><span class="rd-dist__b rd-dist__b--%d"><i style="--v:%d%%"></i></span><b class="num">%d</b><small class="num">%d %%</small></li>'
             % (k, SV('star', 12), k, round(n / 27 * 100), n, round(n / 59 * 100)) for k, n in dist)
pos, neu, neg = 44, 7, 8
c2 = 2 * 3.14159 * 34
seg = lambda n: n / 59 * c2
donut = ('<svg class="rd-donut" viewBox="0 0 96 96" role="img" aria-label="Sentiment: 44 positive, 7 neutral, 8 negative">'
         '<circle class="rd-donut__p" cx="48" cy="48" r="34" stroke-dasharray="%.1f %.1f" transform="rotate(-90 48 48)"/>'
         '<circle class="rd-donut__u" cx="48" cy="48" r="34" stroke-dasharray="%.1f %.1f" stroke-dashoffset="-%.1f" transform="rotate(-90 48 48)"/>'
         '<circle class="rd-donut__n" cx="48" cy="48" r="34" stroke-dasharray="%.1f %.1f" stroke-dashoffset="-%.1f" transform="rotate(-90 48 48)"/>'
         '<text x="48" y="50" text-anchor="middle" class="rd-donut__v">75%%</text><text x="48" y="63" text-anchor="middle" class="rd-donut__s">positive</text></svg>'
         % (seg(pos), c2, seg(neu), c2, seg(pos), seg(neg), c2, seg(pos) + seg(neu)))
mix = ('<section class="card rd-card rd-mix" aria-labelledby="t-mix"><div class="rd-card__h"><div><h2 class="s-card-title" id="t-mix">Ratings &amp; sentiment</h2>'
       '<p class="rd-card__d">59 reviews, last 90 days</p></div><a class="fd-link" href="/reputation-manager/rpm-06-insights/" data-leads-to="RPM-06">Insights →</a></div>'
       '<ul class="rd-dist">' + dl + '</ul><div class="rd-sent">' + donut +
       '<ul class="rd-sent__l"><li class="p"><b class="num">44</b> positive</li><li class="u"><b class="num">7</b> neutral</li><li class="n"><b class="num">8</b> negative</li></ul></div></section>')

# ------------------------------------------------------------------ topics as diverging bars
good = [('Staff', 24), ('Pool', 12), ('General', 9), ('Wi-Fi', 8), ('Check-in', 8)]
bad = [('Cleanliness', 4), ('Smell', 4), ('Bathroom', 1), ('AC', 1), ('Wi-Fi', 1)]
tl = lambda lst, cls, mx: ''.join('<li><a class="fd-link" href="/reputation-manager/rpm-06-insights/" data-leads-to="RPM-06">%s</a><span class="rd-tb rd-tb--%s"><i style="--v:%d%%"></i></span><b class="num">%d</b></li>' % (n, cls, round(v / mx * 100), v) for n, v in lst)
topics_new = ('<section class="card rd-card" aria-labelledby="t-top"><div class="rd-card__h"><div><h2 class="s-card-title" id="t-top">What guests talk about</h2><p class="rd-card__d">Top topics by mentions</p></div>'
              '<a class="fd-link" href="/reputation-manager/rpm-06-insights/" data-leads-to="RPM-06">Insights →</a></div><div class="rd-topics"><div><h3 class="rd-h3 rd-h3--ok">Praised</h3><ul class="rd-tl">'
              + tl(good, 'ok', 24) + '</ul></div><div><h3 class="rd-h3 rd-h3--bad">Complained about</h3><ul class="rd-tl">' + tl(bad, 'bad', 24) + '</ul></div></div></section>')

# website / attention / alerts / rank reuse the existing markup with the new card class
sites = sites.replace('class="card rpm-card"', 'class="card rpm-card rd-card"', 1)
att = att.replace('class="card rpm-card rpm-att"', 'class="card rpm-card rpm-att rd-card rd-att"', 1)
alerts = alerts.replace('class="card rpm-card rpm-alcard"', 'class="card rpm-card rpm-alcard rd-card rd-alerts"', 1)
rank = rank.replace('class="card rpm-card rpm-rank"', 'class="card rpm-card rpm-rank rd-card rd-rank"', 1)

body = ('\n' + banner + '\n' + hero + '\n<div class="rd-row rd-row--a">' + trend + mix + '</div>\n'
        '<div class="rd-row rd-row--b">' + att + sites + '</div>\n'
        '<div class="rd-row rd-row--c">' + topics_new + rank + alerts + '</div>\n')
s = s[:h] + body + s[end:]
wr(P, s)

css = r'''
/* ---- 2026-12-04 premium dashboard (item 8) – prefix rd- ---- */
body[data-code="RPM-01"] .rd-hero{display:grid;grid-template-columns:minmax(420px,1.1fr) 2fr;gap:16px;margin:0 0 16px}
.rd-hero__main{position:relative;display:grid;grid-template-columns:auto 1fr;grid-template-rows:1fr auto;gap:4px 22px;align-items:center;padding:22px 24px;border-radius:16px;color:#fff;text-decoration:none;overflow:hidden;
  background:radial-gradient(120% 140% at 100% 0%,rgb(var(--gold-rgb,200 169 106)/.28),transparent 55%),linear-gradient(135deg,var(--em-900),var(--em-600));box-shadow:0 10px 30px -12px rgb(14 26 43/.45)}
.rd-hero__main:hover{transform:translateY(-2px);transition:transform .2s ease-out}
.rd-ring{width:128px;height:128px;grid-row:1/3}
.rd-ring__bg{fill:none;stroke:rgb(255 255 255/.14);stroke-width:12}
.rd-ring__fg{fill:none;stroke:rgb(var(--gold-rgb,200 169 106));stroke-width:12;stroke-linecap:round}
.rd-ring__v{fill:#fff;font:600 30px/1 var(--font-display);}
.rd-ring__s{fill:rgb(255 255 255/.7);font:500 10px var(--font-ui);letter-spacing:.06em;text-transform:uppercase}
.rd-hero__txt{display:flex;flex-direction:column;gap:6px;min-width:0}
.rd-hero__k{font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:rgb(255 255 255/.72)}
.rd-hero__h{font:600 28px/1.1 var(--font-display);display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.rd-up{display:inline-flex;align-items:center;gap:4px;font:600 12px var(--font-ui);padding:3px 9px;border-radius:999px;background:rgb(47 133 90/.35);color:#d7f5e3}
.rd-stars{display:flex;align-items:center;gap:2px;color:rgb(var(--gold-rgb,200 169 106))}
.rd-stars .icon{fill:currentColor}
.rd-star-part{opacity:.35}
.rd-stars b{color:#fff;font-size:16px;margin-left:8px}.rd-stars small{color:rgb(255 255 255/.7);margin-left:6px}
.rd-hero__m{font-size:13px;color:rgb(255 255 255/.8)}.rd-hero__m b{color:rgb(var(--gold-rgb,200 169 106))}
.rd-spark{grid-column:2;display:flex;align-items:center;gap:8px;color:rgb(255 255 255/.6);font-size:11px}
.rd-spark svg{width:100%;max-width:260px;height:34px}.rd-spark polyline{fill:none;stroke:rgb(var(--gold-rgb,200 169 106));stroke-width:2.5;vector-effect:non-scaling-stroke;stroke-linejoin:round}
.rd-kpis{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.rd-kpi{display:flex;flex-direction:column;gap:6px;padding:14px 16px;border:1px solid var(--mist,#E7E3DA);border-radius:14px;background:#fff;color:inherit;text-decoration:none;box-shadow:0 1px 2px rgb(14 26 43/.04);transition:transform .2s ease-out,box-shadow .2s ease-out}
.rd-kpi:hover{transform:translateY(-2px);box-shadow:0 8px 20px -10px rgb(14 26 43/.25)}
.rd-kpi__top{display:flex;align-items:center;gap:8px}
.rd-kpi__ic{display:grid;place-items:center;width:28px;height:28px;border-radius:8px;background:rgb(var(--gold-rgb,200 169 106)/.16);color:var(--em-600)}
.rd-kpi--bad .rd-kpi__ic{background:rgb(197 48 48/.1);color:#C53030}
.rd-kpi__l{font-size:12.5px;color:var(--stone,#6B7280);flex:1}
.rd-kpi__v{font:600 26px/1.1 var(--font-display);color:var(--em-900)}.rd-kpi__v small{font:500 13px var(--font-ui);color:var(--stone,#6B7280)}
.rd-kpi__s{display:flex;flex-direction:column;gap:6px;font-size:12px;color:var(--stone,#6B7280)}
.rd-d{font-size:11.5px;font-weight:600;padding:2px 8px;border-radius:999px}
.rd-d--ok{background:rgb(47 133 90/.12);color:#2F855A}.rd-d--bad{background:rgb(197 48 48/.1);color:#C53030}
dd.rd-d--bad{background:none}
.rd-bar{position:relative;display:block;height:6px;border-radius:999px;background:#EEF0F2}
.rd-bar i{position:absolute;inset:0 auto 0 0;width:var(--v);border-radius:inherit;background:linear-gradient(90deg,var(--em-600),rgb(var(--gold-rgb,200 169 106)))}
.rd-bar--bad i{background:#C53030}
.rd-bar--t em{position:absolute;top:-3px;bottom:-3px;left:var(--t);width:2px;background:var(--em-900);border-radius:2px}
.rd-mini{display:flex;align-items:flex-end;gap:3px;height:22px}.rd-mini i{flex:1;height:var(--h);border-radius:2px;background:rgb(var(--gold-rgb,200 169 106)/.55)}
.rd-mini i:last-child{background:var(--em-600)}
.rd-nps{display:flex;height:6px;border-radius:999px;overflow:hidden;gap:2px}.rd-nps i{width:var(--w)}.rd-nps .p{background:#2F855A}.rd-nps .n{background:#CBD5E0}.rd-nps .d{background:#C53030}
.rd-row{display:grid;gap:16px;margin:0 0 16px}
.rd-row--a{grid-template-columns:1.75fr 1fr}.rd-row--b{grid-template-columns:1.25fr 1fr}.rd-row--c{grid-template-columns:1.1fr .9fr 1.1fr}
.rd-card{border-radius:14px;padding:16px 18px;display:flex;flex-direction:column;gap:10px;min-width:0}
.rd-card__h{display:flex;align-items:flex-start;justify-content:space-between;gap:12px}
.rd-card__d{margin:2px 0 0;font-size:12px;color:var(--stone,#6B7280)}
.rd-strip{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin:0}
.rd-strip div{padding:8px 12px;border-radius:10px;background:#F6F7F9}
.rd-strip dt{font-size:11.5px;color:var(--stone,#6B7280)}.rd-strip dd{margin:2px 0 0;font:600 18px var(--font-display);color:var(--em-900)}.rd-strip small{font:500 11px var(--font-ui);color:var(--stone,#6B7280)}
.rd-ch{width:100%;height:auto;color:var(--em-600)}
.rd-ch__grid{stroke:#EDEFF2;stroke-width:1}.rd-ch__ax{fill:var(--stone,#6B7280);font:500 10.5px var(--font-ui)}
.rd-ch__bar{fill:rgb(var(--gold-rgb,200 169 106)/.38)}
.rd-ch__line{fill:none;stroke:var(--em-600);stroke-width:3;stroke-linejoin:round;stroke-linecap:round}
.rd-ch__area{color:var(--em-600)}
.rd-ch__dot{fill:#fff;stroke:var(--em-600);stroke-width:2}.rd-ch__dot.is-best{fill:rgb(var(--gold-rgb,200 169 106));stroke:#fff;stroke-width:2.5}.rd-ch__dot.is-now{fill:var(--em-600);stroke:#fff;stroke-width:2.5}
.rd-ch__tgt{stroke:var(--em-900);stroke-width:1;stroke-dasharray:4 4;opacity:.45}.rd-ch__tgtl{fill:var(--em-900);opacity:.6;font:600 10px var(--font-ui)}
.rd-legend{display:flex;flex-wrap:wrap;gap:14px;align-items:center;margin:0;font-size:12px}
.rd-lg{display:inline-flex;align-items:center;gap:6px}.rd-lg::before{content:"";width:14px;height:4px;border-radius:2px;background:var(--em-600)}
.rd-lg--bar::before{height:10px;width:10px;background:rgb(var(--gold-rgb,200 169 106)/.5)}.rd-lg--tgt::before{background:none;border-top:2px dashed var(--em-900);opacity:.5}
.rd-legend .fd-muted{margin-left:auto}
.rd-dist{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:8px}
.rd-dist li{display:grid;grid-template-columns:44px 1fr 28px 38px;align-items:center;gap:10px;font-size:13px}
.rd-dist__s{display:inline-flex;align-items:center;gap:3px;font-weight:600;color:var(--em-900)}.rd-dist__s .icon{fill:rgb(var(--gold-rgb,200 169 106));color:rgb(var(--gold-rgb,200 169 106))}
.rd-dist__b{position:relative;height:10px;border-radius:999px;background:#EEF0F2}.rd-dist__b i{position:absolute;inset:0 auto 0 0;width:var(--v);border-radius:inherit;background:var(--em-600)}
.rd-dist__b--4 i{background:color-mix(in srgb,var(--em-600) 70%,#fff)}.rd-dist__b--3 i{background:#B7791F}.rd-dist__b--2 i{background:#C05621}.rd-dist__b--1 i{background:#C53030}
.rd-dist small{color:var(--stone,#6B7280);text-align:right}
.rd-sent{display:flex;align-items:center;gap:18px;padding-top:10px;border-top:1px solid #EEF0F2}
.rd-donut{width:96px;height:96px;flex:none}.rd-donut circle{fill:none;stroke-width:12}
.rd-donut__p{stroke:#2F855A}.rd-donut__u{stroke:#CBD5E0}.rd-donut__n{stroke:#C53030}
.rd-donut__v{font:600 18px var(--font-display);fill:var(--em-900)}.rd-donut__s{font:500 9.5px var(--font-ui);fill:var(--stone,#6B7280)}
.rd-sent__l{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:6px;font-size:13px}
.rd-sent__l li{display:flex;align-items:center;gap:8px}.rd-sent__l li::before{content:"";width:10px;height:10px;border-radius:3px}
.rd-sent__l .p::before{background:#2F855A}.rd-sent__l .u::before{background:#CBD5E0}.rd-sent__l .n::before{background:#C53030}
.rd-topics{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.rd-h3{margin:0 0 8px;font:600 12px var(--font-ui);letter-spacing:.05em;text-transform:uppercase}.rd-h3--ok{color:#2F855A}.rd-h3--bad{color:#C53030}
.rd-tl{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:9px}
.rd-tl li{display:grid;grid-template-columns:86px 1fr 24px;align-items:center;gap:8px;font-size:13px}
.rd-tb{position:relative;height:8px;border-radius:999px;background:#F1F2F4}.rd-tb i{position:absolute;inset:0 auto 0 0;width:max(var(--v),4%);border-radius:inherit}
.rd-tb--ok i{background:#2F855A}.rd-tb--bad i{background:#C53030}
.rd-tl b{text-align:right}
body[data-code="RPM-01"] .rd-row .rpm-two,body[data-code="RPM-01"] .rd-row>.rpm-card{margin:0}
body[data-code="RPM-01"] .rd-alerts .rpm-als{max-height:330px;overflow:auto}
body[data-code="RPM-01"] .rd-att .rpm-att__grid{grid-template-columns:1fr 1fr}
@media (max-width:1280px){body[data-code="RPM-01"] .rd-hero{grid-template-columns:1fr}.rd-row--c{grid-template-columns:1fr 1fr}.rd-row--c>.rd-alerts{grid-column:1/-1}}
@media (max-width:1024px){.rd-row--a,.rd-row--b,.rd-row--c{grid-template-columns:1fr}.rd-kpis{grid-template-columns:1fr 1fr}}
@media (max-width:760px){.rd-hero__main{grid-template-columns:1fr;justify-items:start}.rd-ring{grid-row:auto}.rd-spark{grid-column:1}.rd-kpis{grid-template-columns:1fr}.rd-strip{grid-template-columns:1fr 1fr}.rd-topics{grid-template-columns:1fr}
  body[data-code="RPM-01"] .rd-att .rpm-att__grid{grid-template-columns:1fr}}
@media (prefers-reduced-motion:reduce){.rd-kpi,.rd-hero__main{transition:none}}
'''
c = rd(CSS)
if 'prefix rd-' not in c:
    wr(CSS, c + css)
print('RPM-01 redesigned')
