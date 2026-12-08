# LF flow index – Part F workflows as click paths (2026-11-01)

Checked with `python tools/flow-check.py docs/checks/lf-flows.txt` (9 click paths) and in the browser pane.

| Workflow / step | Click path | Data that must match | State |
|---|---|---|---|
| F1.1 Finder records the item | LF-01 **Record found item** → LF-P01 → `#added` → tag LF-O01 `#t0113` · HK-03 *Found item* → LF-P01 · + New → Found Item | LF-2026-0113, next number of LFS-06 / FD-23 | Passed (phone HM-P05 skipped) |
| F1.2 Valuable to the safe with a witness | LF-01 alert → LF-08 **New entry** (LF-P07) → `#added` | SL-2026-0051 stores LF-2026-0111; safe now 0049, 0100, 0107 | Passed |
| F1.3 Guest linked, lost reports checked | LF-02 rows (linked guest, LF-X03); LF-05 suggestions (LF-X01) | Mr Sanjay Joseph FK10018 room 411 = FD-23 | Passed |
| F1.4 Guest contacted within 24 h | LF-03 **Contact guest** (LF-P06) → `#contacted` | WhatsApp ‘Item found’ from LFS-06 | Passed |
| F1.5 Owner verified and released | LF-03 **Release / ship** (LF-P03) → `#released` → slip LF-O02 `#c0107` | description + ID for valuables; EHK approval | Passed |
| F2.1 Lost report recorded | LF-04 **New report** (LF-P02) → `#added` | LR-2026-0030, next number | Passed |
| F2.2 Match confirmed → contact → release | LF-05 `#r-0028` **Confirm match** → LF-03 `#lf-p06-matched` → `#contacted` → LF-P03 → `#released` | LR-2026-0028 ↔ LF-2026-0107 (96 %) | Passed |
| F2.3 Not found | LF-04 view **Not found** | LR-2026-0019 closed after 30 days, guest told | Passed |
| F3.1 Items due at night audit | LF-07 Due / Pending rows; LF-01 tile 4; System note LF-X02 | 0049, 0058, 0061, 0063 | Passed |
| F3.2 Request and approve | LF-07 **Request disposal** (LF-P04) → `#requested`; **Approve (EHK + GM)** `#ap-0049` | valuables need the GM | Passed |
| F3.3 Record with receipt, certificate | LF-07 **Record disposal** `#rec-0063` → `#recorded-0063` → LF-O03 `#c0010` | receipt SCT/2026/131, witness Anil Das; IDs to police (DR-2026-0009) | Passed |

Found item lifecycle: every status appears on LF-02 – Found – with finder (0111), In storage, Matched (0100), Guest contacted (0097, 0107), Ready to collect (0099), Returned (0095, 0103), Shipped (0102, 0104), Due for disposal (4), Disposed (0052, 0101), Handed to police (0098).
