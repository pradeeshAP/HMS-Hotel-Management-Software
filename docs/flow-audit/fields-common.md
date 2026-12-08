# Setup fields of `common` and how far each label travels


## cm-01-login

- **Email *** [email] → hr-and-payroll:187, user-and-access-management:183, purchase:39, integrations:29, lost-and-found:29, front-desk:24
- **Password *** [password] → user-and-access-management:189, front-desk:4, analytics-and-reports:2, common:2, property-administration:2, front-desk-setup:1
- **Remember this device for 30 days** [checkbox] → NOWHERE
- **One-time code** [text] → property-administration:1, setup:1
- **Do not ask again on this device for 30 days** [checkbox] → NOWHERE
- **6-digit code** [text] → NOWHERE
- **New password** [password] → common:1

## cm-02-search


## cm-03-address-book

Table columns: Name Name; Type Type; Company Company; Phone Phone; Email Email; Ext. Ext.

- **Sort by Name, lowest or A first** [radio] → setup:3, reservation:2, front-desk:1, front-desk-setup:1, user-and-access-management:1
- **Sort by Name, highest or Z first** [radio] → setup:3, reservation:2, front-desk:1, front-desk-setup:1, user-and-access-management:1
- **Sort by Type, lowest or A first** [radio] → front-desk:6, setup:6, front-desk-setup:5, reservation:5, housekeeping:4, general-ledger:2
- **Sort by Type, highest or Z first** [radio] → front-desk:6, setup:6, front-desk-setup:5, reservation:5, housekeeping:4, general-ledger:2
- **Sort by Company, lowest or A first** [radio] → NOWHERE
- **Sort by Company, highest or Z first** [radio] → NOWHERE
- **Sort by Phone, lowest or A first** [radio] → NOWHERE
- **Sort by Phone, highest or Z first** [radio] → NOWHERE
- **Sort by Email, lowest or A first** [radio] → setup:1
- **Sort by Email, highest or Z first** [radio] → setup:1
- **Sort by Ext., lowest or A first** [radio] → NOWHERE
- **Sort by Ext., highest or Z first** [radio] → NOWHERE
- **Rows per page 10 15 20 25 30** [select] {10 / 15 / 20 / 25 / 30} → front-desk:61, front-desk-setup:18, setup:18, reservation:11, housekeeping-setup:9
- **1** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:141, front-desk:102, stores-and-inventory:93, engineering-and-maintenance:73
- **2** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:141, front-desk:102, stores-and-inventory:93, engineering-and-maintenance:73
- **3** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:115, front-desk:102, stores-and-inventory:86, engineering-and-maintenance:73
- **4** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:125, front-desk:102, stores-and-inventory:90, engineering-and-maintenance:73
- **5** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:106, front-desk:102, stores-and-inventory:86, engineering-and-maintenance:72
- **6** [radio] → hr-and-payroll:221, general-ledger:141, user-and-access-management:106, front-desk:101, stores-and-inventory:93, engineering-and-maintenance:70
- **7** [radio] → hr-and-payroll:221, general-ledger:108, user-and-access-management:107, front-desk:102, stores-and-inventory:83, engineering-and-maintenance:70
- **8** [radio] → user-and-access-management:229, hr-and-payroll:221, general-ledger:112, front-desk:102, stores-and-inventory:91, engineering-and-maintenance:72
- **9** [radio] → user-and-access-management:229, hr-and-payroll:221, front-desk:102, general-ledger:93, stores-and-inventory:93, engineering-and-maintenance:73

## cm-04-help-support

- **Front Desk** [radio] → user-and-access-management:222, front-desk:102, front-desk-setup:36, lost-and-found:33, receivables-payables-and-banking:19, housekeeping:17
- **Reservations** [radio] → user-and-access-management:217, reservation:26, front-desk:25, dashboards-and-approvals:8, front-desk-setup:6, analytics-and-reports:5
- **Setup** [radio] → hr-and-payroll:190, user-and-access-management:65, engineering-and-maintenance:37, front-desk-setup:36, housekeeping-setup:26, setup:26
- **Reports** [radio] → user-and-access-management:50, front-desk:21, analytics-and-reports:19, property-administration:16, housekeeping:14, hr-and-payroll:13
- **Common** [radio] → property-administration:11, tax-and-compliance:3, front-desk:2, dashboards-and-approvals-setup:1, front-desk-setup:1, mis-and-budgeting-setup:1
- **Subject *** [text] → front-desk-setup:3, front-desk:2, setup:2, dashboards-and-approvals:1, finance-setup:1, purchase-setup:1
- **Module *** [select] {Front Desk / Reservations / Setup / Reports / Common} → user-and-access-management:218, dashboards-and-approvals:16, property-administration:16, system-and-audit:8, front-desk:7, minibar-setup:5
- **Screen code *** [text] = CM-04 → system-and-audit:1
- **Screenshot** [file] → NOWHERE
- **Priority *** [select] {Low / Normal / High / Urgent} → engineering-and-maintenance:30, purchase:17, front-desk:8, user-and-access-management:8, housekeeping:6, setup:5
- **Reason *** [text] → hr-and-payroll:192, engineering-and-maintenance:26, front-desk:26, lost-and-found:25, purchase:19, restaurant-pos:17
- **Month** [select] {Jan / Feb / Mar / Apr / May / Jun / Jul / Aug / Sep / Oct} → hr-and-payroll:207, front-desk:39, mis-and-budgeting:32, purchase:26, receivables-payables-and-banking:17, user-and-access-management:16
- **Year** [select] {2024 / 2025 / 2026 / 2027 / 2028 / 2029 / 2030} → hr-and-payroll:202, front-desk:40, mis-and-budgeting:31, reservation:15, engineering-and-maintenance:14, setup:14
- **1** [radio] = 01 → user-and-access-management:229, hr-and-payroll:221, general-ledger:141, front-desk:102, stores-and-inventory:93, engineering-and-maintenance:73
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
- **17** [radio] = 17 → front-desk:83, hr-and-payroll:73, general-ledger:68, user-and-access-management:61, housekeeping:39, front-desk-setup:31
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
- **Time** [time] = 11:00 → hr-and-payroll:221, user-and-access-management:197, general-ledger:140, stores-and-inventory:59, front-desk:43, receivables-payables-and-banking:42
- **Contact *** [text] = +91 9847011003 → hr-and-payroll:187, user-and-access-management:118, lost-and-found:31, front-desk:14, banquets-and-events:10, property-administration:7
- **Permission** [checkbox] → user-and-access-management:221, stores-and-inventory:6, analytics-and-reports:5, restaurant-pos:5, housekeeping:4, laundry:4

## cm-05-my-profile

- **Photo** [file] → hr-and-payroll:188, lost-and-found:28, cost-control:21, purchase:16, engineering-and-maintenance:14, front-desk:9
- **Mobile *** [tel] = +91 9847011003 → hr-and-payroll:190, user-and-access-management:190, front-desk:19, reservation:17, lost-and-found:6, setup:6
- **Email *** [email] = anita.mohan@avivkochi.example → hr-and-payroll:187, user-and-access-management:183, purchase:39, integrations:29, lost-and-found:29, front-desk:24
- **Signature for documents** [file] → NOWHERE
- **Language** [select] {English / Malayalam / Hindi} → user-and-access-management:181, property-administration:13, housekeeping-setup:4, housekeeping:3, setup:2, front-desk:1
- **Light** [radio] = Light → purchase:22, front-desk:11, housekeeping-setup:10, housekeeping:9, engineering-and-maintenance:8, reservation:8
- **Dark** [radio] = Dark → stores-and-inventory:3, stores-setup:3, common:1, minibar-setup:1
- **Comfortable** [radio] = Comfortable → NOWHERE
- **Compact** [radio] = Compact → restaurant-pos-setup:1
- **Approvals** [checkbox] = Approvals → user-and-access-management:74, stores-and-inventory:50, engineering-and-maintenance:23, general-ledger:23, dashboards-and-approvals:22, reservation:11
- **Requests and complaints** [checkbox] = Requests and complaints → dashboards-and-approvals:2, front-desk:2, dashboards-and-approvals-setup:1
- **Form III** [checkbox] = Form III → front-desk:25, user-and-access-management:10, front-desk-setup:8, analytics-and-reports:1, analytics-and-reports-setup:1, common:1
- **Wake-up calls** [checkbox] = Wake-up calls → front-desk:2, front-desk-setup:2
- **Old password *** [password] → NOWHERE
- **New password *** [password] → common:1
- **Confirm new password *** [password] → NOWHERE

## cm-06-home-launcher


## cm-07-home-launcher-setup

- **Default Backwaters at Blue Hour, the standard Aviv scene with the hote** [radio] = default → NOWHERE
- **Customise Pick another design, or upload a wallpaper of your own hotel** [radio] = custom → NOWHERE
- **Choose a design** [radio] = design → NOWHERE
- **Upload wallpaper** [radio] = wallpaper → NOWHERE
- **The Grand Lobby Art-deco lobby with a swaying chandelier and a bell ca** [radio] = lobby → NOWHERE
- **Infinity Pool at Sunset Evening on the terrace, with the sun on the wa** [radio] = pool → NOWHERE
- **Architect's Blueprint The hotel draws itself in fine lines, then its w** [radio] = blueprint → NOWHERE
- **Tropical Papercut Layered paper hotel among moving waves and Kerala gr** [radio] = papercut → NOWHERE
- **Hotel Cutaway A slice through the house, with a moving lift, busy room** [radio] = cutaway → NOWHERE
- **Drop your hotel picture here, or click to choose JPG, PNG or WebP up t** [file] → NOWHERE
- **Fill the screen** [radio] = fill → NOWHERE
- **Show whole picture** [radio] = whole → NOWHERE
- **Centre** [radio] = center → stores-and-inventory:18, purchase:16, lost-and-found:9, front-desk-setup:6, engineering-and-maintenance:5, engineering-setup:5
- **Top** [radio] = top → engineering-and-maintenance:24, front-desk:10, setup:7, housekeeping:5, reservation:5, cost-control:4
- **Bottom** [radio] = bottom → purchase:34, engineering-and-maintenance:2, housekeeping:1
- **None** [radio] = none → hr-and-payroll:189, user-and-access-management:21, front-desk:20, reservation:8, housekeeping-setup:7, front-desk-setup:5
- **Soft** [radio] = soft → stores-and-inventory:14, minibar:13, minibar-setup:7, lost-and-found:6, engineering-and-maintenance:5, general-ledger:5
- **Strong** [radio] = strong → mis-and-budgeting:2, lost-and-found:1, reservation:1, setup:1, user-and-access-management:1

## coming-next
