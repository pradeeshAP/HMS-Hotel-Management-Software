# Reputation screens – header / quick-search / button-gap fix round (user request 2026-11-16)

> **Claude Code: read this file first, then continue from section 4 ("What is left").** Section 7 (round F, 2026-11-16) was done after sections 1–3; its result is in `docs/BUILD_LOG.md` ("2026-11-16 F"). Rules of the project are in `CLAUDE.md`; HTML + CSS only, no new JavaScript. Never change the laptop look of other modules while fixing the Reputation ones.

## 1. What the user asked

The user sent a screenshot of a Reputation screen (RPM-01) at about 1870 px wide with these faults:

1. A **context bar** (Property · Period · *Quick search* · Alerts) and directly under it a **filter row** (Hotel · Period · Compare with · Website · big dark **Apply**). The two rows **touch** (no gap), the Apply button is much taller / darker than every other button in the project, and the fourth filter plus Apply wrapped.
2. **Quick search** on Reputation was a fake field made out of a link chip. Every other module has the standard **header search icon that expands left + a Filter button** (`.hctl` → `.hsearch` + `.hfilter__btn` + `.hfilter` panel, closed on load – see `lost-and-found/lf-02-found-items-register/index.html`). The user wants Reputation to work like the other modules.
3. "Check the **button sizes** in other screens (not only Reputation) and the **missing gap between them**, and fix all flaws of this type." Also "check how quick search is given in the other modules, then fix accordingly".

## 2. Diagnosis

- `.rpm-bar` (context bar) sat on **108 RPM pages** and duplicated what the shell top bar already has (property chip, business date, global search, bell). On 16 pages it also sat **next to the standard header search** → two quick searches.
- `.rpm-qf` / `.rps-filterrow` (always-open filter rows, 56 px "command deck" cards + huge Apply) broke the project rule "inline filters always sit behind the header **Filter** button; never open on load".
- RPM-02 and RPM-13 had **two Filter buttons** (header `Filter` → drawer RPM-D03 / cases drawer, and the `.hctl` Filter).
- Spec `docs/RPM_SCREEN_SPEC.md` line 66 says the top bar must **reuse the project's shell**, "only add what is missing".

## 3. Done so far (2026-11-16)

### 3.1 Pages (109 files changed by `docs/flow-audit/scripts/rpm_header.py`, run from the project root; `--dry` to preview)
- Removed `.rpm-bar` from every RPM page.
- Added an **Alerts** button (`<a class="btn btn--ph-ic ph-ic rpm-alert" href="#rpm-d01" data-leads-to="RPM-D01">… Alerts <b class="rpm-alert__n">6</b>`) as the first item of `.page-header__actions` (keeps the RPM-D01 notifications drawer reachable – flows F8 and F18 in `docs/checks/rpm-flows.txt` use `#rpm-d01`).
- Moved the filter-row fields (`label.hf-f`) of RPM-01, RPM-06 (4 tabs), RPM-11 (3 tabs) into a new header `.hctl` (search + Filter panel with Clear / Done) and the Saved view / Sort fields of RPM-02 (5 tab pages) into the existing `.hfilter__grid`. The old forms are deleted.
- Header search added to list pages with a page-specific placeholder: RPM-01, 06, 07, 09 (index), 10 (index), 11, 12, 15. Detail pages (rv-*, s-*, in-stay-check, RPM-17) have no search.
- Header drawer buttons that duplicated the Filter button are now labelled **More filters** with the sliders icon (RPM-02 and RPM-13 pages).
- Report outputs RPM-R01 … R07: filter form is now `form.rpb.rpm-rbar` (standard report bar from `refresh.css`) with a normal `btn btn--primary` **Show** button.
- `rps-o01-settings-audit-report` was also touched by the script (its filter row became a header `.hctl`) – **needs a visual check** (it is an output page, maybe it should keep an inline bar like RPM-R0x).

### 3.2 CSS – `css/aviv/reputation.css` (2213 → 1851 lines)
Deleted: `.rpm-bar*`, `.rpm-qf`, `.rps-filterrow`, `.rpm-filters`, the "command deck" filter-card block and its media queries. Added: `.rpm-alert__n` (red count pill + ping animation), `.rpm-rbar`. The view tabs (`.rpm-tabs`, `.rpm-tab`, `.rps-nav`) block is unchanged.

### 3.3 Checked in the browser
RPM-01 at 1500 px: header = title · code chip · search icon · Filter · Alerts 6 · Customize · Export; Filter panel opens with Hotel / Period / Compare with / Website in one row; no gap or size flaws visible. (Server on port 5501 is another chat's; open `http://127.0.0.1:5501/reputation-manager/rpm-01-reputation-dashboard/?v=N` – add `?v=N` to bypass the CSS cache; use `resize_window` 1500×900 because the pane is narrower.)

## 4. What is left (do in this order)

1. ~~Visual check of every changed page type~~ – **done in round F** (1440 / 1024 / 390 px, see section 7). Original text: at 1440×900, 1024 and 390 px (phone): RPM-02 (+ 4 tab pages), RPM-04, RPM-06, RPM-07, RPM-08, RPM-09 (index + s-*.html), RPM-10, RPM-11, RPM-12, RPM-13 (+ tabs), RPM-15, RPM-17, RPM-03 (rv-0001), RPM-R01 … R07, RPS-O01, and one RPS setup page. Look for: header row wrapping badly (title · chip · search · Filter · actions), Alerts button too wide on phones (`ph-ic` should make it icon-only ≤ 760 px – verify; the count pill must stay visible), the Filter panel opening over the page and not being clipped, the report bar `.rpm-rbar` spacing and button height.
2. **Orphan pop-ups**: RPM-P01 (property switcher), RPM-P02 (date range), RPM-P03 (global search) are still in the pages but nothing links to them any more (the shell already has property chip / search). Decide with the user: keep as is, or delete the three modals from the pages. If kept, make sure `python tools/dead-click-scan.py` / `tools/check-anchors.py reputation-manager` do not complain.
3. ~~Run the checks~~ – done in round F (links, anchors, flows all pass). Original text: `python tools/check-links.py`, `python tools/flow-check.py docs/checks/rpm-flows.txt` (F8, F18 especially), `python tools/class-audit.py`, `node tools/control-audit.mjs http://127.0.0.1:5501 8`, `python tools/code-audit.py`; check the browser console for errors.
4. **Global button-size / gap audit of all other modules (not Reputation)** – the user asked for it:
   - Write or reuse an audit (`tools/design-audit.mjs`, `node tools/fast-serve.mjs 5533`, then `node tools/design-audit.mjs http://127.0.0.1:5533 1440x900 8 out.json`) that finds, on every `index.html` of every module: (a) two `.btn` / `.hfilter__btn` / `.rpb` children whose bounding boxes **touch or overlap (gap < 6 px)**; (b) buttons in the same row whose **height differs** (standard `.btn` = 36 px, `--sm` = 30 px, `.dt__td .btn` = 26 px, header icon buttons `.ph-ic`); (c) buttons taller than ~44 px that are not on a phone; (d) rows where a stretched button sits flush against a field (e.g. `align-items: stretch` + `min-height: 56px`).
   - Fix in the module's own CSS or at the end of `css/aviv/refresh.css` inside `:where()`; **never alter the ≥ 1025 px look of unrelated modules** – only repair actual defects (touching, mismatched size). Record each finding and fix in section 5 below.
   - Also compare the **quick search** of every module: the standard is the header `.hctl` (search icon expands left + Filter). Report any module that still has a visible always-open search/filter row or a duplicated search (`grep -rl "rpm-bar\|class=\"hsearch\"" …`, check pages with two `.hsearch` or an inline filter form open on load) and convert it the same way as Reputation (move fields into `.hfilter__grid`, delete the inline form).
5. When done: add a short entry to `docs/BUILD_LOG.md` ("2026-11-16 E – Reputation header / quick search"), add a one-line pointer to this file in `CLAUDE.md`, and add a memory note. Nothing has been committed – commit only when the user asks.

## 5. Findings log for the global audit
(empty – fill while working)

## 6. Notes / traps
- Pages are plain HTML edited by script; read and write with `newline=''` (files are LF). Python on this machine prints with cp1252 – use `PYTHONIOENCODING=utf8` or `sys.stdout.reconfigure(encoding='utf8')`.
- `.hf-f` labels inside `.hfilter__grid` are styled by `css/aviv/aviv.css` (≈ line 1421–1501) – do not give them the removed 56 px card style again.
- Page-specific search placeholders live in the `SEARCH` dict at the top of `rpm_header.py`; the script is idempotent only for pages that still carry `.rpm-bar` / a filter form (re-running on converted pages does nothing).
- Do not touch the GM-approval wording: hotel is **The Aviv Kochi**.

## 7. Round F (user 2026-11-16) – done
The user asked: tabs like the other modules (no gap under them), Columns / Export on the heading row, reports like RS-21 (filter sheet → A4 preview with PDF / Word / Excel / Print), even columns and equal row height in the Review Inbox, no Kanban board in Cases, and every other Reputation design flaw fixed so the module looks like the rest of the project.
- Done: see `docs/BUILD_LOG.md` "2026-11-16 F". Scripts: `docs/flow-audit/scripts/rpm_tabs_tools.py`, `rpm_tools_rest.py`, `rpm15_reports_rs21.py`. New CSS at the end of `css/aviv/reputation.css` (".ltabs:has(> .rpm-tabtools)", ".rps-sechead", "table.rpm-inbox", report sheet rules, RPM-01 KPI row).
- Patterns to keep: page tabs = `nav.ltabs > .ltabs__list > a[aria-current]` + `.ltabs__n`; list tools on the tab row in `.rpm-tabtools`; section tools wrapped with the title in `.rps-sechead`; reports = rows `.rep-row` → `#sheet-RPM-R0x` → `#pv-RPM-R0x`.
- Still open: items 2 (unused pop-ups P01 / P02 / P03 – ask the user) and 4 (global button-size / gap audit of the other modules) of section 4.

## 8. Round G (user 2026-11-16) – done
No sideways scroll and no blank space on any Reputation screen; RPM-01, RPM-03, RPM-07 (+ Price history), RPM-11 Summary / Questions, the More filters drawers and all RPS screens redesigned; guest links open the guest's profile. Details and scripts: `docs/BUILD_LOG.md` "2026-11-16 G".
- Patterns to keep: RPM-03 cards `.rpm-blk` (+ `.rpm-blk__h`, `.rpm-blk2`); dashboard strips `.rpm-tstrip`; hotel cards `.rpm-hc`; filter drawers `.rpm-fdr`; RPS sections use the setup rail of `fds.css` (RPS is in its module list); module menu `.rps-nav` = 8 × 2 step tiles.
- Data: review guests are RS-18 guests (Ravi Kabir GP-0289, Claire Dubois GP-0348, Oliver Hughes GP-0263, Anna Schneider GP-0254, Marco Rossi GP-0235, Yuki Tanaka GP-0191, Fatima Al Mansoori GP-0132, Omar Al Farsi GP-0086, Parvathy Thomas GP-0016, Sanjay Nirav GP-0035). Their "matched booking" numbers still belong to other guests in RS-07 (older demo data) – to align when the demo story is next touched.
