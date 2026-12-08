"""SL-01 Corporate & Agents redesign (2026-12-01).
Rewrites the markup of sales/sl-01-corporate-and-agents/index.html: new account hero, grouped detail cards,
KPI strip + avatars on the list. Run once on the original file (a backup is kept next to this script)."""
import re, sys
from decimal import Decimal

PATH = sys.argv[1]
s = open(PATH, encoding="utf-8").read()
MID = "·"
SPR = "/assets/icons/sprite.svg#"


def ic(name, size=16, cls="icon"):
    return (f'<svg class="{cls}" width="{size}" height="{size}" viewBox="0 0 24 24" aria-hidden="true" '
            f'focusable="false"><use href="{SPR}{name}"/></svg>')


SKIP = {"pvt", "ltd", "llp", "limited", "private", "&amp;", "&", "and", "the", "of", "co", "co."}


def initials(name):
    words = [w for w in re.split(r"\s+", re.sub(r"<.*?>", "", name).strip()) if w and w.lower() not in SKIP]
    if not words:
        return "AC"
    if len(words) == 1:
        return words[0][:2].upper()
    return (words[0][0] + words[1][0]).upper()


def indian(n):
    n = Decimal(n)
    whole, _, frac = f"{n:.2f}".partition(".")
    if len(whole) > 3:
        head, tail = whole[:-3], whole[-3:]
        parts = []
        while len(head) > 2:
            parts.insert(0, head[-2:])
            head = head[:-2]
        if head:
            parts.insert(0, head)
        whole = ",".join(parts) + "," + tail
    return "₹" + whole + ("" if frac == "00" else "." + frac)


def num(txt):
    m = re.search(r"([\d,]+(?:\.\d+)?)", txt or "")
    return Decimal(m.group(1).replace(",", "")) if m else Decimal(0)


# ───────── detail views ─────────
SLUG = {"Profile": "profile", "Tax & compliance": "tax", "Contact & address": "contact", "Commercial terms": "terms"}
GROUPS = [
    ("Profile", "building-2", ["Account", "Type", "Status", "Company code", "Agent code", "Airline code",
                               "Ministry / department", "Office level", "Customer since", "Industry",
                               "Association"]),
    ("Tax & compliance", "shield-check", ["GST number", "GST", "Tax registration", "PAN", "State code", "CIN",
                                          "DDO code", "IATA / TIDS number", "Ministry of Tourism approval"]),
    ("Contact & address", "map-pin", ["Contact email", "Address"]),
    ("Commercial terms", "briefcase", None),  # everything else
]
WIDE = {"Address", "Booking reference", "Booking needs", "Entitlement", "Billing", "Payment", "Contract",
        "Ministry of Tourism approval", "Account"}

TAB_ICONS = ["id-card", "users", "percent", "credit-card", "bar-chart", "history"]


def is_wide(lab, dd):
    plain = re.sub(r"\s+", " ", re.sub(r"<.*?>", "", dd)).strip()
    return lab in WIDE or len(plain) > 34 or (len(plain) > 16 and " " not in plain)


def field(dt, dd, wide=False):
    w = " sl-f--wide" if (wide or is_wide(dt, dd)) else ""
    return f'<div class="sl-f{w}"><dt>{dt}</dt><dd>{dd}</dd></div>'


PAIR = re.compile(r"<dt>(.*?)</dt>\s*<dd>(.*?)</dd>", re.S)


def wrap_kv(m):
    open_tag, body, close = m.group(1), m.group(2), m.group(3)
    if 'class="sl-f' in body:
        return m.group(0)
    body = PAIR.sub(lambda p: field(p.group(1), p.group(2)), body)
    open_tag = open_tag.replace('class="s-kv', 'class="sl-fields', 1)
    return open_tag + body + close


def plain_text(html):
    return re.sub(r"\s+", " ", re.sub(r"<.*?>", "", html)).strip()


def tile(icon, label, value_html, sub, tone=""):
    return (f'<article class="sl-tile{tone}"><span class="sl-tile__ic">{ic(icon, 18)}</span>'
            f'<span class="sl-tile__l">{label}</span>'
            f'<div class="sl-tile__v">{value_html}</div>'
            f'<small>{sub}</small></article>')


LISTS = [
    ("Profile", "building-2", ["Account", "Type", "Status", "Industry", "Association", "Ministry / department",
                               "Office level", "Airline code", "Agent code"]),
    ("Tax & compliance", "shield-check", ["GST number", "GST", "Tax registration", "PAN", "State code", "CIN",
                                          "DDO code", "IATA / TIDS number", "Ministry of Tourism approval"]),
    ("Contact & address", "map-pin", ["Contact email", "Address"]),
    ("Other terms", "briefcase", None),
]
USED = {"Company code", "Customer since", "Sales person", "Key account manager", "Rate group", "Default rate plan",
        "Business source", "Market segment", "Commission (%)", "TDS on commission"}


def details_panel(seg):
    d = {a: b for a, b in PAIR.findall(seg)}
    pairs = PAIR.findall(seg)
    acid = plain_text(d.get("Account", "")).split(" · ")[0]
    tiles = []
    if "Company code" in d:
        code = plain_text(re.sub(r"<small>.*?</small>", "", d["Company code"]))
        sub = "Made from the name"
        if "Agent code" in d:
            sub = f"Agent code {plain_text(d['Agent code'])}"
        tiles.append(tile("hash", "Company code", f'<span class="sl-code">{code}</span>', sub, " sl-tile--gold"))
    if "Customer since" in d:
        tiles.append(tile("calendar", "Customer since", plain_text(d["Customer since"]), f"Account {acid}"))
    if "Sales person" in d:
        nm = plain_text(d["Sales person"])
        sub = f"Key account manager {plain_text(d['Key account manager'])}" if "Key account manager" in d else "Sales person"
        tiles.append(tile("user-check", "Sales person",
                          f'<span class="sl-av sl-av--sm" aria-hidden="true">{initials(nm)}</span>{nm}', sub))
    if "Rate group" in d:
        sub = f"Default plan {plain_text(d['Default rate plan'])}" if "Default rate plan" in d else "Rate group"
        tiles.append(tile("tag", "Rate group", plain_text(d["Rate group"]), sub))
    if "Business source" in d:
        sub = f"Segment {plain_text(d['Market segment'])}" if "Market segment" in d else "Business source"
        tiles.append(tile("layers", "Business source", plain_text(d["Business source"]), sub))
    if "Commission (%)" in d:
        cm = plain_text(d["Commission (%)"])
        sub = f"TDS {plain_text(d['TDS on commission'])}" if "TDS on commission" in d else "No commission paid"
        tiles.append(tile("percent", "Commission", cm, sub))
    TAX = ["GST number", "GST", "PAN", "State code", "CIN", "DDO code", "IATA / TIDS number",
           "Ministry of Tourism approval"]
    CRED_ICON = {"GST number": "receipt", "GST": "receipt", "PAN": "id-card", "State code": "flag", "CIN": "building-2",
                 "DDO code": "hash", "IATA / TIDS number": "plane", "Ministry of Tourism approval": "shield-check"}
    creds = [(a, b) for a, b in pairs if a in TAX]
    creds.sort(key=lambda it: TAX.index(it[0]))
    badge = ""
    if "Tax registration" in d:
        badge = (f'<span class="sl-badge">{ic("check-circle", 14)}{plain_text(d["Tax registration"])}</span>')
    blocks = []
    if creds:
        cells = "".join(
            f'<div class="sl-cred"><span class="sl-cred__ic">{ic(CRED_ICON[a], 17)}</span>'
            f'<div><span class="sl-cred__l">{a}</span><b class="sl-cred__v">{plain_text(b)}</b></div></div>'
            for a, b in creds)
        blocks.append(
            f'<section class="sl-tax" aria-label="Tax and compliance"><header class="sl-blk__h">'
            f'<span class="sl-card__ic">{ic("shield-check", 16)}</span><h3>Tax &amp; compliance</h3>{badge}</header>'
            f'<div class="sl-creds">{cells}</div></section>')
    contact = [(a, b) for a, b in pairs if a in ("Contact email", "Address")]
    if contact:
        icons = {"Contact email": "mail", "Address": "map-pin"}
        rows = "".join(
            f'<div class="sl-ct"><span class="sl-ct__ic">{ic(icons[a], 17)}</span>'
            f'<div><span class="sl-ct__l">{a}</span><b class="sl-ct__v">{plain_text(b)}</b></div></div>'
            for a, b in contact)
        blocks.append(
            f'<section class="sl-contact" aria-label="Contact and address"><header class="sl-blk__h">'
            f'<span class="sl-card__ic">{ic("map-pin", 16)}</span><h3>Contact &amp; address</h3></header>{rows}</section>')
    shown = set(TAX) | {"Contact email", "Address", "Tax registration"} | USED
    facts = [(a, b) for a, b in pairs if a not in shown]
    fact_html = "".join(f'<div class="sl-fact"><span>{a}</span><b>{b}</b></div>' for a, b in facts)
    return ('<section class="stabs__panel" data-code="SL-01-1" aria-label="Details">'
            '<div class="sl-bento">' + "".join(tiles) + '</div>'
            '<div class="sl-mosaic">' + "".join(blocks) + '</div>'
            + (f'<div class="sl-facts" aria-label="Account profile">{fact_html}</div>' if fact_html else "")
            + "</section>\n                    ")


def hero(v):
    """the left profile rail (replaces the old hero band); returns (rail html, old hero block to remove)"""
    bk = re.search(r'<div class="bk-bar">.*?</div>\s*<section class="card hero2".*?</section>', v, re.S)
    if not bk:
        raise SystemExit("hero not found")
    blk = bk.group(0)
    name = re.search(r'<h2 class="hero2__t">(.*?)</h2>', blk, re.S).group(1)
    sub = re.search(r'<p class="hero2__s">(.*?)</p>', blk, re.S).group(1)
    pill = re.search(r'(<span class="pill[^"]*">.*?</span>)', blk, re.S).group(1)
    kpis = re.findall(r"<div>\s*<b[^>]*>(.*?)</b><span>(.*?)</span>\s*</div>", blk, re.S)
    cta = re.search(r'<a class="btn btn--primary" href="([^"]+)" data-leads-to="([^"]+)">(.*?)</a>', blk, re.S)
    cp = re.search(r'data-code="SL-01-4".*?data-code="SL-01-5"', v, re.S).group(0)
    cr = {a: b for a, b in PAIR.findall(cp)}
    pct = re.search(r'<span style="width:(\d+)%">', cp)
    pct = pct.group(1) if pct else "0"
    chip_list = [c.strip() for c in sub.split(MID)]
    chips = "".join(f'<span class="sr__chip">{c}</span>' for c in chip_list[1:3])
    typ = chip_list[0]
    # first contact of the account
    ct = re.search(r'data-code="SL-01-2".*?data-code="SL-01-3"', v, re.S).group(0)
    row = re.search(r"<tbody>\s*<tr>(.*?)</tr>", ct, re.S).group(1)
    cell = {k: re.sub(r"<.*?>", "", x).strip() for k, x in re.findall(r'data-label="([^"]+)"[^>]*>(.*?)</td>', row, re.S)}
    who = (f'<div class="sr__who"><span class="sl-av sl-av--md" aria-hidden="true">{initials(cell["Name"])}</span>'
           f'<div><b>{cell["Name"]}</b><span>{cell["Role"]}</span></div>'
           f'<ul><li>{ic("phone", 14)}<span>{cell["Mobile"]}</span></li>'
           f'<li>{ic("mail", 14)}<span>{cell["Email"]}</span></li></ul></div>')
    stats = "".join(f'<div class="sr__s"><b>{val}</b><span>{lab}</span></div>' for val, lab in kpis)
    rows = "".join(f'<div><dt>{lab}</dt><dd>{cr.get(key, "")}</dd></div>' for lab, key in
                   (("Credit limit", "Credit limit"), ("Outstanding", "Outstanding"), ("Available", "Available"),
                    ("Payment terms", "Payment terms")))
    rail = (
        f'<aside class="sr" data-code="SL-01-hero">\n'
        f'                <div class="sr__top">\n'
        f'                  <a class="sr__back" href="#list">{ic("arrow-left", 14)}All accounts</a>\n'
        f'                  <span class="sr__av" aria-hidden="true">{initials(name)}</span>\n'
        f'                  <h2 class="sr__name">{name}</h2>\n'
        f'                  <p class="sr__meta">{pill}<span class="sr__chip">{typ}</span>{chips}</p>\n'
        f'                </div>\n'
        f'                <div class="sr__body">\n'
        f'                  <div class="sr__credit">\n'
        f'                    <div class="sr__ring" style="--p:{pct}" role="img" aria-label="{pct} percent of credit used"><div><b>{pct}%</b><span>used</span></div></div>\n'
        f'                    <dl class="sr__cr">{rows}</dl>\n'
        f'                  </div>\n'
        f'                  <div class="sr__stats">{stats}</div>\n'
        f'                  <a class="sr__cta" href="{cta.group(1)}" data-leads-to="{cta.group(2)}">{ic("plus", 16)}{cta.group(3)}</a>\n'
        f'                  {who}\n'
        f'                </div>\n'
        f'              </aside>')
    return rail, blk


DET = {}


def collect(head, v):
    acid = re.search(r"v-(AC-\d+)", head).group(1)
    pr = {a: b for a, b in PAIR.findall(re.search(r'data-code="SL-01-1".*?data-code="SL-01-2"', v, re.S).group(0))}
    cp = {a: b for a, b in PAIR.findall(re.search(r'data-code="SL-01-4".*?data-code="SL-01-5"', v, re.S).group(0))}
    h = re.search(r'<section class="card hero2".*?</section>', v, re.S).group(0)
    DET[acid] = dict(
        name=re.search(r'<h2 class="hero2__t">(.*?)</h2>', h, re.S).group(1),
        code=re.search(r"<b>(.*?)</b>", re.search(r'<p class="hero2__s">(.*?)</p>', h, re.S).group(1)).group(1),
        type=pr.get("Type", ""), gst=pr.get("GST number", pr.get("GST", "")),
        limit=cp.get("Credit limit", ""), out=cp.get("Outstanding", ""),
        bookings=re.search(r"<b[^>]*>(.*?)</b>", h.split('class="stat3"')[1]).group(1),
        rate=pr.get("Rate group", ""), sales=pr.get("Sales person", ""),
        pill=re.search(r'(<span class="pill[^"]*">.*?</span>)', h, re.S).group(1))


def do_variant(m):
    head, v = m.group(1), m.group(2)
    collect(head, v)
    new_hero, old = hero(v)
    v = v.replace(old, '', 1)
    # tab wrapper (with the profile rail beside it) + icons
    v = re.sub(r'<div style="margin-top:12px">(\s*)<div class="stabs">',
               lambda m: '<div class="sl-body">' + new_hero + m.group(1) + '<div class="stabs sl-tabs">', v, 1)
    tabs = re.search(r'<div class="stabs__list" role="tablist">(.*?)</div>', v, re.S)
    if tabs:
        labs = re.findall(r'<label for="([^"]+)">(.*?)</label>', tabs.group(1), re.S)
        new = "".join(f'\n                    <label for="{f}">{ic(TAB_ICONS[i], 16)}<span>{t}</span></label>'
                      for i, (f, t) in enumerate(labs))
        v = v.replace(tabs.group(1), new + "\n                  ", 1)
    # details panel
    a = v.index('<section class="stabs__panel" data-code="SL-01-1"')
    b = v.index('<section class="stabs__panel" data-code="SL-01-2"')
    v = v[:a] + details_panel(v[a:b]) + v[b:]
    # remaining key / value lists become field tiles
    v = re.sub(r'(<dl class="s-kv[^"]*">)(.*?)(</dl>)', wrap_kv, v, flags=re.S)
    # credit tab: titled cards
    a = v.index('<section class="stabs__panel" data-code="SL-01-4"')
    b = v.index('<section class="stabs__panel" data-code="SL-01-5"')
    seg = v[a:b]
    titles = iter([("Credit position", "wallet"), ("Billing", "receipt")])

    def card_t(mm):
        t, i = next(titles)
        return (f'<section class="card sl-card"><h3 class="sl-card__t"><span class="sl-card__ic">{ic(i, 16)}</span>{t}</h3>'
                f'{mm.group(1)}')
    seg = re.sub(r'<section class="card">(\s*<dl class="sl-fields)', card_t, seg, 2)
    seg = seg.replace('<section class="card" style="margin-top:12px" data-code="SL-01-4-more">\n                        <h3 class="s-card-title" style="margin-bottom:10px">Billing rules</h3>',
                      f'<section class="card sl-card sl-card--rules" data-code="SL-01-4-more">\n                        <h3 class="sl-card__t"><span class="sl-card__ic">{ic("sliders", 16)}</span>Billing rules</h3>')
    v = v[:a] + seg + v[b:]
    # contacts become people cards, production stays a table card
    a = v.index('<section class="stabs__panel" data-code="SL-01-2"')
    b = v.index('<section class="stabs__panel" data-code="SL-01-3"')
    seg = v[a:b]
    people = []
    for row in re.findall(r"<tr>(.*?)</tr>", seg.split("<tbody>")[1], re.S):
        cell = {k: re.sub(r"<.*?>", "", x).strip() for k, x in re.findall(r'data-label="([^"]+)"[^>]*>(.*?)</td>', row, re.S)}
        people.append(
            f'<article class="sl-person"><span class="sl-av sl-av--lg" aria-hidden="true">{initials(cell["Name"])}</span>'
            f'<div class="sl-person__id"><h4>{cell["Name"]}</h4><span class="sl-role">{cell["Role"]}</span></div>'
            f'<ul class="sl-person__c"><li>{ic("phone", 15)}<span>{cell["Mobile"]}</span></li>'
            f'<li>{ic("mail", 15)}<span>{cell["Email"]}</span></li></ul></article>')
    add = (f'<a class="sl-person sl-person--add" href="#flow-done">{ic("user-plus", 22)}'
           f'<b>Add contact</b><span>Another person who books for this account</span></a>')
    panel = ('<section class="stabs__panel" data-code="SL-01-2" aria-label="Contacts">'
             '<div class="sl-people">' + "".join(people) + add + '</div></section>\n                    ')
    v = v[:a] + panel + v[b:]
    a = v.index('<section class="stabs__panel" data-code="SL-01-5"')
    v = v[:a] + v[a:].replace('<div class="s-scroll">', '<div class="s-scroll sl-tablecard">', 1)
    return head + v


s = re.sub(r'(<div class="variant v-AC-\d+">)(.*?)(?=<div class="variant v-AC-\d+">|\Z)', do_variant, s, flags=re.S)

# ───────── list view ─────────
lm = re.search(r'<div class="variant v-list is-default">(.*?)(?=<div class="variant v-AC-001">)', s, re.S)
lv = lm.group(1)
TYPE_CLS = [("travel agent", "travel-agent"), ("government", "government"), ("airline", "airline"), ("company", "company")]


def fix_tr(m):
    body = m.group(2)
    tcell = re.search(r'data-label="Type"[^>]*>(.*?)</td>', body, re.S)
    txt = re.sub(r"<.*?>", "", tcell.group(1)).strip().lower() if tcell else ""
    cls = next((c for k, c in TYPE_CLS if txt.startswith(k)), "other")
    return f'<tr class="ty-{cls}">{body}</tr>'


def rebuild(body):
    acid = re.search(r'href="#(AC-\d+)"', body).group(1)
    d = DET[acid]
    cells = [
        f'<td class="dt__td" data-label="Account" data-w data-t><input class="mc-more" type="checkbox" aria-label="Show all details"><a href="#{acid}"><strong>{d["name"]}</strong></a></td>',
        f'<td class="dt__td nw" data-label="Code"><b>{d["code"]}</b></td>',
        f'<td class="dt__td nw" data-label="Type" data-w2>{d["type"]}</td>',
        f'<td class="dt__td nw" data-label="GST" data-w2>{d["gst"]}</td>',
        f'<td class="dt__td dt__td--right num nw" data-label="Credit limit" data-w2>{d["limit"]}</td>',
        f'<td class="dt__td dt__td--right num nw" data-label="Outstanding" data-w2>{d["out"]}</td>',
        f'<td class="dt__td dt__td--right num nw" data-label="Bookings" data-w2 data-m>{d["bookings"]}</td>',
        f'<td class="dt__td nw" data-label="Rate group" data-w2 data-m>{d["rate"]}</td>',
        f'<td class="dt__td nw" data-label="Sales person" data-w2 data-m>{d["sales"]}</td>',
        f'<td class="dt__td" data-label="Status" data-s>{d["pill"]}</td>',
        f'<td class="dt__td nw" data-a><a class="btn" href="#{acid}">Open</a></td>']
    return "<tr>\n" + "\n".join(cells) + "\n</tr>"


lv = re.sub(r'<tr>(.*?)</tr>', lambda m: rebuild(m.group(1)) if 'data-label="Account"' in m.group(1) else m.group(0), lv, flags=re.S)
lv = re.sub(r'<tr( class="[^"]*")?>(.*?)</tr>', lambda m: fix_tr(m) if "data-label=\"Account\"" in m.group(2) else m.group(0), lv, flags=re.S)
rows = re.findall(r'<tr class="ty-([a-z-]+)">(.*?)</tr>', lv, re.S)
n = len(rows)
limit = out = Decimal(0)
bookings = active = hold = dues = 0
types = {}
for ty, body in rows:
    cells = re.findall(r'<td[^>]*data-label="([^"]+)"[^>]*>(.*?)</td>', body, re.S)
    d = {k: v for k, v in cells}
    limit += num(d.get("Credit limit"))
    o = num(d.get("Outstanding"))
    out += o
    dues += 1 if o > 0 else 0
    bookings += int(num(d.get("Bookings")))
    st = re.sub(r"<.*?>", "", d.get("Status", "")).strip().lower()
    if st == "active":
        active += 1
    else:
        hold += 1
    types[ty] = types.get(ty, 0) + 1
agents = types.get("travel-agent", 0)
others = n - types.get("company", 0) - agents
sub_types = f"{types.get('company', 0)} companies · {agents} agents · {others} other"


def kpi(icon, label, value, sub, tone=""):
    return (f'<div class="sl-kpi{tone}"><span class="sl-kpi__ic">{ic(icon, 20)}</span><div><b>{value}</b>'
            f'<span>{label}</span><small>{sub}</small></div></div>')


kp = ('<div class="sl-kpis" data-code="SL-01-kpis">'
      + kpi("building-2", "Accounts", n, sub_types)
      + kpi("check-circle", "Active", active, f"{hold} on hold" if hold else "None on hold")
      + kpi("credit-card", "Credit extended", indian(limit), f"Across {n} accounts")
      + kpi("wallet", "Outstanding", indian(out), f"{dues} account{'s' if dues != 1 else ''} with dues", " sl-kpi--warn" if out else "")
      + kpi("calendar", "Bookings", bookings, "On all accounts")
      + "</div>")
lv2 = lv.replace('<div class="rs19-views">', kp + '\n                <div class="rs19-views">', 1)
lv2 = re.sub(r'(<td class="dt__td[^"]*" data-label="Account"[^>]*data-t><input class="mc-more" type="checkbox" aria-label="Show all details">)(<a href="#AC-\d+"><strong>)(.*?)(</strong>)',
             lambda m: f'{m.group(1)}<span class="sl-av" aria-hidden="true">{initials(m.group(3))}</span>{m.group(2)}{m.group(3)}{m.group(4)}',
             lv2)
s = s.replace(lm.group(1), lv2, 1)

open(PATH, "w", encoding="utf-8", newline="").write(s)
print("ok", n, "rows", len(re.findall(r'class="slh"', s)), "heroes")
