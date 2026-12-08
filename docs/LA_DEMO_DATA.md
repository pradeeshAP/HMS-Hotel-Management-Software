# LA demo data – Laundry Module (2026-10-31)

Business date **Thu 22 Oct 2026**, clock 09:42 (top bar). Laundry Manager **Ajay Menon**; laundry attendants Suma K, Bindu R, Shaji P; valets Arun V, Midhun S; linen room Leela M. Approvers: Executive Housekeeper Sunita Rao (discount > ₹500.00, extra linen), GM Vikram Nair (compensation above the limit), FOM Meera Pillai (late-charge write-off). Guests, rooms, folios and departures come from the Front Desk story (`docs/FD_DEMO_DATA.md`, seed `js/data/seed.js` for 2026-10-22); prices from LAS price list **PV-2026-01** (`docs/LAS_DEMO_DATA.md`); GST 18 % (CGST 9 + SGST 9), SAC 999711, charge code LND (LAS-04). Source of every LA page: the scratch builders `la_data.py` (archived with the builders).

## 1. Guest laundry orders (23)

| Order | Room | Guest · folio | Service | Picked up | Due | Pieces | Total incl. GST | Status | Note |
|---|---|---|---|---|---|---|---|---|---|
| LDY-20261022-001 | 517 PRMS | Mrs Maya Menon · FK10142 | Express | 22 Oct 07:05 | 22 Oct 11:05 | 4 | ₹1,292.10 | In process · Ironing | Departing today 12:00 – priority |
| LDY-20261022-002 | 107 GDLX | Mrs Jyoti Joshi · FK10002 | Pressing only | 22 Oct 07:10 | 22 Oct 09:10 | 4 | ₹448.40 | In process · Ironing | 32 min overdue |
| LDY-20261022-003 | 211 GDLX | Mr Marco Rossi · FK10170 | Regular | 22 Oct 07:30 | 23 Oct 18:00 | 14 | ₹1,593.00 | Received | Received 08:05 · counted by Suma K |
| LDY-20261022-004 | 504 PDLX | Dr Claire Dubois · FK10027 | Same-day | 22 Oct 07:45 | 22 Oct 19:00 | 4 | ₹1,017.74 | In process · Washing | Batch WB-20261022-06 on WE-03 |
| LDY-20261022-005 | 303 GDLX | Ms Charlotte Fraser · FK10031 | Express | 22 Oct 08:05 | 22 Oct 12:05 | 4 | ₹1,150.50 | In process · Quality check |  |
| LDY-20261022-006 | 113 GDLX | Mrs Isha Verma · FK10165 | Regular | 22 Oct 08:10 | 23 Oct 18:00 | 4 | ₹967.60 | Received | Received 08:40 · counted by Bindu R |
| LDY-20261022-007 | 208 GDLX | Ms Elsa Lindberg · FK10033 | Pressing only | 22 Oct 08:20 | 22 Oct 10:20 | 3 | ₹377.60 | Ready | Packed 09:35 with delivery slip (LA-O04) |
| LDY-20261022-008 | 410 PDLX | Mr Naveen Chatterjee · FK10109 | Same-day | 22 Oct 08:30 | 22 Oct 19:00 | ≈6 | – | Picked up | On the F4 pantry trolley – collection run 10:00 |
| LDY-20261022-009 | 101 GDLX | Mr Rohit Naidu · FK10082 | Regular | 22 Oct 08:40 | 24 Oct 10:00 | 4 | ₹613.60 | In process · Sorting | Due = dry-clean line (48 h, vendor) |
| LDY-20261022-010 | 402 PDLX | Mrs Kavita Singh · FK10048 | Regular | 22 Oct 08:55 | 23 Oct 18:00 | 3 | ₹1,014.80 | On hold | Silk saree is labelled ‘dry clean only’ – guest asked by phone 09:15 whether to dry clean (₹500.00) or return it unwashed |
| LDY-20261022-011 | 216 GDLX | Mrs Sindhu Warrier · FK10193 | Express | 22 Oct 09:05 | 22 Oct 13:05 | 4 | ₹1,168.20 | Received | Received 09:20 · counted by Suma K |
| LDY-20261022-012 | 506 PDLX | Dr Ayesha Chatterjee · FK10159 | Regular | 22 Oct 09:20 | 23 Oct 18:00 | ≈5 | – | Cancelled | Guest took the bag back before processing – no charge |
| LDY-20261022-013 | 313 PDLX | Ms Nandini Joshi · FK10106 | Express | 22 Oct 09:38 | 22 Oct 13:38 | ≈4 | – | Picked up | Express request from the front desk (FD-11) · valet Arun V on the way |
| LDY-20261021-005 | 304 GDLX | Mr Oliver Hughes · FK10143 | Regular | 21 Oct 08:50 | 22 Oct 18:00 | 8 | ₹1,416.00 | Ready | Packed 09:20 – ready early |
| LDY-20261021-007 | 409 PDLX | Mr Oliver Hughes · FK10200 | Regular | 21 Oct 09:30 | 22 Oct 18:00 | 9 | ₹1,050.20 | Out for delivery | With valet Midhun S since 09:36 |
| LDY-20261021-010 | 408 PDLX | Ms Lakshmi Mathew · FK10161 | Same-day | 21 Oct 08:20 | 21 Oct 19:00 | 4 | ₹1,298.00 | Delivered | Not posted: the folio routing sends room and tax to AC-012 and did not accept the laundry line – post to the guest window |
| LDY-20261021-012 | 515 DLXS | Mrs Rekha Kurup · FK10029 | Pressing only | 21 Oct 19:40 | 21 Oct 21:40 | 5 | ₹0.00 | Delivered | Not posted: complimentary ₹700.00 is above the Laundry Manager limit (₹500.00) – waiting for Sunita Rao (approval AP-LA-0007) |
| LDY-20261021-006 | 102 GDLX | Mr Ajay Reddy · FK10047 | Express | 21 Oct 07:40 | 21 Oct 11:40 | 3 | ₹849.60 | Delivered | Guest checked out before billing – late charge (2-day window, FOM permission) |
| LDY-20261020-014 | 411 PDLX | Mr Sanjay Joseph · FK10018 | Dry clean | 20 Oct 09:30 | 22 Oct 09:30 | 2 | ₹1,026.60 | Ready | Guest checked out 21 Oct 10:50 – courier to the guest; late charge |
| LDY-20261020-004 | 107 GDLX | Mrs Jyoti Joshi · FK10002 | Regular | 20 Oct 09:00 | 21 Oct 18:00 | 8 | ₹1,557.60 | Billed | POS check 4153 · 21 Oct 15:22 · window 2 |
| LDY-20261019-011 | 303 GDLX | Ms Charlotte Fraser · FK10031 | Regular | 19 Oct 09:40 | 20 Oct 18:00 | 6 | ₹1,345.20 | Billed | POS check 4395 · 20 Oct 18:52 · window 2 |
| LDY-20261018-006 | 217 GDLX | Ms Sindhu Rahman · FK10097 | Regular | 18 Oct 08:45 | 19 Oct 18:00 | 6 | ₹1,250.80 | Billed | POS check 4844 · 19 Oct 18:01 · window 2 |
| LDY-20261017-009 | 402 PDLX | Mrs Kavita Singh · FK10048 | Regular | 17 Oct 09:10 | 18 Oct 18:00 | 7 | ₹1,687.40 | Billed | POS check 4462 · 18 Oct 19:12 · window 2 |

Open orders **18** (all except Billed 4 and Cancelled 1). Billed orders are exactly the LND postings already on FD-08: FK10002 ₹1,557.60 (POS 4153), FK10031 ₹1,345.20 (POS 4395), FK10097 ₹1,250.80 (POS 4844), FK10048 ₹1,687.40 (POS 4462).
After-states: new pickup LDY-20261022-014 room 212 Mr Ethan Anderson (FK10162), BT-2214, Regular, ≈6 pieces (LA-P01 → LA-02 #picked-new); bag BT-2208 scanned at the laundry → LDY-20261022-008 Received (#received-008).

## 2. Damage claims

| Claim | Order | Item | Type | Settlement | Amount | Status | Note |
|---|---|---|---|---|---|---|---|
| LCL-2026-0031 | LDY-20261022-003 | Trousers | Pre-existing damage (noted at receipt) | No charge for the service | ₹0.00 | Open | Guest informed by phone 08:20 (Suma K) |
| LCL-2026-0030 | LDY-20261020-004 | Kurta | Damaged in process | Compensation | ₹2,500.00 | Open | Above the liability limit ₹1,800.00 (10 × ₹180.00) – GM approval requested (DA-03) |
| LCL-2026-0029 | LDY-20261019-011 | Blouse | Damaged in process | Repair | ₹0.00 | Settled | Guest accepted 20 Oct 19:00 |
| LCL-2026-0028 | LDY-20261018-006 | Dress | Lost | No charge for the service | ₹0.00 | Rejected | Item returned – no loss |

## 3. House linen exchange today (LEX-20261022-01 … 08)

| Exchange | Location | Time | Type | Brought by | Soiled in | Clean out | Note |
|---|---|---|---|---|---|---|---|
| LEX-20261022-01 | Floor pantry F1 | 07:05 | Exchange | Anitha P | 138 | 138 |  |
| LEX-20261022-02 | Floor pantry F2 | 07:20 | Exchange | Divya M | 124 | 124 |  |
| LEX-20261022-03 | Floor pantry F3 | 07:35 | Exchange | Shiny Joseph | 153 | 151 | Bath towel short 2 – clean stock at the laundry ran out; 2 to follow after batch WB-20261022-04 |
| LEX-20261022-04 | Floor pantry F4 | 07:50 | Exchange | Lissy George | 142 | 142 |  |
| LEX-20261022-05 | Floor pantry F5 | 08:05 | Exchange | Saritha K | 98 | 100 | Bathrobe +2 extra for the suites (VIP 517) – approved by Sunita Rao 08:10 |
| LEX-20261022-06 | Travancore Restaurant | 08:40 | Exchange | Joby F (F&B) | 144 | 144 |  |
| LEX-20261022-07 | Kitchen | 08:55 | Exchange | Chef Ramesh N | 54 | 54 |  |
| LEX-20261022-08 | Pool | 09:10 | Soiled received | Biju K | 36 | 30 | 6 pool towels short – clean towels issued at 15:00 after batch WB-20261022-05 |

Totals by item (soiled / stained-torn / clean): Bed sheet king 84 / 2 / 84 · Bed sheet single 20 / 0 / 20 · Duvet cover 26 / 0 / 26 · Pillow case 168 / 2 / 168 · Bath towel 118 / 4 / 116 · Hand towel 94 / 0 / 94 · Face towel 84 / 1 / 84 · Bath mat 50 / 0 / 50 · Bathrobe 11 / 0 / 13 · Table cloth 24 / 2 / 24 · Napkin 120 / 3 / 120 · Chef coat 14 / 0 / 14 · Kitchen duster 40 / 2 / 40 · Pool towel 36 / 1 / 30

## 4. Washing batches today

| Batch | Machine | Programme | kg | Items | Start | End | Result |
|---|---|---|---|---|---|---|---|
| WB-20261022-01 | WE-01 | P1 White cotton | 24.0 | Bed sheet king 14 · Pillow case 30 · Duvet cover 6 | 06:30 | 07:25 | OK |
| WB-20261022-02 | WE-04 | P5 F&B linen | 11.0 | Table cloth 12 · Napkin 60 | 06:45 | 07:45 | OK |
| WB-20261022-03 | WE-03 | P4 Delicates | 6.0 | Guest orders LDY-20261021-005, LDY-20261021-007 | 07:50 | 08:25 | OK |
| WB-20261022-04 | WE-01 | P1 White cotton | 24.5 | Bath towel 40 · Hand towel 30 · Bath mat 12 | 07:40 | 08:35 | Rewash needed (3 pieces) |
| WB-20261022-05 | WE-01 | P3 Heavily soiled | 22.0 | Pool towel 36 · Kitchen duster 20 | 09:05 | 10:15 (expected) | Running |
| WB-20261022-06 | WE-03 | P4 Delicates | 5.0 | Guest orders LDY-20261022-001, LDY-20261022-004 | 09:20 | 09:55 (expected) | Running |

## 5. Vendor challans

| Challan | Vendor | Date | Due back | Lines (sent / received / damaged) | Status | Note |
|---|---|---|---|---|---|---|
| LCH-2026-0411 | V-1021 Kochi Dry Cleaners | 22 Oct 2026 | 24 Oct 2026 | Trousers (LDY-20261022-009) 1/–/0 | Sent | Guest dry cleaning – Mr Rohit Naidu, room 101 |
| LCH-2026-0410 | V-1034 Sparkle Linen Services | 22 Oct 2026 | 23 Oct 2026 | Bed linen (mixed) – kg 60/–/0; Bath linen (mixed) – kg 35/–/0 | Sent | WE-02 is down – overflow sent out |
| LCH-2026-0409 | V-1034 Sparkle Linen Services | 21 Oct 2026 | 22 Oct 2026 | Bed linen (mixed) – kg 55/–/0; F&B linen – kg 18/–/0 | Sent | Due back today 16:00 |
| LCH-2026-0408 | V-1021 Kochi Dry Cleaners | 20 Oct 2026 | 22 Oct 2026 | Suit (2 pc) (LDY-20261020-014) 1/1/0; Tie (LDY-20261020-014) 1/1/0 | Received | Received 22 Oct 08:50 – tie included in the suit rate |
| LCH-2026-0407 | V-1034 Sparkle Linen Services | 19 Oct 2026 | 20 Oct 2026 | Napkin 120/118/0; Bath towel 60/59/1 | Part received | Overdue 2 days – 2 napkins and 1 bath towel not back, 1 towel torn |
| LCH-2026-0406 | V-1021 Kochi Dry Cleaners | 18 Oct 2026 | 20 Oct 2026 | Saree 2/2/0; Blazer 1/1/0 | Billed | Vendor bill KDC/26-27/1184 matched 21 Oct – sent to Accounts Payable |
| LCH-2026-0405 | V-1034 Sparkle Linen Services | 17 Oct 2026 | 18 Oct 2026 | Bed linen (mixed) – kg 48/48/0 | Closed | Bill SLS/1022 paid 20 Oct |

## 6. Machines today

| Machine | Type | Capacity | Status | Batches | kg | Hours | Downtime |
|---|---|---|---|---|---|---|---|
| WE-01 Washer-extractor 25 kg | Washer | 25 kg | Running | 3 | 70.5 | 2 h 27 min |  |
| WE-02 Washer-extractor 15 kg | Washer | 15 kg | Down | 0 | 0 | 0 h | Since 21 Oct 16:40 · door lock will not release · WO-2231 (Engineering, assigned Suresh K) |
| WE-03 Washer-extractor 8 kg (guest laundry) | Washer | 8 kg | Running | 2 | 11.0 | 0 h 57 min |  |
| WE-04 Washer-extractor 12 kg | Washer | 12 kg | Idle | 1 | 11.0 | 1 h 00 min |  |
| TD-01 Tumble dryer 35 kg | Dryer | 35 kg | Running | 2 | 48.5 | 1 h 47 min |  |
| TD-02 Tumble dryer 25 kg | Dryer | 25 kg | Idle | 1 | 11.0 | 0 h 40 min |  |
| FI-01 Flatwork ironer 3 m | Ironer | 60 kg / hour | Running | 1 | 24.0 | 0 h 50 min |  |
| SP-01 Steam press (utility) | Press | – | Idle | 0 | 0 | 0 h 35 min |  |
| SP-02 Form finisher (shirts) | Press | – | Running | 0 | 0 | 1 h 10 min |  |

## 7. Extra records

- Late charges (checked out before billing): LDY-20261021-006 room 102 Mr Ajay Reddy FK10047 ₹849.60; LDY-20261020-014 room 411 Mr Sanjay Joseph FK10018 ₹1,026.60 (suit + tie, back from Kochi Dry Cleaners on LCH-2026-0408).
- Delivered, not billed: LDY-20261021-010 room 408 (routing problem) ₹1,298.00; LDY-20261021-012 room 515 complimentary ₹700.00 waiting for Sunita Rao (AP-LA-0007).
- Production board: 11 cards – Received 011, 003, 006 · Sorting 009 · Washing 004 · Drying none · Ironing 002 (late), 001 · Quality check 005 · Packed 007, 21-005, 20-014.
- Uniform exchanges today (LA-09): UX-20261022-01 … 12 (22 soiled in, 23 clean out – Rani V got 1 extra within her entitlement; Fathima S's extra F&B shirt held for Sunita Rao, AP-LA-0009); torn tunic (Shiny Joseph) and burnt chef coat (Anil Kumar) to the uniform room. After-state UX-20261022-13 Remya K EMP-2009: tunic, trousers (damaged), apron 1 / 1 each.
- Machines run log (LA-10): dryers TD-01 07:30–08:15 (24 kg) and 08:40–09:45 (24.5 kg), TD-02 07:50–08:30 (11 kg), ironer FI-01 since 08:52 (24 kg), presses SP-01 08:30–09:05, SP-02 since 08:32. Downtime this month: WE-02 since 21 Oct 16:40 (WO-2231), TD-02 19 Oct 2 h 20 min (WO-2207), FI-01 16 Oct 50 min (WO-2188).
- Reports (LA-R01 … R09): guest sales 15–22 Oct ₹21,124.94 (20 orders, 106 pieces); on time 6 of 9 (67 %); cost per kg October 1–21 ₹54.70 (6,480 kg, total ₹3,54,480.00).
