import sys
sys.path.insert(0, r"C:\Users\prade\AppData\Local\Temp\claude\32055b4bb70b3c64\fcc29286-80be-4e9a-a7c3-377277f7bdfc\scratchpad")
from rskit import *

DAYS = ["Thu 22 Oct", "Fri 23 Oct", "Sat 24 Oct", "Sun 25 Oct", "Mon 26 Oct", "Tue 27 Oct", "Wed 28 Oct", "Thu 29 Oct", "Fri 30 Oct", "Sat 31 Oct",
        "Sun 1 Nov", "Mon 2 Nov", "Tue 3 Nov", "Wed 4 Nov"]
OOO = [1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0]
OTB = [62, 58, 51, 47, 44, 39, 36, 41, 52, 61, 49, 33, 29, 27]
NEW = [6, 4, 6, 3, 4, 2, 3, 2, 5, 7, 3, 3, 2, 1]
CAN = [2, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0]
P7 = [11, 9, 14, 8, 10, 6, 9, 7, 12, 15, 8, 9, 7, 5]
SDLY = [58, 55, 47, 50, 38, 40, 32, 37, 45, 55, 47, 28, 31, 22]
BUD = [64, 60, 56, 52, 48, 44, 44, 48, 56, 62, 54, 40, 36, 34]
ADR = [7950, 8020, 7840, 7760, 7710, 7690, 7900, 7880, 8150, 8420, 8100, 7600, 7550, 7480]
FC = [4, 6, 9, 12, 14, 16, 17, 18, 17, 15, 16, 18, 20, 22]
assert sum(OTB) == 629 and sum(n - c for n, c in zip(NEW, CAN)) == 39 and sum(P7) == 130 and sum(SDLY) == 585

def sg(n, suffix=""):
    return ("+" if n > 0 else ("−" if n < 0 else "±")) + str(abs(n)) + suffix

def cls_var(n):
    return "pu-up" if n > 0 else ("pu-dn" if n < 0 else "pu-eq")

def var_cell(n, suffix=""):
    return f'<span class="{cls_var(n)}">{sg(n, suffix)}</span>'

def occ_cell(p):
    return f'<span class="pu-occ"><i style="--w:{min(p, 100):.0f}%"></i><b>{p:.0f}%</b></span>'

rows = []
tot_sell = tot_otb = tot_new = tot_can = tot_p7 = tot_ly = 0
tot_rev = 0
for i, d in enumerate(DAYS):
    sell = 92 - OOO[i]
    net = NEW[i] - CAN[i]
    occ = OTB[i] / sell * 100
    bud_rooms = round(BUD[i] / 100 * sell)
    rev = OTB[i] * ADR[i]
    fc_occ = min(100, (OTB[i] + FC[i]) / sell * 100)
    rows.append([DAYS[i], str(sell), str(OTB[i]), occ_cell(occ), f"+{NEW[i]}", f"−{CAN[i]}" if CAN[i] else "0", var_cell(net), var_cell(P7[i]),
                 str(SDLY[i]), var_cell(OTB[i] - SDLY[i]), f"{BUD[i]}%", var_cell(round(occ - BUD[i]), " pts"), rupees(ADR[i]), rupees(rev), f"{fc_occ:.0f}%"])
    tot_sell += sell; tot_otb += OTB[i]; tot_new += NEW[i]; tot_can += CAN[i]; tot_p7 += P7[i]; tot_ly += SDLY[i]; tot_rev += rev
HEAD1 = ["Stay date", "Rooms to sell", "On the books", "Occupancy", "New (24 h)", "Cancelled (24 h)", "Net pick-up (24 h)", "Pick-up (7 days)",
         "Same date last year", "Vs last year", "Budget", "Vs budget", "ADR on books", "Revenue on books", "Forecast occupancy"]
rows.append(["<b>14 nights</b>", f"<b>{tot_sell}</b>", f"<b>{tot_otb}</b>", occ_cell(tot_otb / tot_sell * 100), f"<b>+{tot_new}</b>", f"<b>−{tot_can}</b>",
             var_cell(tot_new - tot_can), var_cell(tot_p7), f"<b>{tot_ly}</b>", var_cell(tot_otb - tot_ly), "–", "–",
             f"<b>{rupees(round(tot_rev / tot_otb))}</b>", f"<b>{rupees(tot_rev)}</b>", "–"])
t1 = table(HEAD1, rows, "Pick-up by stay date", numeric=(1, 2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14), cls="dt__table rep-table pu-t", hug=False)

# by room type
TYPES = [("GDLX · Garden Deluxe Room", 48, 296, 18, 61, 6980), ("PDLX · Pool Deluxe Room", 40, 289, 17, 58, 8420),
         ("DLXS · Deluxe Suite", 3, 25, 3, 7, 16750), ("PRMS · Premium Suite", 1, 19, 1, 4, 32000)]
assert sum(t[2] for t in TYPES) == 629
w = [t[2] * t[5] for t in TYPES]
tr = []
for t, wt in zip(TYPES, w):
    rev = round(tot_rev * wt / sum(w))
    nights_sell = t[1] * 14 - (4 if t[0].startswith("GDLX") else 0) - (2 if t[0].startswith("PDLX") else 0)
    tr.append([t[0], str(nights_sell), str(t[2]), occ_cell(t[2] / nights_sell * 100), var_cell(t[3]), var_cell(t[4]), rupees(round(rev / t[2])), rupees(rev), f"{rev / tot_rev * 100:.0f}%"])
t2 = table(["Room type", "Room nights to sell", "On the books", "Occupancy", "Pick-up (24 h)", "Pick-up (7 days)", "ADR", "Revenue on books", "Share of revenue"], tr,
           "Pick-up by room type", numeric=(1, 2, 4, 5, 6, 7, 8), cls="dt__table rep-table pu-t")

SRC = [("Aviv website and mobile app", 118, 9, 28, 8050, 5.0), ("Booking.com", 142, 11, 31, 7700, 9.4), ("Expedia", 61, 4, 12, 7950, 7.0),
       ("MakeMyTrip / Goibibo", 96, 6, 20, 7350, 8.5), ("Agoda", 44, 3, 9, 7500, 5.2), ("Corporate accounts", 83, 2, 14, 7100, 3.0),
       ("Travel agents", 52, 3, 11, 6900, 4.1), ("Phone, e-mail and walk-in", 33, 1, 5, 8300, 2.5)]
assert sum(s[1] for s in SRC) == 629 and sum(s[2] for s in SRC) == 39 and sum(s[3] for s in SRC) == 130
ws = [s[1] * s[4] for s in SRC]
sr = []
for s, wt in zip(SRC, ws):
    rev = round(tot_rev * wt / sum(ws))
    sr.append([s[0], str(s[1]), f"{s[1] / 629 * 100:.0f}%", var_cell(s[2]), var_cell(s[3]), rupees(round(rev / s[1])), rupees(rev), f"{s[5]:.1f}%"])
t3 = table(["Source / channel", "Room nights on the books", "Share", "Pick-up (24 h)", "Pick-up (7 days)", "ADR", "Revenue on books", "Cancelled (7 days)"], sr,
           "Pick-up by source and channel", numeric=(1, 2, 3, 4, 5, 6, 7), cls="dt__table rep-table pu-t")

AG = [("Cochin Marine Services Ltd", "Corporate", 41, 3, 9, 6600, 60), ("Malabar Spice Exports Pvt Ltd", "Corporate", 36, 2, 5, 6800, 50), ("Kerala Holidays & Tours", "Travel agent", 28, 2, 6, 6500, 40),
      ("Backwater Trails DMC", "Travel agent", 24, 1, 4, 6300, 30), ("Spice Route Travels", "Travel agent", 19, 0, 3, 6400, 30), ("Indus Corporate Travel", "Corporate", 17, 1, 2, 6900, 24),
      ("Cochin Port Authority", "Corporate", 12, 0, 1, 6200, 20), ("Muziris Biennale Foundation", "Corporate", 9, 0, 2, 6000, 10)]
ar = []
for a in AG:
    ar.append([a[0], a[1], str(a[2]), var_cell(a[3]), var_cell(a[4]), rupees(a[5]), rupees(a[2] * a[5]), f"{a[2] / a[6] * 100:.0f}% of {a[6]}"])
t4 = table(["Agent / corporate", "Type", "Room nights on the books", "Pick-up (24 h)", "Pick-up (7 days)", "Contract ADR", "Revenue on books", "Against room-night target"], ar,
           "Pick-up by agent and corporate", numeric=(2, 3, 4, 5, 6), cls="dt__table rep-table pu-t")

# pace
PACE = [("0 – 3 days before arrival", 168, 151), ("4 – 7 days", 121, 110), ("8 – 14 days", 134, 142), ("15 – 30 days", 98, 84), ("31 – 60 days", 71, 62), ("More than 60 days", 37, 36)]
assert sum(p[1] for p in PACE) == 629 and sum(p[2] for p in PACE) == 585
mx = max(max(p[1], p[2]) for p in PACE)
pace = ""
for lbl, a, b in PACE:
    pace += (f'<div class="pu-pace__row"><span class="pu-pace__l">{lbl}</span><div class="pu-pace__bars">'
             f'<div class="pu-bar pu-bar--now"><i style="--w:{a / mx * 100:.0f}%"></i><b>{a}</b></div>'
             f'<div class="pu-bar pu-bar--ly"><i style="--w:{b / mx * 100:.0f}%"></i><b>{b}</b></div></div><span class="{cls_var(a - b)} pu-pace__v">{sg(a - b)}</span></div>')
t5 = ('<div class="pu-pace" data-code="RS-27-pace"><div class="pu-pace__key"><span><i class="pu-k pu-k--now"></i>This year · room nights on the books</span>'
      '<span><i class="pu-k pu-k--ly"></i>Same dates last year</span></div>' + pace +
      '<p class="ra-rule">' + ic("info", 14) + 'Reads: of the 629 room nights booked for 22 Oct – 4 Nov, 168 were booked in the last 3 days before arrival. Last year the same dates had 151. Short-notice demand is stronger; 8 – 14 day bookings lag by 8 nights.</p></div>')

def panel(i, name, inner):
    return f'<section class="stabs__panel" data-code="RS-27-{i}" aria-label="{name}">{inner}</section>'

TABS = [("By stay date", t1), ("By room type", t2), ("By source / channel", t3), ("By agent / corporate", t4), ("Booking pace", t5)]
radios = "".join(f'<input type="radio" name="pu" id="pu-{i}"{" checked" if i == 1 else ""} aria-label="{n}">' for i, (n, _) in enumerate(TABS, 1))
labels = "".join(f'<label for="pu-{i}">{n}</label>' for i, (n, _) in enumerate(TABS, 1))
panels = "".join(panel(i, n, c) for i, (n, c) in enumerate(TABS, 1))
tabs_html = f'<div class="stabs">{radios}<div class="stabs__list" role="tablist">{labels}</div><div class="stabs__panels">{panels}</div></div>'

net24 = tot_new - tot_can
tl = tiles([("bed", "Room nights on the books", str(tot_otb)), ("trending-up", "Net pick-up · last 24 h", sg(net24)), ("calendar", "Pick-up · last 7 days", sg(tot_p7)),
            ("history", "Vs same dates last year", sg(tot_otb - tot_ly) + " rooms"), ("wallet", "Revenue on books", rupees(tot_rev))])

filters = hfilter("rs27-f", [
    ("calendar", "Stay from", "date", "pu-from", "2026-10-22"),
    ("calendar", "Stay to", "date", "pu-to", "2026-11-04"),
    ("history", "Pick-up since", "select", "pu-since", ["Yesterday (last 24 hours)", "Last 7 days", "Last 30 days", "A saved snapshot…"]),
    ("trending-up", "Compare with", "select", "pu-cmp", ["Same dates last year", "Budget", "Forecast", "Saved snapshot", "Nothing"]),
    ("bed", "Room type", "select", "pu-rt", ["ALL", "GDLX · Garden Deluxe", "PDLX · Pool Deluxe", "DLXS · Deluxe Suite", "PRMS · Premium Suite"]),
    ("globe", "Source / channel", "select", "pu-src", ["ALL"] + [s[0] for s in SRC]),
    ("users", "Agent / corporate", "select", "pu-ag", ["ALL"] + [a[0] for a in AG]),
    ("tag", "Segment", "select", "pu-sg", ["ALL", "Leisure (FIT)", "Corporate", "Group / conference", "Travel agent", "Online travel agency"]),
    ("utensils", "Meal plan", "select", "pu-ml", ["ALL", "EP", "CP", "MAP", "AP"]),
    ("percent", "Show", "select", "pu-show", ["Rooms", "Revenue", "Rooms and revenue"]),
])
actions = btn("Save snapshot", "#RS-27-snap", "camera") + btn("Print", "#", "printer") + btn("Export", "#RS-27-export", "download", primary=True)

snap = modal("RS-27-snap", "Save today's position as a snapshot", "Later you can compare any date with what was on the books today – a true pick-up, not an estimate.",
             '<label class="field"><span class="field__label">Snapshot name</span><input class="field__input" type="text" value="Thu 22 Oct 2026 · 09:42 · all stay dates"></label>'
             '<label class="field"><span class="field__label">Keep for</span><select class="field__input field__input--select"><option>90 days</option><option>1 year</option><option>Until I delete it</option></select></label>'
             '<p class="ra-rule">' + ic("info", 14) + 'The night audit also saves a snapshot every night at the close of the business day, so the last 24 hours are always available.</p>',
             '<a class="btn" href="#">Cancel</a><a class="btn btn--primary" href="#">' + ic("camera", 15) + 'Save snapshot</a>', "md")
exp = modal("RS-27-export", "Export pick-up performance", "Choose the stay dates, the view and what to compare with.",
            '<div class="s-grid2"><label class="field"><span class="field__label">Stay from</span><input class="field__input num" type="date" value="2026-10-22"></label>'
            '<label class="field"><span class="field__label">Stay to</span><input class="field__input num" type="date" value="2026-11-04"></label>'
            '<label class="field"><span class="field__label">View</span><select class="field__input field__input--select"><option>By stay date</option><option>By room type</option><option>By source / channel</option><option>By agent / corporate</option><option>Booking pace</option><option>All views (one sheet each)</option></select></label>'
            '<label class="field"><span class="field__label">Pick-up since</span><select class="field__input field__input--select"><option>Yesterday</option><option>Last 7 days</option><option>Last 30 days</option></select></label>'
            '<label class="field"><span class="field__label">Agent / corporate</span><select class="field__input field__input--select"><option>All</option>' + "".join(f"<option>{esc(a[0])}</option>" for a in AG) + '</select></label>'
            '<label class="field"><span class="field__label">Format</span><select class="field__input field__input--select"><option>Excel (.xlsx)</option><option>CSV</option><option>PDF</option></select></label></div>',
            '<a class="btn" href="#">Cancel</a><a class="btn btn--primary" href="#">' + ic("download", 15) + 'Export</a>', "md")

main = (
    header("RS-27", "Pick-up Performance", filters, actions, [("/reservation/rs-01-reservation-dashboard/", "Reservations")], "")
    + tl + tabs_html + snap + exp
    + helpbox("RS-27", "Shows how fast rooms are being booked for each future night: what is on the books, what was added or lost since yesterday or last week, and how that compares with last year and the budget.",
              'Reservations menu, <a href="/reservation/rs-21-reservation-reports/">RS-21</a> (Pickup report), <a href="/revenue-management/rv-01-revenue-dashboard/">RV-01</a>',
              '<a href="/reservation/rs-17-room-calendar-tape-chart/">RS-17</a>, <a href="/reservation/rs-04-availability-and-rate-search/">RS-04</a>, <a href="/reservation/rs-06-reservation-search-list/">RS-06</a>',
              "Static screen (HTML and CSS only). Pick-up = bookings made minus cancellations since the chosen time; the night audit saves the snapshot it compares with.")
)

css = """/* RS-27 Pick-up Performance – tables use the shared report table look; this file adds the occupancy bars and the booking-pace chart. */

.pu-t td, .pu-t th { white-space: nowrap; }
.pu-up { color: var(--st-ready); font-weight: 650; }
.pu-dn { color: var(--st-cancelled); font-weight: 650; }
.pu-eq { color: var(--ink-3); }

.pu-occ {
  position: relative;
  display: inline-grid;
  align-items: center;
  width: 108px;
  height: 20px;
  border-radius: 6px;
  background: var(--surface-2);
  box-shadow: inset 0 0 0 1px var(--line);
  overflow: hidden;
}
.pu-occ i {
  position: absolute;
  inset: 0 auto 0 0;
  width: var(--w);
  background: color-mix(in srgb, var(--br-500) 30%, var(--surface));
}
.pu-occ b { position: relative; padding-left: 8px; font-size: 12px; font-weight: 650; }

.pu-pace {
  display: grid;
  gap: 14px;
  padding: 18px 20px;
  border-radius: var(--r-lg);
  background: var(--surface);
  box-shadow: 0 0 0 1px var(--line), var(--sh-1);
}
.pu-pace__key { display: flex; flex-wrap: wrap; gap: 8px 22px; color: var(--ink-3); font-size: 12.5px; }
.pu-k { display: inline-block; width: 12px; height: 12px; margin-right: 8px; border-radius: 4px; vertical-align: -1px; }
.pu-k--now { background: var(--br-600); }
.pu-k--ly { background: rgb(var(--gold-rgb, 200 169 106) / 0.75); }
.pu-pace__row { display: grid; grid-template-columns: 200px minmax(0, 1fr) 56px; align-items: center; gap: 14px; }
.pu-pace__l { font-size: 13px; font-weight: 600; }
.pu-pace__bars { display: grid; gap: 4px; }
.pu-bar { position: relative; display: flex; align-items: center; height: 18px; }
.pu-bar i { display: block; width: var(--w); height: 100%; border-radius: 5px; }
.pu-bar--now i { background: var(--br-600); }
.pu-bar--ly i { background: rgb(var(--gold-rgb, 200 169 106) / 0.75); }
.pu-bar b { margin-left: 8px; font-size: 12px; font-weight: 650; }
.pu-pace__v { text-align: right; font-size: 13px; }
@media (max-width: 760px) {
  .pu-pace { padding: 14px; }
  .pu-pace__row { grid-template-columns: 1fr; gap: 4px; }
  .pu-pace__v { text-align: left; }
}
"""
make_page("RS-27", "Pick-up Performance", "rs-27-pick-up-performance", "rs-27-pick-up-performance", "RS-27", main, css)
print("RS-27 written")

p = ROOT / "reservation/rs-27-pick-up-performance/index.html"
t = p.read_text(encoding="utf-8")
t = t.replace('<table class="dt__table rep-table pu-t"><caption class="sr-only">Pick-up by stay date', '<table class="dt__table rep-table pu-t" data-nosort><caption class="sr-only">Pick-up by stay date')
p.write_text(t, encoding="utf-8", newline="")
