# Setup fields of `property-administration` and how far each label travels


## ad-01-properties

Table columns: Code Code; Property Property; City City; Rooms Rooms; Status Status; Modules Modules; Go-live Go-live; Actions Actions

- **Sort by Code, lowest or A first** [radio] → setup:10, front-desk:1, front-desk-setup:1, general-ledger-setup:1, housekeeping-setup:1, reservation:1
- **Sort by Code, highest or Z first** [radio] → setup:10, front-desk:1, front-desk-setup:1, general-ledger-setup:1, housekeeping-setup:1, reservation:1
- **Sort by Property, lowest or A first** [radio] → property-administration:1, user-and-access-management:1
- **Sort by Property, highest or Z first** [radio] → property-administration:1, user-and-access-management:1
- **Sort by City, lowest or A first** [radio] → NOWHERE
- **Sort by City, highest or Z first** [radio] → NOWHERE
- **Sort by Rooms, lowest or A first** [radio] → reservation:6, housekeeping:3, front-desk:2, housekeeping-setup:2, front-desk-setup:1, setup:1
- **Sort by Rooms, highest or Z first** [radio] → reservation:6, housekeeping:3, front-desk:2, housekeeping-setup:2, front-desk-setup:1, setup:1
- **Sort by Status, lowest or A first** [radio] → front-desk:19, housekeeping:7, reservation:7, cost-control:5, banquets-and-events:3, general-ledger:3
- **Sort by Status, highest or Z first** [radio] → front-desk:19, housekeeping:7, reservation:7, cost-control:5, banquets-and-events:3, general-ledger:3
- **Sort by Modules, lowest or A first** [radio] → NOWHERE
- **Sort by Modules, highest or Z first** [radio] → NOWHERE
- **Sort by Go-live, lowest or A first** [radio] → NOWHERE
- **Sort by Go-live, highest or Z first** [radio] → NOWHERE
- **Sort by Actions, lowest or A first** [radio] → general-ledger:2, banquets-and-events:1, integrations:1, property-administration:1, system-and-audit:1, user-and-access-management:1
- **Sort by Actions, highest or Z first** [radio] → general-ledger:2, banquets-and-events:1, integrations:1, property-administration:1, system-and-audit:1, user-and-access-management:1

## ad-02-property-form

Table columns: Licence; Number; Valid until; File; Status

- **Property code *** [text] → property-administration:1, setup:1
- **Property name *** [text] → NOWHERE
- **Brand *** [text] = Aviv Hotels → lost-and-found:22, revenue-management:6, stores-setup:4, cost-control:3, owner-app-and-multi-property-setup:3, property-administration:3
- **Legal entity name *** [text] → hr-and-payroll-setup:1, setup:1, tax-setup:1
- **PAN *** [text] → hr-and-payroll:201, front-desk:60, engineering-and-maintenance:25, purchase:24, reservation:21, lost-and-found:20
- **CIN *** [text] → front-desk:13, lost-and-found:11, revenue-management-setup:7, setup:7, user-and-access-management:7, front-desk-setup:5
- **GSTIN *** [text] → purchase:45, receivables-payables-and-banking:36, stores-and-inventory:31, front-desk:30, cost-control:27, general-ledger:24
- **State and GST code *** [select] {Kerala (32) / Tamil Nadu (33) / Karnataka (29) / Maharashtra (27) / Delhi (07) / Telangana (36) / Andhra Pradesh (37) / Gujarat (24) / West Bengal (19} → NOWHERE
- **Address *** [text] → hr-and-payroll:189, lost-and-found:18, front-desk:15, front-desk-setup:7, integrations:6, reservation:5
- **PIN code *** [text] → property-administration:1
- **Geo-location *** [text] → NOWHERE
- **Phone *** [tel] → lost-and-found:34, engineering-and-maintenance:28, integrations:27, housekeeping:22, front-desk:19, housekeeping-setup:18
- **Email *** [email] → hr-and-payroll:187, user-and-access-management:183, purchase:39, integrations:29, lost-and-found:29, front-desk:24
- **Website *** [url] → reservation:11, integrations:7, setup:6, dashboards-and-approvals:4, mis-and-budgeting:3, analytics-and-reports:2
- **Star category** [select] {4-star (Ministry of Tourism) / 5-star / 3-star / Heritage / Not classified yet} → property-administration:1, revenue-management-setup:1
- **Logo *** [file] → purchase:4, front-desk-setup:3, analytics-and-reports-setup:1, common:1, mis-and-budgeting-setup:1, owner-app-and-multi-property-setup:1
- **Photos** [file] → lost-and-found:24, engineering-and-maintenance:13, housekeeping:3, system-and-audit:3, housekeeping-setup:2, laundry:2
- **Number of Tourism classification – 4-star (Ministry of Tourism)** [text] = MOT/HRACC/4S/KL/2024/118 → NOWHERE
- **Valid until Tourism classification – 4-star (Ministry of Tourism)** [date] = 2029-07-31 → property-administration:1
- **File of Tourism classification – 4-star (Ministry of Tourism)** [file] → NOWHERE
- **Number of FSSAI food licence** [text] = 11324007000412 → NOWHERE
- **Valid until FSSAI food licence** [date] = 2026-11-30 → NOWHERE
- **File of FSSAI food licence** [file] → NOWHERE
- **Number of Bar licence FL-3 (Kerala Excise)** [text] = FL3/EKM/2026/44 → NOWHERE
- **Valid until Bar licence FL-3 (Kerala Excise)** [date] = 2027-03-31 → NOWHERE
- **File of Bar licence FL-3 (Kerala Excise)** [file] → NOWHERE
- **Number of Fire NOC (Kerala Fire & Rescue)** [text] = KFRS/EKM/NOC/2025/921 → NOWHERE
- **Valid until Fire NOC (Kerala Fire & Rescue)** [date] = 2027-01-15 → NOWHERE
- **File of Fire NOC (Kerala Fire & Rescue)** [file] → NOWHERE
- **Number of Trade licence (Corporation of Cochin)** [text] = COC/TL/2026/18822 → NOWHERE
- **Valid until Trade licence (Corporation of Cochin)** [date] = 2027-03-31 → NOWHERE
- **File of Trade licence (Corporation of Cochin)** [file] → NOWHERE
- **Number of Pollution Control Board consent** [text] = KSPCB/EKM/CTO/2023/556 → NOWHERE
- **Valid until Pollution Control Board consent** [date] = 2027-12-31 → NOWHERE
- **File of Pollution Control Board consent** [file] → NOWHERE

## ad-03-property-parameters

- **ZKC · Kochi** [radio] → property-administration:1, system-and-audit:1
- **ZMN · Munnar** [radio] → system-and-audit:1
- **ZAL · Alleppey** [radio] → system-and-audit:1
- **ZCB · Coimbatore** [radio] → system-and-audit:1
- **ZTV · Thiruvananthapuram** [radio] → property-administration:1, system-and-audit:1
- **Time zone *** [select] {Asia/Kolkata / Asia/Dubai / Asia/Singapore} → user-and-access-management:181, setup:3, front-desk-setup:1, property-administration:1
- **Base currency *** [select] {INR (₹) / USD / AED} → setup:3
- **Financial year *** [select] {April – March / January – December} → user-and-access-management:5, general-ledger:3, property-administration:3, general-ledger-setup:2, setup:2, banquets-and-events-setup:1
- **Night audit from *** [time] = 23:30 → NOWHERE
- **Night audit by *** [time] = 02:00 → general-ledger:1
- **Date format *** [select] {DD-MM-YYYY / DD MMM YYYY / YYYY-MM-DD} → NOWHERE
- **Number format *** [select] {Indian grouping (1,00,000) / International (100,000)} → front-desk-setup:2, hr-and-payroll-setup:1, laundry-setup:1, lost-and-found-setup:1, purchase-setup:1, setup:1
- **Units *** [select] {Metric / Imperial} → stores-setup:6, user-and-access-management:3, mis-and-budgeting:2, linen-and-amenities-setup:1, minibar-setup:1, mis-and-budgeting-setup:1
- **English** [checkbox] = English → user-and-access-management:181, front-desk-setup:3, housekeeping-setup:3, property-administration:2, setup:2, system-and-audit:2
- **Malayalam** [checkbox] = Malayalam → user-and-access-management:181, property-administration:12, housekeeping-setup:4, setup:2, system-and-audit:2, banquets-and-events:1
- **Hindi** [checkbox] = Hindi → user-and-access-management:181, housekeeping-setup:4, front-desk:2, setup:2, common:1, front-desk-setup:1
- **Tamil** [checkbox] = Tamil → property-administration:8, owner-app-and-multi-property-setup:3, front-desk:2, reservation:2, analytics-and-reports:1, banquets-and-events:1
- **Arabic** [checkbox] = Arabic → housekeeping-setup:1

## ad-04-modules-and-licence

Table columns: Code; Module; ZKC; ZMN; ZAL; ZCB; ZTV; Go-live (Kochi); Note

- **Show all details** [checkbox] → user-and-access-management:34, stores-and-inventory:28, mis-and-budgeting:23, purchase:23, receivables-payables-and-banking:15, front-desk:13
- **Reservations at ZKC** [checkbox] → NOWHERE
- **Reservations at ZMN** [checkbox] → NOWHERE
- **Reservations at ZAL** [checkbox] → NOWHERE
- **Reservations at ZCB** [checkbox] → NOWHERE
- **Reservations at ZTV** [checkbox] → NOWHERE
- **Go-live of Reservations at Kochi** [date] = 2026-04-01 → NOWHERE
- **Front Desk at ZKC** [checkbox] → NOWHERE
- **Front Desk at ZMN** [checkbox] → NOWHERE
- **Front Desk at ZAL** [checkbox] → NOWHERE
- **Front Desk at ZCB** [checkbox] → NOWHERE
- **Front Desk at ZTV** [checkbox] → NOWHERE
- **Go-live of Front Desk at Kochi** [date] = 2026-04-01 → NOWHERE
- **Housekeeping at ZKC** [checkbox] → NOWHERE
- **Housekeeping at ZMN** [checkbox] → NOWHERE
- **Housekeeping at ZAL** [checkbox] → NOWHERE
- **Housekeeping at ZCB** [checkbox] → NOWHERE
- **Housekeeping at ZTV** [checkbox] → NOWHERE
- **Go-live of Housekeeping at Kochi** [date] = 2026-04-01 → NOWHERE
- **Housekeeping mobile app at ZKC** [checkbox] → NOWHERE
- **Housekeeping mobile app at ZMN** [checkbox] → NOWHERE
- **Housekeeping mobile app at ZAL** [checkbox] → NOWHERE
- **Housekeeping mobile app at ZCB** [checkbox] → NOWHERE
- **Housekeeping mobile app at ZTV** [checkbox] → NOWHERE
- **Go-live of Housekeeping mobile app at Kochi** [date] → NOWHERE
- **Laundry at ZKC** [checkbox] → NOWHERE
- **Laundry at ZMN** [checkbox] → NOWHERE
- **Laundry at ZAL** [checkbox] → NOWHERE
- **Laundry at ZCB** [checkbox] → NOWHERE
- **Laundry at ZTV** [checkbox] → NOWHERE
- **Go-live of Laundry at Kochi** [date] = 2026-04-01 → NOWHERE
- **Minibar at ZKC** [checkbox] → NOWHERE
- **Minibar at ZMN** [checkbox] → NOWHERE
- **Minibar at ZAL** [checkbox] → NOWHERE
- **Minibar at ZCB** [checkbox] → NOWHERE
- **Minibar at ZTV** [checkbox] → NOWHERE
- **Go-live of Minibar at Kochi** [date] = 2026-04-01 → NOWHERE
- **Linen & Amenities at ZKC** [checkbox] → NOWHERE
- **Linen & Amenities at ZMN** [checkbox] → NOWHERE
- **Linen & Amenities at ZAL** [checkbox] → NOWHERE
- **Linen & Amenities at ZCB** [checkbox] → NOWHERE
- **Linen & Amenities at ZTV** [checkbox] → NOWHERE
- **Go-live of Linen & Amenities at Kochi** [date] = 2026-04-01 → NOWHERE
- **Lost & Found at ZKC** [checkbox] → NOWHERE
- **Lost & Found at ZMN** [checkbox] → NOWHERE
- **Lost & Found at ZAL** [checkbox] → NOWHERE
- **Lost & Found at ZCB** [checkbox] → NOWHERE
- **Lost & Found at ZTV** [checkbox] → NOWHERE
- **Go-live of Lost & Found at Kochi** [date] = 2026-04-01 → NOWHERE
- **Engineering & Maintenance at ZKC** [checkbox] → NOWHERE
- **Engineering & Maintenance at ZMN** [checkbox] → NOWHERE
- **Engineering & Maintenance at ZAL** [checkbox] → NOWHERE
- **Engineering & Maintenance at ZCB** [checkbox] → NOWHERE
- **Engineering & Maintenance at ZTV** [checkbox] → NOWHERE
- **Go-live of Engineering & Maintenance at Kochi** [date] = 2026-04-01 → NOWHERE
- **Restaurant POS at ZKC** [checkbox] → NOWHERE
- **Restaurant POS at ZMN** [checkbox] → NOWHERE
- **Restaurant POS at ZAL** [checkbox] → NOWHERE
- **Restaurant POS at ZCB** [checkbox] → NOWHERE
- **Restaurant POS at ZTV** [checkbox] → NOWHERE
- **Go-live of Restaurant POS at Kochi** [date] = 2026-04-01 → NOWHERE
- **Kitchen Display at ZKC** [checkbox] → NOWHERE
- **Kitchen Display at ZMN** [checkbox] → NOWHERE
- **Kitchen Display at ZAL** [checkbox] → NOWHERE
- **Kitchen Display at ZCB** [checkbox] → NOWHERE
- **Kitchen Display at ZTV** [checkbox] → NOWHERE
- **Go-live of Kitchen Display at Kochi** [date] = 2026-11-01 → NOWHERE
- **Banquets & Events at ZKC** [checkbox] → NOWHERE
- **Banquets & Events at ZMN** [checkbox] → NOWHERE
- **Banquets & Events at ZAL** [checkbox] → NOWHERE
- **Banquets & Events at ZCB** [checkbox] → NOWHERE
- **Banquets & Events at ZTV** [checkbox] → NOWHERE
- **Go-live of Banquets & Events at Kochi** [date] = 2026-04-01 → NOWHERE
- **Purchase at ZKC** [checkbox] → NOWHERE
- **Purchase at ZMN** [checkbox] → NOWHERE
- **Purchase at ZAL** [checkbox] → NOWHERE
- **Purchase at ZCB** [checkbox] → NOWHERE
- **Purchase at ZTV** [checkbox] → NOWHERE
- **Go-live of Purchase at Kochi** [date] = 2026-04-01 → NOWHERE
- **Stores & Inventory at ZKC** [checkbox] → NOWHERE
- **Stores & Inventory at ZMN** [checkbox] → NOWHERE
- **Stores & Inventory at ZAL** [checkbox] → NOWHERE
- **Stores & Inventory at ZCB** [checkbox] → NOWHERE
- **Stores & Inventory at ZTV** [checkbox] → NOWHERE
- **Go-live of Stores & Inventory at Kochi** [date] = 2026-04-01 → NOWHERE
- **Cost Control at ZKC** [checkbox] → NOWHERE
- **Cost Control at ZMN** [checkbox] → NOWHERE
- **Cost Control at ZAL** [checkbox] → NOWHERE
- **Cost Control at ZCB** [checkbox] → NOWHERE
- **Cost Control at ZTV** [checkbox] → NOWHERE
- **Go-live of Cost Control at Kochi** [date] = 2026-04-01 → NOWHERE
- **Receivables, Payables & Banking at ZKC** [checkbox] → NOWHERE
- **Receivables, Payables & Banking at ZMN** [checkbox] → NOWHERE
- **Receivables, Payables & Banking at ZAL** [checkbox] → NOWHERE
- **Receivables, Payables & Banking at ZCB** [checkbox] → NOWHERE
- **Receivables, Payables & Banking at ZTV** [checkbox] → NOWHERE
- **Go-live of Receivables, Payables & Banking at Kochi** [date] = 2026-04-01 → NOWHERE
- **General Ledger at ZKC** [checkbox] → NOWHERE
- **General Ledger at ZMN** [checkbox] → NOWHERE
- **General Ledger at ZAL** [checkbox] → NOWHERE
- **General Ledger at ZCB** [checkbox] → NOWHERE
- **General Ledger at ZTV** [checkbox] → NOWHERE
- **Go-live of General Ledger at Kochi** [date] = 2026-04-01 → NOWHERE
- **Tax & Compliance at ZKC** [checkbox] → NOWHERE
- **Tax & Compliance at ZMN** [checkbox] → NOWHERE
- **Tax & Compliance at ZAL** [checkbox] → NOWHERE
- **Tax & Compliance at ZCB** [checkbox] → NOWHERE
- **Tax & Compliance at ZTV** [checkbox] → NOWHERE
- **Go-live of Tax & Compliance at Kochi** [date] = 2026-04-01 → NOWHERE
- **HR & Payroll at ZKC** [checkbox] → NOWHERE
- **HR & Payroll at ZMN** [checkbox] → NOWHERE
- **HR & Payroll at ZAL** [checkbox] → NOWHERE
- **HR & Payroll at ZCB** [checkbox] → NOWHERE
- **HR & Payroll at ZTV** [checkbox] → NOWHERE
- **Go-live of HR & Payroll at Kochi** [date] = 2026-04-01 → NOWHERE
- **Revenue Management at ZKC** [checkbox] → NOWHERE
- **Revenue Management at ZMN** [checkbox] → NOWHERE
- **Revenue Management at ZAL** [checkbox] → NOWHERE
- **Revenue Management at ZCB** [checkbox] → NOWHERE
- **Revenue Management at ZTV** [checkbox] → NOWHERE
- **Go-live of Revenue Management at Kochi** [date] = 2026-07-01 → NOWHERE
- **Dashboards & Approvals at ZKC** [checkbox] → NOWHERE
- **Dashboards & Approvals at ZMN** [checkbox] → NOWHERE
- **Dashboards & Approvals at ZAL** [checkbox] → NOWHERE
- **Dashboards & Approvals at ZCB** [checkbox] → NOWHERE
- **Dashboards & Approvals at ZTV** [checkbox] → NOWHERE
- **Go-live of Dashboards & Approvals at Kochi** [date] = 2026-04-01 → NOWHERE
- **Analytics & Reports at ZKC** [checkbox] → NOWHERE
- **Analytics & Reports at ZMN** [checkbox] → NOWHERE
- **Analytics & Reports at ZAL** [checkbox] → NOWHERE
- **Analytics & Reports at ZCB** [checkbox] → NOWHERE
- **Analytics & Reports at ZTV** [checkbox] → NOWHERE
- **Go-live of Analytics & Reports at Kochi** [date] = 2026-04-01 → NOWHERE
- **MIS & Budgeting at ZKC** [checkbox] → NOWHERE
- **MIS & Budgeting at ZMN** [checkbox] → NOWHERE
- **MIS & Budgeting at ZAL** [checkbox] → NOWHERE
- **MIS & Budgeting at ZCB** [checkbox] → NOWHERE
- **MIS & Budgeting at ZTV** [checkbox] → NOWHERE
- **Go-live of MIS & Budgeting at Kochi** [date] = 2026-10-01 → NOWHERE
- **Owner App & Multi-property at ZKC** [checkbox] → NOWHERE
- **Owner App & Multi-property at ZMN** [checkbox] → NOWHERE
- **Owner App & Multi-property at ZAL** [checkbox] → NOWHERE
- **Owner App & Multi-property at ZCB** [checkbox] → NOWHERE
- **Owner App & Multi-property at ZTV** [checkbox] → NOWHERE
- **Go-live of Owner App & Multi-property at Kochi** [date] = 2026-04-02 → NOWHERE
- **Channel Manager at ZKC** [checkbox] → NOWHERE
- **Channel Manager at ZMN** [checkbox] → NOWHERE
- **Channel Manager at ZAL** [checkbox] → NOWHERE
- **Channel Manager at ZCB** [checkbox] → NOWHERE
- **Channel Manager at ZTV** [checkbox] → NOWHERE
- **Go-live of Channel Manager at Kochi** [date] = 2026-04-01 → NOWHERE
- **Booking Engine at ZKC** [checkbox] → NOWHERE
- **Booking Engine at ZMN** [checkbox] → NOWHERE
- **Booking Engine at ZAL** [checkbox] → NOWHERE
- **Booking Engine at ZCB** [checkbox] → NOWHERE
- **Booking Engine at ZTV** [checkbox] → NOWHERE
- **Go-live of Booking Engine at Kochi** [date] = 2026-04-01 → NOWHERE
- **Guest Communication at ZKC** [checkbox] → NOWHERE
- **Guest Communication at ZMN** [checkbox] → NOWHERE
- **Guest Communication at ZAL** [checkbox] → NOWHERE
- **Guest Communication at ZCB** [checkbox] → NOWHERE
- **Guest Communication at ZTV** [checkbox] → NOWHERE
- **Go-live of Guest Communication at Kochi** [date] = 2026-05-01 → NOWHERE

## ad-05-common-masters

Table columns: Code; Name; Active; Sort; Use

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, cost-control-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **List *** [select] {Countries / States / Cities / PIN codes / Nationalities / ID types / Titles / Languages / Currencies / Reason codes} → user-and-access-management:203, front-desk:40, front-desk-setup:28, reservation:19, housekeeping:18, housekeeping-setup:17
- **Countries 10** [radio] → NOWHERE
- **States 12** [radio] → NOWHERE
- **Cities / PIN codes 8** [radio] → NOWHERE
- **Nationalities 8** [radio] → NOWHERE
- **ID types 6** [radio] → NOWHERE
- **Titles 6** [radio] → NOWHERE
- **Languages 6** [radio] → NOWHERE
- **Currencies 6** [radio] → NOWHERE
- **Reason codes 7** [radio] → NOWHERE
- **Name of IN** [text] = India → NOWHERE
- **Sort of IN** [number] = 1 → NOWHERE
- **Name of AE** [text] = United Arab Emirates → NOWHERE
- **Sort of AE** [number] = 2 → NOWHERE
- **Name of GB** [text] = United Kingdom → NOWHERE
- **Sort of GB** [number] = 3 → NOWHERE
- **Name of US** [text] = United States → NOWHERE
- **Sort of US** [number] = 4 → NOWHERE
- **Name of DE** [text] = Germany → NOWHERE
- **Sort of DE** [number] = 5 → NOWHERE
- **Name of FR** [text] = France → NOWHERE
- **Sort of FR** [number] = 6 → NOWHERE
- **Name of SA** [text] = Saudi Arabia → NOWHERE
- **Sort of SA** [number] = 7 → NOWHERE
- **Name of SG** [text] = Singapore → NOWHERE
- **Sort of SG** [number] = 8 → NOWHERE
- **Name of AU** [text] = Australia → NOWHERE
- **Sort of AU** [number] = 9 → NOWHERE
- **Name of MV** [text] = Maldives → NOWHERE
- **Sort of MV** [number] = 10 → NOWHERE
- **Name of KL** [text] = Kerala (GST 32) → NOWHERE
- **Sort of KL** [number] = 1 → NOWHERE
- **Name of TN** [text] = Tamil Nadu (GST 33) → NOWHERE
- **Sort of TN** [number] = 2 → NOWHERE
- **Name of KA** [text] = Karnataka (GST 29) → NOWHERE
- **Sort of KA** [number] = 3 → NOWHERE
- **Name of MH** [text] = Maharashtra (GST 27) → NOWHERE
- **Sort of MH** [number] = 4 → NOWHERE
- **Name of DL** [text] = Delhi (GST 07) → NOWHERE
- **Sort of DL** [number] = 5 → NOWHERE
- **Name of TG** [text] = Telangana (GST 36) → NOWHERE
- **Sort of TG** [number] = 6 → NOWHERE
- **Name of AP** [text] = Andhra Pradesh (GST 37) → NOWHERE
- **Sort of AP** [number] = 7 → NOWHERE
- **Name of GJ** [text] = Gujarat (GST 24) → NOWHERE
- **Sort of GJ** [number] = 8 → NOWHERE
- **Name of WB** [text] = West Bengal (GST 19) → NOWHERE
- **Sort of WB** [number] = 9 → NOWHERE
- **Name of GA** [text] = Goa (GST 30) → NOWHERE
- **Sort of GA** [number] = 10 → NOWHERE
- **Name of PY** [text] = Puducherry (GST 34) → NOWHERE
- **Sort of PY** [number] = 11 → NOWHERE
- **Name of LD** [text] = Lakshadweep (GST 31) → NOWHERE
- **Sort of LD** [number] = 12 → NOWHERE
- **Name of 682003** [text] = Kochi – Willingdon Island → NOWHERE
- **Sort of 682003** [number] = 1 → NOWHERE
- **Name of 682001** [text] = Kochi – Fort Kochi → NOWHERE
- **Sort of 682001** [number] = 2 → NOWHERE
- **Name of 682011** [text] = Ernakulam → NOWHERE
- **Sort of 682011** [number] = 3 → NOWHERE
- **Name of 685565** [text] = Munnar → NOWHERE
- **Sort of 685565** [number] = 4 → NOWHERE
- **Name of 688006** [text] = Alappuzha → NOWHERE
- **Sort of 688006** [number] = 5 → NOWHERE
- **Name of 641004** [text] = Coimbatore – Peelamedu → NOWHERE
- **Sort of 641004** [number] = 6 → NOWHERE
- **Name of 695003** [text] = Thiruvananthapuram – Kowdiar → NOWHERE
- **Sort of 695003** [number] = 7 → NOWHERE
- **Name of 673032** [text] = Kozhikode – Beach → NOWHERE
- **Sort of 673032** [number] = 8 → NOWHERE
- **Name of IND** [text] = Indian → NOWHERE
- **Sort of IND** [number] = 1 → NOWHERE
- **Name of ARE** [text] = Emirati → NOWHERE
- **Sort of ARE** [number] = 2 → NOWHERE
- **Name of GBR** [text] = British → NOWHERE
- **Sort of GBR** [number] = 3 → NOWHERE
- **Name of USA** [text] = American → NOWHERE
- **Sort of USA** [number] = 4 → NOWHERE
- **Name of DEU** [text] = German → NOWHERE
- **Sort of DEU** [number] = 5 → NOWHERE
- **Name of FRA** [text] = French → NOWHERE
- **Sort of FRA** [number] = 6 → NOWHERE
- **Name of SAU** [text] = Saudi → NOWHERE
- **Sort of SAU** [number] = 7 → NOWHERE
- **Name of AUS** [text] = Australian → NOWHERE
- **Sort of AUS** [number] = 8 → NOWHERE
- **Name of AADHAAR** [text] = Aadhaar (masked – last 4 digit → NOWHERE
- **Sort of AADHAAR** [number] = 1 → NOWHERE
- **Name of PASSPORT** [text] = Passport (Form C for foreign n → NOWHERE
- **Sort of PASSPORT** [number] = 2 → NOWHERE
- **Name of VOTER** [text] = Voter ID → NOWHERE
- **Sort of VOTER** [number] = 3 → NOWHERE
- **Name of PAN** [text] = PAN card → NOWHERE
- **Sort of PAN** [number] = 5 → NOWHERE
- **Name of OTHER** [text] = Other government photo ID → NOWHERE
- **Sort of OTHER** [number] = 6 → NOWHERE
- **Name of MR** [text] = Mr. → NOWHERE
- **Sort of MR** [number] = 1 → NOWHERE
- **Name of MRS** [text] = Mrs. → NOWHERE
- **Sort of MRS** [number] = 2 → NOWHERE
- **Name of MS** [text] = Ms. → NOWHERE
- **Sort of MS** [number] = 3 → NOWHERE
- **Name of DR** [text] = Dr. → NOWHERE
- **Sort of DR** [number] = 4 → NOWHERE
- **Name of PROF** [text] = Prof. → NOWHERE
- **Sort of PROF** [number] = 5 → NOWHERE
- **Name of MX** [text] = Mx. → NOWHERE
- **Sort of MX** [number] = 6 → NOWHERE
- **Name of EN** [text] = English → NOWHERE
- **Sort of EN** [number] = 1 → NOWHERE
- **Name of ML** [text] = Malayalam → NOWHERE
- **Sort of ML** [number] = 2 → NOWHERE
- **Name of HI** [text] = Hindi → NOWHERE
- **Sort of HI** [number] = 3 → NOWHERE
- **Name of TA** [text] = Tamil → NOWHERE
- **Sort of TA** [number] = 4 → NOWHERE
- **Name of AR** [text] = Arabic → NOWHERE
- **Sort of AR** [number] = 5 → NOWHERE
- **Name of INR** [text] = Indian rupee (₹) – base → NOWHERE
- **Sort of INR** [number] = 1 → NOWHERE
- **Name of USD** [text] = US dollar → NOWHERE
- **Sort of USD** [number] = 2 → NOWHERE
- **Name of EUR** [text] = Euro → NOWHERE
- **Sort of EUR** [number] = 3 → NOWHERE
- **Name of GBP** [text] = Pound sterling → NOWHERE
- **Sort of GBP** [number] = 4 → NOWHERE
- **Name of AED** [text] = UAE dirham → NOWHERE
- **Sort of AED** [number] = 5 → NOWHERE
- **Name of SAR** [text] = Saudi riyal → NOWHERE
- **Sort of SAR** [number] = 6 → NOWHERE
- **Name of CXL-GUEST** [text] = Cancellation – guest request → NOWHERE
- **Sort of CXL-GUEST** [number] = 1 → NOWHERE
- **Name of CXL-NOSHOW** [text] = No-show → NOWHERE
- **Sort of CXL-NOSHOW** [number] = 2 → NOWHERE
- **Name of DISC-CORP** [text] = Discount – corporate negotiati → NOWHERE
- **Sort of DISC-CORP** [number] = 3 → NOWHERE
- **Name of VOID-DUP** [text] = Void – duplicate posting → NOWHERE
- **Sort of VOID-DUP** [number] = 4 → NOWHERE
- **Name of ALLOW-SVC** [text] = Allowance – service failure → NOWHERE
- **Sort of ALLOW-SVC** [number] = 5 → NOWHERE
- **Name of OOO-ENG** [text] = Out of order – engineering → NOWHERE
- **Sort of OOO-ENG** [number] = 6 → NOWHERE
- **Name of WO-LOST** [text] = Write-off – debtor closed → NOWHERE
- **Sort of WO-LOST** [number] = 7 → NOWHERE
- **Countries** [checkbox] = Countries → setup:2
- **States** [checkbox] = States → front-desk:5, analytics-and-reports:3, reservation:3, setup:3, tax-and-compliance:2, front-desk-setup:1
- **Cities / PIN codes** [checkbox] = Cities / PIN codes → NOWHERE
- **Currencies** [checkbox] = Currencies → user-and-access-management:5, setup:3, owner-app-and-multi-property:2, front-desk-setup:1

## ad-06-number-series-registry

Table columns: Module Module; Document Document; Prefix Prefix; Reset Reset; Next number Next number; Digits Digits; Owner setup Owner setup; Gaps check Gaps check; Action

- **Sort by Module, lowest or A first** [radio] → property-administration:1, system-and-audit:1, user-and-access-management:1
- **Sort by Module, highest or Z first** [radio] → property-administration:1, system-and-audit:1, user-and-access-management:1
- **Sort by Document, lowest or A first** [radio] → front-desk:1, setup:1
- **Sort by Document, highest or Z first** [radio] → front-desk:1, setup:1
- **Sort by Prefix, lowest or A first** [radio] → setup:1
- **Sort by Prefix, highest or Z first** [radio] → setup:1
- **Sort by Reset, lowest or A first** [radio] → NOWHERE
- **Sort by Reset, highest or Z first** [radio] → NOWHERE
- **Sort by Next number, lowest or A first** [radio] → NOWHERE
- **Sort by Next number, highest or Z first** [radio] → NOWHERE
- **Sort by Digits, lowest or A first** [radio] → setup:1
- **Sort by Digits, highest or Z first** [radio] → setup:1
- **Sort by Owner setup, lowest or A first** [radio] → NOWHERE
- **Sort by Owner setup, highest or Z first** [radio] → NOWHERE
- **Sort by Gaps check, lowest or A first** [radio] → NOWHERE
- **Sort by Gaps check, highest or Z first** [radio] → NOWHERE
- **Show all details** [checkbox] → user-and-access-management:34, stores-and-inventory:28, mis-and-budgeting:23, purchase:23, receivables-payables-and-banking:15, front-desk:13
- **Prefix *** [text] = FK → setup:2, engineering-setup:1, front-desk-setup:1, general-ledger-setup:1, property-administration:1, restaurant-pos-setup:1
- **Reset *** [select] {never / financial year / calendar year / daily} → property-administration:3, setup:3, engineering-and-maintenance:2, reservation:2, user-and-access-management:2, banquets-and-events-setup:1
- **Padding (digits) *** [number] = 5 → NOWHERE

## ad-07-template-library

Table columns: Module Module; Type Type; Template Template; Language Language; Version Version; Status Status; Actions Actions

- **Sort by Module, lowest or A first** [radio] → property-administration:1, system-and-audit:1, user-and-access-management:1
- **Sort by Module, highest or Z first** [radio] → property-administration:1, system-and-audit:1, user-and-access-management:1
- **Sort by Type, lowest or A first** [radio] → front-desk:6, setup:6, front-desk-setup:5, reservation:5, housekeeping:4, general-ledger:2
- **Sort by Type, highest or Z first** [radio] → front-desk:6, setup:6, front-desk-setup:5, reservation:5, housekeeping:4, general-ledger:2
- **Sort by Template, lowest or A first** [radio] → front-desk-setup:1, setup:1, user-and-access-management:1
- **Sort by Template, highest or Z first** [radio] → front-desk-setup:1, setup:1, user-and-access-management:1
- **Sort by Language, lowest or A first** [radio] → NOWHERE
- **Sort by Language, highest or Z first** [radio] → NOWHERE
- **Sort by Version, lowest or A first** [radio] → cost-control-setup:1
- **Sort by Version, highest or Z first** [radio] → cost-control-setup:1
- **Sort by Status, lowest or A first** [radio] → front-desk:19, housekeeping:7, reservation:7, cost-control:5, banquets-and-events:3, general-ledger:3
- **Sort by Status, highest or Z first** [radio] → front-desk:19, housekeeping:7, reservation:7, cost-control:5, banquets-and-events:3, general-ledger:3
- **Sort by Actions, lowest or A first** [radio] → general-ledger:2, banquets-and-events:1, integrations:1, property-administration:1, system-and-audit:1, user-and-access-management:1
- **Sort by Actions, highest or Z first** [radio] → general-ledger:2, banquets-and-events:1, integrations:1, property-administration:1, system-and-audit:1, user-and-access-management:1
- **Content *** [textarea] = Dear {guest_name}, Thank you f → user-and-access-management:229, hr-and-payroll:221, general-ledger:141, front-desk:102, stores-and-inventory:93, engineering-and-maintenance:73
- **Activate from** [datetime-local] = 2026-10-22T10:00 → NOWHERE
- **Send a test to *** [text] = rohit.dev@avivkochi.example → setup:1

## ad-08-go-live-checklist

Table columns: Code; Setup; Status; What is open; Open; Data; Detail; Rows; Import

- **Test booking to check-out (reservation → check-in → folio → check-out ** [checkbox] → property-administration:1
- **Night audit run on a test date** [checkbox] → property-administration:1
- **POS order posted to a room** [checkbox] → property-administration:1
- **Payment gateway – card and UPI test payment** [checkbox] → property-administration:1
- **Door lock key card encoding (Salto)** [checkbox] → property-administration:1
- **e-invoice IRN on the sandbox** [checkbox] → property-administration:1
- **WhatsApp template test send** [checkbox] → property-administration:1
- **Printers – invoice, KOT, BEO, registration card** [checkbox] → property-administration:1
- **General Manager – Vikram Nathan *** [checkbox] → property-administration:2, owner-app-and-multi-property:1, user-and-access-management:1
- **Project lead – Neha Krish (project lead, Aviv PMS) *** [checkbox] → property-administration:1

## ad-09-data-import-centre

Table columns: Import; Row; Column; Problem; How to fix; Import Import; When When; Property Property; Type Type; File File; Rows Rows; OK OK; Errors Errors; Status Status; By By; Action Action

- **Property *** [select] {ZKC · The Aviv Kochi / ZMN · The Aviv Munnar / ZAL · The Aviv Alleppey Backwaters / ZCB · The Aviv Coimbatore / ZTV · The Aviv Thiruvananthapuram} → user-and-access-management:222, general-ledger:94, integrations:21, property-administration:19, mis-and-budgeting:15, owner-app-and-multi-property:12
- **Import type *** [select] {Rooms / Guest profiles / Companies / agents / Future reservations / Room blocks / Items / Vendors / Employees / Opening balances / Assets} → NOWHERE
- **File *** [file] → hr-and-payroll:217, general-ledger:111, receivables-payables-and-banking:38, cost-control:32, integrations:28, user-and-access-management:24
- **Validate only – nothing is saved** [radio] = validate → NOWHERE
- **Import – valid rows are loaded; rollback within 24 hours** [radio] = import → NOWHERE
- **Sort by Import, lowest or A first** [radio] → NOWHERE
- **Sort by Import, highest or Z first** [radio] → NOWHERE
- **Sort by When, lowest or A first** [radio] → front-desk-setup:28, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, setup:1
- **Sort by When, highest or Z first** [radio] → front-desk-setup:28, front-desk:3, housekeeping:2, reservation:2, housekeeping-setup:1, setup:1
- **Sort by Property, lowest or A first** [radio] → property-administration:1, user-and-access-management:1
- **Sort by Property, highest or Z first** [radio] → property-administration:1, user-and-access-management:1
- **Sort by Type, lowest or A first** [radio] → front-desk:6, setup:6, front-desk-setup:5, reservation:5, housekeeping:4, general-ledger:2
- **Sort by Type, highest or Z first** [radio] → front-desk:6, setup:6, front-desk-setup:5, reservation:5, housekeeping:4, general-ledger:2
- **Sort by File, lowest or A first** [radio] → NOWHERE
- **Sort by File, highest or Z first** [radio] → NOWHERE
- **Sort by Rows, lowest or A first** [radio] → NOWHERE
- **Sort by Rows, highest or Z first** [radio] → NOWHERE
- **Sort by OK, lowest or A first** [radio] → NOWHERE
- **Sort by OK, highest or Z first** [radio] → NOWHERE
- **Sort by Errors, lowest or A first** [radio] → NOWHERE
- **Sort by Errors, highest or Z first** [radio] → NOWHERE
- **Sort by Status, lowest or A first** [radio] → front-desk:19, housekeeping:7, reservation:7, cost-control:5, banquets-and-events:3, general-ledger:3
- **Sort by Status, highest or Z first** [radio] → front-desk:19, housekeeping:7, reservation:7, cost-control:5, banquets-and-events:3, general-ledger:3
- **Sort by By, lowest or A first** [radio] → housekeeping:1, user-and-access-management:1
- **Sort by By, highest or Z first** [radio] → housekeeping:1, user-and-access-management:1
- **Sort by Action, lowest or A first** [radio] → front-desk:5, setup:2, system-and-audit:2, user-and-access-management:2, front-desk-setup:1, housekeeping:1
- **Sort by Action, highest or Z first** [radio] → front-desk:5, setup:2, system-and-audit:2, user-and-access-management:2, front-desk-setup:1, housekeeping:1
- **Show all details** [checkbox] → user-and-access-management:34, stores-and-inventory:28, mis-and-budgeting:23, purchase:23, receivables-payables-and-banking:15, front-desk:13

## ad-o01-property-profile

Table columns: Item; Value; Licence; Number; Valid until


## ad-o02-go-live-sign-off

Table columns: Setup; Status; Import; When; Rows; Test; Result


## ad-r01-template-versions

Table columns: Module; Type; Template; Language; Version; Status; Since

- **Date** [select] {22-10-2026 / 30-09-2026} → hr-and-payroll:211, user-and-access-management:194, general-ledger:138, front-desk:81, stores-and-inventory:75, purchase:60

## ad-r02-number-series-and-gaps

Table columns: Module; Document; Prefix; Reset; Next; Kind; Gaps

- **Year** [select] {2026-27 / 2025-26} → hr-and-payroll:202, front-desk:40, mis-and-budgeting:31, reservation:15, engineering-and-maintenance:14, setup:14

## ad-r03-import-logs

Table columns: Import; When; Property; Type; File; Rows; OK; Errors; Status; By; Row; Column; Problem; Fix

- **Period** [select] {This month / Last 3 months / Since go-live} → general-ledger:17, mis-and-budgeting:12, engineering-and-maintenance:10, revenue-management:9, analytics-and-reports:8, dashboards-and-approvals:8
- **Show all details** [checkbox] → user-and-access-management:34, stores-and-inventory:28, mis-and-budgeting:23, purchase:23, receivables-payables-and-banking:15, front-desk:13