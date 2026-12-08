#!/usr/bin/env python3
"""Build the Shift Handover pages (RS-28, FD-39, RT-12, HK-24, MT-15) from the shell of a page of the same module.
Run once:  python build_handover.py   (writes the pages + adds the sidebar item to every page)
"""
import re, sys, html
from pathlib import Path

ROOT = Path(r"D:/PMS (OR) HMS/live screens")
ICON = '<svg class="icon" width="{s}" height="{s}" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#{n}"/></svg>'


def ic(n, s=16):
    return ICON.format(n=n, s=s)


def e(s):
    return html.escape(s, quote=True)


def initials(name):
    parts = [p for p in re.split(r"\s+", name.replace("Chef ", "")) if p]
    return (parts[0][0] + (parts[1][0] if len(parts) > 1 else "")).upper()


# ----------------------------------------------------------------- staff (everyone in the PMS, one primary department each)
STAFF = [
    ("Reservations", [("Anita Menon", "Reservation Manager"), ("Rahul Varma", "Reservation Agent")]),
    ("Front Desk", [("Meera Pillai", "Front Office Manager"), ("Rahul Vijay", "Front Desk Agent"), ("Sneha Joseph", "Front Desk Agent"), ("Thomas Kurian", "Night Front Desk")]),
    ("Sales & Revenue", [("Farah Khan", "Sales Manager"), ("Arjun Das", "Revenue Manager")]),
    ("Housekeeping", [("Sunita Ranjan", "Executive Housekeeper"), ("Reshma Nathan", "Floor Supervisor"), ("Anita Mohan", "Assistant Housekeeper"), ("Beena Thomas", "Room Attendant"), ("Joseph Paul", "Room Attendant"), ("Latha Nathan", "Room Attendant"), ("Saritha K", "Room Attendant")]),
    ("Engineering", [("Rajeev Krishnan", "Chief Engineer"), ("Manoj Varghese", "Shift Engineer"), ("Sajan Thomas", "Shift Engineer"), ("Faisal K", "Shift Engineer (night)"), ("Babu Raj", "Plumber"), ("Renjith R", "Electrician"), ("Suresh K", "Technician")]),
    ("Food & Beverage", [("Dinesh Kurup", "F&B Manager"), ("Farhan Ali", "Outlet Manager"), ("Mathew Joseph", "Executive Chef"), ("Joseph K", "Steward"), ("Vipin R", "Steward"), ("Anju M", "Steward")]),
    ("Accounts", [("George Mathew", "Accounts")]),
    ("Security & Stores", [("Biju Chacko", "Security Supervisor"), ("Latheef P", "Storekeeper")]),
    ("Management", [("Vikram Nair", "General Manager")]),
]

# ----------------------------------------------------------------- per-module data
# note: (id, pri, cat, ref, title, text, by, at, due, assigned, tagged[(name,state)], esc, app, status, flags)
#   state: ack | wait ; esc = (level reached 0..3, text) ; flags subset of {"me","mine","esc","done"}
MODULES = [
    dict(
        code="RS-28", slug="rs-28-shift-handover", folder="reservation", module="Reservations", home="/reservation/rs-01-reservation-dashboard/",
        shell="reservation/rs-27-pick-up-performance/index.html", before_nav="RS-27", after=False, prefix="RS",
        user="Anita Menon", shift_now="Morning", shift_next="Evening", dept_key="Reservations",
        ladder=["Reservation Manager · Anita Menon", "Front Office Manager · Meera Pillai", "General Manager · Vikram Nair"],
        cats=["Group / event", "VIP arrival", "Over-booking", "Rate / inventory", "Channel / OTA", "Deposit / payment", "Guest request", "Other"],
        refs="FK10006", lead="Group cut-offs, VIP arrivals, over-booking decisions and promises made to guests – written once, tagged to the people who must act, followed until resolved.",
        notes=[
            ("01", "urgent", "Over-booking", "Fri 23 Oct · GDLX", "Friday night GDLX is over-sold by 2 rooms", "Two OTA bookings (Booking.com FK10231, MakeMyTrip FK10236) landed after the last room was sold. Waitlist is switched on – approval needed from Sales Manager / FOM before we confirm the walk-out option at The Fern Residency.", "Thomas Kurian", "22 Oct 06:40", "22 Oct 11:00", "Meera Pillai", [("Farah Khan", "wait"), ("Meera Pillai", "wait"), ("Arjun Das", "ack")], (2, "Not acknowledged for 30 min → escalated to the Front Office Manager at 07:10. Next: General Manager at 11:00."), "Sent to 3 phones · seen by 2", "esc", {"me", "esc"}),
            ("02", "high", "Group / event", "GRP-0003", "Cochin Marine Services – rooming list and cut-off", "Rooming list for 4 rooms is still missing 1 name. Cut-off is 25 Oct. Call Mr Menon's office before noon and update RS-15.", "Rahul Varma", "22 Oct 07:10", "22 Oct 12:00", "Anita Menon", [("Rahul Varma", "ack"), ("Farah Khan", "ack")], (0, "Escalates to the Front Office Manager if not acknowledged within 1 hour."), "Sent to 2 phones · seen by 2", "open", {"me"}),
            ("03", "high", "VIP arrival", "FK10216", "Mrs Swathi Sahil – cake and flowers on arrival", "Check-in 12:00 by the Front Office Manager. Premium Suite is allocated; confirm flowers with the florist and tell Housekeeping (HK-23).", "Anita Menon", "22 Oct 08:05", "22 Oct 11:30", "Meera Pillai", [("Meera Pillai", "ack"), ("Sunita Ranjan", "wait")], (1, "Housekeeping did not acknowledge in 1 hour → reminder sent to the Housekeeping owner."), "Sent to 2 phones · seen by 1", "open", {"mine"}),
            ("04", "normal", "Rate / inventory", "Sat 24 Oct", "Close Saturday for corporate rate after 20 rooms", "Revenue plan: stop corporate rate once 20 rooms are sold for Saturday. Restriction is set in RS-04 – please watch the pick-up in the afternoon.", "Arjun Das", "22 Oct 08:30", "22 Oct 17:00", "Rahul Varma", [("Rahul Varma", "ack"), ("Anita Menon", "ack")], (0, "Normal priority – escalates at the end of the shift if still open."), "Sent to 2 phones · seen by 2", "ack", {"me"}),
            ("05", "normal", "Channel / OTA", "Booking.com", "Booking.com partner reference missing on 2 bookings", "FK10228 and FK10230 came through without the partner reference number. Copied from the extranet and saved – nothing more to do.", "Rahul Varma", "21 Oct 21:15", "21 Oct 23:00", "Rahul Varma", [("Anita Menon", "ack")], (0, "Resolved in 40 minutes – no escalation."), "Sent to 1 phone · seen by 1", "done", {"done", "mine"}),
            ("06", "high", "Deposit / payment", "FK10112", "Advance not received – release at 18:00", "Tentative booking FK10112 (2 rooms) releases at 18:00 today if the advance is not received. Remind the guest by WhatsApp at 15:00.", "Thomas Kurian", "21 Oct 23:30", "22 Oct 18:00", "Sneha Joseph", [("Sneha Joseph", "ack"), ("Anita Menon", "wait")], (0, "Escalates to the Reservation Manager 1 hour before the release time."), "Sent to 2 phones · seen by 1", "open", {"me"}),
        ],
        cards_extra=("Reservation shift", [("Anita Menon", "Reservation Manager", "Morning 07:00 – 15:00"), ("Rahul Varma", "Reservation Agent", "Morning 07:00 – 15:00"), ("Thomas Kurian", "Night desk", "Evening 15:00 – 23:00"), ("Farah Khan", "Sales Manager", "General 09:30 – 18:30")]),
    ),
    dict(
        code="FD-39", slug="fd-39-shift-handover", folder="front-desk", module="Front Desk", home="/front-desk/fd-01-front-desk-home/",
        shell="front-desk/fd-27-front-office-log-book/index.html", before_nav=None, after_nav="FD-27", prefix="FD",
        user="Rahul Vijay", shift_now="Morning", shift_next="Evening", dept_key="Front Desk",
        ladder=["Duty Front Desk Supervisor · Sneha Joseph", "Front Office Manager · Meera Pillai", "General Manager · Vikram Nair"],
        cats=["VIP arrival", "Room status", "Guest complaint", "Cashier / payment", "Key / security", "Lost & found", "Guest request", "Other"],
        refs="Room 214", lead="What the outgoing shift must pass on – VIPs, rooms to watch, cash and key matters – with the people who must act tagged, acknowledged and escalated if nobody does.",
        notes=[
            ("01", "urgent", "Key / security", "Floor 4", "Floor 4 master key FM-F4 lost – re-keying in progress", "Security informed. Engineering has re-keyed 11 of 18 locks (WO-2196). Do not issue spare keys for floor 4 rooms without ID check and a second signature.", "Thomas Kurian", "22 Oct 05:50", "22 Oct 12:00", "Meera Pillai", [("Biju Chacko", "ack"), ("Rajeev Krishnan", "wait"), ("Meera Pillai", "wait")], (2, "Not acknowledged by Engineering within 15 min → escalated to the Front Office Manager. Next: General Manager at 12:00."), "Sent to 3 phones · seen by 1", "esc", {"me", "esc"}),
            ("02", "high", "VIP arrival", "FK10216", "Mrs Swathi Sahil – cake and flowers, check-in 12:00", "Front Office Manager will check her in. Room is Premium Suite 517 – ready by 11:30. Welcome drink at the lounge.", "Thomas Kurian", "22 Oct 02:30", "22 Oct 12:00", "Meera Pillai", [("Meera Pillai", "ack"), ("Rahul Vijay", "ack")], (0, "Escalates to the Front Office Manager if not acknowledged within 1 hour."), "Sent to 2 phones · seen by 2", "ack", {"me"}),
            ("03", "high", "Room status", "Room 214", "Room 214 out of order until 26 Oct – do not sell", "AC compressor replacement, engineer visit on 24 Oct. Two enquiries asked for 214 – offer 215 or 216.", "Thomas Kurian", "22 Oct 02:15", "22 Oct 09:00", "Rahul Vijay", [("Rahul Vijay", "ack"), ("Manoj Varghese", "ack")], (0, "Escalates to the Front Office Manager if not acknowledged within 1 hour."), "Sent to 2 phones · seen by 2", "open", {"me"}),
            ("04", "normal", "Cashier / payment", "Cashier 1", "Cash handover ₹6,678 counted and signed", "Counted with Meera Pillai at 07:00 – no difference. Float ₹5,000 stays in the drawer.", "Rahul Vijay", "22 Oct 07:05", "22 Oct 07:30", "Sneha Joseph", [("Sneha Joseph", "ack")], (0, "Normal priority – no escalation set."), "Sent to 1 phone · seen by 1", "done", {"mine", "done"}),
            ("05", "high", "Guest complaint", "Room 308", "Mr Rao (308) – noisy corridor last night", "Guest will speak to the manager at 10:30. Offer a quieter room on the 5th floor if he asks; log the outcome here.", "Rahul Vijay", "22 Oct 08:20", "22 Oct 10:30", "Meera Pillai", [("Meera Pillai", "wait"), ("Sunita Ranjan", "ack")], (2, "Not acknowledged within 30 min → escalated to the Front Office Manager."), "Sent to 2 phones · seen by 1", "open", {"mine"}),
            ("06", "normal", "Lost & found", "LF-2026-0118", "Black umbrella found in the lobby", "Tagged and handed to Housekeeping (LF-2026-0118). Guest from 312 may ask.", "Sneha Joseph", "21 Oct 22:10", "22 Oct 12:00", "Rahul Vijay", [("Rahul Vijay", "ack")], (0, "Normal priority – escalates at the end of the shift."), "Sent to 1 phone · seen by 1", "ack", {"me"}),
        ],
        cards_extra=("Front desk shift", [("Rahul Vijay", "Front Desk Agent", "Morning 07:00 – 15:00"), ("Meera Pillai", "Front Office Manager", "General 09:00 – 18:00"), ("Sneha Joseph", "Front Desk Agent", "Evening 15:00 – 23:00"), ("Thomas Kurian", "Night Front Desk", "Night 23:00 – 07:00")]),
    ),
    dict(
        code="RT-12", slug="rt-12-shift-handover", folder="restaurant-pos", module="Restaurant (F&B)", home="/restaurant-pos/rt-01-pos-home/",
        shell="restaurant-pos/rt-11-outlet-reports/index.html", before_nav="RT-11", prefix="RT",
        user="Farhan Ali", shift_now="Morning", shift_next="Evening", dept_key="Food & Beverage",
        ladder=["Outlet Manager · Farhan Ali", "F&B Manager · Dinesh Kurup", "General Manager · Vikram Nair"],
        cats=["Kitchen / stock", "Table / banquet", "VIP / guest", "Guest complaint", "Equipment", "Staff", "Billing / cash", "Other"],
        refs="Travancore Restaurant", lead="What the next outlet shift must know – items 86'd, banquet set-ups, VIPs, equipment and staff cover – with an owner, a due time and a way up if nobody answers.",
        notes=[
            ("01", "urgent", "Equipment", "Cold room", "Cold room freezer at −12 °C – meat moved", "Engineering called (WO-2235). Fish and meat moved to the walk-in chiller; do not open the freezer. Chef to confirm the lunch menu by 11:00.", "Mathew Joseph", "22 Oct 09:31", "22 Oct 11:00", "Mathew Joseph", [("Manoj Varghese", "ack"), ("Dinesh Kurup", "wait"), ("Farhan Ali", "ack")], (2, "Not acknowledged by the Outlet Manager in 15 min → escalated to the F&B Manager. Next: General Manager at 11:00."), "Sent to 3 phones · seen by 2", "esc", {"me", "esc"}),
            ("02", "high", "Kitchen / stock", "Seafood Grill", "Karimeen 86'd for lunch and dinner", "No delivery today. Offer pearl spot or prawns. Menu on the KDS is switched off (KT-05) – servers please tell guests before ordering.", "Mathew Joseph", "22 Oct 07:20", "22 Oct 12:00", "Farhan Ali", [("Joseph K", "ack"), ("Vipin R", "ack"), ("Anju M", "wait")], (0, "Escalates to the F&B Manager if not acknowledged within 1 hour."), "Sent to 3 phones · seen by 2", "ack", {"me"}),
            ("03", "high", "Table / banquet", "Periyar hall", "Cochin Marine Services – 40 covers at 19:30", "Set-up in Periyar Hall by 17:30, veg and non-veg counters, one Jain meal. BEO is approved – see BQ-06.", "Farhan Ali", "22 Oct 08:10", "22 Oct 17:30", "Joseph K", [("Joseph K", "ack"), ("Vipin R", "wait")], (0, "Escalates to the F&B Manager 2 hours before the due time."), "Sent to 2 phones · seen by 1", "open", {"mine"}),
            ("04", "normal", "VIP / guest", "Room 517", "Mrs Sahil – no onion and garlic, evening arrival", "Allergy note added to the guest profile. Tell the chef before the 19:00 order.", "Farhan Ali", "22 Oct 08:40", "22 Oct 18:00", "Mathew Joseph", [("Mathew Joseph", "ack")], (0, "Normal priority – escalates at the end of the shift."), "Sent to 1 phone · seen by 1", "open", {"mine"}),
            ("05", "normal", "Billing / cash", "Check 4607", "Card batch matched – no difference", "HDFC-03 slip matched the card sales. Breakfast shift closed with ₹6,678 cash handed over.", "Farhan Ali", "22 Oct 09:30", "22 Oct 10:00", "Farhan Ali", [("George Mathew", "ack")], (0, "Resolved – no escalation."), "Sent to 1 phone · seen by 1", "done", {"done", "mine"}),
            ("06", "normal", "Staff", "Evening shift", "Anju M on leave tomorrow – need one steward", "Ask the banquet team for a steward for the 19:00 – 23:00 shift on Friday.", "Farhan Ali", "22 Oct 08:50", "22 Oct 16:00", "Dinesh Kurup", [("Dinesh Kurup", "wait")], (0, "Normal priority – escalates at the end of the shift."), "Sent to 1 phone · not seen yet", "open", {"mine"}),
        ],
        cards_extra=("Outlet shift", [("Farhan Ali", "Outlet Manager", "Morning 06:30 – 15:00"), ("Joseph K", "Steward", "Morning 06:30 – 15:00"), ("Vipin R", "Steward", "Evening 15:00 – 23:30"), ("Mathew Joseph", "Executive Chef", "General 09:00 – 18:00")]),
    ),
    dict(
        code="HK-24", slug="hk-24-shift-handover", folder="housekeeping", module="Housekeeping", home="/housekeeping/hk-01-housekeeping-dashboard/",
        shell="housekeeping/hk-23-vip-and-special-preparations/index.html", after_nav="HK-19", prefix="HK",
        user="Anita Mohan", shift_now="Morning", shift_next="Evening", dept_key="Housekeeping",
        ladder=["Floor Supervisor · Reshma Nathan", "Executive Housekeeper · Sunita Ranjan", "General Manager · Vikram Nair"],
        cats=["Room readiness", "VIP preparation", "Maintenance", "Linen / amenities", "Public area", "Staff cover", "Key control", "Other"],
        refs="Room 214", lead="Rooms to watch, VIP set-ups, linen and cover for the next shift – tag the supervisor or attendant who must act and follow it until it is done.",
        notes=[
            ("01", "urgent", "VIP preparation", "Room 517", "Premium Suite 517 ready by 11:30 for Mrs Sahil", "Fresh flowers, GM note and the hypo-allergenic pillow set. Departure of Mr Mohan is at 12:00 – start the room the minute he leaves.", "Latha Nathan", "21 Oct 22:40", "22 Oct 11:30", "Reshma Nathan", [("Reshma Nathan", "wait"), ("Joseph Paul", "ack"), ("Sunita Ranjan", "wait")], (2, "Not acknowledged within 15 min → escalated to the Executive Housekeeper. Next: General Manager at 11:30."), "Sent to 3 phones · seen by 1", "esc", {"me", "esc"}),
            ("02", "high", "Staff cover", "S6 · Floor 5", "Lissy George on leave tomorrow – S6 needs cover", "Temporary staff requested from Kochi Facility Services. Check the roster (HK-07) before 15:00 and confirm the name here.", "Reshma Nathan", "22 Oct 09:20", "22 Oct 15:00", "Sunita Ranjan", [("Sunita Ranjan", "wait"), ("Anita Mohan", "ack")], (0, "Escalates to the Executive Housekeeper if not acknowledged within 1 hour."), "Sent to 2 phones · seen by 1", "open", {"me"}),
            ("03", "high", "Maintenance", "Room 214", "Room 214 out of order until 26 Oct – do not enter", "AC compressor. Engineering visit on 24 Oct (WO-2214). Mark the room in HK-11 and keep the door locked.", "Sunita Ranjan", "21 Oct 11:10", "26 Oct 12:00", "Joseph Paul", [("Joseph Paul", "ack"), ("Manoj Varghese", "ack")], (0, "Escalates to the Executive Housekeeper if not acknowledged within 1 hour."), "Sent to 2 phones · seen by 2", "ack", {"me"}),
            ("04", "normal", "Linen / amenities", "Linen room", "Bath towels – par short by 40 on floor 3", "Laundry returns at 13:00. Borrow 40 from floor 2 until then and write it in the linen book.", "Beena Thomas", "22 Oct 08:20", "22 Oct 13:00", "Anita Mohan", [("Anita Mohan", "ack")], (0, "Normal priority – escalates at the end of the shift."), "Sent to 1 phone · seen by 1", "open", {"me"}),
            ("05", "normal", "Public area", "Pool deck", "Pool deck cleaning moved to 14:00", "Fire drill at 11:00 – all attendants gather at the lobby. Pool deck after lunch.", "Anita Mohan", "22 Oct 09:00", "22 Oct 14:00", "Reshma Nathan", [("Reshma Nathan", "ack")], (0, "Normal priority – escalates at the end of the shift."), "Sent to 1 phone · seen by 1", "ack", {"mine"}),
            ("06", "normal", "Key control", "FM-F4", "Floor master key FM-F4 re-keying – 11 of 18 done", "Spare keys to be issued only against signature (HK-22). Engineering finishes floor 4 by evening.", "Anita Mohan", "21 Oct 17:30", "21 Oct 18:00", "Sunita Ranjan", [("Sunita Ranjan", "ack")], (0, "Resolved – no escalation."), "Sent to 1 phone · seen by 1", "done", {"done", "mine"}),
        ],
        cards_extra=("Housekeeping shift", [("Anita Mohan", "Assistant Housekeeper", "Morning 07:00 – 15:00"), ("Reshma Nathan", "Floor Supervisor", "Morning 07:00 – 15:00"), ("Sunita Ranjan", "Executive Housekeeper", "General 08:30 – 17:30"), ("Latha Nathan", "Room Attendant", "Evening 15:00 – 23:00")]),
    ),
    dict(
        code="MT-15", slug="mt-15-shift-handover", folder="engineering-and-maintenance", module="Engineering", home="/engineering-and-maintenance/mt-01-engineering-dashboard/",
        shell="engineering-and-maintenance/mt-13-engineering-reports/index.html", after_nav="MT-12", prefix="MT",
        user="Manoj Varghese", shift_now="Morning", shift_next="Evening", dept_key="Engineering",
        ladder=["Shift Engineer · Manoj Varghese", "Chief Engineer · Rajeev Krishnan", "General Manager · Vikram Nair"],
        cats=["Breakdown", "Preventive maintenance", "Safety", "Power / DG / utilities", "Contractor / AMC", "Guest room", "Statutory", "Other"],
        refs="WO-2235", lead="Open jobs, plant status and promises made to guests and contractors – passed to the next shift with owners tagged, acknowledged on the phone and escalated if a breakdown is not picked up.",
        notes=[
            ("01", "urgent", "Breakdown", "WO-2235", "Cold room freezer at −12 °C – compressor suspect", "Meat moved to the walk-in chiller. Hotel Kitchen Systems technician is on site; Renjith on the way. Keep the kitchen informed every 30 minutes.", "Manoj Varghese", "22 Oct 09:31", "22 Oct 12:00", "Renjith R", [("Renjith R", "ack"), ("Mathew Joseph", "ack"), ("Rajeev Krishnan", "wait")], (2, "Not acknowledged within 15 min → escalated to the Chief Engineer. Next: General Manager at 12:00."), "Sent to 3 phones · seen by 2", "esc", {"me", "esc"}),
            ("02", "high", "Guest room", "WO-2233", "Room 218 no hot water – Babu Raj sent", "Water heater element suspected. Guest has been offered room 219 for the morning; confirm with the Front Office.", "Manoj Varghese", "22 Oct 08:55", "22 Oct 11:00", "Babu Raj", [("Babu Raj", "ack"), ("Meera Pillai", "wait")], (0, "Escalates to the Chief Engineer if not resolved by the due time."), "Sent to 2 phones · seen by 1", "open", {"mine"}),
            ("03", "high", "Power / DG / utilities", "DG 1", "DG ran 19 min at 05:12 – diesel 5,540 l", "KSEB power cut 05:12–05:31, DG 1 took the load in 9 seconds. Order diesel if the level falls under 5,000 l.", "Faisal K", "22 Oct 05:40", "22 Oct 09:00", "Manoj Varghese", [("Manoj Varghese", "ack"), ("Latheef P", "wait")], (0, "Escalates to the Chief Engineer if not acknowledged within 1 hour."), "Sent to 2 phones · seen by 1", "ack", {"me"}),
            ("04", "normal", "Safety", "WO-2196", "Floor 4 re-keying – 11 of 18 locks done", "Remaining 7 locks this evening. Housekeeping issues keys only against signature.", "Faisal K", "22 Oct 05:50", "22 Oct 20:00", "Sajan Thomas", [("Sajan Thomas", "wait"), ("Sunita Ranjan", "ack")], (0, "Normal priority – escalates at the end of the shift."), "Sent to 2 phones · seen by 1", "open", {"me"}),
            ("05", "normal", "Contractor / AMC", "WO-2210", "AC compressor for room 214 arrives 24 Oct", "Vendor confirmed by phone. Keep the room blocked until 26 Oct.", "Manoj Varghese", "22 Oct 09:10", "24 Oct 10:00", "Sajan Thomas", [("Sajan Thomas", "ack")], (0, "Normal priority – escalates at the end of the shift."), "Sent to 1 phone · seen by 1", "ack", {"mine"}),
            ("06", "normal", "Statutory", "Lift 2", "Lift 2 inspection certificate – renew by 31 Oct", "Contractor visit booked for 28 Oct. Certificate copy goes to the compliance register (MT-11).", "Rajeev Krishnan", "21 Oct 16:00", "21 Oct 18:00", "Manoj Varghese", [("Manoj Varghese", "ack")], (0, "Resolved – no escalation."), "Sent to 1 phone · seen by 1", "done", {"done"}),
        ],
        cards_extra=("Engineering shift", [("Manoj Varghese", "Shift Engineer", "Morning 07:00 – 15:00"), ("Renjith R", "Electrician", "Morning 07:00 – 15:00"), ("Sajan Thomas", "Shift Engineer", "Evening 15:00 – 23:00"), ("Faisal K", "Shift Engineer", "Night 23:00 – 07:00")]),
    ),
]

NAV_ICON = "message-circle"


def nav_item(indent, m):
    p = " " * indent
    return (f'{p}<a class="nav__item" href="/{m["folder"]}/{m["slug"]}/" data-nav="{m["code"]}" title="Shift Handover">\n'
            f'{p}  {ic(NAV_ICON, 20)}\n'
            f'{p}  <span class="nav__label">Shift Handover</span>\n'
            f'{p}</a>\n')


def nav_block(code):
    return re.compile(r'(?P<ind>[ \t]*)<a class="nav__item[^"]*" href="[^"]*" data-nav="%s"[^>]*>.*?</a>\n' % re.escape(code), re.S)


# ----------------------------------------------------------------- page body
def person_chip(name, state=None, own=False):
    cls = "hn-p"
    sub = ""
    if state == "ack":
        cls += " hn-p--ack"; sub = "<small>acknowledged</small>"
    elif state == "wait":
        cls += " hn-p--wait"; sub = "<small>waiting</small>"
    if own:
        cls += " hn-p--own"
    return f'<span class="{cls}"><i>{initials(name)}</i>{e(name)}{sub}</span>'


def lvl_of(n):
    return n[11][0]


def note_html(m, n):
    (nid, pri, cat, ref, title, text, by, at, due, assigned, tagged, esc, app, status, flags) = n
    code = f'HN-{m["prefix"]}-0422-{nid}'
    classes = ["hn", f"hn--{pri}"]
    fl = set(flags)
    if status != "done":
        classes.append("is-open")
    if "me" in fl: classes.append("is-me")
    if "mine" in fl: classes.append("is-mine")
    if lvl_of(n) >= 2 and status != "done": classes.append("is-esc")
    if status == "done": classes.append("is-done")
    lad = []
    lvl, esc_txt = esc
    cur = max(lvl, 1)
    for i, nm in enumerate(m["ladder"]):
        short = nm.split(" · ")[0]
        lv = i + 1
        if status == "done":
            c = "is-done" if lv == 1 else ""
        elif lv < cur:
            c = "is-done"
        elif lv == cur and lvl >= 2:
            c = "is-now"
        elif lv == cur:
            c = "is-wait"
        else:
            c = ""
        mark = ic("check", 12) if c == "is-done" else (ic("bell-ring", 12) if c in ("is-now", "is-wait") else "")
        lad.append('<li class="%s">%sLevel %d · %s</li>' % (c, mark, lv, e(short)))
    tagged_html = "".join(person_chip(nm, st) for nm, st in tagged)
    pri_lab = {"urgent": "Urgent", "high": "High", "normal": "Normal"}[pri]
    status_lab = "Resolved" if status == "done" else ("Escalated" if lvl_of(n) >= 2 else {"open": "Open", "ack": "Acknowledged", "esc": "Escalated"}[status])
    acts = []
    if status == "done":
        acts.append(f'<a class="btn" href="#hnd-reply" data-opens="{m["code"]}-reply">{ic("message-circle")}Reply</a>')
        acts.append(f'<a class="btn" href="#flow-done">{ic("history")}Reopen</a>')
    else:
        primary = "btn btn--sm btn--primary" if ("me" in fl and status in ("open", "esc")) else "btn btn--sm"
        acts.append(f'<a class="{primary}" href="#flow-done">{ic("check")}Acknowledge</a>')
        acts.append(f'<a class="btn btn--sm" href="#hnd-reply" data-opens="{m["code"]}-reply">{ic("message-circle", 14)}Reply</a>')
        acts.append(f'<a class="btn btn--sm" href="#hnd-esc" data-opens="{m["code"]}-escalate">{ic("arrow-up", 14)}Escalate now</a>')
        acts.append(f'<a class="btn btn--sm" href="#flow-done">{ic("check-circle", 14)}Resolve</a>')
    return f'''<li class="{" ".join(classes)}" id="{code}" data-code="{m["code"]}-note">
                <div class="hn__top"><span class="hn__pri hn__pri--{pri}">{pri_lab}</span><span class="hn__cat">{e(cat)}</span><span>{e(ref)}</span><span class="hn__cat">{status_lab}</span><span class="hn__no">{code}</span></div>
                <h3 class="hn__t">{e(title)}</h3>
                <p class="hn__txt">{e(text)}</p>
                <div class="hn__meta"><span>{ic("user", 13)}{e(by)}</span><span>{ic("clock", 13)}{e(at)}</span><span>{ic("arrow-right", 13)}for the {m["shift_next"] if m["shift_now"] == "Morning" else m["shift_now"]} shift</span><span>{ic("timer", 13)}due {e(due)}</span></div>
                <div class="hn__row"><span class="hn__k">Assigned to</span>{person_chip(assigned, None, True)}</div>
                <div class="hn__row"><span class="hn__k">Tagged</span>{tagged_html}</div>
                <div class="hn__esc"><ul class="hn-lad" aria-label="Escalation ladder">{"".join(lad)}</ul><small>{e(esc_txt)}</small></div>
                <div class="hn__app">{ic("smartphone", 14)}<span><b>Mobile app</b> · {e(app)}</span><span>{ic("bell-ring", 14)} in-app notification</span></div>
                <div class="hn__a">{"".join(acts)}</div>
              </li>'''


def staff_picker(m):
    groups = []
    for dept, people in STAFF:
        cls = "hnd-grp"
        if dept == m["dept_key"]:
            cls += " is-this"
        if dept == "Management":
            cls += " is-mgmt"
        chips = "".join(
            f'<label class="hnd-chip"><input type="checkbox" name="tag" value="{e(nm)}"><span><i>{initials(nm)}</i><b>{e(nm)}<small>{e(role)}</small></b></span></label>'
            for nm, role in people)
        groups.append(f'<div class="{cls}"><h3>{e(dept)}</h3><div class="hnd-grp__c">{chips}</div></div>')
    return "".join(groups)


def select(idn, label, opts, hint="", req=False, sel=0):
    o = "".join('<option%s>%s</option>' % (" selected" if i == sel else "", e(x)) for i, x in enumerate(opts))
    chev = ic("chevron-down").replace('class="icon"', 'class="icon field__chevron"')
    star = ' <span class="field__req" title="Required">*</span>' if req else ""
    hint_html = '<span class="field__hint">%s</span>' % e(hint) if hint else ""
    return ('<div class="field" data-fw="s"><label class="field__label" for="%s">%s%s</label>'
            '<div class="field__wrap"><select class="field__input field__input--select" id="%s" name="%s">%s</select>%s</div>%s</div>'
            % (idn, e(label), star, idn, idn, o, chev, hint_html))


def modals(m):
    code = m["code"]
    people = [nm for _, ps in STAFF for nm, _ in ps]
    assign_opts = ["Anyone on the next shift"] + people
    ladder_opts = [x for x in m["ladder"]]
    new_note = f'''<div class="modal modal--lg" id="hnd-new" data-code="{code}-new" role="dialog" aria-modal="true" aria-labelledby="hnd-new-t"><a class="modal__backdrop" href="#main" aria-label="Close without saving" tabindex="-1"></a><form class="modal__box" action="/{m["folder"]}/{m["slug"]}/#flow-done" method="get"><div class="modal__head"><a class="modal__back" href="#main">← Back</a><div><h2 class="modal__title" id="hnd-new-t">New handover note</h2><p class="modal__desc">Write it once. Tag the people who must see it, give it an owner and a due time, and choose how it escalates. It goes to their mobile app and the screen.</p></div><a class="modal__close" href="#main" aria-label="Close">{ic("x", 18)}</a></div>
<div class="modal__body"><div class="hnd-form">
<fieldset class="hnd-sec"><legend>The note</legend>
<div class="s-grid2">
<div class="field field--wide"><label class="field__label" for="hn-title">Title <span class="field__req" title="Required">*</span></label><input class="field__input" id="hn-title" name="title" maxlength="90" required placeholder="One line – what the next shift needs to know"></div>
<div class="field field--wide"><label class="field__label" for="hn-text">Note <span class="field__req" title="Required">*</span></label><textarea class="field__input field__input--area" id="hn-text" name="note" rows="3" maxlength="1500" required></textarea><span class="field__hint">Facts, what was promised, what must be done. No card numbers or passwords.</span></div>
{select("hn-cat", "Category", m["cats"], "Categories of this department", True)}
<div class="field"><label class="field__label" for="hn-ref">Room / booking / job</label><input class="field__input" id="hn-ref" name="ref" maxlength="40" placeholder="e.g. {m["refs"]}"></div>
<div class="field field--wide"><span class="field__label">Priority</span><div class="hnd-pri" role="radiogroup" aria-label="Priority"><label><input type="radio" name="pri" value="normal" checked><span>Normal</span></label><label><input type="radio" name="pri" value="high"><span>High</span></label><label><input type="radio" name="pri" value="urgent"><span>Urgent</span></label></div></div>
<div class="field"><label class="field__label" for="hn-att">Photo or file</label><input class="field__input" id="hn-att" type="file" name="files" multiple accept="image/*,.pdf"><span class="field__hint">Up to 5 files</span></div>
</div></fieldset>
<fieldset class="hnd-sec"><legend>Who must see it</legend>
<div class="s-grid2">
{select("hn-shift", "Hand over to", ["Evening shift (15:00)", "Night shift (23:00)", "Morning shift tomorrow (07:00)", "Everyone on duty now"], "The shift that receives the note")}
{select("hn-own", "Owner – assigned to", assign_opts, "One person is responsible until it is resolved")}
<div class="field"><label class="field__label" for="hn-due">Due</label><input class="field__input" id="hn-due" name="due" type="datetime-local" value="2026-10-22T15:00" min="2026-10-22T09:44"></div>
</div>
<div><span class="field__label">Tag staff</span>
<div class="hnd-dept" role="radiogroup" aria-label="Show staff of"><input class="hnd-r" type="radio" name="hd" id="hd-all" checked><label for="hd-all">All departments</label><input class="hnd-r" type="radio" name="hd" id="hd-this"><label for="hd-this">{e(m["dept_key"])}</label><input class="hnd-r" type="radio" name="hd" id="hd-mgmt"><label for="hd-mgmt">Management</label></div>
<div class="hnd-staff" role="group" aria-label="Staff in the PMS">{staff_picker(m)}</div>
<span class="field__hint">Anyone with a PMS user and the mobile app can be tagged – other departments as well. Tagged people must acknowledge.</span></div>
</fieldset>
<fieldset class="hnd-sec"><legend>Mobile app and escalation</legend>
<label class="hnd-sw check"><input class="check__input" type="checkbox" name="push" checked><span class="check__box"></span><span>Send to the Aviv mobile app<small>Push notification to every tagged person and the owner. Seen / not seen is tracked.</small></span></label>
<label class="hnd-sw check"><input class="check__input" type="checkbox" name="sms"><span class="check__box"></span><span>Also send an SMS if not seen within 15 minutes<small>Only for urgent notes. The SMS gateway is simulated in this version.</small></span></label>
<label class="hnd-sw check"><input class="check__input" id="es-on" type="checkbox" name="esc" checked><span class="check__box"></span><span>Escalate if nobody acknowledges or resolves it<small>The note moves up the ladder below. Each level is notified on the mobile app.</small></span></label>
<div class="hnd-esc-body s-grid2">
{select("hn-e1", "Escalate if not acknowledged within", ["15 minutes (urgent)", "30 minutes", "1 hour (high)", "2 hours", "Before the shift ends (normal)"], "Defaults by priority are set by the General Manager", sel=2)}
{select("hn-e2", "Escalate if not resolved by the due time", ["Yes – one level up", "Yes – straight to the General Manager", "No"], "")}
{select("hn-e3", "First level to notify", ladder_opts, "Escalation ladder of " + m["module"])}
{select("hn-e4", "Remind the owner every", ["15 minutes", "30 minutes", "1 hour", "Do not remind"], "Until acknowledged", sel=1)}
</div></fieldset>
</div></div>
<div class="modal__foot"><a class="btn" href="#main">Cancel</a><button class="btn btn--primary" type="submit" data-leads-to="{code}">{ic("send", 16)}Send handover note</button></div></form></div>'''
    reply = f'''<div class="modal modal--sm" id="hnd-reply" data-code="{code}-reply" role="dialog" aria-modal="true" aria-labelledby="hnd-reply-t"><a class="modal__backdrop" href="#main" aria-label="Close without saving" tabindex="-1"></a><form class="modal__box" action="/{m["folder"]}/{m["slug"]}/#flow-done" method="get"><div class="modal__head"><a class="modal__back" href="#main">← Back</a><div><h2 class="modal__title" id="hnd-reply-t">Reply to the note</h2><p class="modal__desc">Everyone tagged on the note sees the reply on the screen and on the mobile app.</p></div><a class="modal__close" href="#main" aria-label="Close">{ic("x", 18)}</a></div><div class="modal__body"><div class="field field--wide"><label class="field__label" for="hr-txt">Reply <span class="field__req" title="Required">*</span></label><textarea class="field__input field__input--area" id="hr-txt" name="reply" rows="3" maxlength="500" required></textarea></div><label class="check"><input class="check__input" type="checkbox" name="ack" checked><span class="check__box"></span>Also acknowledge the note</label></div><div class="modal__foot"><a class="btn" href="#main">Cancel</a><button class="btn btn--primary" type="submit">Send reply</button></div></form></div>'''
    esc_opts = m["ladder"] + ["Straight to the General Manager"]
    esc = f'''<div class="modal modal--sm" id="hnd-esc" data-code="{code}-escalate" role="dialog" aria-modal="true" aria-labelledby="hnd-esc-t"><a class="modal__backdrop" href="#main" aria-label="Close without saving" tabindex="-1"></a><form class="modal__box" action="/{m["folder"]}/{m["slug"]}/#flow-done" method="get"><div class="modal__head"><a class="modal__back" href="#main">← Back</a><div><h2 class="modal__title" id="hnd-esc-t">Escalate now</h2><p class="modal__desc">Move the note up without waiting for the timer. The next level is notified at once on the mobile app and the reason is written to the audit log.</p></div><a class="modal__close" href="#main" aria-label="Close">{ic("x", 18)}</a></div><div class="modal__body"><div class="s-grid2">{select("he-to", "Escalate to", esc_opts, "", True, 1)}{select("he-by", "Notify by", ["Mobile app", "Mobile app and SMS", "Mobile app and phone call"], "")}<div class="field field--wide"><label class="field__label" for="he-why">Reason <span class="field__req" title="Required">*</span></label><textarea class="field__input field__input--area" id="he-why" name="reason" rows="3" maxlength="300" required placeholder="Why this cannot wait"></textarea></div></div></div><div class="modal__foot"><a class="btn" href="#main">Cancel</a><button class="btn btn--primary" type="submit">{ic("arrow-up", 16)}Escalate</button></div></form></div>'''
    return new_note + reply + esc


def counts(m):
    n = m["notes"]
    allc = len(n)
    openc = sum(1 for x in n if x[13] != "done")
    me = sum(1 for x in n if "me" in x[14])
    mine = sum(1 for x in n if "mine" in x[14])
    escc = sum(1 for x in n if lvl_of(x) >= 2 and x[13] != "done")
    done = sum(1 for x in n if x[13] == "done")
    pend = sum(1 for x in n if any(s == "wait" for _, s in x[10]) and x[13] != "done")
    return dict(all=allc, open=openc, me=me, mine=mine, esc=escc, done=done, pend=pend)


def main_html(m):
    c = counts(m)
    code = m["code"]
    notes = "\n              ".join(note_html(m, x) for x in m["notes"])
    lad_items = "".join(f'<li><span>{i+1}</span><span>{e(x.split(" · ")[1])}<small>{e(x.split(" · ")[0])}</small></span></li>' for i, x in enumerate(m["ladder"]))
    title, crew = m["cards_extra"]
    crew_html = "".join(f'<tr><td>{e(a)}<br><small>{e(b)}</small></td><td>{e(cc)}</td></tr>' for a, b, cc in crew)
    return f'''<main class="app__content" id="main" data-code="{code}" tabindex="-1">
          <header class="page-header">
            <div class="page-header__top">
              <nav class="breadcrumb" aria-label="Breadcrumb">
                <ol>
                  <li><a href="/common/cm-06-home-launcher/">Home</a></li>
                  <li>{ic("chevron-right", 14)}<a href="{m["home"]}">{e(m["module"])}</a></li>
                  <li>{ic("chevron-right", 14)}<span aria-current="page">Shift Handover</span></li>
                </ol>
              </nav>
            </div>
            <div class="page-header__row">
              <div class="page-header__text"><h1 class="page-header__title">Shift Handover</h1></div>
              <span class="code-chip" title="Screen code">{code}</span>
              <div class="page-header__actions"><a class="btn ph-ic" href="#flow-done">{ic("printer")}Print handover</a><a class="btn btn--primary" href="#hnd-new" data-opens="{code}-new">{ic("plus", 18)}New handover note</a></div>
            </div>
          </header>
          <div class="hnd" data-code="{code}-board">
            <input class="hnd-r" type="radio" name="hv" id="hv-open" checked aria-label="Show: Open"><input class="hnd-r" type="radio" name="hv" id="hv-me" aria-label="Show: For me"><input class="hnd-r" type="radio" name="hv" id="hv-mine" aria-label="Show: I created"><input class="hnd-r" type="radio" name="hv" id="hv-esc" aria-label="Show: Escalated"><input class="hnd-r" type="radio" name="hv" id="hv-done" aria-label="Show: Resolved"><input class="hnd-r" type="radio" name="hv" id="hv-all" aria-label="Show: All">
            <section class="hnd-hero" aria-label="Handover">
              <div><span class="hnd-hero__kick">{m["shift_now"]} shift · handover to the {m["shift_next"].lower()} shift at 15:00 · Thu 22 Oct 2026</span>
                <p class="hnd-hero__lead">{e(m["lead"])}</p></div>
              <ul class="hnd-kpis"><li><b>{c["open"]}</b>open notes</li><li class="is-warn"><b>{c["pend"]}</b>waiting for an acknowledgement</li><li class="is-bad"><b>{c["esc"]}</b>escalated</li><li><b>{c["done"]}</b>resolved today</li></ul>
            </section>
            <div class="hnd-views" role="radiogroup" aria-label="Show">
              <label for="hv-open">Open<b class="num">{c["open"]}</b></label><label for="hv-me">For me<b class="num">{c["me"]}</b></label><label for="hv-mine">I created<b class="num">{c["mine"]}</b></label><label for="hv-esc">Escalated<b class="num">{c["esc"]}</b></label><label for="hv-done">Resolved<b class="num">{c["done"]}</b></label><label for="hv-all">All<b class="num">{c["all"]}</b></label>
            </div>
            <div class="hnd-grid">
              <ol class="hnd-list" data-code="{code}-list">
              {notes}
              </ol>
              <aside class="hnd-side">
                <section class="hnd-card" data-code="{code}-ladder"><h2>Escalation ladder</h2><p>If a note is not acknowledged or resolved, it moves up one level and the person is notified on the mobile app.</p><ol class="hnd-lv">{lad_items}</ol><p style="margin-top:10px">Timers by priority: urgent 15 min · high 1 hour · normal end of shift. Set by the General Manager in <a class="hnd-link" href="/dashboards-and-approvals-setup/das-01-approval-types-and-escalation/" data-leads-to="DAS-01">Dashboards &amp; Approvals Setup</a>.</p></section>
                <section class="hnd-card" data-code="{code}-app"><h2>Mobile app delivery</h2><ul class="hnd-bars"><li><span>Delivered to phones</span><b class="num">11 of 12</b><i style="--w:92%"></i></li><li><span>Seen</span><b class="num">8 of 12</b><i style="--w:67%"></i></li><li><span>Acknowledged</span><b class="num">6 of 12</b><i style="--w:50%"></i></li></ul><p style="margin-top:10px">1 phone has no app installed or is offline – the note stays on this screen.</p></section>
                <section class="hnd-card" data-code="{code}-crew"><h2>{e(title)} · 22 Oct</h2><table class="hnd-tm" data-nosort><caption class="sr-only">{e(title)}</caption><thead><tr><th scope="col">Name</th><th scope="col">Shift</th></tr></thead><tbody>{crew_html}</tbody></table></section>
              </aside>
            </div>
          </div>
          {modals(m)}
          <div class="modal modal--sm" id="flow-done" data-flow="flow-done" role="dialog" aria-modal="true" aria-labelledby="flow-done-t"><a class="modal__backdrop" href="#" aria-label="Close" tabindex="-1"></a><div class="modal__box"><div class="modal__head"><div><h2 class="modal__title" id="flow-done-t">Done</h2></div><a class="modal__close" href="#" aria-label="Close"></a></div><div class="modal__body"><p class="field__hint">The action is recorded with your name and the time. In the live system the people tagged are told on their mobile app, and the note keeps its place on the escalation ladder until it is acknowledged or resolved.</p></div><div class="modal__foot"><a class="btn btn--primary" href="#">OK</a></div></div></div>
          <details class="helpbox">
            <summary>{ic("help", 18)} Help for this screen <span class="code-chip">{code}</span></summary>
            <dl class="helpbox__body">
              <dt>What it is for</dt><dd>Hand over what the next shift must know, tag the staff who must act, follow it to the end and escalate it if nobody answers.</dd>
              <dt>Opened from</dt><dd>{e(m["module"])} menu · Shift Handover</dd>
              <dt>Leads to</dt><dd>The rooms, bookings and jobs named in the notes; escalation rules in DAS-01</dd>
              <dt>Note</dt><dd>Static screen (HTML and CSS only): the layout, fields and sample data. Sending, mobile-app delivery and the escalation timers run when the backend is connected.</dd>
            </dl>
          </details>
        </main>'''


def build_page(m):
    shell = (ROOT / m["shell"]).read_text(encoding="utf-8")
    # head
    new_title = "Shift Handover · Aviv PMS"
    shell = re.sub(r"<title>.*?</title>", f"<title>{new_title}</title>", shell, count=1, flags=re.S)
    css_name = f'{m["slug"]}.css'
    shell, k = re.subn(r'<link rel="stylesheet" href="(?!/)[^"]+\.css">', f'<link rel="stylesheet" href="/css/aviv/handover.css">\n    <link rel="stylesheet" href="{css_name}">', shell, count=1)
    assert k == 1, m["shell"]
    shell = re.sub(r'<body data-screen="[^"]*" data-code="[^"]*"', f'<body data-screen="{m["code"]}" data-code="{m["code"]}"', shell, count=1)
    # nav: clear active, set new
    def clr(mo):
        return mo.group(0).replace(" is-active", "").replace(' aria-current="page"', "")
    shell = re.sub(r'<a class="nav__item[^"]*" href="[^"]*" data-nav="[^"]*"[^>]*>', clr, shell)
    shell = shell.replace('<a class="nav__item" href="/%s/%s/" data-nav="%s"' % (m["folder"], m["slug"], m["code"]),
                          '<a class="nav__item is-active" href="/%s/%s/" data-nav="%s" aria-current="page"' % (m["folder"], m["slug"], m["code"]), 1)
    assert 'is-active" href="/%s/%s/"' % (m["folder"], m["slug"]) in shell, "nav item not found in shell " + m["shell"]
    # main
    a = shell.index("<main")
    b = shell.index("</main>") + len("</main>")
    shell = shell[:a] + main_html(m) + shell[b:]
    out_dir = ROOT / m["folder"] / m["slug"]
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "index.html").write_text(shell, encoding="utf-8", newline="")
    (out_dir / css_name).write_text(f"/* {css_name}: Shift Handover. All rules are in css/aviv/handover.css. */\n", encoding="utf-8", newline="")
    print("built", m["code"], len(shell))


def add_nav():
    done = 0
    for path in ROOT.rglob("*.html"):
        rel = path.relative_to(ROOT).as_posix()
        if rel.startswith(("docs/", "node_modules/", ".git/")):
            continue
        t = path.read_text(encoding="utf-8")
        if 'data-nav="RS-06"' not in t or 'data-nav="RS-28"' in t:
            continue
        new = t
        for m in MODULES:
            anchor = m.get("after_nav") or m.get("before_nav")
            blk = nav_block(anchor)
            mm = blk.search(new)
            if not mm:
                continue
            ind = len(mm.group("ind"))
            if m.get("after_nav"):
                new = new[:mm.end()] + nav_item(ind, m) + new[mm.end():]
            else:
                new = new[:mm.start()] + nav_item(ind, m) + new[mm.start():]
        if new != t:
            path.write_text(new, encoding="utf-8", newline="")
            done += 1
    print("sidebar updated on", done, "pages")


if __name__ == "__main__":
    if "--nav" in sys.argv or len(sys.argv) == 1:
        add_nav()
    if "--pages" in sys.argv or len(sys.argv) == 1:
        for m in MODULES:
            build_page(m)
