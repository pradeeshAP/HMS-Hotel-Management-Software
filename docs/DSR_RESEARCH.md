# Daily Sales Report (DSR) – research and design (2026-11-24)

The client asked (discussion notes 19-11-2026, items 27–38) for a Daily Sales Report under **Reservations › Sales**: the sales / marketing team meets corporates and travel agents and reports each day to their reporting manager. No DSR format was supplied yet (item 34: "Anoop sir will send the DSR format"), so the module below is built from public sources and common hotel-sales practice. When the client's format arrives, only the visit form and the PDF layout (SL-O01) need to follow it.

## 1. What the sources say

| Topic | Finding | Used in Aviv |
|---|---|---|
| What a DSR is | In sales, DSR = Daily Sales Report: a daily summary of a salesperson's calls, meetings, follow-ups and deal movement, sent to the manager. In hotels "DSR" can also mean the night-audit revenue report – a different thing. | SL-03 is the sales-call DSR; revenue reports stay in RV / AN. |
| Field-visit fields | Date and executive, client visited, purpose of visit, next steps, time in / out, remarks. | Visit form: date, from / to time, company / agent, type of call, discussion points, next action, follow-up date. |
| Hotel sales call log | Date and rep, account and contact, call type, segment, potential room nights, status, next action with a due date; one row per call so activity can be counted; weekly summary. | Person met, designation, contact number, email; potential room nights a month; market segment; outcome; follow-up date; SL-05 reports. |
| Call types | Cold call, follow-up, site visit / inspection, RFP / proposal; appointment, qualifying and public-relations (courtesy) calls. | Types of call list (SLS-01): cold call, follow-up, account review, rate negotiation, site inspection, courtesy, complaint follow-up, contract renewal. |
| Outcomes | Tentatives, proposals and bookings produced are counted. | Outcome list: prospect, hot lead, rate proposal to send, rate sent, contract signed, booking received, not interested, lost to competitor. |
| Field-sales apps | GPS check-in / out, beat (visit) plans, end-of-day PDF visit log, manager approval, daily report per rep (attendance, visits against plan). | Visit plan tab (potential visits), location on the visit, DSR PDF (SL-O01), manager review (SL-04), automatic daily PDF mail (SLS-01). |
| WhatsApp | No vendor showed WhatsApp DSR delivery out of the box; needs a WhatsApp Business API integration. | "Send by WhatsApp" with a message preview; the backend sends it through the WhatsApp Business API (to be connected – Integrations). |
| Corporate rate agreements | Negotiated rate for a volume commitment (annual room nights), validity dates, blackout dates, LRA (last room availability) vs non-LRA, signature date. | "Create contract rate" from a visit: rate code, basis, valid from / to, bookable from (next day), LRA switch, blackout dates, single / double CP / MAP per room type → saved in SL-02; "Send rate" letter (SL-O01). |
| KPIs | Calls / visits per rep, conversion, new accounts, revenue and room nights of accounts, repeat bookings; GM looks at business on the books vs goal. | KPI strips on SL-03 / SL-04 / SL-05; reports SL-R01 … SL-R07 (visits, potential visits, by category, conversion visit → booking, follow-up compliance, DSR submission, account production). |

## 2. Screens built

| Code | Screen | Purpose |
|---|---|---|
| SL-03 | Daily Sales Report (Today · My reports · Follow-ups · Visit plan) | Sales person's day: visits with person met, contact, discussion points, potential, outcome, next step; create / send contract rate; send the DSR by WhatsApp and email PDF to the reporting manager. |
| SL-04 | Team DSR Inbox | Reporting manager reads the DSRs of the team, comments, marks reviewed, forwards to the next tier; Create rate / Send rate per visit. |
| SL-05 | Sales Reports | SL-R01 … R07 with From / To filters, A4 preview and PDF / Word / Excel / Print, schedule. |
| SL-O01 | DSR PDF and contract rate letter | The documents sent by email / WhatsApp. |
| SLS-01 | Sales & DSR Setup | Reporting tiers (from HR), WhatsApp / email PDF, automatic daily mail time, due time, working days, targets, types of call, outcomes. |

Changed: SL-02 (Send to account, Bookable from, Created from visit, LRA), RS-05 (contract rate of the chosen account shown automatically).

## 3. Open points for the client
* DSR format from Anoop (item 34) – the PDF layout (SL-O01) is provisional.
* Whether the daily direct rate may never go below contract rates (item 46, "to confirm").
* WhatsApp Business API provider for sending DSRs and rate letters.

## Sources
- [Daily sales report in the hotel – RHC](https://rhc.de/en/lexikon/daily-sales-report-in-the-hotel/)
- [DSR full form in sales – TasqMan](https://tasqman.com/blog/daily-sales-report-format-dsr)
- [Daily sales report format for field executives – SalesTrendz](https://www.salestrendz.com/daily-sales-report-format-for-field-executives/)
- [Hotel sales call report template – Roommaster](https://www.roommaster.com/template/hotel-sales-call-report-template)
- [Reports for group business – Social Tables](https://www.socialtables.com/blog/hotel-sales/reports-group-business)
- [Key hotel reports your CRM should have – Event Temple](https://www.eventtemple.com/blog/key-hotel-reports-your-crm-should-have)
- [SOP – types of telephone sales calls – SetupMyHotel](https://setupmyhotel.com/hotel-sop-standard-operating-procedures/sales-and-marketing-sop/sop-sales-and-marketing-types-of-telephone-sales-calls/)
- [Cold calling in the hotel industry – Hospitality Net](https://www.hospitalitynet.org/opinion/4133237/cold-calling-in-the-hotel-industry-what-it-is-why-hotels-swear-by-it-and-how-to-make-it-work)
- [Field Sales app – Vtiger help](https://help.vtiger.com/article/155401844-Field-Sales-App)
- [Field Sales module – Odoo apps](https://apps.odoo.com/apps/modules/19.0/field_sales)
- [Sales force tracking – BeatRoute](https://beatroute.io/philippines/platform/sfa-software/sales-force-tracking/)
- [Corporate negotiated rate – Navan glossary](https://navan.com/resources/glossary/corporate-negotiated-rate)
- [Guide to hotel and event space contracts – Ohio State University](https://busfin.osu.edu/document/guide-hotel-and-event-space-contracts)
- [GBTA accommodations toolkit – pre-RFP preparation](https://community.gbta.org/browse/toolkits/accommodations/module-1)
- [Hotel sales software – Pipedrive](https://www.pipedrive.com/en/blog/hotel-sales-software)
- [Beyond ADR: metrics hotel sales leaders must track – Hospitality Net](https://www.hospitalitynet.org/opinion/4129537/beyond-adr-the-metrics-modern-hotel-sales-leaders-must-track)
