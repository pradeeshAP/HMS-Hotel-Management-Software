# RPM – Reputation Manager: complete screen specification

Source: RPM-01 Functional Specification and RPM-02 Screen Inventory & Flows (v1.0, 16-11-2026). This file is the build checklist: **every screen, tab, drawer, pop-up, field, column, button and target below must exist in the HTML**. Codes in `GP, RES, FD, HK, MT, FO, CM, RM, NT, UA, DA, BI, WEB` are placeholders for the project's real modules – map them to the real module codes and screen paths before building.

> Configuration screens were moved to the setup module **RPS – Reputation Setup** (see RPS_SCREEN_SPEC.md). Wherever this file says a target in the left column below, link to the RPS screen instead.

| Old RPM code | Built as |
|---|---|
| RPM-05 | RPS-04 |
| RPM-14 | RPS-11 |
| RPM-16 | RPS-01 |
| RPM-16-1 | RPS-02 |
| RPM-16-2 | RPS-03 |
| RPM-16-3 | RPS-05 |
| RPM-16-4 | RPS-06 |
| RPM-16-5 | RPS-14 |
| RPM-16-6 | RPS-16 |
| RPM-D07 | RPS-D03 |
| RPM-D17 | RPS-D04 |
| RPM-D19 | RPS-D01 |
| RPM-D20 | RPS-D02 |
| RPM-D21 | RPS-D05 |
| RPM-P20 | RPS-P15 |
| RPM-P21 | RPS-P16 |
| RPM-P22 | RPS-P09 |
| RPM-P37 | RPS-P17 |
| RPM-P40 | RPS-P01 |
| RPM-P41 | RPS-P02 |
| RPM-P42 | RPS-P03 |

## Counts

| Main screens | Sub-screens / widgets | Drawers | Pop-ups | Off-screen processes | Outputs & reports |
|---|---|---|---|---|---|
| 24 | 46 | 16 | 38 | 13 | 12 |

(counts after moving the setup items to RPS)

## Users and roles

| Role | Typical person |
|---|---|
| General Manager (GM) | Head of hotel; approves replies to bad reviews |
| Guest Relations Manager | Daily inbox, replies, surveys, cases |
| Front Office Manager | In-house complaints, cases |
| Department Head | Executive Housekeeper, Chief Engineer, F&B Manager – own department only |
| Staff | Works on assigned cases (often mobile) |
| Marketing / Revenue Manager | Insights, competitors, invitations, reports |
| Owner (view only) | Dashboard, reports |
| System Administrator | Setup (RPS), connections, audit |

## Statuses (use exactly these names on badges)

| Object | Statuses |
|---|---|
| Review | New, In progress, Replied, Closed, Cannot reply, Removed by website |
| Reply | Draft, Waiting approval, Posting, Waiting for website, Live, Rejected, Failed, Marked as replied |
| Case | New, Assigned, In progress, Waiting on guest, Resolved, Closed, Reopened |
| Case priority | Low, Medium, High, Urgent |
| Survey | Draft, Active, Paused, Archived |
| Survey / invitation message | Scheduled, Suppressed, Sent, Delivered, Opened, Completed, Bounced, Expired |
| Website connection | Pending, Connected, Syncing, Expired, Error, Disconnected |

## Global elements (on every RPM screen)

- Top bar: property switcher (RPM-P01), period picker (RPM-P02), global search (RPM-P03), notifications bell (RPM-D01), user menu – reuse the project's existing shell/header; only add what is missing.
- Breadcrumb module › screen › record. Every list: search, filters, column chooser, sort, Excel / PDF export, print, row count, paging of 50.
- Unsaved-changes guard (RPM-P44); generic confirm (RPM-P43).
- Guest email / phone masked for roles without permission.

### RPM-D01 Notifications Drawer

- **Type:** Drawer (off-canvas, slides in from the right)
- **Purpose:** Latest alerts; open the review, case or approval; link to preferences
- **Opened from:** Bell icon (all screens)


**Content**

| Item | What it shows / does |
|---|---|
| Alert list | Icon, title, hotel, time; unread in bold; newest first; 50 latest |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Open item | Opens the review, approval or case | RPM-03, RPM-04, RPM-D15 |
| Mark all read | Clears the badge | stays on screen |
| Settings icon | Opens My Notification Preferences | RPM-P38 |
| Close (X, Esc, click outside) | Closes without saving | stays on screen |


#### RPM-P38 My Notification Preferences

- **Type:** Pop-up (modal)
- **Purpose:** Which alerts I get and on which channel.
- **Opened from:** RPM-D01


**Fields**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Alerts | Checkbox grid | O | Alert type × channel | From role |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Saves my preferences | stays on screen |
| Cancel | Closes without saving | stays on screen |


### RPM-P01 Property Switcher

- **Type:** Pop-up (modal)
- **Purpose:** Pick a hotel or all hotels (group users).
- **Opened from:** Header (all screens)


**Fields**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Hotel | Dropdown + search | M | Hotels user can access | Current |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Select / Apply | Reloads data / opens the chosen record | stays on screen |
| Cancel | Closes without saving | stays on screen |


### RPM-P02 Date Range Picker

- **Type:** Pop-up (modal)
- **Purpose:** Choose period and comparison period.
- **Opened from:** Header (all screens)


**Fields**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Period | Date range | M | Max 24 months | Last 30 days |
| Compare with | Dropdown | O | Previous period, Last year, None | Previous period |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Select / Apply | Reloads data / opens the chosen record | stays on screen |
| Cancel | Closes without saving | stays on screen |


### RPM-P03 Global Search

- **Type:** Pop-up (modal)
- **Purpose:** Search reviews, guests, booking numbers, cases.
- **Opened from:** Header (all screens)


**Fields**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Search text | Text | M | Min 2 characters; reviews, guests, booking no., case no. | — |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Select / Apply | Reloads data / opens the chosen record | RPM-03, RPM-D15 |
| Cancel | Closes without saving | stays on screen |


### RPM-P38 My Notification Preferences

- **Type:** Pop-up (modal)
- **Purpose:** Which alerts I get and on which channel.
- **Opened from:** RPM-D01


**Fields**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Alerts | Checkbox grid | O | Alert type × channel | From role |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Saves my preferences | stays on screen |
| Cancel | Closes without saving | stays on screen |


### RPM-P43 Confirm Delete / Deactivate

- **Type:** Pop-up (modal)
- **Purpose:** Generic confirmation.
- **Opened from:** Any list


**Content**

| Item | What it shows / does |
|---|---|
| Message | What will happen; used records are deactivated, never deleted |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Confirm | Does the action; audit logged | RPM-X11 |
| Cancel | Closes without saving | stays on screen |


### RPM-P44 Unsaved Changes

- **Type:** Pop-up (modal)
- **Purpose:** Save, discard or stay.
- **Opened from:** RPM-09, RPS-01 (setup)


**Content**

| Item | What it shows / does |
|---|---|
| Message | "You have unsaved changes" |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Saves and leaves | stays on screen |
| Discard | Leaves without saving | stays on screen |
| Stay | Back to the screen | stays on screen |
| Cancel | Closes without saving | stays on screen |


## Main screens

### RPM-01 Reputation Dashboard

- **Type:** Dashboard
- **Menu / entry:** Menu: Overview
- **Purpose:** Home page. Shows the reputation score, ratings, reply rate, reply time, NPS, open and overdue cases, score by website, top topics and a "needs attention" list.
- **Used by:** GM, Guest Relations Manager, Front Office Manager, Owner (view)
- **Opened from:** Sidebar menu, Login (default page)

- **Layout:** Filter bar on top (hotel, period, compare). KPI cards row; trend chart and score by website below; Needs attention panel and top topics on the right; competitor rank widget at the bottom.


**Filters**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Hotel | Dropdown | M | Hotels the user can access; group users can choose All hotels | Current hotel |
| Period | Dropdown | M | Last 7 / 30 / 90 days, This month, This year, Custom | Last 30 days |
| Compare with | Dropdown | O | Previous period, Same period last year, None | Previous period |
| Website | Multi-select | O | Google, Booking.com, Expedia / Hotels.com, Airbnb, Tripadvisor, Agoda, MakeMyTrip, Goibibo, Own survey, Imported | All |

**KPI cards (RPM-01-1)**

| Item | What it shows / does |
|---|---|
| Reputation score | Score /100 from RPM-X08; arrow and change vs compare period; "based on N reviews" |
| Average rating | Average rating /5 and /10 |
| Reviews | Number of reviews in the period; share from the last 90 days |
| Reply rate | Replied respondable reviews ÷ respondable reviews × 100 |
| Average reply time | Average hours/days from review date to reply live |
| NPS | From post-stay surveys (−100 to +100) |
| Open cases / Overdue | Count; overdue in red |

**Score trend & by website (RPM-01-2)**

| Item | What it shows / does |
|---|---|
| Trend chart | Score and review count per week; optional overlay of ADR and occupancy from Revenue Management (RM) |
| By website table | Website, reviews, average /100, reply rate, last sync time, connection status icon |

**Needs attention (RPM-01-3)**

| Item | What it shows / does |
|---|---|
| Bad reviews without reply | Score below the bad-review limit (RPS-03) with no live reply; time left to reply |
| Overdue cases | Cases past due time |
| Connection problems | Websites Expired or Error, with Fix link |
| Approvals waiting | Replies waiting more than 4 hours |

**Other widgets**

| Item | What it shows / does |
|---|---|
| Top topics | Top 5 good and top 5 bad topics with % change |
| Competitor rank | Our rank in the competitor set and gap to number 1 |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| KPI card | Opens the KPI details drawer | RPM-D02 |
| Needs attention item | Opens the bad review or overdue case | RPM-03, RPM-D15 |
| Top topic | Opens Insights filtered on the topic | RPM-06 |
| Connection error banner | Opens Settings > Connections | RPS-01 (setup) |
| Competitor rank | Opens Competitors | RPM-07 |
| Customize | Opens Customize Dashboard | RPM-P04 |
| Export | Opens Export Dashboard | RPM-P05 |
| Hotel / date | Change hotel or period; reloads all numbers | RPM-P01, RPM-P02 |

**Tabs / sections**

| Code | Name | Content |
|---|---|---|
| RPM-01-1 | KPI cards section | Score, rating, reviews, reply rate, reply time, NPS, open / overdue cases |
| RPM-01-2 | Score trend & by-website section | Trend chart and table per website |
| RPM-01-3 | Needs attention panel | Bad reviews without reply, overdue cases, broken connections |

**Data:** reads Daily scores (RPM-X08), cases, connections, RM ADR / occupancy · writes — (view only) · sends to RPM-02, RPM-13, RPM-06, RPS-01 (setup)


#### RPM-D02 KPI Details Drawer

- **Type:** Drawer (off-canvas, slides in from the right)
- **Purpose:** How a number is worked out, breakdown by website, trend, link to the list
- **Opened from:** RPM-01


**Content**

| Item | What it shows / does |
|---|---|
| Definition | How the number is worked out |
| Breakdown | By website and by week |
| View list | Link to filtered list |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| View list | Opens the inbox or cases filtered for this number | RPM-02, RPM-13 |
| Close | Closes the drawer | stays on screen |


#### RPM-P04 Customize Dashboard

- **Type:** Pop-up (modal)
- **Purpose:** Show, hide and reorder dashboard sections.
- **Opened from:** RPM-01


**Fields**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Sections | Checkbox list (drag to order) | O | Dashboard sections | All on |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Saves layout for this user | stays on screen |
| Cancel | Closes without saving | stays on screen |


#### RPM-P05 Export Dashboard

- **Type:** Pop-up (modal)
- **Purpose:** Download PDF now or go to schedule.
- **Opened from:** RPM-01


**Fields**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Format | Radio | M | PDF | PDF |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Download PDF | Downloads the dashboard | stays on screen |
| Schedule | Opens Schedule Report | RPM-P39 |
| Cancel | Closes without saving | stays on screen |


### RPM-02 Review Inbox

- **Type:** List
- **Menu / entry:** Menu: Reviews
- **Purpose:** One list of every review from every connected website, with tabs, filters, search, assignment and bulk actions.
- **Used by:** Guest Relations Manager, GM, Front Office Manager, Department Heads (own department only)
- **Opened from:** Sidebar menu, RPM-01, RPM-D01

- **Layout:** Tabs on top (RPM-02-1 to -5) with counts; search box; Filter button (RPM-D03); saved views; table with check-boxes; bulk bar appears when rows are selected.


**Columns**

| Item | What it shows / does |
|---|---|
| Website | Logo of the source |
| Rating | Stars /5 and original score (e.g. 8.6/10) |
| Guest | Reviewer name and country; link icon when matched to a booking |
| Review date / Stay date | Dates in DD-MM-YYYY |
| Text | First 160 characters; translated marker |
| Topics | Up to 3 topic chips coloured good / bad |
| Status | New, In progress, Replied, Closed, Cannot reply, Removed by website |
| Reply status | Draft, Waiting approval, Waiting for website, Live, Rejected, Failed, Marked as replied |
| Time left | Time left to reply (SLA from RPS-03); red when overdue |
| Assigned to | User |

**Search and quick filters**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Search | Text | O | Searches review text, guest name, booking number | — |
| Saved view | Dropdown | O | User's saved views and shared views | None |
| Sort | Dropdown | O | Newest, Oldest, Lowest score, Time left | Time left |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Tabs | Switch between All, Needs reply, My reviews, Replied, Closed | RPM-02-1 … RPM-02-5 |
| Filter | Opens the filters drawer | RPM-D03 |
| Click row | Opens the quick view drawer | RPM-D04 |
| Open | Opens the full review | RPM-03 |
| Select many > Assign / Tag | Opens Bulk Assign / Tag | RPM-P07 |
| Import | Opens Import Reviews (CSV) | RPM-P08 |
| Search | Searches text, guest name, booking number | stays on screen |

**Tabs / sections**

| Code | Name | Content |
|---|---|---|
| RPM-02-1 | All tab | Every review |
| RPM-02-2 | Needs reply tab | Respondable reviews without a live reply |
| RPM-02-3 | My reviews tab | Reviews assigned to me |
| RPM-02-4 | Replied tab | Reviews with a live reply |
| RPM-02-5 | Closed tab | Closed, cannot-reply and removed reviews |

**Data:** reads Reviews, review topics, assignees (UA) · writes Assignee, tags, saved views · sends to RPM-03


#### RPM-D03 Inbox Filters Drawer

- **Type:** Drawer (off-canvas, slides in from the right)
- **Purpose:** Website, rating, good/bad, status, reply status, topic, department, date, assignee, language, matched
- **Opened from:** RPM-02


**Filters**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Website | Multi-select | O | Google, Booking.com, Expedia / Hotels.com, Airbnb, Tripadvisor, Agoda, MakeMyTrip, Goibibo, Own survey, Imported | All |
| Rating | Range | O | 1–5 stars | All |
| Good / bad | Multi-select | O | Good, Neutral, Bad | All |
| Status | Multi-select | O | Review statuses | All |
| Reply status | Multi-select | O | Reply statuses | All |
| Topic / department | Multi-select | O | From RPS-06 | All |
| Review date | Date range | O | — | Period |
| Assigned to | Lookup | O | Users | All |
| Language | Multi-select | O | — | All |
| Matched to booking | Dropdown | O | Yes, No, Suggested | All |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Apply | Filters the inbox | stays on screen |
| Save view | Opens Save View | RPM-P06 |
| Clear | Clears all filters | stays on screen |
| Close (X, Esc, click outside) | Closes without saving | stays on screen |


#### RPM-P06 Save View

- **Type:** Pop-up (modal)
- **Purpose:** Name and share a filter set.
- **Opened from:** RPM-D03


**Fields**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| View name | Text | M | Unique per user | — |
| Share with team | Toggle | O | — | Off |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Saves the view as a tab | stays on screen |
| Cancel | Closes without saving | stays on screen |


#### RPM-D04 Review Quick View Drawer

- **Type:** Drawer (off-canvas, slides in from the right)
- **Purpose:** Full text, rating, quick reply, open full
- **Opened from:** RPM-02


**Content**

| Item | What it shows / does |
|---|---|
| Review | Full text and rating |
| Quick reply | Text area; Post allowed only for good reviews without approval rule |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Quick reply | Saves a draft or posts (positive reviews only) | RPM-X04 |
| Open full | Opens Review Details | RPM-03 |
| Close (X, Esc, click outside) | Closes without saving | stays on screen |


#### RPM-P07 Bulk Assign / Tag

- **Type:** Pop-up (modal)
- **Purpose:** Assign or tag many reviews.
- **Opened from:** RPM-02


**Fields**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Assign to | Lookup | O | User | — |
| Add tags | Tag list | O | — | — |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Apply | Assigns / tags the selected reviews; audit logged | RPM-X11 |
| Cancel | Closes without saving | stays on screen |


#### RPM-P08 Import Reviews (CSV)

- **Type:** Pop-up (modal)
- **Purpose:** Upload, map columns, preview, import reviews from websites without API.
- **Opened from:** RPM-02


**Fields**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Website | Dropdown | M | Websites without API | — |
| File | File upload | M | .xlsx / .csv up to 5 MB; template provided | — |
| Column mapping | Mapping grid | M | Date, rating, scale, text, reviewer, stay date, review ID | Auto-matched |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Validate | Checks each row; shows errors | stays on screen |
| Import | Imports valid rows; processing runs in RPM-X02 | RPM-X02 |
| Cancel | Closes without saving | stays on screen |

**Data:** reads — · writes Saves: imported reviews (website, date, rating, text, guest) · sends to RPM-X02


### RPM-03 Review Details

- **Type:** Detail
- **Menu / entry:** Opened from list
- **Purpose:** One review in full: text with good and bad parts marked, translation, matched booking and guest, reply editor, reply history and internal notes.
- **Used by:** Guest Relations Manager, GM, Front Office Manager, Department Heads
- **Opened from:** RPM-02, RPM-D04, RPM-04, RPM-06, RPM-D01, RPM-P03

- **Layout:** Header with website, rating, sub-ratings, dates, language and Open original link; left side tabs (RPM-03-1, -2, -4, -5); right side reply panel (RPM-03-3) always visible; banner on top when the last reply failed or was rejected.


**Header (display)**

| Item | What it shows / does |
|---|---|
| Website / link | Source logo; Open original opens the review on the website |
| Rating | Original score, score /100, sub-ratings (cleanliness, staff, location, value, comfort, facilities, Wi-Fi where given) |
| Reviewer | Name, country, traveller type (couple, family, business, solo) |
| Dates | Stay date, review date |
| Status / assignee | Review status, reply status, assigned user, time left |

**Review tab (RPM-03-1)**

| Item | What it shows / does |
|---|---|
| Text | Title, positive text, negative text (Booking.com style) or full text; good parts green, bad parts red |
| Translate | Toggle to show the hotel-language translation |
| Topics | Topic chips with department |

**Guest & Stay tab (RPM-03-2)**

| Item | What it shows / does |
|---|---|
| Matched booking | Booking no., OTA booking ID, room no., room type, dates, rate plan, source; match % and Confirm / Change (RPM-D05) |
| Guest | Name, VIP level, stays, previous reviews and NPS, open cases (from GP) |

**Reply panel (RPM-03-3)**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Reply text | Text area | M | Max length per website (e.g. Google 4,096 characters); placeholders filled before posting | Empty or last draft |
| Language | Dropdown | M | Languages of the hotel templates | Review language |
| Signature | Dropdown | O | Signatures from RPS-05 | Default for language |
| Approver | Lookup | C | Required when approval rule applies (RPS-05) | Default approver |
| AI draft used | Auto | A | Set when RPM-P10 inserted text | No |

**History tab (RPM-03-4)**

| Item | What it shows / does |
|---|---|
| Timeline | Every reply version, status change, approval and website answer with user and time |

**Notes tab (RPM-03-5)**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Internal note | Text area | O | Never public; @mention a user to notify | — |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Translate | Shows the review in the hotel language | stays on screen |
| Template | Opens Template Picker | RPM-P09 |
| Write with AI | Opens AI Reply Options | RPM-P10 |
| Save draft | Saves the reply as Draft; audit logged | RPM-X11 |
| Send for approval | Runs policy check, then opens Send for Approval | RPM-P11, RPM-P12 |
| Post reply | Runs policy check, then opens Confirm Post; posting runs in RPM-X04 | RPM-P11, RPM-P13 |
| Reply on website | For websites without reply API | RPM-P14 |
| Match booking | Opens the match booking drawer | RPM-D05 |
| Create case | Opens Create Case prefilled from the review | RPM-P15 |
| Cannot reply | Opens Cannot Reply | RPM-P16 |
| Assign | Opens Assign Review | RPM-P17 |
| Open original | Opens the review on the website (new tab) | WEB |

**Tabs / sections**

| Code | Name | Content |
|---|---|---|
| RPM-03-1 | Review tab | Text with good parts green and bad parts red, topic chips, translate |
| RPM-03-2 | Guest & Stay tab | Matched booking, room, dates, source, past stays and reviews, open cases |
| RPM-03-3 | Reply panel | Reply editor, template and AI buttons, character count, post buttons |
| RPM-03-4 | History tab | Every reply version and status change with user and time |
| RPM-03-5 | Notes tab | Internal notes (never public) |

**Data:** reads Review, topics, matched booking (RES), guest (GP), templates · writes Reply draft, reply status, notes, assignment, case · sends to RPM-X04, RPM-X06, GP, audit


#### RPM-D05 Match Booking Drawer

- **Type:** Drawer (off-canvas, slides in from the right)
- **Purpose:** Suggested bookings with match %, search, confirm or unlink
- **Opened from:** RPM-03


**Fields**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Suggested bookings | Radio list | O | Bookings with match % (OTA ID, name, dates) | Best match |
| Search reservation | Lookup | O | Booking no., guest name, room, dates | — |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Confirm match | Links review to the booking and guest; writes to GP | GP |
| Unlink | Removes the link | stays on screen |
| Search | Search reservations (RES) | RES |
| Close (X, Esc, click outside) | Closes without saving | stays on screen |

**Data:** reads Reservations (RES), guests (GP) · writes Saves: booking link, match confidence · sends to GP, RES


#### RPM-P09 Template Picker

- **Type:** Pop-up (modal)
- **Purpose:** Find and insert a reply template.
- **Opened from:** RPM-03-3


**Fields**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Search | Text | O | — | — |
| Language / type | Dropdown | O | — | Review language; type from score |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Insert | Puts the template text into the reply | stays on screen |
| Cancel | Closes without saving | stays on screen |


#### RPM-P10 AI Reply Options

- **Type:** Pop-up (modal)
- **Purpose:** Tone, language, regenerate, insert AI draft.
- **Opened from:** RPM-03-3


**Fields**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Tone | Radio | M | Warm, Formal, Short | From RPS-05 |
| Language | Dropdown | M | — | Review language |
| Mention fix | Text | O | E.g. "AC replaced on 12-11" (only facts staff enter) | — |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Generate | Creates a draft in the review language | stays on screen |
| Insert | Puts the draft into the reply | stays on screen |
| Cancel | Closes without saving | stays on screen |


#### RPM-P11 Policy Warning

- **Type:** Pop-up (modal)
- **Purpose:** Shows personal data, offers or rude words found in the reply.
- **Opened from:** RPM-03-3, RPM-D06


**Content**

| Item | What it shows / does |
|---|---|
| Problems found | Personal data (guest name, phone, email, room number), offer or discount, banned words, rude words, too long for website |
| Highlight | Problem words highlighted in the text |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Edit | Back to the reply | stays on screen |
| Continue | Continues to approval or posting | RPM-P12, RPM-P13 |
| Cancel | Closes without saving | stays on screen |


#### RPM-P12 Send for Approval

- **Type:** Pop-up (modal)
- **Purpose:** Choose approver and add a note.
- **Opened from:** RPM-03-3


**Fields**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Approver | Lookup | M | Users with approve right | Default approver |
| Note | Text area | O | — | — |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Send | Reply status = Waiting approval; approver alerted | RPM-04, RPM-X07 |
| Cancel | Closes without saving | stays on screen |

**Data:** reads — · writes Saves: approver, note; reply status Waiting approval · sends to RPM-04


#### RPM-P13 Confirm Post

- **Type:** Pop-up (modal)
- **Purpose:** Final preview before posting.
- **Opened from:** RPM-03-3


**Content**

| Item | What it shows / does |
|---|---|
| Preview | Final text, website, will be moderated yes/no |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Post | Reply status = Posting | RPM-X04 |
| Cancel | Closes without saving | stays on screen |


#### RPM-P14 Reply on Website

- **Type:** Pop-up (modal)
- **Purpose:** Copy reply, open website, mark as replied (websites without reply API).
- **Opened from:** RPM-03-3


**Fields**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| I have posted it | Checkbox | M | Must be ticked to mark as replied | Unticked |

**Content**

| Item | What it shows / does |
|---|---|
| Reply text | Read-only with Copy |
| Open website | Link to the review / extranet |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Copy reply | Copies the text | stays on screen |
| Open website | Opens the website (new tab) | WEB |
| Mark as replied | Status = Marked as replied | stays on screen |
| Cancel | Closes without saving | stays on screen |


#### RPM-P15 Create Case

- **Type:** Pop-up (modal)
- **Purpose:** Raise a case for a department.
- **Opened from:** RPM-03, RPM-13, RPM-D13


**Fields**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Department | Dropdown | M | — | From topic |
| Category | Dropdown | M | See RPM-D15 | From topic |
| Description | Text area | M | — | From origin |
| Priority | Dropdown | M | — | Medium; High when in-house |
| Assign to | Lookup | O | Users in department | Rule |
| Guest / room | Lookup | O | — | From origin |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Create | Creates the case; assignee alerted | RPM-X06, RPM-D15 |
| Cancel | Closes without saving | stays on screen |

**Data:** reads Review / survey context · writes Saves: department, problem, priority, assignee, due time · sends to RPM-X06


#### RPM-P16 Cannot Reply

- **Type:** Pop-up (modal)
- **Purpose:** Mark a review as not respondable with a reason.
- **Opened from:** RPM-03


**Fields**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Reason | Dropdown | M | Score only, Website does not allow, Spam / fake (reported), Duplicate, Other | — |
| Note | Text area | C | Required for Other | — |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Review status = Cannot reply | stays on screen |
| Cancel | Closes without saving | stays on screen |


#### RPM-P17 Assign Review

- **Type:** Pop-up (modal)
- **Purpose:** Assign the review to a user.
- **Opened from:** RPM-03


**Fields**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Assign to | Lookup | M | Users with reply right | — |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Assign | Assigns; user alerted | RPM-X07 |
| Cancel | Closes without saving | stays on screen |


### RPM-04 Approval Queue

- **Type:** List
- **Menu / entry:** Menu: Reviews
- **Purpose:** Replies waiting for a manager to approve before they are posted to the website.
- **Used by:** GM, Guest Relations Manager
- **Opened from:** Sidebar menu, RPM-D01

- **Layout:** Tabs Waiting / Approved / Rejected; table; click row opens RPM-D06.


**Columns**

| Item | What it shows / does |
|---|---|
| Review | Website, rating, first line |
| Reply | First line of reply |
| Author | User who wrote it |
| Waiting since | Hours waiting; amber after 4 h, red after 12 h |
| Reason for approval | Low rating, AI draft, new user |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Tabs | Waiting, Approved, Rejected | RPM-04-1 … RPM-04-3 |
| Click row | Opens the approval drawer | RPM-D06 |
| Select many > Approve | Opens Bulk Approve (positive reviews only) | RPM-P19 |
| Open review | Opens the full review | RPM-03 |

**Tabs / sections**

| Code | Name | Content |
|---|---|---|
| RPM-04-1 | Waiting tab | Replies waiting for approval |
| RPM-04-2 | Approved tab | Approved replies |
| RPM-04-3 | Rejected tab | Rejected replies with comment |

**Data:** reads Replies waiting approval · writes Approve / reject, edited text · sends to RPM-X04, author (alert)


#### RPM-D06 Approval Drawer

- **Type:** Drawer (off-canvas, slides in from the right)
- **Purpose:** Review and reply side by side, edit, approve, reject
- **Opened from:** RPM-04


**Fields**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Reply text | Text area | M | Policy check on save | Author text |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Approve | Sends the reply for posting | RPM-X04 |
| Edit | Edits text, then policy check | RPM-P11 |
| Reject | Opens Reject Reply | RPM-P18 |
| Close (X, Esc, click outside) | Closes without saving | stays on screen |


#### RPM-P18 Reject Reply

- **Type:** Pop-up (modal)
- **Purpose:** Reject with a comment to the author.
- **Opened from:** RPM-D06, RPM-M04


**Fields**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Comment to author | Text area | M | Min 10 characters | — |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Reject | Reply back to Draft; author alerted | RPM-X07 |
| Cancel | Closes without saving | stays on screen |


#### RPM-P19 Bulk Approve

- **Type:** Pop-up (modal)
- **Purpose:** Approve many replies to positive reviews.
- **Opened from:** RPM-04


**Content**

| Item | What it shows / does |
|---|---|
| Summary | Number of replies; only replies to good reviews can be bulk approved |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Approve all | Sends all for posting | RPM-X04 |
| Cancel | Closes without saving | stays on screen |


### RPM-06 Insights

- **Type:** Analysis
- **Menu / entry:** Menu: Insights
- **Purpose:** What guests talk about: topics, good vs bad mentions, department scores, common words and trends.
- **Used by:** GM, Department Heads, Marketing
- **Opened from:** Sidebar menu, RPM-01

- **Layout:** Filter bar (period, website, traveller type, country, room type); tabs RPM-06-1 to -4.


**Filters**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Period | Dropdown | M | As RPM-01 | Last 90 days |
| Website | Multi-select | O | Google, Booking.com, Expedia / Hotels.com, Airbnb, Tripadvisor, Agoda, MakeMyTrip, Goibibo, Own survey, Imported | All |
| Traveller type | Multi-select | O | Couple, Family, Business, Solo, Group | All |
| Room type | Multi-select | O | From Reservations | All |
| Include survey comments | Toggle | O | — | On |

**Topics tab (RPM-06-1)**

| Item | What it shows / does |
|---|---|
| Topic | Topic name and department |
| Mentions | Count |
| % good / % bad | Share of mentions |
| Trend | Change vs previous period |
| Impact | How much the topic moves the overall score (high / medium / low) |

**Departments tab (RPM-06-2)**

| Item | What it shows / does |
|---|---|
| Department card | Score /100, change, top 3 complaints, open cases, average time to fix |

**Words tab (RPM-06-3)**

| Item | What it shows / does |
|---|---|
| Word list | Most used good and bad words and phrases |

**Trends tab (RPM-06-4)**

| Item | What it shows / does |
|---|---|
| Line chart | Chosen topics by week |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Tabs | Topics, Departments, Words, Trends | RPM-06-1 … RPM-06-4 |
| Click topic | Opens the topic drawer | RPM-D08 |
| Click department | Opens the department drawer | RPM-D09 |
| Edit mapping | Opens Settings > Departments & Topics | RPS-01 (setup) |
| Export | Exports the table to Excel | stays on screen |

**Tabs / sections**

| Code | Name | Content |
|---|---|---|
| RPM-06-1 | Topics tab | Topic, mentions, % good / bad, trend, impact |
| RPM-06-2 | Departments tab | Score card per department |
| RPM-06-3 | Words tab | Most used good and bad words |
| RPM-06-4 | Trends tab | Topic lines over time |

**Data:** reads Review topics, survey answers, topic settings · writes — · sends to RPM-15


#### RPM-D08 Topic Drawer

- **Type:** Drawer (off-canvas, slides in from the right)
- **Purpose:** Sentences, trend, good vs bad, open review
- **Opened from:** RPM-06


**Content**

| Item | What it shows / does |
|---|---|
| Sentences | Each mention with polarity, website, date; link to review |
| Trend | Weekly mentions good vs bad |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Open sentence | Opens the review | RPM-03 |
| Close (X, Esc, click outside) | Closes without saving | stays on screen |


#### RPM-D09 Department Drawer

- **Type:** Drawer (off-canvas, slides in from the right)
- **Purpose:** Score history, top complaints, open cases
- **Opened from:** RPM-06


**Content**

| Item | What it shows / does |
|---|---|
| Score history | Monthly |
| Top complaints | Top 5 |
| Open cases | Count and link |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Open cases | Opens Cases filtered on the department | RPM-13 |
| Close (X, Esc, click outside) | Closes without saving | stays on screen |


### RPM-07 Competitors

- **Type:** Analysis
- **Menu / entry:** Menu: Insights
- **Purpose:** Our score, rating and review count against nearby competitor hotels, with rank and topic gaps.
- **Used by:** GM, Marketing, Revenue Manager
- **Opened from:** Sidebar menu, RPM-01

- **Layout:** Tabs Ranking, Trends, Topic gaps; Add competitor button.


**Ranking tab (RPM-07-1)**

| Item | What it shows / does |
|---|---|
| Hotel | Our hotel highlighted |
| Score /100 | Public score |
| Average rating | Per website |
| Reviews | Count in period |
| Rank | Position in the set |

**Trends tab (RPM-07-2)**

| Item | What it shows / does |
|---|---|
| Chart | Score per hotel by month |

**Topic gaps tab (RPM-07-3)**

| Item | What it shows / does |
|---|---|
| Topic | Topics where a competitor scores higher; gap in points |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Tabs | Ranking, Trends, Topic gaps | RPM-07-1 … RPM-07-3 |
| Add competitor | Opens Add / Edit Competitor | RPS-P09 (setup) |
| Click hotel | Opens the competitor drawer | RPM-D10 |

**Tabs / sections**

| Code | Name | Content |
|---|---|---|
| RPM-07-1 | Ranking tab | Hotel, score, rating, reviews, rank |
| RPM-07-2 | Trends tab | Score comparison over time |
| RPM-07-3 | Topic gaps tab | Topics where competitors do better |

**Data:** reads Competitor list and scores, our daily score · writes Competitors (via RPS-P09) · sends to RPM-01, RM


#### RPM-D10 Competitor Drawer

- **Type:** Drawer (off-canvas, slides in from the right)
- **Purpose:** Score per website, history, edit, remove
- **Opened from:** RPM-07


**Content**

| Item | What it shows / does |
|---|---|
| Per website | Score, rating, count, last update |
| History | Monthly chart |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Edit | Opens Add / Edit Competitor | RPS-P09 (setup) |
| Remove | Opens confirmation | RPM-P43 |
| Close (X, Esc, click outside) | Closes without saving | stays on screen |


### RPM-08 Surveys

- **Type:** List
- **Menu / entry:** Menu: Surveys
- **Purpose:** List of all guest surveys with type, status, sent count, answer rate and NPS.
- **Used by:** Guest Relations Manager, Marketing
- **Opened from:** Sidebar menu

- **Layout:** Tabs Active / Draft / Archived; New survey button.


**Columns**

| Item | What it shows / does |
|---|---|
| Name | Survey name |
| Type | In-stay, Post-stay, Event, Restaurant |
| Status | Draft, Active, Paused, Archived |
| Sent | Messages sent in period |
| Answer rate | Completed ÷ delivered |
| NPS | Score |
| Last answer | Date-time |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Tabs | Active, Draft, Archived | RPM-08-1 … RPM-08-3 |
| New survey | Opens Create Survey | RPM-P23 |
| Edit | Opens the survey builder | RPM-09 |
| Results | Opens survey results | RPM-11 |
| Pause / Archive | Opens confirmation | RPM-P43 |

**Tabs / sections**

| Code | Name | Content |
|---|---|---|
| RPM-08-1 | Active tab | Live surveys |
| RPM-08-2 | Draft tab | Unpublished surveys |
| RPM-08-3 | Archived tab | Old surveys (answers kept) |

**Data:** reads Surveys · writes Status (pause, archive) · sends to RPM-X05


#### RPM-P23 Create Survey

- **Type:** Pop-up (modal)
- **Purpose:** Name, type, start from template or blank.
- **Opened from:** RPM-08


**Fields**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Survey name | Text | M | — | — |
| Type | Dropdown | M | In-stay, Post-stay, Event, Restaurant | Post-stay |
| Start from | Radio | M | Hotel template, Copy of survey, Blank | Hotel template |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Create | Opens the builder | RPM-09 |
| Cancel | Closes without saving | stays on screen |

**Data:** reads — · writes Saves: name, type, start template · sends to RPM-09


### RPM-09 Survey Builder

- **Type:** Builder
- **Menu / entry:** Opened from RPM-08
- **Purpose:** Create and edit a survey: questions, departments, logic, design, languages and settings.
- **Used by:** Guest Relations Manager, Marketing
- **Opened from:** RPM-08, RPM-P23

- **Layout:** Left: question list (drag to order). Centre: selected question editor. Right: question settings. Tabs on top (RPM-09-1 to -4). Buttons Preview, Test send, Sending rules, Publish.


**Survey header**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Survey name | Text | M | Unique per hotel; 3–80 characters | — |
| Type | Dropdown | M | In-stay, Post-stay, Event, Restaurant | Post-stay |
| Status | Display | A | Draft, Active, Paused, Archived | Draft |

**Design tab (RPM-09-2)**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Logo | File upload | O | PNG / JPG up to 1 MB | Hotel logo |
| Main colour | Colour | O | Hex | Hotel colour |
| Welcome text | Text area | O | Max 300 characters | Standard text |
| Thank-you text | Text area | O | Max 300 characters | Standard text |

**Languages tab (RPM-09-3)**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Languages | Multi-select | M | At least one; every question needs text in each language before publish | English |
| Auto-translate | Button | — | Fills missing translations for review | — |

**Settings tab (RPM-09-4)**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Link valid for | Number (days) | M | 1–30 | 14 |
| Anonymous answers | Toggle | O | When on, answers are not linked to the guest profile | Off |
| Consent text | Display | A | From RPS-14 | — |
| Low-score limit for cases | Number | M | Rating at or below this creates a case (1–5) | 2 |
| Show review links on thank-you page | Toggle | M | Always shown to every respondent when on | On |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Tabs | Questions, Design, Languages, Settings | RPM-09-1 … RPM-09-4 |
| Add question | Opens the add question drawer | RPM-D11 |
| Click question | Opens question settings | RPM-D12 |
| Preview | Opens Survey Preview | RPM-P25 |
| Test send | Opens Test Send | RPM-P26 |
| Sending rules | Opens the sending rules screen | RPM-10 |
| Publish | Opens Publish Survey | RPM-P27 |
| Leave unsaved | Warns about unsaved changes | RPM-P44 |

**Tabs / sections**

| Code | Name | Content |
|---|---|---|
| RPM-09-1 | Questions tab | Add, order, copy, delete questions |
| RPM-09-2 | Design tab | Logo, colours, welcome and thank-you text |
| RPM-09-3 | Languages tab | Languages and translations |
| RPM-09-4 | Settings tab | Link expiry, anonymous, consent text, link to RPM-10 |

**Data:** reads Survey, question bank, departments · writes Survey, questions, logic, design, languages · sends to RPM-X05, RPM-18


#### RPM-D11 Add Question Drawer

- **Type:** Drawer (off-canvas, slides in from the right)
- **Purpose:** Question types: NPS, rating, choice, text, yes/no
- **Opened from:** RPM-09


**Question types**

| Item | What it shows / does |
|---|---|
| Types | NPS (0–10), Rating (1–5 stars), Single choice, Multiple choice, Yes / No, Text, Matrix (rate several items) |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Pick type | Adds the question to the survey | stays on screen |
| Close (X, Esc, click outside) | Closes without saving | stays on screen |


#### RPM-D12 Question Settings Drawer

- **Type:** Drawer (off-canvas, slides in from the right)
- **Purpose:** Required, department, low-score limit, logic
- **Opened from:** RPM-09


**Fields**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Question text | Text | M | Per language; max 200 characters | — |
| Required | Toggle | M | — | Off |
| Department | Dropdown | O | From RPS-06 | — |
| Options | List | C | For choice questions; 2–10 options | — |
| Create case when answer ≤ | Number | O | Overrides survey low-score limit | Survey limit |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Logic | Opens Logic / Branching | RPM-P24 |
| Save | Saves settings | stays on screen |
| Close (X, Esc, click outside) | Closes without saving | stays on screen |


#### RPM-P24 Logic / Branching

- **Type:** Pop-up (modal)
- **Purpose:** Show or skip questions based on an answer.
- **Opened from:** RPM-D12


**Fields**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| If question | Dropdown | M | Earlier questions | — |
| Answer is | Dropdown / Number | M | — | — |
| Then | Radio | M | Show question, Skip to question, End survey | Show question |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Saves the logic | stays on screen |
| Cancel | Closes without saving | stays on screen |


#### RPM-P25 Survey Preview

- **Type:** Pop-up (modal)
- **Purpose:** Mobile and desktop preview in each language.
- **Opened from:** RPM-09


**Fields**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Device | Radio | O | Phone, Desktop | Phone |
| Language | Dropdown | O | — | English |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Cancel | Closes without saving | stays on screen |


#### RPM-P26 Test Send

- **Type:** Pop-up (modal)
- **Purpose:** Send the survey to my email or phone.
- **Opened from:** RPM-09


**Fields**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Send to | Email / Phone | M | Own contact only | User contact |
| Channel | Radio | M | Email, WhatsApp, SMS | Email |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Send | Sends a test message | RPM-O02 |
| Cancel | Closes without saving | stays on screen |


#### RPM-P27 Publish Survey

- **Type:** Pop-up (modal)
- **Purpose:** Checklist and confirm publishing.
- **Opened from:** RPM-09


**Content**

| Item | What it shows / does |
|---|---|
| Checklist | Questions in every language, sending rule set, consent text present, test sent |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Publish | Survey becomes Active | RPM-08 |
| Cancel | Closes without saving | stays on screen |


#### RPM-P44 Unsaved Changes

- **Type:** Pop-up (modal)
- **Purpose:** Save, discard or stay.
- **Opened from:** RPM-09, RPS-01 (setup)


**Content**

| Item | What it shows / does |
|---|---|
| Message | "You have unsaved changes" |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Saves and leaves | stays on screen |
| Discard | Leaves without saving | stays on screen |
| Stay | Back to the screen | stays on screen |
| Cancel | Closes without saving | stays on screen |


### RPM-10 Survey Sending Rules

- **Type:** Form
- **Menu / entry:** Opened from RPM-09
- **Purpose:** When and how a survey is sent: trigger (check-in / check-out + hours), channel order, who to skip, frequency limit, send window.
- **Used by:** Guest Relations Manager, System Administrator
- **Opened from:** RPM-09

- **Layout:** One form per survey; Simulate and Save buttons.


**Trigger**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Event | Dropdown | M | Check-in, Check-out, Event end, POS cheque closed | Check-out (post-stay) / Check-in (in-stay) |
| Send after | Number (hours) | M | 0–168 | 24 (post-stay) / 20 (in-stay) |
| Send window | Time range | M | Messages outside the window wait for the next window | 09:00–20:00 |

**Channels**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Channel order | Multi-select (ordered) | M | Email, WhatsApp, SMS; next channel used when previous is missing or bounced | Email, WhatsApp |
| Sender | Dropdown | M | Sender identities from NT | Hotel default |

**Who gets it**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Room types | Multi-select | O | From Reservations | All |
| Sources | Multi-select | O | Direct, OTA names, Corporate, Group | All |
| Minimum nights | Number | O | 0–30 | 1 |
| Exclude | Multi-select | O | Staff stays, Complimentary, Group master, House use, Guests with open case | Staff, Complimentary, House use |
| One survey per guest every | Number (days) | M | 0–365 | 30 |
| Consent purpose | Display | A | Survey consent from GP must be Yes | Survey |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Saves the rule; scheduler picks it up | RPM-X05 |
| Simulate | Opens Rule Simulation | RPM-P28 |
| Back | Returns to the builder | RPM-09 |

**Data:** reads Survey rule, FD event types, consent settings · writes Sending rule · sends to RPM-X05


#### RPM-P28 Rule Simulation

- **Type:** Pop-up (modal)
- **Purpose:** How many guests last month would have received it.
- **Opened from:** RPM-10


**Content**

| Item | What it shows / does |
|---|---|
| Result | Guests last month who would receive it, skipped and why |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Cancel | Closes without saving | stays on screen |


### RPM-11 Survey Results

- **Type:** Analysis
- **Menu / entry:** Opened from RPM-08
- **Purpose:** NPS, answer rate, score per question and department, and each guest response with a link to create a case.
- **Used by:** Guest Relations Manager, GM, Department Heads
- **Opened from:** RPM-08, RPM-01

- **Layout:** Survey selector and filters on top; tabs RPM-11-1 to -3; Export.


**Summary tab (RPM-11-1)**

| Item | What it shows / does |
|---|---|
| NPS | Gauge and promoters / passives / detractors |
| Answer rate | Delivered, opened, completed |
| Department scores | Average of questions tagged to each department |

**Questions tab (RPM-11-2)**

| Item | What it shows / does |
|---|---|
| Chart per question | Distribution and average; comments list for text questions |

**Responses tab (RPM-11-3)**

| Item | What it shows / does |
|---|---|
| Columns | Date, guest, room, NPS, overall score, comment snippet, case link; low scores marked |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Tabs | Summary, Questions, Responses | RPM-11-1 … RPM-11-3 |
| Click response | Opens the response drawer | RPM-D13 |
| Export | Opens Export Results | RPM-P29 |

**Tabs / sections**

| Code | Name | Content |
|---|---|---|
| RPM-11-1 | Summary tab | NPS, answer rate, department scores |
| RPM-11-2 | Questions tab | Chart per question |
| RPM-11-3 | Responses tab | Each answer with guest and room; low scores marked |

**Data:** reads Survey answers, guests (GP) · writes Cases (via RPM-P15) · sends to RPM-13, GP


#### RPM-D13 Survey Response Drawer

- **Type:** Drawer (off-canvas, slides in from the right)
- **Purpose:** All answers, guest and stay, create case
- **Opened from:** RPM-11


**Content**

| Item | What it shows / does |
|---|---|
| Answers | All answers |
| Guest and stay | Name, room, dates, source (if not anonymous) |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Create case | Opens Create Case | RPM-P15 |
| Open guest | Opens Guest Profile | GP |
| Close (X, Esc, click outside) | Closes without saving | stays on screen |


#### RPM-P29 Export Results

- **Type:** Pop-up (modal)
- **Purpose:** Excel / CSV for a date range.
- **Opened from:** RPM-11


**Fields**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Format | Radio | M | Excel, CSV | Excel |
| Period | Date range | M | — | Survey period |
| Include guest contact | Toggle | C | Only roles allowed to see contact details | Off |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Export | Downloads Excel / CSV | stays on screen |
| Cancel | Closes without saving | stays on screen |


### RPM-12 Review Invitations

- **Type:** List
- **Menu / entry:** Menu: Surveys
- **Purpose:** Campaigns that invite every departing guest to write a public review on Google or Tripadvisor, and their activity.
- **Used by:** Guest Relations Manager, Marketing
- **Opened from:** Sidebar menu

- **Layout:** Tabs Campaigns / Activity; New campaign.


**Campaigns tab (RPM-12-1)**

| Item | What it shows / does |
|---|---|
| Columns | Name, websites, delay after check-out, channel, status, sent, clicked |

**Activity tab (RPM-12-2)**

| Item | What it shows / does |
|---|---|
| Columns | Guest, check-out date, channel, sent at, status, clicked website |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Tabs | Campaigns, Activity | RPM-12-1, RPM-12-2 |
| New campaign / Edit | Opens the campaign editor | RPM-D14 |
| Pause / Activate | Opens confirmation | RPM-P43 |

**Tabs / sections**

| Code | Name | Content |
|---|---|---|
| RPM-12-1 | Campaigns tab | Campaigns with websites, timing, status, sent, clicks |
| RPM-12-2 | Activity tab | Each message sent and clicked website |

**Data:** reads Campaigns, invitation log · writes Campaigns · sends to RPM-X05


#### RPM-D14 Campaign Editor Drawer

- **Type:** Drawer (off-canvas, slides in from the right)
- **Purpose:** Websites, delay, channel, message, A/B subject
- **Opened from:** RPM-12


**Fields**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Campaign name | Text | M | — | — |
| Websites | Multi-select | M | Connected listings with a public review link (Google, Tripadvisor) | Google, Tripadvisor |
| Send after check-out | Number (hours) | M | 1–168 | 26 |
| Channel | Dropdown | M | Email, WhatsApp, SMS | Email |
| Subject | Text | C | Email only; under 60 characters | — |
| Subject B (A/B test) | Text | O | Half of guests get B | — |
| Message | Text area | M | Must not offer rewards for reviews; must not ask only happy guests | Standard text |
| Exclude guests with open case | Toggle | O | Delays the invitation until the case is closed (does not filter by score) | Off |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Preview | Opens Message Preview | RPM-P30 |
| Save | Saves campaign; scheduler picks it up | RPM-X05 |
| Cancel | Closes without saving | stays on screen |

**Data:** reads Consent settings · writes Saves: websites, delay, channel, message · sends to RPM-X05


#### RPM-P30 Message Preview

- **Type:** Pop-up (modal)
- **Purpose:** Email / WhatsApp preview of the invitation.
- **Opened from:** RPM-D14


**Fields**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Channel | Radio | O | Email, WhatsApp, SMS | Campaign channel |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Cancel | Closes without saving | stays on screen |


### RPM-13 Cases

- **Type:** Board / List
- **Menu / entry:** Menu: Service Recovery
- **Purpose:** Every guest problem raised from reviews, surveys or staff, as a board or list, with time left, assignee and links to housekeeping and maintenance tasks.
- **Used by:** All operations staff
- **Opened from:** Sidebar menu, RPM-01, RPM-D01

- **Layout:** Board view (RPM-13-1) with columns by status or List view (RPM-13-2); tabs All, My cases, Overdue, In-house (RPM-13-3); Filter (RPM-D16); New case.


**Card / columns**

| Item | What it shows / does |
|---|---|
| Case no. | Auto number CS-YYYY-nnnnn |
| Guest / room | Name, room, in-house flag |
| Problem | Category and first line |
| Department | Owner department |
| Priority | Low, Medium, High, Urgent (colour) |
| Time left | Until due time; red when overdue |
| Assigned to | User |
| Origin | Review, Survey, Front desk, Manual (icon) |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Board / List | Switch view | RPM-13-1, RPM-13-2 |
| In-house tab | Cases of guests still staying | RPM-13-3 |
| New case | Opens Create Case | RPM-P15 |
| Click case | Opens the case drawer | RPM-D15 |
| Filter | Opens the case filters drawer | RPM-D16 |
| Drag card | Changes status; audit logged | RPM-X11 |

**Tabs / sections**

| Code | Name | Content |
|---|---|---|
| RPM-13-1 | Board view | Columns by status: New, Assigned, In progress, Resolved, Closed |
| RPM-13-2 | List view | Table with sort and export |
| RPM-13-3 | In-house guests tab | Cases of guests still staying |

**Data:** reads Cases, HK / MT task status · writes Case status, assignee, comments · sends to HK, MT, FO, RPM-X07


#### RPM-D15 Case Drawer

- **Type:** Drawer (off-canvas, slides in from the right)
- **Purpose:** Status, priority, time left; tabs Details, Activity, Linked task, Compensation
- **Opened from:** RPM-13, RPM-03, RPM-D01, RPM-W03, RPM-W04

- **Layout:** Header (case no., status, priority, time left, assignee) and tabs Details, Activity, Linked task, Compensation; action buttons at the bottom.


**Details tab**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Category | Dropdown | M | Cleanliness, Maintenance, Noise, Staff, F&B, Billing, Wi-Fi, Other | From topic |
| Description | Text area | M | — | From review / survey |
| Department | Dropdown | M | From RPS-06 | From topic |
| Priority | Dropdown | M | Low, Medium, High, Urgent | High for in-house |
| Due time | Date-time | A | From time limits; can be shortened | Auto |
| Guest / room | Lookup | O | From RES / GP | From origin |

**Activity tab**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Comment | Text area | O | @mention notifies | — |
| Photo | File upload | O | JPG / PNG up to 5 MB | — |

**Linked task tab**

| Item | What it shows / does |
|---|---|
| Task | HK or MT task number, status, assignee (live) |

**Compensation tab**

| Item | What it shows / does |
|---|---|
| Lines | Type, value, reason, posted to folio (yes/no), by, date |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Assign | Opens Assign Case | RPM-P31 |
| Escalate | Opens Escalate Case | RPM-P32 |
| Create task | Opens Create PMS Task | RPM-P35 |
| Add compensation | Opens Add Compensation | RPM-P34 |
| Resolve | Opens Resolve Case | RPM-P33 |
| Reopen | Opens Reopen Case | RPM-P36 |
| Origin link | Opens the review or survey response | RPM-03, RPM-D13 |
| Comment | Adds a comment; mentions notify (RPM-X07) | stays on screen |
| Close (X, Esc, click outside) | Closes without saving | stays on screen |


#### RPM-P31 Assign Case

- **Type:** Pop-up (modal)
- **Purpose:** Department and person.
- **Opened from:** RPM-D15


**Fields**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Department | Dropdown | M | — | Current |
| Assign to | Lookup | M | Users in department | — |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Assigns; user alerted | RPM-X07 |
| Cancel | Closes without saving | stays on screen |


#### RPM-P32 Escalate Case

- **Type:** Pop-up (modal)
- **Purpose:** Escalate to a higher level with reason.
- **Opened from:** RPM-D15


**Fields**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Escalate to | Lookup | M | Department Head, Duty Manager, GM | Next level |
| Reason | Text area | M | — | — |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Escalate | Escalates; next level alerted | RPM-X07 |
| Cancel | Closes without saving | stays on screen |


#### RPM-P33 Resolve Case

- **Type:** Pop-up (modal)
- **Purpose:** Resolution note; send message to guest yes/no.
- **Opened from:** RPM-D15, RPM-M06


**Fields**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Resolution | Text area | M | What was done | — |
| Message to guest | Toggle | O | Only with consent; uses template | On for in-house |
| Message text | Text area | C | When message is on | Template |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Resolve | Status = Resolved; optional guest message | RPM-O05 |
| Cancel | Closes without saving | stays on screen |


#### RPM-P34 Add Compensation

- **Type:** Pop-up (modal)
- **Purpose:** Type, amount, reason, post to folio.
- **Opened from:** RPM-D15


**Fields**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Type | Dropdown | M | Discount on room, F&B credit, Free item / amenity, Upgrade, Late check-out, Other | — |
| Value | Currency (₹) | C | Required for discount and credit; above the role limit needs GM approval (DA) | — |
| Reason code | Dropdown | M | From FO compensation reasons | — |
| Post to folio | Toggle | O | In-house guests only | On |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Saves; posts to folio when ticked | FO |
| Cancel | Closes without saving | stays on screen |

**Data:** reads Folio (FO) · writes Saves: type, amount, reason, post to folio · sends to FO


#### RPM-P35 Create PMS Task

- **Type:** Pop-up (modal)
- **Purpose:** Create a housekeeping or maintenance task for the room.
- **Opened from:** RPM-D15


**Fields**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Task type | Radio | M | Housekeeping, Maintenance | From department |
| Room / area | Lookup | M | — | Case room |
| Description | Text area | M | — | Case description |
| Priority | Dropdown | M | — | Case priority |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Create | Creates the HK or MT task and links it | HK, MT |
| Cancel | Closes without saving | stays on screen |

**Data:** reads Room (RES) · writes Saves: task type, room, description, priority · sends to HK, MT


#### RPM-P36 Reopen Case

- **Type:** Pop-up (modal)
- **Purpose:** Reopen with reason.
- **Opened from:** RPM-D15


**Fields**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Reason | Text area | M | — | — |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Reopen | Status = Reopened | stays on screen |
| Cancel | Closes without saving | stays on screen |


#### RPM-D16 Case Filters Drawer

- **Type:** Drawer (off-canvas, slides in from the right)
- **Purpose:** Department, priority, status, origin, overdue, date
- **Opened from:** RPM-13


**Filters**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Department | Multi-select | O | — | All |
| Priority | Multi-select | O | — | All |
| Status | Multi-select | O | — | Open statuses |
| Origin | Multi-select | O | Review, Survey, Front desk, Manual | All |
| Overdue only | Toggle | O | — | Off |
| Created | Date range | O | — | Last 30 days |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Apply | Filters cases | stays on screen |
| Clear | Clears filters | stays on screen |
| Close (X, Esc, click outside) | Closes without saving | stays on screen |


### RPM-15 Reports

- **Type:** List
- **Menu / entry:** Menu: Insights
- **Purpose:** Report library, scheduled reports and report history.
- **Used by:** GM, Owner, Marketing, Revenue Manager
- **Opened from:** Sidebar menu, RPM-01

- **Layout:** Tabs Library / Scheduled / History.


**Library tab (RPM-15-1)**

| Item | What it shows / does |
|---|---|
| Report cards | RPM-R01 to RPM-R07 with description |

**Scheduled tab (RPM-15-2)**

| Item | What it shows / does |
|---|---|
| Columns | Report, frequency, next run, recipients, format, active |

**History tab (RPM-15-3)**

| Item | What it shows / does |
|---|---|
| Columns | Report, period, run at, run by, format, Download |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Tabs | Library, Scheduled, History | RPM-15-1 … RPM-15-3 |
| Pick report | Opens the run report drawer | RPM-D18 |
| Download (History) | Downloads a past report | stays on screen |
| Delete schedule | Opens confirmation | RPM-P43 |

**Tabs / sections**

| Code | Name | Content |
|---|---|---|
| RPM-15-1 | Library tab | All report types |
| RPM-15-2 | Scheduled tab | Scheduled reports |
| RPM-15-3 | History tab | Past report runs |

**Data:** reads Daily scores, reviews, cases, surveys, report history · writes Schedules · sends to RPM-X09, RPM-17


#### RPM-D18 Run Report Drawer

- **Type:** Drawer (off-canvas, slides in from the right)
- **Purpose:** Hotel, dates, format, run or schedule
- **Opened from:** RPM-15


**Fields**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Report | Display | A | Chosen report | — |
| Hotel | Dropdown | M | — | Current |
| Period | Date range | M | Max 24 months | Last month |
| Format | Radio | M | PDF, Excel | PDF |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Run | Generates the report | RPM-X09, RPM-17 |
| Schedule | Opens Schedule Report | RPM-P39 |
| Close (X, Esc, click outside) | Closes without saving | stays on screen |


#### RPM-P39 Schedule Report

- **Type:** Pop-up (modal)
- **Purpose:** Frequency, day, time, recipients.
- **Opened from:** RPM-D18, RPM-P05


**Fields**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Frequency | Dropdown | M | Daily, Weekly, Monthly | Monthly |
| Day / time | Dropdown + Time | M | — | 1st, 08:00 |
| Recipients | Multi-select + Email | M | Users or email addresses | — |
| Format | Radio | M | PDF, Excel | PDF |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Save | Saves schedule; generator runs on time | RPM-X09 |
| Cancel | Closes without saving | stays on screen |

**Data:** reads — · writes Saves: report, frequency, day, time, recipients · sends to RPM-X09


### RPM-17 Report Preview

- **Type:** Report view
- **Menu / entry:** Opened from RPM-15
- **Purpose:** On-screen view of a generated report with download.
- **Used by:** GM, Owner
- **Opened from:** RPM-D18, RPM-15

- **Layout:** Report on screen with page navigation; Download PDF / Excel.


**Display**

| Item | What it shows / does |
|---|---|
| Report body | As defined for the report (section 10) |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Download | Downloads PDF / Excel | stays on screen |
| Back | Returns to Reports | RPM-15 |

**Data:** reads Generated report file · writes — · sends to Download


### RPM-18 Guest Survey Page

- **Type:** Public page (Mobile)
- **Menu / entry:** Public link
- **Purpose:** Mobile-first page the guest opens from the message: hotel branding, questions, privacy note.
- **Used by:** Guest
- **Opened from:** RPM-O02 survey message

- **Layout:** Mobile-first, hotel branding, language switch, progress bar, one question per screen on phones; privacy note at the bottom.


**Fields**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Answers | Per question type | C | Required questions must be answered | — |
| Comment | Text area | O | Max 2,000 characters | — |
| Consent | Checkbox | C | Shown when the guest has not given survey consent yet | Unticked |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Submit | Saves answers; low scores create cases (RPM-X06) | RPM-19 |
| Language | Switches language | stays on screen |

**Data:** reads Survey, guest language · writes Survey answers · sends to RPM-X03, RPM-X06, GP


### RPM-19 Survey Thank-you Page

- **Type:** Public page (Mobile)
- **Menu / entry:** Public link
- **Purpose:** Thanks the guest and shows buttons to review the hotel on Google / Tripadvisor (shown to every guest, whatever the score).
- **Used by:** Guest
- **Opened from:** RPM-18

- **Layout:** Thank-you text and buttons Review us on Google / Tripadvisor; same for every guest.


**Display**

| Item | What it shows / does |
|---|---|
| Thank-you text | From RPM-09-2 |
| Review buttons | Links from connected listings |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Review on Google / Tripadvisor | Opens the review page of the website | WEB |


### RPM-20 Link Expired / Already Answered Page

- **Type:** Public page (Mobile)
- **Menu / entry:** Public link
- **Purpose:** Shown when a survey link is old or already used.
- **Used by:** Guest
- **Opened from:** RPM-O02 survey message

- **Layout:** Message and hotel contact.


**Display**

| Item | What it shows / does |
|---|---|
| Message | Link expired or already answered; hotel phone / email |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Contact hotel | Opens email / phone | stays on screen |


### RPM-21 Unsubscribe & Consent Page

- **Type:** Public page (Mobile)
- **Menu / entry:** Public link
- **Purpose:** Guest chooses which messages to stop: surveys, review requests, marketing.
- **Used by:** Guest
- **Opened from:** RPM-O02, RPM-O03

- **Layout:** Three switches and Save.


**Fields**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Surveys | Toggle | M | — | Current consent |
| Review requests | Toggle | M | — | Current consent |
| Offers and news | Toggle | M | — | Current consent |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Save choices | Updates consent in Guest Profile (GP) and cancels planned messages | GP, RPM-X13 |

**Data:** reads Guest consent (GP) · writes Consent per purpose · sends to GP, RPM-X13


### RPM-M01 Mobile: Home Summary

- **Type:** Mobile
- **Menu / entry:** Mobile app
- **Purpose:** Today's new reviews, bad reviews, open cases and score.
- **Used by:** See section 2
- **Opened from:** Mobile app open

- **Layout:** Phone layout (360 px and above), large touch targets.


**Display**

| Item | What it shows / does |
|---|---|
| Content | Cards: new reviews today, bad reviews, open cases, score |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Alerts | Opens alerts | RPM-M02 |
| My cases | Opens my cases | RPM-M05 |


### RPM-M02 Mobile: Alerts

- **Type:** Mobile
- **Menu / entry:** Mobile app
- **Purpose:** All alerts for the user, newest first.
- **Used by:** See section 2
- **Opened from:** RPM-M01, Push notification

- **Layout:** Phone layout (360 px and above), large touch targets.


**Display**

| Item | What it shows / does |
|---|---|
| Content | List of alerts with icon, time, text; tap to open |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Review alert | Opens review | RPM-M03 |
| Approval alert | Opens approval | RPM-M04 |
| Case alert | Opens case | RPM-M06 |


### RPM-M03 Mobile: Review & Quick Reply

- **Type:** Mobile
- **Menu / entry:** Mobile app
- **Purpose:** Review text, AI reply, post or save draft, create case.
- **Used by:** See section 2
- **Opened from:** RPM-M02, Push notification

- **Layout:** Phone layout (360 px and above), large touch targets.


**Display**

| Item | What it shows / does |
|---|---|
| Content | Review text, rating, AI reply box, Post / Save draft / Create case |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| AI reply | Drafts a reply | stays on screen |
| Post | Posts reply (RPM-X04) | RPM-X04 |
| Save draft | Saves for the desktop | stays on screen |
| Create case | Opens Create Case | RPM-P15 |


### RPM-M04 Mobile: Approve Reply

- **Type:** Mobile
- **Menu / entry:** Mobile app
- **Purpose:** Review and reply side by side; approve or reject.
- **Used by:** See section 2
- **Opened from:** Push notification, RPM-M02

- **Layout:** Phone layout (360 px and above), large touch targets.


**Display**

| Item | What it shows / does |
|---|---|
| Content | Review and reply; Approve / Reject |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Approve | Approves; posting starts | RPM-X04 |
| Reject | Opens Reject Reply | RPM-P18 |


### RPM-M05 Mobile: My Cases

- **Type:** Mobile
- **Menu / entry:** Mobile app
- **Purpose:** Cases assigned to me with time left.
- **Used by:** See section 2
- **Opened from:** RPM-M01

- **Layout:** Phone layout (360 px and above), large touch targets.


**Display**

| Item | What it shows / does |
|---|---|
| Content | My cases with time left, priority colour |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Open case | Opens case detail | RPM-M06 |


### RPM-M06 Mobile: Case Detail

- **Type:** Mobile
- **Menu / entry:** Mobile app
- **Purpose:** Case details, comments, add photo, resolve.
- **Used by:** See section 2
- **Opened from:** RPM-M05, Push notification

- **Layout:** Phone layout (360 px and above), large touch targets.


**Display**

| Item | What it shows / does |
|---|---|
| Content | Case details, comments, Add photo, Resolve |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Comment / photo | Adds to activity | stays on screen |
| Resolve | Opens Resolve Case | RPM-P33 |


#### RPM-P45 Quick Case

- **Type:** Pop-up (modal) · added from the RPM-02 PDF inventory (the markdown extract had no section for it)
- **Purpose:** Short create-case form at the front desk.
- **Opened from:** RPM-W03 (Quick case button)

**Fields**

| Field | Type | Req. | Rules / validation | Default / source |
|---|---|---|---|---|
| Problem | Text | M | — | — |
| Department | Dropdown | M | From RPS-06 | Front Office |
| Priority | Dropdown | M | Low, Medium, High, Urgent | High |

**Buttons and options**

| Button / option | What happens | Goes to |
|---|---|---|
| Create | Creates the case; assignee alerted | RPM-X06 |
| Cancel | Closes without saving | stays on screen |

## Widgets to add inside other modules (edit those existing screens)

| Code | Widget | Place in | Shows / does | Links to |
|---|---|---|---|---|
| RPM-W01 | Reviews & Feedback tab | Guest profile screen (GP) | Guest's reviews, survey scores, NPS, cases, unhappy-last-stay flag | RPM-03, RPM-D15 |
| RPM-W02 | Reputation tab | Reservation detail screen (RES) | Review, survey and cases of this stay | RPM-03, RPM-D15 |
| RPM-W03 | In-house alerts panel | Front Desk dashboard / in-house list (FD) | In-house guests with low in-stay score or open case; arrivals who were unhappy last stay; Quick case button (RPM-P45) | RPM-D15, RPM-P45 |
| RPM-W04 | Guest complaint badge | HK task / MT work order screens | Badge "Guest complaint · CS-2026-00xxx" | RPM-D15 |
| RPM-W05 | Compensation line | Folio / guest bill screen (FO) | Folio line with reason "Service recovery" and case link | RPM-D15 |

## Background processes (no screen – show their effects: statuses, timestamps, toasts, logs)

| Code | Process | Runs when | What it does |
|---|---|---|---|
| RPM-X01 | Review sync (connectors) | Website notification; every 15-60 min | Pulls new and edited reviews from Google, Booking.com, Expedia, Airbnb and the channel manager relay |
| RPM-X02 | Review processor | Each new or edited review | Saves, removes duplicates, converts the rating to /100, detects language, translates, matches to booking and guest |
| RPM-X03 | Text analysis | Each review and survey comment | Finds topics, good / bad parts and the department |
| RPM-X04 | Reply publisher | Reply approved or posted | Posts the reply, retries up to 5 times, tracks website approval or rejection |
| RPM-X05 | Survey & invitation scheduler | FD check-in / check-out events | Checks consent and limits, sends surveys and review invitations at the set time |
| RPM-X06 | Case engine & SLA timer | Bad review, low survey score; every minute | Creates cases by rule, sets due time, escalates when late, syncs HK / MT tasks |
| RPM-X07 | Alert engine | Every event | Matches alert rules and sends notifications or digests |
| RPM-X08 | Daily score calculator | Nightly and after each review | Pre-calculates dashboard numbers and competitor rank |
| RPM-X09 | Report generator | Scheduled time; Run now | Builds PDF / Excel reports and emails them |
| RPM-X10 | Event bridge | Always on | Receives and sends events to other PMS modules |
| RPM-X11 | Audit logger | Every change | Writes old and new value, user and time |
| RPM-X12 | Connection monitor | Every sync | Marks connections Expired or Error and alerts the Admin |
| RPM-X13 | Consent & retention job | Nightly; consent change | Cancels messages without consent; deletes data after the keep period |

## Outputs and reports (build each as a printable page, like the project's existing -o / -r pages)

| Code | Name | Content | Format / filters |
|---|---|---|---|
| RPM-O01 | Public reply | Reply posted on the review website | Website API / manual |
| RPM-O02 | Survey message | In-stay / post-stay survey link | Email, WhatsApp, SMS |
| RPM-O03 | Review invitation message | Links to review on Google / Tripadvisor | Email, WhatsApp, SMS |
| RPM-O04 | Alert notification | Bad review, approval needed, case assigned or late, connection error | App push, email, WhatsApp, SMS |
| RPM-O05 | Guest follow-up message | "Sorry, it is fixed" message after a case | Email, WhatsApp, SMS |
| RPM-R01 | Monthly reputation report | Score, ratings, reply rate and time, top topics, by website | PDF / Excel; hotel, month |
| RPM-R02 | Department scorecard | Department scores, complaints, cases, time to fix | PDF / Excel; department, period |
| RPM-R03 | Reply performance report | Reply rate and time by user and website | PDF / Excel; period |
| RPM-R04 | Survey & NPS report | NPS, answer rate, question scores, comments | PDF / Excel; survey, period |
| RPM-R05 | Competitor report | Rank, scores and gaps against competitors | PDF; period |
| RPM-R06 | Owner pack | One-page summary with score vs ADR / RevPAR | PDF; month |
| RPM-R07 | Audit log export | All changes with user and time | Excel; period, user |

## Workflows that must be clickable end to end

- **New review to live reply:** RPM-01 → RPM-02 → RPM-03 → RPM-P10 / RPM-P09 → RPM-P11 → RPM-P12 → RPM-04 → RPM-D06 → Approve → RPM-03 shows Waiting for website → Live
- **Website without reply API:** RPM-03 → RPM-P14 → Mark as replied → RPM-02 Replied tab
- **Complaint to fix:** RPM-03 → RPM-P15 → RPM-D15 → RPM-P35 → HK / MT task (shows RPM-W04) → RPM-P33 → RPM-O05
- **In-stay complaint:** FD in-house panel RPM-W03 → RPM-D15 → RPM-P35 → RPM-P33
- **Check-out survey:** RPM-O02 message → RPM-18 → RPM-19 → (low score) RPM-11 Responses → RPM-D13 → RPM-P15
- **Review invitation:** RPM-12 → RPM-D14 → RPM-P30 → RPM-O03 → RPM-19 review buttons
- **Unsubscribe:** RPM-O02 / RPM-O03 footer link → RPM-21
- **Reply rejected by website:** RPM-D01 alert → RPM-03 (Rejected banner) → edit → RPM-P13
- **Broken connection:** RPM-01 banner → RPS-02 → RPS-D01 → RPS-P01
- **Monthly report:** RPM-15 → RPM-D18 → RPM-17 / RPM-P39
- **Mobile:** RPM-M01 → RPM-M02 → RPM-M03 / RPM-M04 / RPM-M06 → RPM-P33

## Business rules to reflect in the UI

- Every rating shown as original and as /100.
- Replies to ≤ 2/5 need approval; AI drafts are never auto-posted (Post button always manual).
- Policy check (RPM-P11) appears when a reply has guest name / phone / email / room no., offers, banned words.
- Review invitation goes to every eligible guest; the thank-you page shows review buttons to every respondent – no screen may filter invitations by score (no review gating).
- No reward / discount wording in invitation templates.
- Messages only with consent; Suppressed status shown with reason.
- Booking.com review text never on public pages.
- Websites without reply API show "Reply on website" instead of Post.
- Cases escalate at due time (Dept Head) and 2× (GM) – show escalation level on the case.
- Compensation above role limit shows "Needs GM approval" and goes to the approvals inbox (DA).
- Masters in use are deactivated, never deleted.
- Every save shows a toast and writes an audit line (show "Last changed by … on …").
