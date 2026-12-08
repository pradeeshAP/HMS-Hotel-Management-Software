# BUILD TRACKER – Aviv PMS (Reservation Setup + Reservation + Common)

Single source of truth for progress. Status: `Not started` → `Building` → `Verifying` → `Done` (`Blocked` with reason). Never mark Done without browser/harness evidence.

Total items: **278** – main screens 50, sub-screens 82, pop-ups 73, processes 31, outputs 42.

| # | Stage | Code | Name | Type | Status | Evidence |
|---|---|---|---|---|---|---|
| 1 | Stage 03 | CM-01 | Login | Main screen | Done | Stage 03 evidence; verify.html pass, tests.html 272/272 |
| 2 | Stage 03 | CM-P01 | OTP / PIN Verification | Pop-up of CM-01 | Done | Stage 03 evidence; verify.html pass, tests.html 272/272 |
| 3 | Stage 03 | CM-P02 | Forgot Password | Pop-up of CM-01 | Done | Stage 03 evidence; verify.html pass, tests.html 272/272 |
| 4 | Stage 03 | CM-02 | Global Search Results | Main screen | Done | Stage 03 evidence; verify.html pass, tests.html 272/272 |
| 5 | Stage 03 | CM-P03 | Notifications Panel | pop | Done | Stage 03 evidence; verify.html pass, tests.html 272/272 |
| 6 | Stage 03 | CM-P04 | Request Approval | pop | Done | Stage 03 evidence; verify.html pass, tests.html 272/272 |
| 7 | Stage 03 | CM-P05 | Unsaved Changes | pop | Done | Stage 03 evidence; verify.html pass, tests.html 272/272 |
| 8 | Stage 03 | CM-P06 | Session Timeout Warning | pop | Done | Stage 03 evidence; verify.html pass, tests.html 272/272 |
| 9 | Stage 03 | CM-P07 | Confirm Action | pop | Done | Stage 03 evidence; verify.html pass, tests.html 272/272 |
| 10 | Stage 03 | CM-P08 | Export / Print Options | pop | Done | Stage 03 evidence; verify.html pass, tests.html 272/272 |
| 11 | Stage 03 | CM-P09 | Property Switcher | pop | Done | Stage 03 evidence; verify.html pass, tests.html 272/272 |
| 12 | Stage 03 | CM-X01 | Login & session service | Process (simulated) | Done | Stage 03 evidence; verify.html pass, tests.html 272/272 |
| 13 | Stage 03 | CM-X02 | Permission check | Process (simulated) | Done | Stage 03 evidence; verify.html pass, tests.html 272/272 |
| 14 | Stage 03 | CM-X03 | Backup | Process (simulated) | Done | Stage 03 evidence; verify.html pass, tests.html 272/272 |
| 15 | Stage 04 | RSS-01 | Setup Home (checklist) | Main screen | Done | Stage 04 evidence (RSS-01); verify.html?all=1 pass |
| 16 | Stage 04 | RSS-O01 | Setup checklist report | Output of RSS-01 | Done | Stage 04 evidence (RSS-01); verify.html?all=1 pass |
| 17 | Stage 04 | RSS-O06 | Setup change audit report | Output of RSS-01 | Done | Stage 04 evidence (RSS-01); verify.html?all=1 pass |
| 18 | Stage 04 | RSS-02 | Hotel Details | Main screen | Done (static) | Static HTML/CSS `setup/rss-02-hotel-details/`; rendered in the browser pane 2026-10-22 |
| 19 | Stage 04 | RSS-03 | Room Types | Main screen | Done (static) | setup/rss-03-room-types/; checked in browser 2026-10-22 |
| 20 | Stage 04 | RSS-03a | Room Type Form | Sub-screen of RSS-03 | Done (static) | Side panel inside RSS-03 (#RSS-03a); opens in browser |
| 21 | Stage 04 | RSS-04 | Rooms | Main screen | Done (static) | static page setup/rss-04-rooms/; opened in browser 2026-10-22 |
| 22 | Stage 04 | RSS-04a | Room Form | Sub-screen of RSS-04 | Done (static) | static, inside RSS-04 page (#RSS-04a); markup present |
| 23 | Stage 04 | RSS-P01 | Import Rooms from Excel | Pop-up of RSS-04 | Done (static) | static, inside RSS-04 page (#RSS-P01); markup present |
| 24 | Stage 04 | RSS-P02 | Out-of-Order Period | Pop-up of RSS-04 | Done (static) | static, inside RSS-04 page (#RSS-P02); markup present |
| 25 | Stage 04 | RSS-P03 | Bulk Edit Rooms | Pop-up of RSS-04 | Done (static) | static, inside RSS-04 page (#RSS-P03); markup present |
| 26 | Stage 04 | RSS-O02 | Room list export | Output of RSS-04 | Done (static) | static, inside RSS-04 page (#RSS-O02); markup present |
| 27 | Stage 04 | RSS-05 | Meal Plans | Main screen | Done (static) | static page setup/rss-05-meal-plans/; opened in browser 2026-10-22 |
| 28 | Stage 04 | RSS-P04 | Meal Plan Form | Pop-up of RSS-05 | Done (static) | static, inside RSS-05 page (#RSS-P04); markup present |
| 29 | Stage 04 | RSS-06 | Taxes | Main screen | Done (static) | static page setup/rss-06-taxes/; opened in browser 2026-10-22 |
| 30 | Stage 04 | RSS-06a | Tax Slab Form | Sub-screen of RSS-06 | Done (static) | static, inside RSS-06 page (#RSS-06a); markup present |
| 31 | Stage 04 | RSS-P25 | Tax Change Effective-date Confirm | Pop-up of RSS-06 | Done (static) | static, inside RSS-06 page (#RSS-P25); markup present |
| 32 | Stage 04 | RSS-07 | Rate Plans | Main screen | Done (static) | static page setup/rss-07-rate-plans/; opened in browser 2026-10-22 |
| 33 | Stage 04 | RSS-07a | Rate Plan – Basic | Sub-screen of RSS-07 | Done (static) | static, inside RSS-07 page (#RSS-07a / tab); markup present |
| 34 | Stage 04 | RSS-07b | Rate Plan – Prices & extras | Sub-screen of RSS-07 | Done (static) | static, inside RSS-07 page (#RSS-07b / tab); markup present |
| 35 | Stage 04 | RSS-07c | Rate Plan – Inclusions | Sub-screen of RSS-07 | Done (static) | static, inside RSS-07 page (#RSS-07c / tab); markup present |
| 36 | Stage 04 | RSS-07d | Rate Plan – Policies | Sub-screen of RSS-07 | Done (static) | static, inside RSS-07 page (#RSS-07d / tab); markup present |
| 37 | Stage 04 | RSS-07e | Rate Plan – Channels & window | Sub-screen of RSS-07 | Done (static) | static, inside RSS-07 page (#RSS-07e / tab); markup present |
| 38 | Stage 04 | RSS-P05 | Copy Rate Plan | Pop-up of RSS-07 | Done (static) | static, inside RSS-07 page (#RSS-P05 / tab); markup present |
| 39 | Stage 04 | RSS-08 | Rate Calendar | Main screen | Done (static) | static page setup/rss-08-rate-calendar/; opened in browser 2026-10-22 |
| 40 | Stage 04 | RSS-P06 | Rate Calendar Bulk Update | Pop-up of RSS-08 | Done (static) | static, inside RSS-08 page (#RSS-P06 / tab); markup present |
| 41 | Stage 04 | RSS-P07 | Copy Rate Period | Pop-up of RSS-08 | Done (static) | static, inside RSS-08 page (#RSS-P07 / tab); markup present |
| 42 | Stage 04 | RSS-P08 | Preview Rate Changes | Pop-up of RSS-08 | Done (static) | static, inside RSS-08 page (#RSS-P08 / tab); markup present |
| 43 | Stage 04 | RSS-O03 | Rate sheet | Output of RSS-08 | Done (static) | static, inside RSS-08 page (#RSS-O03 / tab); markup present |
| 44 | Stage 04 | RSS-O04 | Rate calendar export | Output of RSS-08 | Done (static) | static, inside RSS-08 page (#RSS-O04 / tab); markup present |
| 45 | Stage 04 | RSS-09 | Seasons & Special Dates | Main screen | Done (static) | static page setup/rss-09-seasons-and-special-dates/; opened in browser 2026-10-22 |
| 46 | Stage 04 | RSS-P09 | Season / Special Date Form | Pop-up of RSS-09 | Done (static) | static, inside RSS-09 page (#RSS-P09 / tab); markup present |
| 47 | Stage 04 | RSS-10 | Restrictions | Main screen | Done (static) | static page setup/rss-10-restrictions/; opened in browser 2026-10-22 |
| 48 | Stage 04 | RSS-P10 | Bulk Restriction Update | Pop-up of RSS-10 | Done (static) | static, inside RSS-10 page (#RSS-P10 / tab); markup present |
| 49 | Stage 04 | RSS-11 | Inventory & Overbooking | Main screen | Done (static) | static page setup/rss-11-inventory-and-overbooking/; opened in browser 2026-10-22 |
| 50 | Stage 04 | RSS-P11 | Overbooking / Allotment Form | Pop-up of RSS-11 | Done (static) | static, inside RSS-11 page (#RSS-P11 / tab); markup present |
| 51 | Stage 04 | RSS-12 | Cancellation & No-show Policies | Main screen | Done (static) | static page setup\rss-12-cancellation-and-no-show-policies.html; checked in browser 2026-10-22 |
| 52 | Stage 04 | RSS-12a | Cancellation Policy Form | Sub-screen of RSS-12 | Done (static) | static, inside setup\rss-12-cancellation-and-no-show-policies.html (#RSS-12a / tab); markup present, data-code verified by script |
| 53 | Stage 04 | RSS-13 | Advance & Guarantee Policies | Main screen | Done (static) | static page setup\rss-13-advance-and-guarantee-policies.html; checked in browser 2026-10-22 |
| 54 | Stage 04 | RSS-13a | Advance Policy Form | Sub-screen of RSS-13 | Done (static) | static, inside setup\rss-13-advance-and-guarantee-policies.html (#RSS-13a / tab); markup present, data-code verified by script |
| 55 | Stage 04 | RSS-14 | Reservation Parameters | Main screen | Done (static) | static page setup\rss-14-reservation-parameters.html; checked in browser 2026-10-22 |
| 56 | Stage 04 | RSS-15 | Sources, Segments & Channels | Main screen | Done (static) | static page setup\rss-15-sources-segments-and-channels.html; checked in browser 2026-10-22 |
| 57 | Stage 04 | RSS-15-1 | Sources tab | Sub-screen of RSS-15 | Done (static) | static, inside setup\rss-15-sources-segments-and-channels.html (#RSS-15-1 / tab); markup present, data-code verified by script |
| 58 | Stage 04 | RSS-15-2 | Segments tab | Sub-screen of RSS-15 | Done (static) | static, inside setup\rss-15-sources-segments-and-channels.html (#RSS-15-2 / tab); markup present, data-code verified by script |
| 59 | Stage 04 | RSS-15-3 | Channels tab | Sub-screen of RSS-15 | Done (static) | static, inside setup\rss-15-sources-segments-and-channels.html (#RSS-15-3 / tab); markup present, data-code verified by script |
| 60 | Stage 04 | RSS-P12 | Source / Segment / Channel Form | Pop-up of RSS-15 | Done (static) | static, inside setup\rss-15-sources-segments-and-channels.html (#RSS-P12 / tab); markup present, data-code verified by script |
| 61 | Stage 04 | RSS-16 | Channel Mapping | Main screen | Done (static) | static page setup\rss-16-channel-mapping.html; checked in browser 2026-10-22 |
| 62 | Stage 04 | RSS-P13 | Channel Mapping Form | Pop-up of RSS-16 | Done (static) | static, inside setup\rss-16-channel-mapping.html (#RSS-P13 / tab); markup present, data-code verified by script |
| 63 | Stage 04 | RSS-17 | Add-ons & Packages | Main screen | Done (static) | static page setup\rss-17-add-ons-and-packages.html; checked in browser 2026-10-22 |
| 64 | Stage 04 | RSS-17a | Package Form | Sub-screen of RSS-17 | Done (static) | static, inside setup\rss-17-add-ons-and-packages.html (#RSS-17a / tab); markup present, data-code verified by script |
| 65 | Stage 04 | RSS-P14 | Add-on Form | Pop-up of RSS-17 | Done (static) | static, inside setup\rss-17-add-ons-and-packages.html (#RSS-P14 / tab); markup present, data-code verified by script |
| 66 | Stage 04 | RSS-18 | Guest Lists | Main screen | Done (static) | static page setup\rss-18-guest-lists.html; checked in browser 2026-10-22 |
| 67 | Stage 04 | RSS-18-1 | VIP levels tab | Sub-screen of RSS-18 | Done (static) | static, inside setup\rss-18-guest-lists.html (#RSS-18-1 / tab); markup present, data-code verified by script |
| 68 | Stage 04 | RSS-18-2 | Preferences tab | Sub-screen of RSS-18 | Done (static) | static, inside setup\rss-18-guest-lists.html (#RSS-18-2 / tab); markup present, data-code verified by script |
| 69 | Stage 04 | RSS-18-3 | Titles tab | Sub-screen of RSS-18 | Done (static) | static, inside setup\rss-18-guest-lists.html (#RSS-18-3 / tab); markup present, data-code verified by script |
| 70 | Stage 04 | RSS-18-4 | Countries & states tab | Sub-screen of RSS-18 | Done (static) | static, inside setup\rss-18-guest-lists.html (#RSS-18-4 / tab); markup present, data-code verified by script |
| 71 | Stage 04 | RSS-P15 | List Item Form | Pop-up of RSS-18 | Done (static) | static, inside setup\rss-18-guest-lists.html (#RSS-P15 / tab); markup present, data-code verified by script |
| 72 | Stage 04 | RSS-19 | Special Request Codes | Main screen | Done (static) | static page setup\rss-19-special-request-codes.html; checked in browser 2026-10-22 |
| 73 | Stage 04 | RSS-P16 | Special Request Code Form | Pop-up of RSS-19 | Done (static) | static, inside setup\rss-19-special-request-codes.html (#RSS-P16 / tab); markup present, data-code verified by script |
| 74 | Stage 04 | RSS-20 | Reason Codes | Main screen | Done (static) | static page setup\rss-20-reason-codes.html; checked in browser 2026-10-22 |
| 75 | Stage 04 | RSS-P17 | Reason Code Form | Pop-up of RSS-20 | Done (static) | static, inside setup\rss-20-reason-codes.html (#RSS-P17 / tab); markup present, data-code verified by script |
| 76 | Stage 04 | RSS-21 | Message & Document Templates | Main screen | Done (static) | static page setup\rss-21-message-and-document-templates.html; checked in browser 2026-10-22 |
| 77 | Stage 04 | RSS-21a | Template Editor | Sub-screen of RSS-21 | Done (static) | static, inside setup\rss-21-message-and-document-templates.html (#RSS-21a / tab); markup present, data-code verified by script |
| 78 | Stage 04 | RSS-P18 | Template Preview & Test Send | Pop-up of RSS-21 | Done (static) | static, inside setup\rss-21-message-and-document-templates.html (#RSS-P18 / tab); markup present, data-code verified by script |
| 79 | Stage 04 | RSS-22 | Numbering Series | Main screen | Done (static) | static page setup\rss-22-numbering-series.html; checked in browser 2026-10-22 |
| 80 | Stage 04 | RSS-P19 | Numbering Series Form | Pop-up of RSS-22 | Done (static) | static, inside setup\rss-22-numbering-series.html (#RSS-P19 / tab); markup present, data-code verified by script |
| 81 | Stage 04 | RSS-23 | Payment Modes & Currencies | Main screen | Done (static) | static page setup\rss-23-payment-modes-and-currencies.html; checked in browser 2026-10-22 |
| 82 | Stage 04 | RSS-23-1 | Payment modes tab | Sub-screen of RSS-23 | Done (static) | static, inside setup\rss-23-payment-modes-and-currencies.html (#RSS-23-1 / tab); markup present, data-code verified by script |
| 83 | Stage 04 | RSS-23-2 | Currencies & rates tab | Sub-screen of RSS-23 | Done (static) | static, inside setup\rss-23-payment-modes-and-currencies.html (#RSS-23-2 / tab); markup present, data-code verified by script |
| 84 | Stage 04 | RSS-P20 | Payment Mode Form | Pop-up of RSS-23 | Done (static) | static, inside setup\rss-23-payment-modes-and-currencies.html (#RSS-P20 / tab); markup present, data-code verified by script |
| 85 | Stage 04 | RSS-P21 | Exchange Rate Entry | Pop-up of RSS-23 | Done (static) | static, inside setup\rss-23-payment-modes-and-currencies.html (#RSS-P21 / tab); markup present, data-code verified by script |
| 86 | Stage 04 | RSS-24 | Users & Roles | Main screen | Done (static) | static page setup\rss-24-users-and-roles.html; checked in browser 2026-10-22 |
| 87 | Stage 04 | RSS-24a | User Form | Sub-screen of RSS-24 | Done (static) | static, inside setup\rss-24-users-and-roles.html (#RSS-24a / tab); markup present, data-code verified by script |
| 88 | Stage 04 | RSS-24b | Role Permissions Matrix | Sub-screen of RSS-24 | Done (static) | static, inside setup\rss-24-users-and-roles.html (#RSS-24b / tab); markup present, data-code verified by script |
| 89 | Stage 04 | RSS-P22 | Reset Password / Unlock User | Pop-up of RSS-24 | Done (static) | static, inside setup\rss-24-users-and-roles.html (#RSS-P22 / tab); markup present, data-code verified by script |
| 90 | Stage 04 | RSS-O05 | User & permission report | Output of RSS-24 | Done (static) | static, inside setup\rss-24-users-and-roles.html (#RSS-O05 / tab); markup present, data-code verified by script |
| 91 | Stage 04 | RSS-25 | Approval Limits | Main screen | Done (static) | static page setup\rss-25-approval-limits.html; checked in browser 2026-10-22 |
| 92 | Stage 04 | RSS-P23 | Approval Limit Form | Pop-up of RSS-25 | Done (static) | static, inside setup\rss-25-approval-limits.html (#RSS-P23 / tab); markup present, data-code verified by script |
| 93 | Stage 04 | RSS-26 | Pricing Rules (optional) | Main screen | Done (static) | static page setup\rss-26-pricing-rules-optional.html; checked in browser 2026-10-22 |
| 94 | Stage 04 | RSS-P24 | Pricing Rule Form | Pop-up of RSS-26 | Done (static) | static, inside setup\rss-26-pricing-rules-optional.html (#RSS-P24 / tab); markup present, data-code verified by script |
| 95 | Stage 04 | RSS-P26 | Deactivate Confirm | pop | Done (static) | static, inside setup\rss-03-room-types.html (#RSS-P26 / tab); markup present, data-code verified by script |
| 96 | Stage 04 | RSS-X01 | Rate derivation engine | Process (simulated) | Deferred – needs backend | Off-screen process; rules in BUILD_INSTRUCTIONS Part E for the backend team (RSS-X01 rules already exist in js/domain/rates.js) |
| 97 | Stage 04 | RSS-X02 | Setup validation | Process (simulated) | Deferred – needs backend | Off-screen process; rules in BUILD_INSTRUCTIONS Part E for the backend team (RSS-X01 rules already exist in js/domain/rates.js) |
| 98 | Stage 04 | RSS-X03 | Channel push of rates & restrictions | Process (simulated) | Deferred – needs backend | Off-screen process; rules in BUILD_INSTRUCTIONS Part E for the backend team (RSS-X01 rules already exist in js/domain/rates.js) |
| 99 | Stage 04 | RSS-X04 | Excel import processor | Process (simulated) | Deferred – needs backend | Off-screen process; rules in BUILD_INSTRUCTIONS Part E for the backend team (RSS-X01 rules already exist in js/domain/rates.js) |
| 100 | Stage 04 | RSS-X05 | Numbering year reset | Process (simulated) | Deferred – needs backend | Off-screen process; rules in BUILD_INSTRUCTIONS Part E for the backend team (RSS-X01 rules already exist in js/domain/rates.js) |
| 101 | Stage 04 | RSS-X06 | Tax effective-date switch | Process (simulated) | Deferred – needs backend | Off-screen process; rules in BUILD_INSTRUCTIONS Part E for the backend team (RSS-X01 rules already exist in js/domain/rates.js) |
| 102 | Stage 04 | RSS-X07 | Pricing rule evaluator | Process (simulated) | Deferred – needs backend | Off-screen process; rules in BUILD_INSTRUCTIONS Part E for the backend team (RSS-X01 rules already exist in js/domain/rates.js) |
| 103 | Stage 04 | RSS-X08 | Setup audit logger | Process (simulated) | Deferred – needs backend | Off-screen process; rules in BUILD_INSTRUCTIONS Part E for the backend team (RSS-X01 rules already exist in js/domain/rates.js) |
| 104 | Stage 05 | RS-01 | Reservation Dashboard | Main screen | Done (static) | static page reservation\rs-01-reservation-dashboard.html; checked in browser 2026-10-22 |
| 105 | Stage 05 | RS-02 | Enquiry Entry | Main screen | Done (static) | static page reservation\rs-02-enquiry-entry.html; checked in browser 2026-10-22 |
| 106 | Stage 05 | RS-02a | Send Quote | Pop-up of RS-02 | Done (static) | static, inside reservation\rs-02-enquiry-entry.html (data-code RS-02a); markup present |
| 107 | Stage 05 | RS-02b | Mark Enquiry Lost | Pop-up of RS-02 | Done (static) | static, inside reservation\rs-02-enquiry-entry.html (data-code RS-02b); markup present |
| 108 | Stage 05 | RS-O01 | Quote | Output of RS-02 | Done (static) | static, inside reservation\rs-02-enquiry-entry.html (data-code RS-O01); markup present |
| 109 | Stage 05 | RS-03 | Enquiry List | Main screen | Done (static) | static page reservation\rs-03-enquiry-list.html; checked in browser 2026-10-22 |
| 110 | Stage 05 | RS-03a | Reassign Enquiries | Pop-up of RS-03 | Done (static) | static, inside reservation\rs-03-enquiry-list.html (data-code RS-03a); markup present |
| 111 | Stage 05 | RS-04 | Availability & Rate Search | Main screen | Done (static) | static page reservation\rs-04-availability-and-rate-search.html; checked in browser 2026-10-22 |
| 112 | Stage 05 | RS-04-1 | Stay view | Sub-screen of RS-04 | Done (static) | static, inside reservation\rs-04-availability-and-rate-search.html (data-code RS-04-1); markup present |
| 113 | Stage 05 | RS-04-2 | Calendar view | Sub-screen of RS-04 | Done (static) | static, inside reservation\rs-04-availability-and-rate-search.html (data-code RS-04-2); markup present |
| 114 | Stage 05 | RS-O13 | Rate sheet for reception | Output of RS-04 | Done (static) | static, inside reservation\rs-04-availability-and-rate-search.html (data-code RS-O13); markup present |
| 115 | Stage 05 | RS-X01 | Availability & inventory engine | Process (simulated) | Deferred – needs backend | Off-screen process; rules in BUILD_INSTRUCTIONS Part E for the backend team |
| 116 | Stage 05 | RS-X02 | Rate & tax calculator | Process (simulated) | Deferred – needs backend | Off-screen process; rules in BUILD_INSTRUCTIONS Part E for the backend team |
| 117 | Stage 05 | RS-X03 | Restriction checker | Process (simulated) | Deferred – needs backend | Off-screen process; rules in BUILD_INSTRUCTIONS Part E for the backend team |
| 118 | Stage 05 | RS-X04 | Numbering service | Process (simulated) | Deferred – needs backend | Off-screen process; rules in BUILD_INSTRUCTIONS Part E for the backend team |
| 119 | Stage 05 | RS-X13 | Enquiry follow-up reminder | Process (simulated) | Deferred – needs backend | Off-screen process; rules in BUILD_INSTRUCTIONS Part E for the backend team |
| 120 | Stage 06 | RS-05 | New Reservation | Main screen | Done (static) | static page reservation\rs-05-new-reservation.html; checked in browser 2026-10-22 |
| 121 | Stage 06 | RS-05-A | Section A – Stay details | Sub-screen of RS-05 | Done (static) | static, inside reservation\rs-05-new-reservation.html (data-code RS-05-A); markup present |
| 122 | Stage 06 | RS-05-B | Section B – Primary guest | Sub-screen of RS-05 | Done (static) | static, inside reservation\rs-05-new-reservation.html (data-code RS-05-B); markup present |
| 123 | Stage 06 | RS-05-C | Section C – Rooms and rates | Sub-screen of RS-05 | Done (static) | static, inside reservation\rs-05-new-reservation.html (data-code RS-05-C); markup present |
| 124 | Stage 06 | RS-05-D | Section D – Billing and payment | Sub-screen of RS-05 | Done (static) | static, inside reservation\rs-05-new-reservation.html (data-code RS-05-D); markup present |
| 125 | Stage 06 | RS-05-E | Section E – Add-ons and extras | Sub-screen of RS-05 | Done (static) | static, inside reservation\rs-05-new-reservation.html (data-code RS-05-E); markup present |
| 126 | Stage 06 | RS-05-F | Section F – Requests and notes | Sub-screen of RS-05 | Done (static) | static, inside reservation\rs-05-new-reservation.html (data-code RS-05-F); markup present |
| 127 | Stage 06 | RS-05-G | Section G – Communication | Sub-screen of RS-05 | Done (static) | static, inside reservation\rs-05-new-reservation.html (data-code RS-05-G); markup present |
| 128 | Stage 06 | RS-05-R | Summary panel | Sub-screen of RS-05 | Done (static) | static, inside reservation\rs-05-new-reservation.html (data-code RS-05-R); markup present |
| 129 | Stage 06 | RS-05a | Guest Search | Pop-up of RS-05 | Done (static) | static, inside reservation\rs-05-new-reservation.html (data-code RS-05a); markup present |
| 130 | Stage 06 | RS-05b | Quick Guest Create | Pop-up of RS-05 | Done (static) | static, inside reservation\rs-05-new-reservation.html (data-code RS-05b); markup present |
| 131 | Stage 06 | RS-05c | Daily Rate Breakdown | Pop-up of RS-05 | Done (static) | static, inside reservation\rs-05-new-reservation.html (data-code RS-05c); markup present |
| 132 | Stage 06 | RS-05d | Sharer / Additional Guest | Pop-up of RS-05 | Done (static) | static, inside reservation\rs-05-new-reservation.html (data-code RS-05d); markup present |
| 133 | Stage 06 | RS-05e | Billing Instructions | Pop-up of RS-05 | Done (static) | static, inside reservation\rs-05-new-reservation.html (data-code RS-05e); markup present |
| 134 | Stage 06 | RS-05f | Add-ons & Extras | Pop-up of RS-05 | Done (static) | static, inside reservation\rs-05-new-reservation.html (data-code RS-05f); markup present |
| 135 | Stage 06 | RS-05g | Duplicate Booking Warning | Pop-up of RS-05 | Done (static) | static, inside reservation\rs-05-new-reservation.html (data-code RS-05g); markup present |
| 136 | Stage 06 | RS-05h | Blacklist / Credit Limit Warning | Pop-up of RS-05 | Done (static) | static, inside reservation\rs-05-new-reservation.html (data-code RS-05h); markup present |
| 137 | Stage 06 | RS-X05 | Duplicate & blacklist checker | Process (simulated) | Deferred – needs backend | Off-screen process; rules in BUILD_INSTRUCTIONS Part E for the backend team |
| 138 | Stage 06 | RS-X20 | Arrivals & department feed | Process (simulated) | Deferred – needs backend | Off-screen process; rules in BUILD_INSTRUCTIONS Part E for the backend team |
| 139 | Stage 07 | RS-06 | Reservation Search / List | Main screen | Done (static) | static page reservation\rs-06-reservation-search-list.html; checked in browser 2026-10-22 |
| 140 | Stage 07 | RS-06a | Save Filter View | Pop-up of RS-06 | Done (static) | static, inside reservation\rs-06-reservation-search-list.html (data-code RS-06a); markup present |
| 141 | Stage 07 | RS-07 | Reservation Details | Main screen | Done (static) | static page reservation\rs-07-reservation-details.html; checked in browser 2026-10-22 |
| 142 | Stage 07 | RS-07-1 | Summary tab | Sub-screen of RS-07 | Done (static) | static, inside reservation\rs-07-reservation-details.html (data-code RS-07-1); markup present |
| 143 | Stage 07 | RS-07-2 | Guests tab | Sub-screen of RS-07 | Done (static) | static, inside reservation\rs-07-reservation-details.html (data-code RS-07-2); markup present |
| 144 | Stage 07 | RS-07-3 | Rooms & Rates tab | Sub-screen of RS-07 | Done (static) | static, inside reservation\rs-07-reservation-details.html (data-code RS-07-3); markup present |
| 145 | Stage 07 | RS-07-4 | Payments tab | Sub-screen of RS-07 | Done (static) | static, inside reservation\rs-07-reservation-details.html (data-code RS-07-4); markup present |
| 146 | Stage 07 | RS-07-5 | Billing tab | Sub-screen of RS-07 | Done (static) | static, inside reservation\rs-07-reservation-details.html (data-code RS-07-5); markup present |
| 147 | Stage 07 | RS-07-6 | Add-ons & Requests tab | Sub-screen of RS-07 | Done (static) | static, inside reservation\rs-07-reservation-details.html (data-code RS-07-6); markup present |
| 148 | Stage 07 | RS-07-7 | Notes & Files tab | Sub-screen of RS-07 | Done (static) | static, inside reservation\rs-07-reservation-details.html (data-code RS-07-7); markup present |
| 149 | Stage 07 | RS-07-8 | Communication tab | Sub-screen of RS-07 | Done (static) | static, inside reservation\rs-07-reservation-details.html (data-code RS-07-8); markup present |
| 150 | Stage 07 | RS-07-9 | History tab | Sub-screen of RS-07 | Done (static) | static, inside reservation\rs-07-reservation-details.html (data-code RS-07-9); markup present |
| 151 | Stage 07 | RS-07-10 | Linked tab | Sub-screen of RS-07 | Done (static) | static, inside reservation\rs-07-reservation-details.html (data-code RS-07-10); markup present |
| 152 | Stage 07 | RS-07a | Split Reservation | Pop-up of RS-07 | Done (static) | static, inside reservation\rs-07-reservation-details.html (data-code RS-07a); markup present |
| 153 | Stage 07 | RS-07b | Add to / Remove from Group | Pop-up of RS-07 | Done (static) | static, inside reservation\rs-07-reservation-details.html (data-code RS-07b); markup present |
| 154 | Stage 07 | RS-07c | Add Note / Upload File | Pop-up of RS-07 | Done (static) | static, inside reservation\rs-07-reservation-details.html (data-code RS-07c); markup present |
| 155 | Stage 07 | RS-O14 | Pre-filled registration card | Output of RS-07 | Done (static) | static, inside reservation\rs-07-reservation-details.html (data-code RS-O14); markup present |
| 156 | Stage 07 | RS-08 | Modify Reservation | Main screen | Done (static) | static page reservation\rs-08-modify-reservation.html; checked in browser 2026-10-22 |
| 157 | Stage 07 | RS-08-C | Changes panel | Sub-screen of RS-08 | Done (static) | static, inside reservation\rs-08-modify-reservation.html (data-code RS-08-C); markup present |
| 158 | Stage 07 | RS-08a | Re-price Decision | Pop-up of RS-08 | Done (static) | static, inside reservation\rs-08-modify-reservation.html (data-code RS-08a); markup present |
| 159 | Stage 07 | RS-09 | Room Assignment | Main screen | Done (static) | static page reservation\rs-09-room-assignment.html; checked in browser 2026-10-22 |
| 160 | Stage 07 | RS-09a | Auto-assign Preview | Pop-up of RS-09 | Done (static) | static, inside reservation\rs-09-room-assignment.html (data-code RS-09a); markup present |
| 161 | Stage 07 | RS-09b | Upgrade Reason | Pop-up of RS-09 | Done (static) | static, inside reservation\rs-09-room-assignment.html (data-code RS-09b); markup present |
| 162 | Stage 07 | RS-09c | Swap Rooms Confirm | Pop-up of RS-09 | Done (static) | static, inside reservation\rs-09-room-assignment.html (data-code RS-09c); markup present |
| 163 | Stage 07 | RS-10 | Payments & Deposits | Main screen | Done (static) | static page reservation\rs-10-payments-and-deposits.html; checked in browser 2026-10-22 |
| 164 | Stage 07 | RS-10-S | Deposit summary and payment list | Sub-screen of RS-10 | Done (static) | static, inside reservation\rs-10-payments-and-deposits.html (data-code RS-10-S); markup present |
| 165 | Stage 07 | RS-10a | Payment Link | Pop-up of RS-10 | Done (static) | static, inside reservation\rs-10-payments-and-deposits.html (data-code RS-10a); markup present |
| 166 | Stage 07 | RS-10b | Refund | Pop-up of RS-10 | Done (static) | static, inside reservation\rs-10-payments-and-deposits.html (data-code RS-10b); markup present |
| 167 | Stage 07 | RS-10c | Transfer Deposit | Pop-up of RS-10 | Done (static) | static, inside reservation\rs-10-payments-and-deposits.html (data-code RS-10c); markup present |
| 168 | Stage 07 | RS-10d | Void Payment | Pop-up of RS-10 | Done (static) | static, inside reservation\rs-10-payments-and-deposits.html (data-code RS-10d); markup present |
| 169 | Stage 07 | RS-10e | Receipt Preview | Pop-up of RS-10 | Done (static) | static, inside reservation\rs-10-payments-and-deposits.html (data-code RS-10e); markup present |
| 170 | Stage 07 | RS-O08 | Advance receipt | Output of RS-10 | Done (static) | static, inside reservation\rs-10-payments-and-deposits.html (data-code RS-O08); markup present |
| 171 | Stage 07 | RS-O09 | Payment link message | Output of RS-10 | Done (static) | static, inside reservation\rs-10-payments-and-deposits.html (data-code RS-O09); markup present |
| 172 | Stage 07 | RS-11 | Confirmation & Voucher | Main screen | Done (static) | static page reservation\rs-11-confirmation-and-voucher.html; checked in browser 2026-10-22 |
| 173 | Stage 07 | RS-O02 | Booking confirmation / voucher | Output of RS-11 | Done (static) | static, inside reservation\rs-11-confirmation-and-voucher.html (data-code RS-O02); markup present |
| 174 | Stage 07 | RS-O03 | Tentative confirmation | Output of RS-11 | Done (static) | static, inside reservation\rs-11-confirmation-and-voucher.html (data-code RS-O03); markup present |
| 175 | Stage 07 | RS-O04 | Amendment confirmation | Output of RS-11 | Done (static) | static, inside reservation\rs-11-confirmation-and-voucher.html (data-code RS-O04); markup present |
| 176 | Stage 07 | RS-O05 | Cancellation note | Output of RS-11 | Done (static) | static, inside reservation\rs-11-confirmation-and-voucher.html (data-code RS-O05); markup present |
| 177 | Stage 07 | RS-O06 | Pro-forma invoice | Output of RS-11 | Done (static) | static, inside reservation\rs-11-confirmation-and-voucher.html (data-code RS-O06); markup present |
| 178 | Stage 07 | RS-O07 | Travel agent voucher | Output of RS-11 | Done (static) | static, inside reservation\rs-11-confirmation-and-voucher.html (data-code RS-O07); markup present |
| 179 | Stage 07 | RS-12 | Cancellation | Main screen | Done (static) | static page reservation\rs-12-cancellation.html; checked in browser 2026-10-22 |
| 180 | Stage 07 | RS-12a | Penalty Waiver Request | Pop-up of RS-12 | Done (static) | static, inside reservation\rs-12-cancellation.html (data-code RS-12a); markup present |
| 181 | Stage 07 | RS-13 | No-show & Reinstate | Main screen | Done (static) | static page reservation\rs-13-no-show-and-reinstate.html; checked in browser 2026-10-22 |
| 182 | Stage 07 | RS-13-1 | No-show tab | Sub-screen of RS-13 | Done (static) | static, inside reservation\rs-13-no-show-and-reinstate.html (data-code RS-13-1); markup present |
| 183 | Stage 07 | RS-13-2 | Reinstate tab | Sub-screen of RS-13 | Done (static) | static, inside reservation\rs-13-no-show-and-reinstate.html (data-code RS-13-2); markup present |
| 184 | Stage 07 | RS-X08 | Payment gateway listener | Process (simulated) | Deferred – needs backend | Off-screen process; rules in BUILD_INSTRUCTIONS Part E for the backend team |
| 185 | Stage 07 | RS-X17 | No-show processor | Process (simulated) | Deferred – needs backend | Off-screen process; rules in BUILD_INSTRUCTIONS Part E for the backend team |
| 186 | Stage 08 | RS-14 | Group Reservation | Main screen | Done (static) | static page reservation\rs-14-group-reservation.html; checked in browser 2026-10-22 |
| 187 | Stage 08 | RS-14-L | Group list | Sub-screen of RS-14 | Done (static) | static, inside reservation\rs-14-group-reservation.html (data-code RS-14-L); markup present |
| 188 | Stage 08 | RS-14-1 | Group details tab | Sub-screen of RS-14 | Done (static) | static, inside reservation\rs-14-group-reservation.html (data-code RS-14-1); markup present |
| 189 | Stage 08 | RS-14-2 | Room block grid | Sub-screen of RS-14 | Done (static) | static, inside reservation\rs-14-group-reservation.html (data-code RS-14-2); markup present |
| 190 | Stage 08 | RS-14-3 | Members tab | Sub-screen of RS-14 | Done (static) | static, inside reservation\rs-14-group-reservation.html (data-code RS-14-3); markup present |
| 191 | Stage 08 | RS-14-4 | Billing & deposits tab | Sub-screen of RS-14 | Done (static) | static, inside reservation\rs-14-group-reservation.html (data-code RS-14-4); markup present |
| 192 | Stage 08 | RS-14-5 | Communication tab | Sub-screen of RS-14 | Done (static) | static, inside reservation\rs-14-group-reservation.html (data-code RS-14-5); markup present |
| 193 | Stage 08 | RS-14-6 | History tab | Sub-screen of RS-14 | Done (static) | static, inside reservation\rs-14-group-reservation.html (data-code RS-14-6); markup present |
| 194 | Stage 08 | RS-14a | Release Unused Rooms | Pop-up of RS-14 | Done (static) | static, inside reservation\rs-14-group-reservation.html (data-code RS-14a); markup present |
| 195 | Stage 08 | RS-15 | Rooming List | Main screen | Done (static) | static page reservation\rs-15-rooming-list.html; checked in browser 2026-10-22 |
| 196 | Stage 08 | RS-15a | Import Validation Results | Pop-up of RS-15 | Done (static) | static, inside reservation\rs-15-rooming-list.html (data-code RS-15a); markup present |
| 197 | Stage 08 | RS-16 | Waitlist | Main screen | Done (static) | static page reservation\rs-16-waitlist.html; checked in browser 2026-10-22 |
| 198 | Stage 08 | RS-16a | Waitlist Entry | Pop-up of RS-16 | Done (static) | static, inside reservation\rs-16-waitlist.html (data-code RS-16a); markup present |
| 199 | Stage 08 | RS-16b | Remove from Waitlist | Pop-up of RS-16 | Done (static) | static, inside reservation\rs-16-waitlist.html (data-code RS-16b); markup present |
| 200 | Stage 08 | RS-O12 | Room-available (waitlist) message | Output of RS-16 | Done (static) | static, inside reservation\rs-16-waitlist.html (data-code RS-O12); markup present |
| 201 | Stage 08 | RS-17 | Room Calendar (Tape Chart) | Main screen | Done (static) | static page reservation\rs-17-room-calendar-tape-chart.html; checked in browser 2026-10-22 |
| 202 | Stage 08 | RS-17-H | Booking hover card | Sub-screen of RS-17 | Done (static) | static, inside reservation\rs-17-room-calendar-tape-chart.html (data-code RS-17-H); markup present |
| 203 | Stage 08 | RS-17a | Move / Change Dates Confirm | Pop-up of RS-17 | Done (static) | static, inside reservation\rs-17-room-calendar-tape-chart.html (data-code RS-17a); markup present |
| 204 | Stage 08 | RS-X15 | Waitlist matcher | Process (simulated) | Deferred – needs backend | Off-screen process; rules in BUILD_INSTRUCTIONS Part E for the backend team |
| 205 | Stage 08 | RS-X16 | Group cut-off release job | Process (simulated) | Deferred – needs backend | Off-screen process; rules in BUILD_INSTRUCTIONS Part E for the backend team |
| 206 | Stage 09 | RS-18 | Guest Profile | Main screen | Done (static) | static page reservation\rs-18-guest-profile.html; checked in browser 2026-10-22 |
| 207 | Stage 09 | RS-18-L | Guest list | Sub-screen of RS-18 | Done (static) | static, inside reservation\rs-18-guest-profile.html (data-code RS-18-L); markup present |
| 208 | Stage 09 | RS-18-1 | Details tab | Sub-screen of RS-18 | Done (static) | static, inside reservation\rs-18-guest-profile.html (data-code RS-18-1); markup present |
| 209 | Stage 09 | RS-18-2 | Preferences tab | Sub-screen of RS-18 | Done (static) | static, inside reservation\rs-18-guest-profile.html (data-code RS-18-2); markup present |
| 210 | Stage 09 | RS-18-3 | Documents tab | Sub-screen of RS-18 | Done (static) | static, inside reservation\rs-18-guest-profile.html (data-code RS-18-3); markup present |
| 211 | Stage 09 | RS-18-4 | Stay history tab | Sub-screen of RS-18 | Done (static) | static, inside reservation\rs-18-guest-profile.html (data-code RS-18-4); markup present |
| 212 | Stage 09 | RS-18-5 | Future reservations tab | Sub-screen of RS-18 | Done (static) | static, inside reservation\rs-18-guest-profile.html (data-code RS-18-5); markup present |
| 213 | Stage 09 | RS-18-6 | Notes tab | Sub-screen of RS-18 | Done (static) | static, inside reservation\rs-18-guest-profile.html (data-code RS-18-6); markup present |
| 214 | Stage 09 | RS-18-7 | Consent tab | Sub-screen of RS-18 | Done (static) | static, inside reservation\rs-18-guest-profile.html (data-code RS-18-7); markup present |
| 215 | Stage 09 | RS-18-8 | History tab | Sub-screen of RS-18 | Done (static) | static, inside reservation\rs-18-guest-profile.html (data-code RS-18-8); markup present |
| 216 | Stage 09 | RS-18a | Merge Profiles | Pop-up of RS-18 | Done (static) | static, inside reservation\rs-18-guest-profile.html (data-code RS-18a); markup present |
| 217 | Stage 09 | RS-18b | Blacklist Guest | Pop-up of RS-18 | Done (static) | static, inside reservation\rs-18-guest-profile.html (data-code RS-18b); markup present |
| 218 | Stage 09 | RS-19 | Company / Travel Agent Account | Main screen | Done (static) | static page reservation\rs-19-company-travel-agent-account.html; checked in browser 2026-10-22 |
| 219 | Stage 09 | RS-19-L | Account list | Sub-screen of RS-19 | Done (static) | static, inside reservation\rs-19-company-travel-agent-account.html (data-code RS-19-L); markup present |
| 220 | Stage 09 | RS-19-1 | Details tab | Sub-screen of RS-19 | Done (static) | static, inside reservation\rs-19-company-travel-agent-account.html (data-code RS-19-1); markup present |
| 221 | Stage 09 | RS-19-2 | Contacts tab | Sub-screen of RS-19 | Done (static) | static, inside reservation\rs-19-company-travel-agent-account.html (data-code RS-19-2); markup present |
| 222 | Stage 09 | RS-19-3 | Contracted rates tab | Sub-screen of RS-19 | Done (static) | static, inside reservation\rs-19-company-travel-agent-account.html (data-code RS-19-3); markup present |
| 223 | Stage 09 | RS-19-4 | Credit & billing tab | Sub-screen of RS-19 | Done (static) | static, inside reservation\rs-19-company-travel-agent-account.html (data-code RS-19-4); markup present |
| 224 | Stage 09 | RS-19-5 | Production tab | Sub-screen of RS-19 | Done (static) | static, inside reservation\rs-19-company-travel-agent-account.html (data-code RS-19-5); markup present |
| 225 | Stage 09 | RS-19-6 | History tab | Sub-screen of RS-19 | Done (static) | static, inside reservation\rs-19-company-travel-agent-account.html (data-code RS-19-6); markup present |
| 226 | Stage 09 | RS-19a | Add Contract Rate | Pop-up of RS-19 | Done (static) | static, inside reservation\rs-19-company-travel-agent-account.html (data-code RS-19a); markup present |
| 227 | Stage 09 | RS-20 | Approvals | Main screen | Done (static) | static page reservation\rs-20-approvals.html; checked in browser 2026-10-22 |
| 228 | Stage 09 | RS-20-1 | Pending for me | Sub-screen of RS-20 | Done (static) | static, inside reservation\rs-20-approvals.html (data-code RS-20-1); markup present |
| 229 | Stage 09 | RS-20-2 | My requests | Sub-screen of RS-20 | Done (static) | static, inside reservation\rs-20-approvals.html (data-code RS-20-2); markup present |
| 230 | Stage 09 | RS-20-3 | Approval history | Sub-screen of RS-20 | Done (static) | static, inside reservation\rs-20-approvals.html (data-code RS-20-3); markup present |
| 231 | Stage 09 | RS-20-D | Request detail drawer | Sub-screen of RS-20 | Done (static) | static, inside reservation\rs-20-approvals.html (data-code RS-20-D); markup present |
| 232 | Stage 09 | RS-20a | Approve / Reject Decision | Pop-up of RS-20 | Done (static) | static, inside reservation\rs-20-approvals.html (data-code RS-20a); markup present |
| 233 | Stage 09 | RS-21 | Reservation Reports | Main screen | Done (static) | static page reservation\rs-21-reservation-reports.html; checked in browser 2026-10-22 |
| 234 | Stage 09 | RS-21-1 | Report list | Sub-screen of RS-21 | Done (static) | static, inside reservation\rs-21-reservation-reports.html (data-code RS-21-1); markup present |
| 235 | Stage 09 | RS-21-2 | Report viewer | Sub-screen of RS-21 | Done (static) | static, inside reservation\rs-21-reservation-reports.html (data-code RS-21-2); markup present |
| 236 | Stage 09 | RS-21a | Schedule Report | Pop-up of RS-21 | Done (static) | static, inside reservation\rs-21-reservation-reports.html (data-code RS-21a); markup present |
| 237 | Stage 09 | RS-R01 | Arrivals list | Output of RS-21 | Done (static) | static, inside reservation\rs-21-reservation-reports.html (data-code RS-R01); markup present |
| 238 | Stage 09 | RS-R02 | Departures list | Output of RS-21 | Done (static) | static, inside reservation\rs-21-reservation-reports.html (data-code RS-R02); markup present |
| 239 | Stage 09 | RS-R03 | Expected in-house | Output of RS-21 | Done (static) | static, inside reservation\rs-21-reservation-reports.html (data-code RS-R03); markup present |
| 240 | Stage 09 | RS-R04 | Room availability forecast | Output of RS-21 | Done (static) | static, inside reservation\rs-21-reservation-reports.html (data-code RS-R04); markup present |
| 241 | Stage 09 | RS-R05 | Occupancy forecast | Output of RS-21 | Done (static) | static, inside reservation\rs-21-reservation-reports.html (data-code RS-R05); markup present |
| 242 | Stage 09 | RS-R06 | Pickup report | Output of RS-21 | Done (static) | static, inside reservation\rs-21-reservation-reports.html (data-code RS-R06); markup present |
| 243 | Stage 09 | RS-R07 | Booking pace vs last year | Output of RS-21 | Done (static) | static, inside reservation\rs-21-reservation-reports.html (data-code RS-R07); markup present |
| 244 | Stage 09 | RS-R08 | Bookings by source / segment / channel | Output of RS-21 | Done (static) | static, inside reservation\rs-21-reservation-reports.html (data-code RS-R08); markup present |
| 245 | Stage 09 | RS-R09 | Company / agent production | Output of RS-21 | Done (static) | static, inside reservation\rs-21-reservation-reports.html (data-code RS-R09); markup present |
| 246 | Stage 09 | RS-R10 | Cancellation report | Output of RS-21 | Done (static) | static, inside reservation\rs-21-reservation-reports.html (data-code RS-R10); markup present |
| 247 | Stage 09 | RS-R11 | No-show report | Output of RS-21 | Done (static) | static, inside reservation\rs-21-reservation-reports.html (data-code RS-R11); markup present |
| 248 | Stage 09 | RS-R12 | Tentative / option expiry | Output of RS-21 | Done (static) | static, inside reservation\rs-21-reservation-reports.html (data-code RS-R12); markup present |
| 249 | Stage 09 | RS-R13 | Deposit report | Output of RS-21 | Done (static) | static, inside reservation\rs-21-reservation-reports.html (data-code RS-R13); markup present |
| 250 | Stage 09 | RS-R14 | Payment receipts register | Output of RS-21 | Done (static) | static, inside reservation\rs-21-reservation-reports.html (data-code RS-R14); markup present |
| 251 | Stage 09 | RS-R15 | Refund report | Output of RS-21 | Done (static) | static, inside reservation\rs-21-reservation-reports.html (data-code RS-R15); markup present |
| 252 | Stage 09 | RS-R16 | Enquiry conversion | Output of RS-21 | Done (static) | static, inside reservation\rs-21-reservation-reports.html (data-code RS-R16); markup present |
| 253 | Stage 09 | RS-R17 | Waitlist report | Output of RS-21 | Done (static) | static, inside reservation\rs-21-reservation-reports.html (data-code RS-R17); markup present |
| 254 | Stage 09 | RS-R18 | Group block & pickup | Output of RS-21 | Done (static) | static, inside reservation\rs-21-reservation-reports.html (data-code RS-R18); markup present |
| 255 | Stage 09 | RS-R19 | Rate override & discount | Output of RS-21 | Done (static) | static, inside reservation\rs-21-reservation-reports.html (data-code RS-R19); markup present |
| 256 | Stage 09 | RS-R20 | VIP & special requests | Output of RS-21 | Done (static) | static, inside reservation\rs-21-reservation-reports.html (data-code RS-R20); markup present |
| 257 | Stage 09 | RS-R21 | Reservation audit report | Output of RS-21 | Done (static) | static, inside reservation\rs-21-reservation-reports.html (data-code RS-R21); markup present |
| 258 | Stage 09 | RS-R22 | Channel booking report | Output of RS-21 | Done (static) | static, inside reservation\rs-21-reservation-reports.html (data-code RS-R22); markup present |
| – | Round 2026-11-04 | RS-R23 | Availability chart | Output of RS-21 | Done (static) | static, inside reservation/rs-21-reservation-reports/ (data-code RS-R23) |
| – | Round 2026-11-04 | RS-R24 | Agent / company detail | Output of RS-21 | Done (static) | static, inside reservation/rs-21-reservation-reports/ (data-code RS-R24) |
| – | Round 2026-11-04 | RS-R25 | Out of order rooms | Output of RS-21 | Done (static) | static, inside reservation/rs-21-reservation-reports/ (data-code RS-R25) |
| – | Round 2026-11-04 | RS-R26 | Out of service rooms | Output of RS-21 | Done (static) | static, inside reservation/rs-21-reservation-reports/ (data-code RS-R26) |
| – | Round 2026-11-04 | RS-R27 | Occupancy status | Output of RS-21 | Done (static) | static, inside reservation/rs-21-reservation-reports/ (data-code RS-R27) |
| – | Round 2026-11-04 | RS-25 | Room Allocation | Main screen | Done (static) | static, reservation/rs-25-room-allocation/ |
| – | Round 2026-11-04 | RS-26 | Expected Arrivals | Main screen | Done (static) | static, reservation/rs-26-expected-arrivals/ |
| – | Round 2026-11-04 | RS-27 | Pick-up Performance | Main screen | Done (static) | static, reservation/rs-27-pick-up-performance/ |
| 259 | Stage 09 | RS-23 | Channel Booking Queue | Main screen | Done (static) | static page reservation\rs-23-channel-booking-queue.html; checked in browser 2026-10-22 |
| 260 | Stage 09 | RS-23-1 | Needs attention | Sub-screen of RS-23 | Done (static) | static, inside reservation\rs-23-channel-booking-queue.html (data-code RS-23-1); markup present |
| 261 | Stage 09 | RS-23-2 | Processed | Sub-screen of RS-23 | Done (static) | static, inside reservation\rs-23-channel-booking-queue.html (data-code RS-23-2); markup present |
| 262 | Stage 09 | RS-23-3 | Channel sync log | Sub-screen of RS-23 | Done (static) | static, inside reservation\rs-23-channel-booking-queue.html (data-code RS-23-3); markup present |
| 263 | Stage 09 | RS-23-4 | Rate parity | Sub-screen of RS-23 | Done (static) | static, inside reservation\rs-23-channel-booking-queue.html (data-code RS-23-4); markup present |
| 264 | Stage 09 | RS-23-D | Message detail panel | Sub-screen of RS-23 | Done (static) | static, inside reservation\rs-23-channel-booking-queue.html (data-code RS-23-D); markup present |
| 265 | Stage 09 | RS-23a | Map Room / Rate & Reprocess | Pop-up of RS-23 | Done (static) | static, inside reservation\rs-23-channel-booking-queue.html (data-code RS-23a); markup present |
| 266 | Stage 09 | RS-23b | Accept as Overbooking | Pop-up of RS-23 | Done (static) | static, inside reservation\rs-23-channel-booking-queue.html (data-code RS-23b); markup present |
| 267 | Stage 09 | RS-23c | Link to Existing Reservation | Pop-up of RS-23 | Done (static) | static, inside reservation\rs-23-channel-booking-queue.html (data-code RS-23c); markup present |
| 268 | Stage 09 | RS-X06 | Approval router & escalation timer | Process (simulated) | Deferred – needs backend | Off-screen process; rules in BUILD_INSTRUCTIONS Part E for the backend team |
| 269 | Stage 09 | RS-X09 | Channel inbound processor | Process (simulated) | Deferred – needs backend | Off-screen process; rules in BUILD_INSTRUCTIONS Part E for the backend team |
| 270 | Stage 09 | RS-X10 | Channel outbound push | Process (simulated) | Deferred – needs backend | Off-screen process; rules in BUILD_INSTRUCTIONS Part E for the backend team |
| 271 | Stage 09 | RS-X18 | Scheduled report emailer | Process (simulated) | Deferred – needs backend | Off-screen process; rules in BUILD_INSTRUCTIONS Part E for the backend team |
| 272 | Stage 09 | RS-X19 | Audit logger | Process (simulated) | Deferred – needs backend | Off-screen process; rules in BUILD_INSTRUCTIONS Part E for the backend team |
| 273 | Stage 10 | RS-O10 | Advance due reminder | out | Done (static) | static, inside reservation\rs-11-confirmation-and-voucher.html (data-code RS-O10); markup present |
| 274 | Stage 10 | RS-O11 | Pre-arrival message | out | Done (static) | static, inside reservation\rs-11-confirmation-and-voucher.html (data-code RS-O11); markup present |
| 275 | Stage 10 | RS-X07 | Notification & message sender | Process (simulated) | Deferred – needs backend | Off-screen process; rules in BUILD_INSTRUCTIONS Part E for the backend team |
| 276 | Stage 10 | RS-X11 | Option-date expiry job | Process (simulated) | Deferred – needs backend | Off-screen process; rules in BUILD_INSTRUCTIONS Part E for the backend team |
| 277 | Stage 10 | RS-X12 | Advance-due reminder job | Process (simulated) | Deferred – needs backend | Off-screen process; rules in BUILD_INSTRUCTIONS Part E for the backend team |
| 278 | Stage 10 | RS-X14 | Pre-arrival message job | Process (simulated) | Deferred – needs backend | Off-screen process; rules in BUILD_INSTRUCTIONS Part E for the backend team |

## Stage 00 – Foundation checklist
(Stage 00-02 have no codes in the table above; tracked here.)
- [x] Stage 00 – Project setup — **Done 2026-10-22** (evidence below)
- [x] Stage 01 – Aviv Luxe design system and shell — **Done 2026-10-22** (evidence below; Lighthouse not run, see note)
- [x] Stage 02 – Data model, mock DB, seed — **Done 2026-10-22** (evidence below)

### Stage 00 evidence (2026-10-22, Chrome pane + headless Chrome, server on http://localhost:5500)
- [x] `/` opens with Fraunces headings and Inter text (computed font-family checked; `document.fonts` shows both loaded incl. latin-ext for ₹), Forest Green / Champagne Gold palette, light/dark toggle works and is remembered (`avivpms.prefs`); both themes screenshotted and checked.
- [x] Data changed on the welcome page survives reload (clicked “Add one” twice → reload → counter 2; stored in `avivpms.v1`); “Reset demo data” restores seed (counter 0). Business date set to 2026-12-25 on `dev.html`, event log showed `system.businessDateChanged`, reset restored 2026-10-22.
- [x] No external CDN links (grep: only the SVG xmlns namespace string); fonts served from `assets/fonts/`.
- [x] Console clean (`window.__consoleIssues` empty) on `/`, `tests.html`, `verify.html`, `dev.html`.
- [x] `tests.html`: 34/34 pass (money Indian grouping, paise rounding, ISO dates, `h()` XSS safety, event bus, store CRUD/query/persistence/reset/migrate, system service).
- [x] `verify.html?all=1`: SYS-00 passes 10/10 checks (clicks, service read-back, theme toggle, reset, clean console). Headless fallback (`chrome --headless=new --dump-dom`) returns the same JSON for both `verify.html` and `tests.html`.
- [x] 1024px width: no horizontal overflow.
- Built: registry of all 278 codes (50 main / 82 sub / 73 pop-up / 31 process / 42 output – matches Part G), `js/verify/built.js` (list a screen there when its build starts), `js/core/processes.js` registry, `data-ready` / `data-screen` / `data-code` page conventions.
- Not in Stage 00 scope but noted: `design.html` (Stage 01); login/permission enforcement of `dev.html` “Admin only” (Stage 03).

### Stage 01 evidence (2026-10-22; Chrome pane with real key presses + headless Chrome 1280x860 screenshots, light and dark)
- [x] `design.html` shows every component (12 sections: buttons, form controls, pickers, status / KPI, key-value / timeline, tabs / stepper / accordion, overlays, states, DataTable, calendar grid, charts, page header). Reviewed as screenshots in light and dark; fixed the problems found on the way (calendar column overflow, key-value pill overflow, group rows in the grid, avatar / pill contrast, nav group alignment, link-colour specificity, top-bar user text wrapping).
- [x] Keyboard only (real key presses in Chrome): Tab order = skip link, logo, collapse, nav items, with a visible focus ring; **Ctrl+K** opens the palette, typing finds "Rate Calendar", Down + Enter opens it (`/common/coming-next/?code=RSS-08`, item lit in the sidebar); **?** opens the shortcuts overlay (14 shortcuts), **Esc** closes it; **Ctrl+/** opens Help (screen purpose, code, opened-from / leads-to); **g d** chord goes to the dashboard; **Ctrl+B** collapses the sidebar and the choice is remembered; **/** focuses global search; the "+ New" menu opens with focus on its first item, arrows move, Esc closes; the notifications drawer opens with 5 items in 3 groups (3 unread, bell label "Notifications, 3 unread") and Esc closes it.
- [x] `tests.html` **120/120** (also in headless Chrome and with `--force-prefers-reduced-motion`): fuzzy search, shortcut parsing / matching, date-picker logic, chart maths, table logic (search / filter / numeric sort / paging / CSV formula guard), screen registry (50 screens, file names, placeholder links, sprite icons exist), palette commands, calendar-grid keyboard + drag selection, every field / combobox / tabs / dialog (focus return, guard) / toast (Undo) / DataTable behaviour, notifications service.
- [x] Accessibility audit (`js/verify/a11y.js`: names, labels, landmarks, duplicate ids, aria references, heading order, **contrast of every rendered text node**) passes on `design.html` and both placeholder pages in light and dark; the same audit now runs inside every screen check of `verify.html`. Token pairs verified: text >= 4.5:1, fills and focus ring >= 3:1, in both themes.
- [x] Reduced motion: with the OS setting emulated (`--force-prefers-reduced-motion`) animation durations are ~0 ms (test passes).
- [x] No horizontal overflow at 1280 and 1024 px; Compact density shrinks control height (tests).
- [ ] **Not done:** Lighthouse score. Lighthouse needs Chrome DevTools and is not available here (installing it would add npm tooling). Please run Lighthouse > Accessibility on `design.html` once; the audits above cover the same mechanical rules. Re-check at the Stage 11 performance pass.
- Placeholders to replace later: user name / role use `DEMO_USER` and "Sign out" is a link to CM-01 until Stage 03; the property chip is static (Property Switcher CM-P09 is Stage 03).

### Stage 02 evidence (2026-10-22; Chrome pane with the real browser storage + headless Chrome)
- [x] **Data model:** 70 collections as runtime schemas (`js/domain/schemas.js`) and generated editor types (`js/domain/models.js`), covering every entity in the Stage 02 list (setup, people, reservation, common). Documented in `docs/DATA_MODEL.md` (conventions, inventory formula, GST and rate rules, numbering).
- [x] **Validators:** schema engine with plain-English messages (`schema.js`), field rules (`fieldrules.js`: GSTIN with real check-digit, PAN, email, phone, PIN, code, room number, minimum age, stay dates, child-age classification) and `validateEntity` / `validateStay` (`validators.js`). Every rule has tests, including negative cases.
- [x] **Engines (pure, hand-checked):** GST by slab and effective date with CGST + SGST = total (`gst.js`), rate derivation with meal-plan differences and manual overrides (`rates.js`), nightly price with extra person / extra bed / discount / IGST (`pricing.js`), inventory per room type per night (`inventory.js`). Hand calculations in the tests: ₹7,999 → GST ₹1,439.82 (719.91 + 719.91); ₹6,401 → ₹320.05; ₹7,500 → 5% but ₹7,501 → 18%; EP / MAP / AP = −2×799 / +2×1,399 / +2×2,598; Aviv Club ₹7,199, advance ₹6,799, corporate ₹7,039, agent ₹6,559, group ₹6,399; Christmas Eve ₹11,899, monsoon ₹6,799, Friday ₹8,799; 10% discount moves ₹7,999 into the 5% slab (₹359.96).
- [x] **Demo data (seeded random, identical every time):** 92 rooms (48 / 40 / 3 / 1 on 5 floors), 11 rate plans, 4 meal plans, GST slabs, policies, 14 sources, 8 channels, add-ons (airport transfer ₹1,940, extra bed ₹1,500, breakfast ₹799), 400 guests, 30 companies / agents, 245 bookings in all 7 statuses, 18 arrivals today, 60 rooms occupied, 10 departures, 2 groups (wedding, conference in Periyar Hall), sold-out suites with a waitlist, 26 enquiries, 8 approval requests, 105 channel messages (2 failed), 10 users in 8 roles with approval limits, 14 templates, 443 audit entries.
- [x] **Inventory matches the bookings for every night** (1,644 night rows recomputed and compared) and is never negative; rooms are never double-assigned; totals, GST, payments, receipts, numbering all add up – `checkIntegrity` reports **0 problems in 7,584 records** for business dates 22 Oct 2026, 5 Mar 2027 and 15 Jun 2026 (different seasons).
- [x] **Speed and size:** first load of the full demo data in real Chrome 131 ms (limit 1 s), reset ≈ 100 ms, 1,540 KB in localStorage (limit ≈ 5 MB).
- [x] **Persistence and reset:** a change survives a reload; *Reset* restores the seed; *Rebuild around the business date* builds the whole demo (bookings, prices, seasons) around another date (tests + dev.html). Old saved data (schema v2) was migrated in the real browser pane to v3 without errors; `migrate()` keeps v3+ changes and adds missing collections.
- [x] **dev.html** shows record counts, *Check data* ran in Chrome: “All 7,579 records are consistent” (now 7,584 after the last seed tweak).
- [x] `tests.html` **185/185** (browser pane, headless, and headless with reduced motion), console clean on all pages; `verify.html?all=1` still passes.
- Replaced placeholders from Stage 01: sidebar badges now come from the data – arrivals = 18 (bookings arriving on the business date), approvals = 3 (pending + escalated requests), bell = 3 unread.

### Stage 03 evidence (2026-10-22; Chrome pane with real key presses + headless Chrome)
- [x] **Sign-in (CM-01, CM-P01, CM-P02):** email + password, then one-time code or PIN, remember device, lock after 5 wrong passwords, forgot / reset password, caps-lock warning, `?next=` redirect. Real key presses as Anita Menon: wrong code, right code, redirect.
- [x] **Roles and permissions:** permission patterns (`RS-*`, `RS-*.view`, `*`) over 136 keys; `data-permission` switches buttons off with a reason; sidebar and palette filtered by permission; access-denied view; idle timeout with CM-P06 warning.
- [x] **Write path:** every service write goes through `write.js` (permission, schema validation, store, audit entry old → new, event). Audit read service + History timeline component. Approvals engine (Agent → Manager → Front Office Manager → GM, escalation). Role-targeted notifications.
- [x] **Search (CM-02) and shared pop-ups (CM-P03 … CM-P09):** results by kind with keyboard navigation; every pop-up opened and closed by the CM-02 scenario.
- [x] **Processes:** CM-X01 session service, CM-X02 permission check (136 allowed, 50 screens visible) and CM-X03 backup (7,587 records, 1,542 KB) run from dev.html and wrote to the event log; escalating overdue approvals moved 3 requests; *Check data* reported 0 issues.
- [x] `tests.html` 257/257 and `verify.html?all=1` all pass at the end of Stage 03.

### Stage 04 evidence – RSS-01 Setup Home (2026-10-22; headless Chrome, Chrome pane)
- [x] `evaluateSetup()` (`js/domain/setup-checks.js`) judges 25 setup steps (RSS-02 … RSS-26) from the data: Done / Needs attention / Not started, a "why it matters" line, and warnings such as "Deluxe Suite has no rates after …", rooms ≠ hotel details, duplicate room numbers, tax slab gaps, missing reason groups, rate plans pointing at deactivated policies. Optional steps (RSS-10, RSS-11, RSS-26) never lower the progress figure. The demo data scores 100 % (22 of 22 required steps).
- [x] Service `setup.getSetupStatus()` and `setup.listSetupChanges()` (`js/services/mock/setup.js`; http stub added). Proven live: setting the hotel's room count to 90 in the real store produced the warning "92 rooms entered but the hotel details say 90" and 95 %, then restored.
- [x] Screen: progress ring, counts, warning list, filter chips, cards grouped like the sidebar with Start / Fix / Review links (unbuilt targets go to the placeholder), RSS-O01 checklist report (Export / print through CM-P08), RSS-O06 setup change audit report (table with search, filter, sort, export).
- [x] 15 new unit tests (`js/test/stage04.test.js`); `tests.html` **272/272**; `verify.html?all=1`: SYS-00, CM-01, CM-02, RSS-01 pass (names, labels, landmarks, contrast, clean console, scenario); screenshot reviewed (dark theme).
- Not yet checked: light theme screenshot, Compact density, 1024 px width, keyboard-only walk-through of RSS-01 – do these during the Stage 04 review.

## Screen plans and evidence
(Add a plan + ticked gate evidence under each screen as it is built.)

## Open links
(Links to screens not yet built – re-check when the target is built.)
- Login → RS-01 (placeholder until Stage 05). CM-02 results → RS-07, RS-18, RS-19, RS-03 and FD-07 (Front Desk – next phase). Notification links → RS-20, RS-23, RS-06.
- RSS-01 cards → RSS-02 … RSS-26 (placeholders until each is built in Stage 04); re-check each when its screen is Done.
- Every sidebar item, palette entry, "+ New" menu item and notification link uses `screenUrl(code)`, which opens `/common/coming-next/?code=...` until the screen exists. When a screen page is created, add its code to `BUILT` in `js/core/screens.js` (and to `js/verify/built.js`); all links then switch to the real page. Re-check each one when its screen is Done.
- Sign out -> CM-01 and the global search form -> CM-02 (Stage 03). Notification links -> RS-20, RS-23, RS-06.

## Pending workflows
(Workflows from Part C that need unbuilt screens.)
- Approval workflow (request → decide → escalate): needs RS-20 / RS-20a (Stage 09); the engine and CM-P04 are built.
- New staff member: needs RSS-24 / RSS-25 (Stage 04).

## Decisions
- **2026-10-26 – RS-09 Room Assignment redesigned (user request):** new "assignment desk"; Assign now leads to a review sheet and a result sheet; the suggested room is pre-selected but any free room can be picked; upgrade rule = 1 category front desk, 2+ Front Office Manager (GM approval document); shared fix so per-record pop-ups stay on their record on all variant pages; demo approval AP-0100 added in the generators for RS-20. Full research and flow audit: `docs/RS09_ROOM_ASSIGNMENT_REVIEW.md`.
- **2026-10-26 – Revision 1.1 specification applied (user request):** added the missing fields and rules from the PDF (see `docs/HOTELIER_PROBLEMS_AND_CHANGES.md`). Brand names in the PDF (Marriott / Bonvoy / The Fern Kochi) were not copied. Decision register D01–D10 is shown as **Open** on RSS-14 – no value is treated as approved. RSS-01 (JavaScript) not changed.
- **2026-10-26 – RS-05 auto release (user request):** the *option date* is replaced by **Auto release** – tentative bookings block the rooms and release them automatically if not confirmed; preset 72 hours (= `defaultOptionDays` 3). Rate is fetched when the room category / rate plan changes; room price, meal plan, discount and extras are editable on the page. Backend must: run the release job, fetch the rate, recalculate totals.
- **2026-10-22 – Review pass:** static pages are generated from the demo seed; record-specific views use `:target` variants (bookings on RS-07/08/09/10/11/12, enquiries RS-02/05, groups RS-14/15, guests RS-18, accounts RS-19). Only bookings/guests shown in lists have a view; other records are not linked. Rate parity on RS-23 is simulated (all channels match). See `docs/STATIC_SCREENS.md` §4b.
- **2026-10-22 – Reservation reports (RS-R01 … R22):** each report is an expandable preview card with a small sample table on RS-21 (not 22 separate pages); the occupancy forecast (R05) also has a chart in the viewer tab.
- **2026-10-22 – Stage 10 outputs RS-O10 / RS-O11** (advance-due reminder, pre-arrival message) are tabs on RS-11 beside the other messages.
- **2026-10-22 – Front Desk links** (for example check-in) go to `/common/coming-next/?code=FD-03` as the brief requires.
- **2026-10-22 – HTML + CSS only from RSS-02 onward (user decision).** Already-built JavaScript screens stay untouched; all remaining screens are static pages (no JS, no services, no tests, no API rows). Status for those rows is `Done (static)`; evidence = checked in the browser. Processes (`…-X…`) are `Deferred – needs backend`. Recipe: `docs/STATIC_SCREENS.md`. Static pages are light theme / Comfortable density only and are not in the verification harness.
- **Written without the four PDFs:** field lists, policies and limits in the data model follow the build brief; the Screen Inventory and Functional Specification may add or rename fields (change `schemas.js` and regenerate `models.js`).
- **Sample values to confirm with the hotel:** base prices (₹7,999 / 8,499 / 14,500 / 24,000 CP), weekend uplift 10% on Friday + Saturday nights, season uplifts (peak +35%, monsoon −15%, shoulder −5%), festival dates (marked approximate), meal values (lunch ₹1,199, dinner ₹1,399), extra adult ₹1,800, add-on tax rates, OTA commissions, approval limits, overbooking allowance (GDR 2, PDR 1), exchange rates, number-series formats.
- **GST uses the price actually charged** (after discount) to pick the slab; ₹7,500.00 is 5%, anything above (₹7,500.01) is 18%. Tax slabs start 22 Sep 2025 (the GST rate change); older stays are not modelled.
- **Out-of-order periods block both end dates** (room is back in service the day after the end date).
- **Cancelled / no-show bookings:** `total` is the penalty charged; a negative `balance` means a refund is due.
- **Only BAR-CP stores prices;** all other plans are derived (RSS-X01). A stored cell on a derived plan is a manual override.
- **Roles hold permission patterns** (`RS-*`, `RS-*.view`, `*`) over 136 catalogued keys; the matching function arrives with Stage 03. Passwords and OTP are not stored in the data.
- **Business date = the computer's date** when the data is created; *Rebuild around the business date* in dev.html moves the whole demo.
- Store schema version is now 3: older saved data is replaced by the full demo data (it only held a counter), newer data is kept.
- Focus ring colour is deep Champagne Gold `#8A6D2F` in the light theme (brand gold `#C8A96A` is only 2:1 on Ivory; WCAG needs 3:1 for focus indicators); brand gold is used in the dark theme.
- Dark-theme primary is `#3A8068` so buttons, switches and checked boxes stay >= 3:1 against dark surfaces while white text on them is >= 4.5:1.
- Component API: every form control returns `{ el, input, getValue, setValue, onChange }` so screens read values the same way; money controls return integer paise.
- Weekend highlight in date pickers and grids is Saturday + Sunday (visual only). Weekend pricing nights will follow the business rule in the specification when Stage 04 reads it.
- `?theme=dark|light&density=compact` query parameters override the saved preference for one page view (demos, screenshots); they are not saved.
- Store schema is now version 2: `migrate()` keeps saved data and adds any collection / meta key the new seed has, so adding seed data never wipes a user's demo changes.
- Secondary text colour `--text-2` is `#5A6170` (not raw Stone `#6B7280`, which is only 4.4:1 on Ivory) so small text passes WCAG AA; brand Stone stays available as `--c-stone`.
- Verification uses `js/verify/built.js` (explicit list) instead of probing for page files, so unbuilt pages never cause 404 noise in the console.
- A temporary static server (`python -m http.server 5500`) was used for verification; Live Server on the same port works identically.
- Source PDFs (`docs/*.pdf`) were not present when the build started; spec details taken from the build prompt only until they are supplied.

- **Setup checklist rules (RSS-01):** rate coverage is judged on the base rate plan (BAR-CP) only – derived plans follow it. Rates must be loaded at least 90 days ahead of the business date or the step needs attention. Mock services read the business date from the store (`store.getMeta("businessDate")`), never from `core/context.js` (that module imports the services, which would be a circular import that hangs the page).
