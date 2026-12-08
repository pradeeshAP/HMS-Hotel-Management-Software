# OWS demo data – Owner App & Multi-property Setup (2026-11-03)

Business date Thu 22 Oct 2026. Set by the Group Head **Ms. Revathi Krishnan** (COO, Aviv Hotels) and the administrator **Rohit Das** (System administrator, EMP-1018). Kochi GM Vikram Nair, Financial Controller Lakshmi Iyer. Source of every value: `../live screens_ARCHIVE/ows-builders-2026-11-03/ows_data.py`.

## Properties (owned by Super Admin – AD, prompt 45; OWS only reads them)
| Code | Property | State | Rooms | Status |
|---|---|---|---|---|
| ZKC | The Aviv Kochi (this property) | Kerala | 92 | Live |
| ZMN | The Aviv Munnar | Kerala | 48 | Live |
| ZAL | The Aviv Alleppey Backwaters | Kerala | 36 | Live |
| ZCB | The Aviv Coimbatore | Tamil Nadu | 64 | Live |
| ZTV | The Aviv Thiruvananthapuram | Kerala | 120 | Pre-opening (opens 01-03-2027) |

## Property groups (OWS-01) – 8 groups
G-01 Aviv Hotels (Brand, all 5) · G-02 Kerala region (Region, parent G-01: ZKC ZMN ZAL ZTV) · G-03 Tamil Nadu region (Region, parent G-01: ZCB) · G-04 Varghese family holdings (Owner group: ZKC ZMN) · G-05 Kurian leisure (Owner group: ZMN ZAL) · G-06 City business hotels (Cluster, parent G-01: ZKC ZCB ZTV) · G-07 Leisure resorts (Cluster, parent G-01: ZMN ZAL) · G-08 Cochin city cluster (Cluster: ZKC – **Inactive** since 01-04-2026, replaced by G-06).
After-state of **Add**: G-09 Subramaniam holdings (Owner group, parent – none: ZCB) highlighted + toast.

## Owner and group users (OWS-02) – 10 users, lifecycle Active ↔ Suspended
| User | Role | Access | Device | Status |
|---|---|---|---|---|
| Mr. T. K. Varghese | Owner | G-04 Varghese family holdings | iPhone 15 · registered 12-04-2026 | Active |
| Mrs. Annie Varghese | Owner | ZKC | Samsung Galaxy S24 · 12-04-2026 | Active |
| Mr. Jacob Varghese | Owner | G-04 | Google Pixel 8 · 03-06-2026 | Active |
| Mr. Mathew Kurian | Owner | G-05 Kurian leisure | iPhone 13 · 20-05-2026 | Active |
| Mr. Arvind Subramaniam | Owner | ZCB | OnePlus 12 · 08-08-2026 | Active |
| Ms. Revathi Krishnan | Group Head | G-01 Aviv Hotels | iPhone 14 + iPad Air · 02-04-2026 | Active |
| Mr. Harish Shenoy | Group Finance | G-01 | iPad Pro · 02-04-2026 | Active |
| Ms. Fathima Rasheed | Group Finance | G-02 Kerala region | not registered – invitation sent 20-10-2026 | Active |
| Mr. Prakash Nambiar | Group Head | G-02 | Samsung Galaxy S23 – unregistered on suspension | Suspended (left the group 30-09-2026) |
| Mr. K. Raghavan | Group Finance | ZKC (owner's accounts desk) | phone reported lost 18-10-2026 | Suspended |
After-states: **Add** → Mr. Rohan Varghese, Owner, G-04, invitation sent · **Suspend** Mrs. Annie Varghese → Suspended toast · **Reactivate** Mr. K. Raghavan → Active, asked to register the new phone.

## Owner approvals (OWS-03) – after the GM, from DAS-01 approval types
AT-10 capital purchase requisition above ₹5,00,000 (GM approval doc) · AT-11 purchase order above ₹10,00,000 · AT-09 write-off above ₹1,00,000 (GM approval doc) · AT-12 payment batch above ₹25,00,000 · AT-22 stock write-off above ₹2,00,000 · AT-03 complimentary nights more than 5 · annual budget **always** (GM approval doc) · revised budget **always** · AT-15 rate change – never · AT-17 salary advance – never.
Example: PR-2026-00412 combi oven ₹6,85,000 (DA AR-2026-0479) goes to Mr. T. K. Varghese after the GM approves it. Respond within 48 h, then a reminder; no auto-approval.
**Owner alerts** (10): occupancy below 55 % a day · rooms revenue MTD below 95 % of budget · bank and cash below ₹25,00,000 · receivables over 90 days above ₹5,00,000 · guest score below 4.2 · approval waiting more than 48 h · critical incident (immediate) · statutory payment due in 3 days unpaid · night audit not closed by 06:00 · payroll above budget by 5 % (Off).
**Daily summary time** 08:00 (default), weekly summary Monday 09:00.

## App content (OWS-04)
KPI tiles in order: 1 Occupancy 71.4 % · 2 ADR ₹8,412 · 3 RevPAR ₹6,009 · 4 Revenue ₹16,73,066 · 5 Collections ₹4,12,380 · 6 Outstanding ₹21,36,550 · 7 Cash & bank ₹59,82,430 (21 Oct, from AN-03 / FN-01). Not shown: GOP %, F&B revenue, payroll %, guest score, pickup.
Pack visibility: MIS pack, budget, audit reports, documents – all on; audit reports only for Owner and Group Finance.
Branding: logo `aviv-owner-logo.svg`, app name "Aviv Owner", brand colour Forest Green, accent Champagne Gold, light theme.
After-state of **Add**: tile 8 Guest score 4.6 / 5.

## Sharing & consolidation (OWS-05)
Guest profiles Off (needs a privacy notice and consent text in guest documents – BR-01) · company accounts / contracts On within G-01 · blacklist On within G-01 · rates overview (read-only) On within G-02. Consolidation currency INR, financial year April – March, inter-property transactions eliminated. Include properties: ZKC ZMN ZAL ZCB yes, ZTV no (pre-opening, from 01-03-2027).
After-state of **Add**: sharing rule "Rates overview – Tamil Nadu region" added.

## Setup audit log (OWS-X01)
Every save writes user, time, old → new; shown in the "System – setup audit logger" panel on each screen.
