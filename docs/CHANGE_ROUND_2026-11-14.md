# Change round 2026-11-14 (user)

Continue from the first row that is not `Done`. Update the row after each item.

| # | Screen | Change | Status |
|---|---|---|---|
| 1 | RS-14 Group – Rooms & rates | Meal plan can be ticked per night (CP night 1, MAP night 2 …) for the group's guests | Done – RS-14 Rates & meals: tick plans per night + default; each room picks per night; New group form has the per-night tick grid |
| 2 | RS-05 Stay → Billing | Guarantee + Guarantee method move to the Billing tab | Done – Billing → "Guarantee & auto release" |
| 3 | RS-05 Stay → Billing | Auto release moves to the Billing tab | Done – Billing; the Tentative status still drives it |
| 4 | RS-05 Stay | Remove "Company / travel agent" and "Group block" from the reservation | Done – removed from Stay |
| 5 | RS-05 Stay | Remove the "Room, meal plan & rate" section (it is in Rooms & rates) | Done – removed; the over-booking / waitlist note moved to Rooms & rates |
| 6 | RS-05 Guest | Address field, wide; no date of birth | Done – wide Address textarea; DOB removed |
| 7 | RS-05 Guest | Show total members in the room; the price follows the number of guests | Done – "Members in each room" box (synced with the room line); price per night follows |
| 8 | RS-05 Rooms & rates | Rate plan CORP / AGENT → field to pick the corporate / agent account; other plans → rate per night | Done – account picker replaces "Rate per night" for CORP / AGENT (CSS :has) |
| 9 | RS-05 Rooms & rates | Price calculator: rate · tax · extra person · grand total; forward (≤ ₹7,500 → 5 %, above → 18 %) and reverse (grand total → rate) | Done – rs05-calc.js (small script, needed for the two-way sum) |
| 10 | RS-05 Extras | All extras below Rooms & rates (Extras step folded into Rooms & rates) | Done – Extras step removed; extras list sits under the room lines (6 steps now) |
| 11 | RS-05 Billing | "Who pays" renamed; options Direct (B2C) and Complimentary; picking a registered company fills its GST number | Done – "Bill to" with Direct guest (B2C), Company (B2B), Travel agent (B2B), Complimentary, Split; account → GSTIN |
| 12 | Sales (new group) | Corporate / agent accounts move from Reservation to a Sales group with B2B / B2C | Done – /sales/sl-01-corporate-and-agents/ (was RS-19); B2B / B2C in the new-account form |
| 13 | Sales | Rate plan setup for corporate / agent, with "copy rates from another company" when creating an account | Done – SL-02 /sales/sl-02-corporate-and-agent-rates/; "Copy rates from another account" in SL-01 and SL-02 |
| 14 | RS-25 Room allocation | Move from Reservation to Front Desk | Done – FD-40 /front-desk/fd-40-room-allocation/ (was RS-25); all links rewritten |
| 15 | RS-04 Availability chart | "Arrival / Departure" → "From / To" | Done |
| 16 | RS-17 Room calendar | Much lower rows; no room numbers in Reservation – date and occupancy only | Done – rows 26 px, one-line bars; room numbers, room status and Jump to room hidden |
| 17 | Front Desk room calendar | Same design with room numbers and occupancy | Done – FD-41 /front-desk/fd-41-room-calendar/ |
| 18 | RS-27 Pick-up | Tab "Stay date" → "Pickup date"; tabs above the stat cards | Done |
| 19 | RS-21 Reservation reports | Remove stat cards and the pick-up / expected arrivals / allocation strip; only the report tabs | Done |
| 20 | All report pages | Remove the "Period" and "Date is" filters | Done – RS-21 (the only page with "Date is"); PR-11 Period → From / To |
| 21 | Room availability forecast | Total column | Done |
| 22 | All report pages | Filter first → Run → PDF-style preview with Download PDF / Word / Excel | Done for RS-21 (26 reports: filter sheet → #pv-RS-Rnn A4 preview) |
| 23 | Enquiry conversion report | Live enquiries only (no converted / closed) | Done – 16 live enquiries from RS-03 |
| 24 | Reservation audit report | Remove | Done – RS-R21 removed |
| 25 | FD-01 Front Desk home | Only the Walk-in button | Done – Check-in next, Find room, Post charge, Shift, Night audit removed |
| 26 | FD Arrivals | Title "Today's Arrivals"; Print GRC; select many → print / download GRCs; row action Print GRC after Queue | Done – "Today's Arrivals" (3 tabs); Print GRCs / Download GRCs in the ticked-guests bar (FD-O01 #selected shows every card); Print GRC after Queue in each row |
| 27 | RS-26 Expected arrivals | Print GRC | Done – GRC column + "Print GRCs" in the header |
| 28 | FD Arrivals off-canvas | Assign room inside the Room row | Done – "Assign room" inside the Room row; bottom button removed |
| 29 | FD Arrivals → In-house | A checked-in guest shows in In-house guests | Done – Express check-in now lands on FD-07 #ci-FK… (the guest's row in In-house) |
| 30 | All tables | Lower row height | Done – css/aviv/refresh.css end: 6 px cell padding, 26 px buttons |
| 31 | FD Room board | Smaller room tiles; status colours fully filled | Done – FD-06 tiles 136 px, filled with the status colour, white text |
| 32 | FD guest off-canvas | Remove Post charge and Payment; keep Folio | Done – FD-07 drawers: Post charge and Payment removed (49 guests) |
| 33 | FD | "Shortened checkout" → "Early checkout" | Done – no literal "shortened checkout" existed; every "Shorten / Stay shortened" label (FD-10, RS-08, reason code SHORTEN → EARLY) now says Early checkout |


## Notes
- New screens: **SL-01** Corporate & Agents (moved from RS-19), **SL-02** Corporate & Agent Rates, **FD-40** Room Allocation (moved from RS-25), **FD-41** Room Calendar (Front Desk, with room numbers). Sales menu group sits after Reservations; the horizontal menu shows it in the Reservations tab (`js/theme/theme-studio.js`).
- RS-05 has a small script `rs05-calc.js` for the price calculator (rate ↔ grand total, GST slab, extra person, members in the Guest step). Like the Theme Studio, it is an allowed exception to "no JavaScript" because a two-way sum cannot be done in CSS.
- RS-05 page holds 17 copies of the form; the change was scripted (`rs05.py` in the session scratchpad), not hand-edited.
- Report "filter first, then preview" was done for the 26 Reservation Reports (RS-21). Other modules' report pages (`.pq-rep` / `.rpb`) already open their own report page; they were not changed.

## Fix 2026-11-14 (user: "the new reservation design has a full flaw")
- 16 of the 17 form copies had the over-booking note pasted inside the Rooms & rates `<section` tag (those copies have no channel-rates box), so the browser showed every copy at once. Note moved to the top of the step.
- The CORP / AGENT account field sat inside the Rate plan field; moved out, so category · rate plan · rate (or account) are one row.
- Price calculator as a 2 × 2 grid (4 across when the room line is wide), shorter labels; Guarantee status joins the Billing guarantee grid so no field is left alone.
