# LFS build tracker – Lost & Found Setup (HTML + CSS only)

> Brief: `docs/LFS_BUILD_INSTRUCTIONS.md` · Specification text: `docs/spec-text/lfs_*.txt` (module LF: `lf_*.txt`) · Demo story: `docs/LFS_DEMO_DATA.md`. Continue from the first row that is not `Done`.

Status values: `Not started` → `Building` → `Verifying` → `Done` (only with evidence).

**Last updated:** 2026-11-01

## Tracker

| Code | Name | Kind | Page / location | Status | Evidence |
|---|---|---|---|---|---|
| LFS-01 | Lost & Found Setup Home | Main screen | lost-and-found-setup/lfs-01-lost-and-found-setup-home/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): setup-home hero 67 % (4 complete / 2 warning), Show filter, 6 cards → LFS-02…06 (courier card → LFS-05 #sec-c), rules and checks BR-01…03 + partners to confirm (3 of 4), recently changed (LFS-X01), FDS-24 link, Retention policy sheet → LFS-O01, Start with categories → LFS-02. |
| LFS-02 | Categories & Retention | Main screen | lost-and-found-setup/lfs-02-categories-and-retention/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): 15 categories (14 of the spec + Books & magazines Inactive) grouped Valuable / General / Perishable with value class pill, retention (h / d), default storage, default disposal, witness, status; Add category → LFS-P01 → #added (Keys & key cards row + toast); Edit per category → #saved-rec. |
| LFS-P01 | Category Form | Pop-up | lost-and-found-setup/lfs-02-categories-and-retention/#lfs-p01 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): full-screen sheet per category (#lfs-p01-<name>) and for a new one: category, value class, retention number + hours/days, default storage, default disposal (Donate marked not allowed for Passport / ID and Medicines, BR-02), witness, active (BR-03); BR-01 warning shown by :has() when Valuable is not stored in the safe; Save / Cancel. |
| LFS-03 | Storage Locations | Main screen | lost-and-found-setup/lfs-03-storage-locations/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): 16 locations – 12 store room bins by month, valuables safe (two-person), perishables shelf, front desk hold (48 h), Luggage room 1 Inactive – with type icon, access roles, two-person access, status; Add location → LFS-P02 → #added (Bulky items cage). |
| LFS-P02 | Location Form | Pop-up | lost-and-found-setup/lfs-03-storage-locations/#lfs-p02 | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): sheet per location: location, type (Bin / Safe / Shelf / Desk hold), access roles as option tiles (n of 6 selected), two-person access (on for the safe), active; Save → #saved-rec, Cancel. |
| LFS-04 | Disposal Methods & Recipients | Main screen | lost-and-found-setup/lfs-04-disposal-methods-and-recipients/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): 5 methods with allowed categories (tags), recipient (charity, Harbour Police Station), approval (Executive Housekeeper / GM); BR-02 note on Donate; Add method form (method, approval, allowed categories tiles, recipient) → #added (Hand to embassy / consulate row + toast); charity partner to confirm. |
| LFS-05 | Verification & Courier | Main screen | lost-and-found-setup/lfs-05-verification-and-courier/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): verification general Description match / ID / Both, valuables Both; third-party release On; front desk hold 48 h (1–168); 4 courier partners (Blue Dart, DTDC, India Post, DHL Express) with tracking URLs + empty row; courier charge Guest pays / Hotel pays / Case by case; handling fee ₹0.00; Save → #saved, Cancel → #cancelled. |
| LFS-06 | Templates & Numbering | Main screen | lost-and-found-setup/lfs-06-templates-and-numbering/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): 5 templates as radio tabs, each with email / WhatsApp / SMS versions (required, placeholders), item number LF-YYYY-nnnn (next LF-2026-0113 = FD-23), lost report LR-YYYY-nnnn, tag layout (standard / large / bag tag); Preview → #preview (WhatsApp sample for LF-2026-0107 + tag LF-2026-0113); Save → #saved. |
| LFS-X01 | Setup audit logger | Background process | LFS-01 Recently changed + System note | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): static equivalent – 5 recent changes with old → new on LFS-01, System note, every Save toast and form footer says it is logged with old and new values. |
| LFS-O01 | Retention policy sheet | Output / report | lost-and-found-setup/lfs-o01-retention-policy-sheet/ | Done | 2026-11-01 checked in Chrome (headless 1440 / 1280 + browser pane): A4 – 14 active categories with value class, kept for, stored in, then, witness; 5 disposal methods; return rules; Export → #exported; linked from LFS-01 and LFS-02. |

## Open links

- **Lost & Found module (LF)** – the module that uses these settings is prompt 11 (next); until then Front Desk FD-23 shows the items.
- **Guest Communication** – templates are sent by the existing Front Desk messaging; no separate module yet.

## Workflow runs (Part F)

- 2026-11-01 F1 steps 1–4: `python tools/flow-check.py docs/checks/lfs-flows.txt` → PASS (6 click paths, including FDS-24 → LFS).

## Pending workflows

None.

## Decisions

- 2026-11-01 The GM approval PDFs name The Fern Kochi; the project keeps The Aviv Kochi. Retention values are those of the GM approval: perishable 24 h, medicines 72 h (guest contacted first – matches FD-23 LF-2026-0110 “3 days”), general 90 days, valuable 180 days.
- 2026-11-01 Passport / ID: the GM approval says “until handed to police / authority”; the retention field needs a number, so 30 days then Hand to police (or the embassy method added on LFS-04) – to confirm with the GM.
- 2026-11-01 Cards / documents kept 90 days (as FD-23 “Documents – 90 days”), stored in the safe, destroyed with a witness.
- 2026-11-01 FD-23 storage names map to LFS-03: “Front office safe” = Valuables safe, “Housekeeping store” = the store room bins by month, “Luggage room 1” = inactive (left luggage only, FDS-24).
- 2026-11-01 BR-01 shown as a warning inside LFS-P01 (CSS :has() on value class + storage); BR-02 shown on the default-disposal option and on the Donate method row; BR-03 = Active switch, no delete button anywhere.
- 2026-11-01 Charity partner (Snehalayam Charitable Trust), courier partners (Blue Dart, DTDC, India Post, DHL Express) and the police station are demo values – GM approval asks the hotel to confirm them; shown as warnings on LFS-01, LFS-04, LFS-05.
- 2026-11-01 FDS-24 keeps its lost & found fields and categories pop-up (existing behaviour); a banner now sends the user to LFS-01 / LFS-02 / LFS-06.
- 2026-11-01 Sidebar: one item **Lost & Found Setup** (LFS-01, icon archive) in the Setup group of every page and `js/core/nav.js`.

## Design issues

None open.
