"""Round 2026-11-16 G: RPM-01 dashboard without blank space or sideways scroll.
- "By website": the wide table becomes a compact list (logo, name + last sync, score bar, reviews / reply rate, status)
- "Score trend": a strip of four week figures under the chart so both cards of the row end together
- "Needs attention": full width, its four groups in a 2 x 2 grid
- "Top topics" and "Competitor rank" share the last row; the rank card lists the five hotels with score bars
Run once (skips when already converted)."""
import re
P = "reputation-manager/rpm-01-reputation-dashboard/index.html"
s = open(P, encoding="utf-8", newline="").read()
if "rpm-sites" in s:
    raise SystemExit("already converted")
ICON = '<svg class="icon" width="14" height="14" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#{}"/></svg>'

# 1. By website -> list
tbl = re.search(r'<div class="pgw"><div class="s-scroll"><table class="dt__table dt--hug" data-nosort data-mc><caption class="sr-only">Score by website</caption>.*?</table></div></div>', s, re.S).group(0)
rows = []
for r in re.findall(r'<tr><td.*?</tr>', tbl, re.S):
    c = re.findall(r'<td[^>]*>(.*?)</td>', r, re.S)
    logo = re.search(r'<span class="rps-logo.*?</span>', c[0]).group(0)
    name = re.sub(r'<[^>]+>', '', c[0]).replace(re.sub(r'<[^>]+>', '', logo), '', 1).strip()
    avg = int(c[2])
    tone = "ok" if avg >= 80 else ("mid" if avg >= 65 else "bad")
    rows.append(
        f'<li class="rpm-site-r">{logo}<span class="rpm-site-r__n"><b>{name}</b><small>Synced {c[4].split(" ")[1]} · {c[4].split(" ")[0][:5]}</small></span>'
        f'<span class="rpm-site-r__bar rpm-site-r__bar--{tone}" style="--v:{avg}%"><i></i><b class="num">{avg}</b></span>'
        f'<span class="rpm-site-r__m"><b class="num">{c[1]}</b><small>reviews</small></span>'
        f'<span class="rpm-site-r__m"><b class="num">{c[3]}</b><small>replied</small></span>{c[5]}</li>'
    )
lst = ('<div class="rpm-sites__h" aria-hidden="true"><span>Website</span><span>Average /100</span><span>Reviews</span><span>Reply rate</span><span>Connection</span></div>'
       '<ul class="rpm-sites" aria-label="Score by website">' + "".join(rows) + '</ul>')
s = s.replace(tbl, lst, 1)

# 2. Score trend: four week figures
strip = ('<dl class="rpm-tstrip"><div><dt>This week</dt><dd class="num">78<small>/100</small></dd></div>'
         '<div><dt>Best week</dt><dd class="num">88<small> · 15 Oct</small></dd></div>'
         '<div><dt>Reviews · 5 weeks</dt><dd class="num">60</dd></div>'
         '<div><dt>Change vs 4 weeks ago</dt><dd class="num rpm-d--bad">−2<small> pts</small></dd></div></dl>')
s = s.replace('</svg><p class="fd-muted">Line: reputation score per week', '</svg>' + strip + '<p class="fd-muted">Line: reputation score per week', 1)

# 3. Needs attention full width with grouped blocks; topics + rank below
a = s.index('<div class="rpm-two rpm-two--b">')
b = s.index('<div class="fd-stack">', a)
att = s[a + len('<div class="rpm-two rpm-two--b">'):b]
att = att.replace('<section class="card rpm-card" data-code="RPM-01-3"', '<section class="card rpm-card rpm-att" data-code="RPM-01-3"', 1)
parts = re.split(r'(?=<h3 class="rps-h3">)', att)
head, groups = parts[0], parts[1:]
groups[-1] = groups[-1].replace('</section>', '')
att = head + '<div class="rpm-att__grid">' + "".join(f'<div class="rpm-att__g">{g}</div>' for g in groups) + '</div></section>'
end = s.index('</a></div></div>', b) + len('</a></div></div>')
stack = s[b + len('<div class="fd-stack">'):end - len('</div></div>')]
hotels = [("The Aviv Kochi", 80, True), ("Competitor 1", 88, False), ("Competitor 2", 81, False), ("Competitor 3", 79, False), ("Competitor 4", 76, False)]
hl = "".join(
    f'<li class="{"is-us" if us else ""}"><span>{n}</span><span class="rpm-rank__bar" style="--v:{v}%"><i></i></span><b class="num">{v}</b></li>'
    for n, v, us in sorted(hotels, key=lambda h: -h[1]))
stack = stack.replace('<span class="rpm-kpi__s">Gap to number 1: 8 points (Competitor 1 – to confirm)</span></a>',
                      f'<span class="rpm-kpi__s">Gap to number 1: 8 points (Competitor 1 – to confirm)</span><ol class="rpm-rank__l">{hl}</ol></a>')
s = s[:a] + att + '<div class="rpm-two rpm-two--c">' + stack + '</div>' + s[end:]
open(P, "w", encoding="utf-8", newline="").write(s)
print("done")
