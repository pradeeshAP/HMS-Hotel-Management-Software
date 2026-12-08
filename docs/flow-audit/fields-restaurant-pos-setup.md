# Setup fields of `restaurant-pos-setup` and how far each label travels


## rts-01-pos-setup-home

- **Show: All areas** [radio] → engineering-setup:1, front-desk-setup:1, housekeeping-setup:1, laundry-setup:1, linen-and-amenities-setup:1, lost-and-found-setup:1
- **Show: Warning** [radio] → NOWHERE
- **Show: Missing** [radio] → NOWHERE
- **Show: Complete** [radio] → NOWHERE
- **File *** [file] → hr-and-payroll:217, general-ledger:111, receivables-payables-and-banking:38, cost-control:32, integrations:28, user-and-access-management:24

## rts-02-outlets

Table columns: Outlet; Hours / meal periods; Charge codes; Liquor licence; Room posting; Default price level; Status

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, cost-control-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Outlet name *** [text] → front-desk-setup:1
- **Type *** [select] {Choose a type / Restaurant / Bar / IRD / Cafe / counter / Lounge} → hr-and-payroll:194, user-and-access-management:192, front-desk:51, general-ledger:43, purchase:36, front-desk-setup:26
- **Revenue centre / charge codes *** [select] {Charge codes of FDS-08 / TRV · Food 5 % / SFG · Food 5 % / BAR · Liquor – outside GST / IRD · Food 5 %} → NOWHERE
- **Licence no. and validity** [text] → NOWHERE
- **Default price level *** [select] {Normal / Room service / Happy hour / Staff / Member} → NOWHERE
- **Liquor licence** [checkbox] → minibar-setup:2, restaurant-pos-setup:1
- **Room posting allowed** [checkbox] → restaurant-pos:1
- **Hours / meal periods *** [textarea] → NOWHERE
- **Room posting allowed – Travancore Restaurant** [checkbox] → NOWHERE
- **Default price level – Travancore Restaurant** [select] {Normal / Room service / Happy hour / Staff / Member} → NOWHERE
- **Room posting allowed – Seafood Grill** [checkbox] → NOWHERE
- **Default price level – Seafood Grill** [select] {Normal / Room service / Happy hour / Staff / Member} → NOWHERE
- **Room posting allowed – Cochin Trade Bar** [checkbox] → NOWHERE
- **Default price level – Cochin Trade Bar** [select] {Normal / Room service / Happy hour / Staff / Member} → NOWHERE
- **Room posting allowed – In-room Dining** [checkbox] → NOWHERE
- **Default price level – In-room Dining** [select] {Normal / Room service / Happy hour / Staff / Member} → NOWHERE
- **Room posting allowed – Pool Café** [checkbox] → NOWHERE
- **Default price level – Pool Café** [select] {Normal / Room service / Happy hour / Staff / Member} → NOWHERE

## rts-03-menu-and-items

Table columns: Item; Veg / non-veg; Outlets; Price; Station / tax; Status; Edit; Breakfast · 5

- **Item code *** [text] = MN-194 → stores-setup:2, cost-control:1, linen-and-amenities:1, linen-and-amenities-setup:1
- **Category / sub-category *** [select] {Choose / Breakfast / Soups / Starters / Mains – Kerala / Mains – Indian / Mains – Continental / Breads / Rice / Desserts} → stores-setup:1
- **Sub-sub-category** [text] → minibar:3, linen-and-amenities-setup:2, stores-setup:2, minibar-setup:1, stores-and-inventory:1
- **Price – Normal (₹) *** [number] → NOWHERE
- **Tax class / HSN-SAC *** [select] {Restaurant service 5 % · SAC 996331 / Liquor – outside GST (KGST) · –} → NOWHERE
- **Station *** [select] {Kitchen station for the KOT / Hot kitchen / Tandoor / Cold kitchen / pastry / Grill / Bar / Beverage counter} → general-ledger:9, kitchen-display:9, user-and-access-management:7, front-desk:6, mis-and-budgeting:6, restaurant-pos:6
- **Recipe** [select] {No recipe yet / REC-194 · new / REC-095 · Breakfast buffet (non-resident) / REC-096 · Masala omelette / REC-097 · Idli and vada / REC-098 · Puttu and } → cost-control:25, user-and-access-management:6, cost-control-setup:2, analytics-and-reports:1, analytics-and-reports-setup:1, banquets-and-events-setup:1
- **Picture** [file] → minibar-setup:2, common:1
- **Veg** [radio] = V → banquets-and-events:7, cost-control:6, restaurant-pos:5, kitchen-display:4, reservation:4, stores-and-inventory:3
- **Non-veg** [radio] = N → banquets-and-events:4, banquets-and-events-setup:2, restaurant-pos-setup:2
- **Egg** [radio] = E → restaurant-pos:9, restaurant-pos-setup:3, kitchen-display:1, stores-setup:1
- **Travancore Restaurant** [checkbox] = Travancore Restaurant → general-ledger:98, restaurant-pos:18, front-desk:14, kitchen-display:7, lost-and-found:7, cost-control:6
- **Seafood Grill** [checkbox] = Seafood Grill → general-ledger:91, restaurant-pos:14, restaurant-pos-setup:8, kitchen-display:7, cost-control:6, front-desk:5
- **Cochin Trade Bar** [checkbox] = Cochin Trade Bar → general-ledger:93, restaurant-pos:14, restaurant-pos-setup:8, kitchen-display:7, cost-control:6, front-desk:4
- **In-room Dining** [checkbox] = In-room Dining → general-ledger:95, restaurant-pos:14, kitchen-display:9, restaurant-pos-setup:8, cost-control:6, front-desk:5
- **Nuts** [checkbox] = Nuts → minibar:11, minibar-setup:7, stores-setup:4, stores-and-inventory:3, tax-setup:2, cost-control:1
- **Gluten** [checkbox] = Gluten → cost-control:1, restaurant-pos-setup:1
- **Dairy** [checkbox] = Dairy → purchase-setup:3, stores-and-inventory:3, purchase:2, stores-setup:2, linen-and-amenities-setup:1, minibar-setup:1
- **Shellfish** [checkbox] = Shellfish → restaurant-pos-setup:1
- **Soy** [checkbox] = Soy → restaurant-pos-setup:1
- **Spice level** [checkbox] = Spice level → restaurant-pos-setup:1
- **Cooking level** [checkbox] = Cooking level → restaurant-pos-setup:2
- **Choice of side** [checkbox] = Choice of side → restaurant-pos-setup:1
- **Add-ons** [checkbox] = Add-ons → reservation:4, setup:4, restaurant-pos-setup:2, front-desk:1
- **Egg style** [checkbox] = Egg style → restaurant-pos:9, kitchen-display:1, restaurant-pos-setup:1
- **Milk choice** [checkbox] = Milk choice → restaurant-pos:6, restaurant-pos-setup:1
- **Available today (86)** [checkbox] → NOWHERE
- **From outlet *** [select] {Travancore Restaurant / Seafood Grill / Cochin Trade Bar / In-room Dining} → kitchen-display:1
- **To outlet *** [select] {Choose / Seafood Grill / Cochin Trade Bar / In-room Dining} → restaurant-pos:12, kitchen-display:4, cost-control:1, setup:1
- **Breakfast** [checkbox] = Breakfast → restaurant-pos:24, front-desk:18, reservation:11, front-desk-setup:6, kitchen-display:6, setup:6
- **Soups** [checkbox] = Soups → restaurant-pos:5, banquets-and-events:1, kitchen-display-setup:1, restaurant-pos-setup:1
- **Starters** [checkbox] = Starters → restaurant-pos:5, banquets-and-events:2, banquets-and-events-setup:2, kitchen-display-setup:1, restaurant-pos-setup:1
- **Mains – Kerala** [checkbox] = Mains – Kerala → restaurant-pos:5, kitchen-display-setup:1, restaurant-pos-setup:1
- **Mains – Indian** [checkbox] = Mains – Indian → restaurant-pos:5, kitchen-display-setup:1, restaurant-pos-setup:1
- **Mains – Continental** [checkbox] = Mains – Continental → restaurant-pos:5, kitchen-display-setup:1, restaurant-pos-setup:1
- **Breads** [checkbox] = Breads → restaurant-pos:5, banquets-and-events:2, banquets-and-events-setup:2, kitchen-display-setup:1, restaurant-pos-setup:1
- **Rice** [checkbox] = Rice → purchase:47, cost-control:25, setup:13, reservation:11, stores-and-inventory:9, banquets-and-events:7
- **Desserts** [checkbox] = Desserts → restaurant-pos:5, banquets-and-events:2, banquets-and-events-setup:2, kitchen-display-setup:1, restaurant-pos-setup:1

## rts-04-modifier-groups

Table columns: Modifier; Price ₹

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, cost-control-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Group *** [text] → user-and-access-management:199, hr-and-payroll:188, front-desk:21, reservation:17, setup:15, owner-app-and-multi-property:14
- **Min *** [number] = 1 → user-and-access-management:227, hr-and-payroll:200, general-ledger:98, front-desk:42, purchase:39, stores-and-inventory:32
- **Max *** [number] = 1 → front-desk-setup:11, housekeeping-setup:7, setup:7, front-desk:6, housekeeping:3, hr-and-payroll-setup:3
- **Mandatory** [checkbox] → front-desk-setup:7, restaurant-pos:5, front-desk:2, housekeeping-setup:1
- **Modifiers *** [textarea] = Parotta · 0 Appam · 0 Chapati  → restaurant-pos:7, restaurant-pos-setup:1
- **Modifier 1 of Spice level** [text] = Mild → NOWHERE
- **Price of Mild** [number] = 0 → NOWHERE
- **Modifier 2 of Spice level** [text] = Medium → NOWHERE
- **Price of Medium** [number] = 0 → NOWHERE
- **Modifier 3 of Spice level** [text] = Kerala hot → NOWHERE
- **Price of Kerala hot** [number] = 0 → NOWHERE
- **Modifier 1 of Cooking level** [text] = Medium rare → NOWHERE
- **Price of Medium rare** [number] = 0 → NOWHERE
- **Modifier 2 of Cooking level** [text] = Medium → NOWHERE
- **Modifier 3 of Cooking level** [text] = Well done → NOWHERE
- **Price of Well done** [number] = 0 → NOWHERE
- **Modifier 1 of Choice of side** [text] = Malabar parotta → NOWHERE
- **Price of Malabar parotta** [number] = 0 → NOWHERE
- **Modifier 2 of Choice of side** [text] = Appam → NOWHERE
- **Price of Appam** [number] = 0 → NOWHERE
- **Modifier 3 of Choice of side** [text] = Kerala matta rice → NOWHERE
- **Price of Kerala matta rice** [number] = 0 → NOWHERE
- **Modifier 4 of Choice of side** [text] = Ghee rice → NOWHERE
- **Price of Ghee rice** [number] = 60 → NOWHERE
- **Modifier 1 of Add-ons** [text] = Extra prawns → NOWHERE
- **Price of Extra prawns** [number] = 250 → NOWHERE
- **Modifier 2 of Add-ons** [text] = Extra cheese → NOWHERE
- **Price of Extra cheese** [number] = 60 → NOWHERE
- **Modifier 3 of Add-ons** [text] = Fried egg → NOWHERE
- **Price of Fried egg** [number] = 40 → NOWHERE
- **Modifier 1 of Egg style** [text] = Fried → NOWHERE
- **Price of Fried** [number] = 0 → NOWHERE
- **Modifier 2 of Egg style** [text] = Omelette → NOWHERE
- **Price of Omelette** [number] = 0 → NOWHERE
- **Modifier 3 of Egg style** [text] = Scrambled → NOWHERE
- **Price of Scrambled** [number] = 0 → NOWHERE
- **Modifier 4 of Egg style** [text] = Poached → NOWHERE
- **Price of Poached** [number] = 0 → NOWHERE
- **Modifier 1 of Milk choice** [text] = Regular → NOWHERE
- **Price of Regular** [number] = 0 → NOWHERE
- **Modifier 2 of Milk choice** [text] = Oat milk → NOWHERE
- **Price of Oat milk** [number] = 60 → NOWHERE
- **Modifier 3 of Milk choice** [text] = Almond milk → NOWHERE
- **Price of Almond milk** [number] = 80 → NOWHERE
- **Modifier 1 of Ice cream flavour** [text] = Vanilla → NOWHERE
- **Price of Vanilla** [number] = 0 → NOWHERE
- **Modifier 2 of Ice cream flavour** [text] = Chocolate → NOWHERE
- **Price of Chocolate** [number] = 0 → NOWHERE

## rts-05-price-levels-and-happy-hours

Table columns: Price level; Rule; Schedule; Outlets; Status

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, cost-control-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Price level *** [text] → user-and-access-management:3, restaurant-pos-setup:2, restaurant-pos:1
- **Schedule** [text] → engineering-and-maintenance:40, integrations:20, front-desk:18, receivables-payables-and-banking:15, restaurant-pos:12, laundry:10
- **Travancore Restaurant** [checkbox] = Travancore Restaurant → general-ledger:98, restaurant-pos:18, front-desk:14, kitchen-display:7, lost-and-found:7, cost-control:6
- **Seafood Grill** [checkbox] = Seafood Grill → general-ledger:91, restaurant-pos:14, restaurant-pos-setup:8, kitchen-display:7, cost-control:6, front-desk:5
- **Cochin Trade Bar** [checkbox] = Cochin Trade Bar → general-ledger:93, restaurant-pos:14, restaurant-pos-setup:8, kitchen-display:7, cost-control:6, front-desk:4
- **In-room Dining** [checkbox] = In-room Dining → general-ledger:95, restaurant-pos:14, kitchen-display:9, restaurant-pos-setup:8, cost-control:6, front-desk:5
- **Schedule of Normal** [text] = Always → NOWHERE
- **Schedule of Room service** [text] = Every day 11:00–06:30 → NOWHERE
- **Schedule of Happy hour** [text] = Mon–Fri 17:00–19:00 → NOWHERE
- **Schedule of Staff** [text] = Every day 15:00–17:00 → NOWHERE
- **Schedule of Member** [text] = Always → NOWHERE
- **Schedule of Festival** [text] = 1–15 Sep 12:00–15:00 → NOWHERE

## rts-06-sections-and-tables

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, cost-control-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Outlet *** [select] {Travancore Restaurant / Seafood Grill / Cochin Trade Bar / In-room Dining} → user-and-access-management:217, general-ledger:29, restaurant-pos:29, front-desk:12, restaurant-pos-setup:9, kitchen-display:7
- **Section *** [select] {Choose / Indoor / Outdoor – verandah / Outdoor – pool side / Bar counter / Lounge / Private dining} → hr-and-payroll:188, housekeeping:20, housekeeping-setup:9, front-desk:7, tax-and-compliance:6, front-desk-setup:5
- **Table no. *** [text] = T17 → NOWHERE
- **Seats *** [number] = 4 → restaurant-pos:1
- **Shape *** [select] {Square / Round / Rectangle / Stool} → banquets-and-events:2, banquets-and-events-setup:2

## rts-07-printers-and-kot-routing

Table columns: Printer; Type; Location; Connection; Last test; Test; Outlet · station; KDS screen; Backup printer; Terminal; Bill printer

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, cost-control-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Printer / device *** [text] = KP-05 → NOWHERE
- **Type *** [select] {Kitchen printer / Bar printer / Bill printer} → hr-and-payroll:194, user-and-access-management:192, front-desk:51, general-ledger:43, purchase:36, front-desk-setup:26
- **Location *** [text] → engineering-and-maintenance:54, lost-and-found:22, housekeeping-setup:10, user-and-access-management:10, housekeeping:9, front-desk:7
- **Connection *** [select] {Network / USB / Wi-Fi / Bluetooth} → integrations:29, front-desk-setup:3, setup:3, minibar-setup:1, revenue-management:1, revenue-management-setup:1
- **KDS screen** [select] {No screen / KDS-HOT / KDS-GRILL / KDS-PASTRY} → restaurant-pos:5, kitchen-display-setup:1, user-and-access-management:1
- **Printer** [select] {KP-01 / KP-02 / KP-03 / KP-04 / BP-01 / BL-TRV-1 / BL-TRV-2 / BL-SFG-1 / BL-BAR-1 / BL-IRD-1} → restaurant-pos:8, user-and-access-management:5, front-desk-setup:4, front-desk:3, housekeeping:2, kitchen-display-setup:2
- **Backup printer** [select] {KP-01 / KP-02 / KP-03 / KP-04 / BP-01 / BL-TRV-1 / BL-TRV-2 / BL-SFG-1 / BL-BAR-1 / BL-IRD-1} → restaurant-pos:5, kitchen-display-setup:2
- **Bill printer of POS-TRV-1** [select] {BL-TRV-1 / BL-TRV-2 / BL-SFG-1 / BL-BAR-1 / BL-IRD-1} → NOWHERE
- **Bill printer of POS-TRV-2** [select] {BL-TRV-1 / BL-TRV-2 / BL-SFG-1 / BL-BAR-1 / BL-IRD-1} → NOWHERE
- **Bill printer of POS-SFG-1** [select] {BL-TRV-1 / BL-TRV-2 / BL-SFG-1 / BL-BAR-1 / BL-IRD-1} → NOWHERE
- **Bill printer of POS-BAR-1** [select] {BL-TRV-1 / BL-TRV-2 / BL-SFG-1 / BL-BAR-1 / BL-IRD-1} → NOWHERE
- **Bill printer of POS-IRD-1** [select] {BL-TRV-1 / BL-TRV-2 / BL-SFG-1 / BL-BAR-1 / BL-IRD-1} → NOWHERE
- **Bill printer of POS-TRV-3** [select] {BL-TRV-1 / BL-TRV-2 / BL-SFG-1 / BL-BAR-1 / BL-IRD-1} → NOWHERE

## rts-08-discounts-and-complimentary

Table columns: Type; Kind; Applies to; Reason required; Status; Role; Up to

- **Kind of Guest goodwill** [select] {% / Amount / 100 %} → NOWHERE
- **Applies to – Guest goodwill** [select] {Bill / Food only / Beverage only} → NOWHERE
- **Reason required – Guest goodwill** [checkbox] → NOWHERE
- **Kind of Corporate** [select] {% / Amount / 100 %} → NOWHERE
- **Applies to – Corporate** [select] {Bill / Food only / Beverage only} → NOWHERE
- **Reason required – Corporate** [checkbox] → NOWHERE
- **Kind of Loyalty member (Aviv Club)** [select] {% / Amount / 100 %} → NOWHERE
- **Applies to – Loyalty member (Aviv Club)** [select] {Bill / Food only / Beverage only} → NOWHERE
- **Reason required – Loyalty member (Aviv Club)** [checkbox] → NOWHERE
- **Kind of Staff meal** [select] {% / Amount / 100 %} → NOWHERE
- **Applies to – Staff meal** [select] {Bill / Food only / Beverage only} → NOWHERE
- **Reason required – Staff meal** [checkbox] → NOWHERE
- **Kind of House use** [select] {% / Amount / 100 %} → NOWHERE
- **Applies to – House use** [select] {Bill / Food only / Beverage only} → NOWHERE
- **Reason required – House use** [checkbox] → NOWHERE
- **Kind of Management comp** [select] {% / Amount / 100 %} → NOWHERE
- **Applies to – Management comp** [select] {Bill / Food only / Beverage only} → NOWHERE
- **Reason required – Management comp** [checkbox] → NOWHERE
- **Kind of Happy hour** [select] {% / Amount / 100 %} → NOWHERE
- **Applies to – Happy hour** [select] {Bill / Food only / Beverage only} → NOWHERE
- **Reason required – Happy hour** [checkbox] → NOWHERE
- **Kind of Birthday dessert** [select] {% / Amount / 100 %} → NOWHERE
- **Applies to – Birthday dessert** [select] {Bill / Food only / Beverage only} → NOWHERE
- **Reason required – Birthday dessert** [checkbox] → NOWHERE
- **Limit of Captain** [text] = 10 % → NOWHERE
- **Limit of Outlet Manager** [text] = 20 % → NOWHERE
- **Limit of F&B Manager** [text] = 30 % → NOWHERE
- **Limit of GM** [text] = Any · complimentary bills → finance-setup:1

## rts-09-payment-modes-per-outlet

Table columns: Outlet; Cash; Card; UPI; Room posting; City ledger; Staff meal; House use; Voucher; Foreign currency; Card machine / UPI QR; Tips; Travancore Restaurant TRV

- **Travancore Restaurant – Cash** [checkbox] = Cash → NOWHERE
- **Travancore Restaurant – Card** [checkbox] = Card → NOWHERE
- **Travancore Restaurant – UPI** [checkbox] = UPI → NOWHERE
- **Travancore Restaurant – Room posting** [checkbox] = Room posting → NOWHERE
- **Travancore Restaurant – City ledger** [checkbox] = City ledger → NOWHERE
- **Travancore Restaurant – Staff meal** [checkbox] = Staff meal → NOWHERE
- **Travancore Restaurant – House use** [checkbox] = House use → NOWHERE
- **Travancore Restaurant – Voucher** [checkbox] = Voucher → NOWHERE
- **Travancore Restaurant – Foreign currency** [checkbox] = Foreign currency → NOWHERE
- **Tips allowed – Travancore Restaurant** [checkbox] → NOWHERE
- **Seafood Grill – Cash** [checkbox] = Cash → NOWHERE
- **Seafood Grill – Card** [checkbox] = Card → NOWHERE
- **Seafood Grill – UPI** [checkbox] = UPI → NOWHERE
- **Seafood Grill – Room posting** [checkbox] = Room posting → NOWHERE
- **Seafood Grill – City ledger** [checkbox] = City ledger → NOWHERE
- **Seafood Grill – Staff meal** [checkbox] = Staff meal → NOWHERE
- **Seafood Grill – House use** [checkbox] = House use → NOWHERE
- **Seafood Grill – Voucher** [checkbox] = Voucher → NOWHERE
- **Seafood Grill – Foreign currency** [checkbox] = Foreign currency → NOWHERE
- **Tips allowed – Seafood Grill** [checkbox] → NOWHERE
- **Cochin Trade Bar – Cash** [checkbox] = Cash → NOWHERE
- **Cochin Trade Bar – Card** [checkbox] = Card → NOWHERE
- **Cochin Trade Bar – UPI** [checkbox] = UPI → NOWHERE
- **Cochin Trade Bar – Room posting** [checkbox] = Room posting → NOWHERE
- **Cochin Trade Bar – City ledger** [checkbox] = City ledger → NOWHERE
- **Cochin Trade Bar – Staff meal** [checkbox] = Staff meal → NOWHERE
- **Cochin Trade Bar – House use** [checkbox] = House use → NOWHERE
- **Cochin Trade Bar – Voucher** [checkbox] = Voucher → NOWHERE
- **Cochin Trade Bar – Foreign currency** [checkbox] = Foreign currency → NOWHERE
- **Tips allowed – Cochin Trade Bar** [checkbox] → NOWHERE
- **In-room Dining – Cash** [checkbox] = Cash → NOWHERE
- **In-room Dining – Card** [checkbox] = Card → NOWHERE
- **In-room Dining – UPI** [checkbox] = UPI → NOWHERE
- **In-room Dining – Room posting** [checkbox] = Room posting → NOWHERE
- **In-room Dining – City ledger** [checkbox] = City ledger → NOWHERE
- **In-room Dining – Staff meal** [checkbox] = Staff meal → NOWHERE
- **In-room Dining – House use** [checkbox] = House use → NOWHERE
- **In-room Dining – Voucher** [checkbox] = Voucher → NOWHERE
- **In-room Dining – Foreign currency** [checkbox] = Foreign currency → NOWHERE
- **Tips allowed – In-room Dining** [checkbox] → NOWHERE
- **Pool Café – Cash** [checkbox] = Cash → NOWHERE
- **Pool Café – Card** [checkbox] = Card → NOWHERE
- **Pool Café – UPI** [checkbox] = UPI → NOWHERE
- **Pool Café – Room posting** [checkbox] = Room posting → NOWHERE
- **Pool Café – City ledger** [checkbox] = City ledger → NOWHERE
- **Pool Café – Staff meal** [checkbox] = Staff meal → NOWHERE
- **Pool Café – House use** [checkbox] = House use → NOWHERE
- **Pool Café – Voucher** [checkbox] = Voucher → NOWHERE
- **Pool Café – Foreign currency** [checkbox] = Foreign currency → NOWHERE
- **Tips allowed – Pool Café** [checkbox] → NOWHERE

## rts-10-bills-numbering-and-day-close

Table columns: Outlet; Series prefix; Next invoice; Opening float ₹

- **Invoice series of TRV** [text] = TRV/26-27/ → NOWHERE
- **Opening float of TRV** [number] = 5000 → NOWHERE
- **Invoice series of SFG** [text] = SFG/26-27/ → NOWHERE
- **Opening float of SFG** [number] = 3000 → NOWHERE
- **Invoice series of BAR** [text] = BAR/26-27/ → NOWHERE
- **Opening float of BAR** [number] = 3000 → NOWHERE
- **Invoice series of IRD** [text] = IRD/26-27/ → NOWHERE
- **Opening float of IRD** [number] = 2000 → NOWHERE
- **Invoice series of PCF** [text] = PCF/26-27/ → NOWHERE
- **Opening float of PCF** [number] = 2000 → NOWHERE
- **KOT numbering *** [text] = Station-YYMMDD-nnn → NOWHERE
- **Standard – hotel name, GSTIN, outlet, items, tax break-up, UPI QR, foo** [radio] = std → NOWHERE
- **Compact (bar)** [radio] = compact → common:1
- **Service charge** [checkbox] → restaurant-pos:15, laundry:3, laundry-setup:3, hr-and-payroll:1, hr-and-payroll-setup:1, restaurant-pos-setup:1
- **Packaging / tray charge (₹)** [number] = 50 → NOWHERE
- **Card batch tolerance (₹) *** [number] = 0 → NOWHERE
- **Day close time *** [time] = 02:00 → NOWHERE
- **E-bill by WhatsApp on request** [checkbox] → NOWHERE
- **Room posting for in-house guests with credit** [checkbox] → NOWHERE

## rts-o01-printed-menu-export
