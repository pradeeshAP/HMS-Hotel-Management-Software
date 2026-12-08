# Setup fields of `hr-and-payroll-setup` and how far each label travels


## hrs-01-establishment

Table columns: Registration; Number; Authority; Status; When; Who; What; Old → new

- **Show the form** [checkbox] → engineering-setup:6, hr-and-payroll-setup:6, cost-control-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Registration *** [text] → front-desk:17, receivables-payables-and-banking:11, front-desk-setup:8, tax-setup:8, property-administration:5, user-and-access-management:5
- **Number *** [text] → user-and-access-management:193, hr-and-payroll:190, purchase:37, front-desk:33, receivables-payables-and-banking:24, lost-and-found:22
- **Authority** [text] → engineering-and-maintenance:2, front-desk:2, reservation:2, setup:2, engineering-setup:1, front-desk-setup:1
- **Valid until** [date] → property-administration:3, banquets-and-events:2, engineering-and-maintenance:2, reservation:2, system-and-audit:2, banquets-and-events-setup:1
- **Legal entity** [text] = The Aviv Kochi (legal entity n → property-administration:8, setup:1, tax-setup:1
- **PAN** [text] = AACCE1226H → hr-and-payroll:201, front-desk:60, engineering-and-maintenance:25, purchase:24, reservation:21, lost-and-found:20
- **TAN** [text] = CHNZ01422E → user-and-access-management:222, hr-and-payroll:201, purchase:24, front-desk:19, housekeeping-setup:17, housekeeping:16
- **PF establishment code** [text] = KRKCH0084521000 → NOWHERE
- **ESI employer code** [text] = 53000412870001099 → NOWHERE
- **Professional tax registration** [text] = PT/COC/MTC/2019/04417 → NOWHERE
- **Shops & Establishments registration** [text] = KL/ERN/SE/2019/118842 → NOWHERE
- **Labour Welfare Fund registration** [text] = KSCEWWF/ERN/2019/7731 → NOWHERE

## hrs-02-organisation

Table columns: Code; Department; Head; Employees; Grade; Level; Gross range; Designation; Type; What applies; When; Who; What; Old → new

- **Show the form** [checkbox] → engineering-setup:6, hr-and-payroll-setup:6, cost-control-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Add *** [select] {Department / Designation / Grade / Employment type} → hr-and-payroll:190, purchase:34, engineering-and-maintenance:29, front-desk-setup:26, lost-and-found:25, front-desk:22
- **Grade (designations)** [select] {G1 / G2 / G3 / G4 / G5 / G6 / G7 / G8} → hr-and-payroll:203, front-desk:6, front-desk-setup:5, dashboards-and-approvals:4, hr-and-payroll-setup:4, reservation:4
- **Department Front office** [text] = Front office → front-desk:1, front-desk-setup:1, mis-and-budgeting-setup:1, reservation:1, setup:1
- **Department Housekeeping** [text] = Housekeeping → stores-and-inventory:12, front-desk:1, front-desk-setup:1, housekeeping:1, hr-and-payroll:1, linen-and-amenities:1
- **Department F&B service** [text] = F&B service → stores-and-inventory:2
- **Department Kitchen** [text] = Kitchen → stores-and-inventory:3
- **Department Engineering** [text] = Engineering → stores-and-inventory:3, front-desk:1, hr-and-payroll:1
- **Department Security** [text] = Security → NOWHERE
- **Department Sales & marketing** [text] = Sales & marketing → general-ledger-setup:1
- **Department Accounts** [text] = Accounts → general-ledger-setup:1
- **Department HR** [text] = HR → general-ledger-setup:1, hr-and-payroll:1, mis-and-budgeting-setup:1
- **Department IT** [text] = IT → general-ledger-setup:2, front-desk:1, general-ledger:1, hr-and-payroll:1, stores-and-inventory:1
- **Department Stores & purchase** [text] = Stores & purchase → NOWHERE
- **Department Management** [text] = Management → NOWHERE
- **Department Laundry** [text] = Laundry → general-ledger-setup:1, user-and-access-management:1
- **Department Spa** [text] = Spa → general-ledger-setup:2, general-ledger:1, hr-and-payroll:1
- **Grade of Room attendant** [select] {G1 / G2 / G3 / G4 / G5 / G6 / G7 / G8} → NOWHERE
- **Grade of Floor supervisor** [select] {G1 / G2 / G3 / G4 / G5 / G6 / G7 / G8} → NOWHERE
- **Grade of Executive housekeeper** [select] {G1 / G2 / G3 / G4 / G5 / G6 / G7 / G8} → NOWHERE
- **Grade of Front office associate** [select] {G1 / G2 / G3 / G4 / G5 / G6 / G7 / G8} → NOWHERE
- **Grade of Guest relations executive** [select] {G1 / G2 / G3 / G4 / G5 / G6 / G7 / G8} → NOWHERE
- **Grade of Front office manager** [select] {G1 / G2 / G3 / G4 / G5 / G6 / G7 / G8} → NOWHERE
- **Grade of Steward** [select] {G1 / G2 / G3 / G4 / G5 / G6 / G7 / G8} → NOWHERE
- **Grade of Captain** [select] {G1 / G2 / G3 / G4 / G5 / G6 / G7 / G8} → NOWHERE
- **Grade of Commis** [select] {G1 / G2 / G3 / G4 / G5 / G6 / G7 / G8} → NOWHERE
- **Grade of Chef de partie** [select] {G1 / G2 / G3 / G4 / G5 / G6 / G7 / G8} → NOWHERE
- **Grade of Executive chef** [select] {G1 / G2 / G3 / G4 / G5 / G6 / G7 / G8} → NOWHERE
- **Grade of Electrician** [select] {G1 / G2 / G3 / G4 / G5 / G6 / G7 / G8} → NOWHERE
- **Grade of Shift engineer** [select] {G1 / G2 / G3 / G4 / G5 / G6 / G7 / G8} → NOWHERE
- **Grade of Chief engineer** [select] {G1 / G2 / G3 / G4 / G5 / G6 / G7 / G8} → NOWHERE
- **Grade of Security guard** [select] {G1 / G2 / G3 / G4 / G5 / G6 / G7 / G8} → NOWHERE
- **Grade of Accountant** [select] {G1 / G2 / G3 / G4 / G5 / G6 / G7 / G8} → NOWHERE
- **Grade of Financial controller** [select] {G1 / G2 / G3 / G4 / G5 / G6 / G7 / G8} → NOWHERE

## hrs-03-pay-components-and-structures

Table columns: Code; Component; Calculation; Tax; PF wage; ESI wage; GL; Grade; Gross; Basic; HRA; Conv. + uniform; Special; Employer PF + ESI; Annual CTC; Status; When; Who; What; Old → new

- **Show the form** [checkbox] → engineering-setup:6, hr-and-payroll-setup:6, cost-control-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Component *** [text] → hr-and-payroll:188, hr-and-payroll-setup:8, user-and-access-management:3, reservation:1, system-and-audit:1
- **Earning or deduction *** [select] {Earning / Deduction} → NOWHERE
- **Calculation *** [select] {Fixed / % of another / Attendance-based / Input} → hr-and-payroll:1, hr-and-payroll-setup:1
- **GL head *** [select] {5601 · Salaries and wages / 5602 · PF and ESI – employer share / 2320 · PF and ESI payable / 2310 · TDS payable} → NOWHERE
- **Calculation of BASIC** [select] {Fixed / % of another / Attendance-based / Input / Balancing figure of CTC} → NOWHERE
- **Taxable** [checkbox] → purchase:41, stores-and-inventory:31, front-desk:10, tax-and-compliance:9, banquets-and-events:5, front-desk-setup:5
- **PF wage** [checkbox] → hr-and-payroll:190
- **ESI wage** [checkbox] → NOWHERE
- **Calculation of DA** [select] {Fixed / % of another / Attendance-based / Input / Balancing figure of CTC} → NOWHERE
- **Calculation of HRA** [select] {Fixed / % of another / Attendance-based / Input / Balancing figure of CTC / % of basic (40 %)} → NOWHERE
- **Calculation of CONV** [select] {Fixed / % of another / Attendance-based / Input / Balancing figure of CTC} → NOWHERE
- **Calculation of SPL** [select] {Fixed / % of another / Attendance-based / Input / Balancing figure of CTC} → NOWHERE
- **Calculation of UNI** [select] {Fixed / % of another / Attendance-based / Input / Balancing figure of CTC / Fixed ₹600} → NOWHERE
- **Calculation of NSA** [select] {Fixed / % of another / Attendance-based / Input / Balancing figure of CTC / Attendance-based ₹100 a night} → NOWHERE
- **Calculation of OT** [select] {Fixed / % of another / Attendance-based / Input / Balancing figure of CTC / Input – 2 × hourly rate (HRS-07)} → NOWHERE
- **Calculation of INC** [select] {Fixed / % of another / Attendance-based / Input / Balancing figure of CTC} → NOWHERE
- **Calculation of SVC** [select] {Fixed / % of another / Attendance-based / Input / Balancing figure of CTC / Input – points by grade} → NOWHERE
- **Calculation of BON** [select] {Fixed / % of another / Attendance-based / Input / Balancing figure of CTC / 8.33 % of bonus wage (HRS-04)} → NOWHERE
- **Calculation of LENC** [select] {Fixed / % of another / Attendance-based / Input / Balancing figure of CTC / Input at exit / year end} → NOWHERE
- **Calculation of PF** [select] {Fixed / % of another / Attendance-based / Input / Balancing figure of CTC / 12 % of PF wage} → NOWHERE
- **Calculation of ESI** [select] {Fixed / % of another / Attendance-based / Input / Balancing figure of CTC / 0.75 % of ESI wage} → NOWHERE
- **Calculation of PT** [select] {Fixed / % of another / Attendance-based / Input / Balancing figure of CTC / Half-yearly slab (Kerala)} → NOWHERE
- **Calculation of LWF** [select] {Fixed / % of another / Attendance-based / Input / Balancing figure of CTC / ₹50 a month (to confirm)} → NOWHERE
- **Calculation of TDS** [select] {Fixed / % of another / Attendance-based / Input / Balancing figure of CTC / Projected annual tax ÷ months left} → NOWHERE
- **Calculation of ADV** [select] {Fixed / % of another / Attendance-based / Input / Balancing figure of CTC / Instalments (HRS-07)} → NOWHERE
- **Calculation of CAN** [select] {Fixed / % of another / Attendance-based / Input / Balancing figure of CTC / ₹25 a working day} → NOWHERE
- **Calculation of UREC** [select] {Fixed / % of another / Attendance-based / Input / Balancing figure of CTC} → NOWHERE
- **Show all details** [checkbox] → user-and-access-management:34, stores-and-inventory:28, mis-and-budgeting:23, purchase:23, receivables-payables-and-banking:15, front-desk:13

## hrs-04-statutory-settings

Table columns: Half-yearly gross; Tax; Setting; From; Status; Values; When; Who; What; Old → new

- **Employee (%) *** [number] = 12 → hr-and-payroll:218, user-and-access-management:189, mis-and-budgeting:11, property-administration:6, hr-and-payroll-setup:5, general-ledger-setup:3
- **Employer (%) *** [number] = 12 → hr-and-payroll:201, mis-and-budgeting:9, general-ledger:8, general-ledger-setup:3, hr-and-payroll-setup:3, mis-and-budgeting-setup:1
- **EPS share of employer (%) *** [number] = 8.33 → NOWHERE
- **Wage ceiling (₹) *** [number] = 15000 → NOWHERE
- **EDLI (%) *** [number] = 0.5 → hr-and-payroll:3
- **Admin charges (%) *** [number] = 0.5 → NOWHERE
- **PF on actual wages above the ceiling** [checkbox] → NOWHERE
- **Coverage – gross up to (₹) *** [number] = 21000 → NOWHERE
- **Contribution periods *** [select] {April – September and October – March} → NOWHERE
- **Half-yearly tax for up to ₹11,999** [text] = nil → NOWHERE
- **Half-yearly tax for ₹12,000 – ₹17,999** [text] = ₹320 → NOWHERE
- **Half-yearly tax for ₹18,000 – ₹29,999** [text] = ₹450 → NOWHERE
- **Half-yearly tax for ₹30,000 – ₹44,999** [text] = ₹600 → NOWHERE
- **Half-yearly tax for ₹45,000 – ₹99,999** [text] = ₹750 → NOWHERE
- **Half-yearly tax for ₹1,00,000 – ₹1,24,999** [text] = ₹1,000 → NOWHERE
- **Half-yearly tax for ₹1,25,000 and above** [text] = ₹1,250 → NOWHERE
- **Default regime *** [select] {New regime / Old regime} → NOWHERE
- **Standard deduction (₹) *** [number] = 75000 → hr-and-payroll:1
- **Declaration window closes *** [date] = 2026-04-30 → NOWHERE
- **Proof deadline *** [date] = 2027-01-15 → NOWHERE
- **Eligibility – wage up to (₹ a month) *** [number] = 21000 → NOWHERE
- **Minimum (%) *** [number] = 8.33 → hr-and-payroll:188, setup:8, revenue-management:5, banquets-and-events:4, stores-and-inventory:4, dashboards-and-approvals-setup:2
- **Maximum (%) *** [number] = 20 → housekeeping-setup:6, setup:5, front-desk:4, front-desk-setup:3, housekeeping:2, stores-and-inventory:2
- **Eligibility (years) *** [number] = 5 → housekeeping:1, tax-and-compliance:1
- **Provision *** [select] {Monthly / Yearly (actuarial)} → hr-and-payroll:190, general-ledger:5, cost-control:2

## hrs-05-shifts-and-attendance

Table columns: Code · name; Start – end; Break; Night shift; Used by; Department; M; E; N; Device; Location; IP / cloud key; Status; When; Who; What; Old → new

- **Show the form** [checkbox] → engineering-setup:6, hr-and-payroll-setup:6, cost-control-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Shift code *** [text] → housekeeping-setup:4, engineering-setup:1, housekeeping:1, hr-and-payroll:1
- **Start *** [time] = 16:00 → hr-and-payroll:191, engineering-and-maintenance:30, front-desk:24, housekeeping:16, housekeeping-setup:11, mis-and-budgeting:11
- **End *** [time] = 00:30 → user-and-access-management:228, hr-and-payroll:205, front-desk:102, purchase:69, stores-and-inventory:46, front-desk-setup:36
- **Break (min) *** [number] = 30 → hr-and-payroll:188, restaurant-pos:24, front-desk:18, reservation:11, banquets-and-events:10, kitchen-display:8
- **Night** [checkbox] → user-and-access-management:225, hr-and-payroll:190, front-desk:57, reservation:25, housekeeping:24, integrations:22
- **Late grace (minutes) *** [number] = 10 → NOWHERE
- **Late mark after (minutes) *** [number] = 10 → NOWHERE
- **Half day under (hours) *** [number] = 4 → hr-and-payroll:1
- **Weekly off pattern *** [select] {Rotating / Fixed day} → NOWHERE
- **Minimum staff of Front office in shift M** [number] = 4 → NOWHERE
- **Minimum staff of Front office in shift E** [number] = 3 → NOWHERE
- **Minimum staff of Front office in shift N** [number] = 2 → NOWHERE
- **Minimum staff of Housekeeping in shift M** [number] = 12 → NOWHERE
- **Minimum staff of Housekeeping in shift E** [number] = 5 → NOWHERE
- **Minimum staff of Housekeeping in shift N** [number] = 1 → NOWHERE
- **Minimum staff of F&B service in shift M** [number] = 8 → NOWHERE
- **Minimum staff of F&B service in shift E** [number] = 10 → NOWHERE
- **Minimum staff of F&B service in shift N** [number] = 1 → NOWHERE
- **Minimum staff of Kitchen in shift M** [number] = 6 → NOWHERE
- **Minimum staff of Kitchen in shift E** [number] = 8 → NOWHERE
- **Minimum staff of Kitchen in shift N** [number] = 0 → NOWHERE
- **Minimum staff of Engineering in shift M** [number] = 3 → NOWHERE
- **Minimum staff of Engineering in shift E** [number] = 2 → NOWHERE
- **Minimum staff of Engineering in shift N** [number] = 1 → NOWHERE
- **Minimum staff of Security in shift M** [number] = 4 → NOWHERE
- **Minimum staff of Security in shift E** [number] = 4 → NOWHERE
- **Minimum staff of Security in shift N** [number] = 4 → NOWHERE
- **Allow punching from the phone** [checkbox] → NOWHERE
- **Geofence radius (m)** [number] = 150 → NOWHERE
- **Selfie required** [checkbox] → NOWHERE

## hrs-06-leave-and-holidays

Table columns: Leave; Accrual; Max carry forward; Encashable; Date; Holiday; Type; Work on the day; When; Who; What; Old → new

- **Show the form** [checkbox] → engineering-setup:6, hr-and-payroll-setup:6, cost-control-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Date *** [date] → hr-and-payroll:211, user-and-access-management:194, general-ledger:138, front-desk:81, stores-and-inventory:75, purchase:60
- **Holiday *** [text] → receivables-payables-and-banking:10, general-ledger:8, hr-and-payroll-setup:8, reservation:7, owner-app-and-multi-property:4, user-and-access-management:3
- **Type *** [select] {National / Festival / Optional} → hr-and-payroll:194, user-and-access-management:192, front-desk:51, general-ledger:43, purchase:36, front-desk-setup:26
- **Accrual of CL** [text] = 12 a year · 1 a month → NOWHERE
- **Accrual of SL** [text] = 12 a year → NOWHERE
- **Accrual of EL** [text] = 1 for every 20 days worked → NOWHERE
- **Accrual of ML** [text] = 26 weeks → NOWHERE
- **Accrual of PL** [text] = 5 days → NOWHERE
- **Accrual of CO** [text] = for a holiday or weekly off wo → NOWHERE
- **Accrual of LOP** [text] = – → NOWHERE

## hrs-07-overtime-advances-and-approvals

Table columns: Type; Maximum; Instalments; Request; First; Second; Third; Time limit; When; Who; What; Old → new

- **Show the form** [checkbox] → engineering-setup:6, hr-and-payroll-setup:6, cost-control-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Advance type *** [text] → analytics-and-reports:2, general-ledger:1
- **Maximum *** [text] → housekeeping-setup:6, setup:5, front-desk:4, front-desk-setup:3, housekeeping:2, stores-and-inventory:2
- **Instalments *** [number] → hr-and-payroll:3, hr-and-payroll-setup:1
- **Eligible grades *** [select] {G1 – G4 / G1 – G3 / All grades} → NOWHERE
- **Rate (× ordinary) *** [number] = 2 → hr-and-payroll:202, stores-and-inventory:67, purchase:63, front-desk:41, user-and-access-management:30, integrations:29
- **Daily limit (hours) *** [number] = 2 → revenue-management:3, front-desk:2, user-and-access-management:2, dashboards-and-approvals:1, dashboards-and-approvals-setup:1, front-desk-setup:1
- **Weekly limit (hours) *** [number] = 10 → NOWHERE
- **Maximum of Salary advance** [text] = one month's net pay → NOWHERE
- **Instalments of Salary advance** [number] = 3 → NOWHERE
- **Maximum of Festival advance (Onam / Christmas)** [text] = ₹10,000 → NOWHERE
- **Instalments of Festival advance (Onam / Christmas)** [number] = 5 → NOWHERE
- **Maximum of Medical emergency** [text] = ₹25,000 → NOWHERE
- **Instalments of Medical emergency** [number] = 10 → NOWHERE

## hrs-08-documents-templates-and-numbering

Table columns: Document; Validity; Needed for; Template; Status; Fields; When; Who; What; Old → new

- **Show the form** [checkbox] → engineering-setup:6, hr-and-payroll-setup:6, cost-control-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Document type *** [text] → cost-control:1, front-desk:1, owner-app-and-multi-property:1, reservation:1, stores-and-inventory:1
- **Validity** [text] → property-administration:7, purchase:2, engineering-setup:1, reservation:1, restaurant-pos-setup:1, setup:1
- **Employee number format *** [text] = EMP-nnnn → NOWHERE
- **Next number *** [text] = EMP-3015 → front-desk:3, housekeeping-setup:2, banquets-and-events-setup:1, finance-setup:1, general-ledger-setup:1, lost-and-found-setup:1

## hrs-o01-salary-structure-sheet

Table columns: Grade; Gross; Basic; HRA; Conv. + uniform; Special; Employer PF; Annual CTC; Status

- **Show all details** [checkbox] → user-and-access-management:34, stores-and-inventory:28, mis-and-budgeting:23, purchase:23, receivables-payables-and-banking:15, front-desk:13