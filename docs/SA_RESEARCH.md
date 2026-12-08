# Super Admin – research notes and feature list (2026-11-19)

What a SaaS company that sells a hotel system to many hotels needs to see and do. **Built** = in the console now; **Next** = recommended, not built.

## What the owner must see at a glance (SA-01)
| Need | Where |
|---|---|
| Revenue (MRR, ARR, goal, growth), average per hotel, per room, per user | SA-01 Revenue & users, SA-17 |
| Total users, active / idle / disabled, extra seats, what users do, unused modules | SA-01, SA-11 |
| Occupancy of every hotel, best / weakest | SA-01 Hotels & billing, SA-21 |
| Bookings by source (Booking.com, Agoda, MakeMyTrip, Expedia, EaseMyTrip, Trip.com, website, walk-in, corporate): fill points, rate, net of commission, cancellation; best / lowest; places and guest origin | SA-01, SA-21 |
| Tickets per day, who raises most, oldest unsolved, root problems, is anyone working on it | SA-01, SA-22 |
| Marketing effort and completion, funnel, leads, cost per lead | SA-18 |
| Employees: who is working now, workload, active / switched off | SA-19 |
| Subscriptions: drafts, sent, opened, accepted, renewals, trials | SA-13 |
| Aging: days with us, days to renewal, days since expiry, invoice age, onboarding age | SA-15 |
| Payment health: clean payers, late payers, cheque returns, receivables, reminder ladder | SA-16 |

## What the owner must be able to do
Create the first users of a hotel (many at once) and switch hotel users on / off (SA-11, SA-12) · build a custom plan and a proposal, save it as a draft for days, preview the e-mail (To / Cc / Bcc, attachments, tracking) and send by e-mail, WhatsApp, SMS, link or PDF (SA-13) · attach a hotel to a plan in seven steps · write policies and alert rules (SA-14) · let staff vote on templates and names (SA-20).

## Ideas for the next rounds (Next)
1. **Customer health score model** with churn probability, weekly "at risk" list for Customer Success (data exists in SA-01 / SA-15).
2. **Contracts and documents vault** – signed agreements, GST certificates, NDAs with expiry reminders.
3. **Sales pipeline (CRM)** – leads to proposals with stages and forecast; SA-18 funnel feeds it.
4. **Usage-based billing** – seats and e-invoices / SMS / WhatsApp message counts on the invoice.
5. **Security centre** – 2-step adoption, suspicious sign-ins, devices, data-export requests across all hotels.
6. **Feature flags and beta programme** by hotel and ring (extends SA-09).
7. **NPS / CSAT surveys** after tickets and at day 30, 90, 180 of a hotel's life.
8. **Partner / reseller portal** – consultants who bring hotels, commission statements.
9. **Console activity log** – everything a Super Admin did (switch, approval, remote session) for the company's own audit.
10. **Cost of service per hotel** – hosting, SMS, support hours against revenue (margin per hotel).
11. **Knowledge base and training tracker** – which hotel staff completed which training.
12. **Status page** and incident log shown to hotels.

## Backend notes (for the API contract)
Users: `POST /tenants/{id}/users` (bulk), `PATCH /tenants/{id}/users/{uid}` (enable / disable / unlock / reset) · Proposals: `POST /proposals`, `PATCH /proposals/{id}`, `POST /proposals/{id}/send` (channel = email | whatsapp | sms | link | pdf; to, cc, bcc, attachments, schedule) with open tracking webhook · Plans: `POST /plans`, `POST /tenants/{id}/subscription` (attach) · Policies: `POST /policies`, acceptance events · Polls: `POST /polls`, `PUT /polls/{id}/vote` (one per employee, changeable until close) · Analytics read models: users, occupancy, bookings by source, ticket volume, problem records, presence. Demo data lives in `sa_data.py` / `sa_data2.py` of the kit.
