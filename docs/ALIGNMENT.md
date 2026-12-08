# alignment.md – alignment / spacing / redesign round (user request 2026-10-27)

> **2026-10-28 – project restructured (read `CODE_AUDIT.md`).** Every screen now has its own folder (`reservation/rs-05-new-reservation/index.html` + `rs-05-new-reservation.css`), shared styles are only in `css/aviv/`, and the pages are edited by hand. The Python generators, the Node stamper, `static-src/` and the screenshot folder were retired to `../live screens_ARCHIVE/`. Anywhere below that mentions `docs/tools/…`, `rebuild-*.sh`, `stamp-static-pages.mjs`, `css/pages/…`, `css/aviv/screens/…` or flat file names such as `reservation/rs-05-new-reservation.html` describes the **old** workflow – use the folder layout in `README.md` instead.

> **New session or new account: "continue the work by reading alignment.md" means → read this file top to bottom, then continue from the first item in section 3 whose status is not `Done`.**
> Project rules: `CLAUDE.md` (HTML + CSS only for static pages, no JavaScript; edit the generators `docs/tools/fd/g_*.py`, never the generated HTML).
> Rebuild: `sh docs/tools/fd/rebuild-fd.sh [g_name …]` (no argument = everything; needed after changing `fd_ui.py` / `fd_lib.py`). Check: `python docs/tools/fd/check.py` must say `failures 0 · open links 0`.
> After every rebuild run `ls -lt css/pages | head` – no `rs-*.css` / `rss-*.css` file may change except `rss-01-setup-home.css` (hand-edited in this round, only re-formatted by the rebuild).
> CSS lives in `css/aviv/fd.css` (Front Desk / common screens) and `css/aviv/aviv.css` (shared rules for every module). Add new rules at the end with a comment banner.
> Keep `docs/REWORK.md` (session log at the end of section D) updated as well.

## 1. How to run and verify
- A static server is needed. `.claude/launch.json` has `aviv-static` (port 5500) and `aviv-static-2` (port 5510); use whichever is free (in the Claude desktop app: `preview_start` with the name).
- Check at 1440 px and 1100 px wide (browser pane `resize_window`). Pages fade in on load – wait ~2 s before a screenshot.
- **Spacing audit (automatic):** `shots/audit.html?p=/front-desk/<page>.html` loads a page in a 1440 px iframe and lists boxes / buttons that touch (H = side by side gap < 4 px, V = stacked gap < 6 px).
  Run for all pages (needs the server on port 5510; edit the port in `shots/audit1.sh` if needed):
  `python -c "import json;print('\n'.join(json.load(open('shots/pages.json'))))" | xargs -P 8 -n 1 sh shots/audit1.sh > shots/audit-out.txt`
  then `awk '/AUDIT/{p=$3} !/AUDIT|^END|^$|<pre/{print p" :: "$0}' shots/audit-out.txt | grep -v " th\.\| a\.tl-room\| i\.rb-col\| div\.tl-day\|cg__colhead\|tl-row"`
  (table headers, timeline cells and calendar columns touch by design – ignore them.) A few findings are headless-only false positives (FD-01 `.fd-grid2`, CM-04 `.hs-grid`) – confirm in the real browser before fixing.

## 2. What the user asked (2026-10-27, with screenshots)
1. Proper spacing between cards, options and buttons everywhere (sample: FD-20 "Data sheet" touching "Mark arrival submitted" / "Opens after check-in").
2. Room numbers shown one below another (FD-14, FD-20 …) → show them a different, proper way.
3. FD-06 Room Board floor cards too big → make them as small as possible, structured, premium.
4. FD-18 tabs ("Open shift / Shift activity …") touching the counter switch → fix, and the same kind of flaw across screens.
5. Cash book (FD-36): move the **date field before "Handover to finance"** (the user called it the front desk dashboard screen – the only "Handover to finance" button is on FD-36).
6. FD-25 locker tiles too big → small, neat, premium.
7. FD-21 night audit stepper → completely redesign.
8. FD-21 console: "Audit history / Account posting" buttons and the "Close the console" card touch the cards around them → fix across screens.
9. FD-22-1 report viewer header (two titles stacked, filters touching) → redesign.
10. CM-03 address book chips touching the table header → fix across screens.
11. CM-04 Help & Support → full redesign, premium, no long scroll, no blank space.
12. RSS-01 Setup Home hero ("Setup is complete" section) → redesign, premium / modern / luxe.
13. (later message) Table action buttons ("Mark done", "Guest", "Booking") misaligned and touching → fix in every list.

## 3. Status

| # | Item | What was done / what is left | Status |
|---|---|---|---|
| 2 | Room chips | `rooms_cell()` in `docs/tools/fd/fd_ui.py` now returns one joined group `.fd-rms` (chips side by side, up to 3, then `+n` with the rest in the tooltip). CSS `.fd-rms`, `.fd-rm--more` in `fd.css` (after `.fd-rm--none`). Full rebuild done. Seen OK on FD-20. **Left:** look at FD-14, FD-07, FD-34 once; places that print several `room_chip()` with spaces (e.g. `g_fd_c.py` line ~98 "Suggested ready rooms") could also use a `.fd-rms`-style wrapper. | Done (check) |
| 3 | Room board cards | Compact cards: CSS block "compact cards" in `fd.css` (before "list view: one slim…"): 176 px min, number + type + status codes on one line, guest, one-line stay + 3 px bar; avatar / status label / sub-line / chevron hidden in card view (still shown in List view). Checked 1440 px: 6 per row. | Done |
| 6 | Locker tiles | `fd25()` in `g_fd_r.py`: tile = number + size letter + status dot + state or "surname · room" (full text in tooltip). CSS "compact locker tile" in `fd.css`; grid 10 columns (5 at ≤1280 px). **Left:** rebuild not needed for the last CSS change; re-check FD-25 at 1440 (should be 2 rows of 10, no orphan) and at 1100. | Done (check) |
| 7 | Night audit stepper | **Session 3 replaced it with v3** (slim summary line + 11 equal tiles, `bar()` in `g_fd_p.py`, CSS block "v3" in `fd.css`; two rows of tiles at ≤ 1280 px); the v2 CSS is gone. Earlier note: two sessions worked on this at the same time.** At 19:16 another session replaced `bar()` in `g_fd_p.py` with a "v2" timeline (`.na-track`, `.na-st__node`, `.na-sum__ticks`, with its own CSS further down in `fd.css`). That v2 is the current version – keep it. The older segment CSS from this session ("Night audit (FD-21)" section, `.na-stepper ol` grid / `.na-st::before` bar) may still be in `fd.css` above it: remove whatever the v2 CSS does not need, then check FD-21 and one step page at 1440 + 1100. | Done |
| 8 | Console spacing | Shared rule at the end of `aviv.css`: blocks stacked in a plain `div` wrapper (`section, .card, .fd-sec, .fd-banner, .na-start, .fd-qa, .s-note, .s-scroll, …`) get 16 px. **Left:** visual check FD-21 console + step 9 ("Close the console" card under the buttons). | Done (check) |
| 9 | Report viewer header | `viewer_variant()` in `g_fd_t.py`: `.rv-head` card = icon chip, "<category> report + code", name, contents, facts strip (business date / run by / rows), Export + Schedule; filters in a tinted strip `.rv-f` ("Filters" label, fields, Run report). Bottom row `.rv-foot`. CSS "Report viewer (FD-22-1) header card" in `fd.css`. **Left:** visual check of FD-22-1 (several variants). | Done (check) |
| 5 | Cash book date | `g_fd_n.py` FD-36: date form `.hd-date` (calendar icon, date, Show) is now the first header action, before "Handover to finance". CSS `.hd-date` in `fd.css`. **Left:** visual check; the stamper turns the date input into the CSS calendar – make sure it fits the 40 px header pill. | Done (check) |
| 11 | CM-04 Help & Support | `cm04()` in `g_fd_u.py` rewritten: dark hero (greeting, big search, popular topic chips, "Support desk online" card with call / email / Raise a ticket / Remote access / Site map) + grid: Help articles in 5 module tabs (CSS-only radios `#hk-0…4`, 2-column accordion cards) beside My tickets (compact list + screen-code tip). CSS "CM-04 Help & support" in `fd.css`. **Left:** visual check 1440 + 1100; the audit flagged the 3 hero buttons as touching – verify `.hs-desk__btns` gap in the browser. | Done (check) |
| 12 | RSS-01 Setup Home hero | JS page (`js/pages/rss-01-setup-home.js` `hero()`): kicker, legend under the bar, filters moved into a light strip `.sh__hero-foot` ("Show" + segmented filters + "n steps · n required"). CSS hero block replaced in `css/pages/rss-01-setup-home.css` (dark band, gold ring, 3 glass stat tiles, segmented filters). **Left:** open `/setup/rss-01-setup-home-checklist/`, check console has no errors, check 1440 + 1100. | Done (check) |
| 4 | FD-18 tabs vs counter switch | `.sh-switch` margin now `14px 0 16px` in `fd.css`. **Left:** visual check FD-18-2. | Done (check) |
| 10 | CM-03 chips vs table | `.ab > .ih-chips` gets 14 px bottom gap (end of `fd.css`). | Done (check) |
| 1, 13 | Buttons touching in tables | End of `aviv.css` "Action cells": `.fo-act` gap 6 px, may wrap with 6 px row gap; buttons in a cell keep one line and 4 px extra gap; pills / flags next to each other keep 4 px; FD-20 label shortened to "Mark submitted" (`g_fd_o.py`). **Left:** check FD-28 (Traces: Mark done / Guest / Booking), FD-20, RS-03 (Open / Convert), RSS-07 (Edit / Copy) – they must sit on one line with even gaps. | Done (check) |
| A | **Spacing audit across all pages** | Run the audit (section 1) again after the checks above; fix every real finding with a shared rule where possible. Last run (before the fixes) found: RS-03 and RSS-07 buttons stacked (fixed by the nowrap rule), FD-21 / FD-21-9 sections stacked (fixed by the wrapper rule), pills / flags touching on FD-21-2, FD-24, FD-34, FD-07 (fixed by the pill rule), RS-17 summary spans "22 rooms free / 18 arrivals" touching (JS page – **still open**), FDS-01 "Needs attention 3 / Not started 1" (RS-17 strip is a divided strip with padding – by design; FDS-01 stats likewise). Session 3 re-ran the audit: remaining hits are intended (divided strips, sticky footer, pill / chip groups 3-4 px). | Done |
| B | Screenshot sweep | `docs/tools/fd/shotall.sh` + `contact_sheets.py` (see `docs/REWORK.md` section 2) → read the sheets and fix anything else that touches or looks unbalanced. (`shotall.sh` has port 5500 hard-coded – change it to a free server.) Session 3 checked by hand instead: FDS-29a, FD-21 console + steps 3 / 9 / 10, FD-22-1, FD-36, FD-28, FD-25, CM-03, CM-04 – no further problems; Session 4 ran the full sweep (190 pages, `shots/shotall-5510.sh` = shotall on port 5510) and read all contact sheets: no further touching / unbalanced screens except the two fixed (timeline key FD-06-2, FDS-29 banner list). Note: sheets taken during the 2 s fade-in look unstyled – re-shoot single pages before judging. | Done |
| C | Logs | `docs/REWORK.md` and `docs/BUILD_LOG.md` updated (session 3). | Done |

## 3a. Last visual checks (end of session 1, 19:20)
- FD-06 room board compact cards: OK at 1440 (6 per row).
- FD-20: room chips now side by side (e.g. 302 111); the table was 28 px wider than its box before the "Mark submitted" / wrap fix – re-check that it no longer scrolls sideways.
- CM-04: the new layout renders (hero + articles + tickets); check the 3 hero buttons have gaps.
- Not yet looked at: FD-22-1, FD-36, FD-25 (after the 10-column change), RSS-01, FD-18-2, CM-03, FD-28.
- **Two chats were editing these files at the same time** (another chat runs its own server on port 5500). Before you edit, check `ls -lt docs/tools/fd/*.py css/aviv/*.css | head` and re-read any file that changed recently.

## 4. Earlier work in this session (already Done – do not redo)
- FD-06 room cards (first version), FD-01 "Needs your attention" board (dark priority panel + 8 tiles), table readability rules (`.fd-tags`, `.fd-wins`, top-aligned multi-line rows) – see `docs/REWORK.md` session log.

## 5. Session 3 (2026-10-27, user: FDS-29a redesign, night audit stepper shorter, banner spacing everywhere)
- **New item 14 – FDS-29a Account mapping grid:** Done (see `docs/REWORK.md`).
- **New item 15 – banner + Detail button + table spacing (FD-21-3 and every page with `.fd-banner`):** Done – rules at the end of `aviv.css`.
- Not re-checked in the browser: RSS-01 (JS page behind the sign-in; check console + 1440 / 1100 when logged in), FD-18-2 tabs vs counter switch.
