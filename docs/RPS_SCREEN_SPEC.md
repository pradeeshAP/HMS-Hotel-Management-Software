# RPS – Reputation Setup: complete screen specification

Setup module for the Reputation Manager (RPM), built the same way as the project's other `*-setup` modules (for example Housekeeping Setup – HKS). Everything the hotel configures once lives here; RPM only uses it. **Every screen, field, column, button and target below must exist in the HTML.**

Codes: `RPS-nn` screens · `RPS-Dnn` drawers (off-canvas) · `RPS-Pnn` pop-ups · `RPS-Xnn` background processes · `RPS-Onn` outputs. Codes `GP, RES, FD, HK, MT, FO, CM, NT, UA, DA` are placeholders – map them to the project's real modules.

Hotel: The Fern Kochi, Series by Marriott (92 rooms: WGR 48, FCR 40, FCS 3, FPS 1). Proposed defaults below come from RPM-03 GM Approval; values marked (to confirm) are shown as defaults with a "To confirm" chip.

## Counts

| Main screens | Drawers | Pop-ups | Background processes | Outputs |
|---|---|---|---|---|
| 16 | 6 | 17 | 3 | 2 |

## Sidebar menu (Reputation Setup group)

| Menu item | Screen |
|---|---|
| Setup Home | RPS-01 |
| Review Sources | RPS-02 |
| Scores & Reply Rules | RPS-03 |
| Reply Templates | RPS-04 |
| AI Replies | RPS-05 |
| Departments & Topics | RPS-06 |
| Surveys | RPS-07 |
| Review Invitations | RPS-08 |
| Cases & Escalation | RPS-09 |
| Compensation | RPS-10 |
| Alerts | RPS-11 |
| Competitors | RPS-12 |
| Reports & Distribution | RPS-13 |
| Consent & Privacy | RPS-14 |
| Mobile & Notifications | RPS-15 |
| Settings Audit | RPS-16 |

Every RPS form screen has: Save, Cancel (discard), "Last changed by … on …" under each section, a "Pending GM approval" banner when a change needs approval (RPS-P11), and the unsaved-changes guard (RPS-P13). Every list has search, filters, column chooser, sort, Excel / PDF export and paging.

Settings that **need GM approval** when changed (BR): bad-review limit, reply time limits, approval rules, AI on/off, case time limits and escalation, compensation limits, consent texts and keep periods.

---

## RPS-01 Reputation Setup Home
- **Type:** Setup hub · **Used by:** System Administrator, GM, Guest Relations Manager · **Opened from:** Sidebar; RPM sidebar "Reputation Setup"; RPM-01 connection banner
- **Layout:** Progress bar on top (x of 15 areas complete); one card per setup area with status (Complete / Warning / Missing), count of records and warnings; Go-live readiness panel on the right.

**Cards (one per setup area)**

| Item | What it shows |
|---|---|
| Review sources | Connected / total websites; any Expired or Error |
| Scores & reply rules | Limits set; approvers set |
| Reply templates | Templates per language and type; missing combinations (warning) |
| AI replies | On / Off |
| Departments & topics | Departments with head; topics without department (warning) |
| Surveys | Default post-stay and in-stay surveys active |
| Review invitations | Default campaign set; review links present |
| Cases & escalation | Categories, time limits, escalation levels |
| Compensation | Types and role limits |
| Alerts | Rules active |
| Competitors | Competitors added |
| Reports | Default schedules |
| Consent & privacy | Consent texts per language; keep periods |
| Mobile & notifications | Set |
| Settings audit | Last change |

**Go-live readiness**

| Item | Check |
|---|---|
| Checks | At least Google and Booking.com connected; every topic mapped to a department; templates for positive / neutral / negative in English; approver set; post-stay survey active with consent text; review invitation has Google link; case time limits set; consent texts present |

**Buttons**

| Button | What happens | Goes to |
|---|---|---|
| Open card | Opens the setup screen of the card | RPS-02 … RPS-16 |
| Run validation | Checks setup and lists problems with links | RPS-X01 |
| Settings audit report | Produces the settings report | RPS-O01 |
| Import setup data | Opens import | RPS-P10 |
| Go to Reputation Manager | Opens RPM dashboard | RPM-01 |

---

## RPS-02 Review Sources & Connections
- **Type:** Setup list (cards) · **Used by:** System Administrator, GM · **Opened from:** Sidebar; RPS-01; RPM-01 banner

**Card / columns (one per website)**

| Item | What it shows |
|---|---|
| Website | Google, Booking.com, Expedia / Hotels.com, Airbnb, Tripadvisor, Agoda, MakeMyTrip, Goibibo, Manual import |
| Status | Pending, Connected, Syncing, Expired, Error, Disconnected |
| Listing | Listing name and ID |
| Reply method | From PMS (API) / On website (tracked) |
| Can read / can reply | Yes / No icons |
| Last sync | Date-time; reviews imported |

**Source settings (inside RPS-D01 for each website)**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Active | Toggle | M | — | On for connected |
| Listing ID | Display | A | From the website after authorizing | — |
| Reply method | Display | A | API when the website allows replies; else On website | From website |
| Extranet link | URL | C | Required when reply method is On website (Tripadvisor Management Center, Agoda YCS, InGo-MMT) | — |
| Check for new reviews every | Dropdown | M | 15, 30, 60 minutes (when no notifications) | 30 |
| Import history from | Date | O | Website limits apply (Booking.com 3 years) | 12 months back |
| Via channel manager | Toggle | O | For Agoda / MakeMyTrip / Goibibo if the channel manager relays reviews | Off |
| Public review link | URL | C | Needed for review invitations (Google, Tripadvisor) | — |

**Buttons**

| Button | What happens | Goes to |
|---|---|---|
| Connect | Opens the connect wizard | RPS-P01 |
| Open card | Opens the connection drawer | RPS-D01 |
| Download import template | Excel template for websites without API | RPS-O02 |

### RPS-D01 Connection Drawer
Content: status, listing, token expiry, source settings (table above), sync log (last 50: time, reviews in, errors).
Buttons: Save · Re-sync / Backfill → RPS-P03 · Re-authorize → RPS-P01 (step 3) · Disconnect → RPS-P02 · Close.

### RPS-P01 Connect Website Wizard
| Field | Type | Req. | Rules / validation | Default |
|---|---|---|---|---|
| Step 1 Website | Dropdown | M | Supported websites | — |
| Step 2 Instructions | Display | A | What to do in the website extranet (e.g. allow our system as connectivity partner on Booking.com / Expedia; Google owner login) | — |
| Step 3 Authorize | Button | M | Opens website login / partner request | — |
| Step 4 Listing | Dropdown | M | Listings returned | — |
| Step 5 Import history from | Date | O | Website limits | 12 months back |
Buttons: Back, Next, Authorize, Finish (status Connected, import starts), Cancel.

### RPS-P02 Disconnect Website
Field: Old reviews (Radio: Keep visible / Hide). Buttons: Disconnect, Cancel.

### RPS-P03 Re-sync / Backfill
Field: From / to (Date range, M, website limits). Buttons: Start, Cancel.

---

## RPS-03 Scores & Reply Rules
- **Type:** Setup form · **Used by:** GM (approve), Guest Relations Manager, System Administrator

**Score limits**

| Field | Type | Req. | Rules / validation | Default |
|---|---|---|---|---|
| Bad review below | Number (/100) | M | 20–90; needs approval | 60 |
| Good review from | Number (/100) | M | Greater than bad limit | 80 |
| Show ratings as | Radio | M | /5 and /100, /10 and /100 | /5 and /100 |

**Reply time limits**

| Field | Type | Req. | Rules / validation | Default |
|---|---|---|---|---|
| Reply time limit – bad review | Number (hours) | M | 1–168; needs approval | 24 |
| Reply time limit – other reviews | Number (hours) | M | 1–336; needs approval | 72 |
| Count only business hours | Toggle | O | — | Off |
| Business hours | Time range | C | When toggle on | 09:00–21:00 |
| Reply target | Number (%) | O | Monthly target for dashboard | 90 |
| Do not reply to reviews older than | Number (days) | O | At go-live / import | 30 |
| Auto-close reviews after | Number (days) | M | 7–90 | 30 |

**Approval**

| Field | Type | Req. | Rules / validation | Default |
|---|---|---|---|---|
| Approval needed for | Multi-select | M | Rating ≤ 2/5, AI draft, New user (first 20 replies), All replies; needs approval | Rating ≤ 2/5 |
| Approvers | Multi-select | M | Users with approve right (UA) | GM |
| Remind approver after | Number (hours) | O | — | 4 |

**Signatures** (table; Add opens RPS-P04)

| Column | Shows |
|---|---|
| Language · Name · Designation · Used for (all / bad reviews only) · Active | — |

**Buttons:** Save · Add signature → RPS-P04 · Edit → RPS-P04 · Cancel.

### RPS-P04 Signature Form
| Field | Type | Req. | Rules | Default |
|---|---|---|---|---|
| Language | Dropdown | M | One active signature per language and use | English |
| Name | Text | M | — | — |
| Designation | Text | M | — | Guest Relations Manager |
| Hotel line | Text | M | — | The Fern Kochi, Series by Marriott |
| Used for | Radio | M | All replies, Bad reviews only | All replies |
| Active | Toggle | M | — | On |

---

## RPS-04 Reply Templates
- **Type:** Setup list · **Used by:** Guest Relations Manager, System Administrator
- **Columns:** Name · Language · Type (Positive, Neutral, Negative) · Topic · Used (90 days) · Active
- **Buttons:** Add template → RPS-D03 · Edit → RPS-D03 · Deactivate → RPS-P12 · Import → RPS-P10
- Seed 10 templates: thank-you ×3, mixed ×3, complaint ×4 (English).

### RPS-D03 Template Editor Drawer
| Field | Type | Req. | Rules / validation | Default |
|---|---|---|---|---|
| Name | Text | M | Unique per language | — |
| Language | Dropdown | M | — | English |
| Type | Dropdown | M | Positive, Neutral, Negative | Positive |
| Topic | Dropdown | O | From RPS-06 | — |
| Text | Text area | M | 20–2,000 characters; placeholders allowed; policy check on save (no guest personal data, no offers) | — |
| Preview | Display | A | With sample data | — |
| Active | Toggle | M | — | On |
Buttons: Insert placeholder → RPS-P15 · Translate → RPS-P16 · Save · Cancel.

### RPS-P15 Placeholder Picker
List: {guest_first_name}, {hotel_name}, {manager_name}, {signature}, {stay_month}. Buttons: Insert, Cancel.

### RPS-P16 Translate Template
Field: Languages (Multi-select, M). Buttons: Translate (creates language copies to check), Cancel.

---

## RPS-05 AI Replies
- **Type:** Setup form · **Used by:** GM (approve), System Administrator

| Field | Type | Req. | Rules / validation | Default |
|---|---|---|---|---|
| AI reply drafts | Toggle | M | Needs approval; Post is always manual | On (to confirm) |
| Tone | Radio | M | Warm, Formal, Short | Warm |
| Reply languages | Multi-select | M | AI drafts in review language when in this list, else English | English, Hindi, Malayalam |
| Maximum length | Number (characters) | M | 300–2,000 | 900 |
| Facts AI may use | Display | A | Only text staff type in "Mention fix" (RPM-P10) | — |
| Never promise | Display | A | Refunds, compensation, free stays | — |
| Banned words / phrases | Tag list | O | Blocked in all replies | Discount, refund, free night, compensation |
| Policy checks | Display | A | Guest name / phone / email / room no.; offers; banned words; rude words; too long | Always on |
Buttons: Save · Test with a sample review (shows a draft in a pop-up RPS-P14) · Cancel.

---

## RPS-06 Departments & Topics
- **Type:** Setup lists (two tables) · **Used by:** GM, System Administrator

**Departments** – columns: Department · Head · Deputy · Open cases · Active. Buttons: Add / Edit → RPS-P05, Deactivate → RPS-P12.
Seed: Front Office, Housekeeping, Engineering, IT, F&B, Recreation (pool, gym, spa), Security, Management.

**Topics** – columns: Topic · Keywords · Department · Alert when bad · Default assignee · Active. Buttons: Add / Edit → RPS-D02.
Seed mapping: cleanliness, bathroom, linen, smell → Housekeeping; AC, plumbing, lights, TV, equipment noise → Engineering; Wi-Fi → IT; breakfast, restaurant, bar, room service → F&B; check-in, check-out, staff, billing → Front Office; pool, gym, spa → Recreation; location, value, general → Management. Alert topics: safety, hygiene, pests, theft, discrimination, illness.

### RPS-P05 Department Form
| Field | Type | Req. | Rules | Default |
|---|---|---|---|---|
| Name | Text | M | Unique | — |
| Head | Lookup | M | Users (UA) | — |
| Deputy | Lookup | O | Users | — |
| Linked operations module | Dropdown | O | HK, MT, FD, F&B, None (where tasks are created) | None |
| Active | Toggle | M | — | On |

### RPS-D02 Topic Mapping Drawer
| Field | Type | Req. | Rules | Default |
|---|---|---|---|---|
| Topic | Text | M | Unique | — |
| Keywords | Tag list | O | Extra words for this hotel | — |
| Department | Dropdown | M | RPS-06 | — |
| Alert when bad | Toggle | O | Urgent alert to GM and Duty Manager | Off |
| Default assignee | Lookup | O | User | Department head |
| Active | Toggle | M | — | On |
Buttons: Save, Cancel.

---

## RPS-07 Surveys (defaults and question bank)
- **Type:** Setup form + list · **Used by:** Guest Relations Manager, Marketing

**Defaults**

| Field | Type | Req. | Rules / validation | Default |
|---|---|---|---|---|
| Default post-stay survey | Lookup | M | Active surveys (RPM-08) | Post-stay 2026 |
| Default in-stay survey | Lookup | O | — | In-stay check |
| Post-stay send after check-out | Number (hours) | M | 0–168 | 24 |
| In-stay send after check-in | Number (hours) | M | 0–72 | 20 |
| In-stay minimum nights | Number | M | 1–14 | 2 |
| Send window | Time range | M | — | 09:00–20:00 |
| Channel order | Ordered multi-select | M | Email, WhatsApp, SMS | Email, WhatsApp |
| Sender identity | Dropdown | M | From NT | The Fern Kochi |
| Link valid for | Number (days) | M | 1–30 | 14 |
| Low-score limit for cases | Number (1–5) | M | — | 2 |
| One survey per guest every | Number (days) | M | 0–365 | 30 |
| Exclude | Multi-select | M | Staff stays, Complimentary, House use, Group master | All four |
| Branding | Logo upload, main colour, welcome text, thank-you text | O | PNG / JPG ≤ 1 MB | Hotel logo |
| Show review links on thank-you page | Display | A | Always on, for every respondent (no gating) | On |

**Question bank** – columns: Question · Type · Department · Languages · Used in surveys · Active. Buttons: Add / Edit → RPS-P06; Test survey → RPS-P14; Open survey builder → RPM-09.
Seed: NPS; overall stay; check-in; room cleanliness; bed and sleep; bathroom; breakfast; staff friendliness; value for money; Wi-Fi; comment; in-stay "How is your stay so far?" + "Anything we can do for you?".

### RPS-P06 Question Form
| Field | Type | Req. | Rules | Default |
|---|---|---|---|---|
| Question text | Text (per language) | M | ≤ 200 characters | — |
| Type | Dropdown | M | NPS 0–10, Rating 1–5, Single choice, Multiple choice, Yes / No, Text | Rating 1–5 |
| Options | List | C | Choice types; 2–10 | — |
| Department | Dropdown | O | RPS-06 | — |
| Create case when answer ≤ | Number | O | Overrides default | Default |
| Active | Toggle | M | — | On |

---

## RPS-08 Review Invitations (defaults)
- **Type:** Setup form · **Used by:** Guest Relations Manager, Marketing

| Field | Type | Req. | Rules / validation | Default |
|---|---|---|---|---|
| Invite websites | Multi-select | M | Websites with a public review link in RPS-02 | Google, Tripadvisor |
| Send after check-out | Number (hours) | M | 1–168; after the post-stay survey | 26 |
| Channel | Dropdown | M | Email, WhatsApp, SMS | Email |
| Default message (per language) | Text area | M | Must not mention rewards; same for every guest | Standard text |
| Delay if guest has an open case | Toggle | O | Delays only; never filters by score | Off |
| Tripadvisor Review Express | Toggle | O | Only via certified partner | Off (to confirm) |
| A/B subject testing allowed | Toggle | O | — | On |
Buttons: Save · Preview message → RPS-P14 · Open campaigns → RPM-12 · Cancel.

---

## RPS-09 Cases & Escalation
- **Type:** Setup form + list · **Used by:** GM (approve), System Administrator

**Time limits by priority**

| Field | Type | Req. | Rules | Default |
|---|---|---|---|---|
| Urgent | Number (minutes) | M | Needs approval | 15 |
| High / in-house guest | Number (minutes) | M | — | 30 |
| Medium | Number (hours) | M | — | 24 |
| Low | Number (hours) | M | — | 72 |

**Escalation**

| Field | Type | Req. | Rules | Default |
|---|---|---|---|---|
| Level 1 at due time | Multi-select | M | Roles / users | Department Head |
| Level 2 at × time limit | Number + Multi-select | M | 1–5 | 2 × → GM |
| Level 3 (urgent only) | Multi-select | O | — | Duty Manager |
| Auto-close resolved cases after | Number (hours) | M | — | 48 |
| Case number format | Text | M | Prefix + year + sequence | CS-YYYY-nnnnn |

**Auto-case rules**

| Field | Type | Req. | Rules | Default |
|---|---|---|---|---|
| From reviews | Toggle + Number | M | Matched guest and score below | On, 60 |
| From survey answers | Toggle | M | Answer ≤ low-score limit | On |
| From alert topics | Toggle | M | — | On |

**Case categories** – columns: Code · Category · Department · Default priority · Time limit override · Active. Buttons: Add / Edit → RPS-P07.
Seed: Cleanliness, Maintenance, Noise, Staff, F&B, Billing, Wi-Fi, Other.

### RPS-P07 Case Category Form
Fields: Code (Text, M, unique 2–6), Category (Text, M), Department (Dropdown, M), Default priority (Dropdown, M), Time limit override (Number, O), Creates task in (Radio: HK, MT, None), Active (Toggle). Buttons: Save, Cancel.

---

## RPS-10 Compensation
- **Type:** Setup list + form · **Used by:** GM (approve), Finance, System Administrator

**Compensation types** – columns: Type · Folio reason code · Posts to folio · Creates HK amenity task · Active. Buttons: Add / Edit → RPS-P08.
Seed: Fruit basket / cake (amenity task), F&B credit, Room discount, Late check-out, Room upgrade.

**Limits by role** (needs approval)

| Role | Limit per stay (₹) | Default |
|---|---|---|
| Front Office Manager | Currency | 2,500 |
| Guest Relations Manager | Currency | 2,500 |
| Duty Manager | Currency | 1,000 |
| GM | Display | No limit |
| Above limit | Display | Goes to approvals inbox (DA) |

### RPS-P08 Compensation Type Form
Fields: Type name (Text, M), Folio reason code (Lookup, C – FO reason codes), Posts to folio (Toggle), Creates HK amenity task (Toggle), Maximum value (Currency, O), Active (Toggle). Buttons: Save, Cancel.

---

## RPS-11 Alerts
- **Type:** Setup list · **Used by:** System Administrator, GM
- **Columns:** Rule name · Event · Condition summary · Recipients · Channels · Active
- **Defaults:** Quiet hours 23:00–07:00 (urgent ignores); daily digest 08:00.
- **Seed rules:** New bad review → GM + Guest Relations Manager (app, WhatsApp); Reply waiting approval → GM (reminder 4 h); Low in-stay score → FO Manager + Duty Manager; Case overdue → Dept Head / GM; Connection broken → Admin + GM (email); Reply rejected by website → author.
- **Buttons:** Add / Edit → RPS-D04 · On / off · Delete → RPS-P12.

### RPS-D04 Alert Rule Editor Drawer
| Field | Type | Req. | Rules | Default |
|---|---|---|---|---|
| Rule name | Text | M | Unique | — |
| Event | Dropdown | M | New review, Survey answer, Case overdue, Approval waiting, Connection problem, Reply rejected | New review |
| Conditions | Condition builder | O | Website, score below, keywords, VIP level, in-house, department | — |
| Recipients | Multi-select | M | Roles / users | — |
| Channels | Multi-select | M | App, Mobile push, Email, WhatsApp, SMS | App, Mobile push |
| Quiet hours | Time range | O | — | 23:00–07:00 |
| Digest | Dropdown | O | None, Hourly, Daily 08:00 | None |
| Active | Toggle | M | — | On |
Buttons: Test → RPS-P17 · Save · Cancel.

### RPS-P17 Test Alert
Shows channels used and delivery result. Buttons: Send, Close.

---

## RPS-12 Competitors
- **Type:** Setup list · **Used by:** GM, Marketing, Revenue Manager
- **Columns:** Hotel · Google · Tripadvisor · Booking.com · MakeMyTrip · Active · Last update
- **Settings:** Refresh every (Dropdown: Daily, Weekly; default Daily) · Maximum competitors (display: 8)
- **Buttons:** Add / Edit → RPS-P09 · Deactivate → RPS-P12 · View comparison → RPM-07
- Seed: 4 placeholder rows "Competitor 1 … 4 (to confirm)" – do not invent real hotel names.

### RPS-P09 Competitor Form
Fields: Hotel name (Text, M), Google listing (URL, O), Tripadvisor page (URL, O), Booking.com page (URL, O), MakeMyTrip page (URL, O), Active (Toggle). Buttons: Save, Cancel.

---

## RPS-13 Reports & Distribution
- **Type:** Setup list · **Used by:** GM, System Administrator
- **Columns:** Report (RPM-R01 … R07) · Frequency · Day / time · Recipients · Format · Active
- **Seed:** Monthly reputation report → GM, owner, 2nd 09:00 PDF; Department scorecard → each head, Monday 09:00; Owner pack → owner, monthly.
- **Report branding:** logo, footer text, show hotel address (toggle).
- **Buttons:** Add / Edit → RPS-D06 · Delete → RPS-P12 · Open reports → RPM-15.

### RPS-D06 Schedule Editor Drawer
Fields: Report (Dropdown, M), Filters (hotel, department), Frequency (Daily, Weekly, Monthly), Day / time, Recipients (users or emails, M), Format (PDF, Excel), Active. Buttons: Save, Cancel.

---

## RPS-14 Consent & Privacy
- **Type:** Setup form · **Used by:** GM (approve), System Administrator

| Field | Type | Req. | Rules / validation | Default |
|---|---|---|---|---|
| Consent text – surveys (per language) | Text area | M | Needs approval | Standard text |
| Consent text – review requests (per language) | Text area | M | Needs approval | Standard text |
| Consent text – offers (per language) | Text area | M | — | Standard text |
| Unsubscribe page text | Text area | M | Shown on RPM-21 | Standard text |
| Maximum messages per stay | Number | M | 1–5 | 3 |
| Keep guest contact in this module | Number (months) | M | 1–36; needs approval | 12 |
| Keep survey answers | Number (months) | M | 6–120 | 36 |
| Who may see guest email / phone | Multi-select | M | Roles | GM, Guest Relations Manager, Front Office Manager |
| Guest data request (export / delete) handled by | Lookup | M | User | System Administrator |
| Consent source | Display | A | Guest Profile (GP) – captured at booking / check-in | — |
Buttons: Save · Preview unsubscribe page → RPM-21 · Cancel.

---

## RPS-15 Mobile & Notifications
- **Type:** Setup form · **Used by:** System Administrator

| Field | Type | Req. | Rules | Default |
|---|---|---|---|---|
| Push alerts allowed for | Multi-select | M | Bad review, Approval waiting, Case assigned, Case overdue, Low in-stay score | All |
| Quick reply from mobile | Toggle | O | Only for users with post right | On |
| Approve from mobile | Toggle | O | — | On |
| Photo required to resolve maintenance cases | Toggle | O | — | On |
| Mobile languages | Multi-select | M | English, Malayalam, Hindi | English |
| WhatsApp business number | Phone | C | Required when WhatsApp is used | (to confirm) |
| SMS sender ID | Text | C | 6 letters | (to confirm) |
Buttons: Save · Send test push → RPS-P17 · Cancel.

---

## RPS-16 Settings Audit
- **Type:** List · **Used by:** System Administrator, GM, Auditor
- **Columns:** Date-time · User · Screen · Setting · Old value · New value · Approval status
- **Filters:** user, screen, date range, approval status
- **Buttons:** Row → RPS-D05 · Export (Excel) · Settings audit report → RPS-O01

### RPS-D05 Audit Entry Drawer
Content: user, time, device, record, before / after values, approval link (DA). Button: Close.

---

## Shared pop-ups

| Code | Pop-up | Opened from | Fields / content | Buttons |
|---|---|---|---|---|
| RPS-P10 | Import Setup Data | RPS-01, RPS-04 | Template (Dropdown: Templates, Topics & departments, Question bank, Case categories, Competitors), Download template, File (.xlsx ≤ 5 MB), Mode (Add new only / Add and update) | Validate, Import, Cancel |
| RPS-P11 | Send for GM Approval | Save on any setting that needs approval | Change summary (old → new), Reason (Text area, M) | Send, Cancel |
| RPS-P12 | Confirm Deactivate / Delete | Lists | Message; used records are deactivated, never deleted | Confirm, Cancel |
| RPS-P13 | Unsaved Changes | Leaving any form | Message | Save, Discard, Stay |
| RPS-P14 | Test / Preview Message | RPS-05, RPS-07, RPS-08 | Channel (Email / WhatsApp / SMS), Send to (own contact), Preview | Send, Close |

## Background processes

| Code | Process | What it does |
|---|---|---|
| RPS-X01 | Setup validation | Checks go-live readiness; results on RPS-01 with links |
| RPS-X02 | Audit logger | Writes old / new values, user, time |
| RPS-X03 | Approval request | Sends changes needing approval to DA; old value stays until approved |

## Outputs

| Code | Output | Format |
|---|---|---|
| RPS-O01 | Settings audit report | PDF – all settings with last change |
| RPS-O02 | Import templates | Excel per template type |
