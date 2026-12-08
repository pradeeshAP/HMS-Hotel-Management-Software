#!/usr/bin/env python3
"""Rebuild every contract rate-grid card of SL-01 in the 'Rate studio' design (rg2-*)."""
import re, sys, datetime, html as H

PATH = sys.argv[1]
s = open(PATH, encoding="utf-8").read()

ICON = lambda n: ('<svg class="icon" width="15" height="15" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
                  '<use href="/assets/icons/sprite.svg#%s"/></svg>' % n)

PLAN_NAME = {"EP": "Room only", "CP": "Breakfast", "MAP": "Half board", "AP": "Full board"}
MONTHS_DAYS = [30, 31, 30, 31, 31, 30, 31, 30, 31, 31, 28, 31]  # Apr .. Mar


def doy(iso):
    """day offset from 1 April (non-leap reference), month/day only"""
    d = datetime.date.fromisoformat(iso)
    ref = datetime.date(2027 if d.month >= 4 else 2028, d.month, min(d.day, 28 if d.month == 2 else d.day))
    return (ref - datetime.date(2027, 4, 1)).days


def fmt(iso):
    d = datetime.date.fromisoformat(iso)
    return "%d %s" % (d.day, d.strftime("%b"))


def money_to_int(t):
    return int(re.sub(r"[^\d]", "", t) or 0)


def find_cards(src):
    out = []
    for m in re.finditer(r'<section class="card rs19-gridcard"', src):
        i = m.start()
        depth = 0
        for mm in re.finditer(r'<section\b|</section>', src[i:]):
            if mm.group() == '</section>':
                depth -= 1
                if depth == 0:
                    out.append((i, i + mm.end()))
                    break
            else:
                depth += 1
    return out


def build(card):
    name, code = re.search(r'Rate grid · (.*?) <span class="code-chip">(.*?)</span>', card).groups()
    hint = re.search(r'<p class="field__hint">(.*?)</p>', card).group(1)
    acts = re.search(r'<div class="rs19-acts">(.*?)</div></header>', card, re.S).group(1)
    hrefs = re.findall(r'<a [^>]*href="([^"]*)"', acts)
    up_href, add_href, dl_href = hrefs[0], hrefs[1], hrefs[2]

    sums = re.findall(r'<li><b>(.*?)</b> (.*?)</li>', card.split('</ul>')[0])
    rid = re.search(r'<input type="radio" name="([^"]+)" id="([^"]+)-1"', card)
    rname, rbase = rid.group(1), rid.group(2)
    checked = int(re.search(r'id="%s-(\d+)" checked' % re.escape(rbase), card).group(1))

    panels = re.findall(r'<section class="stabs__panel" data-code="([^"]*)" aria-label="([^"]*)">(.*?)</section>', card, re.S)
    assert len(panels) == len(sums) == 4, (name, len(panels), len(sums))

    seasons = []
    for (pcode, plabel, body) in panels:
        sbar, rest = body.split('<div class="s-scroll rs19-gridscroll">')
        nm = re.search(r'<input class="field__input" id="([^"]+)" type="text" value="([^"]*)"', sbar)
        nid, nval = nm.group(1), nm.group(2)
        base = nid[:-1]  # strip trailing 'n'
        dates = re.findall(r'id="([^"]+)" type="date" value="([^"]+)"', sbar)
        ranges = []
        for k in range(0, len(dates), 2):
            ranges.append((dates[k], dates[k + 1]))
        fm = re.search(r'id="([^"]+m)" type="number" value="([^"]*)"', sbar)
        fid, fval = fm.group(1), fm.group(2)
        add_range = re.search(r'<a class="btn btn--xs" href="([^"]*)">.*?Add date range</a>', sbar).group(1)
        tools = re.findall(r'<a class="btn btn--xs" href="([^"]*)">([^<]*)</a>', sbar.split('rs19-sbar__acts')[1])
        rows = []
        for tr in re.findall(r'<tr><td class="dt__td nw" data-label="Room type".*?</tr>', rest, re.S):
            cells = re.findall(r'<td [^>]*>(.*?)</td>', tr, re.S)
            rc = re.search(r'<span class="code-chip">(.*?)</span> (.*)$', cells[0])
            inputs = re.findall(r'value="([^"]*)" aria-label="([^"]*)"', tr)
            rows.append(dict(code=rc.group(1), room=rc.group(2), plan=cells[1], rack=cells[2],
                             inp=inputs, extra=cells[6], child=cells[7], basis=cells[8]))
        seasons.append(dict(code=pcode, label=plabel, nid=nid, nval=nval, base=base, ranges=ranges,
                            fid=fid, fval=fval, add_range=add_range, tools=tools, rows=rows))

    # ---- KPI numbers
    rooms = []
    for r in seasons[0]["rows"]:
        if r["code"] not in rooms:
            rooms.append(r["code"])
    plans = []
    for r in seasons[0]["rows"]:
        if r["plan"] not in plans:
            plans.append(r["plan"])
    from collections import Counter
    basis = Counter(r["basis"] for sn in seasons for r in sn["rows"]).most_common(1)[0][0]

    o = []
    o.append('<section class="card rg2" data-code="SL-01-3-grid">')
    ACTS = ('<a class="rg2-chipbtn" href="%s">%s Upload rates</a>'
            '<a class="rg2-chipbtn" href="%s">%s Add season</a>'
            '<a data-doc="export" class="rg2-chipbtn rg2-chipbtn--solid" href="%s">%s Download grid</a>'
            % (up_href, ICON("upload"), add_href, ICON("plus"), dl_href, ICON("download")))
    # ---- seasons: radios, timeline, tabs, panels
    o.append('<div class="rg2-seasons">')
    for k in range(1, len(seasons) + 1):
        o.append('<input type="radio" name="%s" id="%s-%d"%s aria-label="%s">'
                 % (rname, rbase, k, " checked" if k == checked else "", seasons[k - 1]["nval"]))
    # timeline
    segs = []
    for k, sn in enumerate(seasons, 1):
        for (a, b) in sn["ranges"]:
            l, r = doy(a[1]), doy(b[1])
            if r < l:
                r = 364
            w = max(r - l + 1, 3)
            segs.append('<label class="rg2-seg" data-s="%d" for="%s-%d" title="%s · %s – %s" style="--l:%.3f%%;--w:%.3f%%">%s</label>'
                        % (k, rbase, k, sn["nval"], fmt(a[1]), fmt(b[1]), l / 365 * 100, w / 365 * 100, sn["nval"]))
    mon = "".join("<span>%s</span>" % m for m in "Apr May Jun Jul Aug Sep Oct Nov Dec Jan Feb Mar".split())
    o.append('<div class="rg2-tl" role="group" aria-label="Seasons across the year"><div class="rg2-tl__bar">%s</div>'
             '<div class="rg2-tl__months" aria-hidden="true">%s</div></div>' % ("".join(segs), mon))
    # tabs
    o.append('<div class="rg2-tabs" role="tablist">')
    for k, ((nm_, dt_), sn) in enumerate(zip(sums, seasons), 1):
        o.append('<label for="%s-%d" data-s="%d"><i class="rg2-dot" aria-hidden="true"></i>'
                 '<span class="rg2-tabt"><b>%s</b><small>%s</small></span><em title="Season factor">%s%%</em></label>'
                 % (rbase, k, k, nm_, dt_, sn["fval"]))
    o.append('</div>')
    # panels
    o.append('<div class="rg2-panels">')
    for k, sn in enumerate(seasons, 1):
        o.append('<section class="rg2-panel" data-code="%s" aria-label="%s">' % (sn["code"], sn["label"]))
        # inspector bar
        o.append('<div class="rg2-bar">')
        o.append('<label class="rg2-fld rg2-fld--name"><span>Season name</span><input class="rg2-in" id="%s" type="text" value="%s"></label>'
                 % (sn["nid"], sn["nval"]))
        o.append('<div class="rg2-dates">')
        for (a, b) in sn["ranges"]:
            o.append('<div class="rg2-range"><label class="rg2-fld"><span>From</span><input class="rg2-in num" id="%s" type="date" value="%s"></label>'
                     '<i class="rg2-to" aria-hidden="true">→</i>'
                     '<label class="rg2-fld"><span>To</span><input class="rg2-in num" id="%s" type="date" value="%s"></label></div>'
                     % (a[0], a[1], b[0], b[1]))
        o.append('<a class="rg2-add" href="%s">%s Add date range</a></div>' % (sn["add_range"], ICON("plus")))
        o.append('<label class="rg2-fld rg2-fld--factor"><span>Factor · %% of Regular</span>'
                 '<span class="rg2-sfx"><input class="rg2-in num" id="%s" type="number" value="%s"><b>%%</b></span></label>'
                 % (sn["fid"], sn["fval"]))
        o.append('<div class="rg2-tools">%s</div>' % "".join(
            '<a class="rg2-chipbtn" href="%s">%s</a>' % (h, t) for (h, t) in sn["tools"]))
        o.append('<div class="rg2-tools rg2-tools--acts">%s</div>' % ACTS)
        o.append('</div>')
        # matrix
        o.append('<div class="rg2-wrap"><table class="rg2-t" data-nosort role="table">'
                 '<caption class="sr-only">Rates per room type, meal plan and occupancy</caption>'
                 '<thead role="rowgroup"><tr role="row">'
                 '<th scope="col" role="columnheader">Room type</th>'
                 '<th scope="col" role="columnheader">Meal plan</th>'
                 '<th scope="col" role="columnheader" class="rg2-num">Rack · double</th>'
                 '<th scope="col" role="columnheader" class="rg2-num">Single <small>(SGL)</small></th>'
                 '<th scope="col" role="columnheader" class="rg2-num">Double <small>(DBL)</small></th>'
                 '<th scope="col" role="columnheader" class="rg2-num">Triple <small>(TPL)</small></th>'
                 '<th scope="col" role="columnheader" class="rg2-num">Extra adult <small>(bed + meals)</small></th>'
                 '<th scope="col" role="columnheader" class="rg2-num">Child 6–11 <small>(meals only)</small></th>'
                 '<th scope="col" role="columnheader">Basis</th></tr></thead>')
        # group by room
        groups = []
        for r in sn["rows"]:
            if not groups or groups[-1][0] != r["code"]:
                groups.append((r["code"], []))
            groups[-1][1].append(r)
        for (gc, grs) in groups:
            racks = [money_to_int(r["rack"]) for r in grs]
            rng = "Rack ₹{:,} – ₹{:,}".format(min(racks), max(racks))
            o.append('<tbody class="rg2-type" role="rowgroup">')
            for idx, r in enumerate(grs):
                dbl = money_to_int(r["inp"][1][0])
                rk = money_to_int(r["rack"])
                pct = round((rk - dbl) / rk * 100) if rk else 0
                if pct >= 0:
                    pdata, pdir = "−%d%%" % pct, "down"
                else:
                    pdata, pdir = "+%d%%" % (-pct), "up"
                room_cls = "rg2-room" + ("" if idx == 0 else " rg2-dup")
                rng_attr = ' data-range="%s"' % rng if idx == 0 else ""
                o.append('<tr role="row">')
                o.append('<td class="%s" role="rowheader" data-label="Room type"%s><span class="rg2-code">%s</span> <b>%s</b></td>'
                         % (room_cls, rng_attr, r["code"], r["room"]))
                o.append('<td class="rg2-plan" role="cell" data-label="Meal plan"><span class="rg2-pill rg2-pill--%s">%s</span> <small>%s</small></td>'
                         % (r["plan"].lower(), r["plan"], PLAN_NAME.get(r["plan"], "")))
                o.append('<td class="rg2-fixed" role="cell" data-label="Rack · double">%s</td>' % r["rack"])
                labels = ["Single (SGL)", "Double (DBL)", "Triple (TPL)"]
                for j, (val, aria) in enumerate(r["inp"]):
                    extra = ' data-pct="%s" data-dir="%s"' % (pdata, pdir) if j == 1 else ""
                    o.append('<td class="rg2-rate" role="cell" data-label="%s"%s><label class="rg2-money">'
                             '<input class="rg2-in num" type="text" inputmode="numeric" value="%s" aria-label="%s"></label></td>'
                             % (labels[j], extra, val, aria))
                o.append('<td class="rg2-fixed" role="cell" data-label="Extra adult (bed + meals)">%s</td>' % r["extra"])
                ch = r["child"]
                ch_html = '<span class="rg2-free">Free</span>' if ch.strip() == "Free" else ch
                o.append('<td class="rg2-fixed" role="cell" data-label="Child 6–11 (meals only)">%s</td>' % ch_html)
                o.append('<td class="rg2-basis" role="cell" data-label="Basis"><span class="rg2-chip">%s</span></td>' % r["basis"])
                o.append('</tr>')
            o.append('</tbody>')
        o.append('</table></div></section>')
    o.append('</div></div>')  # panels, seasons
    # ---- footer
    o.append('<footer class="rg2-foot"><p class="rg2-note">%s<span>'
             'Rates are before GST (5 %% up to ₹7,500 a night, 18 %% above). A date that falls in two seasons uses the later season; '
             'a date in no season uses BAR. Changes are saved with <b>Save rates</b> and logged in History.</span></p>'
             '<div class="rg2-foot__btns"><a class="rg2-btn rg2-btn--ghost" href="#">Cancel</a>'
             '<a class="rg2-btn rg2-btn--solid" href="#flow-done">%s Save rates</a></div></footer>'
             % (ICON("info"), ICON("check")))
    o.append('</section>')
    return "".join(o)


cards = find_cards(s)
print("cards:", len(cards))
out = []
last = 0
for (a, b) in cards:
    out.append(s[last:a])
    out.append(build(s[a:b]))
    last = b
out.append(s[last:])
open(PATH, "w", encoding="utf-8", newline="").write("".join(out))
print("done")
