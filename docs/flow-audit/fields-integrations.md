# Setup fields of `integrations` and how far each label travels


## in-01-integration-catalogue


## in-02-connection-setup

Table columns: Device; Address; Device ID; State

- **Test** [radio] = Test → hr-and-payroll:182, engineering-and-maintenance:32, mis-and-budgeting:25, housekeeping-setup:8, restaurant-pos:8, integrations:7
- **Live** [radio] = Live → front-desk:102, purchase:46, front-desk-setup:36, housekeeping-setup:26, setup:26, stores-and-inventory:25
- **Endpoint / host / port** [text] → NOWHERE
- **Property / hotel ID at provider** [text] = Aviv Hotels Pvt Ltd → NOWHERE
- **Schedule** [text] = nightly 03:00 → engineering-and-maintenance:40, front-desk:18, receivables-payables-and-banking:15, restaurant-pos:12, laundry:10, mis-and-budgeting:9
- **API key / client ID** [password] → NOWHERE
- **Client secret** [password] → tax-setup:1
- **Certificate** [file] → hr-and-payroll:190, engineering-and-maintenance:28, receivables-payables-and-banking:11, property-administration:9, front-desk:7, lost-and-found:5
- **Attempts *** [number] = 5 → user-and-access-management:5, integrations:3, housekeeping:2
- **Back-off *** [select] {Exponential (1, 2, 4, 8, 16 min) / Fixed – every 5 min / Fixed – every 15 min} → integrations:3, mis-and-budgeting:1
- **Super Administrator** [checkbox] = Super Administrator → user-and-access-management:2, housekeeping-setup:1, system-and-audit:1
- **Revenue Manager** [checkbox] = Revenue Manager → user-and-access-management:221, revenue-management-setup:5, setup:5, revenue-management:4, analytics-and-reports:3, analytics-and-reports-setup:1
- **Financial Controller** [checkbox] = Financial Controller → purchase:43, receivables-payables-and-banking:37, general-ledger:28, mis-and-budgeting:12, finance-setup:6, cost-control:5
- **FO Manager** [checkbox] = FO Manager → user-and-access-management:220, housekeeping:3, integrations:1, laundry:1, minibar:1, system-and-audit:1
- **Chief Engineer** [checkbox] = Chief Engineer → user-and-access-management:217, engineering-and-maintenance:16, engineering-setup:4, hr-and-payroll:3, purchase-setup:2, analytics-and-reports-setup:1
- **HR Manager** [checkbox] = HR Manager → hr-and-payroll:195, hr-and-payroll-setup:3, user-and-access-management:3, analytics-and-reports-setup:2, banquets-and-events:2, dashboards-and-approvals-setup:2
- **IT executive** [checkbox] = IT executive → hr-and-payroll:3, user-and-access-management:2, dashboards-and-approvals:1, housekeeping-setup:1, integrations:1
- **Connection** [checkbox] = Connection → integrations:9, front-desk-setup:3, setup:3, minibar-setup:1, restaurant-pos-setup:1, revenue-management:1
- **Sample message out** [checkbox] = Sample message out → NOWHERE
- **Sample message in** [checkbox] = Sample message in → NOWHERE
- **Mapping complete** [checkbox] = Mapping complete → general-ledger-setup:1
- **Business owner sign-off *** [select] {Joseph Mathew (Chief Engineer) / Meera Prem (FO Manager) / Arjun Dev (Revenue Manager) / Lakshmi Ishaan (Financial Controller) / Sneha Ranjan (HR Mana} → NOWHERE
- **Address of Biometric – staff entrance** [text] = 10.20.4.11 → NOWHERE
- **Address of Biometric – kitchen** [text] = 10.20.4.12 → NOWHERE
- **Address of Biometric – housekeeping** [text] = 10.20.4.13 → NOWHERE
- **Address of Biometric – engineering** [text] = 10.20.4.14 → NOWHERE
- **Address of Terminal – front desk** [text] = Wi-Fi → NOWHERE
- **Address of Terminal – Travancore** [text] = Wi-Fi → NOWHERE
- **Address of Terminal – Cochin Trade Bar** [text] = Wi-Fi → NOWHERE
- **Address of Terminal – Seafood Grill** [text] = Wi-Fi → NOWHERE
- **Address of Scanner – front desk 1** [text] = USB → NOWHERE
- **Address of Scanner – front desk 2** [text] = USB → NOWHERE
- **Address of Encoder – front desk 1** [text] = 10.20.1.31 → NOWHERE
- **Address of Encoder – front desk 2** [text] = 10.20.1.32 → NOWHERE
- **Address of Encoder – back office** [text] = 10.20.1.33 → NOWHERE
- **Address of PBX call accounting** [text] = 10.20.1.5 → NOWHERE

## in-03-code-mappings

Table columns: Our code; Name; Provider code; State

- **Connection *** [select] {Channel manager – STAAH / Booking engine – Aviv website (Simplotel) / CRS / GDS – Sabre SynXis / Rate shopper – RateGain / Payment gateway – Razorpay } → integrations:28, front-desk-setup:3, setup:3, minibar-setup:1, restaurant-pos-setup:1, revenue-management:1
- **Mapping type *** [select] {Room types / Rate plans / Meal plans / Payment modes / Charge codes / Tax codes / Outlets / Departments / Ledgers} → NOWHERE
- **Room types 4** [radio] → setup:1
- **Rate plans 1 6** [radio] → NOWHERE
- **Meal plans 4** [radio] → NOWHERE
- **Payment modes 1 5** [radio] → NOWHERE
- **Charge codes 6** [radio] → NOWHERE
- **Tax codes 5** [radio] → NOWHERE
- **Outlets 4** [radio] → restaurant-pos-setup:1
- **Departments 4** [radio] → NOWHERE
- **Ledgers 4** [radio] → general-ledger:12
- **Provider code for GDLX** [text] = ZK-GDR → NOWHERE
- **Provider code for PDLX** [text] = ZK-PDR → NOWHERE
- **Provider code for DLXS** [text] = ZK-DST → NOWHERE
- **Provider code for PRMS** [text] = ZK-PST → NOWHERE
- **Provider code for BAR-EP** [text] = BAR-RO → NOWHERE
- **Provider code for BAR-CP** [text] = BAR-BB → NOWHERE
- **Provider code for BAR-MAP** [text] → NOWHERE
- **Provider code for ADV14-CP** [text] = AP14-BB → NOWHERE
- **Provider code for LOS3-CP** [text] = LOS3-BB → NOWHERE
- **Provider code for MOB-CP** [text] = MEM-BB → NOWHERE
- **Provider code for EP** [text] = RO → NOWHERE
- **Provider code for CP** [text] = BB → NOWHERE
- **Provider code for MAP** [text] = HB → NOWHERE
- **Provider code for AP** [text] = FB → NOWHERE
- **Provider code for CASH** [text] = – → NOWHERE
- **Provider code for CARD** [text] = CC → NOWHERE
- **Provider code for UPI** [text] = UPI → NOWHERE
- **Provider code for OTA-VCC** [text] = VCC → NOWHERE
- **Provider code for BTC** [text] → NOWHERE
- **Provider code for RM** [text] = 4010 → NOWHERE
- **Provider code for FB-TRV** [text] = 4210 → NOWHERE
- **Provider code for FB-IRD** [text] = 4230 → NOWHERE
- **Provider code for MB** [text] = 4250 → NOWHERE
- **Provider code for LDY** [text] = 4410 → NOWHERE
- **Provider code for SPA** [text] = 4510 → NOWHERE
- **Provider code for CGST-2.5** [text] = CGST2.5 → NOWHERE
- **Provider code for SGST-2.5** [text] = SGST2.5 → NOWHERE
- **Provider code for CGST-9** [text] = CGST9 → NOWHERE
- **Provider code for SGST-9** [text] = SGST9 → NOWHERE
- **Provider code for IGST-18** [text] = IGST18 → NOWHERE
- **Provider code for TRV** [text] = OUT-01 → NOWHERE
- **Provider code for SFG** [text] = OUT-02 → NOWHERE
- **Provider code for CTB** [text] = OUT-03 → NOWHERE
- **Provider code for IRD** [text] = OUT-04 → NOWHERE
- **Provider code for FO** [text] = D10 → NOWHERE
- **Provider code for HK** [text] = D20 → NOWHERE
- **Provider code for FB** [text] = D30 → NOWHERE
- **Provider code for ENG** [text] = D40 → NOWHERE
- **Provider code for 1100** [text] = Sundry Debtors – Guests → NOWHERE
- **Provider code for 1110** [text] = Sundry Debtors – Companies → NOWHERE
- **Provider code for 2210** [text] = Duties & Taxes – CGST → NOWHERE
- **Provider code for 2220** [text] = Duties & Taxes – SGST → NOWHERE

## in-04-integration-health


## in-05-message-log

Table columns: Time Time; Connection Connection; Direction Direction; Message Message; Reference Reference; Status Status; Response Response; Actions Actions

- **Connection All connections Channel manager Booking engine CRS / GDS Ra** [select] {All connections / Channel manager / Booking engine / CRS / GDS / Rate shopper / Payment gateway / Card terminals / UPI collections / WhatsApp / SMS} → NOWHERE
- **Direction Both In Out** [select] {Both / In / Out} → NOWHERE
- **Date** [date] = 2026-10-22 → hr-and-payroll:211, user-and-access-management:194, general-ledger:138, front-desk:81, stores-and-inventory:75, purchase:60
- **Sort by Time, lowest or A first** [radio] → front-desk:6, system-and-audit:2, housekeeping:1, reservation:1
- **Sort by Time, highest or Z first** [radio] → front-desk:6, system-and-audit:2, housekeeping:1, reservation:1
- **Sort by Connection, lowest or A first** [radio] → front-desk-setup:1, setup:1
- **Sort by Connection, highest or Z first** [radio] → front-desk-setup:1, setup:1
- **Sort by Direction, lowest or A first** [radio] → NOWHERE
- **Sort by Direction, highest or Z first** [radio] → NOWHERE
- **Sort by Message, lowest or A first** [radio] → front-desk:1, reservation:1
- **Sort by Message, highest or Z first** [radio] → front-desk:1, reservation:1
- **Sort by Reference, lowest or A first** [radio] → receivables-payables-and-banking:2, front-desk:1, setup:1
- **Sort by Reference, highest or Z first** [radio] → receivables-payables-and-banking:2, front-desk:1, setup:1
- **Sort by Status, lowest or A first** [radio] → front-desk:19, housekeeping:7, reservation:7, cost-control:5, banquets-and-events:3, general-ledger:3
- **Sort by Status, highest or Z first** [radio] → front-desk:19, housekeeping:7, reservation:7, cost-control:5, banquets-and-events:3, general-ledger:3
- **Sort by Response, lowest or A first** [radio] → system-and-audit:1
- **Sort by Response, highest or Z first** [radio] → system-and-audit:1
- **Sort by Actions, lowest or A first** [radio] → general-ledger:2, property-administration:2, banquets-and-events:1, system-and-audit:1, user-and-access-management:1
- **Sort by Actions, highest or Z first** [radio] → general-ledger:2, property-administration:2, banquets-and-events:1, system-and-audit:1, user-and-access-management:1

## in-06-error-queue

- **Assign to *** [select] {Rohit Dev / Lakshmi Ishaan / Meera Prem (FO Manager) / Arjun Dev / Neethu Joseph (IT executive)} → front-desk:2, housekeeping:2, reservation:2, dashboards-and-approvals:1
- **Reason *** [textarea] → hr-and-payroll:192, engineering-and-maintenance:26, front-desk:26, lost-and-found:25, purchase:19, restaurant-pos:17

## in-07-api-keys-and-webhooks

Table columns: Client; Scopes; IP allow-list; Rate limit; Expiry; Status; Action; Event; URL; Secret

- **Client name *** [text] = Travel agent portal – Kerala H → NOWHERE
- **Owner *** [text] = Kerala Holidays Pvt Ltd → user-and-access-management:227, banquets-and-events:28, lost-and-found:21, integrations:20, owner-app-and-multi-property:15, property-administration:7
- **IP allow-list *** [text] = 49.207.10.0/24 → NOWHERE
- **Rate limit per minute *** [number] = 120 → NOWHERE
- **Expiry *** [date] = 2027-03-31 → hr-and-payroll:191, banquets-and-events:8, property-administration:8, stores-and-inventory:8, minibar:7, user-and-access-management:7
- **read reservations** [checkbox] = read reservations → NOWHERE
- **write reservations** [checkbox] = write reservations → NOWHERE
- **read rates** [checkbox] = read rates → NOWHERE
- **write availability** [checkbox] = write availability → NOWHERE
- **write folios** [checkbox] = write folios → NOWHERE
- **read reports** [checkbox] = read reports → NOWHERE
- **write requests** [checkbox] = write requests → NOWHERE

## in-o01-integration-status-report

Table columns: Connection; Provider; Status; Last success; Messages today; Error rate; Queue; Error; Problem; Impact


## in-r01-integration-uptime

Table columns: Connection; Provider; Status; Uptime; Target

- **Period** [select] {This month / Last month / Last 3 months} → general-ledger:17, mis-and-budgeting:12, engineering-and-maintenance:10, revenue-management:9, analytics-and-reports:8, dashboards-and-approvals:8

## in-r02-errors-by-type

Table columns: Error type; Errors; Connections

- **Period** [select] {This month / Last month / Last 3 months} → general-ledger:17, mis-and-budgeting:12, engineering-and-maintenance:10, revenue-management:9, analytics-and-reports:8, dashboards-and-approvals:8

## in-r03-message-volumes

Table columns: Connection; Today; Month to date

- **Period** [select] {This month / Last month / Last 3 months} → general-ledger:17, mis-and-budgeting:12, engineering-and-maintenance:10, revenue-management:9, analytics-and-reports:8, dashboards-and-approvals:8