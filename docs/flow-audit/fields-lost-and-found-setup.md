# Setup fields of `lost-and-found-setup` and how far each label travels


## lfs-01-lost-and-found-setup-home

- **Show: All areas** [radio] → engineering-setup:1, front-desk-setup:1, housekeeping-setup:1, laundry-setup:1, linen-and-amenities-setup:1, minibar-setup:1
- **Show: Warning** [radio] → NOWHERE
- **Show: Missing** [radio] → NOWHERE
- **Show: Complete** [radio] → NOWHERE

## lfs-02-categories-and-retention

Table columns: Category; Value class; Retention; Default storage; Default disposal; Witness; Status; Edit; Valuable · 7 categories

- **Show all details** [checkbox] → user-and-access-management:34, stores-and-inventory:28, mis-and-budgeting:23, purchase:23, receivables-payables-and-banking:15, front-desk:13
- **Category *** [text] → engineering-and-maintenance:55, purchase:42, front-desk:11, lost-and-found:8, property-administration:8, restaurant-pos:6
- **Value class *** [select] {Choose a value class / Valuable / General / Perishable} → lost-and-found:26, lost-and-found-setup:1
- **Retention *** [number] = 90 → lost-and-found:30, system-and-audit:5, front-desk:3, front-desk-setup:3, lost-and-found-setup:3, user-and-access-management:3
- **Retention unit** [select] {hours / days} → system-and-audit:1
- **Default storage *** [select] {Choose a location / Valuables safe / Store room bins by month / Perishables shelf / Front desk hold (48 h)} → front-desk-setup:1
- **Default disposal *** [select] {Choose a method / Donate / Destroy / Hand to police / Give to finder / Return to hotel stock / Donate – not allowed (BR-02)} → NOWHERE
- **Witness required** [checkbox] → NOWHERE

## lfs-03-storage-locations

Table columns: Location; Type; Access roles; Two-person access; Status; Edit; Store room bins by month · 12

- **Location *** [text] → engineering-and-maintenance:54, lost-and-found:22, housekeeping-setup:10, user-and-access-management:10, housekeeping:9, front-desk:7
- **Type *** [select] {Choose a type / Bin / Safe / Shelf / Desk hold} → hr-and-payroll:194, user-and-access-management:192, front-desk:51, general-ledger:43, purchase:36, front-desk-setup:26
- **Executive Housekeeper** [checkbox] = Executive Housekeeper → user-and-access-management:218, lost-and-found:29, housekeeping-setup:9, housekeeping:5, laundry:5, dashboards-and-approvals:4
- **Housekeeping desk** [checkbox] = Housekeeping desk → lost-and-found:28, lost-and-found-setup:2
- **Security** [checkbox] = Security → hr-and-payroll:198, user-and-access-management:183, engineering-and-maintenance:10, housekeeping:8, front-desk:7, lost-and-found:6
- **Front Office Manager** [checkbox] = Front Office Manager → front-desk:21, front-desk-setup:15, dashboards-and-approvals:14, reservation:9, setup:8, hr-and-payroll:4
- **Front desk** [checkbox] = Front desk → user-and-access-management:222, front-desk:102, front-desk-setup:36, lost-and-found:33, receivables-payables-and-banking:19, housekeeping:17
- **GM** [checkbox] = GM → user-and-access-management:224, hr-and-payroll:190, front-desk-setup:31, purchase:28, engineering-and-maintenance:25, lost-and-found:22
- **Two-person access** [checkbox] → lost-and-found:1

## lfs-04-disposal-methods-and-recipients

Table columns: Method; Allowed categories; Recipient; Approval

- **Show the form** [checkbox] → hr-and-payroll-setup:7, engineering-setup:6, cost-control-setup:5, general-ledger-setup:5, mis-and-budgeting-setup:5, owner-app-and-multi-property-setup:5
- **Method *** [text] → user-and-access-management:184, lost-and-found:30, cost-control:21, mis-and-budgeting:10, restaurant-pos:5, housekeeping-setup:3
- **Approval *** [select] {Executive Housekeeper / GM} → user-and-access-management:224, hr-and-payroll:196, stores-and-inventory:54, purchase:46, front-desk-setup:32, general-ledger:29
- **Electronics** [checkbox] = Electronics → lost-and-found:8, lost-and-found-setup:2, banquets-and-events:1, front-desk-setup:1
- **Mobile phone** [checkbox] = Mobile phone → lost-and-found:6, lost-and-found-setup:2
- **Jewellery** [checkbox] = Jewellery → lost-and-found:7, lost-and-found-setup:2, front-desk:1, front-desk-setup:1
- **Watch** [checkbox] = Watch → lost-and-found:12, lost-and-found-setup:2, mis-and-budgeting:2, housekeeping:1, purchase:1, reservation:1
- **Cash** [checkbox] = Cash → user-and-access-management:222, general-ledger:50, front-desk:39, front-desk-setup:17, mis-and-budgeting:14, stores-and-inventory:13
- **Cards / documents** [checkbox] = Cards / documents → lost-and-found:2, lost-and-found-setup:2
- **Passport / ID** [checkbox] = Passport / ID → lost-and-found:10, lost-and-found-setup:3
- **Clothing** [checkbox] = Clothing → lost-and-found:15, lost-and-found-setup:2
- **Bag / luggage** [checkbox] = Bag / luggage → lost-and-found:3, lost-and-found-setup:2
- **Spectacles** [checkbox] = Spectacles → lost-and-found:11, front-desk:4, lost-and-found-setup:2
- **Medicines** [checkbox] = Medicines → lost-and-found:9, lost-and-found-setup:3, common:1, front-desk:1, front-desk-setup:1, minibar:1
- **Toys** [checkbox] = Toys → lost-and-found:10, lost-and-found-setup:2
- **Perishable** [checkbox] = Perishable → lost-and-found:28, front-desk:5, lost-and-found-setup:4, purchase:3, front-desk-setup:1, purchase-setup:1
- **Other** [checkbox] = Other → hr-and-payroll:199, purchase:37, lost-and-found:26, mis-and-budgeting:24, front-desk:23, housekeeping-setup:17
- **Recipient** [text] → integrations:22, front-desk:9, analytics-and-reports:3, engineering-setup:3, front-desk-setup:3, housekeeping-setup:3

## lfs-05-verification-and-courier

Table columns: Courier partner; Tracking URL; Status

- **Description match** [radio] = desc → lost-and-found:27, front-desk:1, lost-and-found-setup:1
- **ID** [radio] = id → user-and-access-management:227, hr-and-payroll:214, front-desk:97, lost-and-found:39, purchase:38, engineering-and-maintenance:35
- **Both** [radio] = both → integrations:22, lost-and-found:9, housekeeping:5, front-desk:4, front-desk-setup:4, setup:3
- **Both – description and photo ID** [radio] = both → NOWHERE
- **Third-party release** [checkbox] → NOWHERE
- **Front desk hold (hours) *** [number] = 48 → lost-and-found:30, lost-and-found-setup:3, housekeeping:1
- **Courier partner 1** [text] = Blue Dart → NOWHERE
- **Tracking URL of Blue Dart** [url] = https://www.bluedart.com/track → NOWHERE
- **Courier partner 2** [text] = DTDC → NOWHERE
- **Tracking URL of DTDC** [url] = https://www.dtdc.in/tracking.a → NOWHERE
- **Courier partner 3** [text] = India Post Speed Post → NOWHERE
- **Tracking URL of India Post Speed Post** [url] = https://www.indiapost.gov.in/ → NOWHERE
- **Courier partner 4** [text] = DHL Express (international) → NOWHERE
- **Tracking URL of DHL Express (international)** [url] = https://www.dhl.com/in-en/home → NOWHERE
- **New courier partner** [text] → NOWHERE
- **Tracking URL of the new partner** [url] → NOWHERE
- **Guest pays (payment link)** [radio] = guest → front-desk:8, reservation:3, lost-and-found-setup:2, front-desk-setup:1
- **Hotel pays** [radio] = hotel → front-desk:1, mis-and-budgeting-setup:1, tax-setup:1
- **Case by case** [radio] = case → NOWHERE
- **Handling fee** [number] = 0.00 → lost-and-found-setup:1

## lfs-06-templates-and-numbering

- **Item found** [radio] → lost-and-found:28, front-desk-setup:1
- **Ready to collect** [radio] → lost-and-found:30
- **Courier options & payment link** [radio] → lost-and-found:3
- **Shipped (tracking)** [radio] → lost-and-found:10, front-desk:4, analytics-and-reports:1, analytics-and-reports-setup:1, front-desk-setup:1
- **Not found** [radio] → lost-and-found:3
- **Item found – email *** [textarea] = Dear {guest}, our team found { → NOWHERE
- **Item found – WhatsApp *** [textarea] = Hello {guest}, The Aviv Kochi  → NOWHERE
- **Item found – SMS *** [textarea] = Aviv Kochi: we found {item} af → NOWHERE
- **Ready to collect – email *** [textarea] = Dear {guest}, {item} is ready  → NOWHERE
- **Ready to collect – WhatsApp *** [textarea] = Hello {guest}, {item} is ready → NOWHERE
- **Ready to collect – SMS *** [textarea] = Aviv Kochi: {item} ready at th → NOWHERE
- **Courier options & payment link – email *** [textarea] = Dear {guest}, we can send {ite → NOWHERE
- **Courier options & payment link – WhatsApp *** [textarea] = Hello {guest}, to courier {ite → NOWHERE
- **Courier options & payment link – SMS *** [textarea] = Aviv Kochi: pay {link} to cour → NOWHERE
- **Shipped (tracking) – email *** [textarea] = Dear {guest}, {item} was shipp → NOWHERE
- **Shipped (tracking) – WhatsApp *** [textarea] = Hello {guest}, {item} left the → NOWHERE
- **Shipped (tracking) – SMS *** [textarea] = Aviv Kochi: {item} shipped {da → NOWHERE
- **Not found – email *** [textarea] = Dear {guest}, we searched for  → NOWHERE
- **Not found – WhatsApp *** [textarea] = Hello {guest}, we have not fou → NOWHERE
- **Not found – SMS *** [textarea] = Aviv Kochi: {item} not found y → NOWHERE
- **Item number format *** [text] = LF-YYYY-nnnn → NOWHERE
- **Lost report number format *** [text] = LR-YYYY-nnnn → NOWHERE
- **Standard label – 50 × 25 mm, QR code, number, category, date found, bi** [radio] = std → NOWHERE
- **Large label – 100 × 50 mm, adds description and finder** [radio] = large → NOWHERE
- **Bag tag – tie-on card for luggage and bulky items** [radio] = bag → NOWHERE

## lfs-o01-retention-policy-sheet

Table columns: Category; Value class; Kept for; Stored in; Then; Witness; Method; Allowed categories; Recipient; Approval
