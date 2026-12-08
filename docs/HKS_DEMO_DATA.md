# HKS demo data – one consistent story (brief A2)

> Every Housekeeping Setup screen uses exactly these records. They extend the Front Desk story (`docs/FD_DEMO_DATA.md`): same hotel, rooms, floors, business date and shell user. Counts on Setup Home (HKS-01) must equal the rows in the lists of HKS-02 … HKS-17. **Extend this file when a screen needs more records – never invent numbers inside a page.**

## 1. Fixed facts (reused)
| Item | Value |
|---|---|
| Hotel | The Aviv Kochi · 92 rooms: GDR 48, PDR 40, DLS 3, PRS 1 |
| Floors (FDS-03) | F1 101–119 (19) · F2 201–219 (19) · F3 301–319 (19) · F4 401–418 (18) · F5 501–517 (17) – block MAIN |
| Business date | **Thu 22 Oct 2026**, clock 09:42 |
| Shell user | Anita Menon (shown in the top bar). Setup owner in the HKS story: **Executive Housekeeper Sunita Rao**; approver Rooms Division Manager **Meera Pillai**; GM **Vikram Nair** |
| Room 214 | Out of order 19–26 Oct (AC compressor) – also in HK |

## 2. Sections (HKS-03) – 7 sections, 89 of 92 rooms placed
GM approval: about 12–14 rooms per section. Credits = sum of departure credits (GDR/PDR 1.0, DLS 2.0, PRS 3.0).

| Code | Name | Rooms | Count | Full-house credits | Supervisor | Status |
|---|---|---|---|---|---|---|
| S1 | Floor 1 east | 101–113 | 13 | 13.0 | Beena Thomas | Active |
| S2 | Floors 1–2 link | 114–119, 201–207 | 13 | 13.0 | Beena Thomas | Active |
| S3 | Floor 2 west | 208–219, 301 | 13 | 13.0 | Beena Thomas | Active |
| S4 | Floor 3 east | 302–314 | 13 | 13.0 | Joseph Paul | Active |
| S5 | Floors 3–4 link | 315–319, 401–408 | 13 | 13.0 | Joseph Paul | Active |
| S6 | Floor 4 west | 409–418, 501–503 | 13 | 13.0 | Joseph Paul | Active |
| S7 | Floor 5 | 504–514 | 11 | 12.0 (10 standard + suite 514) | Latha Nair | Active |

Home attendants (10 of the 11 attendants have a home section; Rani V has none): S1 Anitha P, Remya K · S2 Divya M · S3 Mariamma Varghese · S4 Shiny Joseph, Jincy Mathew · S5 Rekha S · S6 Lissy George, Sheeba T · S7 Saritha K (senior, suite 514). Supervisors as in the table. Total full-house credits 90.0.

Rooms not in any section: **515, 516 (Deluxe Suites) and 517 (Premium Suite)** → HKS-01 warning "3 rooms are not in any section". 13+13+13+13+13+13+11 = 89; 89 + 3 = 92. Suites belong with the senior attendants (GM approval) – the section for them is the pending item.
Credits: all sections S1–S6 hold only standard rooms (13 × 1.0 = 13.0); S7 = 10 × 1.0 + 2.0 (DLS 514) = 12.0.
Suites in the hotel (RSS-04): **DLS 514, 515, 516 · PRS 517** (all on floor 5).

## 3. Staff (HKS-04) – 26 housekeeping staff synced from HR
| Role | Count | Names (examples) |
|---|---|---|
| Executive housekeeper | 1 | Sunita Rao (inspection right) |
| Assistant housekeeper | 1 | Reshma Nair (inspection right) |
| Floor supervisor | 3 | Beena Thomas, Joseph Paul, Latha Nair (all with inspection right) |
| Senior attendant | 2 | Mariamma Varghese, Saritha K |
| Room attendant | 9 | Anitha P, Divya M, Shiny Joseph, Rekha S, Lissy George, Sheeba T, Remya K, Jincy Mathew, Rani V |
| PA attendant | 4 | Biju K, Satheesan, Ajith M, Prasad V |
| Houseman | 2 | Manoj T, Sabu P |
| Turndown attendant | 2 | Leena D, Asha R |
| Linen room attendant | 2 | Girija N, Mini C |
| **Total** | **26** | 11 attendants (9 room + 2 senior) all have a profile; 10 of them have a home section |

Employee numbers EMP-2001 … EMP-2026 in the order of the list on HKS-04 (`housekeeping-setup/hks-04-…/index.html`). Home sections / shifts: supervisors Beena Thomas S1 · M, Joseph Paul S4 · M, Latha Nair S7 · E; Sunita Rao and Reshma Nair shift G; Rani V has no home section and a personal limit of 10 credits (trainee); Prasad V is agency staff (Kochi Facility Services, contract to 31-03-2027). Default shifts: M 16, E 7, N 1, G 2 (= 26). Hotel phones 01–24 are given to the 24 staff with a mobile login. Shift colours: M #2F855A, E #2B6CB0, N #4A5568, G #B7791F, OFF #718096, LV #C05621; breaks 30 / 30 / 30 / 60 minutes.

Staff without mobile login (warning): **Jincy Mathew, Rani V** (2). Mobile app tested on one phone: **not yet**.
Shift codes (6): M 07:00–15:30 · E 15:00–23:30 · N 23:00–07:30 · G 09:00–18:00 · OFF · LV.

## 4. Task types and credits (HKS-05)
7 task types (priority order): 1 DEP Departure clean · 2 ARR Arrival check · 3 TCH Touch-up · 4 STY Stayover · 5 LCH Linen change · 6 DCL Deep clean · 7 TDN Turndown. Cleaning steps (HKS-13): DEP 14, ARR 6, TCH 4, STY 9, LCH 4, DCL 5, TDN 4 = **46**. Inspection checklist: DEP Standard room departure, ARR VIP check, STY Standard room stayover, the others by inspection rule.
Credits / minutes (1 credit ≈ 30 min; GM approval for DEP, STY, TCH, TDN):
| Room type | DEP | STY | TCH | ARR | DCL | TDN | LCH |
|---|---|---|---|---|---|---|---|
| GDR, PDR | 1.0 / 30 | 0.6 / 18 | 0.2 / 6 | 0.2 / 6 | 1.5 / 45 | 0.2 / 6 | 0.2 / 6 |
| DLS | 2.0 / 60 | 1.2 / 36 | 0.4 / 12 | 0.4 / 12 | 3.0 / 90 | 0.4 / 12 | 0.4 / 12 |
| PRS | not entered (warning on HKS-01, HKS-05) |||||||
Extra for VIP: DEP 0.5, STY 0.3, ARR 0.2, TDN 0.1, others 0. Extra bed / cot: DEP 0.2, STY 0.2, TDN 0.1. Linen change every 3 nights, towels on guest request, change on request On.
Full house of departures = 48 + 40 + 3 × 2.0 = **94.0** credits (PRS not counted) = 90.0 placed in sections (HKS-03) + suites 515 and 516 (4.0), which are not in a section yet. Preview Fri 23 Oct (sample forecast): morning 50.0 credits (DEP 11.0, STY 28.5, ARR 3.0, DCL 4.5, LCH 3.0), evening turndown 6.8; 7 attendants → about 7.1 each (max 16.0). Last saved 21 Oct 16:40 (DLS credits approved by Meera Pillai).

## 5. Other lists
| Area | Records |
|---|---|
| Status rules (HKS-02) | Saved 21 Oct 17:20 by Sunita Rao; inspection ON (departures, arrivals today, VIP rooms); night-audit rules set |
| Deep cleaning (HKS-06) | 10 jobs (frequency · minutes per room · out of service): mattress turning 90 · 20 · –, carpet shampoo 180 · 45 · 4 h (+ Corridors), curtain wash 180 · 30 · – (+ Banquet halls), upholstery shampoo 180 · 40 · 2 h (+ Lobby), grout & tile scrub 60 · 30 · 1 h, AC grill & vent 90 · 15 · – (with Engineering), light fittings & chandeliers 90 · 45 · 1 h (DLS, PRS + Lobby, Pre-function), window glass outside 90 · 20 · – (contractor Kochi Facade Care), balcony wash 120 · 25 · – (9 balcony rooms), bed base & headboard 180 · 20 · –. Room jobs a week 47.5 (rows) ≈ 47, about 20 h; first due dates from Fri 23 Oct 2026. Original list: mattress turning 90 d, carpet shampoo 180, curtain wash 180, upholstery shampoo 180, grout & tile scrub 60, AC grill & vent 90 (with Engineering), chandeliers/light fittings 90, window glass outside 90 (contractor), balcony wash 120, bed base & headboard 180 – cover all 92 rooms |
| Public areas (HKS-07) | 19 areas (FOH 8: Lobby, Front desk, Lifts, Corridors, Business centre, Gym, Spa, Staircases · F&B 4: Restaurant, Bar, Banquet halls, Pre-function · Washrooms 1 · Outdoor 3: Pool deck, Car park, Entrance and porch · BOH 3: Staff cafeteria, Locker rooms, BOH corridors); QR PA-QR-01…19, photo required for Lobby, Lifts, Restaurant, Banquet halls, Public washrooms, Pool deck; 26 schedules (see `tools/hks/builders/build_hks07.py`); Fri 23 Oct = 60 tasks: morning 44 / 14 h 45 (2 PA attendants), evening 15 / 6 h, night 1 / 0 h 30 |
| Inspection (HKS-08) | Checklists (id, items / critical): c1 Standard room departure v2 (24 / 4, GDR PDR · DEP), c2 Standard room stayover v1 (16 / 4), c3 Suite departure v1 (30 / 4, DLS only), c4 VIP check v1 (18 / 4, pass mark 90 pending approval), c5 Public area inspection v1 (12 / 2), c6 Standard room departure v3 Draft (25), c7 Standard room departure v1 Retired (22); items listed in `tools/hks/builders/build_hks08.py`; rules: R1 new joiners 100 %, R2 departures + arrivals today + VIP, R3 stayover spot check 20 %. Original line: 5 active checklists (Standard room departure, Standard room stayover, Suite departure, VIP check, Public area inspection) + 1 draft; pass mark 85 %; 3 inspection rules. **Premium Suite × Departure has no checklist → warning** |
| Room standards (HKS-09) | 4 room-type standards (44 lines: GDR 10, PDR 10, DLS 12, PRS 12 – see `tools/hks/builders/build_hks09.py`), VIP amenities (VIP1 welcome card + cookies; VIP2 + fruit basket; VIP3 + flowers, GM note, wine / juice pending GM approval = 2 / 3 / 6), 1 turndown rule (VIP1–3 + suites + on request, 18:00–21:00, list 17:00, chocolate + breakfast door-knob card) |
| Allocation (HKS-10) | Method **Mixed**; maximum **16 credits** per attendant; floor travel credit 0.5; max 2 floors per sheet |
| Codes & keys (HKS-11/12) | **36 codes in 6 lists** (status change reasons 5 [POWERCUT inactive], OOO / OOS reasons 9, room conditions 6, refused-service reasons 5, log categories 6, discrepancy outcomes 5; codes in `build_hks11.py`); **15 keys** (floor masters FM-F1…F5, section key cards SK-S1…S6, SK-S7A retired, SK-S7B, store key ST-01, linen room key LR-01; FM-F4 lost 18 Oct; FM-F5 available; 12 issued – holders in `build_hks12.py`) |
| Cleaning steps (HKS-13) | 46 steps: DEP 14, ARR 6, TCH 4, STY 9, LCH 4, DCL 5, TDN 4; 17 mandatory ticks, 10 count entries (see `build_hks13.py`) |
| Mobile (HKS-14) | **Not saved yet** – the screen shows the proposed values (all four features on, counts per room, occupancy checks 11:00 / 17:00, photos 90 days, offline queue 8 h, English + Malayalam, hotel devices only); test not done |
| Guest service (HKS-15) | DND check 14:00, welfare check after 24 h, service later until 18:00, green choice every 3rd night |
| Floor plans (HKS-16) | 5 floors, 0 uploaded (optional) |
| Alerts (HKS-17) | 8 alert rules set, escalation after 15 minutes, level 1–3 recipients in `build_hks17.py` (room over standard +50 %, VIP not ready 2 h before ETA, inspection waiting 30 min, guest waiting 15 min, DND after follow-up, discrepancy found, OOO ending today, request overdue) |

## 6. HKS-01 figures (must equal the lists above)
12 cards: **7 Complete** (Status rules, Deep cleaning, Public areas, Room standards, Allocation rules, Codes & keys, Alerts) · **4 Warning** (Sections, Staff & shifts, Task types & credits, Inspection checklists) · **1 Missing** (Mobile settings) → progress 7 of 12 = **58 %**.
Go-live checks: ✔ at least one supervisor with inspection right (5) · ✔ shift codes defined (6) · ✘ every room in a section (3 rooms missing) · ✘ every room type has credits and a checklist (Premium Suite) · ✘ mobile app tested on one phone.
Last validation: Thu 22 Oct 2026 09:30 by Sunita Rao – 4 warnings, 1 missing item.
Recently changed (settings audit): 22 Oct 09:12 Sunita Rao HKS-04 – profile of Rani V saved; 21 Oct 17:20 Sunita Rao HKS-02 – status rules saved; 21 Oct 16:40 Meera Pillai HKS-05 – credits for DLS approved; 21 Oct 15:05 Sunita Rao HKS-08 – pass mark kept at 85 %; 20 Oct 11:30 System Admin HKS-03 – section S7 created; 20 Oct 10:10 Sunita Rao HKS-09 – VIP 2 amenities saved.
