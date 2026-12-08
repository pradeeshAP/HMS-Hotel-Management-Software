# Client discussion notes 19-11-2026 – where each change is and how to check it

Built 2026-11-24. Run the site (VS Code Live Server, or `node tools/fast-serve.mjs 5533`) and open the paths below.
Status words are the same as in `docs/Client_Discussion_Notes_19_11_2026_with_status.docx`:
**Completed** = done on the screens · **Functionality** = works only with the backend; the screens, fields and buttons it needs are in place · **Discussion** = the notes say "to be discussed / to confirm" · **Client** = the client has to send or check something.

Scripts used: `docs/change-round-2026-11-24-scripts/`. Removed screens are in `../live screens_ARCHIVE/removed-screens-2026-11-24/`.

## 1. Reputation Management

| # | Status | Where | How to check |
|---|---|---|---|
| 1 | Completed | Sidebar / horizontal menu | Reservations tab → group **Revenue Management** follows Sales; no Revenue item under Management. RV breadcrumbs read Home › Reservations › Revenue Management. |
| 2 | Completed | Sidebar | Front Desk tab → **Guest Relations** then **Reputation Management**. RPM breadcrumbs: Home › Front Desk › Reputation Management. |
| 3 | Completed | Sidebar | Group "Guest Services" is now **Guest Relations**. |
| 4 | Completed | Sidebar | Reputation group has no Approval Queue and no Insights. RPM-04 / RPM-M04 archived. |
| 5 | Completed | `/reputation-manager/rpm-01-reputation-dashboard/` | **Alerts** card on the dashboard (preferences + alert rules link). The Alerts button is gone from the other Reputation pages; "Reputation Alerts" left the menu (rules stay in Reputation Setup → RPS-11). |
| 6 | Functionality | `/reputation-manager-setup/rps-02-review-sources/` | Connect website → list now has Trip.com, EaseMyTrip, Yatra, Cleartrip, Hostelworld, Facebook, Justdial, Holidify, other (file import). |
| 7 | Completed | `/reputation-manager/rpm-02-review-inbox/promotions.html` | Tab **For promotions**. Any review page (e.g. `/reputation-manager/rpm-03-review-details/rv-0005.html`) → **Use in promotions**; Survey Results (RPM-11) → **Use in promotions**. |
| 8 | Completed | `/reputation-manager-setup/rps-12-competitors/` | Competitor list and Add competitor (already there). |
| 9 | Functionality | `/revenue-management-setup/rvs-02-competitor-set-and-rate-shopper/#rvs02-map` | "Read competitor prices from: Our connected OTAs through the channel manager (about 30 OTAs)". |
| 10 | Completed | `/reputation-manager/rpm-07-competitors/` | Title and menu: **Competitor Analysis**. |
| 11 | Completed | `/reputation-manager/rpm-07-competitors/reviews.html` | Tab **All reviews** – our and competitor reviews from every website. |
| 12 | Completed | RPM-07 Ranking tab | Card **Consolidated view – rating and number of reviews on every website** + Latest competitor reviews. |
| 13 | Completed | RPM-07 | No prices: hotel cards, Price tonight card, Price column and Price history tab removed (price-history.html archived). |
| 14 | Completed | `/reputation-manager/rpm-12-review-invitations/` | **Send to a guest** → guest, email, When: At check-out / On a specific date and time / Now. |
| 15 | Completed | RPM-12 → Send to a guest / any campaign | "Review link: Booking platform of the stay (Agoda)"; link table per platform; links in RPS-02 → "Review links sent in invitations". |
| 16 | Completed | RPM-12 (both tabs) | Every campaign / invitation button is **Send** (no Save). |
| 17 | Completed | RPM-12 → New campaign / Edit | "Send to: All / Selected checked-out guests / OTA only", checked-out guest list, switch "Send the booking platform's own review link". |
| 18 | Completed | `/reputation-manager/rpm-08-surveys/` | Banner "Sent automatically"; Edit → View questions; no New survey button. |
| 19 | Completed | `/reputation-manager-setup/rps-05-ai-replies/` | Section **B · Customise the replies** (opening, closing, facts, instructions, style); languages English only (also on every review's reply form). |
| 20 | Completed | `/reputation-manager/rpm-03-review-details/rv-0005.html` | Reply form: no Approver, signature = sender's name + staff ID, button **Send reply**; RPS-03 section C "Who sends replies". |
| 21 | Discussion | `/reputation-manager/rpm-06-insights/` | Removed from the menu (item 4); page kept, reachable from the dashboard "Top topics". Grid view to confirm. |
| 22–24 | Completed | `/reputation-manager/rpm-13-cases/` | Open a case: Due date + Due time, **Case owner**, Working on it, Inspected by, Closed by (auto, status Resolved); Assign, **Escalate**, Resolve (asks Inspected by). New case form has the same fields. |
| 25 | Functionality | `/reservation/rs-11-confirmation-and-voucher/` | Every booking confirmation: "Chat with us" link (avivkochi.example/chat/FK…). Setting: FDS-18 "Reservation chat". |
| 26 | Functionality | `/front-desk/fd-38-guest-communication/#gc-chat` and `/reservation/rs-18-guest-profile/` | **Reservation chats** inbox (reply, assign, close); guest profile tab **Chats**. |

## 2. Sales – Daily Sales Report (DSR)

Research and design: `docs/DSR_RESEARCH.md`.

| # | Status | Where | How to check |
|---|---|---|---|
| 27 | Completed | `/sales/sl-03-daily-sales-report/` → Add visit | Date defaults to today. |
| 28 | Completed | Add visit | "Company / agent name" + Category (from SL-01 categories); "New company" for a prospect → Add as account. |
| 29 | Completed | Add visit | Discussion points. |
| 30 | Completed | Add visit | Person met, designation, contact number, email ID. |
| 31 | Completed | `/sales-setup/sls-01-sales-and-dsr-setup/` and `/sales/sl-04-team-dsr-inbox/` | Reporting tiers (executive → manager → Director of Sales → GM); Send DSR goes to the reporting manager, tick next level; manager forwards from SL-04. |
| 32 | Functionality | SL-03 → **Send DSR** | WhatsApp (message preview) and email PDF; SLS-01 "Mail the DSR as PDF automatically every day at 19:30". PDF: `/sales/sl-o01-daily-sales-report-pdf/`. |
| 33 | Completed | `/sales/sl-05-sales-reports/` | SL-R01 visits, SL-R02 potential (planned) visits, R03 by category, R04 conversion, R05 follow-ups, R06 DSR submission, R07 account production. |
| 34 | Client | SL-O01 | Layout provisional until Anoop sends the DSR format. |
| 35–36 | Completed | SL-03 visit card → **Create rate** / **Send rate** | Contract rate form (rate code, valid from/to, bookable from, LRA, blackout, single/double CP/MAP) → saved to SL-02; send letter by email / WhatsApp. SL-02 rows have **Send**. |
| 37 | Completed | `/sales/sl-02-corporate-and-agent-rates/#SL-02-new` | "Bookable from" (next day) + rate code; RS-05 shows the account's contract rate (item 57). |
| 38 | Completed | SL-04 → open a DSR | Each visit row has Create rate / Send rate. |

## 3. Revenue Management

| # | Status | Where | How to check |
|---|---|---|---|
| 39 | Completed | `/revenue-management/rv-08-competitor-rates/` | Grid text: base rate, comparable room type, single occupancy; section **Comparable room types**. |
| 40 | Completed | RV-08 → **Update a rate manually** | Pop-up; corrected rate shown with ✎ (Casino Hotel, We 28). |
| 41 | Completed | RV-08 → **Suggested rate by date** | Apply → RV-06. |
| 42 | Functionality | `/revenue-management/rv-02-business-on-the-books/` | Banner: data from Front Desk and Reservations. |
| 43 | Functionality | `/revenue-management/rv-03-pickup-and-pace/` | Banner: data from Reservations. |
| 44 | Completed | `/revenue-management/rv-04-forecast/#rv04-method` | Method: same date last year (simple) / + competitor trend (advanced), table. |
| 45 | Completed | `/revenue-management/rv-05-demand-calendar/` | **Add event**, **Add note**. |
| 46 | Discussion | `/revenue-management/rv-06-rate-grid/#rv06-rules` | Switch "never below the highest contract rate – to confirm". |
| 47–51, 54 | Completed | RV-06 → **Rate rules** | Base rate (GDLX single, room only) per day; double / triple add-ons; CP / MAP / AP per person; room-type differences; editable matrix; direct-booking rule. |
| 52–53 | Completed | `/reservation/rs-05-new-reservation/` | Booking summary: suggested rate on top + direct-sell rate for the next 14 days. |
| 55 | Completed | RV-06 → Bulk change | From – To; switch "Change only the base rate – everything else follows". |
| 56 | Functionality | RV-06 | Button **Publish to channel manager**. |
| 57 | Functionality | RS-05 → Billing → Bill to company / agent → pick account | "Contract rate auto" shows the account's plan. |
| 58 | Completed | RV-06 rules + RS-14b | Group bookings: manual rate only. |
| 59 | Completed | `/reservation/rs-23-channel-booking-queue/` → tab **Rate push queue** | Grid of channel × date (like the rate grid) with push status and the push messages; type a rate in a cell or use **Custom rates** (Channel rates tab, every OTA row) to give an OTA its own rates – used when the fixed-rate switch in RV-09 is off. |
| 60 | Functionality | `/revenue-management/rv-07-restrictions-and-overbooking/#rv07-cm` | Close / open a channel → Send to channel manager. |
| 61 | Discussion | RV-07 text | eZee / AxisRooms fallback noted. |
| 62 | Completed | RV-06 rules + RV-09 | "One rate to every channel". |
| 63 | Discussion | – | Rate parity to be discussed later (the screens below are ready). |
| 64 | Completed | `/revenue-management/rv-09-rate-parity/#rv09-fixed` | **Fixed rate on every booking platform** toggle (your extra request) + channel list. |
| 65 | Completed | RV-09 → Investigate | Pop-up with likely cause, action, OTA contact. |
| 66 | Completed | RV-09 → **Undercut chain** | Agoda → MakeMyTrip → Booking.com → Agoda example. |
| 67 | Completed | RV-09 | Mark resolved on every breach. |
| 68 | Completed | RV-09 → **Where parity is checked** | Google hotel listing (recommended) selectable. |
| 69–70 | Completed | `/setup/rss-25-approval-limits/#rss25-group` | Option 1 direct / Option 2 approval; approver; GM when there is no revenue manager. |
| 71 | Completed | `/reservation/rs-14-group-reservation/new-group.html#g-appr` and `/revenue-management/rv-10-group-evaluation/#rv10-req` | Send for revenue approval → Accept / Counter-offer / Decline. |
| 72 | Client | RV-10 → **Worked example** | 70-room group vs retail; figures to check against the notebook. |
| 73 | Completed | Menu → Revenue Management → **Recommendation** | Tabs Pricing (RV-11) and Group evaluation (RV-10). |
| 74 | Completed | `/revenue-management/rv-12-revenue-reports/` | Row **RV-R10 Group Evaluation** → `/revenue-management/rv-r10-group-evaluation/`. |

## 4. Group booking

| # | Status | Where | How to check |
|---|---|---|---|
| 75 | Completed | `/reservation/rs-14-group-reservation/new-group.html` | Group leader name, mobile, email. |
| 76 | Completed | same | Company / travel agent (optional). |
| 77–79 | Completed | `/reservation/rs-14-group-reservation/` → **Update Rooming** (new window) → `/reservation/rs-15-rooming-list/upload.html` | Excel upload, required columns, row check. |
| 80–81 | Functionality | RS-15u → Create reservations | Bookings created under the group; shown in RS-15, RS-26, FD-02. |
| 82 | Completed | `/front-desk/fd-02-arrivals/` and `/reservation/rs-26-expected-arrivals/` | Filter **Group name**; grouped arrivals show "Group: …". |
| 83 | Completed | New group | No Contact and organiser section. |
| 84 | Completed | New group → Rooms and rates | Single / Double / Triple rooms per category; GDLX 1 + 3 + 2 = 6 rooms priced from the split. |

## 5. Housekeeping

| # | Status | Where | How to check |
|---|---|---|---|
| 85, 88 | Completed | `/housekeeping/hk-01-housekeeping-dashboard/` | Ready to sell = 16 (inspected only); Arrivals tile takes ready rooms from the same 16. HKS-02 note "Ready to sell = inspected only". |
| 86 | Functionality | HK-09 (Send back for rework), HKS-02 | Attendant marks Ready on the phone app → supervisor inspects → Ready to sell. |
| 87 | Completed | HK-01 | Occupied dirty: "not cleaned yet (guest in house or check-out not done)". |
| 89 | Completed | `/housekeeping/hk-02-room-status-board/` | DND pill on the room tile of its floor; no separate DND tab; no credits. |
| 90 | Completed | HK-01 → Progress by floor and section; `/housekeeping-setup/hks-03-sections/` | No east / west; sections named by floor + room range. |
| 91 | Discussion | HKS-02 → Turnaround status | Status added; client to explain at room assignment. |
| 92 | Completed | HKS-02 / HKS-10 | "Start turnaround only after every check-out room is done". |
| 93–100 | Completed | `/housekeeping/hk-12-guest-service-status/requests.html` | **Guest Service Request**: All requests (HK-17 merged) + DND / welfare tab; New request (room → guest auto, DND, welfare check with steps, send to Housekeeping / Engineering / IT); Respond (investigation, status Pending / In progress / Completed). HK-01 card "Housekeeping Requests". FD-11 request types include DND and welfare check. |
| 101 | Completed | `/housekeeping/hk-04-room-allocation/` | Tick rooms → "Assign the ticked rooms to [staff] as [departure / vacant dirty / turnaround]". |
| 102 | Completed | `/housekeeping-setup/hks-03-sections/#hks03-by` | By floor / by area (room range). |
| 103 | Completed | `/housekeeping/hk-15-public-area-cleaning/` | Allocation like Room Allocation; the Timeline view was removed on 2026-11-24 (user), so Allocation is the whole screen. |
| 104 | Functionality | HKS-14 | Associates use the mobile app. |
| 105 | Completed | HK-04 | No "By credits" method. |
| 106–107 | Completed | `/housekeeping/hk-09-room-inspection/` | No weightage (items passed / checked); **Escalate** → Executive / Deputy Housekeeper. |
| 108 | Completed | `/housekeeping/hk-08-inspection-queue/` | No Release without inspection, no Assign. |
| 109–111, 113 | Completed | `/housekeeping/hk-11-out-of-order-out-of-service/` | Tabs Active / Scheduled; Return to service on each room (asks "inspected?" then Clean / Dirty); reason + department required; **Send for Work**. |
| 112 | Discussion | – | Department dashboards' Requests sections to be detailed later; Send for Work goes to the department queue (e.g. MT-02). |
| 114 | Completed | Menu | Room Discrepancies removed (HK-10, HK-O04, HK-R04 archived). |
| 115–116 | Completed | `/front-desk/fd-09-room-move/` → Move here | Rate: Keep / New room type rate from Revenue Management / Override (+ reason). |
| 117–119 | Completed | `/housekeeping/hk-16-deep-cleaning-and-projects/` → Plan | Rooms / public areas / corridors / other; several staff, told on app + WhatsApp; Mark done with date and who. |
| 120 | Completed | `/hr-and-payroll/hr-05-duty-roster/` → **Send roster** | HK-07 archived; rosters per department in HR, sent by WhatsApp and email. |
| 121 | Discussion | HR-05 switch | Off days by rule with approval – later. |
| 122 | Completed | `/housekeeping/hk-18-occupancy-and-staffing-forecast/` | No Open roster. |
| 123 | Completed | Every Shift Handover screen | Card **Who sees the handover**. |
| 124, 141, 143 | Completed | Every module group in the menu → **Shift Handover** → `/common/cm-08-shift-handover/` | Department picker; log book opened from it. |
| 125 | Discussion | – | Shift in / out until punch-out – to confirm. |
| 126 | Client | `/housekeeping/hk-r12-key-control-log/` | Long report tables paginate (10 / 15 / 20 …); client will list the reports needed. |
| 127 | Completed | All Housekeeping pages | No credit points – workload in standard minutes; HKS-05 is "Task Types & Times". |

## 6. Laundry

| 128 | Client | – | Anoop to review. |
|---|---|---|---|

## 7. Food & Beverage

| # | Status | Where | How to check |
|---|---|---|---|
| 129 | Completed | `/restaurant-pos-setup/rts-02-outlets/` | Multiple outlets. |
| 130 | Functionality | RT screens | Sales and charges per outlet. |
| 131 | Completed | `/front-desk/fd-21-night-audit-console/#fd21-pos` | Open checks in all outlets – audit waits / tell the outlets to stop orders. |
| 132 | Completed | `/minibar/mb-02-room-minibar-status/` → Minibar count entry | Room, items consumed → posting queue → folio. |
| 133 | Completed | `/restaurant-pos/rt-r01-outlet-sales-summary/#rep-filters` | Outlet picker before running. |
| 134 | Completed | `/restaurant-pos/rt-r02-item-sales-menu-engineering/` | Outlet A, B, C … headings + consolidated total. |
| 135 | Completed | `/restaurant-pos/rt-05-bill-and-settlement/` → Void bill | Manager approval PIN required. |
| 136–137 | Completed | `/restaurant-pos/rt-13-kot-list/` (new, menu Restaurant → KOT List) | All KOTs with status; Edit; Cancel needs reason + manager PIN. |
| 138 | Completed | `/kitchen-display/kt-02-station-display/` | Station display. |
| 139 | Completed | `/restaurant-pos-setup/rts-07-printers-and-kot-routing/#rts07-autoprint` | Auto print at restaurant + kitchen. |
| 140 | Completed | RTS-07 routing | Seafood Grill printer / main kitchen split. |

## 8. General

| # | Status | Where | How to check |
|---|---|---|---|
| 142 | Functionality | Theme Studio (right edge) + AD-04 Modules & Licence | Menu style and enabled modules. |
| 144 | Completed | Any page outside Reservations / Front Desk | No search box in the top bar; it stays on Reservations and Front Desk pages. |
| 145 | Completed | Every page | No "+ New" button in the header. |

## Checks run
* `python tools/check-links.py` – 0 broken links.
* `python tools/check-anchors.py <every module folder>` – 0 bad anchors (also fixed 11 older gaps: FD-08 → FD-33, FDS-01, FDS-08, FDS-24, RS-06 and 45 pages missing the standard Done / Filter / File pop-ups).
* Browser checks of RPM-01, RPM-07, RPM-12, SL-03/04/05, RV-06, RS-05, RS-14b (group price 1 + 3 + 2 rooms), HK-12, HK-15, HK-R12.

## Theme button (user request 2026-11-24)
* The side "Theme" button is hidden by default. Super Admin menu → switch **Theme button** (horizontal menu: in the Super Admin panel; vertical menu: Super Admin → Overview) shows or hides it on every page (saved on this device, `avivpms.themeTab`).
* "Theme & layout" is no longer in the user menu.
