# BQ build tracker – Banquets & Events (HTML + CSS only)

> Brief: `docs/BQ_BUILD_INSTRUCTIONS.md` · Spec: `docs/spec-text/bq_*.txt` · Demo: `docs/BQ_DEMO_DATA.md` · settings `docs/BQS_DEMO_DATA.md`.

**Last updated:** 2026-11-02

## Tracker

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| BQ-01 | Banquet Dashboard | Main screen | banquets-and-events/bq-01-banquet-dashboard/ | Done | 2026-11-02 checked in Chrome at 1280 px and in the device audit at 390 / 768 / 1024 px: greeting, 6 figures, today / this week with BEO acknowledgements, pipeline by month, options expiring, payments due / overdue, guarantees due, venue occupancy; New enquiry → BQ-P01, Diary → BQ-03, events → BQ-05. |
| BQ-02 | Enquiries | Main screen | banquets-and-events/bq-02-enquiries/ | Done | 2026-11-02 checked in Chrome at 1280 px and in the device audit at 390 / 768 / 1024 px: 10 enquiries in 4 statuses with views, follow-up due today flag; Proposal → BQ-P02, Convert → BQ-05 new event, Mark lost → reason modal → row Lost. |
| BQ-P01 | Enquiry Entry | Pop-up | banquets-and-events/bq-02-enquiries/#bq-p01 | Done | 2026-11-02 checked in Chrome at 1280 px and in the device audit at 390 / 768 / 1024 px: client type, client lookup (RS-19 accounts), contact, event type, dates, pax, budget, venue, set-up, rooms toggle → rooms count (:has), source, follow-up +2 days, owner; Save → ENQ-2026-0222 row + toast; Check availability → BQ-03. |
| BQ-P02 | Proposal | Pop-up | banquets-and-events/bq-02-enquiries/#pp-0 | Done | 2026-11-02 checked in Chrome at 1280 px and in the device audit at 390 / 768 / 1024 px: per enquiry (#pp-N), venue / session, set-up, package, pax, per-plate and rental (waived) automatic, extras, GST, total, validity +7, template, send by; Save and send → BQ-O01 #sent. |
| BQ-03 | Venue Diary | Main screen | banquets-and-events/bq-03-venue-diary/ | Done | 2026-11-02 checked in Chrome at 1280 px and in the device audit at 390 / 768 / 1024 px: 5 venues × 7 days × 4 sessions, 4 week tabs, merged cells coloured by status (tentative, 1st / 2nd option, definite, set-up, maintenance, part of combined hall), free cells → new event with venue / date / session; Block venue → BQ-P03. |
| BQ-P03 | Venue Block | Pop-up | banquets-and-events/bq-03-venue-diary/#bq-p03 | Done | 2026-11-02 checked in Chrome at 1280 px and in the device audit at 390 / 768 / 1024 px: venue, from / to, reason, note; Save → #blocked toast. |
| BQ-04 | Event Bookings | Main screen | banquets-and-events/bq-04-event-bookings/ | Done | 2026-11-02 checked in Chrome at 1280 px and in the device audit at 390 / 768 / 1024 px: 15 events with dates, venues, pax, value, advance %, status in every lifecycle state; views by status group; New → BQ-05 new event. |
| BQ-05 | Event Booking | Main screen | banquets-and-events/bq-05-event-booking/ | Done | 2026-11-02 checked in Chrome at 1280 px and in the device audit at 390 / 768 / 1024 px: EVT-2026-0141 Varma–Nair wedding header (name, type, client, contacts grid, status, option, owner) + Save / Make definite / Record advance / Create BEO / Room block / Send contract / Cancel event; new.html (Tentative, EVT-2026-0158); evt-NNNN.html for the other 14 events (Make definite blocked without contract and advance). |
| BQ-05-1 | Functions tab | Sub-screen | banquets-and-events/bq-05-event-booking/ | Done | 2026-11-02 checked in Chrome at 1280 px and in the device audit at 390 / 768 / 1024 px: 3 functions with date / time, venue, set-up, expected / guaranteed / set (+5 %); Add function → Haldi row. |
| BQ-05-2 | Menus & extras tab | Sub-screen | banquets-and-events/bq-05-event-booking/menus.html | Done | 2026-11-02 checked in Chrome at 1280 px and in the device audit at 390 / 768 / 1024 px: package per function, reception menu selections within Non-veg Platinum rules, beverages, extras grid; Add extra. |
| BQ-05-3 | Charges & payments tab | Sub-screen | banquets-and-events/bq-05-event-booking/charges.html | Done | 2026-11-02 checked in Chrome at 1280 px and in the device audit at 390 / 768 / 1024 px: food, rental (muhurtham, waived), extras, 5 % discount with GM approval, GST, contracted value ₹18,87,085.50, schedule 25 / 50 / 25 with receipt. |
| BQ-05-4 | Rooms tab | Sub-screen | banquets-and-events/bq-05-event-booking/rooms.html | Done | 2026-11-02 checked in Chrome at 1280 px and in the device audit at 390 / 768 / 1024 px: GRP-0001 block 22 – 25-11-2026, 22 rooms / night, 27 of 66 picked up, links RS-14 / RS-15. |
| BQ-05-5 | Contract & documents tab | Sub-screen | banquets-and-events/bq-05-event-booking/contract.html | Done | 2026-11-02 checked in Chrome at 1280 px and in the device audit at 390 / 768 / 1024 px: terms from BQS-05, Send contract → BQ-O02, documents list, upload → #doc-up. |
| BQ-05-6 | Changes log tab | Sub-screen | banquets-and-events/bq-05-event-booking/changes.html | Done | 2026-11-02 checked in Chrome at 1280 px and in the device audit at 390 / 768 / 1024 px: 4 changes after Definite with old / new values. |
| BQ-P04 | Advance Receipt | Pop-up | banquets-and-events/bq-05-event-booking/#bq-p04 | Done | 2026-11-02 checked in Chrome at 1280 px and in the device audit at 390 / 768 / 1024 px: amount ₹9,43,543.00, mode, reference, receipt RC-26-27-00125, GST on advance; Save → toast with FD-35 link. |
| BQ-P05 | Cancellation | Pop-up | banquets-and-events/bq-05-event-booking/#bq-p05 | Done | 2026-11-02 checked in Chrome at 1280 px and in the device audit at 390 / 768 / 1024 px: reason, 50 % slab charge ₹9,43,542.75, waive (approval), refund nil; Cancel event → status Cancelled + toast. |
| BQ-06 | Banquet Event Orders | Main screen | banquets-and-events/bq-06-banquet-event-orders/ | Done | 2026-11-02 checked in Chrome at 1280 px and in the device audit at 390 / 768 / 1024 px: 6 BEOs (5 issued, 1 draft) with pax and acknowledgements; detail BEO-2026-0418 (default), 0419 (Acknowledge after-states), draft (Issue → KT-06); Revise → BQ-O04; Print → BQ-O03; #new-0141 after-state. |
| BQ-07 | Event-day Sheet | Main screen | banquets-and-events/bq-07-event-day-sheet/ | Done | 2026-11-02 checked in Chrome at 1280 px and in the device audit at 390 / 768 / 1024 px: mobile-first: function radios, set-up checklist (required), actual pax 124, extras with client approval, incidents, client sign-off; Close function → BQ-08 #closed. |
| BQ-08 | Banquet Billing | Main screen | banquets-and-events/bq-08-banquet-billing/ | Done | 2026-11-02 checked in Chrome at 1280 px and in the device audit at 390 / 768 / 1024 px: Infosys lines (124 billed), IGST 18 %, advances adjusted, balance ₹1,07,793.00; bill to, GSTIN, place of supply; Generate invoice → BQ-O05, Settle / Credit note pop-ups, Transfer → FD-17, e-invoice → FD-X22. |
| BQ-09 | Banquet Reports | Main screen | banquets-and-events/bq-09-banquet-reports/ | Done | 2026-11-02 checked in Chrome at 1280 px and in the device audit at 390 / 768 / 1024 px: library of BQ-R01 … R08 with Run. |
| BQ-X01 | Venue conflict checker | Background process | BQ-03 / BQ-05 System notes, Save toasts | Done | 2026-11-02 checked in Chrome at 1280 px and in the device audit at 390 / 768 / 1024 px: static equivalent – diary set-up blocks, combined hall parts, conflict-free save. |
| BQ-X02 | Option expiry | Background process | BQ-01 options expiring | Done | 2026-11-02 checked in Chrome at 1280 px and in the device audit at 390 / 768 / 1024 px: static equivalent – reminders 2 days before, release. |
| BQ-X03 | Payment schedule reminder | Background process | BQ-01 payments, BQ-05-3 schedule | Done | 2026-11-02 checked in Chrome at 1280 px and in the device audit at 390 / 768 / 1024 px: static equivalent – reminder sent 20-10-2026. |
| BQ-X04 | Guarantee cut-off | Background process | BQ-01 guarantees due, BQ-05-1, BQ-06 | Done | 2026-11-02 checked in Chrome at 1280 px and in the device audit at 390 / 768 / 1024 px: static equivalent – cut-off 72 h, locked numbers. |
| BQ-X05 | BEO distributor | Background process | BQ-06 acknowledgements, BQ-O04 footer | Done | 2026-11-02 checked in Chrome at 1280 px and in the device audit at 390 / 768 / 1024 px: static equivalent – sent to 7 departments, acks tracked. |
| BQ-O01 | Proposal / quotation | Output / report | banquets-and-events/bq-o01-proposal-quotation/ | Done | 2026-11-02 checked in Chrome at 1280 px and in the device audit at 390 / 768 / 1024 px: A4 paper page with hotel header, figures matching the lists, Export. |
| BQ-O02 | Contract | Output / report | banquets-and-events/bq-o02-contract/ | Done | 2026-11-02 checked in Chrome at 1280 px and in the device audit at 390 / 768 / 1024 px: A4 paper page with hotel header, figures matching the lists, Export. |
| BQ-O03 | Banquet event order (BEO) | Output / report | banquets-and-events/bq-o03-banquet-event-order-beo/ | Done | 2026-11-02 checked in Chrome at 1280 px and in the device audit at 390 / 768 / 1024 px: A4 paper page with hotel header, figures matching the lists, Export. |
| BQ-O04 | BEO change notice | Output / report | banquets-and-events/bq-o04-beo-change-notice/ | Done | 2026-11-02 checked in Chrome at 1280 px and in the device audit at 390 / 768 / 1024 px: A4 paper page with hotel header, figures matching the lists, Export. |
| BQ-O05 | Banquet GST invoice | Output / report | banquets-and-events/bq-o05-banquet-gst-invoice/ | Done | 2026-11-02 checked in Chrome at 1280 px and in the device audit at 390 / 768 / 1024 px: A4 paper page with hotel header, figures matching the lists, Export. |
| BQ-R01 | Banquet revenue | Output / report | banquets-and-events/bq-r01-banquet-revenue/ | Done | 2026-11-02 checked in Chrome at 1280 px and in the device audit at 390 / 768 / 1024 px: A4 paper page with hotel header, figures matching the lists, Export. |
| BQ-R02 | Pipeline and conversion | Output / report | banquets-and-events/bq-r02-pipeline-and-conversion/ | Done | 2026-11-02 checked in Chrome at 1280 px and in the device audit at 390 / 768 / 1024 px: A4 paper page with hotel header, figures matching the lists, Export. |
| BQ-R03 | Venue utilisation | Output / report | banquets-and-events/bq-r03-venue-utilisation/ | Done | 2026-11-02 checked in Chrome at 1280 px and in the device audit at 390 / 768 / 1024 px: A4 paper page with hotel header, figures matching the lists, Export. |
| BQ-R04 | Covers and average spend | Output / report | banquets-and-events/bq-r04-covers-and-average-spend/ | Done | 2026-11-02 checked in Chrome at 1280 px and in the device audit at 390 / 768 / 1024 px: A4 paper page with hotel header, figures matching the lists, Export. |
| BQ-R05 | Advances and outstanding | Output / report | banquets-and-events/bq-r05-advances-and-outstanding/ | Done | 2026-11-02 checked in Chrome at 1280 px and in the device audit at 390 / 768 / 1024 px: A4 paper page with hotel header, figures matching the lists, Export. |
| BQ-R06 | Events this week / BEO status | Output / report | banquets-and-events/bq-r06-events-this-week-beo-status/ | Done | 2026-11-02 checked in Chrome at 1280 px and in the device audit at 390 / 768 / 1024 px: A4 paper page with hotel header, figures matching the lists, Export. |
| BQ-R07 | Cancellations | Output / report | banquets-and-events/bq-r07-cancellations/ | Done | 2026-11-02 checked in Chrome at 1280 px and in the device audit at 390 / 768 / 1024 px: A4 paper page with hotel header, figures matching the lists, Export. |
| BQ-R08 | Sales executive performance | Output / report | banquets-and-events/bq-r08-sales-executive-performance/ | Done | 2026-11-02 checked in Chrome at 1280 px and in the device audit at 390 / 768 / 1024 px: A4 paper page with hotel header, figures matching the lists, Export. |

## Open links

- Receivables / refunds (FN) and approvals (DA-03) – later prompts; cancellation and credit note show their after-state on the page.

## Workflow runs (Part F)

- 2026-11-02 F1 – F4: `python tools/flow-check.py docs/checks/bq-flows.txt` → PASS.

## Pending workflows

- F3 step 3 / F4 refunds through Accounts (FN, prompt 27).

## Decisions

- 2026-11-02 Folder per screen (`bq-NN-name/index.html`); outputs and reports are folders `bq-oNN-…` / `bq-rNN-…` like the earlier modules, not `print/…html`.
- 2026-11-02 BQ-05 tabs are pages of `bq-05-event-booking/` (index = Functions, menus, charges, rooms, contract, changes) for EVT-2026-0141; every other event has a summary page `evt-NNNN.html`; `new.html` is the new event (Tentative).
- 2026-11-02 BEO numbers keep the format of BQS-07 / KT-06 (BEO-2026-nnnn with version) instead of BEO-EVTnnnn-01.
- 2026-11-02 BQ-P04 Save stays on the event with a toast linking the advance ledger (FD-35) – the ledger page has no row for banquet advances yet.
- 2026-11-02 Infosys (Bengaluru, GSTIN 29…) is billed with IGST 18 % – place of supply Karnataka for an out-of-state registered company.
- 2026-11-02 nav.js: group labels of Engineering, Restaurant and Kitchen corrected (were “Lost & Found”), duplicate LF line removed.
- 2026-11-02 Phone and tablet: pages carry `responsive.css` (docs/RESPONSIVE.md); BQ-only rules are in `css/aviv/banquets.css` inside max-width queries; wide tables and the diary scroll inside their card.

- 2026-11-02 Venue diary: one cell per venue and day with the four sessions stacked inside (B / L / H / D), so event names stay readable on a laptop; on tablet and phone the diary scrolls sideways with the venue column fixed.
- 2026-11-02 Event booking header: on phones the editable fields and contacts fold behind “Edit event details and contacts” (laptop unchanged).
- 2026-11-02 BQ-02, BQ-04 and BQ-06 lists made sortable with `tools/add-table-sort.py` (run with `--refresh` after editing their rows).

## Design issues

None open.
