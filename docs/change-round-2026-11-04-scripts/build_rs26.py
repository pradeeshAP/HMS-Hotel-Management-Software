import re, sys
sys.path.insert(0, r"C:\Users\prade\AppData\Local\Temp\claude\32055b4bb70b3c64\fcc29286-80be-4e9a-a7c3-377277f7bdfc\scratchpad")
from rskit import *

def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

# (booking, guest, type, rooms, room, adults, youth, child, arrival day, eta, nights, plan, meal, tariff/night, agent, class, status, advance, balance, request)
R = [
 ("FK10006","Mr Ravi Kapoor","PDLX",1,"505",1,0,0,22,"09:15",4,"BAR-CP","CP",8199,"Booking.com","Aviv Club Silver","Guaranteed",43277.68,0,"Early arrival – room by 09:00"),
 ("FK10015","Mr Dileep Kurian","GDLX",1,"",2,0,0,22,"13:30",2,"BAR-CP","CP",6820,"Booking.com","Regular","Confirmed",0,24400.04,""),
 ("FK10022","Ms Lakshmi Mathew","PDLX",1,"",1,0,0,22,"15:00",5,"BAR-EP","EP",8199,"Email","Aviv Club Gold","Guaranteed",41409.04,0,"Anniversary – cake"),
 ("FK10034","Ms Pooja Naidu","GDLX",1,"106",2,0,0,22,"11:00",5,"CORP-MAP","MAP",6820,"Cochin Marine Services Ltd","Corporate","Guaranteed",0,35812.35,"Company bill – room and breakfast"),
 ("FK10039","Mr Dileep Panicker","PDLX",3,"",6,0,3,22,"16:45",1,"BAR-CP","CP",8199,"Expedia","Regular","Guaranteed",33980.46,0,"3 rooms on one floor"),
 ("FK10067","Mr Lukas Keller","PDLX",1,"314",2,0,0,22,"12:30",5,"BAR-CP","CP",9150,"Self booking","VIP","Confirmed",52032.10,0,"VIP welcome – fruit basket"),
 ("FK10096","Mr Hans Mueller","GDLX",2,"302, 111",3,0,1,22,"14:00",2,"BAR-CP","CP",6820,"Phone","Regular","Confirmed",41533.28,0,"Family – adjoining rooms"),
 ("FK10121","Ms Noura Al Saud","GDLX",1,"",2,0,0,22,"18:00",5,"BAR-MAP","MAP",6820,"Aviv mobile app","VIP","Tentative",0,42608.15,"Halal meals; late arrival"),
 ("FK10146","Mr Ganesh Malhotra","PDLX",1,"",1,0,0,22,"20:00",3,"CORP-CP","CP",8199,"Malabar Spice Exports Pvt Ltd","Corporate","Tentative",0,50368.30,""),
 ("FK10089","Dr Shruti Mehta","PDLX",1,"",1,0,0,22,"10:20",4,"BAR-CP","CP",8199,"MakeMyTrip / Goibibo","Regular","Guaranteed",32666.46,0,""),
 ("FK10201","Mr Karthik Joshi","PDLX",1,"512",1,0,0,22,"11:30",2,"BAR-CP","CP",8199,"Aviv mobile app","Aviv Club Silver","Guaranteed",21001.64,0,"Pool view"),
 ("FK10216","Mrs Swathi Shah","PDLX",1,"",2,0,0,22,"14:15",1,"BAR-CP","CP",8199,"Booking.com","Regular","Guaranteed",10028.82,0,""),
 ("FK10231","Mr Anil Varghese","GDLX",1,"",2,0,1,23,"13:00",3,"ADV15","CP",6820,"Self booking","Aviv Club Platinum","Confirmed",18420.00,2500,"Extra bed booked"),
 ("FK10233","Mrs Radhika Menon","GDLX",1,"118",2,0,0,23,"15:00",2,"BAR-CP","CP",6820,"Agoda","Regular","Guaranteed",14320.00,0,""),
 ("FK10240","Mr Vikram Rao","DLXS",1,"516",2,0,0,23,"16:30",2,"BAR-EP","EP",16500,"Phone","Aviv Club Gold","Confirmed",15000,19510.00,"Suite – 516 needs a move"),
 ("FK10244","Ms Meera Nambiar","PRMS",1,"",2,0,0,23,"11:45",3,"BAR-MAP","MAP",32000,"Self booking","VIP","Guaranteed",50000,57080.00,"GM's guest – flowers"),
 ("FK10251","Mr Thomas Abraham","GDLX",1,"",2,1,0,24,"12:00",2,"BAR-CP","CP",6820,"Aviv website","Regular","Confirmed",0,15290.00,""),
 ("FK10257","Mrs Sheela George","PDLX",2,"",4,0,0,24,"17:30",3,"ADV15","CP",8199,"Kerala Holidays & Tours","Regular","Guaranteed",25000,38420.00,"Travel agent voucher TV-4471"),
 ("FK10262","Mr Arjun Nair","GDLX",1,"",1,0,0,24,"19:00",1,"CORP-CP","CP",6820,"Cochin Marine Services Ltd","Corporate","Confirmed",0,7160.00,""),
 ("FK10270","Dr Anita Rao","PDLX",1,"",2,0,0,25,"14:00",4,"BAR-MAP","MAP",8199,"Aviv mobile app","Aviv Club Gold","Guaranteed",34000,0,"Late check-out requested"),
 ("FK10274","Mr James Whitfield","DLXS",1,"",2,0,0,25,"21:30",3,"BAR-EP","EP",16500,"Expedia","Regular","Confirmed",0,51975.00,"Late arrival – flight 21:10"),
]
DAYS = {22: "Thu 22 Oct", 23: "Fri 23 Oct", 24: "Sat 24 Oct", 25: "Sun 25 Oct"}
ST = {"Guaranteed": ("ready", "shield-check"), "Confirmed": ("occupied", "check-circle"), "Tentative": ("tentative", "clock")}
AGENTS = sorted({r[14] for r in R})
CLASSES = sorted({r[15] for r in R})

def dep(d, n):
    x = d + n
    return f"{x} Oct" if x <= 31 else f"{x-31} Nov"

HEAD = ["Booking no.", "Guest name", "Room type", "Rooms", "Room no.", "Adults", "Youth", "Child", "Arrival", "ETA", "Departure", "Nights",
        "Rate plan", "Meal", "Tariff / night", "Agent / corporate", "Guest class", "Status", "Advance received", "Balance", "Special requests"]
rows = []
for r in R:
    (bk, g, ty, rooms, room, ad, yo, ch, d, eta, n, plan, meal, tar, ag, gc, st, adv, bal, req) = r
    cls = f"ea-{d} rt-{ty} ag-{slug(ag)} gc-{slug(gc)} st-{slug(st)} al-{'yes' if room else 'no'}"
    kind, icon = ST[st]
    roomcell = (f'<span class="arl-rms"><span class="fd-rm fd-rm--OC">{room}</span></span>' if room else '<a class="arl-assign" href="/reservation/rs-25-room-allocation/" data-leads-to="RS-25">' + ic("plus", 13) + 'Allocate</a>')
    cells = [f'<a class="fd-link" href="/reservation/rs-07-reservation-details/#{bk}" data-leads-to="RS-07">{bk}/1</a>',
             f'<a class="fd-link" href="/reservation/rs-18-guest-profile/" data-leads-to="RS-18">{esc(g)}</a>' + (' <span class="arl-mk arl-mk--vip">VIP</span>' if gc == "VIP" else ""),
             ty, str(rooms), roomcell, str(ad), str(yo), str(ch), DAYS[d], eta, dep(d, n), str(n), plan, meal, rupees(tar) + " <small>++</small>",
             f'<span class="arl-ag">{esc(ag)}</span>', esc(gc), pill(kind, icon, st), rupees(adv) if adv else "–", rupees(bal) if bal else "–", esc(req) if req else "–"]
    rows.append((cls, cells))

th = "".join(f'<th scope="col"{" class=" + chr(34) + "arl-bk" + chr(34) if i == 0 else ""}>{h}</th>' for i, h in enumerate(HEAD))
NUM = {3, 5, 6, 7, 11, 14, 18, 19}
body = ""
for cls, cells in rows:
    tds = ""
    for i, c in enumerate(cells):
        k = ["dt__td"]
        if i == 0: k.append("arl-bk")
        if i == 1: k.append("arl-gn")
        if i in NUM: k.append("dt__td--right")
        tds += f'<td class="{" ".join(k)}" data-label="{HEAD[i]}">{c}</td>'
    body += f'<tr class="{cls}">{tds}</tr>\n'
table_html = f'<table class="dt__table arl-t" data-code="RS-26-table"><caption class="sr-only">Expected arrivals</caption><thead><tr>{th}</tr></thead><tbody>\n{body}</tbody></table>'

# summary by room type
def agg(key):
    out = {}
    for r in R:
        k = key(r)
        a = out.setdefault(k, [0, 0, 0, 0, 0, 0.0])
        a[0] += 1; a[1] += r[3]; a[2] += r[5]; a[3] += r[6]; a[4] += r[7]; a[5] += r[17]
    return out
by_t = agg(lambda r: r[2])
sum_rows = []
names = {"GDLX": "GDLX · Garden Deluxe Room", "PDLX": "PDLX · Pool Deluxe Room", "DLXS": "DLXS · Deluxe Suite", "PRMS": "PRMS · Premium Suite"}
tot = [0, 0, 0, 0, 0, 0.0]
for t in ("GDLX", "PDLX", "DLXS", "PRMS"):
    a = by_t[t]
    sum_rows.append([names[t], str(a[0]), str(a[1]), str(a[2]), str(a[3]), str(a[4]), rupees(a[5])])
    tot = [x + y for x, y in zip(tot, a)]
sum_rows.append([f"<b>Total</b>", f"<b>{tot[0]}</b>", f"<b>{tot[1]}</b>", f"<b>{tot[2]}</b>", f"<b>{tot[3]}</b>", f"<b>{tot[4]}</b>", f"<b>{rupees(tot[5])}</b>"])
sum_tbl = table(["Room type", "Bookings", "Rooms", "Adults", "Youth", "Child", "Advance received"], sum_rows, "Expected arrivals by room type", numeric=(1, 2, 3, 4, 5, 6), cls="dt__table dt--hug ea-sum")
by_s = {}
for r in R:
    by_s.setdefault(r[16], [0, 0])
    by_s[r[16]][0] += 1; by_s[r[16]][1] += r[3]
st_rows = [[pill(*ST[k], k), str(v[0]), str(v[1])] for k, v in by_s.items()]
st_tbl = table(["Status", "Bookings", "Rooms"], st_rows, "Expected arrivals by status", numeric=(1, 2), cls="dt__table dt--hug ea-sum", first_title=False)

filters = hfilter("rs26-f", [
    ("calendar", "Arrival from", "date", "ea-from", "2026-10-22"),
    ("calendar", "Arrival to", "date", "ea-to", "2026-10-25"),
    ("calendar-range", "Show day", "select", "ea-day", ["All days", "Thu 22 Oct", "Fri 23 Oct", "Sat 24 Oct", "Sun 25 Oct"]),
    ("shield-check", "Booking status", "select", "ea-st", ["All statuses", "Guaranteed", "Confirmed", "Tentative"]),
    ("bed", "Room type", "select", "ea-rt", ["ALL", "GDLX · Garden Deluxe", "PDLX · Pool Deluxe", "DLXS · Deluxe Suite", "PRMS · Premium Suite"]),
    ("users", "Agent / corporate", "select", "ea-ag", ["ALL"] + AGENTS),
    ("star", "Guest class", "select", "ea-gc", ["ALL"] + CLASSES),
    ("door-open", "Room allocation", "select", "ea-al", ["ALL", "Allocated", "Not allocated"]),
    ("utensils", "Meal plan", "select", "ea-ml", ["ALL", "EP", "CP", "MAP", "AP"]),
    ("globe", "Source", "select", "ea-src", ["ALL", "Direct (phone, email, walk-in)", "Aviv mobile app / website", "OTA", "Travel agent", "Corporate"]),
])

actions = (btn("Print", "#RS-26-print", "printer") + btn("Export", "#RS-26-export", "download") +
           btn("Room allocation", "/reservation/rs-25-room-allocation/", "door-open", primary=True, extra=' data-leads-to="RS-25"'))

day_tabs = ""  # day filtering is in the filter drawer; summary below
export_body = (
    '<div class="s-grid2">'
    '<label class="field"><span class="field__label">Arrival from</span><input class="field__input num" type="date" value="2026-10-22"></label>'
    '<label class="field"><span class="field__label">Arrival to</span><input class="field__input num" type="date" value="2026-10-25"></label>'
    '<label class="field"><span class="field__label">Booking status</span><select class="field__input field__input--select"><option>All statuses</option><option>Guaranteed</option><option>Confirmed</option><option>Tentative</option></select></label>'
    '<label class="field"><span class="field__label">Room allocation</span><select class="field__input field__input--select"><option>All arrivals</option><option>Allocated only</option><option>Not allocated only</option></select></label>'
    '<label class="field"><span class="field__label">Agent / corporate</span><select class="field__input field__input--select"><option>All agents and corporates</option>' + "".join(f"<option>{esc(a)}</option>" for a in AGENTS) + '</select></label>'
    '<label class="field"><span class="field__label">Created between</span><input class="field__input num" type="date" value="2026-10-01"></label>'
    '<label class="field"><span class="field__label">Created to</span><input class="field__input num" type="date" value="2026-10-22"></label>'
    '<label class="field"><span class="field__label">Format</span><select class="field__input field__input--select"><option>Excel (.xlsx)</option><option>CSV</option><option>PDF</option></select></label></div>'
    '<label class="sw"><input type="checkbox" role="switch" checked><span class="sw__track"></span>Add the summary by room type and status</label>')
export = modal("RS-26-export", "Export expected arrivals", "Pick the arrival dates and the bookings you want in the file.", export_body,
               '<a class="btn" href="#">Cancel</a><a class="btn btn--primary" href="#">' + ic("download", 15) + 'Export</a>', "md")
printm = modal("RS-26-print", "Print expected arrivals", "A4 landscape · one line per booking · grouped by arrival date.",
               '<div class="s-grid2"><label class="field"><span class="field__label">Group by</span><select class="field__input field__input--select"><option>Arrival date</option><option>Room type</option><option>Agent / corporate</option><option>No grouping</option></select></label>'
               '<label class="field"><span class="field__label">Columns</span><select class="field__input field__input--select"><option>Front-desk sheet (booking, guest, room, ETA, pax, plan, balance)</option><option>All columns on screen</option></select></label></div>',
               '<a class="btn" href="#">Cancel</a><a class="btn btn--primary" href="#">' + ic("printer", 15) + 'Print</a>', "md")

main = (
    header("RS-26", "Expected Arrivals", filters, actions, [("/reservation/rs-01-reservation-dashboard/", "Reservations")], search_box("rs26-s", "Search by guest, booking no. or agent"))
    + tiles([("log-in", "Bookings arriving", str(len(R))), ("bed", "Rooms", str(sum(r[3] for r in R))), ("users", "Guests", str(sum(r[5] + r[6] + r[7] for r in R))),
             ("door-open", "Rooms allocated", f"{sum(1 for r in R if r[4])} of {len(R)}"), ("wallet", "Advance received", rupees(sum(r[17] for r in R)))])
    + '<div class="arl-wrap"><div class="s-scroll s-scroll--tall arl" data-code="RS-26-list">' + table_html + '</div>'
    + '<p class="arl-foot"><span class="arl-count">arrivals shown</span><span class="arl-hint">' + ic("info", 13) + 'Pick any dates, past, present or future, under <b>Filter</b> · click a column title to sort · export and print use the same dates.</span></p></div>'
    + '<div class="ea-summary" data-code="RS-26-summary"><section class="card"><h2 class="s-card-title">By room type</h2>' + sum_tbl + '</section>'
    + '<section class="card"><h2 class="s-card-title">By booking status</h2>' + st_tbl + '</section></div>'
    + export + printm
    + helpbox("RS-26", "The list reception and reservations use every morning: who arrives, with which room, when and what is still to pay. Works for any dates – past arrivals show who actually came.",
              'Reservations menu, <a href="/reservation/rs-01-reservation-dashboard/">RS-01</a>, <a href="/reservation/rs-21-reservation-reports/">RS-21</a>',
              '<a href="/reservation/rs-25-room-allocation/">RS-25</a>, <a href="/reservation/rs-07-reservation-details/">RS-07</a>, <a href="/reservation/rs-18-guest-profile/">RS-18</a>, <a href="/front-desk/fd-02-arrivals/">FD-02</a>',
              "Static screen (HTML and CSS only). On the day of arrival the Front Desk list FD-02 takes over for check-in.")
)

css = ["/* RS-26 Expected Arrivals – shared compact list (.arl) plus CSS-only filters and a summary under the list. */", ""]
def rule(sel, hide):
    css.append(f"main:has({sel}) .arl-t > tbody > {hide} {{ display: none; }}")
for n, d in enumerate((22, 23, 24, 25), start=2):
    rule(f'select[name="ea-day"] option:nth-child({n}):checked', f"tr:not(.ea-{d})")
for n, s in enumerate(("guaranteed", "confirmed", "tentative"), start=2):
    rule(f'select[name="ea-st"] option:nth-child({n}):checked', f"tr:not(.st-{s})")
for n, t in enumerate(("GDLX", "PDLX", "DLXS", "PRMS"), start=2):
    rule(f'select[name="ea-rt"] option:nth-child({n}):checked', f"tr:not(.rt-{t})")
for n, a in enumerate(AGENTS, start=2):
    rule(f'select[name="ea-ag"] option:nth-child({n}):checked', f"tr:not(.ag-{slug(a)})")
for n, c in enumerate(CLASSES, start=2):
    rule(f'select[name="ea-gc"] option:nth-child({n}):checked', f"tr:not(.gc-{slug(c)})")
rule('select[name="ea-al"] option:nth-child(2):checked', "tr:not(.al-yes)")
rule('select[name="ea-al"] option:nth-child(3):checked', "tr:not(.al-no)")
css.append("""
.arl-t td.arl-gn { white-space: nowrap; }
.ea-summary { display: grid; grid-template-columns: minmax(0, 3fr) minmax(0, 2fr); gap: 14px; margin-top: 14px; }
@media (max-width: 1024px) { .ea-summary { grid-template-columns: 1fr; } }
""")
make_page("RS-26", "Expected Arrivals", "rs-26-expected-arrivals", "rs-26-expected-arrivals", "RS-26", main, "\n".join(css) + "\n")
print("RS-26 written")

p = ROOT / "reservation/rs-26-expected-arrivals/index.html"
t = p.read_text(encoding="utf-8")
t = t.replace('<table class="dt__table dt--hug ea-sum">', '<table class="dt__table dt--hug ea-sum" data-nosort>')
p.write_text(t, encoding="utf-8", newline="")
