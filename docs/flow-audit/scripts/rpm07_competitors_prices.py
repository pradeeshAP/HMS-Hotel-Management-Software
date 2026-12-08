"""Round 2026-11-16 G: RPM-07 Competitors.
- Ranking (index.html): five hotel cards (score, rating, reviews, tonight's price), the score trend (moved here from the
  Trends tab, which is removed) beside "Price tonight", and the ranking table with a "Price tonight" column.
- Price history (price-history.html, new tab): every night's price of every hotel with filters by date, month or
  From / To (header Filter button), quick period chips and Export.
- Scores: Competitor 2 / 3 / 4 = 79 / 77 / 74 so that the rank "2 of 5" shown on the dashboard is true.
Prices are demo values for a Garden Deluxe (GDLX) or equal room, best available rate on Booking.com.
Run once from the project root (index.html is rebuilt from its own table; price-history.html is made from gaps.html).
"""
import datetime as dt
import re

D = "reputation-manager/rpm-07-competitors/"
TODAY = dt.date(2026, 10, 22)
ICON = '<svg class="icon" width="{s}" height="{s}" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#{n}"/></svg>'

HOTELS = [  # name, short, score, rating, reviews, base price (weekday), colour class
    ("The Aviv Kochi", "Aviv", 80, 4.0, 60, 6850, "a"),
    ("Competitor 1 (to confirm)", "Comp 1", 88, 4.4, 142, 9200, "b"),
    ("Competitor 2 (to confirm)", "Comp 2", 79, 4.0, 96, 7300, "c"),
    ("Competitor 3 (to confirm)", "Comp 3", 77, 3.9, 74, 6200, "d"),
    ("Competitor 4 (to confirm)", "Comp 4", 74, 3.8, 58, 5600, "e"),
]
TREND = {"a": [76, 77, 79, 78, 79, 80], "b": [86, 86, 87, 87, 88, 88], "c": [78, 77, 77, 76, 78, 79],
         "d": [77, 76, 76, 76, 75, 77], "e": [73, 74, 74, 73, 74, 74]}
MONTHS = ["May", "Jun", "Jul", "Aug", "Sep", "Oct"]


def inr(v):
    s = str(v)
    if len(s) > 3:
        head, tail = s[:-3], s[-3:]
        head = re.sub(r"(\d)(?=(\d\d)+$)", r"\1,", head)
        s = head + "," + tail
    return "₹" + s


def price(base, day, k):
    """deterministic nightly price: weekend +12 %, a small wave per hotel, Puja holidays (19-24 Oct) +8 %"""
    w = 1.12 if day.weekday() in (4, 5) else 1.0
    wave = [0, 2, -1, 3, -2, 1, 0, -3, 2, 1][(day.toordinal() + k * 3) % 10] / 100
    hol = 1.08 if dt.date(2026, 10, 19) <= day <= dt.date(2026, 10, 24) else 1.0
    return int(round(base * w * (1 + wave) * hol / 50.0)) * 50


DAYS = [TODAY - dt.timedelta(days=i) for i in range(29, -1, -1)]  # 23-09 .. 22-10
P = {h[6]: [price(h[5], d, k) for d in DAYS] for k, h in enumerate(HOTELS)}
NOW = {c: v[-1] for c, v in P.items()}
YDAY = {c: v[-2] for c, v in P.items()}
rank = sorted(HOTELS, key=lambda h: -h[2])
RANK = {h[6]: i + 1 for i, h in enumerate(rank)}


def stars(r):
    on = int(round(r))
    return '<span class="rpm-stars" role="img" aria-label="%d of 5 stars">' % on + "".join(
        ICON.format(s=12, n="star").replace('class="icon"', 'class="icon rpm-star%s"' % (" rpm-star--on" if i < on else "")) for i in range(5)) + "</span>"


def delta(now, before):
    if now == before:
        return '<span class="rpm-d">same as yesterday</span>'
    pct = round((now - before) * 100 / before)
    cls = "rpm-d--bad" if now > before else "rpm-d--ok"
    return f'<span class="rpm-d {cls}">{ICON.format(s=12, n="trending-up" if now > before else "trending-down")}{"+" if pct > 0 else ""}{pct} % vs yesterday</span>'


def cards():
    out = []
    for name, short, sc, rt, rv, base, c in HOTELS:
        us = c == "a"
        out.append(
            f'<a class="card rpm-hc rpm-hc--{c}{" is-us" if us else ""}" href="#rpm-d10-{"abcde".index(c)}" data-leads-to="RPM-D10">'
            f'<span class="rpm-hc__top"><span class="rpm-hc__rank">#{RANK[c]}</span><span class="rpm-hc__n">{name.replace(" (to confirm)", "")}</span>'
            f'{"<span class=\"pill pill--vip\">Our hotel</span>" if us else "<span class=\"pill pill--tentative rps-confirm\">To confirm</span>"}</span>'
            f'<span class="rpm-hc__score"><b class="num">{sc}</b><small>/100</small><span class="rpm-hc__ring" style="--v:{sc}%"></span></span>'
            f'<span class="rpm-hc__meta">{stars(rt)}<span class="num">{rt}</span><span class="fd-muted">· {rv} reviews</span></span>'
            f'<span class="rpm-hc__price"><small>Price tonight · GDLX</small><b class="num">{inr(NOW[c])}</b>{delta(NOW[c], YDAY[c])}</span></a>')
    return '<section class="rpm-hcs" data-code="RPM-07-1" aria-label="Hotels compared">' + "".join(out) + "</section>"


def trend_svg():
    W, H, L, R, T, B = 640, 250, 44, 120, 18, 34
    lo, hi = 70, 90
    x = lambda i: L + i * (W - L - R) / 5
    y = lambda v: T + (hi - v) * (H - T - B) / (hi - lo)
    g = "".join(f'<line x1="{L}" x2="{W - R}" y1="{y(v):.0f}" y2="{y(v):.0f}" class="rpm-tg__grid"/><text x="{L - 10}" y="{y(v) + 4:.0f}" text-anchor="end" class="rpm-ch__t">{v}</text>' for v in (70, 75, 80, 85, 90))
    g += "".join(f'<text x="{x(i):.0f}" y="{H - 10}" text-anchor="middle" class="rpm-ch__t">{m}</text>' for i, m in enumerate(MONTHS))
    lines = ""
    for name, short, sc, rt, rv, base, c in HOTELS:
        pts = " ".join(f"{x(i):.0f},{y(v):.0f}" for i, v in enumerate(TREND[c]))
        lines += f'<polyline points="{pts}" class="rpm-ln rpm-ln--{c}"/>'
        lines += f'<circle cx="{x(5):.0f}" cy="{y(TREND[c][5]):.0f}" r="4" class="rpm-tg__dot rpm-tg__dot--{c}"/>'
        lines += f'<text x="{x(5) + 10:.0f}" y="{y(TREND[c][5]) + 4:.0f}" class="rpm-tg__lab rpm-tg__lab--{c}">{short} · {TREND[c][5]}</text>'
    # labels of Aviv / Comp 2 sit close: nudge
    return f'<svg class="rpm-tg" viewBox="0 0 {W} {H}" role="img" aria-label="Score per hotel by month, May to October 2026">{g}{lines}</svg>'


def price_card():
    mx = max(NOW.values())
    rows = ""
    for name, short, sc, rt, rv, base, c in sorted(HOTELS, key=lambda h: -NOW[h[6]]):
        diff = NOW[c] - NOW["a"]
        d = "our price" if c == "a" else (f'{"+" if diff > 0 else "−"}{inr(abs(diff))} vs us')
        rows += (f'<li class="{"is-us" if c == "a" else ""}"><span class="rpm-pt__n">{short}</span>'
                 f'<span class="rpm-pt__bar rpm-pt__bar--{c}" style="--v:{NOW[c] * 100 / mx:.0f}%"><i></i></span>'
                 f'<b class="num">{inr(NOW[c])}</b><small>{d}</small></li>')
    avg = sum(NOW[c] for c in "bcde") // 4
    pos = sorted(NOW.values(), reverse=True).index(NOW["a"]) + 1
    return (f'<section class="card rpm-card rpm-pt" data-code="RPM-07-4"><div class="fd-cardhead"><h2 class="s-card-title">Price tonight · 22-10-2026</h2>'
            f'<a class="fd-link" href="/reputation-manager/rpm-07-competitors/price-history.html" data-leads-to="RPM-07">Price history →</a></div>'
            f'<ul class="rpm-pt__l">{rows}</ul>'
            f'<dl class="rpm-tstrip rpm-tstrip--3"><div><dt>Competitor average</dt><dd class="num">{inr(avg)}</dd></div>'
            f'<div><dt>Our position</dt><dd class="num">{pos}<small> of 5 (high → low)</small></dd></div>'
            f'<div><dt>Gap to average</dt><dd class="num">{"+" if NOW["a"] >= avg else "−"}{inr(abs(NOW["a"] - avg))}</dd></div></dl>'
            f'<p class="fd-muted">Garden Deluxe or equal room, best available rate on Booking.com, read daily at 06:00 (RPM-X09).</p></section>')


def trend_card():
    return (f'<section class="card rpm-card rpm-tc" data-code="RPM-07-2"><div class="fd-cardhead"><h2 class="s-card-title">Score trend · last 6 months</h2>'
            f'<span class="fd-muted">Reputation score /100 per month</span></div>{trend_svg()}'
            f'<dl class="rpm-tstrip rpm-tstrip--3"><div><dt>Our change since May</dt><dd class="num rpm-d--ok">+4<small> pts</small></dd></div>'
            f'<div><dt>Gap to number 1</dt><dd class="num">8<small> pts (Comp 1)</small></dd></div>'
            f'<div><dt>Best climber</dt><dd class="num">Aviv<small> +4 pts</small></dd></div></dl></section>')


def ranking(s):
    m = re.search(r'<div class="pgw"><div class="s-scroll"><table class="srt dt__table dt--hug" data-code="RPM-07-1".*?</table></div></div>', s, re.S)
    t = orig = m.group(0)
    new_scores = {"Competitor 2": (79, "4.0", "Google 4.1 · Tripadvisor 3.9 · Booking.com 8.0/10"), "Competitor 3": (77, "3.9", None), "Competitor 4": (74, "3.8", None)}
    rows = re.findall(r"<tr style=.*?</tr>", t, re.S)
    for r in rows:
        nm = re.search(r"<strong>([^<]+)</strong>", r).group(1)
        c = next(h[6] for h in HOTELS if h[0] == nm)
        r2 = re.sub(r'<span class="pill pill--ready"><b class="num">\d+</b>/100</span>',
                    f'<span class="pill pill--{"ready" if HOTELS["abcde".index(c)][2] >= 80 else "tentative"}"><b class="num">{HOTELS["abcde".index(c)][2]}</b>/100</span>', r)
        r2 = re.sub(r'<td class="dt__td"[^>]*><b class="num">\d</b> of 5</td>', f'<td class="dt__td num" data-label="Price tonight">{inr(NOW[c])}<span class="fd-sub">{re.sub("<[^>]+>", "", delta(NOW[c], YDAY[c]))}</span></td><td class="dt__td"><b class="num">{RANK[c]}</b> of 5</td>', r2)
        r2 = re.sub(r"--k4:\d", f"--k4:{RANK[c]}", r2)
        r2 = re.sub(r"--k1:\d", f"--k1:{6 - RANK[c]}", r2)
        t = t.replace(r, r2)
    t = t.replace('<th scope="col"><input class="srt-i srt-a4"', '<th scope="col">Price tonight</th><th scope="col"><input class="srt-i srt-a4"', 1)
    t = t.replace("--srt-cols:auto auto auto auto auto", "--srt-cols:auto auto auto auto auto auto", 1)
    head = '<div class="rpm-sec-h"><h2 class="s-card-title">Ranking</h2><span class="fd-muted">Click a column title to sort · click a hotel for its details</span></div>'
    return s.replace(orig, head + t, 1)


def tabs(cur):
    items = [("Ranking", "/reputation-manager/rpm-07-competitors/"), ("Price history", "/reputation-manager/rpm-07-competitors/price-history.html"), ("Topic gaps", "/reputation-manager/rpm-07-competitors/gaps.html")]
    return '<nav class="ltabs" aria-label="Views"><div class="ltabs__list">' + "".join(
        f'<a href="{u}"{" aria-current=\"page\"" if n == cur else ""}>{n}</a>' for n, u in items) + "</div></nav>"


def fix_tabs(s, cur):
    return re.sub(r'<nav class="ltabs" aria-label="Views">.*?</nav>', lambda _: tabs(cur), s, count=1, flags=re.S)


# ---------- index ----------
s = open(D + "index.html", encoding="utf-8", newline="").read()
if "rpm-hcs" not in s:
    s = fix_tabs(s, "Ranking")
    s = ranking(s)
    s = s.replace('<div class="rpm-sec-h">', cards() + '<div class="rpm-cmp-row">' + trend_card() + price_card() + '</div><div class="rpm-sec-h">', 1)
    open(D + "index.html", "w", encoding="utf-8", newline="").write(s)
    print("index rebuilt")

# ---------- gaps: tabs only ----------
g = open(D + "gaps.html", encoding="utf-8", newline="").read()
open(D + "gaps.html", "w", encoding="utf-8", newline="").write(fix_tabs(g, "Topic gaps"))

# ---------- price history ----------
def history_table(days, prices):
    th = "".join(f'<th scope="col" class="dt__th--right">{h[1] if h[6] != "a" else "The Aviv Kochi"}</th>' for h in HOTELS)
    body = ""
    for i in range(len(days) - 1, -1, -1):
        d = days[i]
        vals = {c: prices[c][i] for c in "abcde"}
        avg = sum(vals[c] for c in "bcde") // 4
        pos = sorted(vals.values(), reverse=True).index(vals["a"]) + 1
        cells = "".join(f'<td class="dt__td num{" rpm-ph--us" if c == "a" else ""}">{inr(vals[c])}</td>' for c in "abcde")
        lo = min(vals, key=vals.get)
        wk = d.strftime("%a")
        body += (f'<tr><td class="dt__td nw">{d.strftime("%d-%m-%Y")}<span class="fd-sub">{wk}{" · weekend" if d.weekday() in (4, 5) else ""}{" · Puja holidays" if dt.date(2026, 10, 19) <= d <= dt.date(2026, 10, 24) else ""}</span></td>'
                 f'{cells}<td class="dt__td num">{inr(avg)}</td><td class="dt__td num">{"+" if vals["a"] >= avg else "−"}{inr(abs(vals["a"] - avg))}</td>'
                 f'<td class="dt__td"><span class="pill pill--{"ready" if pos <= 3 else "tentative"}">{pos} of 5</span></td></tr>')
    return (f'<div class="pgw"><div class="s-scroll"><table class="dt__table dt--hug rpm-ph" data-code="RPM-07-5" data-mc><caption class="sr-only">Price history</caption>'
            f'<thead><tr><th scope="col">Date</th>{th}<th scope="col" class="dt__th--right">Competitor average</th><th scope="col" class="dt__th--right">Our gap</th><th scope="col">Our position</th></tr></thead>'
            f'<tbody>{body}</tbody></table></div></div>')


def spark(c):
    v = P[c]
    lo, hi = min(min(x) for x in P.values()), max(max(x) for x in P.values())
    pts = " ".join(f"{i * 300 / 29:.0f},{60 - (p - lo) * 56 / (hi - lo):.0f}" for i, p in enumerate(v))
    return f'<svg class="rpm-sp" viewBox="0 0 300 62" preserveAspectRatio="none" aria-hidden="true"><polyline points="{pts}" class="rpm-ln rpm-ln--{c}"/></svg>'


def history_page():
    s = open(D + "gaps.html", encoding="utf-8", newline="").read()
    s = fix_tabs(s, "Price history")
    s = s.replace("<title>Competitors", "<title>Price History", 1) if "<title>Competitors" in s else s
    # header: Filter button with the period filters
    filt = ('<label class="hfilter__btn" for="rpmh-f" title="Show or hide the filters"><span>Filter</span><i class="hfilter__dot" aria-hidden="true"></i></label>'
            '<input class="hfilter__tg" type="checkbox" id="rpmh-f" aria-label="Show filters"><form class="hfilter rpm-phf" method="get" action="#applied" role="search" aria-label="Price history filters"><span class="hfilter__hic" title="Filters"></span>'
            '<div class="hfilter__grid">'
            '<fieldset class="hf-f rpm-phf__mode"><legend class="hf-f__l">Show prices for</legend><div class="rpm-seg">'
            '<label><input type="radio" name="by" value="date">A date</label><label><input type="radio" name="by" value="month">A month</label>'
            '<label><input type="radio" name="by" value="range" checked>From – To</label></div></fieldset>'
            '<label class="hf-f rpm-phf__date"><span class="hf-f__l">Date</span><input class="hf-f__c" type="date" name="date" value="2026-10-22" max="2026-10-22"></label>'
            '<label class="hf-f rpm-phf__month"><span class="hf-f__l">Month</span><input class="hf-f__c" type="month" name="month" value="2026-10" max="2026-10"></label>'
            '<label class="hf-f rpm-phf__range"><span class="hf-f__l">From</span><input class="hf-f__c" type="date" name="from" value="2026-09-23" max="2026-10-22"></label>'
            '<label class="hf-f rpm-phf__range"><span class="hf-f__l">To</span><input class="hf-f__c" type="date" name="to" value="2026-10-22" max="2026-10-22"></label>'
            '<label class="hf-f"><span class="hf-f__l">Hotel</span><select class="hf-f__c" name="hotel"><option>All hotels</option>' + "".join(f"<option>{h[0]}</option>" for h in HOTELS) + '</select></label>'
            '<label class="hf-f"><span class="hf-f__l">Room type</span><select class="hf-f__c" name="room"><option>GDLX or equal</option><option>PDLX or equal</option><option>DLXS or equal</option><option>PRMS or equal</option></select></label>'
            '<label class="hf-f"><span class="hf-f__l">Website</span><select class="hf-f__c" name="site"><option>Booking.com</option><option>Hotel website</option><option>Agoda</option><option>MakeMyTrip</option><option>Lowest of all</option></select></label>'
            '</div><div class="hfilter__acts"><button class="hfilter__clear" type="reset" title="Clear all filters"><span>Clear</span></button><label class="hfilter__done" for="rpmh-f">Done</label></div></form>')
    s = s.replace('<label class="hsearch__ic" for="rpmh-q" title="Search"><span class="sr-only">Search</span></label></div></div>',
                  '<label class="hsearch__ic" for="rpmh-q" title="Search"><span class="sr-only">Search</span></label></div>' + filt + '</div>', 1)
    s = s.replace('placeholder="Search competitor hotels"', 'placeholder="Search a date or hotel"', 1)
    # body
    a = s.index('</nav>', s.index('<nav class="ltabs"')) + len('</nav>')
    b = s.index('<details class="helpbox"')
    avg_a = sum(P["a"]) // len(P["a"])
    avg_c = sum(sum(P[c]) for c in "bcde") // (4 * len(DAYS))
    hi_a = max(P["a"]); lo_a = min(P["a"])
    cheaper = sum(1 for i in range(len(DAYS)) if P["a"][i] < sum(P[c][i] for c in "bcde") / 4)
    chips = ('<div class="rpm-phbar"><div class="rpm-phbar__q" aria-label="Quick periods">'
             '<a class="chip" href="#applied">Today</a><a class="chip" href="#applied">This week</a><a class="chip" href="#applied">This month</a>'
             '<a class="chip is-on" href="#applied" aria-current="true">Last 30 days</a><a class="chip" href="#applied">Last month</a><a class="chip" href="#applied">Last 90 days</a></div>'
             '<span class="rpm-phbar__now">' + ICON.format(s=14, n="calendar") + 'Showing <b>23-09-2026 – 22-10-2026</b> · all hotels · GDLX or equal · Booking.com</span>'
             '<span class="rpm-phbar__t"><a class="btn btn--sm" href="#" data-doc="export">' + ICON.format(s=14, n="download") + 'Export</a></span></div>')
    kpis = ('<section class="rpm-hcs rpm-hcs--ph" aria-label="Price summary">'
            + "".join(f'<div class="card rpm-hc rpm-hc--{h[6]}{" is-us" if h[6] == "a" else ""}"><span class="rpm-hc__top"><span class="rpm-hc__n">{h[0].replace(" (to confirm)", "")}</span></span>'
                      f'<span class="rpm-hc__price"><small>Average · 30 nights</small><b class="num">{inr(sum(P[h[6]]) // len(DAYS))}</b>'
                      f'<span class="fd-muted">{inr(min(P[h[6]]))} – {inr(max(P[h[6]]))}</span></span>{spark(h[6])}</div>' for h in HOTELS)
            + '</section>'
            f'<dl class="rpm-tstrip rpm-tstrip--4 rpm-phsum"><div><dt>Our average</dt><dd class="num">{inr(avg_a)}</dd></div>'
            f'<div><dt>Competitor average</dt><dd class="num">{inr(avg_c)}</dd></div>'
            f'<div><dt>Our highest / lowest</dt><dd class="num">{inr(hi_a)}<small> / {inr(lo_a)}</small></dd></div>'
            f'<div><dt>Nights we were cheaper than the average</dt><dd class="num">{cheaper}<small> of {len(DAYS)}</small></dd></div></dl>')
    body = (chips + kpis + '<div class="rpm-sec-h"><h2 class="s-card-title">Price per night</h2><span class="fd-muted">Newest first · prices include taxes as shown on the website</span></div>'
            + history_table(DAYS, P) +
            '<div class="rps-pager"><span>Showing 1–30 of 30 · 50 rows per page</span><span class="rps-pager__b"><span class="btn btn--sm is-disabled" aria-disabled="true">Previous</span><span class="rps-pager__n" aria-current="page">1</span><span class="btn btn--sm is-disabled" aria-disabled="true">Next</span></span></div>'
            '<div class="fd-toast" id="applied" role="status" aria-live="polite">' + ICON.format(s=20, n="check-circle") + '<div class="fd-toast__text">Filters applied<small>Prices for the chosen date, month or From – To period.</small></div><a class="fd-toast__x" href="#main" aria-label="Dismiss">' + ICON.format(s=18, n="x") + '</a></div>\n')
    s = s[:a] + "\n" + body + s[b:]
    s = s.replace('data-code="RPM-07"', 'data-code="RPM-07"', 1)
    return s


open(D + "price-history.html", "w", encoding="utf-8", newline="").write(history_page())
print("price-history written")
