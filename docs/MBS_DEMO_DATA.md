# MBS demo data – Minibar Setup (2026-10-31)

Business date **Thu 22 Oct 2026**. Minibar Manager **Rahul Varghese** (F&B Controller, new person); Cost Controller **Thomas Kurian**; GM **Vikram Nair** approves prices and complimentary rules; System Administrator **Arjun Das**. Room types and counts from RSS-03 (GDLX 48, PDLX 40, DLXS 3, PRMS 1); VIP levels from RSS-18; rate plans / packages CLUB, COMP, PKG-AYUR (RSS-07) and ROMANCE (RSS-17); charge codes from FDS-08: **MB** Minibar (SAC 996331, GST 18 %) and **BAR** (liquor, outside GST). Source of every MBS page: `../live screens_ARCHIVE/mbs-builders-2026-10-31/` (`mbs_data.py`, `build_mbs.py`).

Prices are excluding tax. They agree with the minibar postings already on the Front Desk folios (FD-08, MB · Minibar): e.g. 2 soft drinks + 1 cashew nuts = ₹420.00 (HK-03 MB-1081 …); ₹270.00 = soft drink + chips → ₹318.60 with GST.

## 1. Items (MBS-02) – active price version MPV-2026-02

| Item | Name | Unit | Price | Store item | Charge code | Tax | Shelf life | Alcohol | Status | Store min / max (MBS-06) |
|---|---|---|---|---|---|---|---|---|---|---|
| MI-01 | Mineral water 500 ml | Bottle | ₹60.00 | ST-BEV-011 · Packaged drinking water 500 ml | MB | GST 18 % · HSN 2201 | 365 | No | Active | 240 / 600 |
| MI-02 | Sparkling water 330 ml | Bottle | ₹180.00 | ST-BEV-014 · Sparkling water 330 ml | MB | GST 18 % · HSN 2201 | 365 | No | Active | 40 / 120 |
| MI-03 | Soft drink can 330 ml | Can | ₹130.00 | ST-BEV-021 · Soft drink can 330 ml (cola / lemon) | MB | GST 18 % · HSN 2202 | 270 | No | Active | 120 / 360 |
| MI-04 | Fruit juice 200 ml | Pack | ₹150.00 | ST-BEV-031 · Fruit juice tetra pack 200 ml | MB | GST 18 % · HSN 2009 | 180 | No | Active | 100 / 300 |
| MI-05 | Energy drink 250 ml | Can | ₹190.00 | ST-BEV-041 · Energy drink can 250 ml | MB | GST 18 % · HSN 2202 | 365 | No | Active | 12 / 40 |
| MI-06 | Beer can 330 ml | Can | ₹350.00 | ST-LIQ-101 · Beer can 330 ml (lager) | BAR | Liquor – state excise, outside GST | 180 | Yes | Active | 60 / 180 |
| MI-07 | Miniature spirits 50 ml | Bottle | ₹450.00 | ST-LIQ-111 · Whisky miniature 50 ml | BAR | Liquor – state excise, outside GST | – | Yes | Active | 12 / 40 |
| MI-08 | Potato chips 52 g | Pack | ₹140.00 | ST-SNK-201 · Potato chips 52 g | MB | GST 18 % · HSN 2005 | 120 | No | Active | 90 / 240 |
| MI-09 | Salted cashew nuts 50 g | Pack | ₹160.00 | ST-SNK-211 · Cashew nuts salted 50 g | MB | GST 18 % · HSN 2008 | 180 | No | Active | 90 / 240 |
| MI-10 | Banana chips 100 g | Pack | ₹120.00 | ST-SNK-221 · Kerala banana chips 100 g | MB | GST 18 % · HSN 2008 | 60 | No | Active | 60 / 180 |
| MI-11 | Chocolate bar 40 g | Bar | ₹120.00 | ST-SNK-231 · Milk chocolate bar 40 g | MB | GST 18 % · HSN 1806 | 270 | No | Active | 90 / 240 |
| MI-12 | Cookies 75 g | Pack | ₹110.00 | ST-SNK-241 · Butter cookies 75 g | MB | GST 18 % · HSN 1905 | 180 | No | Active | 90 / 240 |
| MI-13 | Instant noodles cup | Pack | ₹180.00 | ST-SNK-251 · Instant noodles cup 70 g | MB | GST 18 % · HSN 1902 | 240 | No | Active | 40 / 120 |
| MI-14 | Masala peanuts 50 g | Pack | **no price** | ST-SNK-261 · Masala peanuts 50 g | MB | GST 18 % · HSN 2008 | 120 | No | Active | 30 / 90 |
| MI-15 | Premium dark chocolate 100 g | Bar | ₹280.00 | ST-SNK-235 · Dark chocolate 100 g | MB | GST 18 % · HSN 1806 | 270 | No | Inactive | 0 / 0 |

After-state: **MI-16 Trail mix 50 g** (ST-SNK-271, Pack, MB, ₹170.00 in draft MPV-2027-01, shelf life 120 days) – MBS-02 `#added`.

## 2. Price versions

| Version | Valid from | Status | Approval | Change |
|---|---|---|---|---|
| MPV-2025-01 | 01 Apr 2025 | Superseded | Approved by Vikram Nair 20 Mar 2025 | Replaced by MPV-2026-02 on 01 Apr 2026 |
| MPV-2026-02 | 01 Apr 2026 | Active | Approved by Vikram Nair 25 Mar 2026 | 13 priced items · switched on by MBS-X02 |
| MPV-2026-03 | 01 Nov 2026 | Approved | Approved by Vikram Nair 18 Oct 2026 | Soft drink ₹130 → ₹140, fruit juice ₹150 → ₹160 – switches on 01 Nov |
| MPV-2026-04 | 15 Nov 2026 | Pending approval | Sent to Vikram Nair 21 Oct 2026 16:10 | Adds masala peanuts ₹150; beer ₹350 → ₹375 |
| MPV-2027-01 | 01 Jan 2027 | Draft | Being prepared by Rahul Varghese | New-year review – nothing changed yet |

After-state: **{NEW_VERSION}** (copy of MPV-2026-02, valid from 01 Feb 2027) sent to the GM – MBS-02 `#pending` → RS-20 approvals (DA-03 not built).

## 3. Layouts (MBS-03)

| Layout | Room types | Rooms without minibar | Lines (item × par, shelf) | Picture |
|---|---|---|---|---|
| L-01 Standard | GDLX, PDLX | 102 (accessible – fridge kept for medicines) | Mineral water 500 ml × 2 (Door – top); Soft drink can 330 ml × 2 (Shelf 1); Fruit juice 200 ml × 2 (Shelf 1); Sparkling water 330 ml × 1 (Door – middle); Beer can 330 ml × 2 (Shelf 2); Potato chips 52 g × 1 (Tray); Salted cashew nuts 50 g × 1 (Tray); Banana chips 100 g × 1 (Tray); Chocolate bar 40 g × 1 (Tray); Cookies 75 g × 1 (Tray); Instant noodles cup × 1 (Top of fridge) | Photo taken 12 Oct 2026 – room 305 |
| L-02 Suite | DLXS, PRMS | – | Mineral water 500 ml × 4 (Door – top); Soft drink can 330 ml × 3 (Shelf 1); Fruit juice 200 ml × 3 (Shelf 1); Sparkling water 330 ml × 2 (Door – middle); Energy drink 250 ml × 2 (Door – middle); Beer can 330 ml × 3 (Shelf 2); Miniature spirits 50 ml × 4 (Shelf 2); Potato chips 52 g × 2 (Tray); Salted cashew nuts 50 g × 2 (Tray); Banana chips 100 g × 1 (Tray); Chocolate bar 40 g × 2 (Tray); Cookies 75 g × 1 (Tray); Masala peanuts 50 g × 1 (Tray); Instant noodles cup × 2 (Top of fridge) | Photo taken 12 Oct 2026 – suite 517 |
| L-03 Alcohol-free | GDLX, PDLX, DLXS, PRMS | – | Mineral water 500 ml × 2 (Door – top); Soft drink can 330 ml × 3 (Shelf 1); Fruit juice 200 ml × 3 (Shelf 1); Sparkling water 330 ml × 1 (Door – middle); Potato chips 52 g × 1 (Tray); Salted cashew nuts 50 g × 1 (Tray); Banana chips 100 g × 1 (Tray); Chocolate bar 40 g × 1 (Tray); Cookies 75 g × 1 (Tray); Instant noodles cup × 1 (Top of fridge) | No photo yet |

91 of 92 rooms have a minibar (accessible room 102 has none). Alcohol-free (L-03) is used instead of the room type layout when MBS-07 or the front desk sets a room alcohol-free. After-states: L-04 Club floor (PDLX; water 2, soft drink 2, juice 2, chocolate 2) `#added`; L-04 copies `#copied-l-01/02/03`.

## 4. Complimentary rules (MBS-05)

| Rule | Name | Applies to | Items | Valid | Status |
|---|---|---|---|---|---|
| CR-01 | Drinking water for every guest | All room types | Mineral water 500 ml × 2 per guest per day | Always | Active |
| CR-02 | Suite welcome | Room types DLXS, PRMS | Soft drink can 330 ml × 2 per stay; Fruit juice 200 ml × 2 per stay; Salted cashew nuts 50 g × 1 per stay | Always | Active |
| CR-03 | Owner / General Manager guest | VIP level: Owner / General Manager guest | Soft drink can 330 ml × 3 per stay; Fruit juice 200 ml × 3 per stay; Potato chips 52 g × 2 per stay; Chocolate bar 40 g × 2 per stay; Cookies 75 g × 2 per stay | Always | Active |
| CR-04 | Government dignitary | VIP level: Government dignitary | Soft drink can 330 ml × 2 per stay; Fruit juice 200 ml × 2 per stay; Cookies 75 g × 1 per stay | Always | Active |
| CR-05 | Repeat guest welcome | VIP level: Repeat guest (5+ stays) | Banana chips 100 g × 1 per stay; Cookies 75 g × 1 per stay | Always | Active |
| CR-06 | Aviv Club rate | Rate plan CLUB | Soft drink can 330 ml × 2 per day; Chocolate bar 40 g × 1 per stay | Always | Active |
| CR-07 | Ayurveda package | Package PKG-AYUR | Fruit juice 200 ml × 2 per day; Sparkling water 330 ml × 1 per day | Always | Active |
| CR-08 | Travel media / influencer | VIP level: Travel media / influencer | Potato chips 52 g × 1 per stay; Banana chips 100 g × 1 per stay; Chocolate bar 40 g × 1 per stay | until 31 Dec 2026 | Active |
| CR-09 | Romance package | Package ROMANCE | Sparkling water 330 ml × 2 per stay; Chocolate bar 40 g × 2 per stay | 01 Nov 2026 – 28 Feb 2027 | Pending approval |
| CR-10 | Onam welcome 2026 | All room types | Banana chips 100 g × 1 per stay | 25 Aug – 15 Sep 2026 | Expired |

After-state: CR-11 Honeymoon suite welcome (DLXS, PRMS, ROMANCE; sparkling water 2, chocolate 2 per stay; 01 Nov 2026 – 31 Mar 2027) – Pending approval, `#added`.

## 5. Settings

| Screen | Values |
|---|---|
| MBS-04 Posting & late charges | Grace period 30 min · departure check required On · post on departure check On · damaged / opened item: Charge · late charge window 2 days · methods card on file, company billing, payment link · write-off without approval ₹200.00 (was ₹150.00 until 14 Oct) |
| MBS-06 Stock & count | Min / max per item (table above) · expiry warning 7 days · count Monthly (next Sat 31 Oct 2026) · variance tolerance 2 % · saved 09 Oct by Thomas Kurian |
| MBS-07 Locks & sensors | Auto-lock Off · auto alcohol-free (under 25 / minors only) Off · sensor minibars Off (later phase, GM approval §6) · disable sensor charges after check-out On · test after-state: endpoint answered 0.4 s, 0 minibars |

## 6. MBS-01 status

3 Complete (posting, stock, locks), 3 Warning (items: MI-14 without price + MPV-2026-04 pending; layouts: Suite holds MI-14; complimentary: CR-09 pending) = 50 %. Go-live checks 3 of 5 (fail: BR-01 price of MI-14, CR-09 not approved). Recent changes (MBS-X03): 21 Oct 16:10 MPV-2026-04 sent · 20 Oct 11:25 CR-09 added · 18 Oct 15:40 MPV-2026-03 approved · 14 Oct 10:05 write-off ₹150 → ₹200 · 12 Oct 09:20 layout photos.
