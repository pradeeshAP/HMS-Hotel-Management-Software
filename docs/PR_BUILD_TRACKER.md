# PR build tracker – Purchase Module (HTML + CSS only)

> Brief: `docs/PR_BUILD_INSTRUCTIONS.md` · Spec: `docs/spec-text/pr_*.txt` · Demo: `docs/PR_DEMO_DATA.md` · Flows: `docs/checks/pr-flows.txt` · Kit: `../live screens_ARCHIVE/pr-builders-2026-11-02/`.

**Last updated:** 2026-11-02

## Tracker

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| PR-01 | Purchase Dashboard | Main screen | purchase/pr-01-purchase-dashboard/ | Done | 2026-11-02 checked at 1440 / 1280 / 1024 / 768 / 390 px; overflow audit 360 – 2560 px 0 problems; links and anchors 0 broken; flows pass: five figures (4 approvals pending, 2 PRs to process, 2 POs due / overdue, ₹9,87,300 spend, 3 price alerts), approvals by approver and age, PRs to process with Create PO / Send RFQ, deliveries with Reminder, spend by department, price alerts. |
| PR-02 | Purchase Requisitions | Main screen | purchase/pr-02-purchase-requisitions/ | Done | 2026-11-02 checked at 1440 / 1280 / 1024 / 768 / 390 px; overflow audit 360 – 2560 px 0 problems; links and anchors 0 broken; flows pass: 14 PRs in every status, views, search and filter, row selection → Create PO (PR-07) or Send RFQ (PR-05), New / Open → PR-03, after-state #added (PR-2026-00418). |
| PR-03 | Purchase Requisition | Main screen | purchase/pr-03-purchase-requisition/ (index = new, pr-2026-00nnn.html = one per PR, 15 pages) | Done | 2026-11-02 checked at 1440 / 1280 / 1024 / 768 / 390 px; overflow audit 360 – 2560 px 0 problems; links and anchors 0 broken; flows pass: header, lines with stock / last rate / estimated rate / account, budget check, approval path and history; Save draft, Submit, Cancel, Copy with after-states; form locked after submit. |
| PR-04 | My Approvals | Main screen (mobile first) | purchase/pr-04-my-approvals/ | Done | 2026-11-02 checked at 1440 / 1280 / 1024 / 768 / 390 px; overflow audit 360 – 2560 px 0 problems; links and anchors 0 broken; flows pass: 4 documents for the Financial Controller and GM (views), cards with budget flag, age, lines / last rates / history; Approve #ok-…, Approve with change #chg-… (reduce only, note), Reject / Send back pop-up #rj-… → #rjd-… / #sb-…. |
| PR-P01 | Reject / Send Back | Pop-up | purchase/pr-04-my-approvals/#rj-00417 (one per document) | Done | 2026-11-02 checked at 1440 / 1280 / 1024 / 768 / 390 px; overflow audit 360 – 2560 px 0 problems; links and anchors 0 broken; flows pass: comment required; Reject and Send back are the two confirm buttons (see Decisions). |
| PR-05 | Quotations & Comparison | Main screen | purchase/pr-05-quotations-and-comparison/ | Done | 2026-11-02 checked at 1440 / 1280 / 1024 / 768 / 390 px; overflow audit 360 – 2560 px 0 problems; links and anchors 0 broken; flows pass: RFQ-2026-00096: vendors (minimum 3 above ₹50,000), due date, quote grid, landed cost with the lowest highlighted, reason when not the lowest, Send RFQ → PR-O01, Enter quotes #quotes-saved, Select and create PO → PO-2026-00312; recent RFQs. |
| PR-06 | Purchase Orders | Main screen | purchase/pr-06-purchase-orders/ | Done | 2026-11-02 checked at 1440 / 1280 / 1024 / 768 / 390 px; overflow audit 360 – 2560 px 0 problems; links and anchors 0 broken; flows pass: 16 POs in every status, views incl. Due / overdue, received and billed progress, Reminder #rem-…, New PO / Open → PR-07, after-state #added (PO-2026-00312). |
| PR-07 | Purchase Order | Main screen | purchase/pr-07-purchase-order/ (index = new, po-2026-00nnn.html = one per PO, 17 pages) | Done | 2026-11-02 checked at 1440 / 1280 / 1024 / 768 / 390 px; overflow audit 360 – 2560 px 0 problems; links and anchors 0 broken; flows pass: header with vendor GSTIN / state, lines with HSN, price check (PR-X03) and CGST + SGST / IGST, totals with round-off, terms, approval path, delivery and bill progress; Submit, Send to vendor, Amend, Short-close / cancel, Reminder after-states. |
| PR-P02 | PO Amendment | Pop-up | purchase/pr-07-purchase-order/po-2026-00307.html#pr-p02 (on every approved / ordered PO) | Done | 2026-11-02 checked at 1440 / 1280 / 1024 / 768 / 390 px; overflow audit 360 – 2560 px 0 problems; links and anchors 0 broken; flows pass: old → new quantity and rate per line, delivery date, terms, reason; Submit → #amended (amendment /A1). |
| PR-08 | Rate Contracts | Main screen | purchase/pr-08-rate-contracts/ | Done | 2026-11-02 checked at 1440 / 1280 / 1024 / 768 / 390 px; overflow audit 360 – 2560 px 0 problems; links and anchors 0 broken; flows pass: 6 contracts (5 active, 1 expired) with item rates, approval, Compare market #cmp-…, Renew #ren-…, New contract → #added (RC-2026-014). |
| PR-09 | Service Billing | Main screen | purchase/pr-09-service-billing/ | Done | 2026-11-02 checked at 1440 / 1280 / 1024 / 768 / 390 px; overflow audit 360 – 2560 px 0 problems; links and anchors 0 broken; flows pass: 5 service POs (2 certified, 1 work done, 1 open, 1 not started); completion certificate + amount certified + Certify → #cert-… (SR-2026-0042). |
| PR-10 | PR / MR / PO Status | Main screen | purchase/pr-10-pr-mr-po-status/ | Done | 2026-11-02 checked at 1440 / 1280 / 1024 / 768 / 390 px; overflow audit 360 – 2560 px 0 problems; links and anchors 0 broken; flows pass: 25 document chains MR → PR → RFQ → PO → GRN → Bill → Payment, views, links to PR-03 / PR-07 and Stores / Payables placeholders. |
| PR-11 | Purchase Analysis | Main screen | purchase/pr-11-purchase-analysis/ | Done | 2026-11-02 checked at 1440 / 1280 / 1024 / 768 / 390 px; overflow audit 360 – 2560 px 0 problems; links and anchors 0 broken; flows pass: 7 report cards with period and Run → PR-R01 … PR-R07. |
| PR-X01 | Approval router | Background process | System notes on PR-01, 02, 03, 04, 07, 08 | Done | 2026-11-02 checked at 1440 / 1280 / 1024 / 768 / 390 px; overflow audit 360 – 2560 px 0 problems; links and anchors 0 broken; flows pass: static equivalent – approval path, escalation after 24 h, overdue flags. |
| PR-X02 | Budget check | Background process | PR-03 budget card, PR-04 budget flag, PR-05 note | Done | 2026-11-02 checked at 1440 / 1280 / 1024 / 768 / 390 px; overflow audit 360 – 2560 px 0 problems; links and anchors 0 broken; flows pass: static equivalent – budget vs used + committed; Kitchen over by ₹14,700 (warning). |
| PR-X03 | Price variance check | Background process | PR-01 alerts, PR-03 / PR-07 line flags | Done | 2026-11-02 checked at 1440 / 1280 / 1024 / 768 / 390 px; overflow audit 360 – 2560 px 0 problems; links and anchors 0 broken; flows pass: static equivalent – above 5 % flagged (brass burner +8.6 %, basmati +6 %, straws +22 %). |
| PR-X04 | Delivery follow-up | Background process | PR-01 deliveries, PR-06 reminders, PR-07 Reminder | Done | 2026-11-02 checked at 1440 / 1280 / 1024 / 768 / 390 px; overflow audit 360 – 2560 px 0 problems; links and anchors 0 broken; flows pass: static equivalent – reminders for POs due today (PO-2026-00308) and overdue (PO-2026-00301). |
| PR-X05 | Reorder PR generator | Background process | PR-02 / PR-03 (PR-2026-00406 draft by System at 06:00) | Done | 2026-11-02 checked at 1440 / 1280 / 1024 / 768 / 390 px; overflow audit 360 – 2560 px 0 problems; links and anchors 0 broken; flows pass: static equivalent – draft PR from Stores' reorder levels. |
| PR-O01 | Request for quotation | Output | purchase/pr-o01-request-for-quotation/ | Done | 2026-11-02 checked at 1440 / 1280 / 1024 / 768 / 390 px; overflow audit 360 – 2560 px 0 problems; links and anchors 0 broken; flows pass: RFQ-2026-00096 to three vendors; Email → #sent. |
| PR-O02 | Purchase order | Output | purchase/pr-o02-purchase-order/ (index = PO-2026-00311, one per PO) | Done | 2026-11-02 checked at 1440 / 1280 / 1024 / 768 / 390 px; overflow audit 360 – 2560 px 0 problems; links and anchors 0 broken; flows pass: vendor, deliver to, lines with tax, totals, terms, signatures; Send to vendor → #sent. |
| PR-O03 | Comparative statement | Output | purchase/pr-o03-comparative-statement/ | Done | 2026-11-02 checked at 1440 / 1280 / 1024 / 768 / 390 px; overflow audit 360 – 2560 px 0 problems; links and anchors 0 broken; flows pass: three quotes with landed cost, recommendation, signatures. |
| PR-R01 | Purchase register | Report | purchase/pr-r01-purchase-register/ | Done | 2026-11-02 checked at 1440 / 1280 / 1024 / 768 / 390 px; overflow audit 360 – 2560 px 0 problems; links and anchors 0 broken; flows pass: POs by vendor, category, department with totals. |
| PR-R02 | Pending PRs and POs | Report | purchase/pr-r02-pending-prs-and-pos/ | Done | 2026-11-02 checked at 1440 / 1280 / 1024 / 768 / 390 px; overflow audit 360 – 2560 px 0 problems; links and anchors 0 broken; flows pass: ageing buckets. |
| PR-R03 | Price trend | Report | purchase/pr-r03-price-trend/ | Done | 2026-11-02 checked at 1440 / 1280 / 1024 / 768 / 390 px; overflow audit 360 – 2560 px 0 problems; links and anchors 0 broken; flows pass: seven items, June – October. |
| PR-R04 | Vendor performance | Report | purchase/pr-r04-vendor-performance/ | Done | 2026-11-02 checked at 1440 / 1280 / 1024 / 768 / 390 px; overflow audit 360 – 2560 px 0 problems; links and anchors 0 broken; flows pass: on time, rejected, price vs contract, score. |
| PR-R05 | Spend vs budget | Report | purchase/pr-r05-spend-vs-budget/ | Done | 2026-11-02 checked at 1440 / 1280 / 1024 / 768 / 390 px; overflow audit 360 – 2560 px 0 problems; links and anchors 0 broken; flows pass: October by department. |
| PR-R06 | Approval turnaround | Report | purchase/pr-r06-approval-turnaround/ | Done | 2026-11-02 checked at 1440 / 1280 / 1024 / 768 / 390 px; overflow audit 360 – 2560 px 0 problems; links and anchors 0 broken; flows pass: average and longest per level. |
| PR-R07 | Rate contract compliance | Report | purchase/pr-r07-rate-contract-compliance/ | Done | 2026-11-02 checked at 1440 / 1280 / 1024 / 768 / 390 px; overflow audit 360 – 2560 px 0 problems; links and anchors 0 broken; flows pass: purchases off contract. |

## Open links

- Stores (ST): GRN (ST-03), Store Issue (ST-04), reorder / material requisitions (ST-02) open the “coming next” placeholders in `housekeeping-setup/coming-next/` (#ST-03, #ST-02, #ST-04).
- Payables (FN): bills, payments and advances open `coming-next/#FN-AP`.
- MIS & Budgeting (MS) and Dashboards & Approvals (DA): the budget figures are static; approvals are decided on PR-04 until DA-03 exists.

## Workflow runs (Part F)

- 2026-11-02 F1 requisition → PO (a – m), F2 service purchase, F3 rate contracts / status, F4 reports: `python tools/flow-check.py docs/checks/pr-flows.txt` → 19 / 19 PASS.

## Pending workflows

- F1 steps after the PO (GRN in ST-03, bill passing in FN) and the MT-P04 start of F2 wait for Stores, Payables and the Maintenance pop-up link.

## Decisions

- 2026-11-02 Files follow the project layout (folder per screen `pr-NN-name/index.html` + `pr-NN-name.css`); PR-03 and PR-07 have one page per document (`pr-2026-00nnn.html`, `po-2026-00nnn.html`), PR-O02 one per PO; outputs and reports are folders `pr-o01-…`, `pr-r01-…` (like BQ).
- 2026-11-02 The sidebar has the nine entry screens of Part C1; **+ New → Purchase Requisition** was added to every page. The shared styles are `css/aviv/purchase.css` (PRS and PR).
- 2026-11-02 PR-P01: Reject and Send back are the two confirm buttons of the pop-up (the spec's Action radio + Confirm would need script to change the target).
- 2026-11-02 Approval value is the value **before GST** (PR: estimated value; PO: taxable value), as the matrix is quoted in PRS-03; PO totals include GST, CGST + SGST for Kerala vendors and IGST for others (PO-2026-00303 Daikin, Delhi).
- 2026-11-02 Budget check uses the department budgets of October (MS is static); capital PRs use the capital budget line K-04.
- 2026-11-02 PR-11 “Run” opens the report page (the after-state), not an inline result.
- 2026-11-02 The GM document names the Fern Kochi; the project keeps The Aviv Kochi (renamed from Aviv on 2026-11-02).

## Design issues

None open.
