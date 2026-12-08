# HK demo data – one consistent story (brief A2)

> Every Housekeeping (HK) screen uses these records. They extend the Front Desk story (`docs/FD_DEMO_DATA.md`), the Reservation story and the Housekeeping Setup story (`docs/HKS_DEMO_DATA.md`). **Rooms come from `tools/hks/hk_rooms.json`** (read from the Front Desk Room Board FD-06 by `tools/hks/extract_rooms.py`) so HK and FD can never disagree. Extend this file when a screen needs more records.

## 1. Fixed facts
| Item | Value |
|---|---|
| Business date | Thu 22 Oct 2026, clock 09:42 (top bar). Shell user Anita Menon; HK roles: Executive Housekeeper Sunita Rao, Assistant Housekeeper Reshma Nair, floor supervisors Beena Thomas (S1–S3), Joseph Paul (S4–S6), Latha Nair (S7, evening) |
| Rooms | 92: GDR 48, PDR 40, DLS 3 (514, 515, 516), PRS 1 (517); floors F1 101–119, F2 201–219, F3 301–319, F4 401–418, F5 501–517 |
| Housekeeping status today (FD-06) | VI 16 · VC 4 · VD 7 · OC 59 · OD 4 · OOO 1 (room 214) · OOS 1 (room 513) = 92 |
| Vacant dirty (7) | 111 (arrival Mueller, ETA 16:00), 118, 209, 308, 418, 502 (being cleaned), 512 (arrival Joshi, ETA 17:30) |
| Occupied dirty (4) | 110, 310, 410, 510 |
| Vacant clean (4) | 210, 215, 315, 405 |
| Due out today (13) | 205, 207, 216, 305, 316, 319, 404, 406, 415, 416, 503, 505, 517 |
| Due in today with a room (7) | 106, 111, 205, 302, 314, 512, 517 |
| Queue (2) | 305 (Mr Srinivas Mehta), 505 (Mr Ravi Kapoor) – rooms still occupied until 12:00 (FD_DEMO_DATA §2) |
| DND (3) | 208, 402, 504 · sleep-out 313 |
| Sections, staff, shifts, credits, checklists, alerts | as in `docs/HKS_DEMO_DATA.md` (7 sections S1–S7, 26 staff, credits GDR / PDR 1.0 dep / 0.6 stay, DLS 2.0 / 1.2, maximum 16 credits, pass mark 85 %) |

## 2. Derived records (build them from the room data – never invent numbers in a page)
* Tasks today: **DEP** for the 13 due-out rooms and the 7 vacant-dirty rooms; **STY** for the other occupied rooms (63 occupied − 13 due out = 50); **ARR** checks for the 7 arrivals with a room; turndown (evening) for VIP rooms and suites.
* Attendants on duty, morning (M): Anitha P, Remya K (S1), Divya M (S2), Mariamma Varghese (S3), Shiny Joseph, Jincy Mathew (S4), Rekha S (S5), Lissy George (S6), Saritha K (S7), Rani V (trainee, max 10 credits); evening (E): Sheeba T. Supervisors: Beena Thomas, Joseph Paul (morning), Latha Nair (evening).
* Each screen's counts must equal its list rows (dashboard tiles = board = lists).

## 3. Per-screen records
(Add here, with the screen code, every record set a screen introduces – task sheets TS-20261022-nn, inspections, discrepancies, OOO records, requests, log entries, key movements, VIP preparations.)

### HK-02 Room Status Board (2026-10-29)
* Features: 101, 102 accessible · 404 ↔ 406 connecting · 119, 219 smoking. VIP: 111 VIP 1 (Mueller), 504 VIP 1 (Dubois), 512 VIP 2 (Joshi), 517 VIP 3 (Menon).
* Flags: make-up room 211, 303 · green choice 108, 410 · rush 111 · queue 305, 505 · DND 208, 402, 504 · sleep-out 313 · turndown 111, 504, 512, 514, 515, 516, 517.
* Conditions: 302 twin made as king (22 Oct 07:30 → 23 Oct 12:00, Beena Thomas) · 206 baby cot (08:15 → 23:59) · 117 **hold** show room, sales visit 11:30 (09:00 → 13:00, Sunita Rao).
* Work orders: WO-2210 room 214 AC compressor (OOO until 26 Oct) · WO-2214 room 409 bathroom tap dripping · WO-2216 room 513 carpet shampoo drying (OOS until 16:00).
* Linen change due today: 107, 113, 114, 115, 202, 212, 218, 303, 304, 306, 310, 318, 402, 408, 409, 504, 506, 516.
* Being cleaned now (started): 111 Anitha P 09:31 · 118 Divya M 09:28 · 209 Mariamma Varghese · 308 · 418 · 502 Rani V 09:24.
* Bulk example (HK-P02): power cut on floor 2 09:20–09:35 → 203, 204, 206, 210, 215 set Vacant dirty; 209 (being cleaned) and 214 (OOO) skipped.
* Reassign example (HK-P18): 410 and 415 from Lissy George.

### HK-04 / HK-05 / HK-06 Task sheets (2026-10-29)
* TS-20261022-01 … -10 = morning sheets in the order Anitha P, Remya K, Divya M, Mariamma Varghese, Shiny Joseph, Jincy Mathew, Rekha S, Lissy George, Saritha K, Rani V; published 07:05 by Sunita Rao with the message “Fire drill at 11:00 – all attendants gather at the lobby.” Status: -06 Jincy Mathew Completed, the others In progress.
* TS-20261022-11 Leena D, evening turndown (111, 504, 512, 514, 515, 516, 517; 2.1 credits) – Draft, saved 09:30.
* TS-20261021-01 … -10 = yesterday, all Closed 15:20; -07 Rekha S shows a failed spot check (rework passed 10:34, 92 %), a refused service and a skipped room.
* Floor travel: Divya M, Mariamma Varghese, Rekha S, Lissy George +0.5 credit each (2 floors) → morning total 56.8 credits incl. 2.0 travel, average 5.7. Not on any sheet: 515, 516, 517 (no section).

### HK-08 / HK-09 inspections and HK-10 discrepancies (2026-10-29)
* Waiting for inspection: 210 (Mariamma Varghese 08:10, 92 min), 215 (08:55, 47 min), 315 (Rekha S 09:20, 22 min), 405 (09:30, 12 min). Inspection rule R2 full checklist c1 Standard room departure v2 (24 items, total weight 63). 210 pre-filled all pass (N2 N.A.) = 100 % passed; 315 draft 09:38 by Joseph Paul with T7 (critical) and T4 failed = 54 / 61 = 89 % → failed (critical) → rework by Rekha S. 308 still being cleaned (52 min).
* Discrepancies DS-20261022-01 313 Sleep (open), -02 207 Person count (open), -03 109 Status mismatch (resolved 08:55 Beena Thomas); 21 Oct: 412 Skip, 506 Person count (extra bed ₹1,500.00 + GST), 304 Sleep, 216 Status mismatch; 20 Oct: 118 Sleep → skip, balance ₹4,380.00; 407 Skip → sleeper; 209 Status mismatch. All resolved except the two open.

### HK-11 … HK-16 (2026-10-29)
* OOO / OOS: OOO-2026-031 214 Active (21 Oct 11:05 → 26 Oct 12:00, AC compressor, WO-2210 in progress, approved Meera Pillai) · OOS-2026-058 513 Active (08:30 → 16:00, carpet drying, WO-2216 completed) · OOS-2026-059 309 Scheduled 23 Oct 10:00–14:00 (deep clean) · OOO-2026-032 411 Scheduled 26–28 Oct (painting, WO-2219) · returned: 117 (14–17 Oct), 515, 402, 308 · cancelled: 516 renovation. Lost room-nights October 8.
* Guest service flags: DND 402 (since 21 Oct 09:15 → welfare check overdue), 504, 208 · make-up 211, 303 · refused 310 · service later 110 at 11:00 · green choice 108, 410 (₹200 F&B voucher) · sleeping 313 · double lock 506. Duty manager: Rahul Varma; security Biju S.
* Turndown tonight (TS-20261022-11 Leena D): 111, 504 (DND), 512, 514, 515, 516, 303 (guest request), 517 not required. Last night: 5 done, 1 refused (516), 1 DND (408), 1 not required.
* Queue: FK10006 Mr Ravi Kapoor → 505 (27 min, suggest 412 PDR ready), FK10091 Mr Srinivas Mehta → 305 (12 min, suggest 210 after inspection or 102), next FK10013 Mrs Athira Namboothiri → 517 (ETA 13:00).
* Public areas Thu 22 Oct: 61 tasks from 26 schedules; PA attendants Biju K, Satheesan (morning), Ajith M (evening), Prasad V (night); late lobby glass doors 09:00, missed porch 07:00, skipped gym 09:00 (yoga class).
* Forecast occupancy (used by HK-16 and HK-18): Fri 23 71 %, Sat 24 86 %, Sun 25 64 %, Mon 26 58 %, Tue 27 61 %, Wed 28 74 %, Thu 29 69 %.
* Deep clean jobs DC-1041 … DC-1053 (overdue 117 mattress, 310 bed base, 214 AC vents – skipped, lobby upholstery); projects PR-07, PR-08.
