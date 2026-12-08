# Flow index – the cross-module journeys (brief Part G)

> Click paths with the records that must appear at each step (demo story: business date **Thu 22 Oct 2026**, `docs/FD_DEMO_DATA.md`). Every `href`, form action and fragment on these paths is checked by `python docs/tools/fd/check.py` (0 failures on the 142 Front Desk pages and the old Reservation pages). Where a step was also clicked in the browser pane it is marked **▶ clicked**.
> Without JavaScript a form submit goes to the *after* state of the destination page (toast `#done`, `#co-<res>`, `#ci-<res>` …); the record is chosen by the URL fragment `#<reservation no.>`.

## 1. Booked guest – reservation to check-out
1. **RS-01** Reservation Dashboard › tile *Arrivals today* (18) → **FD-02** Arrivals (expected tab, 16 rows). Or **RS-07** Reservation Details of `FK10216` › *Check in (Front Desk)* → **FD-03#FK10216**.
2. **FD-03** steps 1 → 2 → (3 only for foreign / OCI) → 4 → 5 → 6 → 7; step 4 shows the room, step 5 the deposit rule, step 6 the registration card (FD-O01), step 7 the key card (FD-P04). *Finish* → **FD-07#ci-FK10216** (row highlighted, toast “checked in”, reservation Checked-in).
3. **FD-07** › guest › *Folio* → **FD-08#FK10216** › *Post charge* (FD-P09), *Payment* (FD-P14) → toast and new line.
4. **FD-14** Departures (8 due out) › *Check-out* on `FK10187` → **FD-15#FK10187** steps 1 (bill review, pending minibar posting must be confirmed) → 2 (settle per window) → 3 (invoice `INV/26-27/003804`, keys, locker, luggage, open requests) → 4 (feedback) → *Complete check-out* → **FD-14-2#co-FK10187** (toast, invoice number, Reinstate). ▶ clicked (validation at every step, console clean)
5. **FD-16** Invoices › *Issued today* example (`#i-FK10142-g`) › *View* → **FD-O03**. **RS-07** of an in-house guest offers *Folio / Check out (Front Desk)*.

## 2. Foreign / OCI guest
1. **FD-03#FK10067** (Mr Lukas Keller, CH) step 2 → **step 3 Form III** (passport, visa) → … → Finish.
2. **FD-20** Form C / Form III Register: arrival report due 24 h after check-in (FK10200 overdue shown red) › *Mark arrival submitted* (FD-P32) → **FD-20-3#arr-FK10200** (reference saved, toast).
3. **FD-15#FK10108** (Ms Anna Schneider) → summary notes “Form III departure report due” → *Complete* → **FD-20-2** lists the departure report with its countdown › *Mark departure submitted* (FD-P48) → **FD-20-3#dep-FK10108**. **FD-O08** data sheet for the portal.

## 3. Walk-in
**FD-01** › *Walk-in* → **FD-04** (20 room variants `#r-<room>`) → **FD-04-2** guest details → **FD-03** steps 2–7 `#FK10250` → **FD-07#ci-FK10250** (Ms Anjali Menon, room 204). The walk-in has a folio (FD-08#FK10250), an invoice (FD-O03#i-FK10250-g) and can be checked out (FD-15#FK10250).

## 4. Group
**RS-14** group list › **FD-02** group row (GRP-0003, 4 rooms) › *Group check-in* → **FD-05** (member list FD-05-1, room allocation review FD-05-2) → **FD-03#<member>** per member → group master folio **FD-08#grp-GRP-0003**.

## 5. Online check-in
**FD-01** tile *Online check-ins* → **FD-29** (1 waiting, 1 verified) › *Verify* (FD-P50) → **FD-03#FK10089** (room, keys) → **FD-07#ci-FK10089**.

## 6. Queue
**FD-02** › *Queue* on a guest (FD-P39) → **FD-02-2#q-<res>** (waiting time) › Housekeeping → room ready (FD-X18 note) → **FD-03**. The queued guests' bags are in **FD-24** (LG-0008…0010).

## 7. During the stay
**FD-07** guest panel: move room → **FD-09** → FD-P17 → **FD-07#moved-<res>**; extend / shorten → **FD-10** (+ FD-P19 early departure) → **FD-07#ext-<res>**; rate change FD-P36 (approval CM-P04 → RS-20); request FD-P20 → **FD-11**; wake-up FD-P22 / message FD-P21 → **FD-12**; trace FD-P47 → **FD-28**; paid-out → **FD-13** (FD-P23 → voucher FD-O06); foreign exchange → **FD-19** (FD-P26 → certificate FD-O07 `#new-<res>`); transport / tour → **FD-30** (FD-P51 → slip FD-O15); loyalty → **FD-31**; visitor → **FD-26**; locker → **FD-25**; luggage → **FD-24**.

## 8. Company billing
**FD-15#FK10104** step 2 › *Company transfer* (FD-P28: account, credit limit / used / available, approval note) → step 3 company invoice (B2B, IRN) → **FD-14-2** → **FD-17** Company Billing (Pending: FK10069, FK10056 wait for approval → **RS-20**; Transferred tab) › *Open invoice* → **FD-O03**; account → **RS-19**.

## 9. Bill correction
**FD-16** › invoice row › *Credit note* (FD-P27, GST reversal, approval) → **FD-O04#new-<res>** and **FD-16-2** after row; *Re-open (same day)* (FD-P16) on an invoice issued today → **FD-07#reopened-<res>** → FD-08 → new invoice number. **FD-34** closed folios › read-only folio sheet › reprint.

## 10. Cashier
**FD-18** (open shift form for Counter 2) → **FD-18-2** activity (cash ₹35,000, card ₹77,558.95, UPI ₹58,277.18, paid-outs ₹5,120, exchange ₹28,800 → expected ₹6,080) → **FD-13** / **FD-19** / **FD-07** payment → **FD-18-3** close: *Count the cash* (FD-P24, blind) → `#counted` (+₹5, within the ₹100 limit) or the short count `#short` → FD-P25 reason → `#reasoned` → handover to *Finance* (**FD-36** FD-P58 → **FD-O17**) → **FD-18-4** report (FD-R05). ▶ clicked (state machine and submit guard)

## 11. Night audit
**FD-21** steps 1–11 (read-only preview at 09:42, red / amber / green step bar): 2 → Check out (**FD-15**), Extend (**FD-10**), Late check-out (**FD-P18**); 3 → **FD-P33**, **FD-07-1**; 4 → **FD-03**, **RS-13** (no-show), **RS-08**; 5 → **RS-09**, **FD-P55**; 6 → **FD-P09**, **FD-08**, FD-R18; 8 → **FD-08** (paymaster), carry forward; 9 → **FD-18-3**, batch settled; 10 → *Process – demo* (**FD-P54**) → **FD-21-11#done** (new business date 23 Oct) → **FD-37** Account Posting (preview of 21 Oct, balanced) → *Post* → **FD-37-3#posted**; **FD-22** reports. ▶ clicked (process pop-up → finish)

## 12. Registers
**FD-23** (item `LF-2026-0007` ↔ lost report `LF-2026-0011`, return / ship / dispose → FD-23-3), **FD-24** (deposit FD-P42 → FD-O12, release FD-P43 → FD-24-2), **FD-25** (locker map, FD-P44 → access log; L-07 warning also on FD-15 step 3 and FD-14), **FD-26** (visitor entry FD-P45 → pass FD-O14), **FD-27** (acknowledge, FD-P46), **FD-28** traces.

## 13. Setup effect
FDS-04 slabs → FD-P18 / FD-P07; FDS-08 charge codes + FDS-29 accounts → FD-P09 / FD-08 / FD-37 journal; FDS-12 modes → FD-P14 / FD-P57; FDS-19 reasons → every reason dropdown; FDS-22 limits → CM-P04 texts; FDS-13 float / variance → FD-18; FDS-14 rates → FD-19; FDS-24 retention / tags → FD-23 / FD-24 / FD-25; FDS-25 visitor hours → FD-26; FDS-20 steps / blocking checks → FD-21.

## How the journeys were verified
* `check.py` – every link, form action and `#fragment` on every page exists (0 failures); sidebar identical; no scripts; labels; `data-code` of every tracker row.
* `cdp-check.mjs` – every page opened in headless Chrome at 1440 / 1280 / 1024 px: no console errors, no horizontal overflow (`docs/checks/browser-check.md`).
* **`journeys.mjs` – all 13 journeys driven in headless Chrome (2026-10-27): 70 steps, 0 problems** (`docs/checks/journeys.md`). The script clicks the real links, fills required fields, submits the real forms, and asserts what is visible afterwards (e.g. the after-state row and toast, invoice `INV/26-27/003804`, expected cash ₹6,080, “Night audit finished – Fri 23 Oct”). Run again with `node docs/tools/fd/journeys.mjs [journey no.]`.
* **Not done:** a walk-through by a person looking at the screens (the script checks content and flow, not appearance).
