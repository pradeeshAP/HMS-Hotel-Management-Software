"""RS-08: replace the "In house ... cannot be modified" card with an Extend / modify panel.
RS-07: add an "Extend or modify" button to In-house bookings.

Nightly rates, rooms, money and guests are read from RS-07 so the figures match that page.
Rate loaded for a date = the booking's rate plan on a normal night, +10 % on Fri / Sat
(the same uplift RS-07 already shows). Guard: stops if the panel is already there.
"""
import datetime as dt
import html
import re
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

ROOT = Path(r"D:\PMS (OR) HMS\live screens")
RS07 = ROOT / "reservation/rs-07-reservation-details/index.html"
RS08 = ROOT / "reservation/rs-08-modify-reservation/index.html"
CSS = ROOT / "reservation/rs-08-modify-reservation/rs-08-modify-reservation.css"
CHOICES = [1, 2, 3, 4, 7]  # extra nights; 7 = "Another date"
DEFAULT = 2
MEAL_PP = {"EP": 0, "CP": 799, "MAP": 1899, "AP": 2849}
esc = html.escape


def rupees(v):
    v = Decimal(v).quantize(Decimal("0.01"), ROUND_HALF_UP)
    whole, frac = f"{v:.2f}".split(".")
    if len(whole) > 3:
        head, tail = whole[:-3], whole[-3:]
        parts = []
        while len(head) > 2:
            parts.insert(0, head[-2:])
            head = head[:-2]
        if head:
            parts.insert(0, head)
        whole = ",".join(parts) + "," + tail
    return f"₹{whole}.{frac}"


def money(s):
    return Decimal(re.sub(r"[^\d.]", "", s))


def day(d):
    return d.strftime("%a ") + str(d.day) + d.strftime(" %b")


def parse_night(s):
    d = dt.datetime.strptime(s.split(" ", 1)[1] + " 2026", "%d %b %Y").date()
    return d


def season(d):
    md = (d.month, d.day)
    if (4, 1) <= md <= (6, 30):
        return "Summer"
    if (7, 1) <= md <= (9, 30):
        return "Monsoon"
    if md >= (12, 21) or md <= (1, 10):
        return "High peak"
    return "Winter"


def gst_rate(rate):
    return Decimal(5) if rate <= 7500 else Decimal(18)


def ic(name, s=16):
    return (f'<svg class="icon" width="{s}" height="{s}" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
            f'<use href="/assets/icons/sprite.svg#{name}"/></svg>')


def select(fid, options, selected=None):
    opts = "".join(f'<option{" selected" if o == selected else ""}>{esc(o)}</option>' for o in options)
    return (f'<div class="field__wrap"><select class="field__input field__input--select" id="{fid}">{opts}</select>'
            '<svg class="icon field__chevron" viewBox="0 0 24 24" aria-hidden="true">'
            '<use href="/assets/icons/sprite.svg#chevron-down"/></svg></div>')


def strip_tags(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def read_bookings(src):
    starts = [(m.start(), m.group(1)) for m in re.finditer(r'<div class="variant v-(FK\d+)">', src)]
    out = {}
    for i, (pos, fk) in enumerate(starts):
        block = src[pos: starts[i + 1][0] if i + 1 < len(starts) else len(src)]
        kv = {}
        for k, v in re.findall(r"<dt>([^<]+)</dt>\s*<dd>(.*?)</dd>", block, re.S):
            kv.setdefault(k.strip(), strip_tags(v))
        nights = []
        table = re.search(r'data-code="RS-07-3-list".*?</table>', block, re.S)
        if table:
            for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", table.group(0), re.S):
                tds = re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)
                if len(tds) >= 7:
                    nights.append({"date": parse_night(strip_tags(tds[0])), "room": strip_tags(tds[1]),
                                   "rate": money(tds[2]), "total": money(tds[6])})
        nums = re.findall(r'class="bk-money__n[^"]*">([^<]+)<', block)
        out[fk] = {
            "status": kv.get("Status", ""), "nights": nights, "kv": kv,
            "locked": "Channel booking – locked" in block,
            "total": money(nums[0]) if nums else Decimal(0),
            "received": money(nums[1]) if len(nums) > 1 else Decimal(0),
        }
    return out


def occupancy(bookings):
    """room number -> {date: booking} for every booking that still holds its room."""
    occ = {}
    for fk, b in bookings.items():
        if b["status"] in ("Cancelled", "No-show", "Checked out"):
            continue
        for n in b["nights"]:
            m = re.search(r"\b(\d{3,4})\b", n["room"])
            if m:
                occ.setdefault(m.group(1), {})[n["date"]] = fk
    return occ


def build_panel(fk, b, occ, dpk_tpl, biz):
    nights = b["nights"]
    move, move_code = f"/front-desk/fd-09-room-move/#{fk}", "FD-09"
    last = max(n["date"] for n in nights)
    dep = last + dt.timedelta(days=1)
    first = min(n["date"] for n in nights)
    kv = b["kv"]
    plan = kv.get("Rate plan", "").split(" – ")[0] or "BAR"
    meal = kv.get("Meal plan", "CP")
    plan_lbl = f"{plan} · {meal}"
    rooms = sorted({n["room"] for n in nights})
    base = {}
    for room in rooms:
        lines = [n for n in nights if n["room"] == room]
        plain = [n for n in lines if n["date"].weekday() not in (4, 5)]
        base[room] = plain[0]["rate"] if plain else (lines[0]["rate"] / Decimal("1.1")).quantize(Decimal(1), ROUND_HALF_UP)

    rows, sums = [], {c: {"rate": Decimal(0), "gst": Decimal(0), "total": Decimal(0)} for c in CHOICES}
    for i in range(1, max(CHOICES) + 1):
        d = last + dt.timedelta(days=i)
        weekend = d.weekday() in (4, 5)
        for room in rooms:
            rate = (base[room] * Decimal("1.1")).quantize(Decimal(1), ROUND_HALF_UP) if weekend else base[room]
            pct = gst_rate(rate)
            gst = (rate * pct / 100).quantize(Decimal("0.01"), ROUND_HALF_UP)
            total = rate + gst
            for c in CHOICES:
                if i <= c:
                    sums[c]["rate"] += rate
                    sums[c]["gst"] += gst
                    sums[c]["total"] += total
            rows.append(
                f'<tr data-x="{i}">'
                f'<td class="dt__td nw" data-label="Night" data-t>{day(d)}<small class="rs08x-sub">{esc(room)}</small></td>'
                f'<td class="dt__td nw" data-label="Season">{season(d)}{" · weekend" if weekend else ""}</td>'
                f'<td class="dt__td nw" data-label="Rate plan">{esc(plan_lbl)}</td>'
                f'<td class="dt__td dt__td--right num nw" data-label="Loaded rate">{rupees(rate)}</td>'
                f'<td class="dt__td dt__td--right" data-label="Discount %"><input class="field__input num rs08x-in" type="number" min="0" max="100" value="0" aria-label="Discount % for {day(d)}"></td>'
                f'<td class="dt__td dt__td--right" data-label="Own price"><input class="field__input num rs08x-in" type="number" min="0" placeholder="{rate:.0f}" aria-label="Own price for {day(d)}"></td>'
                f'<td class="dt__td dt__td--right num nw" data-label="GST">{pct:.0f}% · {rupees(gst)}</td>'
                f'<td class="dt__td dt__td--right num nw" data-label="Night total">{rupees(total)}</td></tr>')
    tot_rows = "".join(
        f'<tr class="rs08x-tot" data-xt="{c}"><td class="dt__td" colspan="3" data-label="Total" data-t><strong>{c} extra night{"s" if c > 1 else ""}</strong></td>'
        f'<td class="dt__td dt__td--right num nw" data-label="Room rate"><strong>{rupees(sums[c]["rate"])}</strong></td>'
        f'<td class="dt__td" data-e></td><td class="dt__td" data-e></td>'
        f'<td class="dt__td dt__td--right num nw" data-label="GST"><strong>{rupees(sums[c]["gst"])}</strong></td>'
        f'<td class="dt__td dt__td--right num nw" data-label="Night total"><strong>{rupees(sums[c]["total"])}</strong></td></tr>'
        for c in CHOICES)

    # nights already on the booking keep their rates
    kept = []
    for n in sorted(nights, key=lambda n: (n["date"], n["room"])):
        state = "Stayed" if n["date"] < biz else ("Tonight" if n["date"] == biz else "Booked")
        kept.append(f'<tr><td class="dt__td nw" data-label="Night" data-t>{day(n["date"])}</td>'
                    f'<td class="dt__td nw" data-label="Room">{esc(n["room"])}</td>'
                    f'<td class="dt__td nw" data-label="State">{state}</td>'
                    f'<td class="dt__td dt__td--right num nw" data-label="Rate">{rupees(n["rate"])}</td>'
                    f'<td class="dt__td dt__td--right num nw" data-label="Night total">{rupees(n["total"])}</td></tr>')

    # chips
    chips = []
    for c in CHOICES:
        d = dep + dt.timedelta(days=c)
        rid = f"x-{fk}-{c}"
        top = "Another date" if c == 7 else f'+{c} night{"s" if c > 1 else ""}'
        chips.append(f'<input class="rs08x-r" type="radio" name="x-{fk}" id="{rid}" data-xn="{c}"{" checked" if c == DEFAULT else ""}>'
                     f'<label class="rs08x-c" for="{rid}"><b>{top}</b><span>to {day(d)}</span></label>')

    # availability, worked out from every other booking's room and nights
    avail = []
    for c in CHOICES:
        clash = None
        for room in rooms:
            m = re.search(r"\b(\d{3,4})\b", room)
            if not m:
                continue
            for i in range(1, c + 1):
                d = last + dt.timedelta(days=i)
                other = occ.get(m.group(1), {}).get(d)
                if other and other != fk:
                    clash = (room, d, other)
                    break
            if clash:
                break
        if clash:
            room, d, other = clash
            avail.append(
                f'<div class="s-note s-note--warn" data-xt="{c}">{ic("alert", 18)}<span>{esc(room)} is taken from <b>{day(d)}</b> by '
                f'<a href="/reservation/rs-07-reservation-details/#{other}" data-leads-to="RS-07">{other}</a>. The stay can still be extended: '
                f'<a href="{move}" data-leads-to="{move_code}">move the guest to another room</a> for those nights.</span></div>')
        else:
            avail.append(
                f'<div class="s-note" data-xt="{c}">{ic("check", 18)}<span>{esc(", ".join(rooms))} {"is" if len(rooms) == 1 else "are"} free for these nights, so no room move is needed.</span></div>')

    # proposed column
    def by_choice(fn):
        return "".join(f'<span data-xt="{c}">{fn(c)}</span>' for c in CHOICES)

    n_now = len({n["date"] for n in nights})
    bal_now = b["total"] - b["received"]
    summary = [
        ("Departure", day(dep), by_choice(lambda c: day(dep + dt.timedelta(days=c)))),
        ("Nights", str(n_now), by_choice(lambda c: str(n_now + c))),
        ("Extra nights", "–", by_choice(lambda c: rupees(sums[c]["total"]))),
        ("Total incl. GST", rupees(b["total"]), by_choice(lambda c: rupees(b["total"] + sums[c]["total"]))),
        ("Received", rupees(b["received"]), rupees(b["received"])),
        ("Balance", rupees(bal_now), by_choice(lambda c: rupees(bal_now + sums[c]["total"]))),
        ("Deposit top-up", "–", rupees(sums[1]["total"])),
    ]
    sum_rows = "".join(
        f'<tr><td class="dt__td nw" data-label="Item" data-t>{k}</td>'
        f'<td class="dt__td dt__td--right num nw" data-label="Now">{a}</td>'
        f'<td class="dt__td dt__td--right num nw" data-label="Proposed"><strong>{p}</strong></td></tr>'
        for k, a, p in summary)

    note = ""
    if b["locked"]:
        note = (f'<div class="s-note s-note--warn">{ic("lock", 18)}<span>Channel booking: the nights already sold stay locked with the channel. '
                'Extra nights are a direct sale at the rate loaded by the hotel and go on the guest\'s folio.</span></div>')

    guests = kv.get("Guests", "2 adults")
    adults = (re.search(r"(\d+)\s*adult", guests) or [None, "2"])[1]
    kids = (re.search(r"(\d+)\s*child", guests) or [None, "0"])[1]

    shorten_days = []
    d = max(biz, first) + dt.timedelta(days=1)
    while d < dep:
        shorten_days.append(day(d))
        d += dt.timedelta(days=1)
    if shorten_days:
        shorten = (f'<div class="s-grid3"><div class="field" data-fw="s"><label class="field__label" for="x-{fk}-short">New departure</label>'
                   + select(f"x-{fk}-short", shorten_days, shorten_days[-1]) +
                   '</div></div><p class="field__hint">Nights given up go back on sale. The early-departure charge follows the booking\'s cancellation policy.</p>')
    else:
        shorten = '<p class="field__hint">The guest already leaves tomorrow, so this stay cannot be made shorter.</p>'

    dpk = dpk_tpl.replace("@@ID@@", f"x-{fk}-date")
    target = dep + dt.timedelta(days=7)
    dpk = re.sub(r' selected(>\w+</option>)', r'\1', dpk)
    dpk = re.sub(rf'(<option value="{target.month:02d}")>', r'\1 selected>', dpk, count=1)
    dpk = re.sub(rf'(<option value="{target.year}")( class="lp")?>', lambda m: m.group(1) + (m.group(2) or "") + " selected>", dpk, count=1)
    dpk = dpk.replace(" checked", "")
    dpk = re.sub(rf'(type="radio" name="x-{fk}-date" value="{target.day:02d}")', r'\1 checked', dpk)
    dpk = re.sub(r">\s+<", "><", dpk).strip()

    meal_opts = [f"{k}{' (now)' if k == meal else ''}" for k in MEAL_PP]
    return f'''<form class="rs08x stack" action="#" novalidate data-code="RS-08-X">
                {note}
                <div class="s-split">
                  <div class="stack">
                    <section class="card">
                      <h2 class="s-card-title">Extend or change this stay</h2>
                      <p class="field__hint rs08x-lead">Currently leaving <b>{day(dep)}</b> by 12:00 after {n_now} night{"s" if n_now != 1 else ""}. Choose how much longer the guest stays.</p>
                      <div class="rs08x-n" role="group" aria-label="Extra nights">{"".join(chips)}</div>
                      <div class="rs08x-other"><div class="field" data-fw="s"><label class="field__label" for="x-{fk}-date">New departure</label>{dpk}</div>
                        <p class="field__hint">The table lists the first seven extra nights. A later date adds one line per night, each at the rate loaded for that date.</p></div>
                      {"".join(avail)}
                      <div class="s-grid3 rs08x-f">
                        <div class="field"><label class="field__label" for="x-{fk}-reason">Reason</label>{select(f"x-{fk}-reason", ["Guest asked to stay longer", "Change of travel plans", "Flight cancelled or delayed", "Medical or personal reason", "Hotel initiated"])}</div>
                        <div class="field" data-fw="s"><label class="field__label" for="x-{fk}-bill">Extra nights billed to</label>{select(f"x-{fk}-bill", ["Guest folio", "Same as the booking"], "Same as the booking" if not b["locked"] else "Guest folio")}</div>
                      </div>
                    </section>
                    <section class="card">
                      <div class="rs08x-h"><h2 class="s-card-title">Rate for the extra nights</h2>
                        <a class="btn btn--xs" href="/setup/rss-14-reservation-parameters/" data-leads-to="RSS-14">Extension rules</a></div>
                      <div class="s-scroll"><table class="dt__table dt--hug" data-nosort data-code="RS-08-X-nights">
                        <caption class="sr-only">Rate for each extra night</caption>
                        <thead><tr><th scope="col">Night</th><th scope="col">Season</th><th scope="col">Rate plan</th><th scope="col" class="dt__th--right">Loaded rate</th><th scope="col" class="dt__th--right">Discount %</th><th scope="col" class="dt__th--right">Own price</th><th scope="col" class="dt__th--right">GST</th><th scope="col" class="dt__th--right">Night total</th></tr></thead>
                        <tbody>{"".join(rows)}{tot_rows}</tbody>
                      </table></div>
                      <p class="field__hint rs08x-foot">You can give up to 5 % discount. Anything above that, or an own price below it, goes to <a href="/reservation/rs-20-approvals/" data-leads-to="RS-20">Approvals</a> before it is billed. GST follows the night's final rate: 5 % up to ₹7,500, 18 % above.</p>
                      <details class="rs08x-kept"><summary>Nights already on this booking keep their rates</summary>
                        <div class="s-scroll"><table class="dt__table dt--hug" data-nosort data-code="RS-08-X-kept">
                          <caption class="sr-only">Nights already on this booking</caption>
                          <thead><tr><th scope="col">Night</th><th scope="col">Room</th><th scope="col">State</th><th scope="col" class="dt__th--right">Rate</th><th scope="col" class="dt__th--right">Night total</th></tr></thead>
                          <tbody>{"".join(kept)}</tbody>
                        </table></div></details>
                    </section>
                    <section class="card">
                      <h2 class="s-card-title">Change guests, meal plan or room</h2>
                      <div class="s-grid3 rs08x-f">
                        <div class="field" data-fw="x"><label class="field__label" for="x-{fk}-ad">Adults</label><input class="field__input num" id="x-{fk}-ad" type="number" min="1" value="{adults}"></div>
                        <div class="field" data-fw="x"><label class="field__label" for="x-{fk}-ch">Children</label><input class="field__input num" id="x-{fk}-ch" type="number" min="0" value="{kids}"></div>
                        <div class="field" data-fw="s"><label class="field__label" for="x-{fk}-meal">Meal plan from tonight</label>{select(f"x-{fk}-meal", meal_opts, f"{meal} (now)")}</div>
                      </div>
                      <p class="field__hint">A change applies from tonight. Nights already stayed are not re-priced.</p>
                      <div class="rs08x-links">
                        <a class="btn" href="{move}" data-leads-to="{move_code}">{ic("key")}Move or upgrade room</a>
                      </div>
                      <details class="rs08x-kept"><summary>Shorten this stay</summary>{shorten}</details>
                    </section>
                    <div class="rs08x-act">
                      <a class="btn" href="/reservation/rs-07-reservation-details/#{fk}" data-leads-to="RS-07">Cancel</a>
                      <a class="btn btn--primary" href="/reservation/rs-07-reservation-details/#{fk}" data-leads-to="RS-07">Save changes</a>
                    </div>
                  </div>
                  <aside class="card rs08-chg" data-code="RS-08-X-C" aria-label="Changes">
                    <h2 class="s-card-title">Changes</h2>
                    <div class="s-scroll"><table class="dt__table dt--hug" data-nosort data-code="RS-08-X-sum">
                      <caption class="sr-only">Booking now and as proposed</caption>
                      <thead><tr><th scope="col">Item</th><th scope="col" class="dt__th--right">Now</th><th scope="col" class="dt__th--right">Proposed</th></tr></thead>
                      <tbody>{sum_rows}</tbody>
                    </table></div>
                    <p class="field__hint rs08x-foot">Saving posts the extra nights to the <a href="/front-desk/fd-08-guest-folio/#{fk}" data-leads-to="FD-08">guest folio</a> and adds them to the <a href="/reservation/rs-11-confirmation-and-voucher/#{fk}" data-leads-to="RS-11">confirmation</a>, night by night. The deposit top-up is the first extra night (FDS-04 deposit rule).</p>
                  </aside>
                </div>
              </form>'''


CSS_ADD = """
/* In-house bookings: extend or change the stay (radio chips choose how many rows and totals show) */
.rs08x-lead { margin: 4px 0 12px; }
.rs08x-n { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 12px; }
.rs08x-r { position: absolute; width: 1px; height: 1px; opacity: 0; }
.rs08x-c { display: grid; gap: 1px; min-width: 112px; padding: 8px 14px; border-radius: var(--r-md); background: var(--surface); box-shadow: inset 0 0 0 1px var(--line); font-size: 13px; cursor: pointer; transition: box-shadow .15s ease-out, background .15s ease-out; }
.rs08x-c b { color: var(--ink); font-weight: 600; }
.rs08x-c span { color: var(--ink-3); font-size: 12px; }
.rs08x-c:hover { box-shadow: inset 0 0 0 1px var(--br-400); }
.rs08x-r:checked + .rs08x-c { background: var(--em-600); box-shadow: none; }
.rs08x-r:checked + .rs08x-c b, .rs08x-r:checked + .rs08x-c span { color: #fff; }
.rs08x-r:focus-visible + .rs08x-c { outline: 2px solid var(--gold); outline-offset: 2px; }
.rs08x-other { display: none; margin-bottom: 12px; }
.rs08x:has(input[data-xn="7"]:checked) .rs08x-other { display: block; }
.rs08x-f { margin-top: 12px; }
.rs08x-h { display: flex; align-items: center; justify-content: space-between; gap: 10px; margin-bottom: 10px; }
.rs08x-sub { display: block; color: var(--ink-3); font-size: 12px; }
.rs08x-in { width: 84px; min-height: 34px; padding: 4px 8px; text-align: right; }
.rs08x-tot > td { background: var(--surface-2); }
.rs08x-foot { margin: 10px 0 0; }
.rs08x-kept { margin-top: 12px; }
.rs08x-kept > summary { color: var(--ink-2); font-size: 13px; font-weight: 600; cursor: pointer; }
.rs08x-kept > .s-scroll, .rs08x-kept > .s-grid3 { margin-top: 10px; }
.rs08x-links { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 10px; }
.rs08x-act { display: flex; justify-content: flex-end; gap: 8px; }
.rs08x .rs08-chg { align-self: start; }
"""
for c in CHOICES:
    keep = ",".join(f'[data-x="{i}"]' for i in range(1, c + 1))
    CSS_ADD += (f'.rs08x:has(input[data-xn="{c}"]:checked) [data-x]:not({keep}) {{ display: none !important; }}\n'
                f'.rs08x:has(input[data-xn="{c}"]:checked) [data-xt]:not([data-xt="{c}"]) {{ display: none !important; }}\n')
CSS_ADD += "@media (max-width: 760px) { .rs08x-c { flex: 1 1 40%; min-width: 0; } .rs08x-in { width: 100%; } .rs08x-act > .btn { flex: 1; justify-content: center; } }\n"


def main():
    src8 = open(RS08, encoding="utf-8", newline="").read()
    if 'data-code="RS-08-X"' in src8:
        raise SystemExit("already patched")
    src7 = open(RS07, encoding="utf-8", newline="").read()
    bookings = read_bookings(src7)
    occ = occupancy(bookings)
    biz = dt.date(2026, 10, 22)

    # one date picker from the page, re-used with its own id
    m = re.search(r'<div class="dpk">.*?id="(f\d+)".*?</div>\s*</div>\s*</div>', src8, re.S)
    if not m:
        raise SystemExit("no date picker found")
    dpk_tpl = m.group(0).replace(m.group(1), "@@ID@@")
    if dpk_tpl.count('class="dpk-d"') != 31:
        raise SystemExit("date picker sample is not complete")

    pat = re.compile(r'<div class="card">\s*<div class="s-empty">\s*This booking is <strong>In house</strong>, so it cannot be modified\.\s*</div>\s*</div>')
    starts = [(x.start(), x.group(1)) for x in re.finditer(r'<div class="variant v-(FK\d+)">', src8)]
    done = [0]

    def repl(mt):
        fk = [f for p, f in starts if p < mt.start()][-1]
        b = bookings[fk]
        if b["status"] != "In house" or not b["nights"]:
            raise SystemExit(f"{fk}: unexpected data {b['status']}")
        done[0] += 1
        return build_panel(fk, b, occ, dpk_tpl, biz)

    new8 = pat.sub(repl, src8)

    # RS-07: a button on In-house bookings
    n7 = [0]
    for fk, b in bookings.items():
        if b["status"] != "In house":
            continue
        a = re.compile(r'(<div class="variant v-' + fk + r'">\s*<div class="bk-bar">\s*<span class="field__hint">Actions</span>)(\s*)')
        link = f'<a class="btn btn--primary" href="/reservation/rs-08-modify-reservation/#{fk}" data-leads-to="RS-08">Extend or modify</a>'
        src7, k = a.subn(lambda mt: mt.group(1) + mt.group(2) + link + mt.group(2), src7, count=1)
        n7[0] += k

    RS08.write_text(new8, encoding="utf-8", newline="")
    RS07.write_text(src7, encoding="utf-8", newline="")
    with open(CSS, "a", encoding="utf-8", newline="") as f:
        f.write(CSS_ADD)
    print("RS-08 panels:", done[0], "RS-07 buttons:", n7[0])


if __name__ == "__main__":
    main()
