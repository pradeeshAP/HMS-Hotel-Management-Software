"""RS-11: every confirmation-type document lists each night with its rate + the total room rate.
Nights, rates and totals are read from RS-07, so the document ties to the booking total."""
import re
import sys
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from patch_rs08 import RS07, day, read_bookings, rupees, season  # noqa: E402

ROOT = Path(r"D:\PMS (OR) HMS\live screens")
PAGE = ROOT / "reservation/rs-11-confirmation-and-voucher/index.html"
CSS = ROOT / "reservation/rs-11-confirmation-and-voucher/rs-11-confirmation-and-voucher.css"
PANELS = ("RS-O02", "RS-O03", "RS-O04", "RS-O07")


def table(b, stats):
    kv = b["kv"]
    meal = kv.get("Meal plan", "CP")
    plan = kv.get("Rate plan", "").split(" – ")[0]
    rows, rate_sum, total_sum = [], Decimal(0), Decimal(0)
    for n in sorted(b["nights"], key=lambda x: (x["date"], x["room"])):
        rate_sum += n["rate"]
        total_sum += n["total"]
        gst = n["total"] - n["rate"]
        pct = round(gst / n["rate"] * 100) if n["rate"] else 0
        rows.append(f'<tr><td class="dt__td nw" data-label="Night" data-t>{day(n["date"])}</td>'
                    f'<td class="dt__td nw" data-label="Room">{n["room"]}</td>'
                    f'<td class="dt__td nw" data-label="Season · plan">{season(n["date"])} · {plan} · {meal}</td>'
                    f'<td class="dt__td dt__td--right num nw" data-label="Rate">{rupees(n["rate"])}</td>'
                    f'<td class="dt__td dt__td--right num nw" data-label="GST">{rupees(gst)} ({pct}%)</td>'
                    f'<td class="dt__td dt__td--right num nw" data-label="Night total">{rupees(n["total"])}</td></tr>')
    rows.append(f'<tr class="rs11-tot"><td class="dt__td" colspan="3" data-label="Total" data-t><strong>Total room rate · {len({n["date"] for n in b["nights"]})} night(s)</strong></td>'
                f'<td class="dt__td dt__td--right num nw" data-label="Rate"><strong>{rupees(rate_sum)}</strong></td>'
                f'<td class="dt__td dt__td--right num nw" data-label="GST"><strong>{rupees(total_sum - rate_sum)}</strong></td>'
                f'<td class="dt__td dt__td--right num nw" data-label="Night total"><strong>{rupees(total_sum)}</strong></td></tr>')
    other = b["total"] - total_sum
    if other > 0:
        stats["addons"] += 1
        rows.append('<tr><td class="dt__td" colspan="5" data-label="Item" data-t>Add-ons and transfers, with GST</td>'
                    f'<td class="dt__td dt__td--right num nw" data-label="Amount">{rupees(other)}</td></tr>')
    elif other < 0:
        stats["less"] += 1
        rows.append('<tr><td class="dt__td" colspan="5" data-label="Item" data-t>Discount and adjustments</td>'
                    f'<td class="dt__td dt__td--right num nw" data-label="Amount">−{rupees(-other)}</td></tr>')
    return ('<div class="rs11-nights" data-code="RS-11-nights"><h4 class="rs11-nights__t">Rate for each night</h4>'
            '<div class="s-scroll"><table class="dt__table dt--hug" data-nosort><caption class="sr-only">Rate for each night</caption>'
            '<thead><tr><th scope="col">Night</th><th scope="col">Room</th><th scope="col">Season · plan</th>'
            '<th scope="col" class="dt__th--right">Rate</th><th scope="col" class="dt__th--right">GST</th>'
            '<th scope="col" class="dt__th--right">Night total</th></tr></thead><tbody>' + "".join(rows) + '</tbody></table></div></div>')


def main():
    src = open(PAGE, encoding="utf-8", newline="").read()
    if 'data-code="RS-11-nights"' in src:
        raise SystemExit("already patched")
    bookings = read_bookings(open(RS07, encoding="utf-8", newline="").read())
    stats = {"docs": 0, "bookings": 0, "addons": 0, "less": 0, "skipped": []}
    parts = re.split(r'(?=<div class="variant v-FK\d+">)', src)
    for i, part in enumerate(parts):
        m = re.match(r'<div class="variant v-(FK\d+)">', part)
        if not m:
            continue
        fk = m.group(1)
        b = bookings.get(fk)
        if not b or not b["nights"]:
            stats["skipped"].append(fk)
            continue
        tbl = table(b, stats)
        changed = 0

        def add(mt):
            nonlocal changed
            changed += 1
            return mt.group(1) + tbl

        for code in PANELS:
            pat = re.compile(r'(<section class="stabs__panel" data-code="' + code + r'"[^>]*>\s*<div class="doc">.*?</dl>)', re.S)
            part = pat.sub(add, part, count=1)
        parts[i] = part
        stats["docs"] += changed
        stats["bookings"] += 1 if changed else 0
    PAGE.write_text("".join(parts), encoding="utf-8", newline="")
    with open(CSS, "a", encoding="utf-8", newline="") as f:
        f.write("""
/* Day-wise rates on the confirmation documents */
.rs11-nights { margin: 12px 0; }
.rs11-nights__t { margin: 0 0 6px; color: var(--ink); font-size: 13px; font-weight: 600; }
.rs11-tot > td { background: var(--surface-2); }
""")
    print(stats)


if __name__ == "__main__":
    main()
