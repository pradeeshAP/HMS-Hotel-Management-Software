# MB demo data – Minibar Module (2026-10-31)

Business date **Thu 22 Oct 2026**, clock 09:42. Minibar Manager **Rahul Varghese**; minibar attendants **Joby Thomas** (07:00–15:00, Cart A) and **Anoop K** (15:00–23:00, Cart B); front desk Sneha Joseph, Rahul Varma; FOM Meera Pillai; Cost Controller Thomas Kurian; GM Vikram Nair. Items, prices, layouts, rules from Minibar Setup (`docs/MBS_DEMO_DATA.md`); rooms from the HK board; guests, folios and departures from FD-07 (`docs/FD_DEMO_DATA.md`). Source: `../live screens_ARCHIVE/mb-builders-2026-10-31/` (`mb_data.py`).

## 1. Consumption lines (MB-03)

| Line | Room · guest · folio | Items | Counted | Status | Total | Posting / note |
|---|---|---|---|---|---|---|
| MBL-20261018-004 | 310 · Mr Prasad Patel · FK10103 | Soft drink × 1, Potato chips × 1 | 18 Oct 18:39 Anoop K (Daily) | Posted | ₹318.60 | 18 Oct 19:09 · posting 4860 |
| MBL-20261019-006 | 309 · Ms Nandini Reddy · FK10061 | Soft drink × 1, Banana chips × 1, Chocolate × 1 | 19 Oct 18:09 Anoop K (Daily) | Posted | ₹436.60 | 19 Oct 18:39 · posting 4188 |
| MBL-20261019-007 | 115 · Ms Isha Desai · FK10118 | Soft drink × 2, Fruit juice × 2, Cashew nuts × 1, Water × 3 (2 complimentary) | 19 Oct 18:46 Anoop K (Daily) | Posted | ₹920.40 | 19 Oct 19:16 · posting 4191 |
| MBL-20261020-003 | 408 · Ms Lakshmi Mathew · FK10161 | Noodles × 1, Sparkling water × 1, Potato chips × 1, Cashew nuts × 1, Chocolate × 1 | 20 Oct 17:25 Anoop K (Daily) | Posted | ₹920.40 | 20 Oct 17:55 · posting 4302 |
| MBL-20261020-005 | 205 · Ms Anna Schneider · FK10108 | Sparkling water × 2, Cashew nuts × 1, Potato chips × 1, Fruit juice × 1, Water × 3 (2 complimentary) | 20 Oct 18:44 Anoop K (Daily) | Posted | ₹1,026.60 | 20 Oct 19:14 · posting 4318 |
| MBL-20261020-006 | 208 · Ms Elsa Lindberg · FK10033 | Soft drink × 2, Fruit juice × 2, Cashew nuts × 1 | 20 Oct 19:59 Anoop K (Daily) | Posted | ₹849.60 | 20 Oct 20:29 · posting 4331 |
| MBL-20261021-002 | 303 · Ms Charlotte Fraser · FK10031 | Soft drink × 1, Cashew nuts × 1, Chocolate × 1 | 21 Oct 11:37 Joby Thomas (Daily) | Posted | ₹483.80 | 21 Oct 12:07 · posting 4402 |
| MBL-20261021-003 | 508 · Ms Sindhu Rahman · FK10097 | Soft drink × 1, Potato chips × 1, Chocolate × 1 | 21 Oct 12:41 Joby Thomas (Daily) | Posted | ₹460.20 | 21 Oct 13:11 · posting 4122 |
| MBL-20261021-004 | 115 · Ms Isha Desai · FK10118 | Sparkling water × 1, Noodles × 1, Fruit juice × 1, Cashew nuts × 1, Cookies × 1, Water × 3 (2 complimentary) | 21 Oct 15:04 Anoop K (Daily) | Posted | ₹991.20 | 21 Oct 15:34 · posted by Sneha Joseph at the desk |
| MBL-20261021-005 | 114 · Mrs Fatima Al Mansoori · FK10050 | Sparkling water × 2, Noodles × 1, Cashew nuts × 1, Fruit juice × 1 | 21 Oct 15:40 Anoop K (Daily) | Reversed | ₹1,003.00 | 21 Oct 16:10 · voided 16:40 (FD-P11), approved by Meera Pillai Counting error – the minibar of room 113 was counted; reversal counts against Anoop K |
| MBL-20261021-006 | 101 · Mr Rohit Naidu · FK10082 | Soft drink × 2, Noodles × 1, Potato chips × 1, Cashew nuts × 1 | 21 Oct 18:28 Anoop K (Daily) | Posted | ₹873.20 | 21 Oct 18:58 · posting 4451 |
| MBL-20261020-008 | 108 · Mr Ethan Anderson · FK10001 | Soft drink × 2, Potato chips × 1 | 20 Oct 10:15 Joby Thomas (Daily) | Late charge | ₹472.00 | 20 Oct 11:00 · late charge to the card on file (FD-P09) by Sneha Joseph Guest checked out 20 Oct 09:30 – folio FL-26-10001 closed |
| MBL-20261020-009 | 512 · Ms Divya Thomas · FK10155 | Chocolate × 1 | 20 Oct 12:30 Joby Thomas (Daily) | Written off | ₹141.60 | Written off 20 Oct 14:00 by Meera Pillai – below the recovery limit (₹200.00) Guest checked out 20 Oct 11:10 |
| MBL-20261021-009 | 411 · Mr Sanjay Joseph · FK10018 | Beer × 1, Potato chips × 1 | 21 Oct 11:30 Joby Thomas (Daily) | Failed | ₹515.20 | Not posted – folio FL-26-10018 closed at check-out 21 Oct 10:50 Willingdon Logistics LLP (company billing) – late charge window ends 23 Oct |
| MBL-20261022-001 | 104 · Mr Shibu Kurup · FK10058 | Soft drink × 1, Chocolate × 1 | 22 Oct 07:50 Joby Thomas (Daily) | Disputed | ₹295.00 | 22 Oct 08:20 · posting 4502 (MB-X01) Disputed at the desk 09:30 – the guest says the chocolate was already open (Sneha Joseph) |
| MBL-20261022-002 | 207 · Mr Amit Chatterjee · FK10104 | Fruit juice × 1, Cookies × 1 | 22 Oct 08:10 Joby Thomas (Departure) | Posted | ₹306.80 | 22 Oct 08:12 · Post now – departure check asked by the front desk (FD-14) |
| MBL-20261022-003 | 319 · Ms Remya Kurian · FK10102 | Beer × 2, Potato chips × 1 | 22 Oct 08:40 Joby Thomas (Departure) | Posted | ₹865.20 | 22 Oct 08:41 · Post now – departure check |
| MBL-20261022-004 | 517 · Mrs Maya Menon · FK10142 | Soft drink × 2 (complimentary), Cashew nuts × 1 (complimentary), Spirits miniature × 1 | 22 Oct 09:05 Joby Thomas (Departure) | Posted | ₹450.00 | 22 Oct 09:06 · Post now – departure check; suite welcome (CR-02) at ₹0.00 |
| MBL-20261022-005 | 504 · Dr Claire Dubois · FK10027 | Sparkling water × 1, Chocolate × 1 | 22 Oct 09:20 Joby Thomas (Daily) | Pending | ₹354.00 |  |
| MBL-20261022-006 | 313 · Ms Nandini Joshi · FK10106 | Soft drink × 2, Water × 2 (complimentary) | 22 Oct 09:25 Joby Thomas (Daily) | Pending | ₹306.80 |  |
| MBL-20261022-007 | 409 · Mr Oliver Hughes · FK10200 | Beer × 1, Cashew nuts × 1 | 22 Oct 09:32 Joby Thomas (Daily) | Pending | ₹538.80 |  |
| MBL-20261022-008 | 211 · Mr Marco Rossi · FK10170 | Fruit juice × 1, Banana chips × 1 | 22 Oct 09:38 Joby Thomas (Daily) | Pending | ₹318.60 |  |

After-states: MBL-20261022-009 room 402 Mrs Kavita Singh (FK10048) soft drink + cashew nuts ₹342.20 Pending until 10:12 (MB-P01 Save → MB-03 #counted); MBL-20261022-010 room 205 Ms Anna Schneider (FK10108) sparkling water + chocolate ₹354.00 posted 09:42 (Post now → #posted-now).

## 2. Rooms

91 rooms with a minibar (102 accessible – none). Departure rooms today: 205, 207, 216, 305, 316, 319, 404, 406, 415, 416, 503, 505, 517 (3 checked: 207, 319, 517). Zero checks today: 107 08:02, 108 08:06, 113 08:15, 201 08:24, 208 08:31, 301 08:52.

| Room | Flag | Reason | Until | By |
|---|---|---|---|---|
| 506 | Locked | Credit / no deposit | 24 Oct 2026 | Meera Pillai 21 Oct 20:15 |
| 318 | Locked | Credit / no deposit | 24 Oct 2026 | Meera Pillai 21 Oct 20:15 |
| 516 | Locked | Management | 25 Oct 2026 | Sneha Joseph 20 Oct 14:05 |
| 107 | Alcohol-free | Religious / dietary | 23 Oct 2026 | Rahul Varma 20 Oct 15:30 |
| 113 | Alcohol-free | Minor guests | 24 Oct 2026 | Sneha Joseph 20 Oct 16:10 |

Complimentary flags: 514 CR-02 Suite welcome, 515 CR-02 Suite welcome, 516 CR-02 Suite welcome, 517 CR-02 Suite welcome, 202 CR-04 Government dignitary, 306 CR-03 Owner / GM guest, 116 CR-08 Travel media, 108 CR-06 Aviv Club rate, 407 CR-06 Aviv Club rate, 416 CR-06 Aviv Club rate, 505 CR-06 Aviv Club rate; every room: water 2 per guest per day (CR-01).

## 3. Replenishment (MB-04)

| Room | Access | Items |
|---|---|---|
| 104 | Occupied | Soft drink × 1, Chocolate × 1 |
| 207 | Vacant dirty – guest left 08:30 | Fruit juice × 1, Cookies × 1 (done) |
| 319 | Vacant dirty – guest left 09:00 | Beer × 2, Potato chips × 1 (done) |
| 517 | Vacant dirty – next guest arrives today | Soft drink × 2, Cashew nuts × 1, Spirits miniature × 1 |
| 504 | Occupied · DND until 11:00 | Sparkling water × 1, Chocolate × 1 |
| 313 | Occupied | Soft drink × 2, Water × 2 |
| 409 | Occupied | Beer × 1, Cashew nuts × 1 |
| 211 | Occupied | Fruit juice × 1, Banana chips × 1 |
| 208 | Occupied · DND | Water × 2 |
| 301 | Occupied | Water × 2 |

## 4. Store (MB-05)

| Item | Cost | Price | Store | Cart A | Cart B | In rooms | Min / max |
|---|---|---|---|---|---|---|---|
| MI-01 Mineral water 500 ml | ₹18.00 | ₹60.00 | 318 | 24 | 0 | 184 | 240 / 600 |
| MI-02 Sparkling water 330 ml | ₹70.00 | ₹180.00 | 36 | 6 | 0 | 94 | 40 / 120 |
| MI-03 Soft drink can 330 ml | ₹45.00 | ₹130.00 | 186 | 18 | 0 | 183 | 120 / 360 |
| MI-04 Fruit juice 200 ml | ₹55.00 | ₹150.00 | 142 | 12 | 0 | 187 | 100 / 300 |
| MI-05 Energy drink 250 ml | ₹85.00 | ₹190.00 | 9 | 2 | 0 | 8 | 12 / 40 |
| MI-06 Beer can 330 ml | ₹160.00 | ₹350.00 | 96 | 8 | 0 | 181 | 60 / 180 |
| MI-07 Miniature spirits 50 ml | ₹210.00 | ₹450.00 | 22 | 2 | 0 | 15 | 12 / 40 |
| MI-08 Potato chips 52 g | ₹50.00 | ₹140.00 | 128 | 8 | 0 | 95 | 90 / 240 |
| MI-09 Salted cashew nuts 50 g | ₹75.00 | ₹160.00 | 117 | 8 | 0 | 93 | 90 / 240 |
| MI-10 Banana chips 100 g | ₹45.00 | ₹120.00 | 78 | 6 | 0 | 90 | 60 / 180 |
| MI-11 Chocolate bar 40 g | ₹50.00 | ₹120.00 | 102 | 8 | 0 | 93 | 90 / 240 |
| MI-12 Cookies 75 g | ₹40.00 | ₹110.00 | 96 | 6 | 0 | 91 | 90 / 240 |
| MI-13 Instant noodles cup | ₹65.00 | ₹180.00 | 58 | 4 | 0 | 95 | 40 / 120 |
| MI-14 Masala peanuts 50 g | ₹30.00 | no price | 0 | 0 | 0 | 4 | 30 / 90 |

Below minimum: Sparkling water, Energy drink, Masala peanuts. After-states: requisition MR-2026-0412; store issue SI-2026-0391 (water 120, soft drink 72, sparkling water 48, energy drink 24).

## 5. Expiry (MB-06)

| Batch | Item | Expiry | Days left | Location | Qty |
|---|---|---|---|---|---|
| CB-0710 | Chocolate bar 40 g | 20 Oct 2026 | -2 | Minibar store | 2 |
| FJ-0815 | Fruit juice 200 ml | 27 Oct 2026 | 5 | Cart A (floors 1–2) | 6 |
| FJ-0815 | Fruit juice 200 ml | 27 Oct 2026 | 5 | Minibar store | 18 |
| BC-0901 | Banana chips 100 g | 28 Oct 2026 | 6 | Rooms 101, 104, 108, 201, 203, 301 | 6 |
| BC-0901 | Banana chips 100 g | 28 Oct 2026 | 6 | Minibar store | 24 |
| CK-0712 | Cookies 75 g | 02 Nov 2026 | 11 | Minibar store | 30 |
| SD-0822 | Soft drink can 330 ml | 08 Nov 2026 | 17 | Rooms on floors 3–5 | 64 |
| PC-0820 | Potato chips 52 g | 15 Nov 2026 | 24 | Minibar store | 60 |

## 6. Counts

30 Sep 2026 count: −₹1,270.00 at cost (1.4 %), approved by Thomas Kurian 01 Oct. 22 Oct draft count: variance −₹568.00, 2 lines above 2 % need a reason.

