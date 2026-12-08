# TXS build tracker – Tax Setup

HTML + CSS only. Kit: `../live screens_ARCHIVE/txs-builders-2026-11-03/` (txs_lib.py = the ACS kit with TXS screens, build_txs.py, add_setup_nav.py, write_docs.py).

| Code | Name | Kind | Page | Status | Evidence |
|---|---|---|---|---|---|
| TXS-01 | GST Registrations | Main screen | tax-setup/txs-01-gst-registrations/ | Done | GSTIN 32AACCE1226H1Z9 with legal / trade name, state code, type Regular, e-invoice toggle; Add #added (Karnataka sales office), Save #saved. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 9 / 9 PASS (docs/checks/txs-flows.txt), overflow audit 360 – 2560 px 0 problems, theme audit 0 problems |
| TXS-02 | Tax Classes & Rates | Main screen | tax-setup/txs-02-tax-classes-and-rates/ | Done | 11 classes, 13 rate rows in all 4 statuses (Draft / Confirmed / Active / Superseded) with views; Add rate row #added, Add class #class-added, Confirm (#cf-5 → #confirmed), Save. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 9 / 9 PASS (docs/checks/txs-flows.txt), overflow audit 360 – 2560 px 0 problems, theme audit 0 problems |
| TXS-03 | HSN / SAC Codes | Main screen | tax-setup/txs-03-hsn-sac-codes/ | Done | 11 SAC codes with tax class and the FDS-08 charge codes, 14 HSN groups with STS-01 items; Add #added, Save. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 9 / 9 PASS (docs/checks/txs-flows.txt), overflow audit 360 – 2560 px 0 problems, theme audit 0 problems |
| TXS-04 | Tax Rules | Main screen | tax-setup/txs-04-tax-rules/ | Done | room tariff slabs, restaurant-in-hotel rule, place of supply (display), blocked credits, RCM services, practitioner confirmation required; Save. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 9 / 9 PASS (docs/checks/txs-flows.txt), overflow audit 360 – 2560 px 0 problems, theme audit 0 problems |
| TXS-05 | E-invoice Settings | Main screen | tax-setup/txs-05-e-invoice-settings/ | Done | provider and IRP, credentials (password fields, never shown), applies to B2B / notes, test mode on; Test connection #tested, Save. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 9 / 9 PASS (docs/checks/txs-flows.txt), overflow audit 360 – 2560 px 0 problems, theme audit 0 problems |
| TXS-06 | TDS / TCS Sections | Main screen | tax-setup/txs-06-tds-tcs-sections/ | Done | 192, 194C, 194J, 194I, 194H, 194Q, 194O with rates and thresholds, no-PAN 20 %, 3 lower-deduction certificates; Add #added, Save. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 9 / 9 PASS (docs/checks/txs-flows.txt), overflow audit 360 – 2560 px 0 problems, theme audit 0 problems |
| TXS-07 | Compliance Calendar | Main screen | tax-setup/txs-07-compliance-calendar/ | Done | GSTR-1, GSTR-3B, TDS payment, 24Q / 26Q, Form 16A, GSTR-9 / 9C with next due, reminder days, owner; Add #added, Save. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 9 / 9 PASS (docs/checks/txs-flows.txt), overflow audit 360 – 2560 px 0 problems, theme audit 0 problems |
| TXS-X01 | Rate switch | Background process | system notes TXS-02 / TXS-04 | Done | Spa and wellness confirmed row becomes Active on 01-11-2026; superseded row of 22-09-2025 shown. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 9 / 9 PASS (docs/checks/txs-flows.txt), overflow audit 360 – 2560 px 0 problems, theme audit 0 problems |
| TXS-X02 | Setup audit logger | Background process | audit panel on every TXS page | Done | old → new values. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 9 / 9 PASS (docs/checks/txs-flows.txt), overflow audit 360 – 2560 px 0 problems, theme audit 0 problems |
| TXS-O01 | Tax configuration summary | Output | tax-setup/txs-o01-tax-configuration-summary/ | Done | classes and rates, SAC / HSN, rules, TDS, three signature lines; Record sign-off #signed, Export. 2026-11-03 built; links 0 broken, anchors 0 bad, flows 9 / 9 PASS (docs/checks/txs-flows.txt), overflow audit 360 – 2560 px 0 problems, theme audit 0 problems |

## Open links
None inside TXS. Tax & Compliance (TX) uses these settings and is built next; AC-10's GST / TDS check still points to the coming-next page `#TX-R07`.

## Decisions
- Sidebar: one item "Tax Setup" in the Setup group (after General Ledger Setup) opening TXS-01, plus the section strip on every TXS page (same as the other setup modules).
- Tax classes, SAC codes and charge-code mapping are taken from Charge Codes (FDS-08); HSN codes and goods rates from the Stores item master (STS-01); TDS sections and rates match the Finance bills (194Q 0.1 %, 194C 1 / 2 %, 194J 10 %).
- Rates follow CLAUDE.md (rooms up to ₹7,500 – 5 %, above – 18 %; restaurant 5 %; banquets, laundry, other services 18 %; liquor outside GST) and are marked *to confirm* as the GM approval asks. The rooms 12 % → 5 % change from 22-09-2025 is shown as the Superseded / Active pair (BR-02).
- The legal entity name is blank in Hotel Details (RSS-02), so the registration shows "The Aviv Kochi (legal entity to confirm in Hotel Details)".
- Credentials are password inputs with placeholders only – no value is stored in the page.
- Practitioner: K. Raghavan & Co. (demo name).

## Design issues
None open.
