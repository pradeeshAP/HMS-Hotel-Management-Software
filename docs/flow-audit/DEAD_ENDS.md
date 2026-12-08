# Dead-end register, Aviv PMS (audit of 2026-11-05)

**Result:** 171 setup-to-screen dead ends were found and fixed; the recheck of 1,612 field-to-screen checks shows 0 open. Reverse gaps, duplicated settings, stale links, unreachable pop-ups and dead buttons are listed below with what was done.

Scope: 1,717 pages, 248,350 form controls, 8,379 tables, 8,880 pop-ups across every setup and operating module. Re-run: `python tools/flow-extract.py`, then `python tools/flow-verify.py rss ops --fails`, `python tools/flow-masters.py`, `python tools/flow-reverse.py`, `python tools/flow-deadends.py`.

## How far this audit can prove things
- The 1,612 checks were written by reading each setup screen's field list and the inventory documents. Fields of the same kind (per role, per item, per floor) are checked as one group, not one by one.
- A check proves the field, column, option or text **has a place** on the screen. It does not prove the numbers would flow; that needs the JavaScript and backend.
- Rule-type settings that change behaviour only (for example "Block logout with open shift") have no check unless the screen needs to show them.
- Many fixes are a real field, column, row or dropdown option. Others are a line of text saying where the value comes from. See section 2.

## 1. Setup field with no place on the screen that needs it (171 found, all fixed)
| Setup field | Screen that had no place for it |
|---|---|
| **RSS (125)** | |
| RSS-02 Total rooms | RS-01 |
| RSS-02 Official classification | RS-11 |
| RSS-02 Nearest airport | RS-11, FD-30 |
| RSS-02 Transfer time | FD-30, RS-11 |
| RSS-02 Arrival directions | RS-11, FD-O10 |
| RSS-02 Primary / additional language | RS-18, RS-02, FD-38 |
| RSS-02 Minimum check-in age | FD-04 |
| RSS-02 Smoking policy | RS-11 |
| RSS-02 Pet policy | FD-O01 |
| RSS-02 Parking and EV | FD-O01, RS-11 |
| RSS-02 Guest internet | RS-11, FD-O01 |
| RSS-02 Accessibility | RS-05, RS-18 |
| RSS-02 Privacy notice | RS-11 |
| RSS-03 Maximum occupancy | RS-08, FD-04 |
| RSS-03 Extra bed allowed | RS-08, FD-03, HK-03 |
| RSS-03 Accessible type | RS-05 |
| RSS-03 Connecting possible | FD-09 |
| RSS-03 Minimum guests | RS-05 |
| RSS-04 Connecting room | FD-09 |
| RSS-04 Door lock ID | FD-03, HK-03 |
| RSS-05 Meal plan code and name | FD-08 |
| RSS-05 Service times | RS-11 |
| RSS-07 Extra adult / extra child charge | RS-05, RS-08, FD-03 |
| RSS-07 Inclusions | RS-11 |
| RSS-07 Promo code | RS-05 |
| RSS-07 Book at least / at most days ahead | RS-05 |
| RSS-07 Minimum stay of plan | RS-05 |
| RSS-07 Package inclusions (daily Ayurveda) | RS-24, RS-11 |
| RSS-08 Rate of each date when extending | FD-10 |
| RSS-09 Season name | RS-04, RSS-08 |
| RSS-09 Season price change | RSS-08, RV-06 |
| RSS-09 Special date name | RS-04, RSS-08, RV-03 |
| RSS-09 Special date minimum stay | RS-05 |
| RSS-10 Min / max stay | RS-04, RS-05, RS-08 |
| RSS-10 Closed to arrival | RS-04, RS-05 |
| RSS-10 Closed to departure | RS-04, RS-05 |
| RSS-10 Stop-sell | RS-04, RS-05, RSS-08 |
| RSS-11 Rooms held back / allotment | RS-04, RV-07 |
| RSS-11 Group blocks deduct | RS-04 |
| RSS-12 Policy name + text to guest | RS-07 |
| RSS-12 Deadline counted from | RS-05 |
| RSS-12 Late-arrival exception | FD-02 |
| RSS-13 If not paid (alert, release, cancel) | RS-10 |
| RSS-14 Children stay free up to age | RS-08, RS-14, FD-04, RS-11 |
| RSS-14 Extra bed charge | RS-08, FD-03, RS-11 |
| RSS-14 Extra beds per room | RS-05 |
| RSS-14 Booking horizon | RS-05 |
| RSS-14 Longest stay | RS-05, RS-08, FD-10 |
| RSS-14 Weekend uplift | RS-05 |
| RSS-14 Late arrival hold | FD-02 |
| RSS-14 Day-use rooms | RS-05, FD-04 |
| RSS-15 Segment | RS-14, FD-07 |
| RSS-15 Who collects the payment | RS-23 |
| RSS-17 Add-on name, price | RS-08, RS-24, FD-03, FD-04, RS-14, RS-11 |
| RSS-17 Charged basis | RS-24 |
| RSS-17 Department | RS-24 |
| RSS-17 Posts to the bill | RS-24 |
| RSS-17 Needs advance booking by | RS-24 |
| RSS-17 Maximum per day | RS-24, RS-05 |
| RSS-17 Package | RS-05, RS-07 |
| RSS-18 Title | RS-02 |
| RSS-18 Country + dial code | RS-02 |
| RSS-19 Special request | RS-24 |
| RSS-19 Department notified | RS-24 |
| RSS-20 No-show reason | RS-13 |
| RSS-20 Discount reason | RS-08, FD-07 |
| RSS-20 Rate change reason | RS-08, FD-07 |
| RSS-20 Upgrade reason | RS-25 |
| RSS-20 Refund reason | RS-12 |
| RSS-20 Overbooking reason | RS-05 |
| RSS-21 Cancellation template | RS-12 |
| RSS-21 Advance reminder | RS-10 |
| RSS-21 Pre-arrival template | FD-O10 |
| RSS-21 Language | FD-38 |
| RSS-22 Refund number RF- | RS-12 |
| RSS-22 Quote number QT- | RS-03, RS-02 |
| RSS-23 Payment mode | FD-15 |
| RSS-23 Currency + rate | RS-10 |
| RSS-25 Own limit | RS-08 |
| RSS-26 Pricing rule threshold, change | RSS-08 |
| **FDS (18)** | |
| FDS-04 Day-use window | FD-04 |
| FDS-04 Max guests per room enforced | FD-04 |
| FDS-04 Incidental deposit | FD-04 |
| FDS-04 Post-stay charges | FD-34 |
| FDS-05 Guest photo | FD-O01 |
| FDS-06 ID types | FD-04 |
| FDS-10 Bill windows | FD-O02 |
| FDS-11 Terms and declaration | FD-O03 |
| FDS-12 Card last 4 digits | RS-10 |
| FDS-13 Counters | FD-O17 |
| FDS-13 Opening float | FN-08 |
| FDS-15 Mobile key | FD-03 |
| FDS-16 Devices (scanner, printer) | FD-04 |
| FDS-21 Outlets and timings | FD-01 |
| FDS-21 Wi-Fi network | FD-01 |
| FDS-21 Local information | FD-01 |
| FDS-21 Emergency contacts | FD-01 |
| FDS-28 Online check-in | RS-11 |
| **HKS (1)** | |
| HKS-02 Pickup status | FD-06 |
| **LFS (1)** | |
| LFS-02 Categories | FD-23 |
| **MTS (1)** | |
| MTS-04 Labour rate | MT-O01 |
| **RTS (9)** | |
| RTS-02 Outlets | RT-11, CC-03 |
| RTS-02 Licence no | RT-O02 |
| RTS-03 Recipe link | CC-02 |
| RTS-04 Modifiers | KT-02, RT-O01 |
| RTS-09 Tips | RT-10 |
| RTS-10 Invoice series | RT-10 |
| RTS-10 Opening float | FN-08 |
| **BQS (2)** | |
| BQS-02 Muhurtham / weekend day type | BQ-03 |
| BQS-04 Outside vendor fee | BQ-08 |
| **PRS (2)** | |
| PRS-01 Vendor GSTIN | FN-05 |
| PRS-01 MSME | FN-09 |
| **STS (2)** | |
| STS-01 HSN + tax | ST-O01, TX-03 |
| **FNS (2)** | |
| FNS-03 Warn / block | FD-17 |
| FNS-05 Series | FN-06 |
| **TXS (2)** | |
| TXS-01 GST registrations | TX-02 |
| TXS-03 HSN / SAC | ST-O01 |
| **HRS (4)** | |
| HRS-04 Tax regime | HR-11 |
| HRS-06 Holidays | HR-05, HR-06, HR-11 |
| **RVS (1)** | |
| RVS-06 Group wash | RV-10 |
| **LG (1)** | |
| LG-04 Roles | LG-05 |

## 2. What was added, screen by screen
**Reservation**
- RS-04: rows for season, special date, minimum stay, closed to arrival and departure, stop-sell, rooms held back, group block, on all 14 charts.
- RS-05: rate plans GROUP, PKG-AYUR, COMP; room-type facts and rate-plan facts for the chosen values; selling rules for the booked dates; promo code, package, kind of stay; 36 states for place of supply; all payment modes; five more preferences; charged basis, department, notice and daily limit on each add-on.
- RS-07: inclusions, package. RS-08: limits, master reasons, add an extra. RS-10: unpaid rule, reminder link, currency and rate, card digits. RS-11: hotel information block on each confirmation, inclusions. RS-12: master cancellation reasons, refund number, template. RS-13: no-show reason. RS-14: segment, children rule, extras. RS-18: language, access needs. RS-02: title, country with dial code, language, quote number. RS-24: add-ons by department and special requests by department. RS-25: upgrade reason, all preferences. RS-06, RS-23, RS-26, RS-27: full source and channel filters.
- Records: 19 bookings and 16 guests were listed on FD-02, FD-14 and RS-09 but had no record on RS-07 or RS-18. Short records were added.

**Reservation Setup:** RSS-03 room areas; RSS-08 season and restriction table; RSS-09 season-name map; RSS-18 Accessible room; RSS-20 and RSS-14 hold the lists the screens use.

**Front Desk:** FD-01 house information; FD-03 extra bed, extra adult, add-ons, door lock ID, mobile key, all titles; FD-04 full rate plans, segments, titles, ID type and scanner, day use, age and capacity rules, incidental deposit; FD-07 segment in the rate cell, master reasons, all rate plans; FD-08 rate and meal plan in the header, modes, currencies; FD-10 **rate of each date** for extra nights (it used one flat rate); FD-23 categories; FD-38 language; FD-O01, O02, O03, O10, O17 missing lines.

**Other modules (real field or column):** HK-03 door lock ID and extra bed; HK-13, 20, R02, R06 real section names; HK-23 VIP levels; LA machine codes from LAS-07; ST-O01 HSN column on 11 GRNs; PRS-01, TXS-01, BQ-08 all 36 states; RT-09 steward names.

**Text line only (no new control):** FD-02, FD-09, FD-17, FD-30, FD-34; RV-06, RV-07, RV-10; HR-05, HR-06, HR-11; KT-02, RT-O01, RT-O02, RT-10, RT-11; CC-02, CC-03; TX-02, TX-03; FN-05, FN-06, FN-08, FN-09; BQ-03, BQ-08; MT-O01; RS-03. If you want any of these as a real column or field, tell me which.

## 3. Option on a screen with no setup behind it (reverse dead ends)
Found 226 lists. 23 setup screens now carry a card **Lists used on other screens** holding those values, and values that did not match a master were corrected (VVIP, Afternoon shift, Section B, Rack rate, FIT, Night desk, SAR, Washer 1, TV / IT, Torn, Group / conference).

108 lists remain in `reverse-after.txt`. Read through, these are mostly screen filters and working choices that need no master ("Due today", "Arrivals only", "Group vs transient", employee and company names from records). A few could still be promoted to setup if you want: RS-14 "Fill from", RS-19 "Rate basis" (held as text on RSS-15).

## 4. Redundant settings (same value kept in several setup screens)
| Setting | Was kept in | Owner now | Others |
|---|---|---|---|
| Check-in and check-out time | RSS-02, RSS-14, FDS-04, FDS-21 | RSS-02 | read-only with a link |
| Minimum guest age | RSS-02, RSS-14, FDS-04 | RSS-02 | read-only |
| Time zone | RSS-02, RSS-14, FDS-04, AD-03 | AD-03 | read-only |
| Base currency | RSS-02, RSS-14, AD-03 | AD-03 | read-only |
| Financial year | RSS-02, AD-03 | AD-03 | read-only |
| Supplier GSTIN and legal name | FDS-11, TXS-01 | TXS-01 | read-only |
| Rounding, tax date | RSS-02, RSS-06, FDS-11 | RSS-06 | read-only |
| Child age counted on | RSS-05, RSS-07, RSS-14 | RSS-14 | read-only |
| Late-arrival hold | RSS-12, RSS-14 | RSS-14 | read-only |
| Auto release, tentative hold, selling horizon | three fields inside RSS-14 | one field each | read-only |
| Group blocks deducting | RSS-11, RSS-14 | RSS-14 | switched off on RSS-11 |

Shared lists kept in two places, not merged, banner added on each pointing to the other: taxes (RSS-06, TXS-02/04), payment modes and currency (RSS-23, FDS-12, FDS-14), number series (RSS-22, FDS-11, AD-06), templates (RSS-21, AD-07), users (RSS-24, LG-02/04), limits (RSS-25, LG-06, DAS-01), pricing rules (RSS-26, RVS-05), events (RSS-09, RVS-03), hotel identity (RSS-02, AD-02, TXS-01).

Extra bed on RSS-07 and Overbooking on RVS-06 were locked in the second pass.

## 5. Mechanical dead ends
| Kind | Found | Now |
|---|---|---|
| Links to the "coming next" page for modules already built | 19 pages | 0 |
| Stale "next phase" text | RS-09 (80), RS-18 (123), FN-02, CC-09, HKS-09 | 0 |
| Buttons and links that did nothing | 1,815 | open a Done pop-up |
| Pop-ups no button could open | 143 on 92 pages (up to 6 a page) | opener in the page header; see section 7 for what remains |
| Bookings and guests with no record | 19 and 16 | records added |
| Broken in-page links | 170 + 21 | 0 |
| Pages no page linked to | 12 | 0 (the 6 home scenes are loaded in a frame) |
| Old workflow files pointing at the placeholder | 4 | updated |

## 6. Decisions
All three data disagreements are settled; see section 8. Demo values I invented still need the hotel's real ones: room areas (30, 32, 55, 75 m²), airport 42 km and 60 min, railway 8 km, directions text, add-on notice hours and daily limits, steward Rajan P, contents of the new short records.

## 7. Still open
- RSS-02 start page choice cannot affect sign-in without the backend.
- "Done" pop-up text is the same everywhere.
- `allmasters.md` lists 622 dropdown groups and `masters.md` about 300. I read the Reservation, Front Desk and all other module rows after filtering about 550 false matches (for example a reason list compared with the wrong master, or one row per roster cell). All real gaps were fixed. The 75 left after filtering are lists limited on purpose (walk-in rate plans, free lockers only, table booking without In-room Dining) or wider than a master for a good reason (Staff canteen on wastage).
- `unused-records.md` lists 760 setup records whose exact text is not on an operating screen. Most are short codes, group titles or demo rows added on setup screens. Nothing was changed for these; they were read as a list, not traced one by one.
- `reverse-after.txt` lists 109 option lists with no setup source. These are filters and working choices that need no master.
- 273 per-record pop-ups have no button because they are unused copies (RS-10 Void and Receipt on bookings with no payment, FD-15 step 1, RS-02, RS-20).
- Text lines remain where they fit: print documents and notes such as RV-06, RV-07, FN-08, FD-17, TX-03 (a bill register, HSN sits on the item lines).
- Nothing is committed. Backup before the audit: `../live screens_ARCHIVE/before-flow-audit-2026-11-05.tar.gz`.

## 8. Second pass (requested after the first report)

**Decisions taken**
- Seasons: RSS-09 is the only set. Old names removed from RS-05, RS-08, RS-11, RS-14, RS-19, RSS-02. Dates and factors now follow RSS-09 (Regular 100%, Peak 135%, Shoulder 95%, Monsoon 85%).
- Rates: the Rate Calendar (RSS-08) is the base. RSS-02, RS-19, RS-14 and the RS-05 contract panels were recalculated; each company kept its discount. Meal plans now differ by the meal values of RSS-05 (EP −₹799, MAP +₹1,399, AP +₹2,598 per guest), and RSS-07 says so. Existing bookings keep the prices already on them.
- Airport transfer: FDS-26 base car ₹1,940, the same as RSS-17 and FDS-08.

**Every setup table against every dropdown** (`tools/flow-allmasters.py`): Pool Café in outlet lists, all ID types, all technicians, all sections, all machines, all venues, disposal methods, leave types, advance types, letter templates, TDS sections, measuring units, HKS-09 VIP1-3 renamed VIP-A-C, one role name Accounts Executive.

**Text lines turned into real controls:** Vendor GSTIN on FN-05, Bank and IFSC on FN-06, MSME on FN-09, Quote no. on RS-03, Group wash on RV-10, Critical flag on MT-07, modifiers on KT-02 tickets, holiday tables on HR-05, HR-06, HR-11.

**Locked:** Extra bed on RSS-07, Overbooking on RVS-06; banner on the Kochi record of AD-02.

## 9. Status by module
| Setup → module | Field checks | Open |
|---|---|---|
| Reservation Setup → Reservation | 659 | 0 |
| Front Desk Setup → Front Desk | 228 | 0 |
| Housekeeping Setup → Housekeeping | 106 | 0 |
| Laundry | 51 | 0 |
| Minibar | 37 | 0 |
| Linen & Amenities | 41 | 0 |
| Lost & Found | 36 | 0 |
| Engineering | 61 | 0 |
| Restaurant POS | 81 | 0 |
| Kitchen Display | 14 | 0 |
| Banquets | 68 | 0 |
| Purchase | 46 | 0 |
| Stores | 60 | 0 |
| Cost Control | 23 | 0 |
| Finance | 38 | 0 |
| General Ledger | 34 | 0 |
| Tax | 36 | 0 |
| HR & Payroll | 66 | 0 |
| Revenue | 33 | 0 |
| Dashboards & Approvals | 20 | 0 |
| Analytics | 18 | 0 |
| MIS & Budgeting | 20 | 0 |
| Owner | 20 | 0 |
| Property Admin | 22 | 0 |
| User & Access | 25 | 0 |
| Integrations | 20 | 0 |
| System & Audit | 14 | 0 |

## Appendix: reverse list as found
```
an-02-report-viewer | Layout | Grouped by week
an-02-report-viewer | Saved view | My occupancy view / GM weekly view (shared)
an-10-ad-hoc-analysis | Values * | Average stay
an-10-ad-hoc-analysis | Filter | Channel = OTA / Stay in the next 90 days
an-10-ad-hoc-analysis | Chart | Pie
bq-02-enquiries | Event type * | Get-together
bq-02-enquiries | Source * | Repeat client / Referral
bq-02-enquiries | Package or menu * | À la carte menu
bq-03-venue-diary | Reason * | Internal event / Hold for VIP
bq-05-event-booking | Event type * | Get-together
bq-05-event-booking | Reason * | Client cancelled / Date changed (moved) / Hotel cancelled
bq-07-event-day-sheet | Event today Infosys – leadersh | Kurian family get-together (Meen
bq-08-banquet-billing | Line * | Cordless microphones – 4 / Conference full day package
bq-08-banquet-billing | Reason * | Charged in error / Service not provided
cc-02-recipe-cards | Type | Sub-recipe / Banquet dish
cc-02-recipe-cards | Type * | Sub-recipe / Banquet dish
cc-07-wastage-staff-meals-and- | Type | Spoilage
cc-07-wastage-staff-meals-and- | Reason * | Dropped during service / Order mistake / Returned by guest / Past use-by date / Banquet cancelled at short notic
da-03-approvals-inbox | Module / type | Rate / discount / Refund / allowance / write-off / OOO / overbooking
mt-02-work-queue | Location type | Plant room
mt-03-work-order-detail | Hold reason | Only when putting on hold / Guest in room / DND
mt-03-work-order-detail | Root cause | Wear and tear / Misuse
mt-03-work-order-detail | Contractor * | Contractors and AMC vendors (MTS / Mani K – painting contractor (on
mt-03-work-order-detail | Verified by * | Requester
mt-07-asset-register | Condition | Fair / Poor
mt-07-asset-register | Location | Plant room / Roof
mt-09-utility-meter-readings | Meter type | Gas
mt-11-statutory-compliance-reg | Authority | Fire department / Lift inspector
mt-12-engineering-shift-log | Category * | Power cut / DG run
mt-14-technician-my-jobs | Root cause | Wear and tear / Misuse
mt-r05-asset-history-and-cost | Asset category | Generators / Pumps
mt-r06-utilities-consumption | Meter type | Gas
mt-r09-compliance-status | Authority | Fire department / Lift inspector
fd-02-arrivals | Agent / corporate | Kerala Trails Travel Co / Periyar Infotech Solutions / Self booking / Southern Skies Travel / Spice Coast Journeys
fd-02-arrivals | Special instructions | With any instruction
fd-03-check-in | Relationship | Spouse / Colleague
fd-04-walk-in-check-in | Rate plan * | Walk-in BAR (BAR-CP)
fd-07-in-house-guests | Relationship | Spouse / Colleague
fd-08-guest-folio | First payee * | Company / agent of the booking
fd-08-guest-folio | Second payee | Company / agent of the booking
fd-08-guest-folio | Refund mode * | Original mode
fd-08-guest-folio | Frequency * | Selected dates
fd-11-requests-complaints | Person | Duty supervisor
fd-13-paid-outs | Counter | Night desk
fd-14-departures | Stay status In house and not c | In house and not checked in / In house only
fd-14-departures | Agent / corporate | Heritage Routes Travel / Kerala Trails Travel Co / Periyar Infotech Solutions / Periyar Tours & Travels / Self booking / Southern Skies Travel / Spice Coast Journeys / TechPark Kochi Systems
fd-14-departures | Balance | Balance to collect / Settled or billed
fd-15-check-out-settlement | Template * | Invoice with folio detail / Thank-you with invoice
fd-16-invoices-credit-notes | Cancel reason * | Data entry mistake / Order cancelled
fd-16-invoices-credit-notes | Template * | Invoice with folio detail / Thank-you with invoice
fd-16-invoices-credit-notes | Dates apply to Invoice date Ch | Check-out date
fd-16-invoices-credit-notes | Company / agent | Cochin Marine Services Ltd (CMS) / Malabar Spice Exports Pvt Ltd (M / Periyar Infotech Solutions (PIS) / Kerala Holidays & Tours / Backwater Trails DMC
fd-18-cashier-shift | Counter | Night desk
fd-20-form-c-form-iii-register | Nationality | Italian / Swedish / Canadian
fd-22-front-desk-reports | VIP | VIP only
fd-22-front-desk-reports | Group | Groups only
fd-22-front-desk-reports | Company | Malabar Spice Exports Pvt Ltd / Cochin Marine Services Ltd / Periyar Infotech Solutions / Kerala Heritage Foods Ltd / Ernakulam Pharma Distributors
fd-23-lost-found | Retention | Ends within 7 days / Past retention (0)
fd-28-traces | Repeat | Daily during stay
fd-31-loyalty-desk | Search by Member no. Mobile Em | Member no.
fd-36-front-desk-cash-book | Counter | Night desk
fd-38-guest-communication | Recipients * | Selected arrivals (16 guests)
fd-38-guest-communication | Template * | Wi-Fi details
ac-02-automatic-postings | Source | Outlets day close / Banquets day close
ac-05-ledger-adjustments | Adjustment type * | Prepayment amortisation / Reclassification / Inter-department charge
ac-05-ledger-adjustments | Schedule | Quarterly on the 1st
hk-01-housekeeping-dashboard | Section My sections (all 7) S1 | My sections (all 7)
hk-02-room-status-board | Section My sections (all 7) S1 | My sections (all 7)
hk-02-room-status-board | Occupancy | Departed
hk-02-room-status-board | Service flags | Make-up room / Turndown required / Rush
hk-02-room-status-board | Reason | Power / water failure / Failed spot check / Guest used the room again / Wrong status entered / Front desk request / Attendant absent / Workload balance
hk-02-room-status-board | Reason * | Power / water failure / Failed spot check / Guest used the room again / Wrong status entered / Front desk request
hk-05-task-sheets | Section My sections (all 7) S1 | My sections (all 7)
hk-06-task-sheet-detail | Reason * | Guest refused service / Room taken out of order / Moved to evening shift / Attendant overloaded
hk-07-duty-roster | Reason * | Did not report / Emergency leave / Sent home
hk-07-duty-roster | Agency * | Cochin Hospitality Staffing / Cross-trained – Laundry / Cross-trained – F&B
hk-08-inspection-queue | Section My sections (all 7) S1 | My sections (all 7)
hk-08-inspection-queue | Reason * | Trusted senior attendant / Spot check already done today
hk-09-room-inspection | Category * | TV / IT
hk-09-room-inspection | Problem * | Light not working / Tap dripping / Drawer broken / Wi-Fi weak / Chair broken / Bed squeaks / Wall stain / Tile cracked
hk-10-room-discrepancies | Type | Person count
hk-10-room-discrepancies | State Open Resolved | Resolved
hk-10-room-discrepancies | Action taken * | FO status corrected / HK status corrected / Charge posted for extra person / Security informed / Reported to manager
hk-11-out-of-order-out-of-serv | State Scheduled + Active Sched | Scheduled + Active
hk-11-out-of-order-out-of-serv | Work order | Create a work order (HK-P08)
hk-11-out-of-order-out-of-serv | Reason * | Work postponed / Work done without closing the ro / Entered by mistake
hk-12-guest-service-status | Flag | Make-up room / Double lock
hk-12-guest-service-status | Section My sections (all 7) S1 | My sections (all 7)
hk-12-guest-service-status | Source * | Guest call / Door sign
hk-12-guest-service-status | Reason * | Guest removed the sign / Guest asked for service / Guest checked out / Set by mistake
hk-12-guest-service-status | Checked by * | Duty manager Rahul Vijay + secur / Duty manager Rahul Vijay / Front office manager Meera Prem 
hk-13-turndown-service | Section | Section B / Section C / Section D
hk-13-turndown-service | Reason | Workload balance
hk-15-public-area-cleaning | Reassign to | Keep the same attendant
hk-16-deep-cleaning-and-projec | Job | Minibar clean
hk-20-attendant-productivity | Section | Section B / Section C / Section D
hk-20-attendant-productivity | Shift | Afternoon
hk-22-key-control | Key type | Section key
hk-23-vip-and-special-preparat | VIP level | VVIP
hk-r02-attendant-productivity | Section | Section B / Section C / Section D
hk-r02-attendant-productivity | Shift | Afternoon
hk-r04-discrepancy-history | Type | Occupied vs vacant / Skip / sleep
hk-r06-cleaning-time-analysis | Section | Section B / Section C / Section D
hr-03-employee-profile | Marital status * | Divorced / Widowed
hr-03-employee-profile | Blood group * | AB+
hr-03-employee-profile | New structure * | G8 General manager / G7 Head of department
hr-06-attendance | Reason * | Forgot punch / Device failure
hr-07-leave | Leave type | Earned leave
hr-11-employee-self-service | Request * | Attendance regularisation / Profile change (address, bank, m
kt-02-station-display | Until | End of meal period / End of day
kt-05-item-availability | Until | End of meal period / End of day
kt-r02-re-fires-and-cancellati | What | Re-fire
la-03-guest-laundry-order | Source * | Guest call / Laundry counter / Bag at door
la-03-guest-laundry-order | Informed by / how * | Note in bag
la-04-production-board | Reason * | Stain remaining / Wrinkled / Colour run
la-05-delivery-and-billing | Reason * | Guest left before delivery – no  / Amount too small to chase
la-07-washing-batches | Machine | Washer 1 / Washer 2 / Dryer 1
la-09-uniform-exchange | Uniform item, new line | Add a uniform item…
la-10-machines-and-run-log | Machine | Washer 1 / Washer 2 / Dryer 1
la-10-machines-and-run-log | Operator | Operator 1 / Operator 2
la-10-machines-and-run-log | Problem * | Will not start / Door / lock fault / Leaking water / Noise or vibration / Error code on the panel
la-r07-machine-utilisation | Machine | Washer 1 / Washer 2 / Dryer 1
ln-05-linen-discard | Reason | Torn
ln-r02-linen-loss-and-discard | Reason | Torn
lf-02-found-items-register | Area | Airport car
lf-02-found-items-register | Category * | Perishable food / drink
lf-02-found-items-register | Found by * | Latha K
lf-02-found-items-register | Witness (cash / jewellery) | Latha K
lf-03-item-detail | Reason * | To front desk for collection (48 / Back to store / To safe
lf-03-item-detail | Template | Courier options &amp; payment li
lf-03-item-detail | Outcome (call) | Wrong number / Will collect / Wants courier
lf-08-valuables-safe-log | Purpose | Release item
lf-08-valuables-safe-log | Purpose * | Release item
mb-02-room-minibar-status | Reason * | Credit / no deposit / Minor guests / Religious / dietary
mb-03-posting-queue | Reason * | Item expired / damaged
mb-03-posting-queue | Write-off reason (only for Wri | Below recovery limit / Guest unreachable
mb-05-minibar-store-and-cart-s | Location | Cart A / Cart B
mb-05-minibar-store-and-cart-s | Location * | Cart A / Cart B
mb-05-minibar-store-and-cart-s | Reason | Breakage / Spoilt / Theft suspected
mb-06-expiry-tracking | Location | Cart A / Cart B
mb-r04-stock-and-variance | Location | Cart A / Cart B
ms-02-budget-versions | Start from * | Template and last year's latest  / Copy of last year's budget / Copy of the last version
pr-02-purchase-requisitions | Type | Non-stock / direct
pr-07-purchase-order | Deliver to * | Liquor store (bonded)
pr-r06-approval-turnaround | Document PRs and POs PRs only  | PRs only / POs only
fn-03-account-ledger | Reason * | Service not used / Billing error / Settlement of dispute
fn-05-bill-passing | Reason * | Rate difference / Quality claim
fn-07-bank-reconciliation | Bank account | Operating account
fn-r04-creditor-ageing | Vendors | MSME only
rs-02-enquiry-entry | Hold rooms while the guest dec | Hold 24 hours (auto release) / Hold 48 hours (auto release) / Hold 72 hours (auto release)
rs-03-enquiry-list | Follow-up | Due today
rs-05-new-reservation | Guarantee | Company guarantee / Travel agent guarantee
rs-05-new-reservation | Company / travel agent | MSE · Malabar Spice Exports Pvt  / CMS · Cochin Marine Services Ltd / PIS · Periyar Infotech Solutions / WLIL · Willingdon Logistics LLP / BAAC · Backwater Analytics Pvt L / KHF · Kerala Heritage Foods Ltd / EPD · Ernakulam Pharma Distribut / SRHC · Spice Route Hospitality C / TKS · TechPark Kochi Systems
rs-05-new-reservation | Group block | Backwater Analytics annual confe / Cochin Marine Services – surveyo
rs-05-new-reservation | Progress | Acknowledged by the department / Could not be done
rs-05-new-reservation | How the guest agreed | Signed form / Online / app
rs-05-new-reservation | Group type Wedding / family Co | Tour group / Sports / event team
rs-05-new-reservation | Rates for the group Enter the  | Enter the rate for each room typ / Use the company rate grid / Use BAR
rs-05-new-reservation | Reason for over-booking Likely | Likely cancellations / no-shows  / Repeat or VIP guest / Corporate or group commitment
rs-06-reservation-search-list | Saved view | Unpaid arrivals this week / VIP arrivals
rs-06-reservation-search-list | Balance | Advance pending / Fully paid / Balance due
rs-06-reservation-search-list | Guarantee due | Due today / Due in 3 days
rs-06-reservation-search-list | Payment state | Part paid / Paid in full / Refund pending / Needs reconciliation
rs-06-reservation-search-list | Auto release | Releases today / Releases in 24 hours
rs-06-reservation-search-list | What to export | Bookings made (created) in these / Tentative and waitlist
rs-06-reservation-search-list | Dates apply to Arrival date De | Stay date (any night in the rang / Cancellation date
rs-06-reservation-search-list | Agent / corporate | Cochin Marine Services Ltd (CMS) / Malabar Spice Exports Pvt Ltd (M / Periyar Infotech Solutions (PIS) / Kerala Holidays & Tours / Backwater Trails DMC
rs-08-modify-reservation | Reason for change | Guest asked to change / Hotel initiated (maintenance / o
rs-08-modify-reservation | Reason | Guest asked to stay longer / Change of travel plans / Flight cancelled or delayed / Medical or personal reason / Hotel initiated
rs-08-modify-reservation | Extra nights billed to | Same as the booking
rs-09-room-assignment | Agent / corporate | Kerala Trails Travel Co / Periyar Infotech Solutions / Self booking / Southern Skies Travel / Spice Coast Journeys
rs-10-payments-and-deposits | Allocate to | Group master bill / Another booking of this guest
rs-10-payments-and-deposits | Guarantee evidence | Company undertaking letter
rs-10-payments-and-deposits | Refund to | Original payment
rs-10-payments-and-deposits | Reason * | Entered by mistake / Wrong amount
rs-12-cancellation | Cancellation reason * | Travel changes
rs-13-no-show-and-reinstate | Remaining nights | Apply the policy (charge, releas / Keep all remaining nights / Release all remaining nights
rs-13-no-show-and-reinstate | Price to use | Original rate
rs-15-rooming-list | Import mode | Add new members only / Update matching members / Replace unpicked rows
rs-16-waitlist | When a room frees up | Tell staff only / Offer the guest and hold the roo
rs-16-waitlist | Reason * | Guest no longer needs it / Booked with us
rs-18-guest-profile | Consent source | Booking form
rs-18-guest-profile | Keep this profile | Until the guest asks us to remov / Until a date I choose
rs-18-guest-profile | Reason * | Property damage
rs-19-company-travel-agent-acc | When the credit limit is reach | Ask a manager before saving / Block new bookings
rs-19-company-travel-agent-acc | Collect payment | Advance for the first night
rs-19-company-travel-agent-acc | Rate is | Percent off BAR-CP
rs-19-company-travel-agent-acc |  | Malabar Spice Exports Pvt Ltd / Cochin Marine Services Ltd / Periyar Infotech Solutions / Backwater Analytics Pvt Ltd / Kerala Heritage Foods Ltd / Ernakulam Pharma Distributors / Arabian Sea Shipping Agency / Spice Route Hospitality Consulta / TechPark Kochi Systems
rs-19-company-travel-agent-acc | Seasons in the file | Winter only / Summer only / High peak only
rs-19-company-travel-agent-acc | When a rate already exists Rep | Replace it / Keep the existing rate / Ask me for each season
rs-20-approvals | Request | Cancellation fee waiver
rs-21-reservation-reports | Agent / corporate | Malabar Spice Exports Pvt Ltd / Cochin Marine Services Ltd / Periyar Infotech Solutions / Backwater Analytics Pvt Ltd / Kerala Heritage Foods Ltd / Ernakulam Pharma Distributors / Arabian Sea Shipping Agency / Spice Route Hospitality Consulta / TechPark Kochi Systems
rs-21-reservation-reports | Repeat | Every Monday / First day of month
rs-21-reservation-reports | Market segment | Group / conference
rs-21-reservation-reports | Agent name | Cochin Marine Services Ltd / Malabar Spice Exports Pvt Ltd / Kerala Holidays & Tours / Backwater Trails DMC / Cochin Port Authority / Travel Corporation (India) Ltd – / Concept Hospitality Pvt Ltd / Expedia Online Travel Services I
rs-21-reservation-reports | Rate group | RSO Delhi NCR / ONLINE PORTALS – OTA
rs-21-reservation-reports | Sales person | Suraj Narayan
rs-21-reservation-reports | State | Arrivals only / In house only
rs-24-service-view | Service Breakfast, lunch and d | Breakfast only / Lunch only / Dinner only
rs-24-service-view | Reason Guest will eat out Earl | Guest will eat out / Booked by mistake
rs-25-room-allocation | Agent / corporate | Cochin Marine Services Ltd / Malabar Spice Exports Pvt Ltd / Self booking
rs-25-room-allocation | Reason Guest request Preferenc | Keep a group together
rs-25-room-allocation | Reason Guest asked for another | Guest asked for another room / Re-planning allocations
rs-25-room-allocation | Allocate in this order VIP and | VIP and Aviv Club tier first / Earliest ETA first / Longest stay first
rs-26-expected-arrivals | Agent / corporate | Cochin Marine Services Ltd / Kerala Holidays & Tours / Malabar Spice Exports Pvt Ltd / Self booking
rs-27-pick-up-performance | Pick-up since Yesterday (last  | A saved snapshot…
rs-27-pick-up-performance | Compare with Same dates last y | Same dates last year / Saved snapshot
rs-27-pick-up-performance | Source / channel | Phone, e-mail and walk-in
rs-27-pick-up-performance | Agent / corporate | Cochin Marine Services Ltd / Malabar Spice Exports Pvt Ltd / Kerala Holidays & Tours / Backwater Trails DMC / Indus Corporate Travel / Cochin Port Authority / Muziris Biennale Foundation
rs-27-pick-up-performance | Segment | Group / conference
rs-27-pick-up-performance | Keep for 90 days 1 year Until  | Until I delete it
rt-02-table-layout | Steward * | Vipin R / Anju M
rt-03-order-entry | Reason * | Wrong order / Kitchen delay / Quality complaint / Out of stock
rt-03-order-entry | Reason / authorised by * | Discount reasons (RTS-08) / Corporate agreement – Kiran Prem
rt-05-bill-and-settlement | Reason * | Wrong mode / Wrong room / Guest dispute / Discount missed / Guest left before eating / Duplicate check / Wrong outlet / Test bill
rt-05-bill-and-settlement | Company account | City ledger accounts allowed for
rt-09-open-checks | Steward | Steward 1 / Steward 2 / Steward 3
rt-r02-item-sales-menu-enginee | Class | Plough horse / Puzzle / Dog
rv-02-business-on-the-books | Dimension Room type Segment Ch | Group vs transient
rv-02-business-on-the-books | Include Tentative and group bl | Tentative and group blocks / Definite only
rv-04-forecast | Version Current (v36) v35 v34 | v35 / v34
st-05-transfers-and-returns | Type | Return from department
st-09-document-detail-view | Type | Dept return / Vendor return / Cash purchase
st-r07-stores-cash-book-report | Stock | Into stock / Expense only
tx-03-gst-inward-register | ITC | Ineligible / Nil / not GST
tx-03-gst-inward-register | ITC flag * | Ineligible
```

## 10. Click round (2026-11-05, requested after "Add contact" did nothing)
The first pass in section 5 only looked at buttons outside a form, so a `type="button"` inside a page form stayed dead (RSS-02). This round checks every in-page control in a real browser: `node tools/click-audit.mjs http://127.0.0.1:5501 6 out.json`, then `node tools/click-recheck.mjs out.json`; static side `python tools/dead-click-scan.py --list generic`. Fix scripts: `docs/flow-audit/scripts/fix_add_forms.py`, `fix_add_forms2.py`, `fix_add_forms3.py`. Backup: `../live screens_ARCHIVE/before-click-fix-2026-11-05.tar.gz`.

**Final audit:** 1,709 pages, 0 failed to load; 13,162 distinct in-page links tried per page: 12,745 opened something, 319 jump within the page, 98 showed no change in the first test. The stricter test cleared 85; the other 13 were looked at: 11 are the state already showing ("All" filters, first item selected, back to the list), 1 sits on a card hidden until a new contract is created (PR-08), 1 was a real dead tile (STS-05, fixed after that run).

| What | Where | Now |
|---|---|---|
| Add facility, Add contact, Add registration, Add system did nothing | RSS-02 | Pop-up form with the register's columns |
| Save changes reloaded the page, back on the first tab, with no message | RSS-02 (2) | Done message, tab stays open |
| Add note (123 links) opened only Done | RS-18 | Pop-up form |
| Add another room (17) | RS-05 | Pop-up form |
| Record payment | RS-10 | Pop-up form |
| Upload rates (3) | RS-14 | Pop-up form with a file field |
| Add a row (3) | RS-15 | Pop-up form |
| Copy from another season (120) | RS-19 | Pop-up form |
| Swap rooms | RS-25 | Pop-up form |
| Upload a rate sheet | RSS-02 | Pop-up form with a file field |
| Add a rule (5 policies) | RSS-12 | Pop-up form that returns to its policy |
| New account type | RSS-15 | Pop-up form |
| New guest class, Edit Accessible room | RSS-18 | Pop-up forms |
| Four identical Mark as lost header buttons, dead | BQ-02 | Removed; each row has a working Mark lost |
| QR label link with no label (AS-ENG-024) | MT-08 / MT-O02 | Label added from the asset's details |
| KOT link to a KOT that does not exist (check 4610) | RT-03 | Opens the KOT page |
| Link to a report anchor that does not exist | RS-04 chart | Opens RS-21 |
| No level yet tile pointed at an empty marker | STS-05 | Opens the Item Master |

**Second pass, same day (user: "do what and all needed"):** fix scripts `fix_saves.py` and `fix_round5_clicks.py`. Backup: `../live screens_ARCHIVE/before-click-round2-2026-11-05.tar.gz`.
| What | Where | Now |
|---|---|---|
| Forms that only reloaded their own page, no message, back on the first tab (2,166 buttons) | RS, RSS and other modules | Link to the Done message; the tab and typed values stay |
| Apply / Run / Show on filter and report panels (422 buttons) | Every module | Link to a new message `flow-filter` |
| Print, PDF, Excel, Export, Download said "Done" (298 links) | RS, RSS, FD, FDS | Link to a new message `flow-file` |
| Preview changes (2) ended on Done | RSS-08 | Opens the real preview RSS-P08 |
| Request deletion or anonymising (123) | RS-18 | Pop-up form |
| No level yet tile | STS-05 | Lists the 29 active items, computed from STS-01 against the level table |
| 112 duplicate ids (7 ids in 17 booking copies) | RS-05 | Numbered, each with its own label |
| 52 links to pop-up codes with no single target | `dev-tools/site-map` | First copy of the pop-up, or the screen |
| New pop-up options | RSS-02, RS-10, RS-18, RS-25 | Roles from RSS-24, payment modes from RSS-23, departments from RSS-19, RS-25's own reasons |

**Correction:** an earlier version of this section said STS-05's figures were wrong ("about 10"). That count was wrong: it included the item picker's list. STS-05's 123 items, 89 with a level, 34 without, 29 of them active, all match STS-01.

**Final audit after the second pass:** 1,709 pages, 0 failed to load; 13,618 in-page links tried: 13,202 opened something, 319 jump within the page, 97 showed no change in the first test. The stricter test cleared 85. The other 12 are the state already showing ("All" filters, first item selected, back to the list), plus one link on a card hidden until a new contract is created (PR-08). Link check: 0 broken in 1,725 pages. Flow check: 1,616 checks, 0 dead ends. `tools/flow-masters.py` still reports 305 dropdown groups that differ from their master; none is from the new forms.

**What is still true, because there is no JavaScript or backend:**
- Saving ends on a message: no row is added to any table.
- Filters and report runs end on a message: the rows do not change.
- Print, Export and Download end on a message: no file is produced.
- The other actions on the Done message (Send, Confirm, Reinstate, Run connection test and the like) were judged by label (60 distinct labels) as confirming something already on screen; a sample was opened, not every one.
- Forms that go to a page's own `#saved` / `#…` message were not changed; they reload and show their message, so an open tab on that page may reset.
- Options on the RSS-02 forms that are not roles (facility category, registration type, system state) belong to RSS-02 itself, which owns those registers.

## 11. Reservation Setup <-> Reservation re-audit (2026-11-19, requested again after the 11-11 to 11-16 change rounds)
Scope: RSS-01…26 and RS-01…28 only. Backup: `../live screens_ARCHIVE/before-rs-rss-audit-2026-11-19.tar.gz`. Fix scripts: `docs/flow-audit/scripts/fix_rs_rss_round6_names.py`, `…_show.py`, `…_setup.py` (idempotent). New checks: `python tools/rs-rss-options.py` (every RS dropdown choice must exist in RSS, writes `rs-rss-options.md`) and `docs/flow-audit/rules-rs2.txt` (45 strict field → screen rules; `python tools/flow-verify.py rs2 rss --fails`).

**Option on a Reservation screen, no place in Setup (fixed)**
| Option list | Where | Now |
|---|---|---|
| Guest alert (Blacklisted, Credit risk, Prefers quiet room, Allergy noted) | RS-05, RS-14 | New tab **Guest alerts** in RSS-18 with Add / Edit pop-ups |
| Group types (three different lists) | RS-02, RS-05, RS-14 | One list, held in RSS-14 |
| Booking channel groups, Bill to, Payment collected by | RS-05, RS-06, RS-14 | Lists in RSS-15, same wording everywhere |
| Guarantee method, group status / rate source / tax treatment / arrival pattern / welcome / rooming list, waitlist priority and offer, contact method, enquiry type, refund to, data-request type, profile retention, ID-document viewers, policy acceptance, consent source | RS-02, 05, 10, 13, 14, 16, 18 | Lists in RSS-14 / RSS-20 |
| "Lists used on other screens" cards were read-only text | RSS-14, 15, 20 | Every list has an **Edit** pop-up (one value per line); the card has **Add a list** |
| Guest languages (Tamil, Arabic, German, French) | RS-02, RS-18 | RSS-02 Additional languages |
| Hold an offered waitlist room (2 / 6 / 12 / 24 h) | RS-16 | New field in RSS-11 |
| Payment-link validity (6 h / 24 h / 3 days) | RS-10 | New field on the Payment link mode, RSS-23 |

**Name differed from the master (fixed on the Reservation side)**: payment modes (Card, Bank transfer), meal plans, cancellation policies, guarantee types (+OTA prepaid), release-after (+7 days), rate plan labels (now the RSS-07 names), special-request departments (+Engineering), special-request names, guest classes (+Platinum), approval request types (RS-20, now RSS-25 actions), group source, RS-06 source list, document types (now FDS-06), over-booking reasons, "Hotel initiated", RS-14 price-entry wording, escalation names in RS-28 (Meera Prem, Vikram Nathan), "BAR · EP" → BAR-EP, CORP-CP / CORP-MAP → CORP, agent names that were in no account list (RS-06, 21, 26, 27), no-show reason, guest class values in RS-21 / RS-26.

**Setup value with no place on the Reservation screens (fixed)**: hold warning (12 h) and hold extension (RS-07 pop-up, RS-05 hint), extension discount and no-block rule (RS-08), allocation rules (RS-09), tax rounding / rate date (RS-07), partner-reference rule (RS-05), payment reference rule and all ten payment modes (RS-10), room-type description / size / beds / amenities / base occupancy / minimum guests (RS-05), extra adult charge, rate-plan audience / booking window / minimum stay, extra beds per room (RS-05).

**Data that contradicted a rule (fixed)**: RS-04 showed a suite over-sold (RSS-11: suites never); the hotel cap of 3 was exceeded (4). Premium Suite usable capacity 4 vs maximum 5 (RSS-03, now 5).

**Still open / outside this scope**: RSS-18 preferences on FD-03 and RSS-20 discount / rate-change reasons on FD-07 (Front Desk screens); "Meera Pillai" also appears on FD-27 and FD-39. Decorated option text (package labels, GST place of supply with code, "(now)", "USD – ₹88.00") is derived from Setup, not a separate list. Saving still ends on the Done message (no JavaScript / backend).
