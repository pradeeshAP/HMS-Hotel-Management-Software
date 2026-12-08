# RS-09 Room Assignment – redesign, research and flow audit (2026-10-26)

Scope: screen **RS-09** (with RS-09a Auto-assign Preview, RS-09b Upgrade Reason, RS-09c Swap Rooms Confirm). Still HTML + CSS only – no JavaScript.
Generator: `docs/tools/generators/g3c.py` + `docs/tools/generators/rs09.css` (RS-09 was removed from `g3.py`). Rebuild with `sh docs/tools/rebuild-static.sh`.

## 1. What was wrong (user review + checks)
| Finding | Cause |
|---|---|
| "When I click Assign nothing happens" | Every **Assign** button was an inert `<button type="button">`; there was no review step, no result, no next step. |
| Upgrade… / Swap… / Auto-assign pop-ups opened the wrong page | Per-booking pop-ups lived inside a hidden record variant: opening one changed the address, the booking's own anchor stopped being the target, so the page fell back to the overview and the pop-up stayed hidden. This was a **shared defect of every record page** (RS-07, 08, 10, 11, 12 …). |
| Room could not be chosen | Room tiles did nothing; only the ranked "Suggested rooms" list had (dead) Assign buttons. |
| 92 tiles shown for "pick a booking", whole booking list repeated beside them | The screen mixed "which booking?" and "which room?" and showed rooms that could never be given to that booking. |
| Suggestions could collide | `best_room()` picked the best room for each booking separately, so two arrivals could be offered the same room. |

## 2. Research used (documents + public sources)
**Project documents** – `Reservation_Module_Functional_Specification.pdf` (RS-09 card p.30–31, BR-27 / BR-28, workflow 4.2 step 12, RS-17 drag rules, approval table "Upgrade above limit → RS-09", role table "Assign / upgrade room"), `Reservation_Module_GM_Approval.pdf` (Room assignment; **"front desk can upgrade one category, more needs the Front Office Manager"**; reports "unassigned rooms"), `Screen_Inventory_and_Flows.pdf` (RS-09 opened from RS-01 / 05 / 06 / 07 / 17, pop-ups 09a–c, data flow, journey step 5→6), `Reservation_Setup_GM_Approval.pdf`, `HOTELIER_PROBLEMS_AND_CHANGES.md` (INV02, AT03, AT06, AT07).
**Public sources**
- Oracle OPERA Cloud – [Assigning a room to a reservation](https://docs.oracle.com/en/industries/hospitality/opera-cloud/25.3/ocsuh/t_managing_reservations_assigning_rooms_to_a_reservation.htm), [swapping or shifting assigned rooms](https://docs.oracle.com/en/industries/hospitality/opera-cloud/24.3/ocsuh/t_arrivals_in-house_swapping_or_shifting_assigned_rooms.htm): feature-mismatch warning, **Do Not Move** lock, a move checks housekeeping status, nothing can be moved into an out-of-order room, a swap is blocked when either booking is locked.
- Hotel SOP – [Room assignment procedure (checklist.com)](https://checklist.com/hotel/front-office/room-assignment), [How to block / allocate rooms for expected arrivals](https://setupmyhotel.com/?p=3439), [VIP reservation SOP](https://setupmyhotel.com/hotel-sop-standard-operating-procedures/front-office-sop/sop-reservations-vip-reservation-standard-procedure/): check real-time housekeeping status, scheduled maintenance during the stay, block rooms 1–2 days before arrival, VIP gets a named room that is locked, flag VIP / prior stays / room features on the arrival list.
- [Hospitality Net – the logic of room assignment](https://www.hospitalitynet.org/opinion/4129703.html): auto-assignment on stored preferences works best for repeat guests.
- [hotel-online survey on check-in](https://www.hotel-online.com/news/survey-reveals-serious-flaws-in-hotel-check-in): only 23 % of guests find the room ready on arrival → show "Not ready" clearly.

## 3. Rules the screen now follows
| Rule | Source | Where on screen |
|---|---|---|
| Only rooms free for **every night**, not out of order on any night | RS-09 rules, BR-27 | Every listed room passes it; the hint says so; maintenance periods checked with `from < departure and to ≥ arrival` |
| A room can never get two overlapping stays | BR-27, AT06 | Generator asserts it for all proposals; swap lists only swaps that keep both rooms free |
| Arrival today may take a dirty room, flagged **Not ready** | RS-09 rules | "Dirty · not ready" / "Checks out today · not ready" in rows, summary bar, review sheet, auto-assign |
| Different room type = **upgrade at the same rate with a reason**; **1 category by front desk, 2+ needs Front Office Manager** | RS-09, GM approval | Type tabs ("GDR booked type / PDR upgrade / DLS …"), RS-09b with approval note, request appears in RS-20 |
| A lower category is a **room-type change** (re-priced in RS-08) | RS-09 rules | Lower types are never offered; empty state links to Modify booking |
| Lock "Do not move" | RS-09 options, OPERA | Checkbox in the review sheet (ticked for VIP) and on the current-room strip |
| Swap exchanges two rooms, confirm pop-up | RS-09c | RS-09c with radio list of valid swaps and before → after for both guests |
| Unassign | RS-09 options | Confirm pop-up + result |
| Auto-assign: VIP first, preferences, same floor for multi-room, connecting rooms if requested, fewest moves, preview then confirm | RS-09 options | RS-09a; one pass, no room proposed twice |
| Every assignment / change / upgrade / lock is written to History | RS-09 rules | Stated in review and result sheets (Front Desk, Housekeeping, room calendar also named) |
| Stars show preference match | RS-09 layout | Star meter + percentage on every room |
| Filters: room type, floor, features, housekeeping, free for all nights | RS-09 filters | Type tabs, floor, bed, "ready now only", connecting door, accessible; "free for all nights" is always on |

Match score (0–99): booked type +18 (upgrade +6) · ready now +10 (later arrivals +8) · requested bed ±9 · high floor / quiet floor · connecting door for "Adjoining rooms" · guest stayed in that room before +6 · fits neatly between other stays +3 · same floor as room 1 for multi-room +6.

## 4. New structure (how it works without JavaScript)
1. **Overview** (`#all`, default): 5 counters, **Auto-assign today and tomorrow…**, tabs *Needs a room* (checkbox rows with the suggested room) · *Already assigned* (Change room / Swap) · *Maintenance moves*, "How rooms are matched".
2. **One page per booking line** (`#FK10015`, multi-room `#FK10039-L2`): the queue stays on the left (one shared copy, current booking highlighted); guest card (VIP / Club, status, stay, arrival, what the guest asked for, earlier rooms, locked-by-channel note, pending upgrade request); filters; **3 suggested rooms with the best pre-selected**; compact list of every other free room; **sticky summary bar** that follows the selected room with one clear button.
3. **Changing the room**: every card / row is a radio button – pick any room and the bar, review sheet, upgrade pop-up and result all follow (CSS `:has()`).
4. **Assign →** *Review and confirm* sheet (what changes, checks passed, options, what happens next) → **Confirm** → *Result* sheet (what happened, open booking, send confirmation, room calendar, next booking / next room line). Upgrade rooms go through **RS-09b** (reason + approval note) first. **Back** always returns to the same booking.
5. Assigned bookings: *Current room* strip with **Swap…** (RS-09c) and **Unassign…**; the current room is pre-selected so a different pick becomes "Change to room X".
6. Arrivals more than 14 days away show only the best few rooms (full list opens 14 days before arrival – blocking is normally done 1–2 days ahead). Responsive: below 1180 px the queue is hidden and *All arrivals* is a button.

Shared fix: `css/static.css` – a record page keeps the record visible behind its pop-up (`.variants > .variant:has(.modal:target)`), so Payments, Modify, Cancel … per-record pop-ups work too.

## 5. Flow audit (checked 2026-10-26 with `python docs/tools/verify-rs09.py` and click-through in the browser)
**Screen flow** – RS-09 is reached from RS-01 (unassigned arrivals), RS-05 (After saving → Assign room), RS-06 (bulk Assign rooms), RS-07 (Assign room, 65 booking links), RS-17 (guest pop-up → Assign room, 12 links): **146 links, 0 unresolved**. Leaves to RS-07 (booking / back), RS-08 (change dates or room type), RS-11 (send confirmation), RS-16 (waitlist when no room), RS-17 (room calendar), RS-20 (upgrade approval), RS-06. The card lists only RS-07; RS-08 / RS-20 / RS-11 are required by the rules above (decision below). 3,100 in-page links, 0 broken; every booking page has exactly one pre-selected room and its panels.
**Data flow** – *Reads* rooms, housekeeping status, bookings on the dates, out-of-order periods, preferences, special requests, earlier stays, rate calendar (upgrade value), approval requests ✔. *Writes* (backend later): room on the room line, assignment log ✔ shown as History text. *Used by* Front Desk, Housekeeping, room calendar ✔ named on the review / result sheets. Seed integrity: 0 overlapping assignments in the demo data.
**Workflow** – New booking: RS-05 → RS-10 → RS-11 → **RS-09** (step 12) → Front Desk arrival ✔ (FD shown as "coming in the next phase"). Approval workflow: RS-09 upgrade ≥ 2 categories → **RS-20 "Room upgrade"** (new demo request AP-0100 for FK10015, also shown as a note on that booking) → room applied on approval ✔. Modification workflow: RS-08 removes a room that is no longer free → the booking returns to *Needs a room* ✔; maintenance overlap → *Maintenance moves* ✔.
**Action flow** – pick booking → (suggestion pre-selected) → change room if wanted → Assign / Upgrade → review → confirm → result → next; plus Swap, Unassign, Auto-assign – every button leads somewhere (no dead button).

## 6. Decisions and limits
- **Leads-to extended** beyond the card (RS-08, RS-11, RS-16, RS-17, RS-20, RS-06) because the spec rules for upgrade approval, room-type change, confirmation and waitlist require them. Documents win: nothing in them is contradicted.
- **Upgrade categories** follow the room-type sort order GDR → PDR → DLS → PRS. The "₹5,000" limit in the GM document belongs to penalty waiver, not upgrade; upgrade is category-based.
- **Demo-only**: `lib.py` adds one pending "Room upgrade" approval (AP-0100) so RS-20 can show the type; it is not in the JavaScript seed.
- Static limits: nothing is saved – the result sheet is what the backend call will produce; swap lists the 4 nearest valid swaps; checked-in guests are not offered (room moves in-house are Front Desk, next phase); RS-05 has no "Save & Assign Room" button yet (spec RS-05 button list) – it links to the overview from *After saving*.
- Page weight: ~4.6 MB (81 booking-line pages in one file, as for the other record screens); the stamper does not re-indent bodies above 1.5 MB.
- Adjoining-room requests need two connecting rooms; the hotel has four (301/302, 411/412) – a single-room booking with that request shows "not matched" until it is split into two lines.
