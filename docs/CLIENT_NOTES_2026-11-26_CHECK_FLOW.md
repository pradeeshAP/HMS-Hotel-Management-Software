# Client discussion notes 26-28 Nov 2026 – where each change is and how to check it

Built 2026-12-03 … 2026-12-06. Run the site (`node tools/fast-serve.mjs 5533`, or VS Code Live Server) and open the paths below.
Status words are the same as in the Word file `PMS. Client Discussion Notes 26-28 Nov 2026.docx` (copy with statuses: `docs/PMS. Client Discussion Notes 26-28 Nov 2026 - status.docx`):
**Completed** = done on the screens · **Completed (UI) + Functionality** = screens done, the backend must add the behaviour named in the note · **Functionality** = backend only.

Scripts used: `docs/change-round-2026-12-03-scripts/` (one idempotent script per item group; `status.py` holds this table, `docx_status.py` writes the Word file, `check_flow.py` writes this file).
Removed screens are archived in `../live screens_ARCHIVE/removed-2026-12-0x…/`. Items that were already Later / Done / No need editing in the Word file are not listed.

**Still Open (needs input from the client):** 144 (Zimya login – no access or information given), 165 (Revenue Flash Report “needs modification” – no detail given).


## Menu structure & general

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 1 | Completed | Main menu | Purchase (Materials Management), Finance and HR are now top-level menus of their own; “Back Office” no longer exists. |

## Replies, dashboard & inbox

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 7 | Completed (UI) + Functionality | Scores & reply rules (RPS-03 C), Review detail (RPM-03), Review Inbox (RPM-02), Survey Inbox (RPM-08) | Only GM, Front Office Manager, Operations Manager or department heads can send a reply; others save drafts; sender check before sending. UI done – the role check needs the backend |
| 8 | Completed | Reputation Dashboard (RPM-01) | Redesigned: dark hero with score ring, stars, rank and 12-week sparkline; six KPI tiles with bars; score-trend chart; ratings and sentiment; needs attention; websites; topics with reply performance; competitor rank; alerts – checked on laptop and phone |

## Reports

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 10 | Completed | Reports (RPM-15 previews) and report pages RPM-R01 … R04 | Each report opens with KPI chips, charts (6-month trend line, bars by website / department / question, donuts for reviews, reply status and NPS) and a short analysis, above the tables |
| 11 | Completed | Reports (RPM-15) | Not needed – the Owner pack report is removed (item 12) |
| 12 | Completed | Reports (RPM-15), Reports & distribution setup (RPS-13) | Competitor report and Owner pack removed from the report list, filter sheets, previews, history and schedules; pages archived |

## Surveys & cases

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 13 | Completed | Survey Builder (RPS-18) | No ready-made questions – each hotel writes its own questions or picks them from its question bank (RPS-07) |
| 14 | Completed | Reputation Setup: Survey List RPS-17, Survey Builder RPS-18, Sending Rules RPS-19; RPS-07 links them | Survey list, builder and sending rules moved to Setup; only the Survey Inbox stays in Reputation Management |
| 15 | Completed (UI) + Functionality | Survey Inbox (RPM-08) | Every answered survey listed with reply status; open, read all answers and reply (email / WhatsApp / SMS, template); low scores can open a case. Sending needs the backend |
| 16 | Completed | Review Inbox (RPM-02), Review detail (RPM-03), Cases (RPM-13) | Create case on every review (department tag, head alerted); New case removed from Cases, banner explains where cases come from |
| 17 | Completed | Sidebar → Reputation Management | Shift Handover removed from the Reputation group. |

## Guest laundry

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 18 | Completed (UI) + Functionality | LA-03 Guest laundry order – Photo of the items | Shown as sent by the guest from the mobile app (guest laundry); taking the photo in the guest app is functionality of the mobile app |
| 19 | Completed | LA-02 Guest Laundry Orders, LA-03, LA-01 dashboard | Only three statuses: Laundry received → Ready → Delivered (views, filters, pills, buttons Mark ready / Mark delivered) |
| 20 | Completed | Laundry menu, LA-01, LA-02, LA-03 | Production board (LA-04) removed and archived; all links repointed to Guest Laundry Orders |
| 21 | Completed (UI) + Functionality | LA-02 / LA-03 Mark ready, Mark delivered & bill | Ready informs the laundry associate in charge; Mark delivered bills the guest (posted to the guest folio, SAC 999711) – notification and folio posting need the backend |
| 22 | Completed | LA-02 Guest Laundry Orders | Guest laundry, production and delivery in one screen with a three-step flow strip; Delivery & Billing (LA-05) removed |

## Machines & headings

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 23 | Completed | Laundry menu, LA-11 reports | Machines & Run Log (LA-10), machine reports LA-R07 / R08 and the Machine filter removed |
| 24 | Completed | Laundry menu → Laundry Management (LA-12) | House linen, Vendor laundry and Uniforms under one heading Laundry Management with tabs |

## Laundry Management

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 25 | Completed | LA-12 Laundry Management – Daily register | Daily register of everything sent to the main laundry or to an outsourced laundry |
| 26 | Completed | LA-12 Laundry Management – New send order, Return | Guest / Hotel unit / Staff unit orders, uniforms through the same window, partial or full return, order cannot be closed while pieces are pending |

## Laundry setup

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 27 | Completed | LAS-03 Items & Price List, LAS-06 Vendors & Rate Card | Cost price in-house and outside, custom price and Done at on every item; hotel linen & staff uniform cost list; vendor rate note |

## Laundry reports

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 28 | Completed | LA-11 Laundry Reports, LA-R05 | Three new cost reports, cost column by item and department on House linen processed, new report tabs |
| 29 | Completed | LA-R10 Staff uniform washing cost | Uniform washing cost by item and department, in-house and outside, booked to HR – staff welfare |
| 30 | Completed | LA-R11 House linen process cost, LA-R12 Total laundry cost by head | Department-wise linen cost; total laundry cost by head with Sort by filter and sortable columns |
| 31 | Completed | Sidebar → Laundry | Shift Handover removed from Laundry. |

## Cashier & billing

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 32 | Completed | No change | Linen under Assets stays as it is – the client will discuss it in detail later (discussion pending). |

## Laundry reports

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 33 | Completed (UI) + Functionality | Housekeeping Inventory (was Linen & Amenities): LN and LNS pages, menu | Renamed in titles, breadcrumbs and menu; access limited by role in User & Access (role permissions need the backend) |
| 34 | Completed | LN-01 Housekeeping Inventory Dashboard | Linen inventory and circulation flow: Purchase → Central store → HK store → Issue to rooms → Used linen → Laundry → Clean linen received → HK store → Reissue |
| 35 | Completed | LN-01, LN-02, LN-04, LN-06, LN-R01, LN-R03, LNS-01, LNS-04, LNS-05 | Pantries are one common stock (no pantry par, no issue limit, Pantry Issue LN-03 removed); what goes to the laundry each day is shown in the stock |

## Cashier & billing

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 36 | Completed | No change | Uniform Room kept as it is until the client confirms whether it is needed. |

## Dashboard & status

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 37 | Completed (UI) + Functionality | MB-01 Minibar Dashboard, MBS-04 Posting rules | Grace period removed – a saved count posts at once; a delayed payment is handled by Front Office with an allowance on the folio (posting needs the backend) |
| 38 | Completed | MB-01, MB-02, MB-O01, MB-R01 | Disputes removed (tiles, pills, Dispute a line, report wording); disputes report MB-R03 removed |
| 39 | Completed | MB-02 Room Minibar Status | Room search box (room no. or guest) and Remove minibar option in Lock / remove minibar (MB-P04) |

## Front office integration

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 40 | Completed (UI) + Functionality | FD-08 Guest Folio – Minibar button, Minibar bill pop-up (FD-P09M) | Minibar billing from Front Office: guest, source, items with Minibar Setup prices; posting to the folio and stock update need the backend |
| 41 | Completed | FD-15 Check-out & Settlement summary, FD-08 Post charge | Every check-out summary shows the minibar (departure check, amount on the bill, room minibar, bill minibar); Post charge keeps the MB – Minibar code |

## Removals & store

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 42 | Completed | Minibar menu | Posting Queue (MB-03) and Replenishment (MB-04) removed with the cart pick list (MB-O02); links repointed |
| 43 | Completed | MB-05 Minibar Store Stock, MB-06, MB-08, MB-O03, MB-R04, MBS-06 | Cart A and Cart B removed from tables, filters, counts and setup lists |

## Cashier & billing

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 44 | Completed | No change | Minibar expiry kept as it is – to be planned later. |
| 45 | Completed | No change | Locked & Alcohol-free Rooms kept as they are – the client will be told what they are for. |

## Removals & store

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 46 | Completed | No change | Minibar Stock kept as it is. |
| 47 | Completed | Sidebar → Minibar | Shift Handover removed from Minibar. |

## Reports & expiry write-off

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 48 | Completed | MB-09 Minibar Reports | Late Charge and Recovery report (MB-R02) removed |
| 49 | Completed | MB-09 Minibar Reports | Minibar Cost % report (MB-R07) removed |
| 50 | Completed (UI) + Functionality | MB-06 Expiry Tracking – Expiry write-off (MB-P10) and write-off requests | Write off expired items by expiry date, approval Housekeeper then GM, then discarded and reduced from stock (approval routing needs the backend) |
| 51 | Completed (UI) + Functionality | FD-23 Lost & Found – Report lost item (FD-P42), Lost reports and possible matches | Front Office records the lost item description; found items with a matching description, place and day are shown (matching engine LF-X01 needs the backend) |
| 52 | Completed | LF-02 Found item entry (LF-P01) | Linked stay removed |
| 53 | Completed (UI) + Functionality | LF-07 Disposal request (LF-P04), LFS-04 Disposal methods | Finder dropdown shown for Give to finder; rule set in setup: unclaimed 3 months goes to the finder (automatic check needs the backend) |
| 54 | Completed | Lost & Found menu, LF-02, FD-23 entry, LF-03, LF-06 | Valuables Safe Log (LF-08) removed; storage location plus Kept at (exact place) on the found item entry |
| 55 | Completed | LF-09 Lost & Found Reports | Lost reports and match rate report (LF-R04) removed |
| 56 | Completed | LF-09 Lost & Found Reports | Safe access log report (LF-R05) removed |
| 57 | Completed | Sidebar → Lost & Found | Shift Handover removed from Lost & Found. |
| 58 | Completed | FD-23 Lost & Found (Guest Relations) | Same register as Housekeeping, plus Record complaint (FD-11 complaint form) and a complaint tick on Report lost item |
| 59 | Completed | HK-01 Housekeeping Dashboard | Button renamed Room Service Allocation (opens the allocation). |
| 61 | Completed | Sidebar → Front Desk → Out of Order | Out of Order (HK-11) is in the Front Desk menu so Front Office can raise orders. |
| 62 | Completed | Sidebar → Front Desk → Guest Service Request | Guest Service Request (HK-12) is in the Front Desk menu; Front Office creates the request on that screen. |
| 63 | Completed | /housekeeping/hk-08-inspection-queue/ | Public areas waiting for inspection are listed on the Inspection queue (from HK-15). |
| 64 | Completed | Sidebar → Housekeeping | Planning renamed Housekeeping Planning. |
| 65 | Completed | HK-R01 Room Status report | Column titles in full form (Vacant Clean, Occupied Dirty ...); new Rooms by floor section with every room, status in full and guest. |
| 66 | Completed (UI) + Functionality | HK-R10 Staffing Forecast | New interactive forecast band: KPI strip, Staffing / Workload / Occupancy views, day bars with figures and events on hover or focus, weekends highlighted; sortable table below. Live recalculation needs the backend. |
| 67 | Completed | HK-R11 DND and Refused Service | Guest column added with the in-house guest name for every room. |
| 68 | Completed | /housekeeping/hk-21-housekeeping-reports/ | Key Control Log report removed. |
| 69 | Completed (UI) + Functionality | HK-R13 Room History | Rooms filter (one or many) and Period (date / range, e.g. 30 days); daily activity table: who cleaned, inspected and released each room, date by date. Searching earlier history needs the backend. |
| 70 | Completed (UI) + Functionality | MT-09 Utility Meter Readings (menu HLP & Meters), MT-R06 | HLP cost card: cost today by utility (consumption x MTS-09 cost per unit), per occupied room, share, month to date vs budget; Other HLP costs list with Add HLP cost pop-up (MT-P09H, bill image). MT-R06 shows HLP cost. Live calculation needs the backend. |
| 71 | Completed | MTS-09 Utility Meters, MT-09, MT-R06 | Meter type (Electricity, Water, Gas, Diesel, Solar, Other) in the Add form and list; new meters rooftop solar, STP treated water, hot-water heat pump; unit m3 for piped gas; type filter and type on every reading. |
| 72 | Completed (UI) + Functionality | MT-02 Work Queue (New work order / request), FDS-17, FD-11 | New work order has Send to: Engineering, Housekeeping or F&B (departments and time limits of FDS-17); card Passed to Housekeeping and F&B with the handed-over requests and complaints, opening FD-11. Routing to the other department's queue needs the backend. |
| 73 | Completed | MT-01 Engineering Dashboard, MT-14 | My jobs button on the dashboard; every technician on duty shows My jobs with the open count, opening MT-14; note that a technician signs in to My jobs. |
| 74 | Completed | MT-06 Guest Room PM | PM plan table: room, planning start, planning end, finished on, technician, status (Overdue / Planned / Due / Done); Plan button opens a pop-up with planning start and end dates. |
| 75 | Completed | MTS-06 Assets (Add asset MTS-P02, opened from MT-07), MT-07 filter | Category list has all categories (engineering, room, F&B, laundry, housekeeping, IT, security, leisure, vehicles, other); Room no. field appears when the location is a guest room; Documents upload replaced by an asset photo (image) upload; Save & print QR replaced by Save asset. |
| 76 | Completed | MT-11 Statutory Compliance Register, MTS-11 Compliance Items | Add item pop-up for a Municipal Corporation (MC) licence, contractor certificate or other item, with authority, contractor (MTS-10 vendors), licence no., dates and document; contractor shown for every item; Kochi MC licences added (D&O trade licence, health licence); MTS-11 Add form has Contractor. |
| 77 | Completed | MT-10 Contractors & AMC | Add AMC button opens a pop-up (MT-P10A) with contract, vendor, period, visit frequency, response time, value, document and covered assets; saved in MTS-10. |
| 78 | Completed (UI) + Functionality | MT-16 External Work Orders (new screen, Engineering menu; link on MT-10) | List of repairs given to outside companies (company with logo, job, items sent, linked WO, dates, estimate, acknowledgement, status); New external work order pop-up (company name, logo, contact, GSTIN, address, job, items, dates, gate pass, acknowledgement by e-mail / WhatsApp / signature); printable work order with logo and acknowledgement block. E-mail acknowledgement link needs the backend. |
| 79 | Completed | /engineering-and-maintenance/mt-13-engineering-reports/ | Technician Productivity report removed. |
| 80 | Completed (UI) + Functionality | AC-09 Fixed Asset Register, ACS-05, DA-05 Alerts | Licence / permit, licence no. and expiry in Add asset; Licences and expiry dates card with days left and status; ACS-05 Licence expiry alert (30 days, GM + FC, repeat); GM alerts in DA-05. Sending the alerts needs the backend. |

## Dashboard & outlets

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 81 | Completed | RT-01 POS Home | Shows only sales: hero with today's sales, revenue and yesterday; Today and yesterday card (sales, revenue without GST, bills, covers, average check, open checks); By outlet table (today, open checks, yesterday, revenue, covers). Shift form moved to an Open shift pop-up; messages and status removed. |
| 82 | Completed (UI) + Functionality | Outlets (RT-02): outlet cards with Tables pop-up per outlet, Free → Occupied → Dirty, Add table, Corporate guest type | Outlet dashboard now shows each outlet with its own tables only (Travancore, Seafood Grill, Cochin Trade Bar; Pool Café counter; In-room Dining → Room Service). Live table status, add-table saving and room-service flow need the backend |
| 83 | Completed (UI) + Functionality | Outlets (RT-02): table pop-up – New order / View-add order / Settlement (RT-P03) | Orders appear in Open Checks (Orders). Live check creation needs the backend |

## Orders, KOT & billing

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 84 | Completed (UI) + Functionality | Open table pop-up (RT-P01): Complimentary asks Authorised by and Reason | KOT prints Complimentary / Non-chargeable with authoriser and reason (RT-O01). Enforcement of non-chargeable KOT needs the backend |
| 85 | Completed (UI) + Functionality | KOT List (RT-13) – Kitchen display button; KOT print (RT-O01); Kitchen Display station screens (KT-01) | KOT can be shown on the kitchen screen (Kitchen Display station view); client will plan the screen set-up later. Live push of a KOT to the screen needs the backend |
| 86 | Completed | Outlets (RT-02) – Table booking button on the outlet dashboard; menu item removed | Table booking (RT-08) is opened from the Outlets dashboard, not from the menu |
| 87 | Completed (UI) + Functionality | Takeaway (RT-07) and Outlets setup (RTS-02 Delivery partners) | Delivery partners are set up in Outlets setup and chosen from a dropdown when the order type is Delivery partner; items show the fastest-moving ones first and the full menu below. Partner commission posting needs the backend |
| 88 | Completed (UI) + Functionality | Room Service Orders (RT-06) | Settle is possible only after delivery and the guest's signature (greyed until then); New order is its own flow, Menu button shows the room-service menu (RTS-03). Signature capture on the tablet needs the backend |
| 89 | Completed | Open Checks (RT-09) | Outlet name column and Outlet filter are on the list (outlet-wise orders) |
| 90 | Completed | KOT List (RT-13) | Items column removed; each KOT has a View button that opens its items |
| 91 | Completed (UI) + Functionality | Day Close (RT-10) | Day close is outlet-wise: card with every outlet's open checks, cash and state; steps shown for the selected outlet. Locking the outlet business date needs the backend |
| 92 | Completed | Horizontal menu – Restaurant | Order of the Restaurant menu changed (see theme-studio CATS) |

## Cashier & billing

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 93 | Completed | Reports – Cancelled Order Report (RT-R04) | Renamed from Voids and cancellations everywhere (library, registry, report) |

## Reports

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 94 | Completed | Reports – Complimentary Bill Report (RT-R11, new) | Lists complimentary checks with items, value waived, authoriser and reason; added to Outlet Reports, Report Library and Report Registry |
| 95 | Completed | Reports – Discount Report (RT-R05) | Renamed; shows discounts only (complimentary has its own report) |
| 96 | Completed | Reports – Settlement Summary (RT-R07) | Renamed from Room postings; new table by mode of settlement (MOD) and a Mode of settlement filter; room postings kept below |
| 97 | Completed | Reports – KOT Report (RT-R06) | Renamed from Not-billed KOTs; lists all KOTs with billing status and a Billing filter |
| 98 | Completed | Reports (RT-11) | Steward Performance (RT-R08) and GST Outlet Sales Register (RT-R10) removed from the library, registry and project |

## Dashboard & enquiry

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 99 | Completed (UI) + Functionality | Banquet Dashboard (BQ-01) | New top row: today's and this week's functions, total revenue (month and FY), business on the books, enquiries and expiries; next 7 days day by day; month-by-month sales summary with FY total. Live figures need the backend |
| 100 | Completed (UI) + Functionality | Enquiries (BQ-02, Enquiry entry BQ-P01) and Menus & Packages setup (BQS-03) | Room removed; several halls can be ticked; timing; Buffet per head replaces budget per head with combination packages 1+1 / 2+2 / 3+3 / 4+4 (price per person, set up in BQS-03); Others – customisation; arrival date with time and event from / to dates; extra costs by hand; total with 18% GST shown. GST maths on save needs the backend |
| 101 | Completed (UI) + Functionality | Event Booking – New event (BQ-05 new) | More form options (halls dropdown, set-up, timing, buffet per head, guaranteed pax, advance %, special requests); Confirm booking opens the booking confirmation, then Confirm and send confirmation. E-mail/WhatsApp sending needs the backend |
| 102 | Completed (UI) + Functionality | Venue Diary (BQ-03) | New Search by availability card: calendar date, AM / PM / evening session and pax, halls free or busy per session; clicking a function opens its details pop-up; Hold goes to the booking form. Live availability needs the backend |

## Event booking & billing

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 103 | Completed (UI) + Functionality | Event Booking pages (BQ-05) and Billing (BQ-08) | Every event has Function Prospects: View / Edit / Send, banquet KOT to the kitchen, event-day sheet opened from the FP (menu item removed); FP holds date, venue, menu, advance, balance and bank details. Billing and Settlement buttons open billing with City Ledger as a settlement mode. PDF mail-out and posting to the City Ledger need the backend |
| 104 | Completed | Banquet Billing (BQ-08) | Proforma invoice button shows the proforma (lines, tax, advances) with Print and Send |

## Reports

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 105 | Completed | Reports (BQ-R09 new) | Enquiry Report added: every enquiry with client, event, pax, buffet rate, value incl. GST, owner and status, plus status summary; registered in the report library and registry |
| 106 | Completed | Reports (BQ-R08) | Renamed Productivity Report |
| 107 | Completed | Reports (BQ-R06) | Renamed Business on the Books |
| 108 | Completed | Reports (BQ-R03) | Renamed Occupancy Percentage |
| 109 | Completed | Reports (BQ-R04) | Covers and Average Spend removed from the library, registry and project |
| 110 | Completed | Kitchen Display menu and setup | Expo / Pass (KT-03), All-day count (KT-04) and Recall (KT-07) removed; the Expo station and the also-show-at-expo setting removed from Kitchen Display Setup |
| 111 | Completed | Station Display (KT-02) | Kept as it is – shows all KOTs of the kitchen on the TV |
| 112 | Completed | Banquet Production List (KT-06) | Page now says its dishes come from the menu of each Function Prospects (FP) of the event booking; an event without an FP has no line |
| 113 | Completed | Shift Handover (CM-08) note form | Every work line has an Assigned to person (type or pick) so the next shift knows who takes it over |

## Vendors

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 114 | Completed (UI) + Functionality | /purchase-setup/prs-01-vendor-master/ → Add vendor / Pending approval | The vendor form now ends with “Submit for approval”; the row shows Pending approval, then “Finance approved · GM to approve”, then Approved. Functionality: the backend must block the vendor on RFQs and POs until both approvals are recorded. |
| 115 | Completed | Sidebar → Purchase → Vendors (opens PRS-01) | Vendor Master is under Purchase; the Setup item “Purchase Setup” now opens the vendor categories. |
| 116 | Completed (UI) + Functionality | /purchase-setup/prs-01-vendor-master/ → Add vendor → Items and rates; /purchase/pr-05-quotations-and-comparison/ → Vendor for each item | The vendor form lists item category, item, unit, rate and valid-from for several items; PR-05 has “Vendor for each item” (different vendors per item, lowest pre-selected) and “Edit quotation rates” which goes for approval. Functionality: price comparison by item and the rate-change approval are done by the backend. |
| 117 | Completed | /purchase-setup/prs-04-purchase-rules/ removed | Purchase Rules screen and its tab removed; the links now lead to the Approval Matrix (PRS-03). |

## Structure, requisition & PO

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 118 | Completed | Main menu | “Purchase & Store” is now the top menu “Materials Management” (Purchase and Stores). |
| 119 | Completed (UI) + Functionality | /purchase/pr-06-purchase-orders/, /purchase/pr-07-purchase-order/ → approval path | Banner and approval path say every PO is approved by Finance first and then the General Manager. Functionality: the routing is done by the backend. |
| 120 | Completed (UI) + Functionality | /purchase/pr-03-purchase-requisition/ → Store; name in all screens | “Purchase Requisition” is now “Material Requisition” everywhere; a Store select (General Store / Food Store) sits next to Required by. Functionality: the list of stores comes from Stores Setup. |
| 121 | Completed (UI) + Functionality | /purchase/pr-04-my-approvals/, /purchase-setup/prs-03-approval-matrix/ | Banner: only Finance and the General Manager see the approvals; Finance first, the final approval to the GM. Functionality: visibility by role is enforced by the backend. |
| 122 | Completed (UI) + Functionality | /purchase/pr-05-quotations-and-comparison/ → Quotation PDF | PDF attach box with vendor choice and a recorded list (file name, vendor, size, person, time). Functionality: storing the file is done by the backend. |
| 123 | Completed | /purchase/pr-03-purchase-requisition/ → Type and items hint | Hint explains items not in the list, locations with no stock (non-stock / direct) and direct service; flow strip on PR-02, PR-03 and PR-06. |
| 124 | Completed (UI) + Functionality | /purchase/pr-04-my-approvals/ → Approve pop-up | Approve now opens a pop-up where a reason is required; reject and send back also need a reason (now labelled Reason). Functionality: the reason is kept in the history by the backend. |
| 125 | Completed | /purchase/pr-09-service-billing/ removed | Service Billing screen removed; links lead to Purchase Orders. |
| 128 | Completed (UI) + Functionality | /purchase/pr-04-my-approvals/ | Same as item 121: the approval list is for Finance and the GM only. Functionality: role rule in the backend. |

## Process flows

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 129 | Completed | /purchase/pr-03-… and PR-06 flow banner | Flow Material Requisition → Purchase Order → Purchase Receiving → Issue shown on the requisition, the requisition list and the PO list. |
| 130 | Completed | /stores-and-inventory/st-02-material-requisitions/ → flow banner; “Send to Purchase” | Banner: availability check, direct issue when in stock, otherwise Purchase Order → Receiving → stock update → Issue; “Convert to PR” is now “Send to Purchase”. |
| 131 | Completed (UI) + Functionality | /stores-and-inventory/ → ST-01, ST-03, ST-06 flow banners | Store set-up and purchase flow explained on the Stores dashboard, the receiving screen and the stock screen, with links to Stores Setup. Functionality: opening stock, automatic stock and value update are done by the backend. |

## Structure & dashboard

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 132 | Completed | Main menu → Finance | Finance, General Ledger, Cost Control, Tax, Analytics & Reports and MIS & Budgeting are all under the Finance menu. |
| 133 | Completed (UI) + Functionality | /receivables-payables-and-banking/fn-01-finance-dashboard/ → Profit & Loss | Profit & Loss card with Today, Daily (last 7 days) and Yearly (month by month) views. Functionality: the daily P&L is posted by the General Ledger backend. |

## City Ledger

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 135 | Completed (UI) + Functionality | /receivables-payables-and-banking/fn-02-city-ledger/ → Advance / room ledger; Receipt on every ledger | New “Advance / room ledger” form (advance, room ledger or company account), list of advances, a Receipt button on every ledger row and on every account ledger; note that only Finance records advances. Functionality: access by role and posting to the folio at check-in are done by the backend. |
| 136 | Completed (UI) + Functionality | /receivables-payables-and-banking/fn-02-city-ledger/ | Explains that the City Ledger tracks unpaid and credit amounts, kept separately per guest or company and never duplicated. Functionality: the duplicate check and settlement tracking are done by the backend. |

## Other finance items

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 138 | Completed | /integrations/ → accounting export | Tally option removed; the accounting export is a plain Excel / CSV file. |

## Cashier & billing

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 139 | Completed | Main menu → Finance → Tax & Compliance | GST Outward (GST Sales) is now in the Finance menu. The payments-in-a-day detail follows when the client sends the finance details. |

## Other finance items

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 140 | Completed | No change | Petty cash and ageing kept as they are. |
| 141 | Completed | Finance menu and /receivables-payables-and-banking/fn-06-payments/ | “Payments” renamed “Payables” in the menu, page title and the register. |
| 142 | Completed | Sidebar → Finance | One Shift Handover for all of Finance (kept under Finance; removed from Cost Control, General Ledger and Tax). |

## Cashier & billing

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 143 | Completed | /general-ledger/ac-12-export-to-external-package/ | Tally option removed; the export is Excel / CSV. |

## Other finance items

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 145 | Completed (UI) + Functionality | /hr-and-payroll/hr-04-joining-and-exit/ → Create and issue letter | New “Create and issue letter” form for offer and appointment letters using the formats of Setup (HRS-08). Functionality: numbering and e-mail of the letter are done by the backend. |
| 146 | Completed (UI) + Functionality | /hr-and-payroll/hr-05-duty-roster/ | Banner explains create → publish, who may create the roster (department head or users with the roster right) and the punching machine feeding attendance. Functionality: the machine connection and the rights are done by the backend. |

## GM Desk & dashboards

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 147 | Completed | /dashboards-and-approvals/da-10-gm-desk/ | New GM Desk (only for the GM) with a tile for every dashboard of the hotel. |
| 148 | Completed | /dashboards-and-approvals/da-02-gm-dashboard/ | The dashboard shows what is happening in the hotel; a note says there are no reports there. |
| 149 | Completed | /dashboards-and-approvals/da-02-gm-dashboard/ | My Dashboard and the GM Dashboard are one Manager Dashboard; priorities F&B sales, pick-up, cash / finance, housekeeping, engineering are listed in that order. |
| 150 | Completed | /dashboards-and-approvals/da-02-gm-dashboard/ | Same priority order shown on the dashboard. |
| 151 | Completed | Dashboards & Approvals menu | The separate GM Dashboard and My Dashboard are gone; one common Manager Dashboard remains. |
| 152 | Functionality | /dashboards-and-approvals/da-02-gm-dashboard/ | Access of GM, Housekeeping Executive and other managers by role is a backend function (a note on the dashboard explains it). |
| 153 | Functionality | /dashboards-and-approvals/da-02-gm-dashboard/ | Each user sees only the data of the role – backend function. |
| 154 | Functionality | /dashboards-and-approvals/da-02-gm-dashboard/ | Approvals pending lists only the approvals assigned to the logged-in user – backend function. |
| 155 | Completed | Menu and /dashboards-and-approvals/da-02-gm-dashboard/ | GM Dashboard renamed Manager Dashboard in every screen. |

## Not required

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 156 | Completed | KPI Scorecards removed | KPI Scorecards screen removed; the KPI targets in Setup now serve the dashboard. |
| 157 | Completed | Delegation removed | Delegation screen removed, with the delegation switch and column in Approval Types setup. |
| 158 | Completed | Briefing removed | Management Briefing screen and its print removed, with the briefing section of Alert Rules setup. |
| 159 | Completed | Approval Reports removed | Approval reports hub and its three reports removed. |
| 160 | Completed | Ad-hoc Analysis removed | Ad-hoc Analysis screen removed. |

## Analytics & reports

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 161 | Completed | Sidebar → Front Desk → Reports | Flash Report moved to the Front Desk Reports group. |
| 162 | Completed | Sidebar → Front Desk → Reports | Manager’s Report and Guest Statistics moved to the Front Desk Reports group. |
| 163 | Completed | Main menu → Finance | Analytics & Reports sit under Finance. |

## Owner app & group

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 164 | Functionality | Owner app | Every owner screen is built in the phone layout; the mobile app itself and its data are a backend / app function. |
| 166 | Completed | Owner Alerts removed | Owner Alerts screen removed, with the alert rules in Owner Approvals setup. |
| 167 | Completed | Owner Pack removed | Owner Pack and Documents screen removed, with the owner-pack list in App Content setup. |
| 168 | Completed | /owner-app-and-multi-property/ow-08-portfolio-view/ | Hotel drop-down (all hotels or one of the five) jumps to that hotel’s card. |
| 169 | Completed | /owner-app-and-multi-property/ow-09-group-reports/ | New Portfolio Performance Report (OW-R06) in Group Reports. |
| 170 | Completed | SL-05 Potential visits (planned) | Planned visits listed with the company name |
| 171 | Completed | SL-05 Account production after visits | Sales person and mobile number shown |
| 172 | Completed | /reservation/rs-28-shift-handover/ (menu: Reservations › Shift Handover) | One handover for Reservations, Sales and Revenue Management – the Sales and Revenue Management menus have no handover of their own; the note form says 'Reservations, Sales & Revenue Management · one handover'. |
| 173 | Completed | Horizontal menu | Module tab renamed Sales & Reservation |

## Dashboard & general

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 175 | Completed | /sales/sl-03-daily-sales-report/ → Create rate; /sales-setup/sls-01-sales-and-dsr-setup/ section B | A contract rate created from a DSR visit is active from its bookable-from date – no GM approval (hint in the Create rate pop-up, confirmation message); SLS-01 switch 'Rates created from a DSR need GM approval' is off by default. |
| 176 | Completed (UI) + Functionality | /sales-setup/sls-01-sales-and-dsr-setup/ (B · Email every DSR automatically to); /reservation/rs-21-reservation-reports/ → Daily Sales Reports (DSR) | Setup picks the GM / designated reporting person and a copy address; the DSR is not on any dashboard; Reservations › Reports has a 'Daily Sales Reports (DSR)' card → SL-04 (all DSRs, GM) and My reports (own DSRs). Functionality: the automatic e-mail is sent by the backend. |
| 177 | Completed | /reservation/rs-28-shift-handover/ | Same as item 172 – one Shift Handover (RS-28) for the whole Reservation module. |
| 178 | Completed | /reservation/rs-01-reservation-dashboard/ | Tiles read Rooms to sell, Today's occupancy, Today's Pickup, Today's Cancellation. Booking number has no hyphen; letters and digits are set in RSS-22 Numbering Series (prefix letters up to 8, total digits up to 12). |
| 179 | Completed | /reservation/rs-07-reservation-details/ → Modify | Modify opens RS-08 on the same booking with its arrival, departure, status, room type, rate plan, guests, guest name and mobile filled in; every booking listed in RS-07 has its own Modify page (19 added). |
| 180 | Completed | /reservation/rs-01-reservation-dashboard/ | Each KPI tile has its own colour; 14-day bars coloured by how full the night is. |
| 182 | Completed | /front-desk/fd-41-room-calendar/ → click a booking | The Guest and booking pop-up has no Assign room and no Modify button – only Guest profile, Open booking and Close. Room assignment stays on Room Allocation (FD-40). |
| 183 | Completed | /reservation/rs-20-approvals/ | Every request has a View button: the cards (Pending for me, My requests) and a new View column in Approval history open the request's full detail. |

## New reservation

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 186 | Completed | /reservation/rs-05-new-reservation/ → A Stay › Source & arrangements; C Rooms & rates | No Package option on New Reservation: Source & arrangements has none and the Ayurveda package plan is no longer offered in the rate plan list. |
| 187 | Completed | /reservation/rs-05-new-reservation/ | Same as item 186 – Package removed from New Reservation. |
| 189 | Completed (UI) + Functionality | /reservation/rs-05-new-reservation/ → C Rooms & rates › Room no. | Room no. under each room says only Front Office users can choose or change a room; others leave it for Room Allocation (FD-40). Functionality: the role right that locks the field for other users is enforced by the backend. |
| 190 | Completed | /setup/rss-14-reservation-parameters/ → Rooms treated as a group (from) | Reservation Setup has one setting for the number of rooms that makes a group (6 by default); New Reservation takes up to one room less and offers '6 or more – group booking', which opens the group form. |
| 191 | Completed | /reservation/rs-06-reservation-search-list/ | A booking of two or more rooms is listed as one line per room under the guest's name ('Room 1 of 3'), each with its room type, room number and its share of the total and balance; tab counts and pages follow. |
| 192 | Completed (UI) + Functionality | /front-desk/fd-40-room-allocation/ | Room Allocation shows the flow: reservation created → room assigned (e.g. 105) → check-in → room blocked for every night of the stay → no other booking can take it → free after check-out. Functionality: the block itself is kept by the backend inventory. |
| 193 | Completed (UI) + Functionality | /front-desk/fd-40-room-allocation/ → Assign / Change | Only rooms free for every night of the stay are offered; an allocated / checked-in room is blocked from arrival to departure for every other booking. Functionality: double-allocation is prevented by the backend. |
| 194 | Completed | /reservation/rs-05-new-reservation/ → D Billing › Advance payment mode; /setup/rss-23-payment-modes-and-currencies/ | 'Payment upon arrival' added to the advance payment mode list and to the payment-mode master in Setup (RSS-23, code ARRIVAL, Pay at hotel) with its edit form. |
| 195 | Completed (UI) + Functionality | /reservation/rs-05-new-reservation/ → C Rooms & rates (rate plan CORP / AGENT) and D Billing | Choosing the CORP or AGENT rate plan shows the corporate / agent account; its contract rate (SL-02) fills the rate per night and the advance mode comes from the contract. 'Rate per night · custom rate' can be typed to override. Functionality: filling the advance mode from the contract is done by the backend. |
| 196 | Completed | /reservation/rs-05-new-reservation/ → C Rooms & rates | With a corporate rate plan the user picks the travel agent / corporate account instead of typing a rate; the contract rate is picked up automatically, and the rate field stays open as a custom rate. |
| 197 | Completed | /reservation/rs-05-new-reservation/ → E Requests | Guest requests: after the first request, 'Add another request' opens request 2, 3 and 4 (special request, goes to, needed by, note). |
| 198 | Completed (UI) + Functionality | /reservation/rs-05-new-reservation/ → C Rooms & rates › Room no.; /front-desk/fd-40-room-allocation/ | A room number can be chosen when the booking is made (all rooms listed by category) or left as 'Not chosen – Front Desk allocates on arrival'. Functionality: checking that the room is free for the stay is done by the backend. |

## Expected arrivals

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 199 | Completed | RS-26 Expected Arrivals | Room allocation filter and 'Rooms allocated' tile removed; Room no. shows only what Front Office allocated ('On arrival · Front Office') |
| 200 | Completed | RS-26 Print GRCs → FD-O01 | Print GRCs asks the arrival date and opens every GRC of that date (one A4 page each); pre-filled GRCs added for every arrival; 'Print ticked guests' kept |
| 202 | Completed | RS-26 Expected Arrivals | Room allocation (FD-40) button removed from the header and help panel |
| 203 | Completed | RS-26 Print / Export | Print and export leave out Balance, Status, Special requests, Room no. and GRC |
| 204 | Completed | RS-26 Print / Export | A4 landscape preview and print |
| 205 | Completed | RS-26 Export | Export offers PDF and Excel only (no Word) |

## Availability chart & room calendar

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 206 | Completed | RS-04 Availability Chart (and its own window) | Available rooms and available rooms by room type now lead every month of the chart, above house and occupancy figures |
| 209 | Completed | /front-desk/fd-41-room-calendar/ | Occupied stays are red and allocated (confirmed, room assigned) stays are green on the calendar and the vertical view; the colour key reads Occupied / Allocated. |
| 210 | Completed | Menu: Front Desk › Room Calendar (/front-desk/fd-41-room-calendar/) | Room Calendar is removed from the Reservations menu; every link to it (RS-01 tiles and quick links, other screens) now opens the Front Desk Room Calendar FD-41. |
| 211 | Completed | /reservation/rs-07-reservation-details/; /front-desk/fd-02-arrivals/ → Express check-in / guest panel | RS-07 has no 'Check in (Front Desk)' button. In FD-02 the express check-in panel and the arrival panel carry an 'Edit check-in' button that opens the full check-in screen FD-03 for that booking. |

## Enquiry

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 213 | Completed | RS-03 Enquiry List, RS-03a Enquiry Detail, RS-02; setup RSS-20 Reason codes | Close enquiry (one or ticked) with a closing reason; reasons are the 'Closed enquiry' reason codes in RSS-20 (two new: guest cancelled the trip, duplicate enquiry); closed enquiries show as Closed |

## Cashier & billing

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 214 | Completed | Setup RSS-21 template QUOTE-DOC; RS-02 / RS-03a Send quote and quote preview | Quote document template in setup: layout, what the PDF shows, validity, terms & conditions and footer; Send quote names the setup templates and attaches the PDF; every quote preview prints the terms |

## Group booking & waitlist

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 215 | Completed (UI) + Functionality | RS-14b New group – Meal plans for each night | Selling price per guest is typed for every night; the total follows it. Saving the price on the booking needs the backend |
| 216 | Completed | RS-14b New group | Meal element per guest comes from the plan (RSS-05) and is shown read-only |
| 217 | Completed (UI) + Functionality | RS-14b New group | Manual meal selling price per guest added; storing it needs the backend |
| 218 | Completed | RS-14b New group | The selling price is added on top and never changes the meal element of the plan |
| 219 | Completed (UI) + Functionality | RS-14b New group | Separate columns and totals: meal element value and selling value; posting the two values to F&B and the folio needs the backend |
| 220 | Completed (UI) + Functionality | RS-14b New group → RV-10 Group evaluation | Save as draft or Send for revenue approval; booking is completed only after approval. The approval workflow itself needs the backend |
| 221 | Completed (UI) + Functionality | Setup RSS-11 Inventory & Overbooking; RS-16 Waitlist | Switch and limit (e.g. 10 rooms a night) in RSS-11; every waitlist form takes rooms up to that limit even when full. Holding the rooms against inventory needs the backend |

## Guest profile & pick-up

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 222 | Completed | RS-18 Guest Profile – Stays (all 70 profiles) | Past stays show 'Paid by' with only the last 4 digits / gateway token and a note that card numbers are never saved; past-stay numbers now open the folio history (FD-34) instead of a dead link |
| 223 | Completed | RS-27 Pick-up Performance (screen, A4 preview and exports) | No '+' before figures; every negative figure shows '-' in red |

## Corporate / agent account

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 224 | Completed | SL-06 New corporate / agent account | Parent account field removed |
| 225 | Completed | SL-06 (Commission payout, Rate type), SL-01 (Commission paid on), SL-02 (Rate basis) | 'Non-commissionable rate' option added |
| 226 | Completed | SL-06 and SL-02 Valid from / to; SL-01 season dates | Dates are picked from the calendar only – no typed date boxes; SL-01 season dates open the season's calendar form |
| 227 | Completed | SL-06 Rates and discounts | Rates can be typed straight into a grid (room type × meal plan × single / double / triple, by season); the upload stays as an option |
| 228 | Completed | SL-06 Travel agent details; SL-01 shows the payout account | Commission payout bank account in full: account holder, number, IFSC, bank and branch; paid monthly by the commission statement (FN-06) |

## Reservation reports

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 229 | Completed | /reservation/rs-21-reservation-reports/ → Arrivals list → Run report | Columns: booking, guest, room type, rate / night, meal plan, check-in, check-out, nights, source, segment, agent / company, status (landscape A4). |
| 230 | Completed | RS-21 → Booking pace vs last year | Room nights and revenue on the books against the same day last year, difference and % change. |
| 231 | Completed | RS-21 → Bookings by source / segment / channel | Every filter printed on the report (Filters line on every RS-21 report); columns source, segment, channel, bookings, room nights, revenue, ARR, share. |
| 232 | Completed | RS-21 → Company / agent production | Room nights and average rate added (with bookings and revenue). |
| 233 | Completed | RS-21 → Tentative / auto release | Check-in, check-out, nights, room type, source; filters printed on the report. |
| 234 | Completed | RS-21 → Payment receipts register | Guest, check-in, check-out added; filters printed on the report. |
| 235 | Completed | RS-21 → Refund report | Guest, check-in, check-out added; filters printed on the report. |
| 236 | Completed | RS-21 → Waitlist report | Guest, mobile, check-in, check-out, nights, room type, rooms; filters printed on the report. |
| 237 | Completed | RS-21 → Group block & pickup | Check-in, check-out, cut-off, rooms, blocked / picked-up room nights, total booking value, total amount picked up. |
| 239 | Completed | RS-21 | VIP & special requests report removed (card, filter sheet, preview, schedule option). |
| 240 | Completed | RS-21 → Channel booking report | Every channel: bookings, room nights produced, total amount, ARR, cancellations, messages / failed / queued. |

## Dashboard & analysis

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 241 | Completed | RS-23 Channel Booking Queue | Sits in the Revenue Management menu; its breadcrumb now reads Revenue Management (no longer Reservations) |
| 242 | Completed | RV-01 Revenue Dashboard (+ revenue colour scale) | Yesterday's date written out; vs budget in %; Forecast month end replaced by Year to date (from 1 Apr) with budget and last year; occupancy colours run red (empty) to green (occupied) |
| 243 | Completed | RV-02 Business on the Books | By-date table (next 30 days) shows ARR instead of revenue; the headline figure is ARR next 30 days |
| 244 | Completed | RV-03 Pickup Pace (menu, title) | Renamed everywhere |
| 245 | Completed | RV-03 Pace by segment and channel | Rows with no data are not shown (all RV tables checked) |
| 246 | Completed (UI) + Functionality | RV-04 Next 12 months | Budget occupancy removed; same month last year and competitor trend added; trend needs the rate shopper feed |
| 247 | Completed | RV-05 Demand Calendar | Every date shows % on the books and the rooms still available; occupancy and demand colours use the same red-to-green scale as the dashboard |

## Rate grid & channel queue setup

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 249 | Completed | RV-06 Rate rules | One base rate per room type, 1 adult 1 night |
| 250 | Completed | RV-06 Automatic increments | Double occupancy and each additional guest per room type |
| 251 | Completed (UI) + Functionality | RV-06 Linked rate plans | Switch + list of plans that follow the base; automatic update runs in the backend |
| 252 | Completed (UI) + Functionality | RS-05 rate (rs05-calc.js) | Adjusted rate filled from the grid by room type, plan and adults; live rates need the backend |
| 253 | Completed (UI) + Functionality | RV-06 linked plans, RS-05 | Group and contract rates (CORP, AGENT, GROUP) are not adjusted |

## Restrictions & overbooking

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 254 | Completed | RV-07 | Close / open channel section removed |
| 255 | Completed (UI) + Functionality | RV-07 banner, RSS-10 Where restrictions apply | Restrictions apply to bookings made in Aviv PMS |
| 256 | Completed (UI) + Functionality | RSS-10, RV-13 Connection | External bookings only where the Channel Manager supports restrictions |
| 257 | Completed (UI) + Functionality | RV-13 Connection | Own two-way connection, white-label channel manager as fallback; per-OTA support |

## Competitor rates & recommendations

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 258 | Completed | RV-08 Edit rates manually, RVS-02 switch | Manual correction form now has its button |
| 259 | Completed (UI) + Functionality | RV-08 suggestion + Lowest across the OTAs, RVS-02 amount | Closest competitor minus ₹200 (setup); lowest OTA from online search needs the shopper |
| 260 | Completed | RV-13 Channel Manager, RV-09 | Parity sits under the Channel Manager (menu, breadcrumb) |
| 261 | Completed | RV-10 View request | Whole group request in a pop-up |
| 262 | Completed | RV-11 Groups & Recommendations | Renamed in menu, title and links |

## Reports

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 264 | Completed (UI) + Functionality | RV-R03 Pickup report | Picked up on a date by stay month, zero months hidden, future months included |
| 265 | Completed | RV-R06 | Immediate past rate with when it was set and the change |
| 266 | Completed | RV-R09 Productivity Report | Renamed in page, RV-12, AN-01, ANS-01 |
| 267 | Completed | RV-12, AN-01, ANS-01 | Denials & Regrets removed and archived |

## Cashier & billing

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 268 | Completed (UI) + Functionality | RV-13 Channel Manager (new) | Flows, three inventory modes, rooms sent to OTAs; OTA connection is backend |

## Reports

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 269 | Completed (UI) + Functionality | RV-13 Channel rates grid | Laid out like the Rate Grid |
| 271 | Completed (UI) + Functionality | RV-13 Sync | Push on change, periodic sync, full nightly sync, sync log with retry |

## Front desk home

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 273 | Completed | /front-desk/fd-20-form-c-form-iii-register/; /front-desk-setup/fds-07-form-c-form-iii-settings/ | Red alert when the arrival report is not submitted 6 hours after check-in (FDS-07 setting, 24-hour deadline kept); Mark submitted records it as Submitted; departures have their own Mark departure submitted within 24 h after departure. |
| 274 | Completed | /front-desk/fd-21-night-audit-console/ | The console shows 'N checks remaining before the night audit can run' with the list of what still blocks it. |
| 275 | Completed | /front-desk/fd-14-departures/ → tile Not out after 12:00 | Red tile and list of guests due out today who are still in house after the 12:00 check-out time without an approved late check-out, each with Check-out and Late C/O; approved late check-outs are shown apart. |
| 276 | Completed | /front-desk/fd-40-room-allocation/ | Every allocated booking has its own Check-in button in the Allocation column (opens FD-03 for that booking), as on Arrivals; not-allocated bookings read 'Allocate first'. |
| 277 | Completed | /front-desk/fd-06-room-board/ → click an occupied room | Clicking an occupied room opens the Guest and booking pop-up (same as the Front Desk room calendar) with Guest profile, Open booking, Room details and Close; vacant rooms open the room drawer. |
| 278 | Completed | /front-desk/fd-39-shift-handover/ | One Shift Handover for the whole Front Desk – Front Office, Guest Relations, Cashier and Night Audit write and read the same handover; the separate Guest Relations handover is removed from the menu. |

## Guest relations

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 279 | Completed | /front-desk/fd-38-guest-communication/ → Pre-arrival calls | Pre-arrival list built from the arrivals: each guest with ETA, room, mobile, known requests and call status; Call / notes opens the call sheet (outcome, notes, written requests) and Save marks Pre-arrival done; Open booking opens RS-07. Setting in FDS-18 (call 1 day before arrival). |
| 280 | Completed | /front-desk/fd-30-concierge-services/ → New booking | Travel Desk keeps only airport pick-ups / drops, railway and local transfers (services schedule, tours and concierge log removed). New transfer booking: guest name on the name board, for an in-house guest or a future booking – future transfers are added to the reservation and show in Reservations. |
| 281 | Completed | /front-desk/fd-38-guest-communication/ → Pre-arrival calls; /front-desk-setup/fds-18-wake-up-call-message-settings/ (Pre-arrival calls) | Guest Communication checks the arrival list a day before arrival, marks the pre-arrival call done and assigns written requests to Housekeeping, Front Office or F&B with a needed-by time. |

## Cashier & billing

| # | Status | Where | What changed / how to check |
|---|---|---|---|
| 282 | Completed | /front-desk/fd-18-cashier-shift/activity.html | Shift activity is read only: it fills itself from the payments, paid-outs and exchanges taken at Front Office; a note says nothing can be added there. |
| 283 | Completed | /front-desk/fd-18-cashier-shift/ → Petty cash voucher; close.html; /front-desk-setup/fds-13-cashier-counters-shifts/ | Petty cash payment from the counter with a printed voucher (no., paid to, expense head, amount, approved by, signatures) kept with the cash; at close and in the shift report the petty cash vouchers are shown separately. Limits, approval and expense heads set in FDS-13. |
| 284 | Completed | /front-desk/fd-35-advance-deposit-ledger/ → New advance receipt | Advance deposits can be taken for future bookings as well as today's arrivals ('Deposit for' choice); the Refund option, Refunded tile and filter are removed – refunds of cancelled bookings are handled in Reservations. |
| 286 | Completed (UI) + Functionality | /front-desk-setup/fds-20-night-audit-settings/; /front-desk/fd-21-night-audit-console/ | Reports generated at 03:00 (ready about 02:58); the business date changes only after the night audit – if not done by 11:00 every screen keeps the previous day and warns. Functionality: the scheduled audit run and the date roll are done by the backend. |
| 287 | Completed | /front-desk/fd-37-account-posting/night-audit.html | Business Report has a Night audit history tab listing every audit with its times and report pack. |
| 288 | Completed | /front-desk/fd-22-front-desk-reports/ → Arrivals, in-house and departures lists (FD-R01) | Arrivals, In-house and Departures are three separate lists, each with check-in and check-out; the In-house list is for the one business date only; the filter offers each list. |
| 289 | Completed | /front-desk/fd-22-front-desk-reports/ → Room status (FD-R02) | Room status shows room type, guest, check-in and check-out dates, pax, adults and meal plan; the status column and status filter are removed. |
| 290 | Completed | /front-desk/fd-22-front-desk-reports/ → Cashier shift (FD-R05) filters | The user dropdown lists all users (All users and every Front Desk user); the shift dropdown lists every shift. |
| 291 | Completed | /front-desk/fd-22-front-desk-reports/ → Allowances, voids & re-opens (FD-R07) | Folio name only – the booking number is not shown. |
| 292 | Completed | /front-desk/fd-22-front-desk-reports/ → High balance (FD-R09) | Check-in and check-out dates added. |
| 293 | Completed | /front-desk/fd-22-front-desk-reports/ → Advance received & deposit ledger (FD-R21) | Advance received report: every receipt in the period with receipt no., date, booking, guest, arrival, mode and amount, followed by the ledger by status. |
| 294 | Completed | /front-desk/fd-22-front-desk-reports/ → Guest service report (FD-R16) | Log book / handover report renamed Guest service report, with date, room number and guest name for every entry. |
| 295 | Completed | /front-desk/fd-22-front-desk-reports/ → Concierge & transport (FD-R23) | Date and time are separate columns. |
| 296 | Completed | /front-desk/fd-22-front-desk-reports/ → Loyalty enrolments & stays (FD-R24); /front-desk-setup/fds-27-loyalty-programme-settings/ (Points) | Check-in, check-out, total days, points credited this stay, total points and what is credited; points per night by tier set in Loyalty Programme Settings (FDS-27). |
| 297 | Completed | /front-desk/fd-22-front-desk-reports/ → Room move & upgrade (FD-R26) | Guest number removed, check-out date added, 'When' renamed 'Moved date'. |
| 298 | Completed | /front-desk/fd-22-front-desk-reports/ → Requests & complaints with SLA (FD-R27) | Room number only (no word 'room') and a date column. |
| 299 | Completed | /front-desk/fd-22-front-desk-reports/ → Form III pending (FD-R04) | Check-in and check-out dates added; 'Due by' shows a proper date and time (DD-MM-YYYY HH:MM). |
| 300 | Completed | /front-desk/fd-22-front-desk-reports/ → Police / guest register (FD-R17) | Separate check-in and check-out columns in DD-MM-YYYY. |
| 301 | Completed | /front-desk/fd-22-front-desk-reports/ → Credit transaction register (FD-R20) | Check-in and check-out dates added. |
| 302 | Completed | /front-desk/fd-22-front-desk-reports/ → No-show (FD-R11) | Report is No-show only (cancellations stay in Reservation reports), with check-in, check-out, no-show charge and payment status. |
| 305 | Completed | /front-desk/fd-22-front-desk-reports/ → Night audit pack (FD-R13) | Summary of last night, month to date and year to date (rooms, occupancy, ADR, RevPAR, revenue by department, collections, arrivals / departures) above the postings. |
| 306 | Completed (UI) + Functionality | /front-desk/fd-22-front-desk-reports/ → Complimentary & house use rooms (FD-R19) | Guest name, room, check-in, check-out, value and who approved; complimentary room nights listed. Functionality: creating a complimentary room (room charge at zero against a paymaster) is done by the backend. |
| 307 | Completed | /front-desk/fd-22-front-desk-reports/ → Occupancy performance (FD-R28) | Room revenue per night and the total revenue row added. |
