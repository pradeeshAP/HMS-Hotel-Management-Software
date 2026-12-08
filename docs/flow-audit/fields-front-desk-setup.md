# Setup fields of `front-desk-setup` and how far each label travels


## fds-01-front-desk-setup-home

- **Show: All areas** [radio] → engineering-setup:1, housekeeping-setup:1, laundry-setup:1, linen-and-amenities-setup:1, lost-and-found-setup:1, minibar-setup:1
- **Show: Needs attention** [radio] → NOWHERE
- **Show: Not started** [radio] → NOWHERE
- **Show: Done** [radio] → NOWHERE

## fds-02-room-status-settings

Table columns: Code · name Code · name; Colour · icon Colour · icon; Sellable Sellable; Assignable at check-in Assignable at check-in; Counts as occupied Counts as occupied; Set by Set by; Status; When When; User User; Setting; Old → new Old → new; Note Note

- **Inspection required before Ready** [checkbox] → NOWHERE
- **Vacant Inspected** [checkbox] = Vacant Inspected → housekeeping:12, front-desk:3, housekeeping-setup:1, minibar:1
- **Vacant Clean** [checkbox] = Vacant Clean → housekeeping:8, front-desk:3, analytics-and-reports:2, dashboards-and-approvals:2, housekeeping-setup:2, minibar:1
- **Set Vacant Dirty at check-out** [checkbox] → NOWHERE
- **Set Occupied Dirty at night audit** [checkbox] → NOWHERE
- **Out of order needs approval** [checkbox] → front-desk:1
- **Out of order reason mandatory** [checkbox] → NOWHERE
- **Front Office Manager** [checkbox] = Front Office Manager → front-desk:21, dashboards-and-approvals:14, front-desk-setup:14, reservation:9, setup:8, hr-and-payroll:4
- **Exec. Housekeeper** [checkbox] = Exec. Housekeeper → NOWHERE
- **Engineering** [checkbox] = Engineering → user-and-access-management:218, hr-and-payroll:204, engineering-and-maintenance:73, purchase:55, stores-and-inventory:23, engineering-setup:14
- **Discrepancy check** [checkbox] → housekeeping:1
- **Show DND / Sleep-out / Skipper badges** [checkbox] → NOWHERE
- **Sort by Code · name, lowest or A first** [radio] → front-desk-setup:3, housekeeping-setup:2
- **Sort by Code · name, highest or Z first** [radio] → front-desk-setup:3, housekeeping-setup:2
- **Sort by Colour · icon, lowest or A first** [radio] → NOWHERE
- **Sort by Colour · icon, highest or Z first** [radio] → NOWHERE
- **Sort by Sellable, lowest or A first** [radio] → NOWHERE
- **Sort by Sellable, highest or Z first** [radio] → NOWHERE
- **Sort by Assignable at check-in, lowest or A first** [radio] → NOWHERE
- **Sort by Assignable at check-in, highest or Z first** [radio] → NOWHERE
- **Sort by Counts as occupied, lowest or A first** [radio] → NOWHERE
- **Sort by Counts as occupied, highest or Z first** [radio] → NOWHERE
- **Sort by Set by, lowest or A first** [radio] → NOWHERE
- **Sort by Set by, highest or Z first** [radio] → NOWHERE
- **Rows per page 10 15 20 25 30** [select] {10 / 15 / 20 / 25 / 30} → front-desk:61, setup:18, front-desk-setup:17, reservation:11, housekeeping-setup:9, common:1
- **1** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:141, front-desk:102, stores-and-inventory:93, engineering-and-maintenance:73
- **2** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:141, front-desk:102, stores-and-inventory:93, engineering-and-maintenance:73
- **Short label *** [text] = VC → NOWHERE
- **Ready** [radio] = ready → front-desk:44, lost-and-found:30, front-desk-setup:20, reservation:11, setup:10, housekeeping-setup:9
- **Dirty** [radio] = dirty → housekeeping:16, front-desk:15, front-desk-setup:7, dashboards-and-approvals:4, minibar:3, reservation:3
- **Occupied** [radio] = occupied → mis-and-budgeting:19, housekeeping:15, front-desk:12, engineering-and-maintenance:6, reservation:5, linen-and-amenities:4
- **Out of order** [radio] = ooo → housekeeping:15, user-and-access-management:13, engineering-and-maintenance:10, front-desk:10, reservation:7, analytics-and-reports:6
- **Waiting** [radio] = tentative → stores-and-inventory:15, purchase:13, dashboards-and-approvals:12, engineering-and-maintenance:12, front-desk:11, laundry:9
- **Problem** [radio] = cancelled → engineering-and-maintenance:29, user-and-access-management:3, engineering-setup:2, front-desk:2, front-desk-setup:2, housekeeping:2
- **VIP** [radio] = vip → front-desk:27, housekeeping:20, housekeeping-setup:15, user-and-access-management:14, reservation:12, restaurant-pos:10
- **Icon *** [select] {check-circle / shield-check / broom / user / wrench / pause / lock / moon / x-circle / alert} → lost-and-found:7, housekeeping:4, common:1, front-desk-setup:1, revenue-management:1
- **Sellable** [checkbox] → front-desk:3, revenue-management:3, setup:3, restaurant-pos-setup:2, housekeeping-setup:1, reservation:1
- **Assignable at check-in** [checkbox] → NOWHERE
- **Counts as occupied** [checkbox] → NOWHERE
- **Needs reason** [checkbox] → front-desk-setup:1
- **Needs approval** [checkbox] → user-and-access-management:150, reservation:6, front-desk:4, housekeeping-setup:4, setup:3, banquets-and-events:1
- **Needs date range** [checkbox] → NOWHERE
- **Housekeeping supervisor** [checkbox] = Housekeeping supervisor → engineering-and-maintenance:1, front-desk:1, linen-and-amenities-setup:1
- **Front Desk Agent** [checkbox] = Front Desk Agent → user-and-access-management:218, front-desk:2, front-desk-setup:1, minibar:1
- **System** [checkbox] = System → user-and-access-management:222, hr-and-payroll:195, stores-and-inventory:64, purchase:49, mis-and-budgeting:31, front-desk-setup:29
- **Sort order** [number] = 1 → housekeeping-setup:2, laundry-setup:1
- **Sort by When, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by When, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by User, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by User, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by Old → new, lowest or A first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Old → new, highest or Z first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Note, lowest or A first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1
- **Sort by Note, highest or Z first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1
- **Rows All rows Active only Inactive only** [select] {All rows / Active only / Inactive only} → front-desk-setup:10
- **Changed Any time In the last 7 days In the last 30 days Since the last** [select] {Any time / In the last 7 days / In the last 30 days / Since the last export} → front-desk-setup:10
- **Columns As shown on screen All columns** [select] {As shown on screen / All columns} → front-desk-setup:10, reservation:1, setup:1
- **Format Excel (.xlsx) CSV PDF** [select] {Excel (.xlsx) / CSV / PDF} → NOWHERE

## fds-03-room-features-floors-blocks

Table columns: Code Code; Name Name; Block; Floor no. Floor no.; Rooms Rooms; Status; Code; Name; Floors; Rooms; Category Category; Shown to guest Shown to guest; Upsell / night; Beds; Max extra beds; When When; User User; Setting; Old → new Old → new; Note Note

- **Floors** [radio] → housekeeping:14, engineering-and-maintenance:11, housekeeping-setup:8, user-and-access-management:8, engineering-setup:6, minibar:5
- **Blocks / Wings** [radio] → NOWHERE
- **Features** [radio] → setup:4, user-and-access-management:4, front-desk-setup:2, front-desk:1, housekeeping:1, housekeeping-setup:1
- **Bed types** [radio] → front-desk-setup:2, linen-and-amenities-setup:1, setup:1
- **Sort by Code, lowest or A first** [radio] → setup:10, front-desk:1, general-ledger-setup:1, housekeeping-setup:1, property-administration:1, reservation:1
- **Sort by Code, highest or Z first** [radio] → setup:10, front-desk:1, general-ledger-setup:1, housekeeping-setup:1, property-administration:1, reservation:1
- **Sort by Name, lowest or A first** [radio] → setup:3, reservation:2, common:1, front-desk:1, user-and-access-management:1
- **Sort by Name, highest or Z first** [radio] → setup:3, reservation:2, common:1, front-desk:1, user-and-access-management:1
- **Sort by Floor no., lowest or A first** [radio] → NOWHERE
- **Sort by Floor no., highest or Z first** [radio] → NOWHERE
- **Sort by Rooms, lowest or A first** [radio] → reservation:6, housekeeping:3, front-desk:2, housekeeping-setup:2, property-administration:1, setup:1
- **Sort by Rooms, highest or Z first** [radio] → reservation:6, housekeeping:3, front-desk:2, housekeeping-setup:2, property-administration:1, setup:1
- **Rows per page 10 15 20 25 30** [select] {10 / 15 / 20 / 25 / 30} → front-desk:61, setup:18, front-desk-setup:17, reservation:11, housekeeping-setup:9, common:1
- **1** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:141, front-desk:102, stores-and-inventory:93, engineering-and-maintenance:73
- **Sort by Category, lowest or A first** [radio] → front-desk:3, front-desk-setup:3, setup:1
- **Sort by Category, highest or Z first** [radio] → front-desk:3, front-desk-setup:3, setup:1
- **Sort by Shown to guest, lowest or A first** [radio] → NOWHERE
- **Sort by Shown to guest, highest or Z first** [radio] → NOWHERE
- **Block (for floor)** [select] {Main building} → front-desk:20, front-desk-setup:11, banquets-and-events:8, reservation:8, user-and-access-management:7, engineering-and-maintenance:6
- **Floor number / sequence *** [number] = 1 → NOWHERE
- **Icon** [select] {bed / door / eye / star / key / lock / user / sparkles} → lost-and-found:7, housekeeping:4, common:1, front-desk-setup:1, revenue-management:1
- **Feature category *** [select] {View / Bed / Accessibility / Smoking / Connecting / Balcony / Bath / Location / Other / Choose…} → NOWHERE
- **Show to guest** [checkbox] → NOWHERE
- **Upsell charge per night** [number] = 0.00 → NOWHERE
- **Accessibility feature** [checkbox] → NOWHERE
- **Beds (for bed type) *** [number] = 1 → engineering-and-maintenance:14, setup:6, reservation:5, housekeeping:3, housekeeping-setup:3, stores-setup:3
- **Max extra beds (for bed type)** [number] = 1 → NOWHERE
- **Sort by When, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by When, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by User, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by User, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by Old → new, lowest or A first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Old → new, highest or Z first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Note, lowest or A first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1
- **Sort by Note, highest or Z first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1
- **Rows All rows Active only Inactive only** [select] {All rows / Active only / Inactive only} → front-desk-setup:10
- **Changed Any time In the last 7 days In the last 30 days Since the last** [select] {Any time / In the last 7 days / In the last 30 days / Since the last export} → front-desk-setup:10
- **Columns As shown on screen All columns** [select] {As shown on screen / All columns} → front-desk-setup:10, reservation:1, setup:1
- **Format Excel (.xlsx) CSV PDF** [select] {Excel (.xlsx) / CSV / PDF} → NOWHERE

## fds-04-check-in-check-out-rules

Table columns: Applies to Applies to; Time slab Time slab; Charge Charge; Charge code Charge code; Waiver allowed for; Status; When When; User User; Setting; Old → new Old → new; Note Note

- **Standard check-in time *** [time] = 15:00 → NOWHERE
- **Standard check-out time *** [time] = 12:00 → NOWHERE
- **Early check-in allowed from** [time] = 06:00 → NOWHERE
- **Late check-out allowed until** [time] = 18:00 → NOWHERE
- **Grace minutes (no charge)** [number] = 30 → NOWHERE
- **Day-use window from** [time] = 09:00 → NOWHERE
- **Day-use window to** [time] = 18:00 → NOWHERE
- **Hotel time zone** [select] {Asia/Kolkata / Asia/Dubai / Asia/Colombo / UTC} → NOWHERE
- **Minimum age of primary guest *** [number] = 18 → NOWHERE
- **Every adult** [radio] = Every adult → front-desk:1, front-desk-setup:1
- **Primary guest only** [radio] = Primary guest only → NOWHERE
- **Every guest incl. children above age** [radio] = Every guest incl. children abo → NOWHERE
- **Child age for ID** [number] = 12 → NOWHERE
- **Block** [radio] = Block → front-desk:20, front-desk-setup:11, banquets-and-events:8, reservation:8, user-and-access-management:7, engineering-and-maintenance:6
- **Allow with approval** [radio] = Allow with approval → NOWHERE
- **Allow** [radio] = Allow → hr-and-payroll:196, user-and-access-management:39, front-desk:24, front-desk-setup:20, receivables-payables-and-banking:11, general-ledger:10
- **Warn** [radio] = Warn → user-and-access-management:183, front-desk:25, front-desk-setup:6, purchase:6, dashboards-and-approvals:4, minibar-setup:4
- **Kochi** [checkbox] = Kochi → hr-and-payroll:212, user-and-access-management:193, front-desk:50, purchase:49, stores-and-inventory:32, general-ledger:28
- **Ernakulam** [checkbox] = Ernakulam → purchase:28, stores-and-inventory:25, front-desk:11, receivables-payables-and-banking:8, banquets-and-events:7, reservation:4
- **Thrissur** [checkbox] = Thrissur → front-desk:3, reservation:2, banquets-and-events:1, hr-and-payroll:1
- **Alappuzha** [checkbox] = Alappuzha → front-desk:2, reservation:1
- **House policy text (couples, visitors)** [textarea] = Only registered guests are all → NOWHERE
- **Max guests per room enforced** [checkbox] → NOWHERE
- **No** [radio] = No → user-and-access-management:229, hr-and-payroll:219, general-ledger:141, front-desk:102, stores-and-inventory:75, engineering-and-maintenance:72
- **With Dirty Room Override and approval** [radio] = With Dirty Room Override and a → NOWHERE
- **Queue rooms enabled** [checkbox] → NOWHERE
- **Notify guest when room is ready** [checkbox] → NOWHERE
- **Upgrade needs reason** [checkbox] → NOWHERE
- **Free upgrade limit by role** [text] = Front Office Manager: one cate → NOWHERE
- **Keys per room default *** [number] = 2 → NOWHERE
- **Deposit rule – Walk-in *** [select] {None / First night / Full stay / Fixed amount / % of stay} → NOWHERE
- **Deposit rule – Individual (guest pays) *** [select] {None / First night / Full stay / Fixed amount / % of stay} → NOWHERE
- **Deposit rule – Company / agent bill-to *** [select] {None / First night / Full stay / Fixed amount / % of stay} → NOWHERE
- **Deposit rule – OTA prepaid *** [select] {None / First night / Full stay / Fixed amount / % of stay} → NOWHERE
- **Incidental deposit per night** [number] = 1000.00 → NOWHERE
- **Accept card pre-authorisation as deposit** [checkbox] → NOWHERE
- **Pre-auth amount** [select] {Stay + incidentals / % of stay / Fixed amount} → NOWHERE
- **With approval** [radio] = With approval → front-desk:7, analytics-and-reports:1, analytics-and-reports-setup:1, front-desk-setup:1, general-ledger:1, restaurant-pos:1
- **Never** [radio] = Never → integrations:22, front-desk-setup:20, setup:14, reservation:11, front-desk:8, user-and-access-management:6
- **Only when transferred to company or paymaster** [radio] = Only when transferred to compa → NOWHERE
- **Express check-out** [checkbox] → front-desk:2
- **Auto-settle to pre-authorised card** [checkbox] → NOWHERE
- **Cancel check-in allowed within (minutes) *** [number] = 60 → NOWHERE
- **Reinstate check-out allowed** [checkbox] → NOWHERE
- **Post-stay charges allowed for (days)** [number] = 2 → NOWHERE
- **Feedback request at check-out** [checkbox] → NOWHERE
- **None** [radio] = None → hr-and-payroll:189, user-and-access-management:21, front-desk:20, reservation:8, housekeeping-setup:7, setup:5
- **Per rate plan policy** [radio] = Per rate plan policy → NOWHERE
- **One night** [radio] = One night → reservation:4, housekeeping:3, setup:3, dashboards-and-approvals:1, front-desk:1, front-desk-setup:1
- **Maximum stay without re-registration (nights)** [number] = 30 → NOWHERE
- **Sort by Applies to, lowest or A first** [radio] → front-desk-setup:2, housekeeping-setup:1, setup:1
- **Sort by Applies to, highest or Z first** [radio] → front-desk-setup:2, housekeeping-setup:1, setup:1
- **Sort by Time slab, lowest or A first** [radio] → NOWHERE
- **Sort by Time slab, highest or Z first** [radio] → NOWHERE
- **Sort by Charge, lowest or A first** [radio] → front-desk:4, reservation:1
- **Sort by Charge, highest or Z first** [radio] → front-desk:4, reservation:1
- **Sort by Charge code, lowest or A first** [radio] → front-desk-setup:1
- **Sort by Charge code, highest or Z first** [radio] → front-desk-setup:1
- **Early check-in** [radio] = Early check-in → front-desk-setup:4, reservation:4, setup:4, front-desk:3, mis-and-budgeting:2, dashboards-and-approvals:1
- **Late check-out** [radio] = Late check-out → front-desk:17, front-desk-setup:8, reservation:6, setup:5, dashboards-and-approvals:1
- **From time *** [time] = 00:00 → NOWHERE
- **To time *** [time] = 06:00 → system-and-audit:2
- **Charge type *** [select] {Free / % of room rate / Fixed amount / Full night / Choose…} → front-desk:1, setup:1
- **Value** [number] → user-and-access-management:221, hr-and-payroll:219, general-ledger:140, stores-and-inventory:78, purchase:61, receivables-payables-and-banking:42
- **Charge code *** [select] {EARLYCI – Early check-in fee / LATECO – Late check-out fee / Choose…} → front-desk-setup:12, front-desk:9, general-ledger:6, minibar-setup:4, restaurant-pos:4, user-and-access-management:4
- **Front Office Manager** [checkbox] = Front Office Manager → front-desk:21, dashboards-and-approvals:14, front-desk-setup:14, reservation:9, setup:8, hr-and-payroll:4
- **Duty Manager** [checkbox] = Duty Manager → user-and-access-management:218, front-desk-setup:7, dashboards-and-approvals:3, housekeeping-setup:3, dashboards-and-approvals-setup:2, engineering-setup:2
- **General Manager** [checkbox] = General Manager → hr-and-payroll:190, user-and-access-management:40, dashboards-and-approvals:12, front-desk:10, front-desk-setup:6, housekeeping-setup:6
- **Sort by When, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by When, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by User, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by User, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by Old → new, lowest or A first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Old → new, highest or Z first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Note, lowest or A first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1
- **Sort by Note, highest or Z first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1

## fds-05-registration-card-settings

Table columns: Guest name; Nationality; Passport no. / issue / expiry; Visa no. / type / expiry; When When; User User; Setting; Old → new Old → new; Note Note

- **Card title *** [text] = Guest Registration Card → NOWHERE
- **Numbering format *** [text] = GRC-YYYY-000001 → NOWHERE
- **A4** [radio] = A4 → housekeeping:21, front-desk:10, restaurant-pos:10, engineering-and-maintenance:9, front-desk-setup:9, laundry:9
- **A5** [radio] = A5 → front-desk:8, user-and-access-management:2, housekeeping:1, housekeeping-setup:1, purchase:1, tax-and-compliance:1
- **English** [checkbox] = English → user-and-access-management:181, housekeeping-setup:3, property-administration:3, front-desk-setup:2, setup:2, system-and-audit:2
- **Hindi** [checkbox] = Hindi → user-and-access-management:181, housekeeping-setup:4, front-desk:2, setup:2, common:1, housekeeping:1
- **Malayalam** [checkbox] = Malayalam → user-and-access-management:181, property-administration:13, housekeeping-setup:4, setup:2, system-and-audit:2, banquets-and-events:1
- **Address** [checkbox] = Address → hr-and-payroll:189, lost-and-found:18, front-desk:15, property-administration:10, front-desk-setup:6, integrations:6
- **Mobile** [checkbox] = Mobile → hr-and-payroll:190, user-and-access-management:190, front-desk:19, reservation:17, lost-and-found:6, setup:6
- **Email** [checkbox] = Email → hr-and-payroll:187, user-and-access-management:183, purchase:39, integrations:29, lost-and-found:29, front-desk:24
- **Nationality** [checkbox] = Nationality → front-desk:12, analytics-and-reports:4, reservation:3, front-desk-setup:1, property-administration:1, system-and-audit:1
- **Date of birth** [checkbox] = Date of birth → hr-and-payroll:187, front-desk:4, reservation:1
- **ID type & number (masked)** [checkbox] = ID type & number (masked) → NOWHERE
- **Company** [checkbox] = Company → hr-and-payroll:189, front-desk:33, reservation:16, user-and-access-management:13, receivables-payables-and-banking:12, banquets-and-events:9
- **GSTIN** [checkbox] = GSTIN → purchase:45, receivables-payables-and-banking:36, stores-and-inventory:31, front-desk:30, cost-control:27, general-ledger:24
- **Arrival / departure** [checkbox] = Arrival / departure → front-desk:2, analytics-and-reports:1, setup:1
- **Room** [checkbox] = Room → user-and-access-management:224, general-ledger:101, front-desk:96, engineering-and-maintenance:59, housekeeping:43, lost-and-found:33
- **Room type** [checkbox] = Room type → front-desk:20, reservation:20, setup:12, housekeeping-setup:10, property-administration:9, housekeeping:8
- **Room rate** [checkbox] = Room rate → front-desk:10, reservation:4, front-desk-setup:3, banquets-and-events:1, setup:1
- **Meal plan** [checkbox] = Meal plan → reservation:12, setup:5, user-and-access-management:5, front-desk:4, front-desk-setup:1, integrations:1
- **Pax** [checkbox] = Pax → banquets-and-events:32, housekeeping:7, front-desk:6, dashboards-and-approvals:5, banquets-and-events-setup:4, reservation:4
- **Purpose of visit** [checkbox] = Purpose of visit → front-desk:5, front-desk-setup:2, analytics-and-reports:1
- **Arriving from** [checkbox] = Arriving from → front-desk:2, front-desk-setup:1
- **Next destination** [checkbox] = Next destination → front-desk:3, front-desk-setup:1
- **Vehicle no.** [checkbox] = Vehicle no. → front-desk:2
- **Passport & visa (foreigners)** [checkbox] = Passport & visa (foreigners) → NOWHERE
- **Sharers** [checkbox] = Sharers → front-desk:1, laundry:1
- **Billing instruction** [checkbox] = Billing instruction → front-desk:2, banquets-and-events:1, front-desk-setup:1, reservation:1
- **Loyalty no.** [checkbox] = Loyalty no. → front-desk:1
- **Always** [radio] = Always → purchase:19, setup:4, front-desk-setup:3, lost-and-found-setup:2, reservation:2, analytics-and-reports-setup:1
- **Never** [radio] = Never → integrations:22, front-desk-setup:20, setup:14, reservation:11, front-desk:8, user-and-access-management:6
- **Not for company-paid** [radio] = Not for company-paid → NOWHERE
- **House rules text *** [textarea] = Check-out time is 12:00 noon.  → NOWHERE
- **Data consent text *** [textarea] = I consent to The Aviv Kochi pr → NOWHERE
- **WhatsApp** [checkbox] = WhatsApp → lost-and-found:29, integrations:28, front-desk:20, purchase:19, reservation:11, restaurant-pos:10
- **SMS** [checkbox] = SMS → user-and-access-management:183, integrations:29, lost-and-found:20, front-desk:7, reservation:5, front-desk-setup:4
- **Paper** [radio] = Paper → lost-and-found:7, purchase:4, stores-setup:4, common:2, engineering-and-maintenance:2, front-desk:2
- **Tablet e-sign** [radio] = Tablet e-sign → NOWHERE
- **Both** [radio] = Both → integrations:22, lost-and-found:9, housekeeping:5, front-desk:4, front-desk-setup:3, setup:3
- **Guest photo on card** [checkbox] → NOWHERE
- **Staff signature / name** [checkbox] → NOWHERE
- **Include Form III section for foreigners** [checkbox] → NOWHERE
- **Copies to print** [number] = 1 → NOWHERE
- **Logo / header** [file] → NOWHERE
- **Footer text** [text] = Bristow Road, Willingdon Islan → analytics-and-reports-setup:1
- **Sort by When, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by When, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by User, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by User, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by Old → new, lowest or A first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Old → new, highest or Z first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Note, lowest or A first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1
- **Sort by Note, highest or Z first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1

## fds-06-id-document-rules

Table columns: ID type ID type; Accepted for Accepted for; Number format Number format; Front + back Front + back; Expiry needed Expiry needed; Masking Masking; Address proof Address proof; Status; When When; User User; Setting; Old → new Old → new; Note Note

- **Visual check** [radio] = Visual check → NOWHERE
- **Scan with reader** [radio] = Scan with reader → NOWHERE
- **Upload photo** [radio] = Upload photo → NOWHERE
- **Aadhaar offline (QR) verification** [radio] = Aadhaar offline (QR) verificat → NOWHERE
- **Store ID images** [checkbox] → NOWHERE
- **Masked copy only** [radio] = Masked copy only → NOWHERE
- **Offline QR verification only** [radio] = Offline QR verification only → NOWHERE
- **Both** [radio] = Both → integrations:22, lost-and-found:9, housekeeping:5, front-desk:4, front-desk-setup:3, setup:3
- **Retention of ID images (days after check-out) *** [number] = 365 → NOWHERE
- **Front Office Manager** [checkbox] = Front Office Manager → front-desk:21, dashboards-and-approvals:14, front-desk-setup:14, reservation:9, setup:8, hr-and-payroll:4
- **Duty Manager** [checkbox] = Duty Manager → user-and-access-management:218, front-desk-setup:7, dashboards-and-approvals:3, housekeeping-setup:3, dashboards-and-approvals-setup:2, engineering-setup:2
- **Night Auditor** [checkbox] = Night Auditor → user-and-access-management:222, front-desk:12, front-desk-setup:3, system-and-audit:1
- **Security** [checkbox] = Security → hr-and-payroll:198, user-and-access-management:183, engineering-and-maintenance:10, housekeeping:8, front-desk:7, lost-and-found:6
- **General Manager** [checkbox] = General Manager → hr-and-payroll:190, user-and-access-management:40, dashboards-and-approvals:12, front-desk:10, front-desk-setup:6, housekeeping-setup:6
- **Watermark on stored images** [checkbox] → NOWHERE
- **Sort by ID type, lowest or A first** [radio] → front-desk:1
- **Sort by ID type, highest or Z first** [radio] → front-desk:1
- **Sort by Accepted for, lowest or A first** [radio] → NOWHERE
- **Sort by Accepted for, highest or Z first** [radio] → NOWHERE
- **Sort by Number format, lowest or A first** [radio] → NOWHERE
- **Sort by Number format, highest or Z first** [radio] → NOWHERE
- **Sort by Front + back, lowest or A first** [radio] → NOWHERE
- **Sort by Front + back, highest or Z first** [radio] → NOWHERE
- **Sort by Expiry needed, lowest or A first** [radio] → NOWHERE
- **Sort by Expiry needed, highest or Z first** [radio] → NOWHERE
- **Sort by Masking, lowest or A first** [radio] → NOWHERE
- **Sort by Masking, highest or Z first** [radio] → NOWHERE
- **Sort by Address proof, lowest or A first** [radio] → NOWHERE
- **Sort by Address proof, highest or Z first** [radio] → NOWHERE
- **Show all details** [checkbox] → user-and-access-management:34, stores-and-inventory:28, mis-and-budgeting:23, purchase:23, receivables-payables-and-banking:15, front-desk:13
- **Rows per page 10 15 20 25 30** [select] {10 / 15 / 20 / 25 / 30} → front-desk:61, setup:18, front-desk-setup:17, reservation:11, housekeeping-setup:9, common:1
- **1** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:141, front-desk:102, stores-and-inventory:93, engineering-and-maintenance:73
- **ID type *** [text] = Passport → lost-and-found:18, front-desk:7, front-desk-setup:4, user-and-access-management:2, analytics-and-reports:1, property-administration:1
- **Indian nationals** [checkbox] = Indian nationals → NOWHERE
- **Foreign nationals** [checkbox] = Foreign nationals → front-desk:4, analytics-and-reports:3, front-desk-setup:3
- **NRI** [checkbox] = NRI → reservation:7, front-desk:2, common:1, owner-app-and-multi-property:1
- **OCI** [checkbox] = OCI → hr-and-payroll:196, front-desk:23, banquets-and-events:17, user-and-access-management:8, tax-and-compliance:4, front-desk-setup:2
- **Number format** [text] = A1234567 → front-desk-setup:1, hr-and-payroll-setup:1, laundry-setup:1, lost-and-found-setup:1, property-administration:1, purchase-setup:1
- **Front and back required** [checkbox] → NOWHERE
- **Expiry date required** [checkbox] → NOWHERE
- **Masking rule** [select] {None / Show last 4 / Show last 4 + name} → NOWHERE
- **Acceptable as address proof** [checkbox] → NOWHERE
- **Store image *** [select] {From general / Yes / No / Choose…} → NOWHERE
- **Sort by When, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by When, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by User, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by User, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by Old → new, lowest or A first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Old → new, highest or Z first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Note, lowest or A first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1
- **Sort by Note, highest or Z first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1
- **Rows All rows Active only Inactive only** [select] {All rows / Active only / Inactive only} → front-desk-setup:10
- **Changed Any time In the last 7 days In the last 30 days Since the last** [select] {Any time / In the last 7 days / In the last 30 days / Since the last export} → front-desk-setup:10
- **Columns As shown on screen All columns** [select] {As shown on screen / All columns} → front-desk-setup:10, reservation:1, setup:1
- **Format Excel (.xlsx) CSV PDF** [select] {Excel (.xlsx) / CSV / PDF} → NOWHERE

## fds-07-form-c-form-iii-settings

Table columns: Code; Name; Active; When When; User User; Setting; Old → new Old → new; Note Note

- **Accommodation registered on e-FRRO** [checkbox] → NOWHERE
- **e-FRRO user ID / accommodation ID *** [text] = KL-ACC-482291 → NOWHERE
- **Accommodation name and address** [textarea] = The Aviv Kochi, Bristow Road,  → NOWHERE
- **Registration / licence no.** [text] → NOWHERE
- **Responsible person *** [text] = Meera Prem – Front Office Mana → stores-setup:1
- **Responsible person mobile *** [tel] = +91 98470 11002 → NOWHERE
- **Foreign nationals** [checkbox] = Foreign nationals → front-desk:4, analytics-and-reports:3, front-desk-setup:3
- **OCI cardholders** [checkbox] = OCI cardholders → NOWHERE
- **Arrival report due within (hours) *** [number] = 24 → front-desk:7
- **Departure report due within (hours) *** [number] = 24 → NOWHERE
- **Reminder every (hours)** [number] = 4 → NOWHERE
- **Front Office Manager** [checkbox] = Front Office Manager → front-desk:21, dashboards-and-approvals:14, front-desk-setup:14, reservation:9, setup:8, hr-and-payroll:4
- **Duty Manager** [checkbox] = Duty Manager → user-and-access-management:218, front-desk-setup:7, dashboards-and-approvals:3, housekeeping-setup:3, dashboards-and-approvals-setup:2, engineering-setup:2
- **Night Auditor** [checkbox] = Night Auditor → user-and-access-management:222, front-desk:12, front-desk-setup:3, system-and-audit:1
- **Keep records for (months) *** [number] = 12 → NOWHERE
- **Passport no.** [checkbox] = Passport no. → front-desk:2, front-desk-setup:2
- **Place and date of issue** [checkbox] = Place and date of issue → NOWHERE
- **Passport expiry** [checkbox] = Passport expiry → front-desk:1
- **Visa no.** [checkbox] = Visa no. → front-desk-setup:2
- **Visa type** [checkbox] = Visa type → front-desk-setup:2, front-desk:1
- **Visa issue place and date** [checkbox] = Visa issue place and date → NOWHERE
- **Visa expiry** [checkbox] = Visa expiry → NOWHERE
- **Date and place of arrival in India** [checkbox] = Date and place of arrival in I → NOWHERE
- **Arrived from** [checkbox] = Arrived from → front-desk:1, laundry:1
- **Next destination** [checkbox] = Next destination → front-desk:3, front-desk-setup:1
- **Purpose of visit** [checkbox] = Purpose of visit → front-desk:5, front-desk-setup:2, analytics-and-reports:1
- **Employment in India** [checkbox] = Employment in India → NOWHERE
- **Contact in India** [checkbox] = Contact in India → front-desk:2, front-desk-setup:2
- **Intended length of stay** [checkbox] = Intended length of stay → NOWHERE
- **Guest signs particulars** [checkbox] → NOWHERE
- **Block check-out if arrival report not submitted** [checkbox] → NOWHERE
- **Visa sub-type** [radio] → front-desk:1
- **Arriving-from port** [radio] → NOWHERE
- **Code 1** [text] = VISA-01 → common:1, front-desk:1, integrations:1
- **Name 1** [text] = e-Tourist Visa → banquets-and-events:6, general-ledger:1
- **Active 1** [checkbox] → revenue-management-setup:2, user-and-access-management:2, dashboards-and-approvals:1, minibar-setup:1, property-administration:1, reservation:1
- **Code 2** [text] = VISA-02 → front-desk:1, front-desk-setup:1, reservation:1
- **Name 2** [text] = Tourist Visa → banquets-and-events:6
- **Active 2** [checkbox] → cost-control-setup:1, property-administration:1, reservation:1, tax-setup:1, user-and-access-management:1
- **Code 3** [text] = VISA-03 → front-desk-setup:3, front-desk:1, property-administration:1, reservation:1, tax-setup:1
- **Name 3** [text] = e-Business Visa → banquets-and-events:6, tax-setup:1
- **Active 3** [checkbox] → dashboards-and-approvals:1, general-ledger-setup:1, reservation:1, user-and-access-management:1
- **Code 4** [text] = VISA-04 → front-desk-setup:1
- **Name 4** [text] = Business Visa → NOWHERE
- **Active 4** [checkbox] → NOWHERE
- **Code 5** [text] = VISA-05 → NOWHERE
- **Name 5** [text] = Employment Visa → NOWHERE
- **Active 5** [checkbox] → housekeeping:1, owner-app-and-multi-property-setup:1, stores-setup:1
- **Code 6** [text] = VISA-06 → front-desk-setup:1
- **Name 6** [text] = e-Medical Visa → NOWHERE
- **Active 6** [checkbox] → NOWHERE
- **Code 7** [text] = VISA-07 → NOWHERE
- **Name 7** [text] = Medical Visa → NOWHERE
- **Active 7** [checkbox] → user-and-access-management:2, property-administration:1
- **Code 8** [text] = VISA-08 → NOWHERE
- **Name 8** [text] = Student Visa → NOWHERE
- **Active 8** [checkbox] → property-administration:1
- **Code 9** [text] = VISA-09 → laundry:1
- **Name 9** [text] = Conference Visa → NOWHERE
- **Active 9** [checkbox] → property-administration:1
- **Code 10** [text] = VISA-10 → NOWHERE
- **Name 10** [text] = Journalist Visa → general-ledger:1
- **Active 10** [checkbox] → setup:1, tax-setup:1
- **Code 11** [text] = VISA-11 → NOWHERE
- **Name 11** [text] = Transit Visa → NOWHERE
- **Active 11** [checkbox] → property-administration:1, setup:1, stores-setup:1
- **Code 12** [text] = VISA-12 → common:1
- **Name 12** [text] = Research Visa → NOWHERE
- **Active 12** [checkbox] → NOWHERE
- **Sort by When, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by When, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by User, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by User, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by Old → new, lowest or A first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Old → new, highest or Z first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Note, lowest or A first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1
- **Sort by Note, highest or Z first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1

## fds-08-charge-codes

Table columns: Code · name; Group · outlet; SAC / HSN; GST rule; Price; Finance mapping; Status; Room; When When; User User; Setting; Old → new Old → new; Note Note

- **Charge group All groups Room F&B Minibar Laundry Spa Transport Telepho** [select] {All groups / Room / F&B / Minibar / Laundry / Spa / Transport / Telephone / Business centre / Paid-out} → NOWHERE
- **GST rule All GST rules Room tariff slab Fixed rate Exempt / Nil Outsid** [select] {All GST rules / Room tariff slab / Fixed rate / Exempt / Nil / Outside GST} → NOWHERE
- **Finance mapping All mapping states Mapped Not mapped** [select] {All mapping states / Mapped / Not mapped} → NOWHERE
- **Allow paying at the outlet (direct settlement)** [checkbox] → NOWHERE
- **Show services paid at the outlet on the guest folio** [checkbox] → NOWHERE
- **Payment modes at outlets** [select] {Cash, card and UPI / Card and UPI only} → NOWHERE
- **Charge codes that can be paid at the outlet** [select] {F&B, spa, laundry, transport, minibar, business centre / All charge codes except room and taxes} → NOWHERE
- **Rows per page 10 15 20 25 30** [select] {10 / 15 / 20 / 25 / 30} → front-desk:61, setup:18, front-desk-setup:17, reservation:11, housekeeping-setup:9, common:1
- **1** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:141, front-desk:102, stores-and-inventory:93, engineering-and-maintenance:73
- **2** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:141, front-desk:102, stores-and-inventory:93, engineering-and-maintenance:73
- **3** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:115, front-desk:102, stores-and-inventory:86, engineering-and-maintenance:73
- **4** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:125, front-desk:102, stores-and-inventory:90, engineering-and-maintenance:73
- **5** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:106, front-desk:102, stores-and-inventory:86, engineering-and-maintenance:72
- **Charge group *** [select] {Room / F&B / Minibar / Laundry / Spa / Transport / Telephone / Business centre / Paid-out / Other} → front-desk-setup:3
- **Outlet / department** [select] {Front office / Housekeeping / Concierge / Bell desk / Travancore Restaurant / Seafood Grill / Cochin Trade Bar / In-room Dining / Ayurvedic Centre / P} → cost-control:1
- **SAC / HSN code *** [text] = 996311 → NOWHERE
- **GST rule *** [select] {Room tariff slab / Fixed rate / Exempt / Nil / Outside GST / Choose…} → front-desk-setup:3, common:1, property-administration:1
- **GST rate** [select] { / 0 / 5 / 12 / 18 / 28} → setup:2, laundry-setup:1, minibar-setup:1
- **Fixed** [radio] = Fixed → general-ledger:24, integrations:20, mis-and-budgeting:12, front-desk:5, general-ledger-setup:5, setup:5
- **Open** [radio] = Open → user-and-access-management:197, hr-and-payroll:195, general-ledger:120, front-desk:102, engineering-and-maintenance:38, front-desk-setup:35
- **Default price** [number] → restaurant-pos-setup:1
- **Price includes tax** [checkbox] → NOWHERE
- **Allow manual posting** [checkbox] → NOWHERE
- **Allow allowance** [checkbox] → NOWHERE
- **1st of every month (dry day)** [checkbox] = 1st of every month (dry day) → front-desk-setup:1
- **Sundays** [checkbox] = Sundays → restaurant-pos-setup:1
- **Specific dates** [checkbox] = Specific dates → NOWHERE
- **Revenue type *** [select] {Room revenue / F&B revenue / Other revenue / Non-revenue (paid-out, deposit) / Choose…} → NOWHERE
- **Default bill window** [select] {1 / 2 / 3 / 4 / 5 / 6 / 7 / 8} → NOWHERE
- **Show on guest bill** [checkbox] → NOWHERE
- **Sort by When, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by When, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by User, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by User, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by Old → new, lowest or A first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Old → new, highest or Z first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Note, lowest or A first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1
- **Sort by Note, highest or Z first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1
- **Rows All rows Active only Inactive only** [select] {All rows / Active only / Inactive only} → front-desk-setup:10
- **Changed Any time In the last 7 days In the last 30 days Since the last** [select] {Any time / In the last 7 days / In the last 30 days / Since the last export} → front-desk-setup:10
- **Columns As shown on screen All columns** [select] {As shown on screen / All columns} → front-desk-setup:10, reservation:1, setup:1
- **Format Excel (.xlsx) CSV PDF** [select] {Excel (.xlsx) / CSV / PDF} → NOWHERE

## fds-09-allowance-paid-out-codes

Table columns: Code · name Code · name; Applies to Applies to; Value type Value type; Reason required; Reverse GST; Approval; Status; Maximum per transaction Maximum per transaction; Receipt mandatory; Posting charge code; Taxable; When When; User User; Setting; Old → new Old → new; Note Note

- **Allowance codes** [radio] → NOWHERE
- **Paid-out codes** [radio] → front-desk-setup:2
- **Sort by Code · name, lowest or A first** [radio] → front-desk-setup:3, housekeeping-setup:2
- **Sort by Code · name, highest or Z first** [radio] → front-desk-setup:3, housekeeping-setup:2
- **Sort by Applies to, lowest or A first** [radio] → front-desk-setup:2, housekeeping-setup:1, setup:1
- **Sort by Applies to, highest or Z first** [radio] → front-desk-setup:2, housekeeping-setup:1, setup:1
- **Sort by Value type, lowest or A first** [radio] → NOWHERE
- **Sort by Value type, highest or Z first** [radio] → NOWHERE
- **Rows per page 10 15 20 25 30** [select] {10 / 15 / 20 / 25 / 30} → front-desk:61, setup:18, front-desk-setup:17, reservation:11, housekeeping-setup:9, common:1
- **1** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:141, front-desk:102, stores-and-inventory:93, engineering-and-maintenance:73
- **Sort by Maximum per transaction, lowest or A first** [radio] → NOWHERE
- **Sort by Maximum per transaction, highest or Z first** [radio] → NOWHERE
- **All** [checkbox] = All → user-and-access-management:228, hr-and-payroll:211, general-ledger:105, front-desk:80, stores-and-inventory:78, purchase:67
- **Room** [checkbox] = Room → user-and-access-management:224, general-ledger:101, front-desk:96, engineering-and-maintenance:59, housekeeping:43, lost-and-found:33
- **F&B** [checkbox] = F&B → user-and-access-management:217, hr-and-payroll:201, purchase:25, general-ledger:22, cost-control:11, mis-and-budgeting:9
- **Minibar** [checkbox] = Minibar → general-ledger:93, user-and-access-management:76, stores-and-inventory:25, minibar:19, analytics-and-reports:9, minibar-setup:9
- **Laundry** [checkbox] = Laundry → user-and-access-management:222, hr-and-payroll:196, general-ledger:93, purchase:42, laundry:26, engineering-and-maintenance:15
- **Spa** [checkbox] = Spa → hr-and-payroll:197, user-and-access-management:184, general-ledger:98, purchase:24, engineering-and-maintenance:19, stores-and-inventory:14
- **Transport** [checkbox] = Transport → general-ledger:93, front-desk:11, front-desk-setup:7, mis-and-budgeting:5, general-ledger-setup:4, user-and-access-management:4
- **Telephone** [checkbox] = Telephone → integrations:27, front-desk-setup:3, analytics-and-reports-setup:1, front-desk:1, tax-setup:1
- **Business centre** [checkbox] = Business centre → front-desk-setup:4, housekeeping-setup:4, housekeeping:2, engineering-setup:1, front-desk:1, laundry-setup:1
- **Paid-out** [checkbox] = Paid-out → front-desk:17, front-desk-setup:11, property-administration:2, tax-setup:2, analytics-and-reports:1, analytics-and-reports-setup:1
- **Other** [checkbox] = Other → hr-and-payroll:199, purchase:37, lost-and-found:26, mis-and-budgeting:24, front-desk:23, housekeeping-setup:17
- **Amount** [radio] = Amount → hr-and-payroll:205, general-ledger:42, receivables-payables-and-banking:34, front-desk:33, stores-and-inventory:31, engineering-and-maintenance:23
- **Percentage** [radio] = Percentage → cost-control:2, analytics-and-reports:1, cost-control-setup:1, front-desk:1, mis-and-budgeting:1, mis-and-budgeting-setup:1
- **Reason required** [checkbox] → housekeeping-setup:2, engineering-and-maintenance:1, restaurant-pos-setup:1
- **Reverse GST proportionately** [checkbox] → NOWHERE
- **Maximum per transaction *** [number] = 5000.00 → NOWHERE
- **Receipt mandatory** [checkbox] → NOWHERE
- **Posting charge code *** [select] {PO – Paid-out (cash paid for guest) / Choose…} → NOWHERE
- **Taxable** [checkbox] → purchase:41, stores-and-inventory:31, front-desk:10, tax-and-compliance:9, banquets-and-events:5, front-desk-setup:4
- **Sort by When, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by When, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by User, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by User, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by Old → new, lowest or A first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Old → new, highest or Z first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Note, lowest or A first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1
- **Sort by Note, highest or Z first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1
- **Rows All rows Active only Inactive only** [select] {All rows / Active only / Inactive only} → front-desk-setup:10
- **Changed Any time In the last 7 days In the last 30 days Since the last** [select] {Any time / In the last 7 days / In the last 30 days / Since the last export} → front-desk-setup:10
- **Columns As shown on screen All columns** [select] {As shown on screen / All columns} → front-desk-setup:10, reservation:1, setup:1
- **Format Excel (.xlsx) CSV PDF** [select] {Excel (.xlsx) / CSV / PDF} → NOWHERE

## fds-10-bill-windows-routing-paymaster-types

Table columns: Template Template; Applies to Applies to; Rules Rules; Auto at check-in; Status; Type Type; Allowed charge groups Allowed charge groups; Carry forward Carry forward; Max days open Max days open; Needs approver Needs approver; Charge group / code; Window; Payee; Daily limit per rule; When When; User User; Setting; Old → new Old → new; Note Note

- **Number of windows *** [number] = 4 → NOWHERE
- **Window 1 name *** [text] = Room charges → NOWHERE
- **Window 2 name *** [text] = Extras → NOWHERE
- **Window 3 name *** [text] = Company → NOWHERE
- **Window 4 name *** [text] = Agent → NOWHERE
- **Default window for room & tax *** [select] {1 Room charges / 2 Extras / 3 Company / 4 Agent} → NOWHERE
- **Default window for other charges *** [select] {1 Room charges / 2 Extras / 3 Company / 4 Agent} → NOWHERE
- **Separate invoice per window** [checkbox] → NOWHERE
- **Sort by Template, lowest or A first** [radio] → property-administration:1, setup:1, user-and-access-management:1
- **Sort by Template, highest or Z first** [radio] → property-administration:1, setup:1, user-and-access-management:1
- **Sort by Applies to, lowest or A first** [radio] → front-desk-setup:2, housekeeping-setup:1, setup:1
- **Sort by Applies to, highest or Z first** [radio] → front-desk-setup:2, housekeeping-setup:1, setup:1
- **Sort by Rules, lowest or A first** [radio] → setup:1
- **Sort by Rules, highest or Z first** [radio] → setup:1
- **Rows per page 10 15 20 25 30** [select] {10 / 15 / 20 / 25 / 30} → front-desk:61, setup:18, front-desk-setup:17, reservation:11, housekeeping-setup:9, common:1
- **1** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:141, front-desk:102, stores-and-inventory:93, engineering-and-maintenance:73
- **Sort by Type, lowest or A first** [radio] → front-desk:6, setup:6, reservation:5, front-desk-setup:4, housekeeping:4, general-ledger:2
- **Sort by Type, highest or Z first** [radio] → front-desk:6, setup:6, reservation:5, front-desk-setup:4, housekeeping:4, general-ledger:2
- **Sort by Allowed charge groups, lowest or A first** [radio] → NOWHERE
- **Sort by Allowed charge groups, highest or Z first** [radio] → NOWHERE
- **Sort by Carry forward, lowest or A first** [radio] → NOWHERE
- **Sort by Carry forward, highest or Z first** [radio] → NOWHERE
- **Sort by Max days open, lowest or A first** [radio] → NOWHERE
- **Sort by Max days open, highest or Z first** [radio] → NOWHERE
- **Sort by Needs approver, lowest or A first** [radio] → NOWHERE
- **Sort by Needs approver, highest or Z first** [radio] → NOWHERE
- **Template name *** [text] = Company pays room + breakfast → NOWHERE
- **Applies to *** [select] {Company / Agent / Group / Package / Manual / Choose…} → housekeeping-setup:5, restaurant-pos:5, setup:5, reservation:4, front-desk-setup:3, cost-control-setup:2
- **Apply automatically at check-in** [checkbox] → NOWHERE
- **Charge group or code, rule 1** [select] {Room (RM, EB, ECI, LCO) / Breakfast (BF) / F&B / Minibar / Laundry / Spa / Transport / Telephone / All other charges / All charge groups} → NOWHERE
- **Window, rule 1** [select] {1 Room charges / 2 Extras / 3 Company / 4 Agent} → NOWHERE
- **Payee, rule 1** [select] {Guest / Company / Agent / Group master / Paymaster} → NOWHERE
- **Daily limit, rule 1** [number] → NOWHERE
- **Charge group or code, rule 2** [select] {Room (RM, EB, ECI, LCO) / Breakfast (BF) / F&B / Minibar / Laundry / Spa / Transport / Telephone / All other charges / All charge groups} → NOWHERE
- **Window, rule 2** [select] {1 Room charges / 2 Extras / 3 Company / 4 Agent} → NOWHERE
- **Payee, rule 2** [select] {Guest / Company / Agent / Group master / Paymaster} → NOWHERE
- **Daily limit, rule 2** [number] → NOWHERE
- **Charge group or code, rule 3** [select] {Room (RM, EB, ECI, LCO) / Breakfast (BF) / F&B / Minibar / Laundry / Spa / Transport / Telephone / All other charges / All charge groups} → NOWHERE
- **Window, rule 3** [select] {1 Room charges / 2 Extras / 3 Company / 4 Agent} → NOWHERE
- **Payee, rule 3** [select] {Guest / Company / Agent / Group master / Paymaster} → NOWHERE
- **Daily limit, rule 3** [number] → NOWHERE
- **Type *** [text] = Event → hr-and-payroll:194, user-and-access-management:192, front-desk:51, general-ledger:43, purchase:36, front-desk-setup:25
- **All** [checkbox] = All → user-and-access-management:228, hr-and-payroll:211, general-ledger:105, front-desk:80, stores-and-inventory:78, purchase:67
- **Room** [checkbox] = Room → user-and-access-management:224, general-ledger:101, front-desk:96, engineering-and-maintenance:59, housekeeping:43, lost-and-found:33
- **F&B** [checkbox] = F&B → user-and-access-management:217, hr-and-payroll:201, purchase:25, general-ledger:22, cost-control:11, mis-and-budgeting:9
- **Minibar** [checkbox] = Minibar → general-ledger:93, user-and-access-management:76, stores-and-inventory:25, minibar:19, analytics-and-reports:9, minibar-setup:9
- **Laundry** [checkbox] = Laundry → user-and-access-management:222, hr-and-payroll:196, general-ledger:93, purchase:42, laundry:26, engineering-and-maintenance:15
- **Spa** [checkbox] = Spa → hr-and-payroll:197, user-and-access-management:184, general-ledger:98, purchase:24, engineering-and-maintenance:19, stores-and-inventory:14
- **Transport** [checkbox] = Transport → general-ledger:93, front-desk:11, front-desk-setup:7, mis-and-budgeting:5, general-ledger-setup:4, user-and-access-management:4
- **Telephone** [checkbox] = Telephone → integrations:27, front-desk-setup:3, analytics-and-reports-setup:1, front-desk:1, tax-setup:1
- **Business centre** [checkbox] = Business centre → front-desk-setup:4, housekeeping-setup:4, housekeeping:2, engineering-setup:1, front-desk:1, laundry-setup:1
- **Paid-out** [checkbox] = Paid-out → front-desk:17, front-desk-setup:11, property-administration:2, tax-setup:2, analytics-and-reports:1, analytics-and-reports-setup:1
- **Other** [checkbox] = Other → hr-and-payroll:199, purchase:37, lost-and-found:26, mis-and-budgeting:24, front-desk:23, housekeeping-setup:17
- **Carry forward allowed** [checkbox] → NOWHERE
- **Max days open** [number] = 30 → NOWHERE
- **Requires approver** [checkbox] → NOWHERE
- **Sort by When, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by When, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by User, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by User, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by Old → new, lowest or A first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Old → new, highest or Z first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Note, lowest or A first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1
- **Sort by Note, highest or Z first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1

## fds-11-invoice-credit-note-settings

Table columns: Date Date; Description; SAC; Taxable value Taxable value; CGST CGST; SGST SGST; Amount Amount; Rate; Taxable; CGST; SGST; Taxable value; Amount; Received from; When When; User User; Setting; Old → new Old → new; Note Note

- **Supplier legal name / trade name** [text] = The Aviv Kochi (trade name) → NOWHERE
- **Supplier GSTIN and state code** [text] = 32AACCE1226H1Z9 · 32 Kerala → NOWHERE
- **Invoice series *** [text] = INV/26-27/000001 → restaurant-pos-setup:2
- **Credit note series *** [text] = CN/26-27/000001 → NOWHERE
- **Receipt series *** [text] = RCPT/26-27/000001 → NOWHERE
- **Advance receipt series *** [text] = ADV/26-27/000001 → NOWHERE
- **Paid-out voucher series *** [text] = PO/26-27/000001 → NOWHERE
- **Reset every financial year** [checkbox] → NOWHERE
- **Separate series per GSTIN / property** [checkbox] → NOWHERE
- **Show SAC per line** [checkbox] → NOWHERE
- **Place of supply rule** [select] {Hotel accommodation: location of the hotel (CGST + SGST) / Recipient state for other-state companies (IGST)} → NOWHERE
- **Recipient GSTIN check** [checkbox] → NOWHERE
- **Reverse charge statement *** [text] = Tax payable on reverse charge: → NOWHERE
- **Authorised signatory *** [text] = Meera Prem, Front Office Manag → front-desk:1, front-desk-setup:1
- **Signature image** [file] → NOWHERE
- **E-invoicing applicable** [checkbox] → NOWHERE
- **B2B invoices** [checkbox] = B2B invoices → front-desk:4, tax-setup:2
- **B2B credit notes** [checkbox] = B2B credit notes → NOWHERE
- **IRN cancel window (hours)** [number] = 24 → front-desk:2, tax-setup:1
- **Print QR code** [checkbox] → NOWHERE
- **B2C invoice for every guest** [checkbox] → NOWHERE
- **Recipient address required above *** [number] = 50000.00 → NOWHERE
- **Detailed (date-wise)** [radio] = Detailed (date-wise) → front-desk:1
- **Summary by charge group** [radio] = Summary by charge group → NOWHERE
- **Invoice per window** [checkbox] → front-desk-setup:1
- **Rounding *** [select] {None / Nearest rupee (round-off line)} → general-ledger:8, general-ledger-setup:4, mis-and-budgeting:3, setup:3, front-desk:1, mis-and-budgeting-setup:1
- **Currency display** [select] {INR (foreign currency equivalent optional) / INR only / INR with USD equivalent} → NOWHERE
- **Bank details** [textarea] = HDFC Bank, Willingdon Island b → user-and-access-management:40, hr-and-payroll:1, purchase-setup:1, reservation:1
- **Terms and declaration** [textarea] = Subject to Kochi jurisdiction. → NOWHERE
- **Show guest signature line** [checkbox] → NOWHERE
- **Logo** [file] → property-administration:8, purchase:4, front-desk-setup:2, analytics-and-reports-setup:1, common:1, mis-and-budgeting-setup:1
- **Email / WhatsApp template *** [select] {Choose… / Invoice – email and WhatsApp / Invoice – email only} → NOWHERE
- **B2B invoice** [radio] → front-desk:5, tax-setup:2, banquets-and-events:1, tax-and-compliance:1
- **B2C invoice** [radio] → front-desk:3, tax-setup:1
- **Credit note** [radio] → receivables-payables-and-banking:12, user-and-access-management:10, front-desk:8, front-desk-setup:7, tax-and-compliance:6, property-administration:4
- **Receipt** [radio] → purchase:40, front-desk:24, receivables-payables-and-banking:19, stores-and-inventory:17, front-desk-setup:9, general-ledger:9
- **Sort by Date, lowest or A first** [radio] → receivables-payables-and-banking:8, front-desk:5, housekeeping:5, cost-control:2, reservation:2, general-ledger:1
- **Sort by Date, highest or Z first** [radio] → receivables-payables-and-banking:8, front-desk:5, housekeeping:5, cost-control:2, reservation:2, general-ledger:1
- **Sort by Taxable value, lowest or A first** [radio] → NOWHERE
- **Sort by Taxable value, highest or Z first** [radio] → NOWHERE
- **Sort by CGST, lowest or A first** [radio] → NOWHERE
- **Sort by CGST, highest or Z first** [radio] → NOWHERE
- **Sort by SGST, lowest or A first** [radio] → NOWHERE
- **Sort by SGST, highest or Z first** [radio] → NOWHERE
- **Sort by Amount, lowest or A first** [radio] → front-desk:13, receivables-payables-and-banking:9, general-ledger:2, laundry:2, reservation:2, cost-control:1
- **Sort by Amount, highest or Z first** [radio] → front-desk:13, receivables-payables-and-banking:9, general-ledger:2, laundry:2, reservation:2, cost-control:1
- **Sort by When, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by When, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by User, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by User, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by Old → new, lowest or A first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Old → new, highest or Z first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Note, lowest or A first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1
- **Sort by Note, highest or Z first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1

## fds-12-payment-modes-cards-card-machines

Table columns: Code · name Code · name; Mode type Mode type; Reference required Reference required; Last 4 digits Last 4 digits; Surcharge; Refund allowed Refund allowed; Counts as cash Counts as cash; Status; Code · type Code · type; Surcharge Surcharge; Stored; Terminal; Bank; Terminal ID; Counter; Integrated with PMS; Pre-authorisation; When When; User User; Setting; Old → new Old → new; Note Note

- **Payment modes** [radio] → user-and-access-management:6, front-desk-setup:4, restaurant-pos-setup:2, setup:2, general-ledger-setup:1, integrations:1
- **Card types** [radio] → front-desk-setup:2, setup:1
- **Card machines** [radio] → user-and-access-management:4, front-desk-setup:3, restaurant-pos-setup:2, finance-setup:1, general-ledger-setup:1
- **Sort by Code · name, lowest or A first** [radio] → front-desk-setup:3, housekeeping-setup:2
- **Sort by Code · name, highest or Z first** [radio] → front-desk-setup:3, housekeeping-setup:2
- **Sort by Mode type, lowest or A first** [radio] → NOWHERE
- **Sort by Mode type, highest or Z first** [radio] → NOWHERE
- **Sort by Reference required, lowest or A first** [radio] → NOWHERE
- **Sort by Reference required, highest or Z first** [radio] → NOWHERE
- **Sort by Last 4 digits, lowest or A first** [radio] → NOWHERE
- **Sort by Last 4 digits, highest or Z first** [radio] → NOWHERE
- **Sort by Refund allowed, lowest or A first** [radio] → setup:1
- **Sort by Refund allowed, highest or Z first** [radio] → setup:1
- **Sort by Counts as cash, lowest or A first** [radio] → NOWHERE
- **Sort by Counts as cash, highest or Z first** [radio] → NOWHERE
- **Show all details** [checkbox] → user-and-access-management:34, stores-and-inventory:28, mis-and-budgeting:23, purchase:23, receivables-payables-and-banking:15, front-desk:13
- **Rows per page 10 15 20 25 30** [select] {10 / 15 / 20 / 25 / 30} → front-desk:61, setup:18, front-desk-setup:17, reservation:11, housekeeping-setup:9, common:1
- **1** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:141, front-desk:102, stores-and-inventory:93, engineering-and-maintenance:73
- **Sort by Code · type, lowest or A first** [radio] → NOWHERE
- **Sort by Code · type, highest or Z first** [radio] → NOWHERE
- **Sort by Surcharge, lowest or A first** [radio] → NOWHERE
- **Sort by Surcharge, highest or Z first** [radio] → NOWHERE
- **Mode type *** [select] {Cash / Card / Digital / Bank / Credit (city ledger) / Voucher / Transfer / Choose…} → setup:1
- **Reference required** [checkbox] → reservation:1
- **Card last 4 digits required** [checkbox] → NOWHERE
- **Visa** [checkbox] = Visa → front-desk:12, front-desk-setup:7, reservation:2, setup:1
- **Mastercard** [checkbox] = Mastercard → front-desk:5, reservation:2, setup:1
- **RuPay** [checkbox] = RuPay → front-desk:3, setup:1
- **Amex** [checkbox] = Amex → front-desk:3, setup:1
- **Diners** [checkbox] = Diners → front-desk:3
- **UnionPay** [checkbox] = UnionPay → front-desk:3
- **Surcharge %** [number] = 0 → laundry:3, laundry-setup:1
- **Allowed for refund** [checkbox] → NOWHERE
- **Same mode** [radio] = Same mode → NOWHERE
- **Cash** [radio] = Cash → user-and-access-management:222, general-ledger:50, front-desk:39, front-desk-setup:16, mis-and-budgeting:14, stores-and-inventory:13
- **Bank transfer** [radio] = Bank transfer → banquets-and-events:7, front-desk:7, reservation:5, analytics-and-reports:3, front-desk-setup:2, hr-and-payroll:2
- **Counts as cash in shift** [checkbox] → NOWHERE
- **Usable for advance deposits** [checkbox] → NOWHERE
- **Card type / network *** [text] = Visa → NOWHERE
- **Terminal name *** [text] = HDFC POS 1 → front-desk-setup:1
- **Bank / acquirer *** [text] = HDFC Bank → NOWHERE
- **Terminal ID (TID) *** [text] = 12345601 → NOWHERE
- **Merchant ID (MID)** [text] = MID-12345601 → NOWHERE
- **Counter *** [select] {Counter 1 / Counter 2 / Choose…} → front-desk:16, front-desk-setup:10, user-and-access-management:10, kitchen-display:6, restaurant-pos-setup:4, banquets-and-events-setup:3
- **Integrated with PMS** [checkbox] → NOWHERE
- **Supports pre-authorisation** [checkbox] → NOWHERE
- **Sort by When, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by When, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by User, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by User, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by Old → new, lowest or A first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Old → new, highest or Z first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Note, lowest or A first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1
- **Sort by Note, highest or Z first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1
- **Rows All rows Active only Inactive only** [select] {All rows / Active only / Inactive only} → front-desk-setup:10
- **Changed Any time In the last 7 days In the last 30 days Since the last** [select] {Any time / In the last 7 days / In the last 30 days / Since the last export} → front-desk-setup:10
- **Columns As shown on screen All columns** [select] {As shown on screen / All columns} → front-desk-setup:10, reservation:1, setup:1
- **Format Excel (.xlsx) CSV PDF** [select] {Excel (.xlsx) / CSV / PDF} → NOWHERE

## fds-13-cashier-counters-shifts

Table columns: Counter; Location; Opening float; Printers; Card machine; Key encoder; Status; Shift; Start; End; Type Type; Value Value; Used in the cash count; When When; User User; Setting; Old → new Old → new; Note Note

- **Rows per page 10 15 20 25 30** [select] {10 / 15 / 20 / 25 / 30} → front-desk:61, setup:18, front-desk-setup:17, reservation:11, housekeeping-setup:9, common:1
- **1** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:141, front-desk:102, stores-and-inventory:93, engineering-and-maintenance:73
- **Shift needed for payments** [checkbox] → NOWHERE
- **One open shift per user** [checkbox] → NOWHERE
- **Block logout with open shift** [checkbox] → NOWHERE
- **Blind cash count** [checkbox] → NOWHERE
- **Variance allowed without approval *** [number] = 100.00 → NOWHERE
- **Cash handover to finance required** [select] {At shift close / At day end / Not required} → NOWHERE
- **Card batch settlement check** [checkbox] → NOWHERE
- **Counter name *** [text] = Front Desk 1 → NOWHERE
- **Location** [text] = Lobby → engineering-and-maintenance:54, lost-and-found:22, housekeeping-setup:10, user-and-access-management:10, housekeeping:9, front-desk:7
- **Default opening float *** [number] = 5000.00 → NOWHERE
- **Receipt printer / A4 printer** [select] {RP-01 receipt · A4-01 / RP-02 receipt · A4-02 / –} → NOWHERE
- **HDFC-01** [checkbox] = HDFC-01 → front-desk:9, front-desk-setup:2
- **HDFC-02** [checkbox] = HDFC-02 → front-desk:4, front-desk-setup:4, common:1
- **Key encoder** [select] {Encoder 1 / Encoder 2 / –} → front-desk-setup:1
- **Shift 1 name** [text] = Morning → NOWHERE
- **Shift 1 start** [time] = 07:00 → NOWHERE
- **Shift 1 end** [time] = 15:00 → NOWHERE
- **Shift 2 name** [text] = Evening → NOWHERE
- **Shift 2 start** [time] = 15:00 → NOWHERE
- **Shift 2 end** [time] = 23:00 → NOWHERE
- **Shift 3 name** [text] = Night → NOWHERE
- **Shift 3 start** [time] = 23:00 → NOWHERE
- **Shift 3 end** [time] = 07:00 → NOWHERE
- **Sort by Type, lowest or A first** [radio] → front-desk:6, setup:6, reservation:5, front-desk-setup:4, housekeeping:4, general-ledger:2
- **Sort by Type, highest or Z first** [radio] → front-desk:6, setup:6, reservation:5, front-desk-setup:4, housekeeping:4, general-ledger:2
- **Sort by Value, lowest or A first** [radio] → stores-and-inventory:4, front-desk:3, cost-control:2, reservation:1
- **Sort by Value, highest or Z first** [radio] → stores-and-inventory:4, front-desk:3, cost-control:2, reservation:1
- **Use ₹500 note** [checkbox] → NOWHERE
- **Use ₹200 note** [checkbox] → NOWHERE
- **Use ₹100 note** [checkbox] → NOWHERE
- **Use ₹50 note** [checkbox] → NOWHERE
- **Use ₹20 note** [checkbox] → NOWHERE
- **Use ₹10 note** [checkbox] → NOWHERE
- **Use ₹20 coin** [checkbox] → NOWHERE
- **Use ₹10 coin** [checkbox] → NOWHERE
- **Use ₹5 coin** [checkbox] → NOWHERE
- **Use ₹2 coin** [checkbox] → NOWHERE
- **Use ₹1 coin** [checkbox] → NOWHERE
- **2** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:141, front-desk:102, stores-and-inventory:93, engineering-and-maintenance:73
- **Foreign currency count** [checkbox] → NOWHERE
- **Sort by When, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by When, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by User, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by User, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by Old → new, lowest or A first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Old → new, highest or Z first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Note, lowest or A first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1
- **Sort by Note, highest or Z first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1

## fds-14-foreign-exchange-settings

Table columns: Currency Currency; Today's buy rate (₹ per unit) Today's buy rate (₹ per unit); Effective date; Source; Entered by; Status; When When; User User; Setting; Old → new Old → new; Note Note

- **Foreign exchange enabled** [checkbox] → NOWHERE
- **Authorisation / licence no. *** [text] = FFMC/KL/2025/0187 → NOWHERE
- **Licence holder *** [text] = The Aviv Kochi – Meera Prem → NOWHERE
- **In-house guests only** [radio] = In-house guests only → front-desk:6
- **Registered guests** [radio] = Registered guests → front-desk-setup:4, front-desk:2
- **Travellers' cheques** [checkbox] = Travellers' cheques → front-desk:1
- **Passport mandatory** [checkbox] → NOWHERE
- **Commission %** [number] = 0 → general-ledger:12, mis-and-budgeting:11, receivables-payables-and-banking:5, front-desk-setup:4, general-ledger-setup:4, reservation:4
- **Limit per transaction (USD equivalent)** [number] = 3000.00 → front-desk:1
- **Limit per guest per stay (USD equivalent)** [number] = 10000.00 → NOWHERE
- **Encashment certificate numbering *** [text] = FX/26-27/0001 → NOWHERE
- **Rate must be entered daily** [checkbox] → NOWHERE
- **Sort by Currency, lowest or A first** [radio] → front-desk:3, setup:1
- **Sort by Currency, highest or Z first** [radio] → front-desk:3, setup:1
- **Sort by Today's buy rate (₹ per unit), lowest or A first** [radio] → NOWHERE
- **Sort by Today's buy rate (₹ per unit), highest or Z first** [radio] → NOWHERE
- **Rows per page 10 15 20 25 30** [select] {10 / 15 / 20 / 25 / 30} → front-desk:61, setup:18, front-desk-setup:17, reservation:11, housekeeping-setup:9, common:1
- **1** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:141, front-desk:102, stores-and-inventory:93, engineering-and-maintenance:73
- **Currency *** [select] {USD / EUR / GBP / AED / SGD / AUD / Choose…} → front-desk:9, front-desk-setup:6, restaurant-pos:5, setup:4, owner-app-and-multi-property:2, property-administration:2
- **Buy rate (₹ per unit) *** [number] = 88.0000 → front-desk-setup:2, front-desk:1
- **Month** [select] {Jan / Feb / Mar / Apr / May / Jun / Jul / Aug / Sep / Oct} → hr-and-payroll:207, front-desk:39, mis-and-budgeting:32, purchase:26, receivables-payables-and-banking:17, user-and-access-management:16
- **Year** [select] {2024 / 2025 / 2026 / 2027 / 2028 / 2029 / 2030} → hr-and-payroll:202, front-desk:40, mis-and-budgeting:31, reservation:15, engineering-and-maintenance:14, setup:14
- **2** [radio] = 02 → user-and-access-management:229, hr-and-payroll:221, general-ledger:141, front-desk:102, stores-and-inventory:93, engineering-and-maintenance:73
- **3** [radio] = 03 → user-and-access-management:229, hr-and-payroll:221, general-ledger:115, front-desk:102, stores-and-inventory:86, engineering-and-maintenance:73
- **4** [radio] = 04 → user-and-access-management:229, hr-and-payroll:221, general-ledger:125, front-desk:102, stores-and-inventory:90, engineering-and-maintenance:73
- **5** [radio] = 05 → user-and-access-management:229, hr-and-payroll:221, general-ledger:106, front-desk:102, stores-and-inventory:86, engineering-and-maintenance:72
- **6** [radio] = 06 → hr-and-payroll:221, general-ledger:141, user-and-access-management:106, front-desk:101, stores-and-inventory:93, engineering-and-maintenance:70
- **7** [radio] = 07 → hr-and-payroll:221, general-ledger:108, user-and-access-management:107, front-desk:102, stores-and-inventory:83, engineering-and-maintenance:70
- **8** [radio] = 08 → user-and-access-management:229, hr-and-payroll:221, general-ledger:112, front-desk:102, stores-and-inventory:91, engineering-and-maintenance:72
- **9** [radio] = 09 → user-and-access-management:229, hr-and-payroll:221, front-desk:102, general-ledger:93, stores-and-inventory:93, engineering-and-maintenance:73
- **10** [radio] = 10 → user-and-access-management:229, hr-and-payroll:221, general-ledger:141, front-desk:101, stores-and-inventory:76, purchase:60
- **11** [radio] = 11 → hr-and-payroll:108, front-desk:93, user-and-access-management:71, general-ledger:64, engineering-and-maintenance:57, purchase:50
- **12** [radio] = 12 → hr-and-payroll:221, front-desk:94, general-ledger:82, user-and-access-management:79, purchase:57, stores-and-inventory:57
- **13** [radio] = 13 → front-desk:85, hr-and-payroll:80, general-ledger:51, housekeeping:35, stores-and-inventory:32, user-and-access-management:31
- **14** [radio] = 14 → user-and-access-management:223, hr-and-payroll:212, front-desk:86, general-ledger:61, engineering-and-maintenance:52, purchase:44
- **15** [radio] = 15 → hr-and-payroll:216, front-desk:96, general-ledger:66, purchase:51, stores-and-inventory:46, engineering-and-maintenance:40
- **16** [radio] = 16 → front-desk:88, hr-and-payroll:82, general-ledger:56, stores-and-inventory:37, housekeeping:36, user-and-access-management:36
- **17** [radio] = 17 → front-desk:83, hr-and-payroll:73, general-ledger:68, user-and-access-management:61, housekeeping:39, stores-and-inventory:31
- **18** [radio] = 18 → hr-and-payroll:215, front-desk:93, general-ledger:65, purchase:55, user-and-access-management:47, engineering-and-maintenance:41
- **19** [radio] = 19 → hr-and-payroll:136, front-desk:86, general-ledger:57, engineering-and-maintenance:49, user-and-access-management:45, housekeeping:34
- **20** [radio] = 20 → hr-and-payroll:221, general-ledger:141, front-desk:101, stores-and-inventory:93, engineering-and-maintenance:71, purchase:70
- **21** [radio] = 21 → hr-and-payroll:206, front-desk:97, user-and-access-management:81, engineering-and-maintenance:57, general-ledger:55, stores-and-inventory:54
- **22** [radio] = 22 → hr-and-payroll:221, user-and-access-management:214, general-ledger:131, front-desk:99, stores-and-inventory:74, purchase:59
- **23** [radio] = 23 → hr-and-payroll:203, user-and-access-management:107, front-desk:81, engineering-and-maintenance:38, general-ledger:38, stores-and-inventory:28
- **24** [radio] = 24 → hr-and-payroll:104, front-desk:75, purchase:56, general-ledger:34, stores-and-inventory:34, engineering-and-maintenance:28
- **25** [radio] = 25 → hr-and-payroll:207, front-desk:91, engineering-and-maintenance:45, general-ledger:44, purchase:43, stores-and-inventory:32
- **26** [radio] = 26 → hr-and-payroll:221, general-ledger:141, front-desk:98, stores-and-inventory:93, purchase:70, user-and-access-management:61
- **27** [radio] = 27 → general-ledger:98, front-desk:77, hr-and-payroll:68, stores-and-inventory:33, engineering-and-maintenance:32, mis-and-budgeting:32
- **28** [radio] = 28 → front-desk:74, hr-and-payroll:65, stores-and-inventory:35, general-ledger:31, mis-and-budgeting:31, reservation:26
- **29** [radio] = 29 → front-desk:69, hr-and-payroll:61, user-and-access-management:38, general-ledger:33, purchase:27, reservation:25
- **30** [radio] = 30 → hr-and-payroll:218, user-and-access-management:205, front-desk:100, stores-and-inventory:69, general-ledger:65, purchase:64
- **31** [radio] = 31 → front-desk:82, hr-and-payroll:65, general-ledger:44, purchase:41, engineering-and-maintenance:38, user-and-access-management:38
- **Source** [text] = HDFC Bank card rate (demo) → general-ledger:89, receivables-payables-and-banking:27, purchase:20, reservation:13, dashboards-and-approvals:11, user-and-access-management:7
- **Sort by When, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by When, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by User, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by User, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by Old → new, lowest or A first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Old → new, highest or Z first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Note, lowest or A first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1
- **Sort by Note, highest or Z first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1

## fds-15-door-lock-key-settings

Table columns: Name; Counter; Status; When When; User User; Setting; Old → new Old → new; Note Note

- **Lock system / vendor *** [text] = Demo lock system (brand and mo → NOWHERE
- **Online** [radio] = Online → user-and-access-management:10, front-desk:6, integrations:5, reservation:5, front-desk-setup:4, setup:3
- **Offline encoder** [radio] = Offline encoder → NOWHERE
- **None (manual keys)** [radio] = None (manual keys) → hr-and-payroll:189, user-and-access-management:21, front-desk:20, reservation:8, housekeeping-setup:7, setup:5
- **Max keys per room *** [number] = 4 → NOWHERE
- **Check-out + grace** [radio] = Check-out + grace → NOWHERE
- **Departure date at check-out time** [radio] = Departure date at check-out ti → NOWHERE
- **Pool** [checkbox] = Pool → banquets-and-events:18, reservation:17, front-desk:14, housekeeping:10, housekeeping-setup:9, lost-and-found:8
- **Gym** [checkbox] = Gym → housekeeping-setup:4, engineering-setup:3, engineering-and-maintenance:2, front-desk:2, housekeeping:2, lost-and-found:2
- **Lift floors** [checkbox] = Lift floors → front-desk:2
- **Parking** [checkbox] = Parking → front-desk-setup:5, banquets-and-events:2, banquets-and-events-setup:2, front-desk:2, setup:2
- **Lost key fee** [select] {LKY – Lost key card fee ₹500.00 / None} → front-desk:5, front-desk-setup:1
- **Mobile key** [checkbox] → NOWHERE
- **Rows per page 10 15 20 25 30** [select] {10 / 15 / 20 / 25 / 30} → front-desk:61, setup:18, front-desk-setup:17, reservation:11, housekeeping-setup:9, common:1
- **1** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:141, front-desk:102, stores-and-inventory:93, engineering-and-maintenance:73
- **Encoder *** [select] {Choose… / Encoder 1 / Encoder 2} → integrations:5, front-desk:2, front-desk-setup:2, system-and-audit:1
- **Test room *** [text] = 305 → housekeeping-setup:1, integrations:1
- **Sort by When, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by When, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by User, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by User, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by Old → new, lowest or A first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Old → new, highest or Z first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Note, lowest or A first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1
- **Sort by Note, highest or Z first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1

## fds-16-devices-printers

Table columns: Device Device; Type Type; Counter Counter; Connection Connection; Default for documents Default for documents; Last test; Status; When When; User User; Setting; Old → new Old → new; Note Note

- **Counter All counters Front Desk 1 Front Desk 2** [select] {All counters / Front Desk 1 / Front Desk 2} → NOWHERE
- **Type All types ID scanner Passport (MRZ) reader Webcam Signature pad /** [select] {All types / ID scanner / Passport (MRZ) reader / Webcam / Signature pad / tablet / Receipt printer / A4 printer / Key encoder / Card terminal} → NOWHERE
- **Sort by Device, lowest or A first** [radio] → user-and-access-management:3
- **Sort by Device, highest or Z first** [radio] → user-and-access-management:3
- **Sort by Type, lowest or A first** [radio] → front-desk:6, setup:6, reservation:5, front-desk-setup:4, housekeeping:4, general-ledger:2
- **Sort by Type, highest or Z first** [radio] → front-desk:6, setup:6, reservation:5, front-desk-setup:4, housekeeping:4, general-ledger:2
- **Sort by Counter, lowest or A first** [radio] → NOWHERE
- **Sort by Counter, highest or Z first** [radio] → NOWHERE
- **Sort by Connection, lowest or A first** [radio] → integrations:1, setup:1
- **Sort by Connection, highest or Z first** [radio] → integrations:1, setup:1
- **Sort by Default for documents, lowest or A first** [radio] → NOWHERE
- **Sort by Default for documents, highest or Z first** [radio] → NOWHERE
- **Rows per page 10 15 20 25 30** [select] {10 / 15 / 20 / 25 / 30} → front-desk:61, setup:18, front-desk-setup:17, reservation:11, housekeeping-setup:9, common:1
- **1** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:141, front-desk:102, stores-and-inventory:93, engineering-and-maintenance:73
- **2** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:141, front-desk:102, stores-and-inventory:93, engineering-and-maintenance:73
- **Device type *** [select] {ID scanner / Passport (MRZ) reader / Webcam / Signature pad / tablet / Receipt printer / A4 printer / Key encoder / Card terminal / Choose…} → user-and-access-management:1
- **Counter *** [select] {Front Desk 1 / Front Desk 2 / Choose…} → front-desk:16, front-desk-setup:10, user-and-access-management:10, kitchen-display:6, restaurant-pos-setup:4, banquets-and-events-setup:3
- **Connection *** [select] {USB / Network / Bluetooth / Choose…} → integrations:29, setup:3, front-desk-setup:2, minibar-setup:1, restaurant-pos-setup:1, revenue-management:1
- **Registration card** [checkbox] = Registration card → front-desk:12, front-desk-setup:5, property-administration:5, user-and-access-management:4, stores-and-inventory:3, stores-setup:3
- **Receipt** [checkbox] = Receipt → purchase:40, front-desk:24, receivables-payables-and-banking:19, stores-and-inventory:17, front-desk-setup:9, general-ledger:9
- **Invoice** [checkbox] = Invoice → purchase:36, receivables-payables-and-banking:34, integrations:28, front-desk:27, stores-and-inventory:25, user-and-access-management:20
- **Voucher** [checkbox] = Voucher → general-ledger:133, user-and-access-management:15, front-desk:7, general-ledger-setup:6, restaurant-pos:5, reservation:4
- **Key slip** [checkbox] = Key slip → NOWHERE
- **Reports** [checkbox] = Reports → user-and-access-management:50, front-desk:21, analytics-and-reports:19, property-administration:16, housekeeping:14, hr-and-payroll:13
- **Sort by When, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by When, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by User, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by User, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by Old → new, lowest or A first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Old → new, highest or Z first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Note, lowest or A first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1
- **Sort by Note, highest or Z first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1
- **Rows All rows Active only Inactive only** [select] {All rows / Active only / Inactive only} → front-desk-setup:10
- **Changed Any time In the last 7 days In the last 30 days Since the last** [select] {Any time / In the last 7 days / In the last 30 days / Since the last export} → front-desk-setup:10
- **Columns As shown on screen All columns** [select] {As shown on screen / All columns} → front-desk-setup:10, reservation:1, setup:1
- **Format Excel (.xlsx) CSV PDF** [select] {Excel (.xlsx) / CSV / PDF} → NOWHERE

## fds-17-guest-request-complaint-types

Table columns: Code · name Code · name; Department Department; Time limit Time limit; Priority Priority; Chargeable Chargeable; Escalates to; Status; Category Category; Severity Severity; Level 1; Level 2; Level 3; When When; User User; Setting; Old → new Old → new; Note Note

- **Request types** [radio] → front-desk-setup:2
- **Complaint types** [radio] → user-and-access-management:4, front-desk-setup:2
- **Sort by Code · name, lowest or A first** [radio] → front-desk-setup:3, housekeeping-setup:2
- **Sort by Code · name, highest or Z first** [radio] → front-desk-setup:3, housekeeping-setup:2
- **Sort by Department, lowest or A first** [radio] → front-desk:4, front-desk-setup:2, setup:2, cost-control:1
- **Sort by Department, highest or Z first** [radio] → front-desk:4, front-desk-setup:2, setup:2, cost-control:1
- **Sort by Time limit, lowest or A first** [radio] → NOWHERE
- **Sort by Time limit, highest or Z first** [radio] → NOWHERE
- **Sort by Priority, lowest or A first** [radio] → front-desk:4, housekeeping-setup:1
- **Sort by Priority, highest or Z first** [radio] → front-desk:4, housekeeping-setup:1
- **Sort by Chargeable, lowest or A first** [radio] → NOWHERE
- **Sort by Chargeable, highest or Z first** [radio] → NOWHERE
- **Rows per page 10 15 20 25 30** [select] {10 / 15 / 20 / 25 / 30} → front-desk:61, setup:18, front-desk-setup:17, reservation:11, housekeeping-setup:9, common:1
- **1** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:141, front-desk:102, stores-and-inventory:93, engineering-and-maintenance:73
- **2** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:141, front-desk:102, stores-and-inventory:93, engineering-and-maintenance:73
- **Sort by Category, lowest or A first** [radio] → front-desk:3, front-desk-setup:3, setup:1
- **Sort by Category, highest or Z first** [radio] → front-desk:3, front-desk-setup:3, setup:1
- **Sort by Severity, lowest or A first** [radio] → NOWHERE
- **Sort by Severity, highest or Z first** [radio] → NOWHERE
- **Department *** [select] {Housekeeping / Engineering / F&B / Front office / Security / Concierge / IT / Choose…} → user-and-access-management:215, hr-and-payroll:204, general-ledger:120, stores-and-inventory:44, mis-and-budgeting:29, purchase:26
- **Time limit (minutes) *** [number] = 15 → engineering-and-maintenance:3, engineering-setup:3, housekeeping:2, front-desk-setup:1, hr-and-payroll-setup:1, purchase-setup:1
- **Priority default *** [select] {Low / Normal / High / Urgent} → front-desk-setup:1
- **Chargeable** [checkbox] → engineering-and-maintenance:23, front-desk:2, front-desk-setup:1, housekeeping:1, hr-and-payroll:1
- **Charge code** [select] { / TRN – Airport transfer / TRNL – Local taxi / SPA-02 – Ayurveda massage / LND – Laundry} → front-desk-setup:12, front-desk:9, general-ledger:6, minibar-setup:4, restaurant-pos:4, user-and-access-management:4
- **Escalate to (role) *** [select] {Duty Manager / Front Office Manager / General Manager} → finance-setup:1, front-desk:1, housekeeping:1
- **Guest callback required** [checkbox] → NOWHERE
- **Category / name *** [text] = Room → NOWHERE
- **Severity default *** [select] {Minor / Major / Critical} → NOWHERE
- **Escalation level 1 (minutes) *** [number] = 15 {Duty Manager / Front Office Manager / General Manager} → front-desk:1
- **Escalation level 2 (minutes)** [number] = 30 { / Duty Manager / Front Office Manager / General Manager} → front-desk:1
- **Escalation level 3 (minutes)** [number] = 120 { / Duty Manager / Front Office Manager / General Manager} → NOWHERE
- **Compensation allowed** [checkbox] → NOWHERE
- **Training** [checkbox] = Training → hr-and-payroll:3, user-and-access-management:2, front-desk:1, housekeeping:1, housekeeping-setup:1, hr-and-payroll-setup:1
- **Maintenance** [checkbox] = Maintenance → general-ledger:97, engineering-and-maintenance:73, user-and-access-management:50, mis-and-budgeting:13, front-desk:9, engineering-setup:6
- **Process** [checkbox] = Process → front-desk:15, laundry:9, reservation:5, front-desk-setup:3, analytics-and-reports:1, analytics-and-reports-setup:1
- **Guest expectation** [checkbox] = Guest expectation → front-desk:1
- **Vendor** [checkbox] = Vendor → user-and-access-management:227, purchase:53, stores-and-inventory:44, receivables-payables-and-banking:14, engineering-and-maintenance:13, laundry:9
- **Sort by When, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by When, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by User, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by User, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by Old → new, lowest or A first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Old → new, highest or Z first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Note, lowest or A first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1
- **Sort by Note, highest or Z first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1
- **Rows All rows Active only Inactive only** [select] {All rows / Active only / Inactive only} → front-desk-setup:10
- **Changed Any time In the last 7 days In the last 30 days Since the last** [select] {Any time / In the last 7 days / In the last 30 days / Since the last export} → front-desk-setup:10
- **Columns As shown on screen All columns** [select] {As shown on screen / All columns} → front-desk-setup:10, reservation:1, setup:1
- **Format Excel (.xlsx) CSV PDF** [select] {Excel (.xlsx) / CSV / PDF} → NOWHERE

## fds-18-wake-up-call-message-settings

Table columns: When When; User User; Setting; Old → new Old → new; Note Note

- **Alert desk before wake-up (minutes) *** [number] = 2 → NOWHERE
- **Retry count *** [number] = 2 → NOWHERE
- **Retry interval (minutes) *** [number] = 5 → NOWHERE
- **Send staff to room** [radio] = Send staff to room → NOWHERE
- **Notify duty manager** [radio] = Notify duty manager → NOWHERE
- **Recurring wake-up allowed** [checkbox] → NOWHERE
- **Printed slip** [checkbox] = Printed slip → front-desk:1
- **SMS** [checkbox] = SMS → user-and-access-management:183, integrations:29, lost-and-found:20, front-desk:7, reservation:5, front-desk-setup:4
- **WhatsApp** [checkbox] = WhatsApp → lost-and-found:29, integrations:28, front-desk:20, purchase:19, reservation:11, restaurant-pos:10
- **In-app** [checkbox] = In-app → purchase-setup:2, banquets-and-events:1, common:1, front-desk:1, housekeeping-setup:1
- **Notify guest of new message** [checkbox] → NOWHERE
- **Delete messages at check-out** [checkbox] → NOWHERE
- **Sort by When, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by When, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by User, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by User, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by Old → new, lowest or A first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Old → new, highest or Z first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Note, lowest or A first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1
- **Sort by Note, highest or Z first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1

## fds-19-front-desk-reason-codes

Table columns: Code; Reason text; Type; Note required; Status; Room move; When When; User User; Setting; Old → new Old → new; Note Note

- **Reason type All reason types Room move Upgrade Early departure Late ch** [select] {All reason types / Room move / Upgrade / Early departure / Late check-out waiver / Early check-in waiver / Allowance / Void / Refund / Re-open bill} → NOWHERE
- **Rows per page 10 15 20 25 30** [select] {10 / 15 / 20 / 25 / 30} → front-desk:61, setup:18, front-desk-setup:17, reservation:11, housekeeping-setup:9, common:1
- **1** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:141, front-desk:102, stores-and-inventory:93, engineering-and-maintenance:73
- **2** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:141, front-desk:102, stores-and-inventory:93, engineering-and-maintenance:73
- **3** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:115, front-desk:102, stores-and-inventory:86, engineering-and-maintenance:73
- **4** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:125, front-desk:102, stores-and-inventory:90, engineering-and-maintenance:73
- **5** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:106, front-desk:102, stores-and-inventory:86, engineering-and-maintenance:72
- **6** [radio] → hr-and-payroll:221, general-ledger:141, user-and-access-management:106, front-desk:101, stores-and-inventory:93, engineering-and-maintenance:70
- **7** [radio] → hr-and-payroll:221, general-ledger:108, user-and-access-management:107, front-desk:102, stores-and-inventory:83, engineering-and-maintenance:70
- **Reason type *** [select] {Room move / Upgrade / Early departure / Late check-out waiver / Early check-in waiver / Allowance / Void / Refund / Re-open bill / Credit note} → front-desk-setup:1, setup:1, stores-and-inventory:1
- **Text *** [text] = Guest requested a change → dashboards-and-approvals:11, reservation:5, front-desk-setup:3, setup:3, front-desk:2, housekeeping-setup:2
- **Note required** [checkbox] → NOWHERE
- **Sort by When, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by When, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by User, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by User, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by Old → new, lowest or A first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Old → new, highest or Z first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Note, lowest or A first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1
- **Sort by Note, highest or Z first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1
- **Rows All rows Active only Inactive only** [select] {All rows / Active only / Inactive only} → front-desk-setup:10
- **Changed Any time In the last 7 days In the last 30 days Since the last** [select] {Any time / In the last 7 days / In the last 30 days / Since the last export} → front-desk-setup:10
- **Columns As shown on screen All columns** [select] {As shown on screen / All columns} → front-desk-setup:10, reservation:1, setup:1
- **Format Excel (.xlsx) CSV PDF** [select] {Excel (.xlsx) / CSV / PDF} → NOWHERE

## fds-20-night-audit-settings

Table columns: Check Check; Step Step; Type Type; Fix screen Fix screen; Status; When When; User User; Setting; Old → new Old → new; Note Note

- **Audit time *** [time] = 02:00 → analytics-and-reports:3, front-desk-setup:2, setup:1
- **Earliest start *** [time] = 23:30 → front-desk:12
- **Night Auditor** [checkbox] = Night Auditor → user-and-access-management:222, front-desk:12, front-desk-setup:3, system-and-audit:1
- **Front Office Manager** [checkbox] = Front Office Manager → front-desk:21, dashboards-and-approvals:14, front-desk-setup:14, reservation:9, setup:8, hr-and-payroll:4
- **General Manager** [checkbox] = General Manager → hr-and-payroll:190, user-and-access-management:40, dashboards-and-approvals:12, front-desk:10, front-desk-setup:6, housekeeping-setup:6
- **Start** [checkbox] = Start → hr-and-payroll:191, engineering-and-maintenance:30, front-desk:24, housekeeping:16, housekeeping-setup:11, mis-and-budgeting:11
- **Checkout** [checkbox] = Checkout → front-desk:12, laundry:1
- **Room status** [checkbox] = Room status → front-desk:24, user-and-access-management:11, housekeeping:7, analytics-and-reports:6, housekeeping-setup:5, front-desk-setup:4
- **Expected arrivals** [checkbox] = Expected arrivals → front-desk:8, reservation:4, analytics-and-reports:1, analytics-and-reports-setup:1, front-desk-setup:1
- **Over-booking** [checkbox] = Over-booking → front-desk:12, reservation:3, setup:2
- **Pending bills** [checkbox] = Pending bills → front-desk:12, receivables-payables-and-banking:1
- **Pending banquet bookings** [checkbox] = Pending banquet bookings → front-desk:3
- **Open paymasters** [checkbox] = Open paymasters → front-desk:4
- **Cashiers & card batch** [checkbox] = Cashiers & card batch → front-desk:3
- **Pre-audit & process** [checkbox] = Pre-audit & process → front-desk:3
- **Finish & reports** [checkbox] = Finish & reports → front-desk:3
- **Non-guaranteed: release; guaranteed: charge per policy** [radio] = Non-guaranteed: release; guara → NOWHERE
- **Keep as late arrival** [radio] = Keep as late arrival → front-desk:2
- **Post room & tax** [checkbox] → front-desk:12
- **Post fixed charges and packages** [checkbox] → front-desk:2
- **Set occupied rooms dirty** [checkbox] → NOWHERE
- **Countdown before process (minutes) *** [number] = 5 → NOWHERE
- **Rollback on error** [checkbox] → NOWHERE
- **Open shifts** [checkbox] = Open shifts → front-desk:2
- **Unresolved due-outs** [checkbox] = Unresolved due-outs → front-desk:2
- **Unresolved arrivals** [checkbox] = Unresolved arrivals → front-desk:2
- **Card batch not settled** [checkbox] = Card batch not settled → front-desk:2
- **Form III overdue** [checkbox] = Form III overdue → front-desk:1
- **Rate variance** [checkbox] = Rate variance → front-desk:5, analytics-and-reports:1, analytics-and-reports-setup:1, front-desk-setup:1
- **High balance** [checkbox] = High balance → front-desk:6, analytics-and-reports:1, analytics-and-reports-setup:1, front-desk-setup:1
- **Room status mismatch** [checkbox] = Room status mismatch → front-desk:2
- **Flash report** [checkbox] = Flash report → analytics-and-reports:7, front-desk:5, user-and-access-management:5, analytics-and-reports-setup:3, front-desk-setup:3, owner-app-and-multi-property:2
- **Night audit pack** [checkbox] = Night audit pack → analytics-and-reports:3, front-desk:3, analytics-and-reports-setup:2, system-and-audit:2, front-desk-setup:1
- **In-house list** [checkbox] = In-house list → front-desk:2
- **Arrivals and departures** [checkbox] = Arrivals and departures → reservation:2, analytics-and-reports:1, dashboards-and-approvals:1, dashboards-and-approvals-setup:1
- **Cashier report** [checkbox] = Cashier report → front-desk:1
- **Manual (FD-37)** [radio] = Manual (FD-37) → engineering-and-maintenance:26, general-ledger:19, front-desk-setup:3, kitchen-display:3, revenue-management:2, setup:2
- **Automatic** [radio] = Automatic → user-and-access-management:224, hr-and-payroll:196, stores-and-inventory:58, purchase:42, integrations:26, mis-and-budgeting:26
- **Keep report packs** [select] {For ever – since the hotel opened / 10 years / 8 years (GST record rule)} → NOWHERE
- **Default file** [select] {PDF – one file per night (zip) / PDF – all nights in one file / Excel – one sheet per report} → NOWHERE
- **Allow download for any range of dates (Night Audit → history)** [checkbox] → NOWHERE
- **Prepare long ranges in the background and notify when ready** [checkbox] → NOWHERE
- **Who can download** [select] {Night Auditor, Front Office Manager, Accounts, General Manager / Front Office Manager and General Manager only} → NOWHERE
- **Sort by Check, lowest or A first** [radio] → reservation:2, front-desk:1
- **Sort by Check, highest or Z first** [radio] → reservation:2, front-desk:1
- **Sort by Step, lowest or A first** [radio] → front-desk:1, housekeeping-setup:1, setup:1
- **Sort by Step, highest or Z first** [radio] → front-desk:1, housekeeping-setup:1, setup:1
- **Sort by Type, lowest or A first** [radio] → front-desk:6, setup:6, reservation:5, front-desk-setup:4, housekeeping:4, general-ledger:2
- **Sort by Type, highest or Z first** [radio] → front-desk:6, setup:6, reservation:5, front-desk-setup:4, housekeeping:4, general-ledger:2
- **Sort by Fix screen, lowest or A first** [radio] → NOWHERE
- **Sort by Fix screen, highest or Z first** [radio] → NOWHERE
- **Check name *** [text] = Open cashier shifts → NOWHERE
- **Step *** [select] {1 Start / 2 Checkout / 3 Room status / 4 Expected arrivals / 5 Over-booking / 6 Pending bills / 7 Pending banquet bookings / 8 Open paymasters / 9 Cas} → front-desk:27, lost-and-found:18, receivables-payables-and-banking:10, housekeeping-setup:6, front-desk-setup:4, reservation:4
- **Blocking** [radio] = Blocking → front-desk:13, front-desk-setup:2, common:1
- **Warning** [radio] = Warning → front-desk:18, purchase:6, front-desk-setup:5, dashboards-and-approvals:4, minibar-setup:3, housekeeping-setup:2
- **What it checks *** [textarea] = Every cashier shift must be cl → front-desk:7
- **Fix screen *** [select] {FD-02 / FD-03 / FD-07 / FD-08 / FD-10 / FD-15 / FD-18 / FD-20 / FD-33 / FD-P33} → front-desk:12
- **Sort by When, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by When, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by User, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by User, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by Old → new, lowest or A first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Old → new, highest or Z first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Note, lowest or A first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1
- **Sort by Note, highest or Z first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1

## fds-21-house-information

Table columns: Name; Type; Location; Timings; Extension; Amenity; Rules; Contact; Number; When When; User User; Setting; Old → new Old → new; Note Note

- **Name row 1** [text] = Travancore Restaurant → NOWHERE
- **Type row 1** [text] = Restaurant → NOWHERE
- **Location row 1** [text] = Ground floor → NOWHERE
- **Timings row 1** [text] = 07:30–10:30 · 12:30–15:00 · 19 → NOWHERE
- **Extension row 1** [text] = 201 → NOWHERE
- **Name row 2** [text] = Seafood Grill → NOWHERE
- **Type row 2** [text] = Restaurant → NOWHERE
- **Location row 2** [text] = Poolside → NOWHERE
- **Timings row 2** [text] = 19:00–22:30 (October to March) → NOWHERE
- **Extension row 2** [text] = 202 → NOWHERE
- **Name row 3** [text] = Cochin Trade Bar → NOWHERE
- **Type row 3** [text] = Bar → NOWHERE
- **Location row 3** [text] = Ground floor → NOWHERE
- **Timings row 3** [text] = 11:00–23:00 → NOWHERE
- **Extension row 3** [text] = 203 → NOWHERE
- **Name row 4** [text] = In-room Dining → NOWHERE
- **Type row 4** [text] = Room service → NOWHERE
- **Location row 4** [text] = — → NOWHERE
- **Timings row 4** [text] = 24 hours → NOWHERE
- **Extension row 4** [text] = 204 → NOWHERE
- **Name row 5** [text] = Ayurvedic Centre → NOWHERE
- **Type row 5** [text] = Spa → NOWHERE
- **Location row 5** [text] = First floor → NOWHERE
- **Timings row 5** [text] = 09:00–19:00 (by appointment) → NOWHERE
- **Extension row 5** [text] = 205 → NOWHERE
- **Name row 6** [text] = Periyar Hall → NOWHERE
- **Type row 6** [text] = Banquet hall → NOWHERE
- **Location row 6** [text] = Ground floor → NOWHERE
- **Timings row 6** [text] = As booked → NOWHERE
- **Extension row 6** [text] = 206 → NOWHERE
- **Name row 7** [text] = Meenachil Hall → NOWHERE
- **Type row 7** [text] = Banquet hall → NOWHERE
- **Location row 7** [text] = Ground floor → NOWHERE
- **Timings row 7** [text] = As booked → NOWHERE
- **Extension row 7** [text] = 207 → NOWHERE
- **New Name** [text] → purchase-setup:1, setup:1
- **New Type** [text] → front-desk:1
- **New Location** [text] → engineering-setup:1
- **New Timings** [text] → NOWHERE
- **New Extension** [text] → NOWHERE
- **Wi-Fi network name** [text] = AvivGuest → NOWHERE
- **Parking** [text] = Free parking for guests – fore → front-desk-setup:5, banquets-and-events:2, banquets-and-events-setup:2, front-desk:2, setup:2
- **House rules** [textarea] = Pets are not allowed. Smoking  → front-desk:2, front-desk-setup:2
- **Local information** [textarea] = Fort Kochi 8 km · Mattancherry → NOWHERE
- **Check-in time** [time] = 15:00 → setup:3, front-desk:1, front-desk-setup:1, reservation:1
- **Check-out time** [time] = 12:00 → front-desk-setup:4, setup:3, front-desk:2, laundry:1
- **Amenity row 1** [text] = Swimming pool → NOWHERE
- **Rules row 1** [text] = Children under 12 with an adul → NOWHERE
- **Amenity row 2** [text] = Gym → NOWHERE
- **Rules row 2** [text] = Closed shoes required → NOWHERE
- **Amenity row 3** [text] = Spa / Ayurvedic Centre → NOWHERE
- **Rules row 3** [text] = Advance booking at the front d → NOWHERE
- **Amenity row 4** [text] = Business centre → NOWHERE
- **Rules row 4** [text] = Printing is charged (BCP) → NOWHERE
- **New Amenity** [text] → NOWHERE
- **New Rules** [text] → analytics-and-reports-setup:1, dashboards-and-approvals-setup:1, finance-setup:1, revenue-management-setup:1
- **Contact row 1** [text] = Ambulance → NOWHERE
- **Number row 1** [text] = 102 → NOWHERE
- **Contact row 2** [text] = Police → NOWHERE
- **Number row 2** [text] = 100 → NOWHERE
- **Contact row 3** [text] = Fire → NOWHERE
- **Number row 3** [text] = 101 → NOWHERE
- **Contact row 4** [text] = Nearest hospital (24-hour casu → NOWHERE
- **Number row 4** [text] = +91 484 2000 100 (demo) → NOWHERE
- **Contact row 5** [text] = Duty manager → NOWHERE
- **Number row 5** [text] = Ext. 100 → NOWHERE
- **Contact row 6** [text] = Security → NOWHERE
- **Number row 6** [text] = Ext. 110 → NOWHERE
- **New Contact** [text] → NOWHERE
- **New Number** [text] → setup:1
- **Sort by When, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by When, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by User, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by User, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by Old → new, lowest or A first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Old → new, highest or Z first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Note, lowest or A first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1
- **Sort by Note, highest or Z first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1

## fds-22-front-desk-roles-limits

Table columns: Action Action; Front Desk Agent Front Desk Agent; Cashier Cashier; Night Auditor Night Auditor; Duty Manager Duty Manager; Front Office Manager Front Office Manager; General Manager General Manager; Front Desk Agent Rahul Vijay, Sneha Joseph Front Desk Agent Rahul Vijay, Sneha Joseph; Cashier Sneha Joseph (Counter 1) Cashier Sneha Joseph (Counter 1); Night Auditor Thomas Kurian Night Auditor Thomas Kurian; Duty Manager Duty / resident managers Duty Manager Duty / resident managers; Front Office Manager Meera Prem Front Office Manager Meera Prem; General Manager Vikram Nathan General Manager Vikram Nathan; Allowance per posting GM: no limit. Hotel rule: desk 5 %, Front Office / Duty Manager 15 %, above that the GM; When When; User User; Setting; Old → new Old → new; Note Note

- **Sort by Action, lowest or A first** [radio] → front-desk:5, setup:2, system-and-audit:2, user-and-access-management:2, housekeeping:1, property-administration:1
- **Sort by Action, highest or Z first** [radio] → front-desk:5, setup:2, system-and-audit:2, user-and-access-management:2, housekeeping:1, property-administration:1
- **Sort by Front Desk Agent, lowest or A first** [radio] → NOWHERE
- **Sort by Front Desk Agent, highest or Z first** [radio] → NOWHERE
- **Sort by Cashier, lowest or A first** [radio] → front-desk:1
- **Sort by Cashier, highest or Z first** [radio] → front-desk:1
- **Sort by Night Auditor, lowest or A first** [radio] → NOWHERE
- **Sort by Night Auditor, highest or Z first** [radio] → NOWHERE
- **Sort by Duty Manager, lowest or A first** [radio] → NOWHERE
- **Sort by Duty Manager, highest or Z first** [radio] → NOWHERE
- **Sort by Front Office Manager, lowest or A first** [radio] → setup:1
- **Sort by Front Office Manager, highest or Z first** [radio] → setup:1
- **Sort by General Manager, lowest or A first** [radio] → NOWHERE
- **Sort by General Manager, highest or Z first** [radio] → NOWHERE
- **Rows per page 10 15 20 25 30** [select] {10 / 15 / 20 / 25 / 30} → front-desk:61, setup:18, front-desk-setup:17, reservation:11, housekeeping-setup:9, common:1
- **1** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:141, front-desk:102, stores-and-inventory:93, engineering-and-maintenance:73
- **2** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:141, front-desk:102, stores-and-inventory:93, engineering-and-maintenance:73
- **Sort by Front Desk Agent Rahul Vijay, Sneha Joseph, lowest or A first** [radio] → NOWHERE
- **Sort by Front Desk Agent Rahul Vijay, Sneha Joseph, highest or Z first** [radio] → NOWHERE
- **Sort by Cashier Sneha Joseph (Counter 1), lowest or A first** [radio] → NOWHERE
- **Sort by Cashier Sneha Joseph (Counter 1), highest or Z first** [radio] → NOWHERE
- **Sort by Night Auditor Thomas Kurian, lowest or A first** [radio] → NOWHERE
- **Sort by Night Auditor Thomas Kurian, highest or Z first** [radio] → NOWHERE
- **Sort by Duty Manager Duty / resident managers, lowest or A first** [radio] → NOWHERE
- **Sort by Duty Manager Duty / resident managers, highest or Z first** [radio] → NOWHERE
- **Sort by Front Office Manager Meera Prem, lowest or A first** [radio] → NOWHERE
- **Sort by Front Office Manager Meera Prem, highest or Z first** [radio] → NOWHERE
- **Sort by General Manager Vikram Nathan, lowest or A first** [radio] → NOWHERE
- **Sort by General Manager Vikram Nathan, highest or Z first** [radio] → NOWHERE
- **Allowance per posting percent, Front Desk Agent** [number] = 5 → NOWHERE
- **Allowance per posting amount, Front Desk Agent** [number] = 500 → NOWHERE
- **Allowance per posting percent, Cashier** [number] → NOWHERE
- **Allowance per posting amount, Cashier** [number] → NOWHERE
- **Allowance per posting percent, Night Auditor** [number] → NOWHERE
- **Allowance per posting amount, Night Auditor** [number] → NOWHERE
- **Allowance per posting percent, Duty Manager** [number] = 15 → NOWHERE
- **Allowance per posting amount, Duty Manager** [number] = 2000 → NOWHERE
- **Allowance per posting percent, Front Office Manager** [number] = 15 → NOWHERE
- **Allowance per posting amount, Front Office Manager** [number] = 10000 → NOWHERE
- **Allowance per posting percent, General Manager** [number] → NOWHERE
- **Allowance per posting amount, General Manager** [number] → NOWHERE
- **Void a same-day posting, Front Desk Agent** [checkbox] → NOWHERE
- **Void a same-day posting, Cashier** [checkbox] → NOWHERE
- **Void a same-day posting, Night Auditor** [checkbox] → NOWHERE
- **Void a same-day posting, Duty Manager** [checkbox] → NOWHERE
- **Void a same-day posting, Front Office Manager** [checkbox] → NOWHERE
- **Void a same-day posting, General Manager** [checkbox] → NOWHERE
- **Refund to guest, Front Desk Agent** [number] → NOWHERE
- **Refund to guest, Cashier** [number] → NOWHERE
- **Refund to guest, Night Auditor** [number] → NOWHERE
- **Refund to guest, Duty Manager** [number] → NOWHERE
- **Refund to guest, Front Office Manager** [number] = 10000 → NOWHERE
- **Refund to guest, General Manager** [number] → NOWHERE
- **Paid-out per transaction, Front Desk Agent** [number] = 2000 → NOWHERE
- **Paid-out per transaction, Cashier** [number] = 2000 → NOWHERE
- **Paid-out per transaction, Night Auditor** [number] → NOWHERE
- **Paid-out per transaction, Duty Manager** [number] = 5000 → NOWHERE
- **Paid-out per transaction, Front Office Manager** [number] = 10000 → NOWHERE
- **Paid-out per transaction, General Manager** [number] → NOWHERE
- **Cash difference at shift close, Front Desk Agent** [number] → NOWHERE
- **Cash difference at shift close, Cashier** [number] → NOWHERE
- **Cash difference at shift close, Night Auditor** [number] → NOWHERE
- **Cash difference at shift close, Duty Manager** [number] = 500 → NOWHERE
- **Cash difference at shift close, Front Office Manager** [number] → NOWHERE
- **Cash difference at shift close, General Manager** [number] → NOWHERE
- **Rate change during stay (% below current), Front Desk Agent** [number] = 0 → NOWHERE
- **Rate change during stay (% below current), Cashier** [number] → NOWHERE
- **Rate change during stay (% below current), Night Auditor** [number] → NOWHERE
- **Rate change during stay (% below current), Duty Manager** [number] = 10 → NOWHERE
- **Rate change during stay (% below current), Front Office Manager** [number] = 20 → NOWHERE
- **Rate change during stay (% below current), General Manager** [number] → NOWHERE
- **Free upgrade (categories), Front Desk Agent** [number] = 1 → NOWHERE
- **Free upgrade (categories), Cashier** [number] → NOWHERE
- **Free upgrade (categories), Night Auditor** [number] → NOWHERE
- **Free upgrade (categories), Duty Manager** [number] = 1 → NOWHERE
- **Free upgrade (categories), Front Office Manager** [number] = 2 → NOWHERE
- **Free upgrade (categories), General Manager** [number] → NOWHERE
- **Waive early check-in / late check-out, Front Desk Agent** [checkbox] → NOWHERE
- **Waive early check-in / late check-out, Cashier** [checkbox] → NOWHERE
- **Waive early check-in / late check-out, Night Auditor** [checkbox] → NOWHERE
- **Waive early check-in / late check-out, Duty Manager** [checkbox] → NOWHERE
- **Waive early check-in / late check-out, Front Office Manager** [checkbox] → NOWHERE
- **Waive early check-in / late check-out, General Manager** [checkbox] → NOWHERE
- **Dirty room override, Front Desk Agent** [checkbox] → NOWHERE
- **Dirty room override, Cashier** [checkbox] → NOWHERE
- **Dirty room override, Night Auditor** [checkbox] → NOWHERE
- **Dirty room override, Duty Manager** [checkbox] → NOWHERE
- **Dirty room override, Front Office Manager** [checkbox] → NOWHERE
- **Dirty room override, General Manager** [checkbox] → NOWHERE
- **Check-in without deposit, Front Desk Agent** [checkbox] → NOWHERE
- **Check-in without deposit, Cashier** [checkbox] → NOWHERE
- **Check-in without deposit, Night Auditor** [checkbox] → NOWHERE
- **Check-in without deposit, Duty Manager** [checkbox] → NOWHERE
- **Check-in without deposit, Front Office Manager** [checkbox] → NOWHERE
- **Check-in without deposit, General Manager** [checkbox] → NOWHERE
- **Credit limit override, Front Desk Agent** [number] → NOWHERE
- **Credit limit override, Cashier** [number] → NOWHERE
- **Credit limit override, Night Auditor** [number] → NOWHERE
- **Credit limit override, Duty Manager** [number] → NOWHERE
- **Credit limit override, Front Office Manager** [number] = 25000 → NOWHERE
- **Credit limit override, General Manager** [number] → NOWHERE
- **Re-open a settled bill / credit note, Front Desk Agent** [checkbox] → NOWHERE
- **Re-open a settled bill / credit note, Cashier** [checkbox] → NOWHERE
- **Re-open a settled bill / credit note, Night Auditor** [checkbox] → NOWHERE
- **Re-open a settled bill / credit note, Duty Manager** [checkbox] → NOWHERE
- **Re-open a settled bill / credit note, Front Office Manager** [checkbox] → NOWHERE
- **Re-open a settled bill / credit note, General Manager** [checkbox] → NOWHERE
- **Escalation time (minutes), Front Desk Agent** [number] = 30 → NOWHERE
- **Escalation time (minutes), Cashier** [number] = 30 → NOWHERE
- **Escalation time (minutes), Night Auditor** [number] = 30 → NOWHERE
- **Escalation time (minutes), Duty Manager** [number] = 30 → NOWHERE
- **Escalation time (minutes), Front Office Manager** [number] = 30 → NOWHERE
- **Escalation time (minutes), General Manager** [number] = 30 → NOWHERE
- **Next approver for Front Desk Agent** [select] {Duty Manager / Front Office Manager / General Manager / Resident Manager} → NOWHERE
- **Next approver for Cashier** [select] {Duty Manager / Front Office Manager / General Manager / Resident Manager} → NOWHERE
- **Next approver for Night Auditor** [select] {Duty Manager / Front Office Manager / General Manager / Resident Manager} → NOWHERE
- **Next approver for Duty Manager** [select] {Duty Manager / Front Office Manager / General Manager / Resident Manager} → NOWHERE
- **Next approver for Front Office Manager** [select] {Duty Manager / Front Office Manager / General Manager / Resident Manager} → NOWHERE
- **Next approver for General Manager** [select] {Duty Manager / Front Office Manager / General Manager / Resident Manager} → NOWHERE
- **Sort by When, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by When, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by User, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by User, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by Old → new, lowest or A first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Old → new, highest or Z first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Note, lowest or A first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1
- **Sort by Note, highest or Z first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1

## fds-23-report-distribution

Table columns: When When; User User; Setting; Old → new Old → new; Note Note

- **Report All reports FD-R21 – Advance deposit ledger FD-R05 – Cashier sh** [select] {All reports / FD-R21 – Advance deposit ledger / FD-R05 – Cashier shift report / FD-R22 – Front desk cash book / FD-R12 – Flash report (occupancy, ADR,} → NOWHERE
- **Report *** [select] {Choose… / FD-R21 – Advance deposit ledger / FD-R05 – Cashier shift report / FD-R22 – Front desk cash book / FD-R12 – Flash report (occupancy, ADR, Rev} → hr-and-payroll:202, front-desk:53, user-and-access-management:52, restaurant-pos:27, housekeeping:26, analytics-and-reports:19
- **PDF** [radio] = PDF → user-and-access-management:221, hr-and-payroll:213, general-ledger:116, stores-and-inventory:80, purchase:42, engineering-and-maintenance:39
- **Excel** [radio] = Excel → user-and-access-management:222, general-ledger:111, stores-and-inventory:79, cost-control:32, purchase:28, receivables-payables-and-banking:26
- **When *** [select] {After night audit / Daily at time / Weekly day + time / Monthly day} → user-and-access-management:190, hr-and-payroll:185, front-desk:102, front-desk-setup:35, engineering-and-maintenance:31, setup:26
- **Vikram Nathan (GM)** [checkbox] = Vikram Nathan (GM) → hr-and-payroll:20, receivables-payables-and-banking:14, user-and-access-management:12, purchase:7, analytics-and-reports:6, dashboards-and-approvals:6
- **Meera Prem (FOM)** [checkbox] = Meera Prem (FOM) → front-desk-setup:31, lost-and-found:30, front-desk:25, integrations:21, hr-and-payroll:8, housekeeping:6
- **Owner – owner@avivkochi.example** [checkbox] = Owner – owner@avivkochi.exampl → NOWHERE
- **George Mathew (Accounts)** [checkbox] = George Mathew (Accounts) → user-and-access-management:7, banquets-and-events:4, analytics-and-reports:2, banquets-and-events-setup:2, dashboards-and-approvals:2, lost-and-found:2
- **Extra e-mail addresses** [email] → NOWHERE
- **Filters** [text] = Default → general-ledger:88, front-desk:43, housekeeping:27, engineering-and-maintenance:18, laundry:16, linen-and-amenities:16
- **Sort by When, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by When, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by User, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by User, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by Old → new, lowest or A first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Old → new, highest or Z first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Note, lowest or A first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1
- **Sort by Note, highest or Z first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1

## fds-24-lost-found-luggage-locker-settings

Table columns: Category Category; Examples Examples; Retention Retention; Default storage Default storage; After retention After retention; Status; Location Location; Type Type; Capacity Capacity; Locker Locker; Size Size; Location; Key type; Charge per day; Lost key fee; When When; User User; Setting; Old → new Old → new; Note Note

- **Item numbering *** [text] = LF-YYYY-0001 → NOWHERE
- **Guest notification template** [select] {Lost & found – item found / Lost & found – item shipped} → NOWHERE
- **Valuables need two-person sign-off** [checkbox] → NOWHERE
- **Tag numbering *** [text] = LG-0001 → NOWHERE
- **Free storage days *** [number] = 1 → NOWHERE
- **Charge per bag per day after free days** [number] = 100.00 → NOWHERE
- **Maximum storage days** [number] = 30 → NOWHERE
- **Tag / receipt** [checkbox] = Tag / receipt → NOWHERE
- **ID** [checkbox] = ID → user-and-access-management:227, hr-and-payroll:214, front-desk:97, lost-and-found:39, purchase:38, engineering-and-maintenance:35
- **Signature** [checkbox] = Signature → lost-and-found:26, front-desk:20, purchase:18, stores-and-inventory:11, front-desk-setup:8, linen-and-amenities:4
- **Sort by Category, lowest or A first** [radio] → front-desk:3, front-desk-setup:3, setup:1
- **Sort by Category, highest or Z first** [radio] → front-desk:3, front-desk-setup:3, setup:1
- **Sort by Examples, lowest or A first** [radio] → NOWHERE
- **Sort by Examples, highest or Z first** [radio] → NOWHERE
- **Sort by Retention, lowest or A first** [radio] → NOWHERE
- **Sort by Retention, highest or Z first** [radio] → NOWHERE
- **Sort by Default storage, lowest or A first** [radio] → NOWHERE
- **Sort by Default storage, highest or Z first** [radio] → NOWHERE
- **Sort by After retention, lowest or A first** [radio] → NOWHERE
- **Sort by After retention, highest or Z first** [radio] → NOWHERE
- **Sort by Location, lowest or A first** [radio] → front-desk:1, laundry:1, laundry-setup:1, user-and-access-management:1
- **Sort by Location, highest or Z first** [radio] → front-desk:1, laundry:1, laundry-setup:1, user-and-access-management:1
- **Sort by Type, lowest or A first** [radio] → front-desk:6, setup:6, reservation:5, front-desk-setup:4, housekeeping:4, general-ledger:2
- **Sort by Type, highest or Z first** [radio] → front-desk:6, setup:6, reservation:5, front-desk-setup:4, housekeeping:4, general-ledger:2
- **Sort by Capacity, lowest or A first** [radio] → NOWHERE
- **Sort by Capacity, highest or Z first** [radio] → NOWHERE
- **Category *** [text] = Valuable → engineering-and-maintenance:55, purchase:42, front-desk:11, lost-and-found:8, property-administration:8, restaurant-pos:6
- **Retention days *** [number] = 180 → NOWHERE
- **Default storage *** [select] {Front office safe / Housekeeping store / Luggage room 1 / Choose…} → lost-and-found-setup:1
- **After retention *** [select] {Donate / Discard / Hand to police / authority / Give to finder (policy) / Choose…} → system-and-audit:1
- **Type *** [select] {Safe / Store room / Luggage room / Choose…} → hr-and-payroll:194, user-and-access-management:192, front-desk:51, general-ledger:43, purchase:36, front-desk-setup:25
- **Capacity** [number] = 20 → setup:4, laundry:3, laundry-setup:3, revenue-management:2, banquets-and-events-setup:1, engineering-setup:1
- **Sort by Locker, lowest or A first** [radio] → front-desk:2
- **Sort by Locker, highest or Z first** [radio] → front-desk:2
- **Sort by Size, lowest or A first** [radio] → NOWHERE
- **Sort by Size, highest or Z first** [radio] → NOWHERE
- **Rows per page 10 15 20 25 30** [select] {10 / 15 / 20 / 25 / 30} → front-desk:61, setup:18, front-desk-setup:17, reservation:11, housekeeping-setup:9, common:1
- **1** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:141, front-desk:102, stores-and-inventory:93, engineering-and-maintenance:73
- **2** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:141, front-desk:102, stores-and-inventory:93, engineering-and-maintenance:73
- **Locker number *** [text] = L-01 → NOWHERE
- **Size** [select] { / Small / Medium / Large} → lost-and-found:13, linen-and-amenities-setup:4, front-desk-setup:3, linen-and-amenities:3, stores-and-inventory:3, cost-control-setup:2
- **Location** [text] = Front office safe room → engineering-and-maintenance:54, lost-and-found:22, housekeeping-setup:10, user-and-access-management:10, housekeeping:9, front-desk:7
- **Single key** [radio] = Single key → NOWHERE
- **Dual key** [radio] = Dual key → front-desk:3
- **Charge per day** [number] = 0.00 → NOWHERE
- **Lost key fee** [number] = 1000.00 → front-desk:5, front-desk-setup:1
- **Sort by When, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by When, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by User, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by User, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by Old → new, lowest or A first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Old → new, highest or Z first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Note, lowest or A first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1
- **Sort by Note, highest or Z first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1

## fds-25-visitor-log-book-settings

Table columns: Category Category; Used for Used for; Department Department; Default priority Default priority; Status; When When; User User; Setting; Old → new Old → new; Note Note

- **Yes** [radio] = Yes → front-desk:40, engineering-and-maintenance:17, reservation:17, front-desk-setup:9, housekeeping-setup:8, analytics-and-reports:6
- **Only with guest consent** [radio] = Only with guest consent → NOWHERE
- **No (lobby only)** [radio] = No (lobby only) → user-and-access-management:229, hr-and-payroll:219, general-ledger:141, front-desk:102, stores-and-inventory:75, engineering-and-maintenance:72
- **Visiting hours from *** [time] = 08:00 → NOWHERE
- **Visiting hours to *** [time] = 22:00 → NOWHERE
- **ID required for visitors** [checkbox] → NOWHERE
- **Visitor pass numbering *** [text] = VP-0001 → NOWHERE
- **Max visitors per room at a time** [number] = 4 → NOWHERE
- **Not allowed** [radio] = Not allowed → front-desk-setup:3, lost-and-found-setup:3, setup:3, reservation:2, front-desk:1, integrations:1
- **Register as sharer with charge** [radio] = Register as sharer with charge → NOWHERE
- **Acknowledgement at shift start** [checkbox] → housekeeping:1
- **Low** [checkbox] = Low → hr-and-payroll:200, front-desk:80, user-and-access-management:42, purchase:39, housekeeping:33, front-desk-setup:30
- **Normal** [checkbox] = Normal → engineering-and-maintenance:22, purchase:17, front-desk:7, engineering-setup:6, housekeeping:3, laundry:3
- **High** [checkbox] = High → user-and-access-management:222, hr-and-payroll:188, front-desk:66, housekeeping:29, front-desk-setup:27, reservation:25
- **Critical** [checkbox] = Critical → engineering-and-maintenance:17, engineering-setup:5, housekeeping:4, dashboards-and-approvals:3, front-desk:3, housekeeping-setup:2
- **Overdue alert to *** [select] {Duty Manager / Front Office Manager} → NOWHERE
- **Sort by Category, lowest or A first** [radio] → front-desk:3, front-desk-setup:3, setup:1
- **Sort by Category, highest or Z first** [radio] → front-desk:3, front-desk-setup:3, setup:1
- **Sort by Used for, lowest or A first** [radio] → NOWHERE
- **Sort by Used for, highest or Z first** [radio] → NOWHERE
- **Sort by Department, lowest or A first** [radio] → front-desk:4, front-desk-setup:2, setup:2, cost-control:1
- **Sort by Department, highest or Z first** [radio] → front-desk:4, front-desk-setup:2, setup:2, cost-control:1
- **Sort by Default priority, lowest or A first** [radio] → NOWHERE
- **Sort by Default priority, highest or Z first** [radio] → NOWHERE
- **Rows per page 10 15 20 25 30** [select] {10 / 15 / 20 / 25 / 30} → front-desk:61, setup:18, front-desk-setup:17, reservation:11, housekeeping-setup:9, common:1
- **1** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:141, front-desk:102, stores-and-inventory:93, engineering-and-maintenance:73
- **Log book** [radio] = Log book → user-and-access-management:14, front-desk:6, housekeeping:4, front-desk-setup:3, analytics-and-reports:1, analytics-and-reports-setup:1
- **Traces** [radio] = Traces → user-and-access-management:9, front-desk:2, front-desk-setup:1, tax-and-compliance:1
- **Both** [radio] = Both → integrations:22, lost-and-found:9, housekeeping:5, front-desk:4, front-desk-setup:3, setup:3
- **Category *** [text] = Guest → engineering-and-maintenance:55, purchase:42, front-desk:11, lost-and-found:8, property-administration:8, restaurant-pos:6
- **Department** [select] { / Housekeeping / Engineering / F&B / Front office / Security / Concierge / IT} → user-and-access-management:215, hr-and-payroll:204, general-ledger:120, stores-and-inventory:44, mis-and-budgeting:29, purchase:26
- **Default priority** [select] {Low / Normal / High / Critical} → engineering-and-maintenance:2, engineering-setup:2, housekeeping:1
- **Sort by When, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by When, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by User, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by User, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by Old → new, lowest or A first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Old → new, highest or Z first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Note, lowest or A first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1
- **Sort by Note, highest or Z first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1

## fds-26-concierge-transport-setup

Table columns: Vendor Vendor; Contact Contact; Vehicle Vehicle; Airport pickup Airport pickup; Local 8 h Local 8 h; Outstation Outstation; Status; Tour / activity Tour / activity; Duration / start times Duration / start times; Price per adult Price per adult; Price per child Price per child; Charge code Charge code; Service type Service type; Department Department; Posting Posting; Trip type Trip type; Guest price; Airport pickup; When When; User User; Setting; Old → new Old → new; Note Note

- **Vendors & vehicles** [radio] → NOWHERE
- **Tours & activities** [radio] → front-desk:1
- **Concierge service types** [radio] → NOWHERE
- **Sort by Vendor, lowest or A first** [radio] → front-desk:2, receivables-payables-and-banking:2, purchase-setup:1
- **Sort by Vendor, highest or Z first** [radio] → front-desk:2, receivables-payables-and-banking:2, purchase-setup:1
- **Sort by Contact, lowest or A first** [radio] → NOWHERE
- **Sort by Contact, highest or Z first** [radio] → NOWHERE
- **Sort by Vehicle, lowest or A first** [radio] → NOWHERE
- **Sort by Vehicle, highest or Z first** [radio] → NOWHERE
- **Sort by Airport pickup, lowest or A first** [radio] → NOWHERE
- **Sort by Airport pickup, highest or Z first** [radio] → NOWHERE
- **Sort by Local 8 h, lowest or A first** [radio] → NOWHERE
- **Sort by Local 8 h, highest or Z first** [radio] → NOWHERE
- **Sort by Outstation, lowest or A first** [radio] → NOWHERE
- **Sort by Outstation, highest or Z first** [radio] → NOWHERE
- **Rows per page 10 15 20 25 30** [select] {10 / 15 / 20 / 25 / 30} → front-desk:61, setup:18, front-desk-setup:17, reservation:11, housekeeping-setup:9, common:1
- **1** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:141, front-desk:102, stores-and-inventory:93, engineering-and-maintenance:73
- **Sort by Tour / activity, lowest or A first** [radio] → NOWHERE
- **Sort by Tour / activity, highest or Z first** [radio] → NOWHERE
- **Sort by Duration / start times, lowest or A first** [radio] → NOWHERE
- **Sort by Duration / start times, highest or Z first** [radio] → NOWHERE
- **Sort by Price per adult, lowest or A first** [radio] → NOWHERE
- **Sort by Price per adult, highest or Z first** [radio] → NOWHERE
- **Sort by Price per child, lowest or A first** [radio] → NOWHERE
- **Sort by Price per child, highest or Z first** [radio] → NOWHERE
- **Sort by Charge code, lowest or A first** [radio] → front-desk-setup:1
- **Sort by Charge code, highest or Z first** [radio] → front-desk-setup:1
- **Sort by Service type, lowest or A first** [radio] → NOWHERE
- **Sort by Service type, highest or Z first** [radio] → NOWHERE
- **Sort by Department, lowest or A first** [radio] → front-desk:4, front-desk-setup:2, setup:2, cost-control:1
- **Sort by Department, highest or Z first** [radio] → front-desk:4, front-desk-setup:2, setup:2, cost-control:1
- **Sort by Posting, lowest or A first** [radio] → NOWHERE
- **Sort by Posting, highest or Z first** [radio] → NOWHERE
- **Vendor name *** [text] = Kochi Cabs → NOWHERE
- **Contact person** [text] = Meenu Prem → banquets-and-events:8, front-desk:1, purchase-setup:1, reservation:1
- **Mobile *** [tel] = +91 98470 22110 → hr-and-payroll:190, user-and-access-management:190, front-desk:19, reservation:17, lost-and-found:6, setup:6
- **Vehicle type *** [select] {Sedan / SUV / Tempo traveller / Luxury / Bus / Choose…} → front-desk-setup:2, front-desk:1
- **Charge code *** [select] {TRN – Airport transfer / TRNL – Local taxi / sightseeing / Choose… / TOUR – Tours and activities / SPA-01 – Ayurveda session} → front-desk-setup:12, front-desk:9, general-ledger:6, minibar-setup:4, restaurant-pos:4, user-and-access-management:4
- **Commission / cost** [number] → NOWHERE
- **Sort by Trip type, lowest or A first** [radio] → NOWHERE
- **Sort by Trip type, highest or Z first** [radio] → NOWHERE
- **Guest price Airport pickup** [number] = 1800 → NOWHERE
- **Guest price Airport drop** [number] = 1800 → NOWHERE
- **Guest price Railway** [number] = 700 → NOWHERE
- **Guest price Local 4 h** [number] = 1500 → NOWHERE
- **Guest price Local 8 h** [number] = 2500 → NOWHERE
- **Guest price Outstation per km** [number] = 14 → NOWHERE
- **Vendor** [select] {Backwater Travels / Kochi Cabs / Aviv Concierge / Ayurvedic Centre} → user-and-access-management:227, purchase:53, stores-and-inventory:44, receivables-payables-and-banking:14, engineering-and-maintenance:13, laundry:9
- **Duration / start times** [text] = 09:00 · 14:00 · 4 hours → NOWHERE
- **Price per adult *** [number] = 2500.00 → NOWHERE
- **Price per child *** [number] = 1500.00 → NOWHERE
- **Service type *** [text] = Restaurant reservation outside → user-and-access-management:6, dashboards-and-approvals-setup:1, laundry-setup:1
- **Department *** [select] {Concierge / Front office / Housekeeping / Choose…} → user-and-access-management:215, hr-and-payroll:204, general-ledger:120, stores-and-inventory:44, mis-and-budgeting:29, purchase:26
- **Posting** [select] {No charge / Paid-out (PO) / TRNL / Paid-out + service fee} → general-ledger:98, front-desk:23, restaurant-pos:16, user-and-access-management:16, front-desk-setup:10, general-ledger-setup:6
- **Sort by When, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by When, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by User, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by User, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by Old → new, lowest or A first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Old → new, highest or Z first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Note, lowest or A first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1
- **Sort by Note, highest or Z first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1
- **Rows All rows Active only Inactive only** [select] {All rows / Active only / Inactive only} → front-desk-setup:10
- **Changed Any time In the last 7 days In the last 30 days Since the last** [select] {Any time / In the last 7 days / In the last 30 days / Since the last export} → front-desk-setup:10
- **Columns As shown on screen All columns** [select] {As shown on screen / All columns} → front-desk-setup:10, reservation:1, setup:1
- **Format Excel (.xlsx) CSV PDF** [select] {Excel (.xlsx) / CSV / PDF} → NOWHERE

## fds-27-loyalty-programme-settings

Table columns: Tier Tier; Benefits shown at check-in Benefits shown at check-in; Priority in room assignment Priority in room assignment; Status; When When; User User; Setting; Old → new Old → new; Note Note

- **Programme name *** [text] = Aviv Club → NOWHERE
- **Member number format** [text] = AVC-000000 → NOWHERE
- **Lookup available** [checkbox] → NOWHERE
- **Enrolment at desk allowed** [checkbox] → NOWHERE
- **Consent text *** [textarea] = I agree that The Aviv Kochi ma → front-desk:1, front-desk-setup:1, owner-app-and-multi-property-setup:1
- **Show tier on arrivals and in-house** [checkbox] → NOWHERE
- **Sort by Tier, lowest or A first** [radio] → front-desk:2
- **Sort by Tier, highest or Z first** [radio] → front-desk:2
- **Sort by Benefits shown at check-in, lowest or A first** [radio] → NOWHERE
- **Sort by Benefits shown at check-in, highest or Z first** [radio] → NOWHERE
- **Sort by Priority in room assignment, lowest or A first** [radio] → NOWHERE
- **Sort by Priority in room assignment, highest or Z first** [radio] → NOWHERE
- **Tier name *** [text] = Member → NOWHERE
- **Ready** [radio] = ready → front-desk:44, lost-and-found:30, front-desk-setup:20, reservation:11, setup:10, housekeeping-setup:9
- **Dirty** [radio] = dirty → housekeeping:16, front-desk:15, front-desk-setup:7, dashboards-and-approvals:4, minibar:3, reservation:3
- **Occupied** [radio] = occupied → mis-and-budgeting:19, housekeeping:15, front-desk:12, engineering-and-maintenance:6, reservation:5, linen-and-amenities:4
- **Out of order** [radio] = ooo → housekeeping:15, user-and-access-management:13, engineering-and-maintenance:10, front-desk:10, reservation:7, analytics-and-reports:6
- **Waiting** [radio] = tentative → stores-and-inventory:15, purchase:13, dashboards-and-approvals:12, engineering-and-maintenance:12, front-desk:11, laundry:9
- **Problem** [radio] = cancelled → engineering-and-maintenance:29, user-and-access-management:3, engineering-setup:2, front-desk:2, front-desk-setup:2, housekeeping:2
- **VIP** [radio] = vip → front-desk:27, housekeeping:20, housekeeping-setup:15, user-and-access-management:14, reservation:12, restaurant-pos:10
- **Benefits shown at check-in** [textarea] = Welcome drink, Wi-Fi premium → front-desk-setup:1
- **Priority in room assignment** [number] = 4 → NOWHERE
- **Sort by When, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by When, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by User, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by User, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by Old → new, lowest or A first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Old → new, highest or Z first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Note, lowest or A first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1
- **Sort by Note, highest or Z first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1

## fds-28-online-check-in-settings

Table columns: When When; User User; Setting; Old → new Old → new; Note Note

- **Online check-in enabled** [checkbox] → NOWHERE
- **Send link *** [select] {At confirmation / N days before arrival / Both} → reservation:1
- **Days before arrival** [number] = 2 → reservation:5, setup:3, front-desk-setup:2, revenue-management:1, revenue-management-setup:1
- **Email** [checkbox] = Email → hr-and-payroll:187, user-and-access-management:183, purchase:39, integrations:29, lost-and-found:29, front-desk:24
- **WhatsApp** [checkbox] = WhatsApp → lost-and-found:29, integrations:28, front-desk:20, purchase:19, reservation:11, restaurant-pos:10
- **SMS** [checkbox] = SMS → user-and-access-management:183, integrations:29, lost-and-found:20, front-desk:7, reservation:5, front-desk-setup:4
- **Contact** [checkbox] = Contact → hr-and-payroll:187, user-and-access-management:118, lost-and-found:31, front-desk:14, banquets-and-events:10, property-administration:7
- **Address** [checkbox] = Address → hr-and-payroll:189, lost-and-found:18, front-desk:15, property-administration:10, front-desk-setup:6, integrations:6
- **ETA** [checkbox] = ETA → stores-and-inventory:68, user-and-access-management:42, front-desk:41, mis-and-budgeting:26, receivables-payables-and-banking:25, engineering-and-maintenance:23
- **ID upload** [checkbox] = ID upload → front-desk:1
- **Form III data** [checkbox] = Form III data → front-desk:3, analytics-and-reports:1, analytics-and-reports-setup:1
- **Preferences** [checkbox] = Preferences → reservation:4, front-desk:3, setup:2, system-and-audit:2, front-desk-setup:1, housekeeping:1
- **GSTIN** [checkbox] = GSTIN → purchase:45, receivables-payables-and-banking:36, stores-and-inventory:31, front-desk:30, cost-control:27, general-ledger:24
- **Signature** [checkbox] = Signature → lost-and-found:26, front-desk:20, purchase:18, stores-and-inventory:11, front-desk-setup:8, linen-and-amenities:4
- **Accept ID upload** [checkbox] → NOWHERE
- **Pay balance online** [checkbox] → NOWHERE
- **Desk verification required** [checkbox] → NOWHERE
- **Template *** [select] {Choose… / Online check-in – link message / Online check-in – reminder} → hr-and-payroll:188, user-and-access-management:35, lost-and-found:22, purchase:18, front-desk-setup:14, hr-and-payroll-setup:9
- **Sort by When, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by When, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by User, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by User, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by Old → new, lowest or A first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Old → new, highest or Z first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Note, lowest or A first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1
- **Sort by Note, highest or Z first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1

## fds-29-finance-posting-mapping

Table columns: Item Item; Item type Item type; Finance account Finance account; Cost centre Cost centre; Debit / credit Debit / credit; Mapping Mapping; When When; User User; Setting; Old → new Old → new; Note Note

- **All items 74** [radio] → NOWHERE
- **Not mapped 1** [radio] → general-ledger:1, general-ledger-setup:1
- **Sort by Item, lowest or A first** [radio] → front-desk:3, reservation:2, cost-control:1, housekeeping:1, housekeeping-setup:1, laundry-setup:1
- **Sort by Item, highest or Z first** [radio] → front-desk:3, reservation:2, cost-control:1, housekeeping:1, housekeeping-setup:1, laundry-setup:1
- **Sort by Item type, lowest or A first** [radio] → NOWHERE
- **Sort by Item type, highest or Z first** [radio] → NOWHERE
- **Sort by Finance account, lowest or A first** [radio] → front-desk:2
- **Sort by Finance account, highest or Z first** [radio] → front-desk:2
- **Sort by Cost centre, lowest or A first** [radio] → NOWHERE
- **Sort by Cost centre, highest or Z first** [radio] → NOWHERE
- **Sort by Debit / credit, lowest or A first** [radio] → NOWHERE
- **Sort by Debit / credit, highest or Z first** [radio] → NOWHERE
- **Sort by Mapping, lowest or A first** [radio] → NOWHERE
- **Sort by Mapping, highest or Z first** [radio] → NOWHERE
- **Rows per page 10 15 20 25 30** [select] {10 / 15 / 20 / 25 / 30} → front-desk:61, setup:18, front-desk-setup:17, reservation:11, housekeeping-setup:9, common:1
- **1** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:141, front-desk:102, stores-and-inventory:93, engineering-and-maintenance:73
- **2** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:141, front-desk:102, stores-and-inventory:93, engineering-and-maintenance:73
- **3** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:115, front-desk:102, stores-and-inventory:86, engineering-and-maintenance:73
- **4** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:125, front-desk:102, stores-and-inventory:90, engineering-and-maintenance:73
- **5** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:106, front-desk:102, stores-and-inventory:86, engineering-and-maintenance:72
- **6** [radio] → hr-and-payroll:221, general-ledger:141, user-and-access-management:106, front-desk:101, stores-and-inventory:93, engineering-and-maintenance:70
- **7** [radio] → hr-and-payroll:221, general-ledger:108, user-and-access-management:107, front-desk:102, stores-and-inventory:83, engineering-and-maintenance:70
- **8** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:112, front-desk:102, stores-and-inventory:91, engineering-and-maintenance:72
- **Item type *** [select] {Charge code / Tax / Payment mode / Allowance / Paid-out / Advance deposit / City ledger / Paymaster / Round-off / Cash over / short} → stores-setup:2, engineering-setup:1, laundry:1, linen-and-amenities-setup:1, minibar:1, minibar-setup:1
- **Item *** [text] = RM Room charge → stores-and-inventory:87, purchase:45, lost-and-found:42, front-desk:26, cost-control:24, restaurant-pos:22
- **Finance account code *** [text] = 4001 → NOWHERE
- **Account name *** [text] = Room revenue → finance-setup:2, cost-control:1, general-ledger:1, general-ledger-setup:1, mis-and-budgeting-setup:1, receivables-payables-and-banking:1
- **Cost centre / department** [text] = Front office → NOWHERE
- **Debit / Credit** [select] {Debit / Credit} → NOWHERE
- **Sort by When, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by When, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, property-administration:1
- **Sort by User, lowest or A first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by User, highest or Z first** [radio] → front-desk-setup:27, front-desk:3, user-and-access-management:3, reservation:1, setup:1, system-and-audit:1
- **Sort by Old → new, lowest or A first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Old → new, highest or Z first** [radio] → front-desk-setup:27, user-and-access-management:1
- **Sort by Note, lowest or A first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1
- **Sort by Note, highest or Z first** [radio] → front-desk-setup:27, front-desk:5, cost-control-setup:1, housekeeping:1
- **Rows All rows Active only Inactive only** [select] {All rows / Active only / Inactive only} → front-desk-setup:10
- **Changed Any time In the last 7 days In the last 30 days Since the last** [select] {Any time / In the last 7 days / In the last 30 days / Since the last export} → front-desk-setup:10
- **Columns As shown on screen All columns** [select] {As shown on screen / All columns} → front-desk-setup:10, reservation:1, setup:1
- **Format Excel (.xlsx) CSV PDF** [select] {Excel (.xlsx) / CSV / PDF} → NOWHERE

## fds-o01-registration-card-template

Table columns: Guest name; Nationality; Passport no. / issue / expiry; Visa no. / type / expiry


## fds-o02-invoice-templates

Table columns: Date; Description; SAC; Taxable value; CGST; SGST; Amount; Rate; Taxable


## fds-o03-credit-note-template

Table columns: Description; SAC; Taxable value; CGST; SGST; Amount


## fds-o04-receipt-voucher-templates

Table columns: Received from; Paid for guest


## fds-o05-cashier-shift-report-template

Table columns: Counter; Shift; Mode; Receipts; Refunds; Net; Opening float


## fds-o06-settings-audit-report

Table columns: Code; Setup area; Status; Summary; Go-live; Warning; Fix in; When; User; Screen; Change


## fds-o07-encashment-certificate-template

Table columns: Guest
