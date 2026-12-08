# Setup fields of `purchase-setup` and how far each label travels


## prs-01-vendor-master

Table columns: Vendor Vendor; GSTIN · PAN GSTIN · PAN; Categories Categories; Terms · TDS Terms · TDS; Bank Bank; Status Status

- **Category All categories Fresh produce Meat & seafood Dairy Dry groceri** [select] {All categories / Fresh produce / Meat & seafood / Dairy / Dry groceries / Beverages / Liquor / Housekeeping supplies / Guest amenities / Linen} → purchase-setup:1
- **State All states Kerala Maharashtra Delhi Karnataka Tamil Nadu** [select] {All states / Kerala / Maharashtra / Delhi / Karnataka / Tamil Nadu} → NOWHERE
- **Payment terms All terms Advance On delivery 7 days 15 days 30 days 45 ** [select] {All terms / Advance / On delivery / 7 days / 15 days / 30 days / 45 days} → NOWHERE
- **Sort by Vendor, lowest or A first** [radio] → front-desk:2, receivables-payables-and-banking:2, front-desk-setup:1
- **Sort by Vendor, highest or Z first** [radio] → front-desk:2, receivables-payables-and-banking:2, front-desk-setup:1
- **Sort by GSTIN · PAN, lowest or A first** [radio] → NOWHERE
- **Sort by GSTIN · PAN, highest or Z first** [radio] → NOWHERE
- **Sort by Categories, lowest or A first** [radio] → NOWHERE
- **Sort by Categories, highest or Z first** [radio] → NOWHERE
- **Sort by Terms · TDS, lowest or A first** [radio] → NOWHERE
- **Sort by Terms · TDS, highest or Z first** [radio] → NOWHERE
- **Sort by Bank, lowest or A first** [radio] → NOWHERE
- **Sort by Bank, highest or Z first** [radio] → NOWHERE
- **Sort by Status, lowest or A first** [radio] → front-desk:19, housekeeping:7, reservation:7, cost-control:5, banquets-and-events:3, general-ledger:3
- **Sort by Status, highest or Z first** [radio] → front-desk:19, housekeeping:7, reservation:7, cost-control:5, banquets-and-events:3, general-ledger:3
- **Vendor code** [text] = V-3044 (next number) → purchase:2, property-administration:1
- **Legal name *** [text] → front-desk-setup:1, setup:1, tax-setup:1
- **Trade name *** [text] → front-desk-setup:1, tax-setup:1
- **GSTIN** [text] → purchase:45, receivables-payables-and-banking:36, stores-and-inventory:31, front-desk:30, cost-control:27, general-ledger:24
- **State *** [select] {Kerala / Maharashtra / Delhi / Karnataka / Tamil Nadu} → receivables-payables-and-banking:35, front-desk:34, purchase:25, mis-and-budgeting:19, user-and-access-management:12, reservation:11
- **Not registered under GST – flag for reverse charge (RCM)** [checkbox] = 1 → NOWHERE
- **PAN *** [text] → hr-and-payroll:201, front-desk:60, engineering-and-maintenance:25, purchase:24, reservation:21, lost-and-found:20
- **MSME / Udyam no.** [text] → NOWHERE
- **TDS section** [select] {None / 194C – Contractors / 194J – Professional / technical fees / 194I – Rent / 194Q – Purchase of goods / 194H – Commission} → tax-setup:2
- **Address *** [textarea] → hr-and-payroll:189, lost-and-found:18, front-desk:15, property-administration:10, front-desk-setup:7, integrations:6
- **Contact person *** [text] → banquets-and-events:8, front-desk:1, front-desk-setup:1, reservation:1
- **Email *** [email] → hr-and-payroll:187, user-and-access-management:183, purchase:39, integrations:29, lost-and-found:29, front-desk:24
- **Phone *** [tel] → lost-and-found:34, engineering-and-maintenance:28, integrations:27, housekeeping:22, front-desk:19, housekeeping-setup:18
- **Fresh produce** [checkbox] = Fresh produce → purchase:3, purchase-setup:2, tax-setup:1
- **Meat & seafood** [checkbox] = Meat & seafood → purchase:2, purchase-setup:2, stores-setup:2, linen-and-amenities-setup:1, minibar-setup:1, stores-and-inventory:1
- **Dairy** [checkbox] = Dairy → stores-and-inventory:3, purchase:2, purchase-setup:2, restaurant-pos-setup:2, stores-setup:2, linen-and-amenities-setup:1
- **Dry groceries** [checkbox] = Dry groceries → purchase:4, purchase-setup:3, stores-and-inventory:2
- **Beverages** [checkbox] = Beverages → purchase:23, general-ledger:13, stores-and-inventory:8, receivables-payables-and-banking:5, restaurant-pos:5, tax-and-compliance:4
- **Liquor** [checkbox] = Liquor → purchase:20, general-ledger:13, banquets-and-events:6, minibar:5, mis-and-budgeting:5, restaurant-pos:5
- **Housekeeping supplies** [checkbox] = Housekeeping supplies → general-ledger:10, mis-and-budgeting:6, general-ledger-setup:3, stores-and-inventory:3, cost-control:2, mis-and-budgeting-setup:2
- **Guest amenities** [checkbox] = Guest amenities → general-ledger:9, mis-and-budgeting:5, general-ledger-setup:3, stores-and-inventory:3, cost-control:2, mis-and-budgeting-setup:2
- **Linen** [checkbox] = Linen → user-and-access-management:52, stores-and-inventory:32, purchase:24, linen-and-amenities:21, housekeeping:16, housekeeping-setup:15
- **Engineering spares** [checkbox] = Engineering spares → general-ledger:9, general-ledger-setup:3, stores-and-inventory:3, purchase:2, purchase-setup:2, stores-setup:2
- **Printing & stationery** [checkbox] = Printing & stationery → purchase:3, stores-and-inventory:3, purchase-setup:2, stores-setup:2, linen-and-amenities-setup:1, minibar-setup:1
- **Services / contractors** [checkbox] = Services / contractors → purchase:2, purchase-setup:2
- **Capital** [checkbox] = Capital → purchase:37, mis-and-budgeting:13, general-ledger:9, front-desk:8, property-administration:7, reservation:4
- **Payment terms *** [select] {Advance / On delivery / 7 days / 15 days / 30 days / 45 days} → purchase:38, front-desk:2, front-desk-setup:2, reservation:2, purchase-setup:1
- **Bank name *** [text] → front-desk-setup:1
- **Account number *** [text] → hr-and-payroll:188, finance-setup:1, general-ledger:1
- **IFSC *** [text] → hr-and-payroll:188, receivables-payables-and-banking:11, front-desk-setup:2, finance-setup:1, front-desk:1
- **Cancelled cheque *** [file] → hr-and-payroll:1
- **Documents** [file] → hr-and-payroll:191, stores-and-inventory:52, user-and-access-management:48, engineering-and-maintenance:26, banquets-and-events:21, front-desk:19
- **Reason *** [textarea] → hr-and-payroll:192, engineering-and-maintenance:26, front-desk:26, lost-and-found:25, purchase:19, restaurant-pos:17

## prs-02-vendor-categories

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, cost-control-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Category *** [text] → engineering-and-maintenance:55, purchase:42, front-desk:11, lost-and-found:8, property-administration:8, restaurant-pos:6
- **Short code *** [text] → stores-setup:2
- **Used for** [text] → cost-control-setup:2, front-desk-setup:2, lost-and-found-setup:2, reservation:2, revenue-management:2, tax-setup:2
- **Category name – Flowers & decor** [text] = Flowers & decor → NOWHERE
- **Category name – Fresh produce** [text] = Fresh produce → NOWHERE
- **Category name – Meat & seafood** [text] = Meat & seafood → stores-setup:1
- **Category name – Dairy** [text] = Dairy → stores-setup:1
- **Category name – Dry groceries** [text] = Dry groceries → NOWHERE
- **Category name – Beverages** [text] = Beverages → NOWHERE
- **Category name – Liquor** [text] = Liquor → stores-setup:1
- **Category name – Housekeeping supplies** [text] = Housekeeping supplies → NOWHERE
- **Category name – Guest amenities** [text] = Guest amenities → stores-setup:1
- **Category name – Linen** [text] = Linen → stores-setup:1
- **Category name – Engineering spares** [text] = Engineering spares → NOWHERE
- **Category name – Printing & stationery** [text] = Printing & stationery → stores-setup:1
- **Category name – Services / contractors** [text] = Services / contractors → NOWHERE
- **Category name – Capital** [text] = Capital → NOWHERE

## prs-03-approval-matrix

Table columns: From (₹); To (₹); Department; Category; Level 1; Level 2; Level 3; Approver on leave; Delegate; From; To; Reason

- **Purchase requisition** [radio] = Purchase requisition (PR) → purchase:19, user-and-access-management:13, stores-and-inventory:4, property-administration:2, dashboards-and-approvals:1, dashboards-and-approvals-setup:1
- **Purchase order** [radio] = Purchase order (PO) → purchase:41, user-and-access-management:15, stores-and-inventory:14, receivables-payables-and-banking:13, property-administration:4, owner-app-and-multi-property:2
- **Rate contract** [radio] = Rate contract → purchase:19, receivables-payables-and-banking:11, user-and-access-management:4, analytics-and-reports:1, analytics-and-reports-setup:1, cost-control-setup:1
- **Vendor** [radio] = Vendor → user-and-access-management:227, purchase:53, stores-and-inventory:44, receivables-payables-and-banking:14, engineering-and-maintenance:13, laundry:9
- **From value (₹) – rule 1** [number] = 0 → NOWHERE
- **To value (₹) – rule 1** [number] = 25000 → NOWHERE
- **Department – rule 1** [select] {All departments / Front Office / Housekeeping / Kitchen / F&B Service / Engineering / Banquets / Laundry / Admin & HR / Accounts} → NOWHERE
- **Category – rule 1** [select] {All categories / Fresh produce / Meat & seafood / Dairy / Dry groceries / Beverages / Liquor / Housekeeping supplies / Guest amenities / Linen} → NOWHERE
- **Level 1 – rule 1** [select] {HOD of the department / Purchase Manager / Financial Controller / General Manager / F&B Manager / Executive Chef / Chief Engineer} → NOWHERE
- **Level 2 – rule 1** [select] {— / HOD of the department / Purchase Manager / Financial Controller / General Manager / F&B Manager / Executive Chef / Chief Engineer} → NOWHERE
- **Level 3 – rule 1** [select] {— / HOD of the department / Purchase Manager / Financial Controller / General Manager / F&B Manager / Executive Chef / Chief Engineer} → NOWHERE
- **From value (₹) – rule 2** [number] = 25001 → NOWHERE
- **To value (₹) – rule 2** [number] = 100000 → NOWHERE
- **Department – rule 2** [select] {All departments / Front Office / Housekeeping / Kitchen / F&B Service / Engineering / Banquets / Laundry / Admin & HR / Accounts} → NOWHERE
- **Category – rule 2** [select] {All categories / Fresh produce / Meat & seafood / Dairy / Dry groceries / Beverages / Liquor / Housekeeping supplies / Guest amenities / Linen} → NOWHERE
- **Level 1 – rule 2** [select] {HOD of the department / Purchase Manager / Financial Controller / General Manager / F&B Manager / Executive Chef / Chief Engineer} → NOWHERE
- **Level 2 – rule 2** [select] {— / HOD of the department / Purchase Manager / Financial Controller / General Manager / F&B Manager / Executive Chef / Chief Engineer} → NOWHERE
- **Level 3 – rule 2** [select] {— / HOD of the department / Purchase Manager / Financial Controller / General Manager / F&B Manager / Executive Chef / Chief Engineer} → NOWHERE
- **From value (₹) – rule 3** [number] = 100001 → NOWHERE
- **To value (₹) – rule 3** [number] → NOWHERE
- **Department – rule 3** [select] {All departments / Front Office / Housekeeping / Kitchen / F&B Service / Engineering / Banquets / Laundry / Admin & HR / Accounts} → NOWHERE
- **Category – rule 3** [select] {All categories / Fresh produce / Meat & seafood / Dairy / Dry groceries / Beverages / Liquor / Housekeeping supplies / Guest amenities / Linen} → NOWHERE
- **Level 1 – rule 3** [select] {HOD of the department / Purchase Manager / Financial Controller / General Manager / F&B Manager / Executive Chef / Chief Engineer} → NOWHERE
- **Level 2 – rule 3** [select] {— / HOD of the department / Purchase Manager / Financial Controller / General Manager / F&B Manager / Executive Chef / Chief Engineer} → NOWHERE
- **Level 3 – rule 3** [select] {— / HOD of the department / Purchase Manager / Financial Controller / General Manager / F&B Manager / Executive Chef / Chief Engineer} → NOWHERE
- **From value (₹) – rule 4** [number] = 0 → NOWHERE
- **To value (₹) – rule 4** [number] → NOWHERE
- **Department – rule 4** [select] {All departments / Front Office / Housekeeping / Kitchen / F&B Service / Engineering / Banquets / Laundry / Admin & HR / Accounts} → NOWHERE
- **Category – rule 4** [select] {All categories / Fresh produce / Meat & seafood / Dairy / Dry groceries / Beverages / Liquor / Housekeeping supplies / Guest amenities / Linen} → NOWHERE
- **Level 1 – rule 4** [select] {HOD of the department / Purchase Manager / Financial Controller / General Manager / F&B Manager / Executive Chef / Chief Engineer} → NOWHERE
- **Level 2 – rule 4** [select] {— / HOD of the department / Purchase Manager / Financial Controller / General Manager / F&B Manager / Executive Chef / Chief Engineer} → NOWHERE
- **Level 3 – rule 4** [select] {— / HOD of the department / Purchase Manager / Financial Controller / General Manager / F&B Manager / Executive Chef / Chief Engineer} → NOWHERE
- **From value (₹) – rule 5** [number] = 0 → NOWHERE
- **To value (₹) – rule 5** [number] → NOWHERE
- **Department – rule 5** [select] {All departments / Front Office / Housekeeping / Kitchen / F&B Service / Engineering / Banquets / Laundry / Admin & HR / Accounts} → NOWHERE
- **Category – rule 5** [select] {All categories / Fresh produce / Meat & seafood / Dairy / Dry groceries / Beverages / Liquor / Housekeeping supplies / Guest amenities / Linen} → NOWHERE
- **Level 1 – rule 5** [select] {HOD of the department / Purchase Manager / Financial Controller / General Manager / F&B Manager / Executive Chef / Chief Engineer} → NOWHERE
- **Level 2 – rule 5** [select] {— / HOD of the department / Purchase Manager / Financial Controller / General Manager / F&B Manager / Executive Chef / Chief Engineer} → NOWHERE
- **Level 3 – rule 5** [select] {— / HOD of the department / Purchase Manager / Financial Controller / General Manager / F&B Manager / Executive Chef / Chief Engineer} → NOWHERE
- **Time limit per level (hours) *** [number] = 24 → NOWHERE
- **Approver on leave – row 1** [select] {Purchase Manager / Financial Controller / General Manager / F&B Manager / Executive Chef / Chief Engineer} → NOWHERE
- **Delegate – row 1** [text] = George Mathew (Accounts) → NOWHERE
- **From – row 1** [date] = 2026-11-02 → NOWHERE
- **To – row 1** [date] = 2026-11-06 → NOWHERE
- **Approver on leave – row 2** [select] {Purchase Manager / Financial Controller / General Manager / F&B Manager / Executive Chef / Chief Engineer} → NOWHERE
- **Delegate – row 2** [text] = Biju Mathew (Sous chef) → NOWHERE
- **From – row 2** [date] = 2026-11-10 → NOWHERE
- **To – row 2** [date] = 2026-11-12 → NOWHERE
- **Document** [select] {Purchase requisition (PR) / Purchase order (PO) / Rate contract / Vendor} → hr-and-payroll:193, stores-and-inventory:90, general-ledger:88, user-and-access-management:48, front-desk-setup:30, purchase:30
- **Value (₹)** [number] = 145000 → user-and-access-management:221, hr-and-payroll:219, general-ledger:140, stores-and-inventory:78, purchase:61, receivables-payables-and-banking:42
- **Department** [select] {All departments / Front Office / Housekeeping / Kitchen / F&B Service / Engineering / Banquets / Laundry / Admin & HR / Accounts} → user-and-access-management:215, hr-and-payroll:204, general-ledger:120, stores-and-inventory:44, mis-and-budgeting:29, purchase:26
- **Category** [select] {All categories / Fresh produce / Meat & seafood / Dairy / Dry groceries / Beverages / Liquor / Housekeeping supplies / Guest amenities / Linen} → engineering-and-maintenance:55, purchase:42, front-desk:11, lost-and-found:8, property-administration:8, restaurant-pos:6

## prs-04-purchase-rules

Table columns: From; Up to (₹); Quotes; What the buyer must do

- **Up to value (₹) – band 1** [number] = 10000 → NOWHERE
- **Minimum quotations – band 1** [number] = 1 → NOWHERE
- **Up to value (₹) – band 2** [number] = 50000 → NOWHERE
- **Minimum quotations – band 2** [number] = 2 → NOWHERE
- **Up to value (₹) – band 3** [number] → NOWHERE
- **Minimum quotations – band 3** [number] = 3 → NOWHERE
- **Price tolerance (%) *** [number] = 5 → NOWHERE
- **GRN over-receipt tolerance (%) *** [number] = 0 → NOWHERE
- **Off** [radio] = Off → hr-and-payroll:203, user-and-access-management:198, purchase:60, front-desk:41, general-ledger:29, front-desk-setup:28
- **Warn** [radio] = Warn → user-and-access-management:183, front-desk:25, front-desk-setup:7, purchase:6, dashboards-and-approvals:4, minibar-setup:4
- **Block** [radio] = Block → front-desk:20, front-desk-setup:12, banquets-and-events:8, reservation:8, user-and-access-management:7, engineering-and-maintenance:6
- **Purchase Manager** [checkbox] = Purchase Manager → purchase:44, user-and-access-management:3, dashboards-and-approvals-setup:2, hr-and-payroll:2, purchase-setup:1
- **Financial Controller** [checkbox] = Financial Controller → purchase:43, receivables-payables-and-banking:37, general-ledger:28, integrations:20, mis-and-budgeting:12, finance-setup:6
- **General Manager** [checkbox] = General Manager → hr-and-payroll:190, user-and-access-management:40, dashboards-and-approvals:12, front-desk:10, front-desk-setup:7, housekeeping-setup:6
- **Executive Chef** [checkbox] = Executive Chef → cost-control:26, hr-and-payroll:3, cost-control-setup:2, engineering-and-maintenance:2, user-and-access-management:2, analytics-and-reports:1
- **Chief Engineer** [checkbox] = Chief Engineer → user-and-access-management:217, integrations:20, engineering-and-maintenance:16, engineering-setup:4, hr-and-payroll:3, analytics-and-reports-setup:1

## prs-05-terms-templates-and-numbering

Table columns: Payment term; Days; Used by; Note; Document; Format; Next number; Resets

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, cost-control-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Payment term *** [text] → purchase:38, front-desk:2, front-desk-setup:2, reservation:2, purchase-setup:1
- **Days *** [number] → hr-and-payroll:209, purchase:58, receivables-payables-and-banking:33, lost-and-found:28, integrations:23, engineering-and-maintenance:20
- **Payment term 1** [text] = Advance → NOWHERE
- **Payment term 2** [text] = On delivery → NOWHERE
- **Payment term 3** [text] = 7 days → NOWHERE
- **Payment term 4** [text] = 15 days → NOWHERE
- **Payment term 5** [text] = 30 days → NOWHERE
- **Payment term 6** [text] = 45 days → NOWHERE
- **Delivery *** [textarea] = Deliver to the receiving bay ( → purchase:45, stores-and-inventory:25, laundry:9, reservation:5, restaurant-pos:5, laundry-setup:4
- **Quality *** [textarea] = Goods must match the specifica → stores-and-inventory:23, laundry:5, restaurant-pos:5, hr-and-payroll:2, minibar:2, user-and-access-management:2
- **Rejection *** [textarea] = Goods that are short, damaged, → stores-and-inventory:3, purchase:2, cost-control:1
- **Invoice requirements *** [textarea] = Tax invoice in the name of The → NOWHERE
- **MSME clause *** [textarea] = Vendors registered under MSMED → NOWHERE
- **Email subject *** [text] = RFQ {{rfq_no}} – The Aviv Koch → finance-setup:1
- **Body *** [textarea] = Dear {{vendor_name}}, Please q → user-and-access-management:213, purchase:16, housekeeping-setup:5, linen-and-amenities:4, reservation:3, stores-setup:3
- **Title on the PO *** [text] = Purchase Order {{po_no}} → NOWHERE
- **Format – Purchase requisition** [text] = PR-YYYY-nnnnn → NOWHERE
- **Format – Request for quotation** [text] = RFQ-YYYY-nnnnn → NOWHERE
- **Format – Purchase order** [text] = PO-YYYY-nnnnn → NOWHERE
- **Format – Rate contract** [text] = RC-YYYY-nnn → NOWHERE
- **Format – Vendor** [text] = V-nnnn → NOWHERE