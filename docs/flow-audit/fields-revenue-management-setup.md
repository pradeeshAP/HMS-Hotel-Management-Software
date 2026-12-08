# Setup fields of `revenue-management-setup` and how far each label travels


## rvs-01-segments-and-channel-groups

Table columns: Segment group; Mapped RSS segments; Room nights (30 days); Status; Channel group; Mapped sources / channels; Sources; RSS segment; Name; Analysis group; RSS source; When; Who; What; Old → new

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, cost-control-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Kind *** [select] {Segment group / Channel group} → lost-and-found:8, setup:4, housekeeping-setup:3, front-desk:2, dashboards-and-approvals-setup:1, finance-setup:1
- **Leisure (FIT)** [checkbox] = Leisure (FIT) → reservation:5, front-desk:4, owner-app-and-multi-property-setup:3, front-desk-setup:2, setup:2, analytics-and-reports:1
- **Corporate** [checkbox] = Corporate → reservation:15, front-desk:11, receivables-payables-and-banking:11, restaurant-pos:11, banquets-and-events:7, setup:6
- **Conference & events** [checkbox] = Conference & events → reservation:3, setup:2
- **Wedding** [checkbox] = Wedding → banquets-and-events:35, reservation:6, mis-and-budgeting:5, cost-control:3, setup:3, banquets-and-events-setup:2
- **Travel agent** [checkbox] = Travel agent → reservation:14, front-desk:12, user-and-access-management:11, receivables-payables-and-banking:9, mis-and-budgeting:8, revenue-management:5
- **Online travel agency** [checkbox] = Online travel agency → reservation:4, setup:2
- **Club member** [checkbox] = Club member → front-desk:24, reservation:8, restaurant-pos:5, setup:5, analytics-and-reports:2, tax-setup:2
- **Government** [checkbox] = Government → receivables-payables-and-banking:8, analytics-and-reports:3, front-desk:3, integrations:3, reservation:3, revenue-management:3
- **Long stay** [checkbox] = Long stay → analytics-and-reports:3, revenue-management:3, setup:3, reservation:2, front-desk-setup:1
- **Complimentary** [checkbox] = Complimentary → restaurant-pos:13, front-desk:10, general-ledger:9, analytics-and-reports:7, user-and-access-management:7, laundry:6
- **Aviv mobile app** [checkbox] = Aviv mobile app → reservation:11, front-desk:8, setup:5, analytics-and-reports:1, revenue-management:1, system-and-audit:1
- **Aviv website** [checkbox] = Aviv website → reservation:11, integrations:6, setup:6, analytics-and-reports:2, front-desk:2, revenue-management:1
- **Booking.com** [checkbox] = Booking.com → reservation:13, front-desk:11, receivables-payables-and-banking:8, general-ledger:7, setup:6, mis-and-budgeting:4
- **Agoda** [checkbox] = Agoda → reservation:13, setup:6, dashboards-and-approvals:5, revenue-management:5, front-desk:3, analytics-and-reports:2
- **Expedia** [checkbox] = Expedia → reservation:13, front-desk:10, setup:6, revenue-management:4, analytics-and-reports:1, housekeeping:1
- **MakeMyTrip / Goibibo** [checkbox] = MakeMyTrip / Goibibo → reservation:13, front-desk:9, setup:6, revenue-management:3, analytics-and-reports:1
- **EaseMyTrip** [checkbox] = EaseMyTrip → reservation:9, setup:5, revenue-management:2, analytics-and-reports:1, front-desk:1, housekeeping:1
- **Trip.com** [checkbox] = Trip.com → reservation:9, setup:5, revenue-management:4, analytics-and-reports:1, front-desk:1, housekeeping:1
- **Walk-in** [checkbox] = Walk-in → front-desk:25, reservation:12, restaurant-pos:10, front-desk-setup:5, analytics-and-reports:4, general-ledger:3
- **Phone** [checkbox] = Phone → lost-and-found:34, engineering-and-maintenance:28, integrations:27, housekeeping:22, front-desk:19, housekeeping-setup:18
- **Email** [checkbox] = Email → hr-and-payroll:187, user-and-access-management:183, purchase:39, integrations:29, lost-and-found:29, front-desk:24
- **WhatsApp** [checkbox] = WhatsApp → lost-and-found:29, integrations:28, front-desk:20, purchase:19, reservation:11, restaurant-pos:10
- **Company booking** [checkbox] = Company booking → reservation:8, setup:2, analytics-and-reports:1, front-desk:1, front-desk-setup:1, revenue-management:1
- **Segment group** [text] = Transient retail → revenue-management:3, analytics-and-reports:1
- **Channel group** [text] = Direct → revenue-management:3, user-and-access-management:3, analytics-and-reports:1

## rvs-02-competitor-set-and-rate-shopper

Table columns: Hotel; Stars; Distance (km); Comparable room type; Weight (%); Rate today; Length of stay; Adults; Meal plan; Channel; When; Who; What; Old → new

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, cost-control-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Hotel *** [text] = Radisson Blu Kochi → user-and-access-management:190, purchase:37, front-desk:22, integrations:22, front-desk-setup:19, engineering-and-maintenance:16
- **Stars *** [select] {3 star / 4 star / 5 star} → cost-control:1, dashboards-and-approvals-setup:1
- **Distance (km) *** [number] = 5.2 → front-desk-setup:1, setup:1
- **Comparable room type *** [select] {Garden Deluxe / Pool Deluxe / Garden / Pool Deluxe / Deluxe Suite} → NOWHERE
- **Weight (%) *** [number] = 0 → stores-and-inventory:55, cost-control-setup:3, housekeeping:2, housekeeping-setup:2, revenue-management:2, stores-setup:2
- **Competitor hotel** [text] = Taj Malabar Resort & Spa → NOWHERE
- **Star category** [select] {3 star / 4 star / 5 star} → property-administration:8
- **Distance in km** [number] = 0.8 → setup:1
- **Weight in per cent** [number] = 25 → NOWHERE
- **Rate shopper** [select] {Manual entry / RateGain / OTA Insight (Lighthouse)} → integrations:27, user-and-access-management:3, system-and-audit:2, revenue-management:1
- **API key** [password] → integrations:21, user-and-access-management:1
- **First shop *** [time] = 07:00 → NOWHERE
- **Second shop *** [time] = 15:00 → NOWHERE
- **Days ahead *** [number] = 90 → setup:3

## rvs-03-events-calendar

Table columns: Event; Dates; Impact; Recurring; When; Occupancy lift; Typical event; Who; What; Old → new

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, cost-control-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Event *** [text] = Cochin Boat Show → user-and-access-management:52, banquets-and-events:42, integrations:24, front-desk:9, banquets-and-events-setup:8, dashboards-and-approvals:7
- **Impact *** [select] {Low / Medium / High / Very high} → integrations:2, reservation:1, revenue-management:1, revenue-management-setup:1
- **Repeat every year** [checkbox] → NOWHERE
- **Every year** [checkbox] → revenue-management:1, setup:1

## rvs-04-bar-floors-and-ceilings

Table columns: Room type · season; BAR in the season; Floor (₹); Ceiling (₹); Status; When; Who; What; Old → new

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, cost-control-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Room type *** [select] {Garden Deluxe Room (GDLX) / Pool Deluxe Room (PDLX) / Deluxe Suite (DLXS) / Premium Suite (PRMS)} → front-desk:20, reservation:20, setup:12, housekeeping-setup:10, property-administration:9, housekeeping:8
- **Season *** [select] {Regular / Peak / Shoulder / Monsoon / Festival dates} → setup:7, user-and-access-management:5, mis-and-budgeting:4, revenue-management:4, reservation:3, banquets-and-events-setup:2
- **Floor (₹) *** [number] = 7400 → user-and-access-management:220, engineering-and-maintenance:27, housekeeping:24, housekeeping-setup:17, front-desk:13, stores-and-inventory:11
- **Ceiling (₹) *** [number] = 13999 → engineering-and-maintenance:5, user-and-access-management:5, housekeeping:2, reservation:2, revenue-management:2, dashboards-and-approvals-setup:1
- **Floor Garden Deluxe Room Regular** [number] = 6400 → NOWHERE
- **Ceiling Garden Deluxe Room Regular** [number] = 11999 → NOWHERE
- **Floor Garden Deluxe Room Peak** [number] = 8600 → NOWHERE
- **Ceiling Garden Deluxe Room Peak** [number] = 16199 → NOWHERE
- **Floor Garden Deluxe Room Shoulder** [number] = 6100 → NOWHERE
- **Ceiling Garden Deluxe Room Shoulder** [number] = 11399 → NOWHERE
- **Floor Garden Deluxe Room Monsoon** [number] = 5400 → NOWHERE
- **Ceiling Garden Deluxe Room Monsoon** [number] = 10199 → NOWHERE
- **Floor Pool Deluxe Room Regular** [number] = 6800 → NOWHERE
- **Ceiling Pool Deluxe Room Regular** [number] = 12699 → NOWHERE
- **Floor Pool Deluxe Room Peak** [number] = 9200 → NOWHERE
- **Ceiling Pool Deluxe Room Peak** [number] = 17199 → NOWHERE
- **Floor Pool Deluxe Room Shoulder** [number] = 6500 → NOWHERE
- **Ceiling Pool Deluxe Room Shoulder** [number] = 12099 → NOWHERE
- **Floor Pool Deluxe Room Monsoon** [number] = 5800 → NOWHERE
- **Ceiling Pool Deluxe Room Monsoon** [number] = 10799 → NOWHERE
- **Floor Deluxe Suite Regular** [number] = 11600 → NOWHERE
- **Ceiling Deluxe Suite Regular** [number] = 21799 → NOWHERE
- **Floor Deluxe Suite Peak** [number] = 15700 → NOWHERE
- **Ceiling Deluxe Suite Peak** [number] = 29399 → NOWHERE
- **Floor Deluxe Suite Shoulder** [number] = 11000 → NOWHERE
- **Ceiling Deluxe Suite Shoulder** [number] = 20699 → NOWHERE
- **Floor Deluxe Suite Monsoon** [number] = 9900 → NOWHERE
- **Ceiling Deluxe Suite Monsoon** [number] = 18499 → NOWHERE
- **Floor Premium Suite Regular** [number] = 19200 → NOWHERE
- **Ceiling Premium Suite Regular** [number] = 35999 → NOWHERE
- **Floor Premium Suite Peak** [number] = 25900 → NOWHERE
- **Ceiling Premium Suite Peak** [number] = 48599 → NOWHERE
- **Floor Premium Suite Shoulder** [number] = 18200 → NOWHERE
- **Ceiling Premium Suite Shoulder** [number] = 34199 → NOWHERE
- **Floor Premium Suite Monsoon** [number] = 16300 → NOWHERE
- **Ceiling Premium Suite Monsoon** [number] = 30599 → NOWHERE
- **Daily change limit (%) *** [number] = 20 → NOWHERE
- **Above the limit *** [select] {Needs approval of the General Manager / Needs approval of the Revenue Manager} → restaurant-pos:5, user-and-access-management:4, dashboards-and-approvals:3, finance-setup:3, front-desk:2, laundry:2

## rvs-05-pricing-rules

Table columns: No. · rule; Condition; Action; On · status; Date; Situation; BAR now; Rule that fires; Suggestion; New BAR; When; Who; What; Old → new

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, cost-control-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Rule *** [text] = Last rooms of the suites – hol → user-and-access-management:195, hr-and-payroll:192, front-desk-setup:23, purchase:18, dashboards-and-approvals:14, housekeeping-setup:13
- **When *** [select] {Occupancy on the books / Days before arrival / Pickup vs pace / Competitor median gap / Day of week / Event impact} → user-and-access-management:190, hr-and-payroll:185, front-desk:102, front-desk-setup:36, engineering-and-maintenance:31, setup:26
- **Is *** [select] {above / below / is} → user-and-access-management:229, hr-and-payroll:221, general-ledger:140, front-desk:102, stores-and-inventory:93, engineering-and-maintenance:73
- **Value *** [text] = 90 → user-and-access-management:221, hr-and-payroll:219, general-ledger:140, stores-and-inventory:78, purchase:61, receivables-payables-and-banking:42
- **Then *** [select] {Change BAR / Set minimum stay / Close channel / Open discount plan} → hr-and-payroll:191, user-and-access-management:185, lost-and-found:26, front-desk:13, receivables-payables-and-banking:12, housekeeping-setup:7
- **Action value *** [text] = +8 → tax-setup:2
- **Priority *** [number] = 6 → engineering-and-maintenance:30, purchase:17, front-desk:8, user-and-access-management:8, housekeeping:6, setup:5
- **Condition field** [select] {Occupancy on the books / Days before arrival / Pickup vs pace / Competitor median gap / Day of week / Event impact} → NOWHERE
- **Operator** [select] {above / below / is} → tax-setup:3, laundry:1, setup:1
- **Condition value** [text] = 85 → NOWHERE
- **Action** [select] {Change BAR / Set minimum stay / Close channel / Open discount plan} → user-and-access-management:224, engineering-and-maintenance:26, front-desk:26, front-desk-setup:24, housekeeping:13, receivables-payables-and-banking:12
- **On** [checkbox] → user-and-access-management:229, hr-and-payroll:221, general-ledger:141, front-desk:102, stores-and-inventory:93, engineering-and-maintenance:73

## rvs-06-forecast-and-overbooking

Table columns: Group type; Wash (%); Why; Room type; Rooms; Expected no-shows; Suggested; Limit in RSS-11; Check; When; Who; What; Old → new

- **History window (weeks) *** [number] = 8 → NOWHERE
- **Forecast method *** [select] {Pickup against pace with seasonality / Moving average by day of week / Last year same day} → NOWHERE
- **Forecast horizon (days) *** [number] = 90 → NOWHERE
- **Group wash (%) *** [number] = 15 → revenue-management:1
- **No-show and cancellation (%) *** [number] = 3 → front-desk:1
- **Overbooking without approval (rooms a night) *** [number] = 2 → NOWHERE
- **Wash for Corporate group** [number] = 10 → NOWHERE
- **Wash for Leisure group** [number] = 15 → NOWHERE
- **Wash for MICE** [number] = 20 → NOWHERE
- **Wash for Wedding** [number] = 8 → NOWHERE

## rvs-07-kpis-and-alerts

Table columns: KPI; Formula; Basis; Alert; Threshold; Unit; Severity; When; Who; What; Old → new

- **Rooms available (excluding out of order)** [radio] = Rooms available (excluding out → analytics-and-reports:4, mis-and-budgeting:4, reservation:3, owner-app-and-multi-property:2, dashboards-and-approvals-setup:1, front-desk:1
- **Total rooms** [radio] = Total rooms → mis-and-budgeting:3, front-desk:1, housekeeping:1, reservation:1, setup:1
- **Net of tax** [radio] = Net of tax → analytics-and-reports:4, revenue-management:4, dashboards-and-approvals:2, mis-and-budgeting:2, receivables-payables-and-banking:2, dashboards-and-approvals-setup:1
- **Excluded from occupancy** [radio] = Excluded from occupancy → NOWHERE
- **Included in occupancy** [radio] = Included in occupancy → NOWHERE
- **Rooms only** [radio] = Rooms only → engineering-and-maintenance:2, laundry:2, restaurant-pos:1
- **Rooms, F&B, banquets and spa** [radio] = Rooms, F&B, banquets and spa → revenue-management:2
- **All revenue departments** [radio] = All revenue departments → NOWHERE
- **Low pickup** [number] = 20 → dashboards-and-approvals:2, revenue-management:2, dashboards-and-approvals-setup:1
- **Severity** [select] {Information / Warning / Critical} → dashboards-and-approvals:1, dashboards-and-approvals-setup:1, front-desk:1, front-desk-setup:1
- **High demand** [number] = 85 → revenue-management:2
- **Competitor move** [number] = 10 → revenue-management:1
- **Parity tolerance** [number] = 100 → revenue-management:1
- **General Manager** [checkbox] = General Manager → hr-and-payroll:190, user-and-access-management:40, dashboards-and-approvals:12, front-desk:10, front-desk-setup:7, housekeeping-setup:6
- **Revenue Manager** [checkbox] = Revenue Manager → user-and-access-management:221, integrations:20, setup:5, revenue-management:4, revenue-management-setup:4, analytics-and-reports:3
- **Director of Sales** [checkbox] = Director of Sales → dashboards-and-approvals:3, user-and-access-management:3, dashboards-and-approvals-setup:2, hr-and-payroll:2, analytics-and-reports:1, analytics-and-reports-setup:1
- **Front Office Manager** [checkbox] = Front Office Manager → front-desk:21, front-desk-setup:15, dashboards-and-approvals:14, reservation:9, setup:8, hr-and-payroll:4
- **Owner** [checkbox] = Owner → user-and-access-management:227, banquets-and-events:28, integrations:21, lost-and-found:21, owner-app-and-multi-property:15, property-administration:7
- **Briefing time *** [time] = 08:00 → NOWHERE
- **In the app** [checkbox] = In the app → general-ledger:25, engineering-and-maintenance:23, user-and-access-management:20, mis-and-budgeting:11, property-administration:7, housekeeping-setup:5
- **Email** [checkbox] = Email → hr-and-payroll:187, user-and-access-management:183, purchase:39, integrations:29, lost-and-found:29, front-desk:24
- **WhatsApp** [checkbox] = WhatsApp → lost-and-found:29, integrations:28, front-desk:20, purchase:19, reservation:11, restaurant-pos:10