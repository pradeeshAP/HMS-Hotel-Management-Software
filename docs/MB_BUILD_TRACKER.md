# MB build tracker – Minibar Module (HTML + CSS only)

> Brief: `docs/MB_BUILD_INSTRUCTIONS.md` · Specification text: `docs/spec-text/mb_*.txt` · Demo story: `docs/MB_DEMO_DATA.md`. Continue from the first row that is not `Done`.
> Pages follow the project layout (one folder per screen `minibar/mb-NN-name/index.html` + css; outputs and reports `minibar/mb-oNN-…/`, `minibar/mb-rNN-…/`) instead of the brief's flat file names.

Status values: `Not started` → `Building` → `Verifying` → `Done` (only with evidence).

**Last updated:** 2026-10-31

## Tracker

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| MB-01 | Minibar Dashboard | Main screen | minibar/mb-01-minibar-dashboard/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): navy hero (greeting, New count → MB-P01 #p01-new, Replenishment list → MB-04, Posting queue), 8 tiles each opening its list filtered (rooms checked 14 / 63 → MB-02 #cd-all, departure checks pending 10 → #cd-dep, pending postings 4 ₹1,518.20 → MB-03 #mb-03-1, posted today ₹1,917.00 → #mb-03-2, late charges ₹515.20 → #mb-03-3, disputes 1 → #mb-03-4, expiring → MB-06, store low 3 → MB-05 #low), departure checks list with Count per room, grace-period list, late-charge and locks cards, System note (MB-X01…X05). |
| MB-02 | Room Minibar Status | Main screen | minibar/mb-02-room-minibar-status/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): 92 rooms (102 without minibar), views All / Departure today 13 / Stayover 50 / Not checked > 24 h 5 (:target), floor and room-type chips (:has – clicked: floor 5 = 17, + DLXS = 3), columns room / guest status, layout, last check, missing vs layout, today’s consumption with status, flags (Locked, Alcohol-free, Complimentary), Count / Lock / History per room. |
| MB-P01 | Minibar Count Entry | Pop-up | minibar/mb-02-room-minibar-status/#mb-p01 | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): one sheet, a marker per room (#p01-<room>, #p01-new) shows the room card with its complimentary rules and the grid of its layout (Standard / Suite / Alcohol-free – clicked #p01-517 → Suite grid); check type, consumed / refilled now / expired swapped / damaged per item, note; Save → MB-03 #counted (new pending line 402 + toast), Post now → MB-03 #posted-now (205 posted), Nothing consumed → #zero, Cancel. |
| MB-P04 | Lock / Unlock | Pop-up | minibar/mb-02-room-minibar-status/#mb-p04 | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): marker per room (#p04-<room>, also from MB-07 Unlock) with the room’s current flag; action Lock / Unlock / Alcohol-free / Restore, reason, until (default departure); Save → MB-07 #saved toast (FD-06 + attendant task). |
| MB-P05 | Room Minibar History | Pop-up | minibar/mb-02-room-minibar-status/#mb-p05 | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): marker per room (#p05-<room>, also from HK-03 Open), period (current stay), lines date / check type / by / items / amount / posting status; Dispute a line → MB-03 #mb-p02-<line>; Close. |
| MB-03 | Posting Queue | Main screen | minibar/mb-03-posting-queue/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): summary hero, four :target tabs with counts (clicked: Pending 4, Failed 3 rows, Disputed 2 rows, default Pending), lines with item / qty / price / GST / total table, counted by / at, status colour + icon + label, posting number or time left; bulk Post now → #posted-sel; after-states #counted, #posted-now, #reversed, #link-sent with toasts. |
| MB-03-1 | Pending tab | Sub-screen | minibar/mb-03-posting-queue/#mb-03-1 | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): 4 lines in the grace period (504, 313, 409, 211) with time left and posting time, tick boxes, Post now, Dispute. |
| MB-03-2 | Posted tab | Sub-screen | minibar/mb-03-posting-queue/#mb-03-2 | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): 13 posted lines = the MB postings on FD-08 (amounts and times) + today’s departure checks; posting numbers; Dispute, Voucher → MB-O01. |
| MB-03-3 | Failed tab | Sub-screen | minibar/mb-03-posting-queue/#mb-03-3 | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): 411 Mr Sanjay Joseph (folio closed) with Late charge → MB-P03; resolved lines Late charge (108) and Written off (512) shown with their status. |
| MB-03-4 | Disputed tab | Sub-screen | minibar/mb-03-posting-queue/#mb-03-4 | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): open dispute 104 (Resolve → MB-P02) and the reversed line 114 (counting error, Anoop K). |
| MB-P02 | Dispute / Correction | Pop-up | minibar/mb-03-posting-queue/#mb-p02 | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): marker per line (#mb-p02-<line>, also from MB-P05 and FD-08 Dispute buttons); line card with the ₹500.00 front-desk limit warning; outcome, reason, new quantity, note; Save → #reversed (FD-P11 / FD-P10 text), Send for approval → RS-20 (DA-03 not built). |
| MB-P03 | Late Charge | Pop-up | minibar/mb-03-posting-queue/#mb-p03 | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): line card (411, checked out 21 Oct 10:50, ₹515.20); action radios, write-off reason; Save → FD-08 #FD-P09 late charge, Send payment link → #link-sent, Write off (approval) → RS-20. |
| MB-04 | Replenishment | Main screen | minibar/mb-04-replenishment/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): rooms to refill by floor with access status (DND, vacant) and Done ticks (207, 319 done), floor chips, Mark refilled → #refilled; cart load (pick list totals, 20 pieces) with Print pick list → MB-O02 and Load cart → MB-05 #cart-loaded; cart return with variance → #returned. |
| MB-05 | Minibar Store & Cart Stock | Main screen | minibar/mb-05-minibar-store-and-cart-stock/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): 14 items with cost, selling price, store / cart A / cart B / in rooms, min / max (MBS-06), below-minimum flag (3) and view #low; Requisition from stores → #requested (MR-2026-0412, link ST-02 coming next), Receive issue → #received (new store quantities), cart loaded after-state, Adjust per item → MB-P06. |
| MB-P06 | Stock Adjustment | Pop-up | minibar/mb-05-minibar-store-and-cart-stock/#mb-p06 | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): marker per item (#p06-mi-NN) and per expiring batch (#p06-ex-…, from MB-06 – reason Expired preselected by CSS); location, item, quantity ±, reason; Save → #adjusted, Send for approval (above ₹1,000.00) → RS-20. |
| MB-06 | Expiry Tracking | Main screen | minibar/mb-06-expiry-tracking/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): 8 batch / location rows, days left red within 7 days (and expired CB-0710), Swap list → #swap (task for 6 rooms + cart A), Write off → MB-P06 for that batch. |
| MB-07 | Locked & Alcohol-free Rooms | Main screen | minibar/mb-07-locked-and-alcohol-free-rooms/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): 5 rooms (506 + 318 credit limit, 516 company policy, 107 religious / dietary, 113 minors) with flag, reason, until, by; Unlock / Restore → MB-02 #p04-<room>; #saved toast; link FD-06. |
| MB-08 | Minibar Stock Count | Main screen | minibar/mb-08-minibar-stock-count/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): last count 30 Sep (−₹1,270.00, approved) → MB-R04; count date, scope, 42 lines (system, counted input, calculated variance and value at cost, reason required above 2 % – 2 lines); Freeze system stock → #frozen, Submit count → #submitted (Cost Controller approval), Print count sheet → MB-O03. |
| MB-09 | Minibar Reports | Main screen | minibar/mb-09-minibar-reports/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): report library hero, one filter bar, 7 report cards with Run / PDF-Excel / Schedule (AN-P02 coming next). |
| MB-X01 | Grace-period poster | Background process | MB-01 / MB-03 System notes | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): static equivalent – pending lines with time left and posting time; posted lines with posting numbers; failures in the Failed tab. |
| MB-X02 | Departure check reminder | Background process | MB-01 departure list, MB-02 #cd-dep, FD-14 Minibar checks | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): static equivalent – 13 departure rooms, red until checked; FD-14 button to the departure rooms. |
| MB-X03 | Expiry monitor | Background process | MB-06 System note | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): static equivalent – red batches and the swap list after-state. |
| MB-X04 | Replenishment builder | Background process | MB-04 System note | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): static equivalent – refill lines and cart pick list (MB-O02) from today’s checks. |
| MB-X05 | Sensor interface (optional) | Background process | MB-01 System note | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): static equivalent – shown as not active (no sensor minibars, Minibar Setup MBS-07). |
| MB-O01 | Minibar voucher | Output / report | minibar/mb-o01-minibar-voucher/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): one voucher per line chosen by marker (#l<line>) or the picker; items, qty (complimentary), price, code, CGST / SGST, amount, status; PDF → #exported. |
| MB-O02 | Cart pick list | Output / report | minibar/mb-o02-cart-pick-list/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): load list by item (20 pieces) and rooms to refill by floor with tick boxes; PDF → #exported. |
| MB-O03 | Count sheet | Output / report | minibar/mb-o03-count-sheet/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): items by location with system quantity and a blank counted column. |
| MB-R01 | Minibar sales | Output / report | minibar/mb-r01-minibar-sales/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): A4 report – by item and by room type from the charged lines (18–22 Oct); Export, Schedule. |
| MB-R02 | Late charges and recovery | Output / report | minibar/mb-r02-late-charges-and-recovery/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): A4 report – recovered 108, written off 512, open 411. |
| MB-R03 | Disputes and reversals | Output / report | minibar/mb-r03-disputes-and-reversals/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): A4 report – lines and by attendant (quality). |
| MB-R04 | Stock and variance | Output / report | minibar/mb-r04-stock-and-variance/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): A4 report – count of 30 Sep, −₹1,270.00 at cost (1.4 %). |
| MB-R05 | Expiry write-offs | Output / report | minibar/mb-r05-expiry-write-offs/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): A4 report – 3 write-offs in October + CB-0710 waiting. |
| MB-R06 | Departure check compliance | Output / report | minibar/mb-r06-departure-check-compliance/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): A4 report – 16–21 Oct 93 %, today 3 of 13 so far. |
| MB-R07 | Minibar cost % | Output / report | minibar/mb-r07-minibar-cost/ | Done | 2026-10-31 checked in Chrome (headless 1440 + browser pane): A4 report – September 34.4 %, October to date 34.0 % (budget 35 %). |

## Open links

- **ST-02 Material requisition** (MB-05) → `/housekeeping-setup/coming-next/#ST-02` (Stores, prompt 23).
- **DA-03 approvals** → the existing approvals screen `/reservation/rs-20-approvals/` (reversal above ₹500.00, write-off above ₹200.00, adjustment above ₹1,000.00, stock count).
- **AN-P02 report schedule** (MB-09, reports) → `/housekeeping-setup/coming-next/#AN-P02`.
- **HM-P03 count on the phone** – the Housekeeping Mobile App was skipped by the user; counts are entered with MB-P01.

## Workflow runs (Part F)

- 2026-10-31 F1 … F4 (+ locks and reports): `python tools/flow-check.py docs/checks/mb-flows.txt` → 14 / 14 click paths PASS. Details: `docs/MB_FLOW_INDEX.md`.

## Pending workflows

- F1 step 1 on the phone (HM-P03) – HM skipped; MB-P01 is used.
- F4 step 1 in Stores (ST-02) – not built; the requisition after-state is shown on MB-05.

## Decisions

- 2026-10-31 Folder layout per CLAUDE.md (one folder per screen); outputs / reports in `minibar/mb-oNN-…/`, `minibar/mb-rNN-…/` instead of `minibar/print/`.
- 2026-10-31 Consumption lines are numbered `MBL-YYYYMMDD-nnn` (not in the spec). The ten minibar postings already on FD-08 are the Posted lines (same folio, time and amount); the voided FD-08 line of FK10050 is the Reversed line (counting error).
- 2026-10-31 MB pages link `css/aviv/laundry.css` for the shared list / card / document patterns of the housekeeping family (room badge, cards, help panel, A4 documents) and `css/aviv/minibar.css` for the minibar status colours (`ml--*`).
- 2026-10-31 One modal per pop-up with a hidden marker per room / line / batch inside it (`#p01-<room>`, `#mb-p02-<line>`, `#p06-ex-…`); the count grid shown is the room’s layout (Standard, Suite, Alcohol-free).
- 2026-10-31 After-states use demo records: Save of a count shows the new pending line of room 402 (MBL-20261022-009); Post now shows the departure check of room 205 (MBL-20261022-010).
- 2026-10-31 Front desk limit for reversals ₹500.00, write-off ₹200.00 without approval, FOM up to ₹1,000.00 then GM (GM approval section 6 and MBS-04).
- 2026-10-31 Connected modules: HK-03 Minibar count / Open now open MB-02 (#p01 / #p05 of the room) and the HK-03 minibar notes show the room’s real MB line; FD-14 has a Minibar checks button; FD-08 minibar lines have a Dispute button (MB-P02).

## Design issues

None open.
