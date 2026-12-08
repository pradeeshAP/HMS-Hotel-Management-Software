# Setup fields of `tax-setup` and how far each label travels


## txs-01-gst-registrations

Table columns: GSTIN; Legal name; Trade name; State code; Registration type; E-invoice; Status; When; Who; What; Old → new

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, cost-control-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **GSTIN *** [text] → purchase:45, receivables-payables-and-banking:36, stores-and-inventory:31, front-desk:30, cost-control:27, general-ledger:24
- **Legal name *** [text] = The Aviv Kochi (legal entity t → front-desk-setup:1, purchase-setup:1, setup:1
- **Trade name *** [text] → front-desk-setup:1, purchase-setup:1
- **State *** [select] {Choose the state / 29 · Karnataka / 32 · Kerala / 33 · Tamil Nadu / 27 · Maharashtra} → receivables-payables-and-banking:35, front-desk:34, purchase:25, mis-and-budgeting:19, user-and-access-management:12, reservation:11
- **Registration type *** [select] {Regular / Composition / Input service distributor / Casual taxable person} → NOWHERE
- **Applicable** [checkbox] → hr-and-payroll:95, front-desk:4, housekeeping:2, housekeeping-setup:2, reservation:2, tax-setup:2
- **15 characters: state code, PAN, entity number, Z, check digit** [text] = 32AACCE1226H1Z9 → NOWHERE

## txs-02-tax-classes-and-rates

Table columns: Tax class; Effective from; CGST; SGST; IGST; Cess; Status; Confirmed by; When; Who; What; Old → new

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, cost-control-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Tax class *** [select] {Choose a class / Room accommodation – up to ₹7,500 a night / Room accommodation – above ₹7,500 a night / Restaurant service / Outdoor catering / banqu} → restaurant-pos:5, tax-setup:3, user-and-access-management:3, restaurant-pos-setup:2, banquets-and-events-setup:1, stores-setup:1
- **Effective from *** [date] = 2026-12-01 → hr-and-payroll:187, setup:3, hr-and-payroll-setup:1
- **CGST % *** [number] = 9 → purchase:35, restaurant-pos:16, general-ledger:14, tax-and-compliance:10, front-desk:8, front-desk-setup:5
- **SGST % *** [number] = 9 → purchase:35, restaurant-pos:16, general-ledger:14, tax-and-compliance:10, front-desk:8, front-desk-setup:5
- **IGST % *** [number] = 18 → general-ledger:10, tax-and-compliance:10, banquets-and-events:4, front-desk:3, general-ledger-setup:3, purchase:3
- **Cess % *** [number] = 0 → user-and-access-management:229, hr-and-payroll:188, front-desk:19, integrations:17, engineering-and-maintenance:15, system-and-audit:10
- **Show the new class form** [checkbox] → NOWHERE
- **Used for** [text] → cost-control-setup:2, front-desk-setup:2, lost-and-found-setup:2, purchase-setup:2, reservation:2, revenue-management:2
- **Show all details** [checkbox] → user-and-access-management:34, stores-and-inventory:28, mis-and-budgeting:23, purchase:23, receivables-payables-and-banking:15, front-desk:13
- **Confirmed by *** [text] = K. Raghavan & Co. → reservation:3, setup:3, hr-and-payroll:2, tax-setup:2, banquets-and-events:1, cost-control-setup:1
- **Date *** [date] = 2026-10-22 → hr-and-payroll:211, user-and-access-management:194, general-ledger:138, front-desk:81, stores-and-inventory:75, purchase:60
- **Reference** [text] → general-ledger:26, purchase:19, receivables-payables-and-banking:17, front-desk:13, banquets-and-events:8, reservation:8

## txs-03-hsn-sac-codes

Table columns: Code; Description; Tax class; Mapped charge codes / items; Mapped items; When; Who; What; Old → new

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, cost-control-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Tax class *** [select] {Choose a class / Room accommodation – up to ₹7,500 a night / Room accommodation – above ₹7,500 a night / Restaurant service / Outdoor catering / banqu} → restaurant-pos:5, tax-setup:3, user-and-access-management:3, restaurant-pos-setup:2, banquets-and-events-setup:1, stores-setup:1
- **Description of SAC 996311** [text] = Room or unit accommodation ser → NOWHERE
- **Tax class of SAC 996311** [select] {Room accommodation – up to ₹7,500 a night / Room accommodation – above ₹7,500 a night / Restaurant service / Outdoor catering / banquet / Laundry and } → NOWHERE
- **Description of SAC 996331** [text] = Services by restaurants and si → NOWHERE
- **Tax class of SAC 996331** [select] {Room accommodation – up to ₹7,500 a night / Room accommodation – above ₹7,500 a night / Restaurant service / Outdoor catering / banquet / Laundry and } → NOWHERE
- **Description of SAC 996334** [text] = Outdoor and event catering, ba → NOWHERE
- **Tax class of SAC 996334** [select] {Room accommodation – up to ₹7,500 a night / Room accommodation – above ₹7,500 a night / Restaurant service / Outdoor catering / banquet / Laundry and } → NOWHERE
- **Description of SAC 999711** [text] = Washing, cleaning and dyeing s → NOWHERE
- **Tax class of SAC 999711** [select] {Room accommodation – up to ₹7,500 a night / Room accommodation – above ₹7,500 a night / Restaurant service / Outdoor catering / banquet / Laundry and } → NOWHERE
- **Description of SAC 999722** [text] = Beauty, physical well-being an → NOWHERE
- **Tax class of SAC 999722** [select] {Room accommodation – up to ₹7,500 a night / Room accommodation – above ₹7,500 a night / Restaurant service / Outdoor catering / banquet / Laundry and } → NOWHERE
- **Description of SAC 996601** [text] = Rental services of road vehicl → NOWHERE
- **Tax class of SAC 996601** [select] {Room accommodation – up to ₹7,500 a night / Room accommodation – above ₹7,500 a night / Restaurant service / Outdoor catering / banquet / Laundry and } → NOWHERE
- **Description of SAC 998555** [text] = Tour operator and travel arran → NOWHERE
- **Tax class of SAC 998555** [select] {Room accommodation – up to ₹7,500 a night / Room accommodation – above ₹7,500 a night / Restaurant service / Outdoor catering / banquet / Laundry and } → NOWHERE
- **Description of SAC 998414** [text] = Telephone and other telecommun → NOWHERE
- **Tax class of SAC 998414** [select] {Room accommodation – up to ₹7,500 a night / Room accommodation – above ₹7,500 a night / Restaurant service / Outdoor catering / banquet / Laundry and } → NOWHERE
- **Description of SAC 998397** [text] = Other professional, technical  → NOWHERE
- **Tax class of SAC 998397** [select] {Room accommodation – up to ₹7,500 a night / Room accommodation – above ₹7,500 a night / Restaurant service / Outdoor catering / banquet / Laundry and } → NOWHERE
- **Description of SAC 997119** [text] = Other financial services (fore → NOWHERE
- **Tax class of SAC 997119** [select] {Room accommodation – up to ₹7,500 a night / Room accommodation – above ₹7,500 a night / Restaurant service / Outdoor catering / banquet / Laundry and } → NOWHERE
- **Description of SAC 999799** [text] = Other services not elsewhere c → NOWHERE

## txs-04-tax-rules

Table columns: From (₹ per night); To (₹ per night); Tax class; Rate today; When; Who; What; Old → new

- **From value of slab 1** [text] = 0 → NOWHERE
- **To value of slab 1** [text] = 1,000 → NOWHERE
- **Tax class of slab 1** [select] {Room accommodation – up to ₹7,500 a night / Room accommodation – above ₹7,500 a night} → NOWHERE
- **From value of slab 2** [text] = 1,001 → NOWHERE
- **To value of slab 2** [text] = 7,500 → NOWHERE
- **Tax class of slab 2** [select] {Room accommodation – up to ₹7,500 a night / Room accommodation – above ₹7,500 a night} → NOWHERE
- **From value of slab 3** [text] = 7,501 → NOWHERE
- **To value of slab 3** [text] = and above → NOWHERE
- **Tax class of slab 3** [select] {Room accommodation – up to ₹7,500 a night / Room accommodation – above ₹7,500 a night} → NOWHERE
- **Hotel has declared a room tariff above ₹7,500 (specified premises)** [select] {No / Yes} → NOWHERE
- **Food and beverages** [checkbox] = Food and beverages → minibar-setup:1, tax-setup:1
- **Outdoor catering** [checkbox] = Outdoor catering → tax-setup:3
- **Club and health club memberships** [checkbox] = Club and health club membershi → tax-setup:1
- **Motor vehicles (seating up to 13)** [checkbox] = Motor vehicles (seating up to  → tax-setup:1
- **Goods or services for personal consumption** [checkbox] = Goods or services for personal → tax-setup:1
- **Works contract for immovable property** [checkbox] = Works contract for immovable p → tax-setup:1
- **Beauty treatment and cosmetic surgery** [checkbox] = Beauty treatment and cosmetic  → NOWHERE
- **Travel benefits to employees** [checkbox] = Travel benefits to employees → tax-setup:1
- **Goods transport agency (GTA)** [checkbox] = Goods transport agency (GTA) → tax-setup:1
- **Legal services by an advocate** [checkbox] = Legal services by an advocate → tax-setup:1
- **Security services from a non-body corporate** [checkbox] = Security services from a non-b → tax-setup:1
- **Renting of motor vehicle with operator** [checkbox] = Renting of motor vehicle with  → tax-setup:1
- **Sponsorship services** [checkbox] = Sponsorship services → NOWHERE
- **Services by a director** [checkbox] = Services by a director → tax-setup:1
- **Renting of commercial property by an unregistered person** [checkbox] = Renting of commercial property → tax-setup:1
- **Confirmed by *** [text] = K. Raghavan & Co. → reservation:3, setup:3, hr-and-payroll:2, tax-setup:2, banquets-and-events:1, cost-control-setup:1
- **Date *** [date] = 2026-10-20 → hr-and-payroll:211, user-and-access-management:194, general-ledger:138, front-desk:81, stores-and-inventory:75, purchase:60
- **The tax practitioner has confirmed these rules in writing** [checkbox] → NOWHERE

## txs-05-e-invoice-settings

Table columns: When; Who; What; Old → new

- **IRP / GSP provider *** [select] {NIC e-invoice portal (direct API) / ClearTax (GSP) / Masters India (GSP) / IRIS (GSP)} → NOWHERE
- **Portal *** [select] {IRP 1 – NIC / IRP 2 – NIC} → tax-and-compliance:7, front-desk:6, integrations:2, receivables-payables-and-banking:2, reservation:2, banquets-and-events:1
- **API user name** [text] → NOWHERE
- **API password** [password] → NOWHERE
- **Client ID** [text] → integrations:20, banquets-and-events:1
- **Client secret** [password] → integrations:20
- **B2B invoices** [checkbox] = b2b → front-desk:4, front-desk-setup:1, tax-setup:1
- **Credit notes** [checkbox] = cn → receivables-payables-and-banking:11, user-and-access-management:9, front-desk:4, tax-and-compliance:4, front-desk-setup:2, common:1
- **Debit notes** [checkbox] = dn → tax-and-compliance:3, laundry:2, housekeeping-setup:1, stores-and-inventory:1
- **B2C invoices (dynamic QR only)** [checkbox] = b2c → front-desk:1
- **Test mode – sandbox** [checkbox] → NOWHERE

## txs-06-tds-tcs-sections

Table columns: Section; Nature of payment / used for; Rate – individuals; Rate – others; Threshold; Vendor; Rate; Limit; Validity; Status; When; Who; What; Old → new

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, cost-control-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Section *** [text] → hr-and-payroll:188, housekeeping:20, housekeeping-setup:9, front-desk:7, tax-and-compliance:6, front-desk-setup:5
- **Nature of payment *** [text] → NOWHERE
- **Rate – individuals (%) *** [number] → NOWHERE
- **Rate – others (%) *** [number] → NOWHERE
- **Threshold (₹) *** [number] → mis-and-budgeting-setup:5, mis-and-budgeting:4, housekeeping-setup:2, revenue-management:2, revenue-management-setup:2, user-and-access-management:2
- **Rate for individuals under 192** [text] = Slab rates → NOWHERE
- **Rate for others under 192** [text] = Slab rates → NOWHERE
- **Threshold under 192** [text] = Above the basic exemption → NOWHERE
- **Rate for individuals under 194C** [text] = 1 → NOWHERE
- **Rate for others under 194C** [text] = 2 → NOWHERE
- **Threshold under 194C** [text] = ₹30,000 single · ₹1,00,000 a y → NOWHERE
- **Rate for individuals under 194J** [text] = 10 (2 technical) → NOWHERE
- **Rate for others under 194J** [text] = 10 (2 technical) → NOWHERE
- **Threshold under 194J** [text] = ₹50,000 a year → NOWHERE
- **Rate for individuals under 194I** [text] = 10 / 2 → NOWHERE
- **Rate for others under 194I** [text] = 10 / 2 → NOWHERE
- **Threshold under 194I** [text] = ₹50,000 a month → NOWHERE
- **Rate for individuals under 194H** [text] = 2 → NOWHERE
- **Rate for others under 194H** [text] = 2 → NOWHERE
- **Threshold under 194H** [text] = ₹20,000 a year → NOWHERE
- **Rate for individuals under 194Q** [text] = 0.1 → NOWHERE
- **Rate for others under 194Q** [text] = 0.1 → NOWHERE
- **Threshold under 194Q** [text] = above ₹50,00,000 a year per ve → NOWHERE
- **Rate for individuals under 194O** [text] = 0.1 → NOWHERE
- **Rate for others under 194O** [text] = 0.1 → NOWHERE
- **Threshold under 194O** [text] = – → NOWHERE
- **No-PAN rate (%) *** [number] = 20 → tax-setup:1

## txs-07-compliance-calendar

Table columns: Item; Next due; Reminder days; Owner; Note; When; Who; What; Old → new

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, cost-control-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Item *** [text] → stores-and-inventory:87, purchase:45, lost-and-found:42, front-desk:26, cost-control:24, restaurant-pos:22
- **Due rule *** [text] → NOWHERE
- **Reminder days *** [text] = 5, 2 → engineering-setup:1, finance-setup:1
- **Owner *** [select] {Priya Mohan (Tax Accountant) / Lakshmi Ishaan (Financial Controller) / Joseph Mathew (Income Auditor) / Meera Nathan (HR Manager)} → user-and-access-management:227, banquets-and-events:28, integrations:21, lost-and-found:21, owner-app-and-multi-property:15, property-administration:7
- **Days before the due date, separated by commas** [text] = 5, 2 → NOWHERE
- **Owner of GSTR-1 – outward supplies** [select] {Priya Mohan (Tax Accountant) / Lakshmi Ishaan (Financial Controller) / Joseph Mathew (Income Auditor)} → NOWHERE
- **Owner of GSTR-3B – summary return and payment** [select] {Priya Mohan (Tax Accountant) / Lakshmi Ishaan (Financial Controller) / Joseph Mathew (Income Auditor)} → NOWHERE
- **Owner of TDS payment (challan 281)** [select] {Priya Mohan (Tax Accountant) / Lakshmi Ishaan (Financial Controller) / Joseph Mathew (Income Auditor)} → NOWHERE
- **Owner of TDS return 24Q / 26Q** [select] {Priya Mohan (Tax Accountant) / Lakshmi Ishaan (Financial Controller) / Joseph Mathew (Income Auditor)} → NOWHERE
- **Owner of TDS certificates Form 16A** [select] {Priya Mohan (Tax Accountant) / Lakshmi Ishaan (Financial Controller) / Joseph Mathew (Income Auditor)} → NOWHERE
- **Owner of GSTR-9 – annual return** [select] {Priya Mohan (Tax Accountant) / Lakshmi Ishaan (Financial Controller) / Joseph Mathew (Income Auditor)} → NOWHERE
- **Owner of GSTR-9C – reconciliation statement** [select] {Priya Mohan (Tax Accountant) / Lakshmi Ishaan (Financial Controller) / Joseph Mathew (Income Auditor)} → NOWHERE

## txs-o01-tax-configuration-summary

Table columns: Class; From; CGST / SGST / IGST %; Cess %; Status; Confirmed by; Code; Description; Section; Nature; Individuals %; Others %; Threshold
