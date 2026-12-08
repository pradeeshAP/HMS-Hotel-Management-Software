import re, sys
sys.path.insert(0, r"C:\Users\prade\AppData\Local\Temp\claude\32055b4bb70b3c64\fcc29286-80be-4e9a-a7c3-377277f7bdfc\scratchpad")
from rskit import *

def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")

# ---------------------------------------------------------------- data
# (booking, guest, vip, type, room, rstat, eta, arr, nights, tariff, ad, ch, plan, meal, repeat, gclass, agent, pref, remark, alloc, last, adv, src, by)
D = [
 ("FK10006","Mr Ravi Kapoor",0,"PDLX","505","VI","09:15","Thu 22 Oct",4,8199,1,0,"BAR-CP","CP","Yes · 2","Aviv Club Silver","Booking.com","Non-smoking, High floor","Early arrival – room needed by 09:00","Allocated","412",43277.68,"OTA prepaid","Meera P. · 21 Oct 17:40"),
 ("FK10015","Mr Dileep Kurian",0,"GDLX","","","13:30","Thu 22 Oct",2,6820,2,0,"BAR-CP","CP","No","Regular","Booking.com","Garden view","","Not allocated","",0,"OTA","–"),
 ("FK10022","Ms Lakshmi Mathew",0,"PDLX","","","15:00","Thu 22 Oct",5,8199,1,0,"BAR-EP","EP","Yes · 1","Aviv Club Gold","Email","Quiet room, Pool view","Celebrating anniversary – cake","Not allocated","407",41409.04,"Bank transfer","–"),
 ("FK10034","Ms Pooja Naidu",0,"GDLX","106","VC","11:00","Thu 22 Oct",5,6820,2,0,"CORP-MAP","MAP","Yes · 4","Corporate","Cochin Marine Services Ltd","Non-smoking","","Allocated","204",0,"Company bill","Anita M. · 21 Oct 11:20"),
 ("FK10039","Mr Dileep Panicker",0,"PDLX","","","16:45","Thu 22 Oct",1,8199,2,1,"BAR-CP","CP","No","Regular","Expedia","Twin beds","3 rooms – keep on the same floor","Not allocated","",0,"OTA","–"),
 ("FK10067","Mr Lukas Keller",1,"PDLX","314","VI","12:30","Thu 22 Oct",5,9150,2,0,"BAR-CP","CP","Yes · 3","VIP","Self booking","High floor, Near lift","VIP welcome – fruit basket","Allocated","314",52032.10,"Card","Rahul V. · 21 Oct 18:05"),
 ("FK10096","Mr Hans Mueller",0,"GDLX","302","VD","14:00","Thu 22 Oct",2,6820,2,0,"BAR-CP","CP","No","Regular","Phone","Adjoining rooms","2 rooms (302, 111) – family","Allocated","–",41533.28,"Card","Sneha J. · 21 Oct 15:12"),
 ("FK10121","Ms Noura Al Saud",1,"GDLX","","","18:00","Thu 22 Oct",5,6820,2,0,"BAR-MAP","MAP","Yes · 1","VIP","Aviv mobile app","Prayer mat, Non-smoking","Halal meals; late check-in","Not allocated","110",0,"Card on file","–"),
 ("FK10146","Mr Ganesh Malhotra",0,"PDLX","","","20:00","Thu 22 Oct",3,8199,1,0,"CORP-CP","CP","Yes · 2","Corporate","Malabar Spice Exports Pvt Ltd","Quiet room","","Not allocated","505",0,"Company bill","–"),
 ("FK10089","Dr Shruti Mehta",0,"PDLX","","","10:20","Thu 22 Oct",4,8199,1,0,"BAR-CP","CP","No","Regular","MakeMyTrip / Goibibo","Non-smoking","","Not allocated","",32666.46,"OTA prepaid","–"),
 ("FK10201","Mr Karthik Joshi",0,"PDLX","512","VI","11:30","Thu 22 Oct",2,8199,1,0,"BAR-CP","CP","Yes · 2","Aviv Club Silver","Aviv mobile app","Pool view","","Allocated","512",21001.64,"Aviv app","Auto-allocated · 21 Oct 23:00"),
 ("FK10216","Mrs Swathi Shah",0,"PDLX","","","14:15","Thu 22 Oct",1,8199,2,0,"BAR-CP","CP","No","Regular","Booking.com","","","Not allocated","",0,"OTA","–"),
 ("FK10231","Mr Anil Varghese",0,"GDLX","","","13:00","Fri 23 Oct",3,6820,2,1,"ADV15","CP","Yes · 5","Aviv Club Platinum","Self booking","Ground floor, Garden view","Extra bed already booked","Not allocated","106",18420.00,"Card","–"),
 ("FK10233","Mrs Radhika Menon",0,"GDLX","118","VC","15:00","Fri 23 Oct",2,6820,2,0,"BAR-CP","CP","No","Regular","Agoda","Twin beds","","Allocated","–",0,"OTA","Sneha J. · 21 Oct 19:48"),
 ("FK10240","Mr Vikram Rao",0,"DLXS","516","OOO","16:30","Fri 23 Oct",2,16500,2,0,"BAR-EP","EP","Yes · 1","Aviv Club Gold","Phone","Suite, Pool view","Suite 516 is out of order – move","Allocated","–",15000,"Cash","Anita M. · 20 Oct 10:30"),
 ("FK10244","Ms Meera Nambiar",1,"PRMS","","","11:45","Fri 23 Oct",3,32000,2,0,"BAR-MAP","MAP","Yes · 6","VIP","Self booking","Premium Suite only","GM's guest – flowers on arrival","Not allocated","517",50000,"Bank transfer","–"),
]

ROOM_CHIP = {"VC": ("OC","Vacant clean"), "VI": ("OC","Vacant inspected"), "VD": ("VD","Vacant dirty"), "OOO": ("OOO","Out of order")}
FO_LABEL = {"VC": "Vacant · clean", "VI": "Vacant · inspected", "VD": "Vacant · dirty", "OOO": "Out of order"}

TYPES = ["GDLX", "PDLX", "DLXS", "PRMS"]
AGENTS = sorted({d[16] for d in D})
CLASSES = sorted({d[15] for d in D})

rows = []
for i, d in enumerate(D):
    (bk, guest, vip, typ, room, rstat, eta, arr, nights, tar, ad, ch, plan, meal, rep, gcl, agent, pref, rem, alloc, last, adv, src, by) = d
    gslug = slug(gcl); aslug = slug(agent)
    prefs = " ".join("pf-" + slug(p.strip()) for p in pref.split(",") if p.strip())
    ntcls = "nt-1" if nights == 1 else ("nt-2" if nights == 2 else "nt-3")
    allocated = alloc == "Allocated"
    rcls = f"ra-{bk} rt-{typ} al-{'yes' if allocated else 'no'} gc-{gslug} ag-{aslug} {ntcls} {prefs} ad-{arr.split()[1]}".strip()
    if room and rstat != "OOO":
        room_cell = (f'<span class="arl-rms"><span class="fd-rm fd-rm--{ROOM_CHIP[rstat][0]}" title="{ROOM_CHIP[rstat][1]}">{room}</span></span>'
                     f'<a class="arl-assign ra-chg" href="#RS-25-alloc">Change</a>')
    elif room and rstat == "OOO":
        room_cell = (f'<span class="arl-rms"><span class="fd-rm fd-rm--OOO" title="Out of order">{room}</span></span>'
                     f'<a class="arl-assign ra-chg" href="#RS-25-alloc">Move</a>')
    else:
        room_cell = f'<a class="arl-assign" href="#RS-25-alloc">{ic("plus", 13)}Assign</a>'
    fo = FO_LABEL.get(rstat, "–") if rstat else "–"
    fo_cls = "ra-fo ra-fo--ok" if rstat in ("VC", "VI") else ("ra-fo ra-fo--wait" if rstat == "VD" else ("ra-fo ra-fo--no" if rstat == "OOO" else "ra-fo"))
    guest_cell = f'<a class="fd-link" href="/reservation/rs-18-guest-profile/" data-leads-to="RS-18">{esc(guest)}</a>' + (f' <span class="arl-mk arl-mk--vip" title="VIP">VIP</span>' if vip else "")
    alloc_pill = (pill("ready", "check-circle", "Allocated") if allocated else pill("tentative", "clock", "Not allocated"))
    cells = [
        f'<input class="fd-sel ra-sel" type="radio" name="ra" id="ra-{bk}" aria-label="Select {esc(guest)}"><a class="fd-link" href="/reservation/rs-07-reservation-details/#{bk}" data-leads-to="RS-07">{bk}/1</a>',
        guest_cell,
        typ,
        room_cell,
        f'<span class="{fo_cls}">{fo}</span>',
        eta,
        arr,
        f"{(int(arr.split()[1]) + nights)} Oct" if int(arr.split()[1]) + nights <= 31 else f"{int(arr.split()[1]) + nights - 31} Nov",
        str(nights),
        rupees(tar) + " <small>++</small>",
        str(ad),
        str(ch),
        plan,
        meal,
        rep,
        esc(gcl),
        f'<span class="arl-ag">{esc(agent)}</span>',
        alloc_pill,
        esc(pref) if pref else "–",
        esc(rem) if rem else "–",
        last if last not in ("", "–") else "–",
        rupees(adv) if adv else "–",
        src,
        by,
    ]
    rows.append((rcls, cells))

HEAD = ["Booking no.", "Guest name", "Room type", "Room no.", "FO status", "ETA", "Arrival", "Departure", "Nights", "Room tariff",
        "Adults", "Child", "Rate plan", "Meal", "Repeat guest", "Guest class", "Agent / corporate", "Allocation",
        "Guest preferences", "Allocation remarks", "Last room no.", "Advance received", "Source", "Allocated by / when"]
# hidden-by-default columns -> class names (index in HEAD)
COLCLS = {9: "c-tar", 18: "c-pref", 19: "c-rem", 20: "c-last", 21: "c-adv", 22: "c-src", 23: "c-by"}
DEFAULT_ON = {"tar", "pref"}

th = ""
for i, h in enumerate(HEAD):
    cls = []
    if i == 0: cls.append("arl-bk")
    if i in COLCLS: cls.append(COLCLS[i])
    th += f'<th scope="col"{(" class=" + chr(34) + " ".join(cls) + chr(34)) if cls else ""}>{h}</th>'
body = ""
for rcls, cells in rows:
    tds = ""
    for i, c in enumerate(cells):
        cls = ["dt__td"]
        if i == 0: cls.append("arl-bk")
        if i == 1: cls.append("arl-gn")
        if i in (8, 9, 10, 11): cls.append("dt__td--right")
        if i in COLCLS: cls.append(COLCLS[i])
        tds += f'<td class="{" ".join(cls)}" data-label="{HEAD[i]}">{c}</td>'
    body += f'<tr class="{rcls}">{tds}</tr>\n'

table_html = (f'<table class="dt__table arl-t ra-t" data-code="RS-25-table"><caption class="sr-only">Arrivals and their rooms</caption>'
              f'<thead><tr>{th}</tr></thead><tbody>\n{body}</tbody></table>')

# ---------------------------------------------------------------- filters
def opts(first, values):
    return [first] + values

filters = hfilter("rs25-f", [
    ("calendar", "Arrival from", "date", "ra-from", "2026-10-22"),
    ("calendar", "Arrival to", "date", "ra-to", "2026-10-23"),
    ("users", "Agent / corporate", "select", "ra-ag", ["ALL"] + AGENTS),
    ("star", "Guest class", "select", "ra-gc", ["ALL"] + CLASSES),
    ("bed", "Room type", "select", "ra-rt", ["ALL", "GDLX · Garden Deluxe", "PDLX · Pool Deluxe", "DLXS · Deluxe Suite", "PRMS · Premium Suite"]),
    ("door-open", "Room allocation", "select", "ra-al", ["ALL", "Allocated", "Not allocated"]),
    ("moon", "Nights", "select", "ra-nt", ["ALL", "1 night", "2 nights", "3 or more"]) if False else ("clock", "Nights", "select", "ra-nt", ["ALL", "1 night", "2 nights", "3 or more"]),
    ("pen-line", "Allocation remarks", "text", "ra-rem", "Words in the remarks"),
    ("smile", "Guest preferences", "select", "ra-pf", ["ALL", "High floor", "Non-smoking", "Garden view", "Pool view", "Twin beds", "Quiet room", "Near lift", "Adjoining rooms"]),
    ("hash", "Last room no.", "text", "ra-last", "Room the guest had before"),
])
# columns switch inside the filter drawer
cols = [("tar", "Room tariff", True), ("pref", "Guest preferences", True), ("rem", "Allocation remarks", False), ("last", "Last room no.", False),
        ("adv", "Advance received", False), ("src", "Source", False), ("by", "Allocated by / when", False)]
colsfs = ('<fieldset class="arl-cols"><legend>' + ic("columns", 13) + 'Show columns</legend>' +
          "".join(f'<label class="arl-col"><input type="checkbox" name="col" value="{k}" id="rac-{k}"{" checked" if on else ""}>{lbl}</label>' for k, lbl, on in cols) + '</fieldset>')
filters = filters.replace('<div class="hfilter__acts">', f'<div class="hfilter__more">{colsfs}</div><div class="hfilter__acts">', 1)

actions = (btn("Auto-allocate", "#RS-25-auto", "sparkles") +
           btn("Export", "#RS-25-export", "download") +
           btn("Expected arrivals", "/reservation/rs-26-expected-arrivals/", "log-in", primary=False, extra=' data-leads-to="RS-26"'))

# ---------------------------------------------------------------- modals
def room_tile(no, fl, view, bed, state, best=False):
    st = {"VC": ("Clean", "ra-rm--ok"), "VI": ("Inspected", "ra-rm--ok"), "VD": ("Dirty · ready by 13:00", "ra-rm--wait")}[state]
    return (f'<label class="ra-rm {st[1]}"><input type="radio" name="ra-room" value="{no}"><span class="ra-rm__n">{no}</span>'
            f'<span class="ra-rm__d">{fl} · {view} · {bed}</span><span class="ra-rm__s">{st[0]}</span>{"<span class=" + chr(34) + "ra-rm__best" + chr(34) + ">Best match</span>" if best else ""}</label>')

grp = lambda t, name, tiles, tag: (f'<section class="ra-grp" data-t="{t}"><h3>{name} <span class="ra-grp__n">{len(tiles)} free</span><span class="ra-grp__tag">{tag}</span></h3>'
                                     f'<div class="ra-grid">{"".join(tiles)}</div></section>')
alloc_body = (
    '<div class="ra-pick">'
    '<div class="ra-ctx"><label class="field"><span class="field__label">Booking to allocate</span>'
    '<select class="field__input field__input--select" name="ra-book">'
    '<option value="GDLX">FK10015 · Mr Dileep Kurian · GDLX · Thu 22 Oct · 2 nights</option>'
    '<option value="PDLX">FK10022 · Ms Lakshmi Mathew · PDLX · Thu 22 Oct · 5 nights</option>'
    '<option value="PDLX">FK10039 · Mr Dileep Panicker · PDLX · Thu 22 Oct · 1 night</option>'
    '<option value="GDLX">FK10121 · Ms Noura Al Saud · GDLX · Thu 22 Oct · 5 nights</option>'
    '<option value="PRMS">FK10244 · Ms Meera Nambiar · PRMS · Fri 23 Oct · 3 nights</option></select></label>'
    '<p class="ra-rule">' + ic("info", 14) + 'Rooms are offered for the whole stay. Same-type rooms have no rate change; a higher type is an <b>upgrade</b> and needs approval (RS-20). Dirty rooms can be allocated but the guest is shown the room only once Housekeeping marks it ready.</p></div>'
    + grp("GDLX", "Garden Deluxe Room", [room_tile("107","First","Garden","King","VI",True), room_tile("108","First","Garden","Twin","VC"), room_tile("110","First","Garden","King","VC"),
                                          room_tile("112","First","Garden","King","VD"), room_tile("204","Second","Garden","King","VI"), room_tile("209","Second","Garden","Twin","VC")], "Same type")
    + grp("PDLX", "Pool Deluxe Room", [room_tile("407","Fourth","Pool","King","VI",True), room_tile("409","Fourth","Pool","King","VC"), room_tile("412","Fourth","Pool","Twin","VC"),
                                        room_tile("503","Fifth","Pool","King","VI"), room_tile("508","Fifth","Pool","King","VD")], "Same type")
    + grp("PRMS", "Suites (Deluxe and Premium)", [room_tile("514","Fifth","Pool","King","VC"), room_tile("517","Fifth","Pool","King","VI")], "Upgrade · approval needed")
    + '</div>')
alloc = modal("RS-25-alloc", "Allocate a room", "Pick a clean or inspected room first; the guest keeps this room until check-in unless you change it.",
              alloc_body,
              '<a class="btn" href="#">Cancel</a><a class="btn btn--primary" href="#">' + ic("check", 15) + 'Allocate room</a>', "lg")

swap_body = ('<p class="modal__note">Swap the rooms of two bookings that have not checked in. Both guests keep their rate; the system re-checks the room type of each booking.</p>'
             '<div class="ra-swap"><label class="field"><span class="field__label">First booking</span><select class="field__input field__input--select"><option>FK10034 · Ms Pooja Naidu · room 106 (GDLX)</option><option>FK10096 · Mr Hans Mueller · room 302 (GDLX)</option><option>FK10233 · Mrs Radhika Menon · room 118 (GDLX)</option></select></label>'
             '<span class="ra-swap__ar">' + ic("arrow-left-right", 22) + '</span>'
             '<label class="field"><span class="field__label">Second booking</span><select class="field__input field__input--select"><option>FK10096 · Mr Hans Mueller · room 302 (GDLX)</option><option>FK10034 · Ms Pooja Naidu · room 106 (GDLX)</option><option>FK10233 · Mrs Radhika Menon · room 118 (GDLX)</option></select></label></div>'
             '<label class="field"><span class="field__label">Reason</span><select class="field__input field__input--select"><option>Guest request</option><option>Preference – floor / view</option><option>Keep a group together</option><option>Room problem (maintenance)</option></select></label>'
             '<p class="ra-rule">' + ic("info", 14) + 'Different room types cannot be swapped here – use <a href="/reservation/rs-08-modify-reservation/" data-leads-to="RS-08">Modify reservation</a> for an upgrade or downgrade.</p>')
swap = modal("RS-25-swap", "Swap rooms", "Two allocated bookings exchange rooms.", swap_body,
             '<a class="btn" href="#">Cancel</a><a class="btn btn--primary" href="#">' + ic("arrow-left-right", 15) + 'Swap rooms</a>', "md")
un = modal("RS-25-un", "Un-allocate this room?", "The booking goes back to <b>Not allocated</b>; the room becomes free for other arrivals.",
           '<label class="field"><span class="field__label">Reason</span><select class="field__input field__input--select"><option>Guest asked for another room</option><option>Room problem</option><option>Re-planning allocations</option><option>Other</option></select></label>',
           '<a class="btn" href="#">Keep the room</a><a class="btn btn--danger" href="#">Un-allocate</a>', "sm")
auto_body = (
    '<div class="s-grid2">'
    '<label class="field"><span class="field__label">Arrival date</span><select class="field__input field__input--select"><option>Thu 22 Oct 2026 · 12 arrivals</option><option>Fri 23 Oct 2026 · 4 arrivals</option><option>Both days · 16 arrivals</option></select></label>'
    '<label class="field"><span class="field__label">Allocate in this order</span><select class="field__input field__input--select"><option>VIP and Aviv Club tier first</option><option>Earliest ETA first</option><option>Longest stay first</option><option>Booking number</option></select></label></div>'
    '<div class="ra-rules">'
    '<label class="sw"><input type="checkbox" role="switch" checked><span class="sw__track"></span>Honour guest preferences (floor, view, bed type)</label>'
    '<label class="sw"><input type="checkbox" role="switch" checked><span class="sw__track"></span>Give a repeat guest their last room when it is free</label>'
    '<label class="sw"><input type="checkbox" role="switch" checked><span class="sw__track"></span>Keep rooms of one booking together (same floor)</label>'
    '<label class="sw"><input type="checkbox" role="switch" checked><span class="sw__track"></span>Only clean or inspected rooms</label>'
    '<label class="sw"><input type="checkbox" role="switch"><span class="sw__track"></span>Allow a free upgrade when the booked type is sold out (approval still needed)</label></div>'
    '<div class="ra-preview"><b>Preview</b><span>7 arrivals will get a room · 1 needs a manual choice (no Premium Suite free) · rooms already allocated are left as they are.</span></div>')
auto = modal("RS-25-auto", "Auto-allocate arrivals", "Let the system suggest rooms for every booking that is not allocated; you can change any room afterwards.",
             auto_body, '<a class="btn" href="#">Cancel</a><a class="btn btn--primary" href="#">' + ic("sparkles", 15) + 'Allocate now</a>', "md")
export_body = (
    '<div class="s-grid2">'
    '<label class="field"><span class="field__label">Arrival from</span><input class="field__input num" type="date" value="2026-10-22"></label>'
    '<label class="field"><span class="field__label">Arrival to</span><input class="field__input num" type="date" value="2026-10-23"></label>'
    '<label class="field"><span class="field__label">Room allocation</span><select class="field__input field__input--select"><option>All arrivals</option><option>Allocated only</option><option>Not allocated only</option></select></label>'
    '<label class="field"><span class="field__label">Agent / corporate</span><select class="field__input field__input--select"><option>All agents and corporates</option>' + "".join(f"<option>{esc(a)}</option>" for a in AGENTS) + '</select></label>'
    '<label class="field"><span class="field__label">Room type</span><select class="field__input field__input--select"><option>All room types</option><option>GDLX</option><option>PDLX</option><option>DLXS</option><option>PRMS</option></select></label>'
    '<label class="field"><span class="field__label">Format</span><select class="field__input field__input--select"><option>Excel (.xlsx)</option><option>CSV</option><option>PDF</option></select></label></div>'
    '<p class="ra-rule">' + ic("info", 14) + 'The file has the columns you have switched on under Filter → Show columns.</p>')
export = modal("RS-25-export", "Export room allocation", "Choose what goes into the file.", export_body,
               '<a class="btn" href="#">Cancel</a><a class="btn btn--primary" href="#">' + ic("download", 15) + 'Export</a>', "md")

# ---------------------------------------------------------------- main
bar = ('<div class="ra-bar" data-code="RS-25-bar" role="toolbar" aria-label="Actions for the selected booking">'
       '<span class="ra-bar__hint">' + ic("info", 14) + '<span class="ra-bar__off">Tick a booking to use these actions</span><span class="ra-bar__on">Actions apply to the ticked booking</span></span>'
       '<div class="ra-bar__btns">'
       '<a class="btn btn--primary" href="#RS-25-alloc">Allocate</a>'
       '<a class="btn" href="#RS-25-un">Un-allocate</a>'
       '<a class="btn" href="#RS-25-swap">Swap</a>'
       '<a class="btn" href="/reservation/rs-07-reservation-details/" data-leads-to="RS-07">Reservation</a>'
       '<a class="btn" href="/reservation/rs-18-guest-profile/" data-leads-to="RS-18">Guest profile</a>'
       '<a class="btn" href="/reservation/rs-10-payments-and-deposits/" data-leads-to="RS-10">Advance</a>'
       '<a class="btn" href="/front-desk/fd-03-check-in/" data-leads-to="FD-03">Reg. card</a>'
       '<a class="btn" href="/front-desk/fd-03-check-in/" data-leads-to="FD-03">Check-in</a></div></div>')

main = (
    header("RS-25", "Room Allocation", filters, actions, [("/reservation/rs-01-reservation-dashboard/", "Reservations")], search_box("rs25-s", "Search by guest, booking no., agent or partner confirmation no."))
    + tiles([("log-in", "Arrivals in range", str(len(D))), ("door-open", "Allocated", str(sum(1 for d in D if d[19] == "Allocated"))),
             ("clock", "Not allocated", str(sum(1 for d in D if d[19] != "Allocated"))), ("sparkles", "Rooms ready to allocate", "21")])
    + '<div class="ra-note" data-code="RS-25-rule">' + ic("info", 16) +
      '<span><b>Allocate before arrival is on.</b> Rooms can be allocated up to 7 days before arrival and stay changeable until check-in. Change it in <a href="/setup/rss-14-reservation-parameters/" data-leads-to="RSS-14">Reservation Parameters</a>.</span></div>'
    + '<div class="arl-wrap"><div class="s-scroll s-scroll--tall arl ra-list" data-code="RS-25-list">' + table_html + '</div>'
    + '<p class="arl-foot"><span class="arl-count">arrivals shown</span><span class="arl-hint">' + ic("info", 13) + 'Click a column title to sort · use <b>Filter</b> for date range, agent, guest class, room type, allocation, nights, preferences and extra columns.</span></p></div>'
    + bar + alloc + swap + un + auto + export
    + helpbox("RS-25", "Give arrivals a room before they reach the hotel: see who still needs a room, assign, change, swap or un-allocate, and hand over to check-in.",
              'Reservations menu, <a href="/reservation/rs-26-expected-arrivals/">RS-26</a>, <a href="/reservation/rs-07-reservation-details/">RS-07</a>',
              '<a href="/reservation/rs-07-reservation-details/">RS-07</a>, <a href="/reservation/rs-18-guest-profile/">RS-18</a>, <a href="/reservation/rs-10-payments-and-deposits/">RS-10</a>, <a href="/front-desk/fd-03-check-in/">FD-03</a>, <a href="/reservation/rs-09-room-assignment/">RS-09</a>',
              "Static screen (HTML and CSS only). Single bookings are allocated here; RS-09 is the room-by-room studio for a booking with several rooms.")
)

# ---------------------------------------------------------------- css
css = ["/* RS-25 Room Allocation – the list uses the shared compact-list styles (.arl); this file adds the allocation bar, room tiles and the CSS-only filters. */",
       "",
       ".ra-t :is(th, td):is(.c-rem, .c-last, .c-src, .c-by) { display: none; }",
       ".ra-t td.arl-gn { white-space: nowrap; }",
       ".ra-t td.c-rem, .ra-t td.c-pref { max-width: 260px; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }"]
for k in ("tar", "pref", "adv"):
    css.append(f"main:has(#rac-{k}:checked) .arl-t :is(th, td).c-{k} {{ display: table-cell; }}")
for k in ("rem", "last", "src", "by"):
    css.append(f"main:has(#rac-{k}:checked) .ra-t :is(th, td).c-{k} {{ display: table-cell; }}")
css += ["", "/* filters – each hides the rows that do not match */"]
def rule(sel, hide):
    css.append(f"main:has({sel}) .ra-t > tbody > {hide} {{ display: none; }}")
rule('select[name="ra-al"] option:nth-child(2):checked', "tr:not(.al-yes)")
rule('select[name="ra-al"] option:nth-child(3):checked', "tr:not(.al-no)")
for n, t in enumerate(TYPES, start=2):
    rule(f'select[name="ra-rt"] option:nth-child({n}):checked', f"tr:not(.rt-{t})")
for n, a in enumerate(AGENTS, start=2):
    rule(f'select[name="ra-ag"] option:nth-child({n}):checked', f"tr:not(.ag-{slug(a)})")
for n, c in enumerate(CLASSES, start=2):
    rule(f'select[name="ra-gc"] option:nth-child({n}):checked', f"tr:not(.gc-{slug(c)})")
rule('select[name="ra-nt"] option:nth-child(2):checked', "tr:not(.nt-1)")
rule('select[name="ra-nt"] option:nth-child(3):checked', "tr:not(.nt-2)")
rule('select[name="ra-nt"] option:nth-child(4):checked', "tr:not(.nt-3)")
for n, p in enumerate(["High floor", "Non-smoking", "Garden view", "Pool view", "Twin beds", "Quiet room", "Near lift", "Adjoining rooms"], start=2):
    rule(f'select[name="ra-pf"] option:nth-child({n}):checked', f"tr:not(.pf-{slug(p)})")
css += ["""
.ra-note {
  display: flex;
  align-items: flex-start;
  gap: 10px;
  margin: 0 0 12px;
  padding: 10px 14px;
  border-radius: var(--r-lg);
  background: color-mix(in srgb, var(--br-500) 9%, var(--surface));
  box-shadow: inset 0 0 0 1px color-mix(in srgb, var(--br-500) 24%, var(--line));
  color: var(--ink-2);
  font-size: 13px;
}
.ra-note .icon { flex: none; margin-top: 2px; color: var(--br-600); }

.ra-fo { font-size: 12px; font-weight: 600; }
.ra-fo--ok { color: var(--st-ready); }
.ra-fo--wait { color: var(--st-dirty); }
.ra-fo--no { color: var(--st-cancelled); }

.ra-t .fd-sel { margin-right: 8px; }
.ra-t > tbody > tr:has(.ra-sel:checked) > td {
  background: color-mix(in srgb, var(--br-500) 12%, var(--surface));
}
.ra-t > tbody > tr:has(.ra-sel:checked) > td.arl-bk { box-shadow: inset 3px 0 0 var(--br-600); }
.ra-chg { margin-left: 8px; }

/* the action bar under the list */
.ra-bar {
  position: sticky;
  bottom: 8px;
  z-index: 5;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 10px 16px;
  margin-top: 14px;
  padding: 10px 14px;
  border-radius: var(--r-lg);
  background: var(--surface);
  box-shadow: 0 0 0 1px var(--line), var(--sh-2);
}
.ra-bar__hint { display: inline-flex; align-items: center; gap: 8px; color: var(--ink-3); font-size: 12.5px; }
.ra-bar__hint .icon { color: var(--br-600); }
.ra-bar__on { display: none; }
main:has(.ra-sel:checked) .ra-bar__on { display: inline; }
main:has(.ra-sel:checked) .ra-bar__off { display: none; }
.ra-bar__btns { display: flex; flex-wrap: wrap; gap: 8px; }
.ra-bar__btns .btn { opacity: 0.55; pointer-events: none; }
main:has(.ra-sel:checked) .ra-bar__btns .btn { opacity: 1; pointer-events: auto; }

/* pop-ups */
.ra-ctx { display: grid; gap: 10px; margin-bottom: 14px; }
.ra-rule {
  position: relative;
  margin-top: 6px;
  padding-left: 22px;
  color: var(--ink-3);
  font-size: 12.5px;
  line-height: 1.5;
}
.ra-rule .icon { position: absolute; left: 0; top: 2px; color: var(--br-600); }
.ra-grp { margin-top: 16px; }
.ra-grp h3 { display: flex; align-items: center; gap: 10px; margin-bottom: 8px; font-family: var(--font-display); font-size: 16px; font-weight: 500; }
.ra-grp__n { color: var(--ink-3); font-family: var(--font-body, inherit); font-size: 12px; font-weight: 500; }
.ra-grp__tag {
  margin-left: auto;
  padding: 2px 10px;
  border-radius: 999px;
  background: var(--surface-2);
  box-shadow: inset 0 0 0 1px var(--line);
  color: var(--ink-3);
  font-family: var(--font-body, inherit);
  font-size: 11.5px;
  font-weight: 600;
}
.ra-pick:has(option[value="GDLX"]:checked) .ra-grp[data-t="GDLX"] .ra-grp__tag,
.ra-pick:has(option[value="PDLX"]:checked) .ra-grp[data-t="PDLX"] .ra-grp__tag,
.ra-pick:has(option[value="PRMS"]:checked) .ra-grp[data-t="PRMS"] .ra-grp__tag {
  background: color-mix(in srgb, var(--st-ready) 14%, var(--surface));
  color: var(--st-ready);
  box-shadow: inset 0 0 0 1px color-mix(in srgb, var(--st-ready) 38%, var(--line));
}
.ra-grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(176px, 1fr)); gap: 8px; }
.ra-rm {
  position: relative;
  display: grid;
  gap: 2px;
  padding: 10px 12px;
  border-radius: 12px;
  background: var(--surface);
  box-shadow: inset 0 0 0 1px var(--line), inset 3px 0 0 var(--st-ready);
  cursor: pointer;
}
.ra-rm--wait { box-shadow: inset 0 0 0 1px var(--line), inset 3px 0 0 var(--st-dirty); }
.ra-rm:hover { box-shadow: inset 0 0 0 1px var(--br-500), inset 3px 0 0 var(--br-500); }
.ra-rm:has(input:checked) {
  background: color-mix(in srgb, var(--br-500) 12%, var(--surface));
  box-shadow: inset 0 0 0 2px var(--br-600);
}
.ra-rm input { position: absolute; opacity: 0; inset: 0; }
.ra-rm__n { font-family: var(--font-display); font-size: 20px; font-weight: 500; }
.ra-rm__d { color: var(--ink-3); font-size: 11.5px; }
.ra-rm__s { font-size: 11.5px; font-weight: 650; color: var(--st-ready); }
.ra-rm--wait .ra-rm__s { color: var(--st-dirty); }
.ra-rm__best {
  position: absolute;
  top: 8px;
  right: 8px;
  padding: 1px 8px;
  border-radius: 999px;
  background: rgb(var(--gold-rgb, 200 169 106) / 0.22);
  color: var(--ink);
  font-size: 10.5px;
  font-weight: 700;
}
.ra-swap { display: grid; grid-template-columns: 1fr auto 1fr; align-items: end; gap: 12px; margin: 12px 0; }
.ra-swap__ar { display: grid; place-items: center; height: 40px; color: var(--br-600); }
.ra-rules { display: grid; gap: 10px; margin: 14px 0; }
.ra-preview {
  display: grid;
  gap: 2px;
  padding: 10px 14px;
  border-radius: var(--r-lg);
  background: var(--surface-2);
  box-shadow: inset 0 0 0 1px var(--line);
  font-size: 12.5px;
}

@media (max-width: 760px) {
  .ra-swap { grid-template-columns: 1fr; }
  .ra-swap__ar { transform: rotate(90deg); }
  .ra-bar { bottom: 0; }
  .ra-bar__btns .btn { flex: 1 1 calc(50% - 8px); }
}
"""]
make_page("RS-25", "Room Allocation", "rs-25-room-allocation", "rs-25-room-allocation", "RS-25", main, "\n".join(css) + "\n")
print("RS-25 written")
