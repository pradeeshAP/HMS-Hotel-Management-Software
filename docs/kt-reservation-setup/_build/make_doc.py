#!/usr/bin/env python3
"""KT document, step 3: builds docs/kt-reservation-setup/index.html from jobs.json + results.json.

Run after jobs.py and capture.mjs:   python docs/kt-reservation-setup/_build/make_doc.py
"""
import collections, html, json, pathlib, re, sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = pathlib.Path(__file__).resolve().parent
DOC = HERE.parent
D = json.load(open(HERE / "jobs.json", encoding="utf8"))
RES = json.load(open(HERE / "results.json", encoding="utf8"))
FIELDS, SCREENS = D["fields"], D["screens"]
TODAY = "8 December 2026"
e = lambda s: html.escape(str(s or ""), quote=True)

PURPOSE = {
    "RSS-02": "Who the hotel is: name, address, contact, times, house policies and tax identity.",
    "RSS-03": "The kinds of rooms the hotel sells, and how many guests each one takes.",
    "RSS-04": "Every physical room: number, floor, view, bed, lock and starting status.",
    "RSS-05": "Meal plans (EP, CP, MAP, AP): which meals are included and what they are worth.",
    "RSS-06": "GST slabs and how tax is worked out on room prices.",
    "RSS-07": "The price plans the hotel sells (BAR, member, packages) and their rules.",
    "RSS-08": "The price of each room type and plan on each date.",
    "RSS-09": "Peak and lean seasons and special dates such as festivals.",
    "RSS-10": "Stay rules: minimum / maximum stay, closed to arrival or departure, stop-sell.",
    "RSS-11": "How many rooms may be sold, overbooking limit and the waitlist.",
    "RSS-12": "Free-cancellation windows, cancellation charges and no-show charges.",
    "RSS-13": "How much advance is asked, by when, and what happens if it is not paid.",
    "RSS-14": "General booking rules: children, extra beds, holds, limits and allocation.",
    "RSS-15": "Where bookings come from: sources, market segments and channels.",
    "RSS-16": "Links our rooms and rates to the codes of each online travel agent.",
    "RSS-17": "Extras and packages sold with a stay, such as airport transfer or spa.",
    "RSS-18": "Guest lists: VIP levels, preferences, titles, countries and states.",
    "RSS-19": "Standard guest requests and the department that handles each one.",
    "RSS-20": "Reasons staff must pick for cancellations, discounts, upgrades and more.",
    "RSS-21": "Emails and letters sent to guests: quotes, confirmations, receipts.",
    "RSS-22": "The format of booking, enquiry, receipt and other document numbers.",
    "RSS-23": "How guests can pay: payment modes, card types and currencies.",
    "RSS-24": "Who uses the system and what each role may do.",
    "RSS-25": "Who approves discounts and rate changes, and up to what limit.",
    "RSS-26": "Optional automatic price changes by occupancy, with floor and ceiling.",
}

# ---------- modules ----------
MODS = [  # key, label, bg, fg
    ("rs", "Reservation", "#EAF1FB", "#2D5B98"),
    ("fd", "Front Desk", "#E7F4EC", "#2C7149"),
    ("fdo", "Front Desk printouts", "#E3F3F1", "#1E6A63"),
    ("sl", "Sales", "#E6F2F8", "#24678A"),
    ("rv", "Revenue Management", "#EFEBFA", "#5A47A3"),
    ("hk", "Housekeeping", "#FBEFE4", "#9A5520"),
    ("fb", "Restaurant & Kitchen", "#FAF4DC", "#7C6215"),
    ("fin", "Tax & Finance", "#EEF1F6", "#43546E"),
    ("setup", "Other setup screens", "#F5F0E4", "#76602F"),
    ("admin", "Admin & System", "#EEEFF6", "#4A4F75"),
    ("ops", "Other modules", "#F1F2F2", "#55606B"),
]
MOD = {k: (l, bg, fg) for k, l, bg, fg in MODS}


def mod_of(screen):
    p = screen.split("-")[0]
    if screen.startswith("fd-o"):
        return "fdo"
    if p in ("rs",):
        return "rs"
    if p == "fd":
        return "fd"
    if p == "sl":
        return "sl"
    if p == "rv":
        return "rv"
    if p == "hk":
        return "hk"
    if p in ("rt", "kt", "bq"):
        return "fb"
    if p in ("tx", "fn", "ac", "ms"):
        return "fin"
    if p in ("rss", "fds", "hks", "rvs", "txs", "acs", "fns", "rts", "kts", "ows", "das", "mss", "lns", "mts"):
        return "setup"
    if p in ("ad", "lg", "sy", "in", "cm", "da", "an", "ow"):
        return "admin"
    return "ops"


def code_of(screen):
    return SCREENS.get(screen, {}).get("code") or screen.upper()


def title_of(screen):
    return SCREENS.get(screen, {}).get("title") or screen


def chip(screen, link=True, extra=""):
    l, bg, fg = MOD[mod_of(screen)]
    return (f'<span class="chip{extra}" style="--bg:{bg};--fg:{fg}" title="{e(title_of(screen))} · {e(l)}">'
            f'<b>{e(code_of(screen))}</b> {e(title_of(screen))}</span>')


def screen_url(res_url, screen):
    u = res_url or ""
    if not u:
        return ""
    return "../.." + u + ("index.html" if u.endswith("/") else "")


def steps_text(steps):
    out = []
    for s in steps or []:
        t, l = s.get("t"), (s.get("l") or "").strip()
        if t == "tab" and l:
            out.append(f"tab <b>{e(l)}</b>")
        elif t == "popup" and l:
            out.append(f"pop-up <b>{e(l)}</b>")
        elif t == "expand" and l:
            out.append(f"open <b>{e(l[:50])}</b>")
        elif t == "panel" and l:
            out.append(f"panel <b>{e(l)}</b>")
        elif t == "record" and l:
            fk = re.search(r"FK\d+", l)
            out.append(f"booking <b>{fk.group(0)}</b>" if fk else f"record <b>{e(l)}</b>")
        elif t == "option":
            out.append("in the drop-down list")
    return " › ".join(out)


# ---------- group fields by setup screen ----------
by_screen = collections.OrderedDict()
for f in FIELDS:
    by_screen.setdefault(f["code"], []).append(f)
for code in by_screen:
    by_screen[code].sort(key=lambda f: f["id"])

total_links = sum(1 for f in FIELDS for t in f["targets"] if t["found"])
reached = {t["screen"] for f in FIELDS for t in f["targets"] if t["found"]}
shots = sum(1 for r in RES.values() if r.get("ok"))

# ---------- big picture sankey ----------
def sankey():
    flows = collections.Counter()
    for f in FIELDS:
        for t in f["targets"]:
            if t["found"]:
                flows[(f["code"], mod_of(t["screen"]))] += 1
    left = list(by_screen.keys())
    right = [k for k, *_ in MODS if any(m == k for (_, m) in flows)]
    lt = {c: sum(v for (a, _), v in flows.items() if a == c) for c in left}
    rt = {m: sum(v for (_, b), v in flows.items() if b == m) for m in right}
    W, top, gapL, gapR = 1000, 34, 7, 16
    tot = sum(lt.values())
    Hl = 760
    scale = (Hl - gapL * (len(left) - 1)) / tot
    minh = 8
    # left nodes
    y, L = top, {}
    for c in left:
        h = max(minh, lt[c] * scale)
        L[c] = [y, h, y]
        y += h + gapL
    H = y + 10
    scale_r = (H - top - 10 - gapR * (len(right) - 1)) / tot
    y, R = top, {}
    for m in right:
        h = rt[m] * scale_r
        R[m] = [y, h, y]
        y += h + gapR
    x1, x2 = 330, 700
    paths, nodes = [], []
    for c in left:
        for m in right:
            v = flows.get((c, m), 0)
            if not v:
                continue
            hl = v * L[c][1] / lt[c]
            hr = v * scale_r
            ya, yb = L[c][2], R[m][2]
            L[c][2] += hl
            R[m][2] += hr
            l, bg, fg = MOD[m]
            mx = (x1 + x2) / 2
            d = (f"M{x1},{ya:.1f} C{mx},{ya:.1f} {mx},{yb:.1f} {x2},{yb:.1f} L{x2},{yb + hr:.1f} "
                 f"C{mx},{yb + hr:.1f} {mx},{ya + hl:.1f} {x1},{ya + hl:.1f} Z")
            paths.append(f'<path class="sk-f sk-{c.lower()}" d="{d}" fill="{fg}"><title>{c} → {e(l)}: {v} links</title></path>')
    for c in left:
        y0, h, _ = L[c]
        nm = title_of(by_screen[c][0]["src_screen"])
        nodes.append(f'<g class="sk-n" data-c="{c.lower()}"><rect x="{x1 - 8}" y="{y0:.1f}" width="8" height="{h:.1f}" rx="2" fill="#1F3D33"/>'
                     f'<text x="{x1 - 16}" y="{y0 + h / 2 + 4:.1f}" text-anchor="end"><tspan class="sk-code">{c}</tspan> {e(nm)} <tspan class="sk-num">{lt[c]}</tspan></text></g>')
    for m in right:
        y0, h, _ = R[m]
        l, bg, fg = MOD[m]
        nodes.append(f'<rect x="{x2}" y="{y0:.1f}" width="10" height="{h:.1f}" rx="2" fill="{fg}"/>'
                     f'<text x="{x2 + 20}" y="{y0 + h / 2 - 3:.1f}" class="sk-mod" fill="{fg}">{e(l)}</text>'
                     f'<text x="{x2 + 20}" y="{y0 + h / 2 + 14:.1f}" class="sk-sub">{rt[m]} links</text>')
    head = (f'<text x="{x1 - 16}" y="18" text-anchor="end" class="sk-h">Setup screen · links</text>'
            f'<text x="{x2 + 20}" y="18" class="sk-h">Where the data is used</text>')
    return (f'<svg class="sankey" viewBox="0 0 {W} {H:.0f}" role="img" aria-label="Reservation Setup screens and the modules that use their data">'
            + head + "".join(paths) + "".join(nodes) + "</svg>")


# ---------- per chapter flow map ----------
def flowmap(code, fields):
    tg = collections.OrderedDict()
    for i, f in enumerate(fields):
        for t in f["targets"]:
            if t["found"]:
                tg.setdefault(t["screen"], []).append(i)
    if not tg:
        return ""
    order = sorted(tg, key=lambda s: ([k for k, *_ in MODS].index(mod_of(s)), sum(tg[s]) / len(tg[s])))
    rowF, rowT = 24, 24
    nF, nT = len(fields), len(order)
    H = max(nF * rowF, nT * rowT) + 40
    offF = (H - 20 - nF * rowF) / 2 + 20
    offT = (H - 20 - nT * rowT) / 2 + 20
    yF = [offF + i * rowF + rowF / 2 for i in range(nF)]
    yT = {s: offT + j * rowT + rowT / 2 for j, s in enumerate(order)}
    xa, xb = 330, 640
    out = [f'<svg class="fmap" viewBox="0 0 1000 {H:.0f}" role="img" aria-label="Flow map of {code}">',
           f'<text x="{xa - 14}" y="12" text-anchor="end" class="fm-h">Setting entered in {code}</text>',
           f'<text x="{xb + 14}" y="12" class="fm-h">Screen that shows it</text>']
    for s in order:
        l, bg, fg = MOD[mod_of(s)]
        y = yT[s]
        out.append(f'<g class="fm-t"><rect x="{xb + 6}" y="{y - 9:.1f}" width="340" height="18" rx="9" fill="{bg}"/>'
                   f'<circle cx="{xb}" cy="{y:.1f}" r="3.5" fill="{fg}"/>'
                   f'<text x="{xb + 16}" y="{y + 4:.1f}" fill="{fg}"><tspan font-weight="700">{e(code_of(s))}</tspan> {e(title_of(s)[:38])}</text></g>')
    for i, f in enumerate(fields):
        y = yF[i]
        g = [f'<g class="fm-f"><a href="#{f["id"]}">']
        for t in f["targets"]:
            if not t["found"]:
                continue
            l, bg, fg = MOD[mod_of(t["screen"])]
            y2 = yT[t["screen"]]
            mx = (xa + xb) / 2
            g.append(f'<path d="M{xa},{y:.1f} C{mx},{y:.1f} {mx},{y2:.1f} {xb},{y2:.1f}" stroke="{fg}"/>')
        n = sum(1 for t in f["targets"] if t["found"])
        g.append(f'<circle cx="{xa}" cy="{y:.1f}" r="4" fill="#1F3D33"/>'
                 f'<text x="{xa - 12}" y="{y + 4:.1f}" text-anchor="end">{e(f["field"][:44])} <tspan class="fm-n">{n}</tspan></text></a></g>')
        out.append("".join(g))
    out.append("</svg>")
    return "".join(out)


# ---------- field card ----------
def figure(job_id, cls, cap_html, link=""):
    r = RES.get(job_id) or {}
    if not r.get("ok"):
        return ""
    img = f'<img loading="lazy" src="{e(r["img"])}" width="{r["w"]}" height="{r["h"]}" alt="">'
    if link:
        img = f'<button class="zoom" type="button" title="Click to see it full size">{img}</button>'
    return f'<figure class="{cls}">{img}<figcaption>{cap_html}</figcaption></figure>'


def field_card(n, f):
    src = RES.get(f["id"] + "--src") or {}
    found = [t for t in f["targets"] if t["found"]]
    gaps = [t for t in f["targets"] if not t["found"]]
    where_src = steps_text(src.get("steps"))
    src_screen = f["src_screen"]
    groups = collections.OrderedDict()
    for t in sorted(found, key=lambda t: [k for k, *_ in MODS].index(mod_of(t["screen"]))):
        groups.setdefault(mod_of(t["screen"]), []).append(t)
    travel = "".join(
        f'<div class="tr-g"><span class="tr-m" style="--fg:{MOD[m][2]}">{e(MOD[m][0])}</span>'
        + "".join(chip(t["screen"]) for t in ts) + "</div>" for m, ts in groups.items())
    h = [f'<article class="field" id="{f["id"]}">',
         f'<header class="field__head"><span class="field__no">{n}</span><h3>{e(f["field"])}</h3>'
         f'<span class="field__count">{"shows on " + str(len(found)) + (" screen" if len(found) == 1 else " screens") if found else "setting only"}</span></header>',
         '<div class="travel">',
         f'<div class="travel__src"><span class="lbl">Enter it in</span>{chip(src_screen)}'
         + (f'<small>{where_src}</small>' if where_src else "") + "</div>",
         '<div class="travel__arrow" aria-hidden="true"><svg viewBox="0 0 40 12"><path d="M0 6h34m-6-5 6 5-6 5" fill="none" stroke="currentColor" stroke-width="1.6"/></svg></div>',
         f'<div class="travel__to"><span class="lbl">It shows up on</span>{travel or "<em class=muted>No other screen – used inside this setup only.</em>"}</div>',
         "</div>"]
    shots = []
    s = figure(f["id"] + "--src", "shot shot--src",
               f'<span class="cap-k">Where you enter it</span> {chip(src_screen)}'
               + (f' <span class="cap-w">{where_src}</span>' if where_src else ""), link=True)
    tshots = []
    for t in found:
        r = RES.get(t["job"]) or {}
        if not r.get("ok"):
            continue
        bits = []
        st = steps_text(r.get("steps"))
        if st:
            bits.append("Open " + st)
        if r.get("where"):
            bits.append("Section <b>" + e(r["where"]) + "</b>")
        if r.get("text"):
            bits.append("Shows <q>" + e(r["text"][:70]) + "</q>")
        url = screen_url(r.get("url"), t["screen"])
        cap = (f'<span class="cap-top">{chip(t["screen"])}'
               + (f'<a class="cap-open" href="{e(url)}" target="_blank">Open screen ↗</a>' if url else "") + "</span>"
               + (f'<span class="cap-w">{" · ".join(bits)}</span>' if bits else ""))
        tshots.append(figure(t["job"], "shot", cap, link=True))
    if s or tshots:
        h.append('<div class="shots__to">' + s + "".join(tshots) + "</div>")
    if gaps:
        h.append('<p class="gap">Planned but not shown yet on: ' + ", ".join(
            f'<b>{e(t["code"])}</b> {e(t["title"])}' for t in gaps) + ".</p>")
    h.append("</article>")
    return "".join(h)


# ---------- reverse index ----------
def reverse_index():
    rev = collections.defaultdict(list)
    for f in FIELDS:
        for t in f["targets"]:
            if t["found"]:
                rev[t["screen"]].append(f)
    rows = []
    for m, l, bg, fg in MODS:
        ss = sorted([s for s in rev if mod_of(s) == m], key=lambda s: code_of(s))
        if not ss:
            continue
        rows.append(f'<tr class="rv-mod"><th colspan="3" style="--fg:{fg};--bg:{bg}">{e(l)} <small>{len(ss)} screens</small></th></tr>')
        for s in ss:
            fs = rev[s]
            by = collections.OrderedDict()
            for f in fs:
                by.setdefault(f["code"], []).append(f)
            feeds = " ".join(f'<span class="rv-f"><b>{c}</b> ' + ", ".join(
                f'<a href="#{f["id"]}">{e(f["field"])}</a>' for f in lst) + "</span>" for c, lst in by.items())
            rows.append(f'<tr><td class="nowrap">{chip(s)}</td><td class="num">{len(fs)}</td><td>{feeds}</td></tr>')
    return ('<table class="rev"><thead><tr><th>Screen that shows setup data</th><th class="num">Settings</th>'
            '<th>Which Reservation Setup settings it shows</th></tr></thead><tbody>' + "".join(rows) + "</tbody></table>")


# ---------- page ----------
chapters, toc, glance = [], [], []
for ci, (code, fields) in enumerate(by_screen.items(), start=1):
    src_screen = fields[0]["src_screen"]
    title = title_of(src_screen)
    links = sum(1 for f in fields for t in f["targets"] if t["found"])
    scr = {t["screen"] for f in fields for t in f["targets"] if t["found"]}
    mods = collections.Counter(mod_of(s) for f in fields for t in f["targets"] if t["found"] for s in [t["screen"]])
    top = " ".join(f'<span class="mtag" style="--bg:{MOD[m][1]};--fg:{MOD[m][2]}">{e(MOD[m][0])}</span>' for m, _ in mods.most_common(3))
    anchor = code.lower()
    toc.append(f'<li><a href="#{anchor}"><b>{code}</b> {e(title)}<span>{len(fields)}</span></a></li>')
    glance.append(f'<tr><td class="nowrap"><a href="#{anchor}"><b class="code">{code}</b></a></td><td><a href="#{anchor}">{e(title)}</a><small>{e(PURPOSE.get(code, ""))}</small></td>'
                  f'<td class="num">{len(fields)}</td><td class="num">{len(scr)}</td><td>{top}</td></tr>')
    url = "../../setup/" + src_screen + "/index.html"
    cards = "".join(field_card(f"{ci}.{i}", f) for i, f in enumerate(fields, start=1))
    chapters.append(
        f'<section class="chapter" id="{anchor}">'
        f'<header class="ch-head"><div class="ch-k">Chapter {ci}</div><h2><span class="code">{code}</span> {e(title)}</h2>'
        f'<p>{e(PURPOSE.get(code, ""))}</p>'
        f'<div class="ch-stats"><span><b>{len(fields)}</b> settings</span><span><b>{len(scr)}</b> screens use them</span>'
        f'<span><b>{links}</b> links</span><a href="{e(url)}" target="_blank">Open {code} ↗</a></div></header>'
        f'<div class="card fm-card"><h4>Flow map <small>Hover a setting to see where it goes · click it to jump to its pictures</small></h4>{flowmap(code, fields)}</div>'
        f'{cards}</section>')

gaps_all = [(f, t) for f in FIELDS for t in f["targets"] if not t["found"]]
missed = [(f, t) for f in FIELDS for t in f["targets"] if t["found"] and not (RES.get(t["job"]) or {}).get("ok")]
gap_rows = "".join(f'<tr><td class="nowrap"><b>{f["code"]}</b></td><td><a href="#{f["id"]}">{e(f["field"])}</a></td><td class="nowrap"><b>{e(t["code"])}</b> {e(t["title"])}</td><td>Planned link – the value is not on this screen yet</td></tr>' for f, t in gaps_all)
gap_rows += "".join(f'<tr><td class="nowrap"><b>{f["code"]}</b></td><td><a href="#{f["id"]}">{e(f["field"])}</a></td><td class="nowrap"><b>{e(t["code"])}</b> {e(t["title"])}</td><td>Shown on the screen, but deep inside a record or list – no picture taken</td></tr>' for f, t in missed)

CSS = (HERE / "kt.css").read_text(encoding="utf8")
page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Reservation Setup – where each setting shows up · Aviv PMS</title>
<meta name="claude:search" content="A knowledge-transfer guide for the Reservation Setup screens of a hotel property management system. For each setup setting it shows where it is entered and every screen that displays it, with cropped screenshots where the value is ringed in red. Includes a flow diagram per screen, a big-picture flow chart and a reverse look-up table.">
<style>{CSS}</style></head>
<body>
<aside class="toc"><div class="toc__brand"><span>Aviv PMS</span><b>Reservation Setup</b><small>Data-flow guide</small></div>
<ol class="toc__intro"><li><a href="#how">How to read this guide</a></li><li><a href="#picture">The big picture</a></li><li><a href="#glance">Setup screens at a glance</a></li></ol>
<ol class="toc__ch">{''.join(toc)}</ol>
<ol class="toc__intro"><li><a href="#reverse">Look-up: screen → settings</a></li><li><a href="#gaps">Open points</a></li></ol></aside>
<main>
<header class="hero">
 <div class="hero__k">Knowledge transfer · Aviv PMS · The Aviv Kochi</div>
 <h1>Reservation Setup — where each setting shows up</h1>
 <p>Every value typed in a Reservation Setup screen (RSS) is saved once and then used by many other screens. This guide shows, for each setting, <b>where you enter it</b> and <b>every screen that shows it</b> – with the exact spot ringed in red.</p>
 <div class="stats"><div><b>{len(by_screen)}</b><span>setup screens</span></div><div><b>{len(FIELDS)}</b><span>settings traced</span></div><div><b>{len(reached)}</b><span>screens that use them</span></div><div><b>{total_links}</b><span>setting → screen links</span></div><div><b>{shots}</b><span>marked screenshots</span></div></div>
 <div class="hero__d">Prepared {TODAY} · screen codes as in the Screen Inventory</div>
</header>

<section id="how" class="block">
 <h2>How to read this guide</h2>
 <div class="steps">
  <div class="step"><span class="step__n">1</span><h4>You enter it once</h4><p>In a Reservation Setup screen, e.g. <b>RSS-02 Hotel Details</b>.</p></div>
  <div class="step__ar" aria-hidden="true"></div>
  <div class="step"><span class="step__n">2</span><h4>The system keeps it</h4><p>It becomes the hotel's master value. Nobody types it again.</p></div>
  <div class="step__ar" aria-hidden="true"></div>
  <div class="step"><span class="step__n">3</span><h4>It shows up everywhere</h4><p>Bookings, letters, bills, reports and other modules read it.</p></div>
  <div class="step__ar" aria-hidden="true"></div>
  <div class="step"><span class="step__n">4</span><h4>Change it once</h4><p>Edit the setup value and every screen below follows.</p></div>
 </div>
 <div class="legend">
  <div class="legend__i"><span class="ring"></span><p><b>Red ring</b> = the exact place where the setting appears.</p></div>
  <div class="legend__i"><span class="chip" style="--bg:#EAF1FB;--fg:#2D5B98"><b>RS-11</b> Confirmation</span><p><b>Screen chip</b> = screen code + name. The colour tells the module.</p></div>
  <div class="legend__i"><p class="legend__how"><b>Each setting card</b> has: what it is → where you enter it → the list of screens → one picture per screen. Click a picture to see it full size.</p></div>
 </div>
 <div class="mods">{''.join(f'<span class="mtag" style="--bg:{bg};--fg:{fg}">{e(l)}</span>' for k, l, bg, fg in MODS)}</div>
</section>

<section id="picture" class="block">
 <h2>The big picture</h2>
 <p class="lead">Left: each Reservation Setup screen and how many links leave it. Right: the modules that use the data. A thicker band means more settings travel that way.</p>
 <div class="card">{sankey()}</div>
</section>

<section id="glance" class="block">
 <h2>Setup screens at a glance</h2>
 <p class="lead">Start with <b>RSS-01 Setup Home</b> – the checklist that leads through these screens in order. Then:</p>
 <table class="glance"><thead><tr><th>Code</th><th>Screen · what you set here</th><th class="num">Settings</th><th class="num">Screens</th><th>Mostly used by</th></tr></thead><tbody>{''.join(glance)}</tbody></table>
</section>

{''.join(chapters)}

<section id="reverse" class="block chapter">
 <header class="ch-head"><div class="ch-k">Look-up</div><h2>From a screen back to its setting</h2>
 <p>Seeing a value on a screen and wondering where it comes from? Find the screen here – it lists the Reservation Setup settings behind it.</p></header>
 {reverse_index()}
</section>

<section id="gaps" class="block chapter">
 <header class="ch-head"><div class="ch-k">Open points</div><h2>Links still to complete</h2>
 <p>For the senior team: places where a setting is meant to appear but the screen does not show it yet, or where no picture could be taken automatically.</p></header>
 <table class="rev"><thead><tr><th>Setup</th><th>Setting</th><th>Screen</th><th>Status</th></tr></thead><tbody>{gap_rows}</tbody></table>
</section>
<footer class="foot">Aviv PMS · Reservation Setup data-flow guide · {TODAY} · generated from <code>docs/flow-audit/rules-rss.txt</code> by <code>docs/kt-reservation-setup/_build/</code></footer>
</main>
<script>{{const h=location.hostname;if(!(location.protocol==='file:'||/^(localhost|127[.]0[.]0[.]1)$/.test(h)))document.querySelectorAll('.cap-open,.ch-stats a').forEach(a=>a.remove())}}</script></body></html>"""
LIGHTBOX = """<div id="lb" class="lb" hidden><img alt=""><p>Click anywhere or press Esc to close</p></div>
<script>{const lb=document.getElementById('lb'),im=lb.querySelector('img');
document.addEventListener('click',ev=>{const b=ev.target.closest('.zoom');if(b){im.src=b.querySelector('img').src;lb.hidden=false;return}if(!lb.hidden&&ev.target.closest('#lb'))lb.hidden=true});
document.addEventListener('keydown',ev=>{if(ev.key==='Escape')lb.hidden=true})}</script>"""
page = page.replace("</main>", "</main>" + LIGHTBOX, 1)
(DOC / "index.html").write_text(page, encoding="utf8")
# one self-contained file to share: pictures and fonts built in
import base64
def b64(p, mime):
    return f"data:{mime};base64," + base64.b64encode((DOC / p).read_bytes()).decode()
single = re.sub(r'src="(img/[^"]+\.jpg)"', lambda mm: f'src="{b64(mm.group(1), "image/jpeg")}"', page)
single = re.sub(r'url\("(fonts/[^"]+\.woff2)"\)', lambda mm: f'url("{b64(mm.group(1), "font/woff2")}")', single)
single = single.replace('loading="lazy" ', 'loading="lazy" decoding="async" ')
single = re.sub(r'<a class="cap-open"[^>]*>.*?</a>', '', single)
single = re.sub(r'(<div class="ch-stats">.*?)<a href="[^"]*" target="_blank">Open [^<]*</a>', lambda mm: mm.group(1), single)
SHARE = DOC / "Reservation-Setup-Data-Flow-Guide.html"
SHARE.write_text(single, encoding="utf8")
print("share file", SHARE, f"{SHARE.stat().st_size // 1048576} MB")
print("written", DOC / "index.html", f"{len(page) // 1024} KB;", shots, "pictures;", len(gaps_all), "planned gaps;", len(missed), "without picture")
