# One-off restructure of FD-04 Walk-in Check-in (user request 2026-12-05).
# Reads the previous pages from the archive copy, so it can be run again safely.
# After this round, edit the two pages by hand.
import re, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
OLD = ROOT.parent / "live screens_ARCHIVE" / "fd04-before-redesign-2026-12-05"
OUT = ROOT / "front-desk" / "fd-04-walk-in-check-in"
HERE = "/front-desk/fd-04-walk-in-check-in/"


def icon(name, size=16):
    return (f'<svg class="icon" width="{size}" height="{size}" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
            f'<use href="/assets/icons/sprite.svg#{name}"/></svg>')


def money(paise):
    r, p = divmod(paise, 100)
    s = str(r)
    if len(s) > 3:
        head, tail = s[:-3], s[-3:]
        head = re.sub(r"(\d)(?=(\d\d)+$)", r"\1,", head)
        s = head + "," + tail
    return f"₹{s}.{p:02d}"


# code, name, line, icon, left tonight, total rooms, 1 adult, 2 adults (rupees)
ROOMS = [
    ("GDLX", "Garden Deluxe Room", "Garden view", "leaf", 10, 48, 7399, 7999),
    ("PDLX", "Pool Deluxe Room", "Pool view", "sun", 12, 40, 7799, 8499),
    ("DLXS", "Deluxe Suite", "Suite", "star", 0, 3, 13299, 14500),
    ("PRMS", "Premium Suite", "Suite", "sparkles", 0, 1, 22099, 24000),
]


def price(rupees):
    base = rupees * 100
    slab = 5 if rupees <= 7500 else 18
    gst = (base * slab + 50) // 100
    return base, slab, gst, base + gst


# ───────── shared pieces ─────────
def steps(current):
    items = [
        (1, "Availability & rate", "Dates, room and price", HERE),
        (2, "Guest & booking", "Who is staying", HERE + "step-2-guest.html"),
        (3, "Check-in steps 2–7", "ID, deposit, signature, key", None),
    ]
    out = ['<nav class="wk-steps" aria-label="Walk-in steps"><ol>']
    for n, title, sub, href in items:
        body = (f'<span class="wk-step__n">{icon("check") if n < current else n}</span>'
                f'<span class="wk-step__t"><strong>{title}</strong><small>{sub}</small></span>')
        if n == current:
            out.append(f'<li class="wk-step is-now"><a href="{href}" aria-current="step">{body}</a></li>')
        elif n < current:
            out.append(f'<li class="wk-step is-done"><a href="{href}" data-leads-to="FD-04">{body}</a></li>')
        else:
            out.append(f'<li class="wk-step"><span>{body}</span></li>')
    out.append("</ol></nav>")
    return "".join(out)


def card_head(ic, title, desc, extra=""):
    return (f'<header class="wk-card__h"><span class="wk-card__ic">{icon(ic, 18)}</span>'
            f'<div><h2>{title}</h2><p>{desc}</p></div>{extra}</header>')


def seg(legend, name, uid, options, selected, required=False, cls=""):
    star = ' <span class="field__req" title="Required">*</span>' if required else ""
    out = [f'<fieldset class="wk-seg {cls}"><legend class="field__label">{legend}{star}</legend><div class="wk-seg__row">']
    for i, (val, text) in enumerate(options):
        chk = " checked" if val == selected else ""
        req = " required" if required else ""
        out.append(f'<label for="{uid}-{i}"><input type="radio" id="{uid}-{i}" name="{name}" value="{val}"{chk}{req}><span>{text}</span></label>')
    out.append("</div></fieldset>")
    return "".join(out)


def select(fid, label, name, options, selected=None, required=False, hint="", fid_attr=True):
    star = ' <span class="field__req" title="Required">*</span>' if required else ""
    req = " required" if required else ""
    opts = "".join(f'<option value="{o}"{" selected" if o == selected else ""}>{t}</option>' for o, t in options)
    h = f'<span class="field__hint">{hint}</span>' if hint else ""
    return (f'<div class="field"><label class="field__label" for="{fid}">{label}{star}</label><div class="field__wrap">'
            f'<select class="field__input field__input--select" id="{fid}" name="{name}"{req}>{opts}</select>'
            f'<svg class="icon field__chevron" viewBox="0 0 24 24" aria-hidden="true"><use href="/assets/icons/sprite.svg#chevron-down"/></svg></div>{h}</div>')


def same(values):
    return [(v, v) for v in values]


# ───────── step 1 ─────────
def room_tile(uid, code, name, line, ic, left, total, one, two, chosen):
    sold = left == 0
    attrs = " disabled" if sold else (" checked" if code == chosen else "")
    pct = round(left * 100 / total)
    state = "Sold out tonight" if sold else f"<b>{left}</b> of {total} left"
    return (f'<label class="wk-room wk-room--{code}{" is-sold" if sold else ""}" for="{uid}-{code}">'
            f'<input type="radio" id="{uid}-{code}" name="type" value="{code}"{attrs} required>'
            f'<span class="wk-room__art">{icon(ic, 20)}<b>{code}</b></span>'
            f'<span class="wk-room__id"><strong>{name}</strong><small>{line}</small></span>'
            f'<span class="wk-room__tick">{icon("check", 14)}</span>'
            f'<span class="wk-room__left"><span class="wk-meter" style="--p:{pct}%"></span><span>{state}</span></span>'
            f'<span class="wk-room__rates"><span><small>1 adult</small><b class="num">₹{money(one * 100)[1:-3]}</b></span>'
            f'<span><small>2 adults</small><b class="num">₹{money(two * 100)[1:-3]}</b></span></span></label>')


def quote_block(code, adults, rupees, name):
    base, slab, gst, total = price(rupees)
    half = "2.5" if slab == 5 else "9"
    return (f'<div class="wk-q wk-q--{code} wk-q--a{adults}">'
            f'<p class="wk-folio__room"><strong>{name}</strong><span>{code} · rate for {adults} adult{"s" if adults > 1 else ""} · per night</span></p>'
            f'<dl class="wk-lines"><div><dt>Room, 1 night</dt><dd class="num">{money(base)}</dd></div>'
            f'<div><dt>GST {slab} % <small>CGST {half} + SGST {half}</small></dt><dd class="num">{money(gst)}</dd></div></dl>'
            f'<p class="wk-total"><span>Total with GST</span><strong class="num">{money(total)}</strong></p>'
            f'<p class="wk-collect">{icon("wallet")}<span><strong class="num">{money(total)}</strong> collected at check-in – a walk-in pays the full stay (FDS-04)</span></p></div>')


def step1_variant(chunk, idx):
    name = re.match(r'<div class="variant v-([\w-]+)', chunk).group(1)
    dpk = re.search(r'<div class="dpk">.*?</label>\s*</div>\s*</div>\s*</div>', chunk, re.S).group(0)
    chosen = re.search(r'<option value="(GDLX|PDLX|DLXS|PRMS)" selected', chunk).group(1)
    ids = re.findall(r'<(?:input|select|button)[^>]*? id="(f\d+)"', chunk)
    f_nights, f_dep, f_ad, f_ch, f_type, f_plan, f_meal, f_rate = ids[:8]
    u = f"w{idx}"
    m = re.search(r'fd-rm--(\w+)" title="([^"]+)">(\d+)<', chunk)
    if m:
        st, title, room = m.groups()
        room_row = (f'<div class="wk-assign is-set"><span class="fd-rm fd-rm--{st}" title="{title}">{room}</span>'
                    f'<p><strong>Room {room} · {title}</strong><small>Chosen on the room board · {chosen}</small></p>'
                    f'<a class="btn" href="/front-desk/fd-06-room-board/" data-leads-to="FD-06">{icon("door-open")} Change room</a></div>'
                    f'<p class="wk-warn" role="status">{icon("alert")} Room {room} is a {chosen} room. For another room type, pick a room again on the board.</p>')
        folio_room = f'Room {room}'
    else:
        room = None
        room_row = (f'<div class="wk-assign"><span class="wk-assign__ic">{icon("door-open", 18)}</span>'
                    f'<p><strong>Any ready room</strong><small>Chosen in check-in step 4</small></p>'
                    f'<a class="btn" href="/front-desk/fd-06-room-board/" data-leads-to="FD-06">{icon("grip")} Pick from room board</a></div>')
        folio_room = "Room at step 4"

    tiles = "".join(room_tile(u, *r, chosen) for r in ROOMS)
    quotes = "".join(quote_block(r[0], a, r[5 + a], r[1]) for r in ROOMS[:2] for a in (1, 2))

    stay = (
        '<section class="wk-card">'
        + card_head("calendar-range", "Stay", "Walk-in for tonight. Availability and restrictions are checked.")
        + '<div class="wk-line">'
        f'<div class="wk-date"><span class="field__label">Arrival</span><p><strong>Thu 22 Oct 2026</strong></p><span class="field__hint">Today, the business date · check-in from 15:00</span></div>'
        f'<div class="field wk-nights"><label class="field__label" for="{f_nights}">Nights <span class="field__req" title="Required">*</span></label>'
        f'<input class="field__input num" id="{f_nights}" type="number" value="1" name="nights" required min="1" max="30"></div>'
        f'<div class="field wk-dep"><label class="field__label" for="{f_dep}">Departure date <span class="field__req" title="Required">*</span></label>{dpk}'
        f'<span class="field__hint">Check-out by 12:00</span></div>'
        '</div><div class="wk-who">'
        + seg("Adults", "adults", f_ad, same(["1", "2", "3", "4", "5"]), "1", True)
        + seg("Children", "children", f_ch, same(["0", "1", "2", "3", "4"]), "0")
        + seg("Kind of stay", "kind", f"{u}-kind", [("Overnight", "Overnight"), ("Day use", "Day use <small>09:00–18:00</small>")], "Overnight", cls="wk-seg--kind")
        + '</div></section>'
    )

    rooms = (
        '<section class="wk-card">'
        + card_head("bed", "Room type", "Only types free for all nights can be chosen. Rates are Walk-in BAR with breakfast, before GST.",
                    '<span class="wk-count"><b>22</b> rooms free tonight</span>')
        + f'<div class="wk-rooms" role="radiogroup" aria-label="Room type">{tiles}</div>{room_row}</section>'
    )

    plans = [("Walk-in BAR (BAR-CP)", "Walk-in BAR (BAR-CP)"), ("BAR-EP", "BAR-EP · room only"), ("BAR-MAP", "BAR-MAP · breakfast and dinner"),
             ("BAR-AP", "BAR-AP · all meals"), ("CLUB", "CLUB · member rate"), ("AGENT", "AGENT · travel agent net rate"),
             ("COMP", "COMP · complimentary"), ("Corporate (CORP)", "Corporate (CORP)")]
    meals = same(["EP – room only", "CP – breakfast included", "MAP – breakfast and dinner", "AP – all meals"])
    extras = same(["No extra", "Extra bed · per night", "Breakfast · per person per night", "Airport transfer (one way) · per item",
                   "Gala dinner · per person", "Ayurveda therapy session · per person", "Seafood Grill dinner · per person",
                   "Early check-in · per stay", "Late check-out (until 18:00) · per stay", "Celebration cake · per item"])
    rate = (
        '<section class="wk-card">'
        + card_head("tag", "Rate and extras", "Walk-in, rack and company rates valid tonight.")
        + '<div class="wk-grid wk-grid--2">'
        + select(f_plan, "Rate plan", "plan", plans, "Walk-in BAR (BAR-CP)", True)
        + select(f_meal, "Meal plan", "meal", meals, "CP – breakfast included")
        + select(f"{u}-extra", "Add an extra", "extra", extras, "No extra")
        + f'<div class="field"><label class="field__label" for="{f_rate}">Rate per night override</label><div class="field__wrap field__wrap--money">'
        f'<span class="field__prefix">₹</span><input class="field__input num" id="{f_rate}" type="number" inputmode="decimal" name="rate" step="0.01" placeholder="Plan rate applies"></div>'
        '<span class="field__hint">Leave blank for the plan rate. A change needs permission and a reason (FDS-22)</span></div>'
        '</div></section>'
    )

    rules = (
        '<section class="wk-rules" data-flow="fd04-rules" aria-labelledby="' + u + '-rules"><h2 id="' + u + '-rules">Stay rules</h2><ul>'
        f'<li>{icon("user-check", 18)}<p><strong>Primary guest 18 or older</strong><small>Minimum age (FDS-04)</small></p></li>'
        f'<li>{icon("users", 18)}<p><strong>Maximum 4 guests per room</strong><small>5 in the Premium Suite</small></p></li>'
        f'<li>{icon("smile", 18)}<p><strong>Children 11 and under free</strong><small>With existing beds, maximum 2</small></p></li>'
        f'<li>{icon("banknote", 18)}<p><strong>Walk-in deposit</strong><small>First night plus incidental deposit ₹1,000 per night</small></p></li>'
        '</ul></section>'
    )

    folio = (
        '<aside class="wk-folio" aria-label="Walk-in quote">'
        f'<div class="wk-folio__top"><span class="wk-folio__k">Walk-in quote</span><span class="wk-folio__tag">{folio_room}</span></div>'
        '<div class="wk-folio__when"><p><small>Arrive</small><strong>22 Oct</strong><span>Thursday</span></p>'
        f'<span class="wk-folio__arrow">{icon("arrow-right")}<small>1 night</small></span>'
        '<p><small>Depart</small><strong>23 Oct</strong><span>Friday</span></p></div>'
        f'{quotes}'
        f'<p class="wk-note wk-note--extra">{icon("info")} The price shown is for 2 adults. Add an extra bed under Rate and extras for more.</p>'
        f'<p class="wk-note wk-note--day">{icon("clock")} Day use (09:00–18:00) posts charge code DUSE instead of the night rate.</p>'
        '<div class="wk-folio__go">'
        f'<button class="wk-btn wk-btn--go" type="submit">Next: guest details {icon("arrow-right")}</button>'
        '<a class="wk-btn" href="/front-desk/fd-01-front-desk-home/" data-leads-to="FD-01">Cancel</a>'
        '</div></aside>'
    )

    warn = f' data-room-type="{chosen}"' if room else ""
    return (name,
            f'<div class="variant v-{name}{" is-default" if name == "default" else ""}">\n{steps(1)}\n'
            f'<form class="wk"{warn} data-code="FD-04-1" action="{HERE}step-2-guest.html" method="get">\n'
            f'<div class="wk-main">\n{stay}\n{rooms}\n{rate}\n{rules}\n</div>\n{folio}\n</form>\n</div>\n')


def add_css(page):
    if "fd-04-walk-in-check-in.css" not in page:
        page = page.replace('<link rel="stylesheet" href="/css/aviv/refresh.css">',
                            f'<link rel="stylesheet" href="{HERE}fd-04-walk-in-check-in.css">\n    <link rel="stylesheet" href="/css/aviv/refresh.css">')
    return page


def build_step1():
    s = (OLD / "index.html").read_text(encoding="utf-8")
    start = s.index('<div class="variants">')
    help_at = s.index("<!-- Help box")
    body = s[start:help_at]
    parts = re.split(r'(?=<div class="variant v-)', body)
    anchors = parts[0]
    built = [step1_variant(c, i)[1] for i, c in enumerate(parts[1:])]
    page = s[:start] + anchors + "".join(built) + "          </div>\n          " + s[help_at:]
    (OUT / "index.html").write_text(page, encoding="utf-8", newline="\n")
    return len(built)


# ───────── step 2 ─────────
def build_step2():
    s = (OLD / "step-2-guest.html").read_text(encoding="utf-8")
    start = s.index('<nav class="ltabs ltabs--steps"')
    help_at = s.index("<!-- Help box")
    body = s[start:help_at]

    def field(fid):
        # the field exactly as it was, found by the id of its control
        at = body.index(f'id="{fid}"')
        a = body.rfind('<div class="field"', 0, at)
        depth, i = 0, a
        for t in re.finditer(r"<(/?)div\b[^>]*>", body[a:]):
            depth += -1 if t.group(1) else 1
            if depth == 0:
                i = a + t.end()
                break
        return re.sub(r' data-fw="\w"', "", body[a:i])

    guests = body[body.index('<input class="ci-add"'):body.rindex("</section></form>")]
    guests = re.sub(r' data-fw="\w"', "", guests).replace('class="s-grid3"', 'class="wk-grid wk-grid--3"')
    guests = guests.replace('<div class="row"><a class="btn" href="#FD-P01">Scan ID</a></div>',
                            f'<div class="wk-xg__foot"><a class="btn" href="#FD-P01">{icon("scan")} Scan ID</a></div>')
    reqs = "".join(f'<label><input type="checkbox" name="requests" value="{v}"><span>{icon(ic)}{v}</span></label>'
                   for v, ic in [("High floor", "building"), ("Quiet room", "moon"), ("Early breakfast", "utensils"), ("Extra pillow", "bed")])

    search = field("f211").replace('<div class="field">', '<div class="field wk-search">', 1)
    search = search.replace('<input class="field__input"', f'<span class="wk-search__box">{icon("search", 18)}<input class="field__input"', 1)
    search = re.sub(r'(placeholder="Search by mobile or name">)', r"\1</span>", search)

    def span(fid, n):
        return field(fid).replace('<div class="field">', f'<div class="field wk-c{n}">', 1)

    guest = (
        '<section class="wk-card">'
        + card_head("user", "Primary guest", "Find an existing profile, or fill in a new guest.")
        + search
        + '<div class="wk-grid wk-grid--12">'
        + span("f212", 2).replace("<option>Ms</option>", "<option selected>Ms</option>") + span("f213", 5) + span("f214", 5)
        + span("f215", 4) + span("f216", 8)
        + span("f217", 6) + span("f218", 6)
        + '</div></section>'
    )

    id_types = ["Passport", "Aadhaar (masked)", "Driving licence", "Voter ID", "PAN card", "OCI card", "Government employee ID", "Other photo ID"]
    iddoc = (
        '<section class="wk-card" data-flow="fd04-id">'
        + card_head("id-card", "ID document", "The primary guest's ID is mandatory (FDS-06).",
                    f'<a class="btn wk-card__act" href="#FD-P01">{icon("scan")} Scan ID</a>')
        + '<div class="wk-grid wk-grid--3">'
        + select("w2-idtype", 'ID type', "idtype", same(id_types), "Aadhaar (masked)").replace(">ID type</label>", ">ID type *</label>")
        + '<div class="field"><label class="field__label" for="w2-idno">ID number *</label><input class="field__input" id="w2-idno" type="text" name="idno" placeholder="Stored masked (FDS-06)"></div>'
        + select("w2-dev", "Scan with", "device", same(["ID scanner – Front Desk 1", "Passport (MRZ) reader", "Webcam"]), "ID scanner – Front Desk 1", hint="Devices come from FDS-16")
        + '</div></section>'
    )

    others = (
        '<section class="wk-card ci-more wk-others">'
        + card_head("users", "Other guests in the room", "Add everyone staying. Their details are optional, as the hotel needs (FDS-06).")
        + guests + "</section>"
    )

    segment = field("f222")
    booking = (
        '<section class="wk-card">'
        + card_head("briefcase", "Booking and billing", "How this walk-in is recorded and who pays.")
        + '<div class="wk-grid wk-grid--2">'
        + field("f219")
        + seg("Bill to", "billto", "w2-bill", [("Guest", icon("user") + "Guest"), ("Company", icon("building-2") + "Company")], "Guest", True, "wk-seg--fill")
        + field("f221") + segment
        + '</div><fieldset class="wk-chips"><legend class="field__label">Special requests</legend><div>' + reqs + '</div></fieldset></section>'
    )

    base, slab, gst, total = price(7399)
    folio = (
        '<aside class="wk-folio" aria-label="Stay summary">'
        '<div class="wk-folio__top"><span class="wk-folio__k">Stay summary</span><span class="wk-folio__tag">Source: Walk-in</span></div>'
        '<div class="wk-folio__when"><p><small>Arrive</small><strong>22 Oct</strong><span>Thursday</span></p>'
        f'<span class="wk-folio__arrow">{icon("arrow-right")}<small>1 night</small></span>'
        '<p><small>Depart</small><strong>23 Oct</strong><span>Friday</span></p></div>'
        '<p class="wk-folio__room"><strong>Garden Deluxe Room</strong><span>GDLX · 1 adult · Walk-in BAR (BAR-CP)</span></p>'
        f'<dl class="wk-lines"><div><dt>Room, 1 night</dt><dd class="num">{money(base)}</dd></div>'
        f'<div><dt>GST {slab} % <small>CGST 2.5 + SGST 2.5</small></dt><dd class="num">{money(gst)}</dd></div></dl>'
        f'<p class="wk-total"><span>Total with GST</span><strong class="num">{money(total)}</strong></p>'
        f'<p class="wk-collect">{icon("wallet")}<span><strong>Deposit rule for walk-ins:</strong> the full stay, <strong class="num">{money(total)}</strong>, is collected at check-in (FDS-04 section D)</span></p>'
        f'<p class="wk-note is-on">{icon("info")} The reservation is created in the Reservation module first: status Confirmed, source Walk-in.</p>'
        '<div class="wk-folio__go">'
        f'<button class="wk-btn wk-btn--go" type="submit">Continue to check-in {icon("arrow-right")}</button>'
        f'<a class="wk-btn" href="{HERE}" data-leads-to="FD-04">{icon("arrow-left")} Back</a>'
        '<a class="wk-btn" href="/front-desk/fd-01-front-desk-home/" data-leads-to="FD-01">Cancel</a>'
        '</div></aside>'
    )

    scan = (
        '<div class="modal modal--sm" id="FD-P01" data-code="FD-P01" role="dialog" aria-modal="true" aria-labelledby="FD-P01-t">'
        '<a class="modal__backdrop" href="#main" aria-label="Close without saving" tabindex="-1"></a>'
        '<div class="modal__box"><div class="modal__head"><div><h2 class="modal__title" id="FD-P01-t">ID scan / upload</h2>'
        '<p class="modal__desc">The data read from the ID is shown for confirmation before it fills the form.</p></div>'
        f'<a class="modal__close" href="#main" aria-label="Close">{icon("x", 18)}</a></div>'
        '<div class="modal__body">'
        + select("w2-p01-dev", "Scan with", "pdevice", same(["ID scanner – Front Desk 1", "Passport (MRZ) reader", "Webcam"]), "ID scanner – Front Desk 1")
        + '<div class="field"><label class="field__label" for="w2-p01-file">Or upload a copy</label><input class="field__input" id="w2-p01-file" type="file" name="idfile" accept="image/*,.pdf"></div>'
        '</div><div class="modal__foot"><a class="btn" href="#main">Cancel</a><a class="btn btn--primary" href="#main">Use this ID</a></div></div></div>'
    )

    new = (f'{steps(2)}\n<form class="wk" action="/front-desk/fd-03-check-in/step-2-id-documents.html#FK10250" method="get">\n'
           f'<div class="wk-main">\n{guest}\n{iddoc}\n{others}\n{booking}\n</div>\n{folio}\n</form>\n{scan}\n          ')
    page = add_css(s[:start] + new + s[help_at:])
    (OUT / "step-2-guest.html").write_text(page, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    print("variants:", build_step1())
    build_step2()
    print("step 2 built")
