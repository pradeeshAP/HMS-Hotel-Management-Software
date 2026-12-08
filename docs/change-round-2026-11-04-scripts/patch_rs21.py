import re, sys
sys.path.insert(0, r"C:\Users\prade\AppData\Local\Temp\claude\32055b4bb70b3c64\fcc29286-80be-4e9a-a7c3-377277f7bdfc\scratchpad")
from rskit import *

PAGE = ROOT / "reservation/rs-21-reservation-reports/index.html"
t = PAGE.read_text(encoding="utf-8")
if "RS-R23-tile" in t:
    print("already patched"); sys.exit(0)

# ------------------------------------------------------------------ helpers
PERIODS = ["Custom dates", "Today", "Tomorrow", "Yesterday", "This week", "Next 7 days", "Next 30 days", "This month", "Next month", "Last month", "This financial year"]

def fld(fid, label, kind="select", opts=None, value="", small=False):
    fw = ' data-fw="s"' if small else ""
    if kind == "date":
        ctl = f'<input class="field__input" id="{fid}" type="date" value="{value}" min="2018-04-01">'
    elif kind == "text":
        ctl = f'<input class="field__input" id="{fid}" type="text" placeholder="{esc(value)}">'
    else:
        o = "".join(f'<option{" selected" if i == 0 else ""}>{esc(x)}</option>' for i, x in enumerate(opts))
        ctl = f'<div class="field__wrap"><select class="field__input field__input--select" id="{fid}">{o}</select></div>'
    return f'<div class="field"{fw}><label class="field__label" for="{fid}">{label}</label>{ctl}</div>'

GO = ('<div class="rep-f2__go"><button class="btn btn--primary" type="button">' + ic("refresh", 15) + 'Run report</button>'
      '<button class="btn" type="button">' + ic("download", 15) + 'Excel</button><button class="btn" type="button">' + ic("printer", 15) + 'PDF</button></div>')

ROOMTYPES = ["All room types", "GDLX · Garden Deluxe Room", "PDLX · Pool Deluxe Room", "DLXS · Deluxe Suite", "PRMS · Premium Suite"]
AGENTS = ["All agents and corporates", "Cochin Marine Services Ltd", "Malabar Spice Exports Pvt Ltd", "Kerala Holidays & Tours", "Backwater Trails DMC"]

def sheet(code, title, cat, filters, body, summary=None):
    summ = ""
    if summary:
        summ = '<div class="rep-summary">' + "".join(f"<div><strong>{v}</strong><span>{l}</span></div>" for v, l in summary) + "</div>"
    return (f'<div class="modal modal--full" id="sheet-{code}" data-code="{code}" role="dialog" aria-modal="true" aria-labelledby="sheet-{code}-t">'
            f'<a class="modal__backdrop" href="#" aria-label="Close without saving" tabindex="-1"></a><div class="modal__box">'
            f'<div class="modal__head"><div><h2 class="modal__title" id="sheet-{code}-t">{title}</h2><p class="modal__desc">{cat} · {code}</p></div>'
            f'<a class="modal__close" href="#" aria-label="Close">{ic("x", 18)}</a></div>'
            f'<div class="modal__body"><div data-code="RS-21-2"><div class="rep-filters rep-f2">{filters}{GO}</div>{summ}'
            f'<section data-code="{code}">{body}</section></div></div>'
            f'<div class="modal__foot"><a class="btn" href="#RS-21a" data-opens="RS-21a">Schedule</a>'
            f'<button class="btn" type="button">{ic("printer", 16)}PDF</button><button class="btn btn--primary" type="button">{ic("download", 16)}Excel</button>'
            f'<a class="btn" href="#">Close</a></div></div></div>')

def period_from_to(p, f, to, fv, tv):
    return fld(p, "Period", opts=PERIODS) + fld(f, "From", "date", value=fv, small=True) + fld(to, "To", "date", value=tv, small=True)

def tbl(headers, rows, cap, num=(), nosort=False, grid=False):
    h = table(headers, rows, cap, numeric=num, cls="dt__table rep-table dt--hug")
    extra = (" data-nosort" if nosort else "") + (' data-mc="grid"' if grid else "")
    return h.replace('<table class="dt__table rep-table dt--hug">', '<table class="dt__table rep-table dt--hug"' + extra + ">", 1)

def cat_summary(rows, cols, cap):
    """rows: (type label, [values]) ; last row total"""
    out = []
    tot = [0] * len(cols)
    for lbl, vals in rows:
        out.append([lbl] + [str(v) if v else "–" for v in vals])
        tot = [a + b for a, b in zip(tot, vals)]
    out.append(["<b>Total</b>"] + [f"<b>{v}</b>" if v else "–" for v in tot])
    return tbl(["Category"] + cols, out, cap, num=tuple(range(1, len(cols) + 1)), nosort=True)

# ------------------------------------------------------------------ R10 cancellation / R11 no-show (all columns of the hotel's own report)
CAN = [
 ("FK10017","21 Oct 10:18","Sat 24 Oct",2,"GDLX",1,2,0,0,"Mon 26 Oct","Ms Anitha Pillai","BAR-CP","Regular",6820,"Booking.com","Found a better price",0,0,"Sneha J.","Guest cancelled on the extranet"),
 ("FK10049","21 Oct 14:02","Fri 23 Oct",3,"PDLX",1,2,0,0,"Mon 26 Oct","Mr Rohit Bansal","ADV15","Regular",8199,"Self booking","Found a better price",7558.95,0,"Rahul V.","Penalty as per policy: first night"),
 ("FK10062","21 Oct 16:45","Sun 25 Oct",2,"GDLX",1,2,0,0,"Tue 27 Oct","Mrs Fathima Beevi","BAR-CP","Aviv Club Silver",6820,"Aviv mobile app","Flight cancelled",0,9226.51,"Anita M.","Airline notice attached"),
 ("FK10087","21 Oct 18:20","Thu 22 Oct",4,"PDLX",1,1,0,0,"Mon 26 Oct","Mr Joseph Mathai","BAR-EP","Regular",8199,"Phone","Illness or emergency",10972.82,0.18,"Anita M.","Penalty 100% (inside 24 hours) – manager waived paise"),
 ("FK10113","22 Oct 08:05","Mon 26 Oct",2,"GDLX",1,2,0,0,"Wed 28 Oct","Dr Priya Menon","BAR-CP","Aviv Club Gold",6820,"Expedia","Found a better price",0,0,"Sneha J.",""),
 ("FK10126","22 Oct 08:41","Mon 26 Oct",1,"PDLX",1,1,0,0,"Tue 27 Oct","Mr Ashok Kumar","CORP-CP","Corporate",8199,"Cochin Marine Services Ltd","Found a better price",0,0,"Rahul V.",""),
 ("FK10131","22 Oct 09:12","Fri 30 Oct",3,"GDLX",2,3,0,1,"Mon 2 Nov","Mr Biju Thomas","BAR-CP","Regular",6820,"MakeMyTrip / Goibibo","Change of plans",0,10383,"Anita M.","Refund to the same card"),
 ("FK10158","22 Oct 09:30","Wed 28 Oct",2,"DLXS",1,2,0,0,"Fri 30 Oct","Mrs Lekha Nair","BAR-MAP","Aviv Club Gold",16500,"Self booking","Illness or emergency",0,0,"Sneha J.",""),
 ("FK10176","22 Oct 09:41","Sat 24 Oct",2,"GDLX",1,2,0,0,"Mon 26 Oct","Mr Sanjay Pillai","BAR-CP","Regular",6820,"Agoda","Change of plans",0,0,"Rahul V.",""),
 ("FK10210","22 Oct 09:55","Thu 5 Nov",3,"PDLX",1,2,0,0,"Sun 8 Nov","Ms Divya Chandran","ADV15","Regular",8199,"Self booking","Duplicate booking",0,10383,"Anita M.","Duplicate of FK10209 – refund in full"),
]
def can_rows():
    out = []
    for r in CAN:
        (bk, cd, arr, n, ty, rooms, ad, yo, ch, dep, g, plan, gc, tar, ag, reason, pen, ref, by, rem) = r
        adv = pen + ref
        out.append([f'<a class="fd-link" href="/reservation/rs-07-reservation-details/#{bk}" data-leads-to="RS-07">{bk}/1</a>', cd, arr, str(n), ty, str(rooms), f"{ad} / {yo} / {ch}", dep,
                    esc(g), plan, esc(gc), rupees(tar), esc(ag), rupees(adv) if adv else "–", f"RC-26-{bk[-4:]}" if adv else "–", "Card" if adv else "–",
                    reason, rupees(pen) if pen else "₹0", rupees(ref) if ref else "₹0", by, "–", esc(rem) if rem else "–"])
    return out
CAN_H = ["Booking no.", "Cancel date and time", "Arrival", "Nights", "Room type", "Rooms", "Pax adult / youth / child", "Departure", "Guest name", "Rate plan",
         "Guest class", "Tariff / night", "Agent", "Advance received", "Receipt no.", "Payment mode", "Reason", "Penalty", "Refund due", "Cancelled by", "Re-instated", "Remarks"]
def summary_by_type(data, idx_type=4, idx_rooms=5, idx_pax=(6, 7, 8)):
    types = {}
    for r in data:
        a = types.setdefault(r[idx_type], [0, 0, 0, 0, 0])
        dbl = 1 if (r[idx_pax[0]] + r[idx_pax[1]] + r[idx_pax[2]]) > 1 else 0
        a[0 if not dbl else 1] += r[idx_rooms]
        a[2] += r[idx_pax[0]]; a[3] += r[idx_pax[1]]; a[4] += r[idx_pax[2]]
    order = ["GDLX", "PDLX", "DLXS", "PRMS"]
    return [(f"{k} · {nm}", [types[k][0], types[k][1], types[k][0] + types[k][1], types[k][2], types[k][3], types[k][4]])
            for k, nm in zip(order, ["Garden Deluxe Room", "Pool Deluxe Room", "Deluxe Suite", "Premium Suite"]) if k in types]
SUMCOLS = ["Rooms (single)", "Rooms (double)", "Rooms total", "Adults", "Youth", "Child"]

def can_sheet_body():
    return (tbl(CAN_H, can_rows(), "Cancellation report", num=(3, 5, 11, 13, 17, 18), nosort=False) +
            '<h3 class="rep-sub">Summary by room type</h3>' + cat_summary(summary_by_type(CAN), SUMCOLS, "Cancelled rooms and guests by room type"))

NOS = [
 ("FK10003","20 Oct 00:39","Tue 20 Oct",2,"PDLX",1,2,0,0,"Thu 22 Oct","Ms Ayesha Patel","BAR-CP","Regular",8199,"Booking.com","Guest did not arrive",56071.24,"Night audit","Charged first night + tax; OTA prepaid"),
 ("FK10041","20 Oct 11:45","Tue 20 Oct",1,"GDLX",1,2,0,0,"Wed 21 Oct","Ms Anjali Mathew","BAR-CP","Regular",6820,"Booking.com","Guest did not arrive",7575.75,"Meera P.","No show – OTA, not charged (parity rule)"),
 ("FK10064","18 Oct 23:25","Sun 18 Oct",2,"GDLX",1,2,0,0,"Tue 20 Oct","Ms Fatima Al Mansoori","BAR-CP","Aviv Club Silver",6820,"Self booking","Guest did not arrive",9875.42,"Rahul V.","Guest called after midnight – no show posted"),
 ("FK10095","19 Oct 05:02","Mon 19 Oct",1,"PDLX",1,2,0,0,"Tue 20 Oct","Mr Jayan Das","ADV15","Regular",8199,"Self booking","Guest cancelled before arrival",20765.64,"Night audit","Advance forfeited as per policy"),
 ("FK10173","21 Oct 03:21","Wed 21 Oct",1,"GDLX",1,2,0,1,"Thu 22 Oct","Mrs Kavita Singh","BAR-CP","Regular",6820,"Expedia","No-show",9438.82,"Night audit","Child 1 – card on file charged"),
]
NOS_H = ["Booking no.", "No-show date and time", "Arrival", "Nights", "Room type", "Rooms", "Pax adult / youth / child", "Departure", "Guest name", "Rate plan", "Guest class",
         "Tariff / night", "Agent", "Reason", "No-show charge", "Marked by", "Re-instated", "Remarks"]
def nos_rows():
    out = []
    for r in NOS:
        (bk, nd, arr, n, ty, rooms, ad, yo, ch, dep, g, plan, gc, tar, ag, reason, charge, by, rem) = r
        out.append([f'<a class="fd-link" href="/reservation/rs-07-reservation-details/#{bk}" data-leads-to="RS-07">{bk}/1</a>', nd, arr, str(n), ty, str(rooms), f"{ad} / {yo} / {ch}", dep,
                    esc(g), plan, esc(gc), rupees(tar), esc(ag), reason, rupees(charge), by, "–", esc(rem)])
    return out
def nos_sheet_body():
    return (tbl(NOS_H, nos_rows(), "No-show report", num=(3, 5, 11, 14)) +
            '<h3 class="rep-sub">Summary by room type</h3>' + cat_summary(summary_by_type(NOS), SUMCOLS, "No-show rooms and guests by room type"))

# replace old tables
def replace_section(code, new_body):
    global t
    s = t.index(f'<section data-code="RS-{code}">')
    e = t.index("</section>", s) + len("</section>")
    t = t[:s] + f'<section data-code="RS-{code}">{new_body}</section>' + t[e:]
replace_section("R10", can_sheet_body())
replace_section("R11", nos_sheet_body())

# period lists: add the future choices to every sheet
old_p = "<option>Today</option><option>Yesterday</option><option>This week</option><option>This month</option>"
new_p = "<option>Today</option><option>Tomorrow</option><option>Yesterday</option><option>This week</option><option>Next 7 days</option><option>Next 30 days</option><option>This month</option><option>Next month</option>"
n_p = t.count(old_p)
t = t.replace(old_p, new_p)

# ------------------------------------------------------------------ new reports
sheets = []

# R23 availability chart
AV = {
 "Thu 22 Oct": [("GDLX · Garden Deluxe Room", 48, 1, [1, 3, 4], [0, 1, 1], [0, 0, 0], [9, 17, 26], 16, [0, 0, 0], [0, 0, 0], [0, 0, 0]),
                ("PDLX · Pool Deluxe Room", 40, 0, [4, 5, 9], [1, 0, 1], [0, 0, 0], [8, 12, 20], 10, [0, 0, 0], [0, 0, 0], [0, 0, 0]),
                ("DLXS · Deluxe Suite", 3, 0, [0, 0, 0], [0, 0, 0], [0, 0, 0], [0, 1, 1], 2, [0, 0, 0], [0, 0, 0], [0, 0, 0]),
                ("PRMS · Premium Suite", 1, 0, [0, 0, 0], [0, 0, 0], [0, 0, 0], [0, 0, 0], 1, [0, 0, 0], [0, 0, 0], [0, 0, 0])],
 "Fri 23 Oct": [("GDLX · Garden Deluxe Room", 48, 1, [0, 2, 2], [0, 0, 0], [0, 0, 0], [10, 18, 28], 17, [0, 0, 0], [0, 0, 0], [0, 0, 0]),
                ("PDLX · Pool Deluxe Room", 40, 0, [0, 0, 0], [0, 0, 0], [0, 0, 0], [9, 16, 25], 15, [0, 0, 0], [0, 0, 0], [0, 0, 0]),
                ("DLXS · Deluxe Suite", 3, 0, [0, 1, 1], [0, 0, 0], [0, 0, 0], [0, 1, 1], 1, [0, 0, 0], [0, 0, 0], [0, 0, 0]),
                ("PRMS · Premium Suite", 1, 0, [0, 1, 1], [0, 0, 0], [0, 0, 0], [0, 0, 0], 0, [0, 0, 0], [0, 0, 0], [0, 0, 0])],
}
AVH = ["Room category", "Physical", "Out of order", "Rooms to sell"]
for grp in ("Confirmed", "Tentative", "Overbooked", "Occupied"):
    AVH += [f"{grp} · Sgl", f"{grp} · Dbl", f"{grp} · Total"]
AVH += ["Rooms available"]
for grp in ("Hold", "Waitlist", "On request"):
    AVH += [f"{grp} · Sgl", f"{grp} · Dbl", f"{grp} · Total"]
def av_rows():
    out = []
    for day, rowsd in AV.items():
        out.append([f'<b class="rep-day">{day}</b>'] + [""] * (len(AVH) - 1))
        tot = None
        for (nm, phys, ooo, cf, tn, ov, oc, avl, hd, wl, rq) in rowsd:
            vals = [phys, ooo, phys - ooo] + cf + tn + ov + oc + [avl] + hd + wl + rq
            tot = vals if tot is None else [a + b for a, b in zip(tot, vals)]
            out.append([nm] + [str(v) if v else "0" for v in vals])
        out.append(["<b>Day total</b>"] + [f"<b>{v}</b>" for v in tot])
    return out
av_body = tbl(AVH, av_rows(), "Availability chart", num=tuple(range(1, len(AVH))), nosort=True, grid=True)
av_check = ('<p class="ra-rule">' + ic("info", 14) + 'Rooms available = rooms to sell − confirmed − tentative − occupied (over-booked rooms count as a negative). Waitlist and “on request” are shown only when the hotel allows over-booking (Setup → Inventory and Overbooking).</p>')
sheets.append(sheet("RS-R23", "Availability chart", "Operations",
    period_from_to("rf23p", "rf23f", "rf23t", "2026-10-22", "2026-10-23") + fld("rf23r", "Room type", opts=ROOMTYPES) + fld("rf23s", "Show", opts=["Day by day", "One line for the whole period"], small=True)
    + fld("rf23o", "Over-booking and waitlist", opts=["Show", "Hide"], small=True),
    av_body + av_check, [("91", "rooms to sell today"), ("29", "rooms available tonight"), ("2", "nights shown")]))

# R24 agent detail
AGD = [
 ("CMSL", "Cochin Marine Services Ltd", "Willingdon Island, Kochi 682003, Kerala", "Mr Ramesh Iyer", "Travel Desk Manager", "+91 484 266 0101", "travel@cmsl.example", "Corporate rate – Kochi", "Farah Khan", "32AABCC1234D1Z5", "Corporate", "Marine & shipping"),
 ("MSEP", "Malabar Spice Exports Pvt Ltd", "Mattancherry, Kochi 682002, Kerala", "Ms Latha Nambiar", "Admin Executive", "+91 484 222 4455", "admin@malabarspice.example", "Corporate rate – Kochi", "Farah Khan", "32AACCM5678E1Z2", "Corporate", "Trade & export"),
 ("KHT", "Kerala Holidays & Tours", "MG Road, Ernakulam 682016, Kerala", "Mr Binoy Joseph", "Reservations Head", "+91 484 235 7788", "res@keralaholidays.example", "Travel agent – contracted", "Farah Khan", "32AAFFK9012G1Z8", "Travel agent", "Inbound leisure"),
 ("BWT", "Backwater Trails DMC", "Fort Kochi, Kochi 682001, Kerala", "Ms Sheeba Paul", "Operations Manager", "+91 484 221 9090", "ops@backwatertrails.example", "Travel agent – contracted", "Farah Khan", "32AAJCB3344H1Z4", "Travel agent", "Inbound leisure"),
 ("CPA", "Cochin Port Authority", "Malabar Road, Willingdon Island 682009", "Mr Deepumon K", "PRO", "+91 484 266 8800", "pro@cochinport.example", "Government rate", "Meera Pillai", "32AAALC1134F1ZZ", "Corporate", "Government"),
 ("TCIL", "Travel Corporation (India) Ltd – Gurgaon", "Tower B, Delta Square, MG Road, Gurgaon 122001", "Mr Ashish Kaundal", "Contracting", "+91 124 470 3200", "contracts@tcil.example", "RSO Delhi NCR", "Suraj Narayan", "06AAACT6856C1ZF", "Travel agent", "Outbound / inbound"),
 ("CPHL", "Concept Hospitality Pvt Ltd", "ACME Plaza, Andheri East, Mumbai 400059", "Mr Pratesh Patil", "GM Operations", "+91 22 2242 6377", "reservations@concept.example", "Hotel Front Office / Reservations", "Front Office", "27AACCE1226H1Z0", "Corporate", "Group company"),
 ("BKG", "Booking.com", "Tower 3, Mumbai 400013", "Partner desk", "Account Manager", "+91 22 0000 0000", "partners@booking.example", "ONLINE PORTALS – OTA", "None", "27AAGCB2395A1ZX", "OTA", "Online travel agency"),
 ("EXP", "Expedia Online Travel Services India Pvt Ltd", "Plot C-70, G Block, BKC, Mumbai 400051", "Expedia sales", "Sales", "+91 22 2264 7222", "partners@expedia.example", "ONLINE PORTALS – OTA", "None", "27AABCE7443H1ZM", "OTA", "Online travel agency"),
 ("MMT", "MakeMyTrip (India) Pvt Ltd · MMT / Goibibo", "Epitome, Building 5, Gurugram 122002", "Shreya Razdan", "Booker", "+91 124 1800 1034", "partners@mmt.example", "OTA – DERBYSOFT", "None", "06AADCM5146R1ZZ", "OTA", "Online travel agency"),
]
AGH = ["Code", "Name", "Address", "Contact person", "Designation", "Contact no.", "E-mail", "Rate group", "Sales person", "GST no.", "Business source", "Market segment", "Status"]
ag_rows = []
for a in AGD:
    ag_rows.append([f"<b>{a[0]}</b>", esc(a[1]), esc(a[2]), esc(a[3]), esc(a[4]), a[5], a[6], esc(a[7]), esc(a[8]), a[9], a[10], a[11], pill("ready", "check-circle", "Contracted")])
ag_body = tbl(AGH, ag_rows, "Agent and company detail", nosort=False)
sheets.append(sheet("RS-R24", "Agent / company detail", "Sales",
    fld("rf24b", "Business source", opts=["ALL", "Corporate", "Travel agent", "OTA", "Direct", "Government"]) + fld("rf24m", "Market segment", opts=["ALL", "Leisure (FIT)", "Corporate", "Group / conference", "Online travel agency", "Government"])
    + fld("rf24x", "Status", opts=["Contracted", "Not contracted", "Blocked", "All"], small=True) + fld("rf24n", "Agent name", opts=["ALL"] + [a[1] for a in AGD])
    + fld("rf24g", "Rate group", opts=["ALL", "Corporate rate – Kochi", "Travel agent – contracted", "RSO Delhi NCR", "ONLINE PORTALS – OTA", "Government rate"]) + fld("rf24s", "Sales person", opts=["ALL", "Farah Khan", "Meera Pillai", "Suraj Narayan", "Front Office"]),
    ag_body, [(str(len(AGD)), "contracted agents shown"), ("4", "rate groups"), ("22 Oct", "business date")]))

# R25 out of order
OOO = [
 ("214", "GDLX", "21 Oct 2026 11:05", "26 Oct 2026 12:00", "Out of order", "Repair – AC compressor failed; room too warm", "OOO-2026-031", "4 nights", "None", "Sunita Rao · approved Vikram N."),
 ("411", "PDLX", "26 Oct 2026 12:00", "28 Oct 2026 12:00", "Out of order · scheduled", "Painting – wall stain behind the bed", "OOO-2026-032", "2 nights", "None", "Joseph Paul · approved Meera P."),
 ("117", "GDLX", "14 Oct 2026 09:00", "17 Oct 2026 11:20", "Returned to service", "Water leakage – ceiling leak from the AC drain", "OOO-2026-029", "3 nights", "None", "Sunita Rao · approved Meera P."),
]
OOH = ["Room no.", "Room category", "From date", "To date", "Status", "Remarks / reason", "Record no.", "Nights lost", "Reservations affected", "Raised / approved by"]
oo_rows = [[f"<b>{r[0]}</b>", r[1], r[2], r[3], pill("ooo" if r[4].startswith("Out") else "ready", "wrench" if r[4].startswith("Out") else "check-circle", r[4]), esc(r[5]), r[6], r[7], r[8], esc(r[9])] for r in OOO]
sheets.append(sheet("RS-R25", "Out of order rooms", "Operations",
    period_from_to("rf25p", "rf25f", "rf25t", "2026-10-01", "2026-10-31") + fld("rf25r", "Room type", opts=ROOMTYPES) + fld("rf25s", "Status", opts=["All", "Out of order now", "Scheduled", "Returned to service"], small=True)
    + fld("rf25z", "Reason", opts=["All reasons", "Repair", "Painting", "Water leakage", "Renovation"]),
    tbl(OOH, oo_rows, "Out of order report", num=(), nosort=False), [("2", "rooms out of order or scheduled"), ("6", "room nights lost"), ("22 Oct", "business date")]))

# R26 out of service
OOS = [
 ("513", "PDLX", "22 Oct 2026 08:30", "22 Oct 2026 16:00", "Out of service", "Deep cleaning – carpet shampoo, drying", "OOS-2026-058", "Same day"),
 ("309", "GDLX", "23 Oct 2026 10:00", "23 Oct 2026 14:00", "Out of service · scheduled", "Deep cleaning – carpet shampoo", "OOS-2026-059", "Same day"),
 ("515", "DLXS", "20 Oct 2026 09:00", "20 Oct 2026 13:00", "Returned to service", "Pest control – ants near the pantry", "OOS-2026-056", "Same day"),
 ("402", "PDLX", "19 Oct 2026 10:00", "19 Oct 2026 12:30", "Returned to service", "Electrical – bedside panel replaced", "OOS-2026-055", "Same day"),
 ("308", "GDLX", "09 Oct 2026 10:00", "09 Oct 2026 15:00", "Returned to service", "Repair – bathroom grout re-sealed", "OOS-2026-041", "Same day"),
]
OSH = ["Room no.", "Room category", "From date", "To date", "Status", "Remarks / reason", "Record no.", "Duration"]
os_rows = [[f"<b>{r[0]}</b>", r[1], r[2], r[3], pill("tentative" if "Out" in r[4] else "ready", "pause" if "Out" in r[4] else "check-circle", r[4]), esc(r[5]), r[6], r[7]] for r in OOS]
sheets.append(sheet("RS-R26", "Out of service rooms", "Operations",
    period_from_to("rf26p", "rf26f", "rf26t", "2026-10-01", "2026-10-31") + fld("rf26r", "Room type", opts=ROOMTYPES) + fld("rf26s", "Status", opts=["All", "Out of service now", "Scheduled", "Returned to service"], small=True),
    tbl(OSH, os_rows, "Out of service report"), [("1", "room out of service today"), ("1", "scheduled"), ("22 Oct", "business date")]))

# R27 occupancy status report
OC = [
 ("22-10-2026", 4, "26-10-2026", "PDLX", 1, "1 / 0 / 0", "CONF", "FK10006/1", "Arr", "Mr Ravi Kapoor / Booking.com", "BAR-CP", "₹43,277.68", "RC-26-0412", ""),
 ("22-10-2026", 2, "24-10-2026", "GDLX", 1, "2 / 0 / 0", "CONF", "FK10015/1", "Arr", "Mr Dileep Kurian / Booking.com", "BAR-CP", "–", "–", ""),
 ("22-10-2026", 5, "27-10-2026", "PDLX", 1, "1 / 0 / 0", "CONF", "FK10022/1", "Arr", "Ms Lakshmi Mathew / Email", "BAR-EP", "₹41,409.04", "RC-26-0418", "Anniversary – cake"),
 ("22-10-2026", 5, "27-10-2026", "GDLX", 1, "2 / 0 / 0", "CONF", "FK10034/1", "Arr", "Ms Pooja Naidu / Cochin Marine Services Ltd", "CORP-MAP", "–", "–", "Company bill"),
 ("22-10-2026", 1, "23-10-2026", "PDLX", 3, "6 / 0 / 3", "CONF", "FK10039/1", "Arr", "Mr Dileep Panicker / Expedia", "BAR-CP", "₹33,980.46", "RC-26-0419", "3 rooms, same floor"),
 ("22-10-2026", 5, "27-10-2026", "PDLX", 1, "2 / 0 / 0", "314", "FK10067/1", "Arr", "Mr Lukas Keller / Self booking", "BAR-CP", "₹52,032.10", "RC-26-0409", "VIP"),
 ("19-10-2026", 6, "25-10-2026", "GDLX", 1, "2 / 0 / 0", "108", "FK10074/1", "Occ", "Mrs Shruti Shetty / Aviv mobile app", "BAR-CP", "₹28,536.99", "RC-26-0377", ""),
 ("20-10-2026", 6, "26-10-2026", "PDLX", 1, "1 / 0 / 0", "401", "FK10197/1", "Occ", "Mr Rahul Philip / Phone", "BAR-EP", "₹38,699.28", "RC-26-0391", ""),
 ("21-10-2026", 3, "24-10-2026", "GDLX", 1, "2 / 0 / 0", "203", "FK10184/1", "Occ", "Mr Suresh Pai / MakeMyTrip / Goibibo", "BAR-CP", "₹15,000.00", "RC-26-0399", ""),
 ("20-10-2026", 4, "24-10-2026", "PDLX", 1, "2 / 0 / 1", "507", "FK10169/1", "Occ", "Dr Elena Rossi / Booking.com", "BAR-MAP", "–", "–", "Extra bed"),
]
OCH = ["Arrival date", "Nights", "Departure date", "Room type", "Rooms", "Pax adult / youth / child", "Status / room no.", "Ref. no. / invoice", "State", "Guest / company", "Rate plan", "Advance received", "Receipt no.", "Remarks"]
oc_rows = [[r[0], str(r[1]), r[2], r[3], str(r[4]), r[5], r[6], f'<a class="fd-link" href="/reservation/rs-07-reservation-details/#{r[7][:8]}" data-leads-to="RS-07">{r[7]}</a>', pill("occupied" if r[8] == "Occ" else "ready", "bed" if r[8] == "Occ" else "log-in", "In house" if r[8] == "Occ" else "Arrival"), esc(r[9]), r[10], r[11], r[12], esc(r[13]) if r[13] else "–"] for r in OC]
oc_tot = tbl(["Date", "Physical (total)", "Confirmed · Sgl", "Confirmed · Dbl", "Confirmed · Total", "Occupied · Sgl", "Occupied · Dbl", "Occupied · Total", "Available (total)", "Hold (total)", "Wait (total)", "Confirmed + hold"],
             [["22-10-2026", "92", "5", "8", "13", "17", "30", "47", "29", "0", "0", "13"]], "Occupancy totals for the day", num=tuple(range(1, 12)), nosort=True)
sheets.append(sheet("RS-R27", "Occupancy status report", "Operations",
    period_from_to("rf27p", "rf27f", "rf27t", "2026-10-22", "2026-10-22") + fld("rf27r", "Room type", opts=ROOMTYPES) + fld("rf27s", "State", opts=["Arrivals and in house", "Arrivals only", "In house only"], small=True)
    + fld("rf27a", "Agent / corporate", opts=AGENTS) + fld("rf27m", "Meal plan", opts=["ALL", "EP", "CP", "MAP", "AP"], small=True),
    tbl(OCH, oc_rows, "Occupancy status report", num=(1, 4), nosort=False) + '<h3 class="rep-sub">Day totals</h3>' + oc_tot,
    [("10", "bookings listed"), ("47", "rooms occupied"), ("76%", "occupancy tonight")]))

# ------------------------------------------------------------------ tiles in the library
NEW = [
 ("RS-R23", "calendar-range", "Availability chart", "Rooms to sell, confirmed, tentative, occupied, on hold and waitlisted per room type and day.", "91", "rooms to sell today", ["RS-21-1", "RS-21-1-operations"], "Availability chart"),
 ("RS-R24", "briefcase", "Agent / company detail", "Every contracted agent and corporate: contact, rate group, sales person, GST and code.", str(len(AGD)), "contracted shown", ["RS-21-1", "RS-21-1-sales"], "Agent / company detail"),
 ("RS-R25", "wrench", "Out of order rooms", "Rooms taken out of the inventory with dates, reason and nights lost.", "2", "rooms", ["RS-21-1", "RS-21-1-operations"], "Out of order rooms"),
 ("RS-R26", "pause", "Out of service rooms", "Rooms held back for cleaning or small repairs for a few hours or days.", "1", "room today", ["RS-21-1", "RS-21-1-operations"], "Out of service rooms"),
 ("RS-R27", "bed", "Occupancy status report", "Arrivals and in-house guests with room, plan, advance and the day's totals.", "47", "rooms occupied", ["RS-21-1", "RS-21-1-operations"], "Occupancy status report"),
]
def tile(code, icon, name, blurb, fig, figl):
    return (f'<article class="rep-row" data-code="{code}-tile"><span class="rep-row__icon">{ic(icon, 18)}</span>'
            f'<div class="rep-row__main"><h3 class="rep-row__name">{name}</h3><p class="rep-row__blurb">{blurb}</p></div>'
            f'<span class="code-chip">{code}</span><div class="rep-row__fig"><strong>{fig}</strong><span>{figl}</span></div>'
            f'<div class="rep-row__act"><a class="btn btn--primary" href="#sheet-{code}" data-opens="{code}">Open</a>'
            f'<a class="btn" href="#RS-21a" data-opens="RS-21a">Schedule</a></div></article>')

def list_end(panel_code):
    s = t.index(f'<section class="stabs__panel" data-code="{panel_code}"')
    l = t.index('<div class="rep-list"', s)
    depth = 0
    for m in re.finditer(r"<div\b|</div>", t[l:]):
        depth += 1 if m.group().startswith("<div") else -1
        if depth == 0:
            return l + m.start()
    raise SystemExit("no end")

by_panel = {}
for code, icon, name, blurb, fig, figl, panels, _ in NEW:
    for p in panels:
        by_panel.setdefault(p, []).append(tile(code, icon, name, blurb, fig, figl))
for p, tl in by_panel.items():
    pos = list_end(p)
    t = t[:pos] + "".join(tl) + t[pos:]

# counts
t = t.replace('<label for="rp-1">All reports<span class="stabs__n">22</span></label>', '<label for="rp-1">All reports<span class="stabs__n">27</span></label>')
t = t.replace('<label for="rp-2">Operations<span class="stabs__n">4</span></label>', '<label for="rp-2">Operations<span class="stabs__n">8</span></label>')
t = t.replace('<label for="rp-4">Sales<span class="stabs__n">5</span></label>', '<label for="rp-4">Sales<span class="stabs__n">6</span></label>')
dl = "".join(f'<option value="{n[2]}">{n[0].replace("RS-R", "RS-R")}</option>' for n in NEW)
t = t.replace('<option value="Channel booking report">RS-R22</option>', '<option value="Channel booking report">RS-R22</option>' + dl)

# sheets before the help box
hb = t.index("<!-- Help box")
t = t[:hb] + "".join(sheets) + t[hb:]

# separate sections strip (after the glance tiles)
strip = ('<section class="rep-sections" data-code="RS-21-sections" aria-label="Separate sections">'
         '<a class="rep-sec" href="/reservation/rs-27-pick-up-performance/" data-leads-to="RS-27"><span class="rep-sec__ic">' + ic("trending-up", 20) + '</span><span><strong>Pick-up performance</strong><small>Rooms booked since yesterday or last week, against last year and budget</small></span></a>'
         '<a class="rep-sec" href="/reservation/rs-26-expected-arrivals/" data-leads-to="RS-26"><span class="rep-sec__ic">' + ic("log-in", 20) + '</span><span><strong>Expected arrival list</strong><small>Who arrives on any dates, with room, ETA, plan and balance</small></span></a>'
         '<a class="rep-sec" href="/reservation/rs-25-room-allocation/" data-leads-to="RS-25"><span class="rep-sec__ic">' + ic("door-open", 20) + '</span><span><strong>Room allocation</strong><small>Give arrivals a room before they reach the hotel</small></span></a></section>')
marker = '<div class="stabs">\n            <input type="radio" name="rp" id="rp-1"'
assert marker in t, "marker missing"
t = t.replace(marker, strip + "\n          " + marker, 1)

PAGE.write_text(t, encoding="utf-8", newline="")
print("RS-21 patched; period lists updated:", n_p)

css_add = """

/* ── 2026-11-04: separate sections strip + report sheet extras ── */
.rep-sections {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 12px;
  margin-bottom: 14px;
}
.rep-sec {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px 14px;
  border-radius: var(--r-lg);
  background: var(--surface);
  box-shadow: 0 0 0 1px var(--line), var(--sh-1);
  color: var(--ink);
  text-decoration: none;
  transition: transform var(--t-fast), box-shadow var(--t-fast);
}
.rep-sec:hover { transform: translateY(-2px); box-shadow: 0 0 0 1px var(--br-500), var(--sh-2); }
.rep-sec__ic {
  display: grid;
  flex: none;
  place-items: center;
  width: 40px;
  height: 40px;
  border-radius: 12px;
  background: color-mix(in srgb, var(--br-500) 14%, var(--surface));
  color: var(--br-600);
}
.rep-sec strong { display: block; font-size: 14px; }
.rep-sec small { display: block; margin-top: 2px; color: var(--ink-3); font-size: 12px; line-height: 1.4; }
.rep-sub { margin: 18px 0 8px; font-family: var(--font-display); font-size: 16px; font-weight: 500; }
.rep-day { font-family: var(--font-display); font-size: 15px; }
.rep-table td, .rep-table th { white-space: nowrap; }
@media (max-width: 1024px) { .rep-sections { grid-template-columns: 1fr; } }
"""
css = ROOT / "reservation/rs-21-reservation-reports/rs-21-reservation-reports.css"
c = css.read_text(encoding="utf-8")
if "rep-sections" not in c:
    css.write_text(c + css_add, encoding="utf-8", newline="")
