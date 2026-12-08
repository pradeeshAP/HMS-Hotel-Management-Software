#!/usr/bin/env python3
"""RS-07 Reservation Details – section redesign (2026-12-02).

Adds the markup the new look (reservation/rs-07-reservation-details/rs-07-sections.css) needs, for every
booking variant of the page:
  * a header icon tile on the panels Guests, Rooms & rates, Payments, Billing, Add-ons, Notes, Communication
  * initials avatar in front of every guest name
  * a money strip (total / received / balance + bar) on Payments
  * a totals strip (nights / rooms / GST / total) on Rooms & rates
  * the Reputation widget (RPM-W02) in the same panel shell as the other tabs
Safe to run twice (every step checks for its own marker).  Usage:  python rs07_sections.py [index.html]
"""
import html
import re
import sys
from pathlib import Path

PAGE = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("reservation/rs-07-reservation-details/index.html")
s = PAGE.read_text(encoding="utf-8")
orig_len = len(s)


def icon(name, size=20):
    return ('<svg class="icon" width="%d" height="%d" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
            '<use href="/assets/icons/sprite.svg#%s"/></svg>' % (size, size, name))


# ───────── 1. header icon tiles ─────────
ICONS = {"RS-07-2": "users", "RS-07-3": "bed", "RS-07-4": "wallet", "RS-07-5": "receipt",
         "RS-07-6": "gift", "RS-07-7": "paperclip", "RS-07-8": "message-square"}
n_icons = 0
for code, name in ICONS.items():
    pat = re.compile(r'(data-code="%s" aria-label="[^"]*"><div class="rdx-pbox"><header class="rdx-phead">)(<div class="rdx-phead__t">)' % code)
    s, k = pat.subn(lambda m: m.group(1) + '<span class="rdp-ic">' + icon(name) + '</span>' + m.group(2), s)
    n_icons += k

# ───────── 2. guest avatars ─────────
TITLES = {"mr", "mrs", "ms", "miss", "dr", "prof", "mx", "capt", "col", "sri", "smt", "shri", "master", "mast", "lt", "maj"}


def initials(name):
    words = [w for w in re.split(r"\s+", html.unescape(name).strip()) if w]
    while len(words) > 1 and words[0].lower().strip(".") in TITLES:
        words = words[1:]
    letters = [w[0] for w in words if w[0].isalpha()]
    if not letters:
        return "?"
    return (letters[0] + (letters[-1] if len(letters) > 1 else "")).upper()


guest_pat = re.compile(r'(data-label="Guest"[^>]*>\s*<a [^>]*>)(<strong>)([^<]*)(</strong>)')
n_av = [0]


def av(m):
    n_av[0] += 1
    return m.group(1) + '<span class="rdg-av" aria-hidden="true">%s</span>' % html.escape(initials(m.group(3))) + m.group(2) + m.group(3) + m.group(4)


# only inside the Guests panel (RS-07-2) – cut it out by its code and the next panel's code
def map_panel(text, code, fn):
    out, pos, count = [], 0, 0
    for m in re.finditer(r'<section class="stabs__panel[^"]*" data-code="%s" ' % code, text):
        a = m.start()
        b = text.find('<section class="stabs__panel', m.end())
        b = len(text) if b < 0 else b
        out.append(text[pos:a])
        out.append(fn(text[a:b]))
        pos = b
        count += 1
    out.append(text[pos:])
    return "".join(out), count


s, _ = map_panel(s, "RS-07-2", lambda p: guest_pat.sub(av, p) if "rdg-av" not in p else p)

# guest type as a pill, "Notes" (phone · e-mail) as a Contact cell with two small icon lines
notes_pat = re.compile(r'<td class="dt__td" data-label="Notes" data-w>([^<]*)</td>')
type_pat = re.compile(r'(<td class="dt__td nw" data-label="Type">)([^<]*)(</td>)')
n_ct = [0]


def contact(m):
    parts = [p.strip() for p in m.group(1).split(" · ") if p.strip()]
    if not parts:
        return m.group(0)
    bits = []
    for p in parts:
        ic = "mail" if "@" in p else "phone"
        bits.append('<span class="rdg-c">%s<span>%s</span></span>' % (icon(ic, 14), p))
    n_ct[0] += 1
    return '<td class="dt__td" data-label="Contact" data-w><div class="rdg-contact">%s</div></td>' % "".join(bits)


def guests_extra(p):
    if "rdg-contact" in p:
        return p
    p = notes_pat.sub(contact, p)
    p = type_pat.sub(lambda m: m.group(1) + '<span class="rdg-type rdg-type--%s">%s</span>' % (m.group(2).strip().lower().replace(" ", "-"), m.group(2)) + m.group(3), p)
    p = p.replace('<th scope="col">Notes</th>', '<th scope="col">Contact</th>')
    return p


s, _ = map_panel(s, "RS-07-2", guests_extra)

# ───────── 3. payments strip + rooms strip ─────────
MONEY = re.compile(r"₹\s*([\d,]+(?:\.\d+)?)")


def rupees(txt):
    m = MONEY.search(txt)
    return float(m.group(1).replace(",", "")) if m else None


def fmt(v):
    # Indian digit grouping, two decimals
    neg = v < 0
    v = abs(round(v, 2))
    whole, frac = ("%.2f" % v).split(".")
    if len(whole) > 3:
        head, tail = whole[:-3], whole[-3:]
        parts = []
        while len(head) > 2:
            parts.insert(0, head[-2:])
            head = head[:-2]
        if head:
            parts.insert(0, head)
        whole = ",".join(parts + [tail])
    return ("-" if neg else "") + "₹" + whole + "." + frac


# variants: the hero of each variant carries the three money cells
variant_pat = re.compile(r'<div class="variant rdx[^"]*? v-(FK\d+)[^"]*"')
starts = [(m.start(), m.group(1)) for m in variant_pat.finditer(s)]
bounds = [a for a, _ in starts] + [len(s)]
out = [s[:starts[0][0]]] if starts else [s]
n_pay = n_room = 0
for i, (a, bk) in enumerate(starts):
    v = s[a:bounds[i + 1]]
    # --- payments
    if 'data-code="RS-07-4"' in v and "rdp-money" not in v:
        cells = re.findall(r'<span class="rdx-money__l">([^<]*)</span><span class="rdx-money__n num">([^<]*)</span>', v)
        d = {l.strip(): n for l, n in cells}
        tot = next((rupees(n) for l, n in d.items() if l.lower().startswith("total")), None)
        rec = next((rupees(n) for l, n in d.items() if l.lower().startswith("received")), None)
        bal = next((rupees(n) for l, n in d.items() if l.lower().startswith("balance")), None)
        if tot is not None and rec is not None and bal is not None:
            pct = 0 if tot <= 0 else max(0, min(100, round(rec / tot * 100)))
            if bal <= 0:
                note, cls = "Paid in full", " is-paid"
            elif rec <= 0:
                note, cls = "Nothing received yet", " is-due"
            else:
                note, cls = "%d%% received" % pct, ""
            strip = ('<div class="rdp-money%s" data-code="RS-07-4-sum">'
                     '<div class="rdp-money__c"><span class="rdp-k">Total incl. GST</span><strong class="num">%s</strong></div>'
                     '<div class="rdp-money__c"><span class="rdp-k">Received</span><strong class="num">%s</strong></div>'
                     '<div class="rdp-money__c rdp-money__c--bal"><span class="rdp-k">Balance</span><strong class="num">%s</strong></div>'
                     '<div class="rdp-money__bar" style="--p:%d%%"><i></i></div><span class="rdp-money__n">%s</span></div>'
                     % (cls, fmt(tot), fmt(rec), fmt(bal), pct, note))
            v2 = re.sub(r'(data-code="RS-07-4" aria-label="[^"]*"><div class="rdx-pbox"><header class="rdx-phead">.*?</header>)',
                        lambda m: m.group(1) + strip, v, count=1, flags=re.S)
            if v2 != v:
                v = v2
                n_pay += 1
    # --- rooms
    if 'data-code="RS-07-3-list"' in v and "rdr-sum" not in v:
        m3 = re.search(r'<section class="stabs__panel[^"]*" data-code="RS-07-3" .*?(?=<section class="stabs__panel)', v, re.S)
        if m3:
            panel = m3.group(0)
            rows = re.findall(r'<tr[^>]*>(?:(?!</tr>).)*?data-label="Night"(?:(?!</tr>).)*</tr>', panel, re.S)
            nights = rate = gst = total = 0
            ok = bool(rows)
            for r in rows:
                cells = re.findall(r'<td[^>]*data-label="([^"]*)"[^>]*>(.*?)</td>', r, re.S)
                cd = {k: re.sub(r"<[^>]+>", "", val) for k, val in cells}
                rr, nt = rupees(cd.get("Room rate", "")), rupees(cd.get("Night total", ""))
                g = rupees(cd.get("GST", "").split("·")[-1]) if "·" in cd.get("GST", "") else rupees(cd.get("GST", ""))
                if rr is None or nt is None:
                    ok = False
                    break
                nights += 1
                rate += rr
                total += nt
                gst += g or 0
            if ok and nights:
                strip = ('<div class="rdr-sum" data-code="RS-07-3-sum">'
                         '<div class="rdr-sum__c"><span class="rdp-k">Room nights</span><strong class="num">%d</strong></div>'
                         '<div class="rdr-sum__c"><span class="rdp-k">Room charges</span><strong class="num">%s</strong></div>'
                         '<div class="rdr-sum__c"><span class="rdp-k">GST</span><strong class="num">%s</strong></div>'
                         '<div class="rdr-sum__c rdr-sum__c--tot"><span class="rdp-k">Rooms total incl. GST</span><strong class="num">%s</strong></div></div>'
                         % (nights, fmt(rate), fmt(gst), fmt(total)))
                # strip goes between the room-line table and its hint line → after the header
                panel2 = re.sub(r'(</header>)', lambda m: m.group(1) + strip, panel, count=1)
                v = v.replace(panel, panel2, 1)
                n_room += 1
    out.append(v)
s = "".join(out)

# ───────── 4. reputation widget ─────────
REP_HEAD = ('<div class="rdx-pbox rdx-rep"><header class="rdx-phead"><span class="rdp-ic">' + icon("star") + '</span>'
            '<div class="rdx-phead__t"><h3>Reputation%s</h3><p>%s</p></div></header>')
rep_pat = re.compile(r'(<section class="stabs__panel" data-code="RPM-W02" aria-label="Reputation">)<div class="card rpm-sub-card"><h3 class="rps-h3">Reputation</h3>(.*?)</div></section>', re.S)
n_rep = [0]


def rep(m):
    body = m.group(2)
    n_rep[0] += 1
    has_tbl = "<table" in body
    cancelled = "pill--cancelled" in body
    if has_tbl:
        cnt = len(re.findall(r"<tr>", body.split("<tbody>")[-1])) if "<tbody>" in body else 0
        chip = '<span class="rdx-n">%d</span>' % cnt if cnt else ""
        sub = "What the guest said about this stay"
    else:
        chip, sub = "", "Reviews and survey results for this stay"
    body = body.replace('<p class="fd-muted">', '<p class="fd-muted rdrep-meta">')
    body = re.sub(r'<p>(<a class="btn btn--sm" href="/reputation-manager/rpm-02)', r'<p class="rdrep-act">\1', body)
    body = body.replace("<p><span class=\"pill pill--cancelled\">", "<p class=\"rdrep-flag\"><span class=\"pill pill--cancelled\">")
    if not has_tbl:
        body = body.replace('<p class="fd-muted rdrep-meta">', '<p class="fd-muted rdrep-meta rdrep-meta--solo">', 1)
        body = '<div class="s-empty">' + icon("star", 28) + "No review for this stay yet.</div>" + body
    return m.group(1) + (REP_HEAD % (chip, sub)) + body + "</div></section>"


s = rep_pat.sub(rep, s)

PAGE.write_text(s, encoding="utf-8")
print("icons %d, avatars %d, payment strips %d, room strips %d, reputation %d, bytes %+d" % (
    n_icons, n_av[0], n_pay, n_room, n_rep[0], len(s) - orig_len))
