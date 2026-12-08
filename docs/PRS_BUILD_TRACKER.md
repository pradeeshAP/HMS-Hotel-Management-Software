# PRS build tracker – Purchase Setup (HTML + CSS only)

> Brief: `docs/PRS_BUILD_INSTRUCTIONS.md` · Spec: `docs/spec-text/prs_*.txt` · Demo: `docs/PRS_DEMO_DATA.md` · Kit: `../live screens_ARCHIVE/prs-builders-2026-11-02/`.

**Last updated:** 2026-11-02

## Tracker

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| PRS-01 | Vendor Master | Main screen | purchase-setup/prs-01-vendor-master/ | Done | 2026-11-02 checked in the browser at 1440 / 1280 / 1024 / 768 / 390 px (no sideways scroll, nothing cut), links and anchors 0 broken: 24 vendors (3 Pending approval, 17 Approved, 3 On hold, 1 Blacklisted; 16 MSME), views by status + MSME, search and filter, approval callout; Approve #ap-…, Hold / Blacklist with reason (pop-ups #hold-… / #black-… → #hd-… / #bk-…), Release #rl-…, row after-states and toasts; sortable columns. |
| PRS-P01 | Vendor Form | Pop-up | purchase-setup/prs-01-vendor-master/#prs-p01 | Done | 2026-11-02 checked in the browser at 1440 / 1280 / 1024 / 768 / 390 px (no sideways scroll, nothing cut), links and anchors 0 broken: full-screen sheet: code, legal / trade name, GSTIN (pattern) / state / unregistered RCM, PAN (pattern, BR-02 hint), Udyam, TDS, address, contact, email, phone, 13 category tiles, payment terms, bank / account / IFSC (pattern) / cancelled cheque, status, documents; new → #added (V-3044), one edit sheet per vendor #vf-… → #sv-…. |
| PRS-02 | Vendor Categories | Main screen | purchase-setup/prs-02-vendor-categories/ | Done | 2026-11-02 checked in the browser at 1440 / 1280 / 1024 / 768 / 390 px (no sideways scroll, nothing cut), links and anchors 0 broken: 13 categories as cards with editable name, code, use, vendor count and names from PRS-01; Add → #added (Flowers & decor FLD); Save #saved. |
| PRS-03 | Approval Matrix | Main screen | purchase-setup/prs-03-approval-matrix/ | Done | 2026-11-02 checked in the browser at 1440 / 1280 / 1024 / 768 / 390 px (no sideways scroll, nothing cut), links and anchors 0 broken: document radio tabs PR / PO / Rate contract / Vendor with rule grids (from, to, department, category, levels 1–3), time limit per level, plain-language summary; delegation grid + Add #added; Test → #test (PO ₹1,45,000 Kitchen → Sanjay Menon → Lakshmi Iyer); Save → GM approval banner #saved (BR-04) with link to RS-20. |
| PRS-04 | Purchase Rules | Main screen | purchase-setup/prs-04-purchase-rules/ | Done | 2026-11-02 checked in the browser at 1440 / 1280 / 1024 / 768 / 390 px (no sideways scroll, nothing cut), links and anchors 0 broken: quotes by value 1 / 2 / 3, price tolerance 5 %, GRN over-receipt 0 %, budget Off / Warn / Block (Warn), direct PO roles (Purchase Manager), MSME 45 days, worked example PR-2026-00417; Save #saved. |
| PRS-05 | Terms, Templates & Numbering | Main screen | purchase-setup/prs-05-terms-templates-and-numbering/ | Done | 2026-11-02 checked in the browser at 1440 / 1280 / 1024 / 768 / 390 px (no sideways scroll, nothing cut), links and anchors 0 broken: 6 payment terms with vendor counts + Add #added (21 days), 5 standard PO clauses, RFQ and PO templates with placeholders, numbering PR / RFQ / PO / RC / V with next numbers; Save #saved. |
| PRS-X01 | GSTIN / PAN validation | Background process | PRS-01 System note, PRS-P01 check line, Add toast | Done | 2026-11-02 checked in the browser at 1440 / 1280 / 1024 / 768 / 390 px (no sideways scroll, nothing cut), links and anchors 0 broken: static equivalent – GSTIN format / checksum, PAN format, PAN–GSTIN match (BR-02), unregistered → RCM flag. |
| PRS-X02 | Setup audit logger | Background process | Save footers, toasts and System notes on every PRS page | Done | 2026-11-02 checked in the browser at 1440 / 1280 / 1024 / 768 / 390 px (no sideways scroll, nothing cut), links and anchors 0 broken: static equivalent – old and new values written on every change. |

## Open links

- Purchase (PR, prompt 21) uses vendors, matrix, rules, terms and numbering – PR-02 placeholders in other modules get connected when PR is built.
- Payables (FN, prompt 27) reads the vendor master; Tax Setup (TXS, prompt 30) owns the TDS sections and GST rates.
- Matrix changes go to the existing approvals inbox RS-20 until Dashboards & Approvals (DA-03) is built.

## Workflow runs (Part F)

- 2026-11-02 F1 Vendor onboarding and F2 setup chain: `python tools/flow-check.py docs/checks/prs-flows.txt` → PASS.

## Pending workflows

- None.

## Decisions

- 2026-11-02 Files follow the project layout (folder per screen `prs-NN-name/index.html` + `prs-NN-name.css`) instead of the brief's `.html` names; shared styles in `css/aviv/purchase.css`.
- 2026-11-02 No setup home in the spec: the sidebar item **Purchase Setup** (Setup group) opens PRS-01; a section strip on every PRS page links the five screens.
- 2026-11-02 New people: Purchase Manager **Sanjay Menon**, Financial Controller **Lakshmi Iyer** (not named in earlier documents). The GM document still names the Fern Kochi; the project keeps The Aviv Kochi.
- 2026-11-02 Vendors reuse the codes already shown in Laundry Setup (V-1021 … V-1052) and Engineering (V-1988, V-2011 … V-2044); food, electrical, liquor, amenities and printing vendors V-3001 … V-3044 are new.
- 2026-11-02 PRS-01 columns: PAN shown under the GSTIN and the MSME flag beside the vendor name so the list fits 1280 px without sideways scrolling; Hold / Blacklist ask for a reason in a small pop-up (spec: "with reason").
- 2026-11-02 PRS-03 approvers are chosen by role (the spec allows role or user); the current holder of each role is listed above the grid. Rate-contract limits (₹5,00,000) and the liquor rule are proposals – the GM document does not give them.
- 2026-11-02 Hold, blacklist and save toasts are shared (the changed row is highlighted); the three approvals have their own toast naming the vendor.

## Design issues

None open.
