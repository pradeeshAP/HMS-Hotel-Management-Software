# RPS demo data – The Aviv Kochi (Reputation Setup)

Business date Thu 22 Oct 2026 09:42 (the shell date of every page); user Neha Mathew (Guest Relations Manager, name to confirm) works in the screens, GM Vikram Nair approves. Hotel: The Aviv Kochi, 92 rooms – GDLX 48, PDLX 40, DLXS 3, PRMS 1 (the GM approval document calls them WGR / FCR / FCS / FPS). Source of the values: `docs/spec-text/rpm_gm.txt` (RPM-03 GM Approval) and `docs/RPS_SCREEN_SPEC.md`; values marked (to confirm) show a “To confirm” chip.

## People

| Role | Name |
|---|---|
| General Manager (approver) | Vikram Nair |
| Guest Relations Manager (to confirm name) | Neha Mathew |
| Front Office Manager | Anita Menon |
| Duty Manager | Rahul Varma |
| Executive Housekeeper | Sunita Ranjan |
| Chief Engineer | Rajeev Krishnan |
| F&B Manager | Farhan Ali |
| IT head | Sanal Raj |
| Security Manager | Anil Das |
| System Administrator | Rohit Das |
| Recreation head (to confirm) | Deepak Chacko |
| Director of Sales | Rohit Kumar |
| Revenue Manager | Arjun Das |

## Review websites (RPS-02)

| Website | Status | Listing / ID | Reply method | Read / reply | Last sync | Imported |
|---|---|---|---|---|---|---|
| Google | Connected | The Aviv Kochi – Google Business Profile · GBP-4471902385 | From PMS (API) | Y / Y | 22-10-2026 09:30 | 4 |
| Booking.com | Connected | The Aviv Kochi · BKG-8847213 | From PMS (API) | Y / Y | 22-10-2026 09:31 | 2 |
| Expedia / Hotels.com | Syncing | The Aviv Kochi, Kochi · EPC-31827764 | From PMS (API) | Y / Y | 22-10-2026 09:42 | 1 |
| Airbnb | Disconnected | Not listed on Airbnb (to confirm) · – | From PMS (API) | N / N | Never | 0 |
| Tripadvisor | Connected | The Aviv Kochi – Tripadvisor · TA-1230495 | On website (tracked) | Y / N | 22-10-2026 09:15 | 3 |
| Agoda | Expired | The Aviv Kochi · AGO-2284716 | On website (tracked) | Y / N | 20-10-2026 18:02 | 0 |
| MakeMyTrip | Error | The Aviv Kochi · MMT-77120945 | On website (tracked) | Y / N | 21-10-2026 22:10 | 0 |
| Goibibo | Pending | Waiting for the Go-MMT partnership (to confirm) · – | On website (tracked) | N / N | Never | 0 |
| Manual import | Connected | Excel / CSV import (websites without API) · – | On website (tracked) | Y / N | 18-10-2026 12:40 | 12 |

All six statuses are present: Connected ×4 (Google, Booking.com, Tripadvisor, Manual import), Syncing (Expedia), Expired (Agoda), Error (MakeMyTrip), Pending (Goibibo), Disconnected (Airbnb).

## Rules (RPS-03, 04, 05)

- Bad review below 60, good from 80, ratings shown /5 and /100. Reply time: bad 24 h (change to 12 h **waiting for GM approval** since 21-10-2026 16:20, AR-0097), other 72 h; business hours off (09:00–21:00); reply target 90 %; do not reply older than 30 days; auto-close 30 days.
- Approval needed for: Rating ≤ 2/5; approver Vikram Nair (GM); reminder 4 h.
- Signatures: English – Neha Mathew, Guest Relations Manager (all replies, active); English – Vikram Nair, General Manager (bad reviews only, inactive until confirmed); Hindi and Malayalam – Neha Mathew (all replies).
- AI reply drafts On (to confirm), tone Warm, languages English / Hindi / Malayalam, max 900 characters, banned: Discount, Refund, Free night, Compensation, Sorry for the inconvenience caused.

## Templates (RPS-04) – 10, all English, all active

| Code | Name | Type | Topic | Used (90 days) |
|---|---|---|---|---|
| T-01 | Thank you – 5 star stay | Positive | General | 38 |
| T-02 | Thank you – staff praise | Positive | Staff | 21 |
| T-03 | Thank you – location and value | Positive | Location | 17 |
| T-04 | Mixed – good stay, one issue | Neutral | General | 12 |
| T-05 | Mixed – room and facilities | Neutral | AC | 6 |
| T-06 | Mixed – food and service | Neutral | Breakfast | 9 |
| T-07 | Complaint – cleanliness | Negative | Cleanliness | 8 |
| T-08 | Complaint – maintenance | Negative | AC | 5 |
| T-09 | Complaint – staff and service | Negative | Staff | 4 |
| T-10 | Complaint – general apology | Negative | General | 11 |

## Departments (RPS-06) and open cases (8 open, the cases of the RPM demo)

| Department | Head | Deputy | Tasks in | Open cases |
|---|---|---|---|---|
| Front Office | Anita Menon | Rahul Varma | Front Desk (FD) | 2 |
| Housekeeping | Sunita Ranjan | Beena Thomas | Housekeeping (HK) | 2 |
| Engineering | Rajeev Krishnan | Joseph Paul | Maintenance (MT) | 2 |
| IT | Sanal Raj | – | None | 1 |
| F&B | Farhan Ali | – | F&B (restaurant) | 1 |
| Recreation (pool, gym, spa) | Deepak Chacko (to confirm) | – | None | 0 |
| Security | Anil Das | – | None | 0 |
| Management | Vikram Nair | – | None | 0 |

## Topics (RPS-06) – 30, every topic mapped

| Topic | Keywords | Department | Alert when bad |
|---|---|---|---|
| Cleanliness | dirty, dust, not clean, stain | Housekeeping | No |
| Bathroom | bathroom, shower, toilet, towel, drain | Housekeeping | No |
| Linen | bed sheet, linen, pillow, blanket | Housekeeping | No |
| Smell | smell, odour, musty, smoke | Housekeeping | No |
| AC | ac, air conditioner, cooling, hot room | Engineering | No |
| Plumbing | water, leak, hot water, tap, flush | Engineering | No |
| Lights | light, bulb, switch, power | Engineering | No |
| TV | tv, remote, channels | Engineering | No |
| Equipment noise | lift noise, generator, buzzing, vibration | Engineering | No |
| Wi-Fi | wifi, wi-fi, internet, network | IT | No |
| Breakfast | breakfast, buffet, coffee, menu | F&B | No |
| Restaurant | dinner, restaurant, travancore, food | F&B | No |
| Bar | bar, drinks, cochin trade bar | F&B | No |
| Room service | room service, in-room dining, order | F&B | No |
| Check-in | check-in, check in, waiting, reception | Front Office | No |
| Check-out | check-out, check out, checkout, late | Front Office | No |
| Staff | staff, rude, friendly, helpful, service | Front Office | No |
| Billing | bill, billing, charged, invoice, refund | Front Office | No |
| Pool | pool, swimming | Recreation (pool, gym, spa) | No |
| Gym | gym, fitness, treadmill | Recreation (pool, gym, spa) | No |
| Spa | spa, massage, ayurveda | Recreation (pool, gym, spa) | No |
| Location | location, near, airport, backwaters | Management | No |
| Value | value, price, expensive, worth | Management | No |
| General | stay, hotel, overall | Management | No |
| Safety | unsafe, fire, injury, accident | Security | Yes |
| Hygiene | hygiene, unhygienic, hair, insects in food | Housekeeping | Yes |
| Pests | cockroach, bed bug, rats, ants, mosquito | Housekeeping | Yes |
| Theft | stolen, theft, missing, lost money | Security | Yes |
| Discrimination | discriminat, racist, treated differently | Management | Yes |
| Illness | sick, food poisoning, vomit, ill | Management | Yes |

## Surveys (RPS-07)

Default post-stay survey **Post-stay 2026** (24 h after check-out), in-stay **In-stay check** (20 h after check-in, minimum 2 nights), window 09:00–20:00, channels Email then WhatsApp (to confirm), link valid 14 days, low-score limit 2, one survey per guest every 30 days, excluded: staff stays, complimentary, house use, group master.

| Code | Question | Type | Department | Languages | Used in |
|---|---|---|---|---|---|
| Q-01 | How likely are you to recommend The Aviv Kochi to a friend or colleague? | NPS 0–10 | Management | EN, HI | Post-stay 2026 |
| Q-02 | How would you rate your overall stay? | Rating 1–5 | Management | EN, HI | Post-stay 2026 |
| Q-03 | How was your check-in? | Rating 1–5 | Front Office | EN | Post-stay 2026 |
| Q-04 | How clean was your room? | Rating 1–5 | Housekeeping | EN | Post-stay 2026 |
| Q-05 | How was the bed and your sleep? | Rating 1–5 | Housekeeping | EN | Post-stay 2026 |
| Q-06 | How was your bathroom? | Rating 1–5 | Housekeeping | EN | Post-stay 2026 |
| Q-07 | How was the breakfast? | Rating 1–5 | F&B | EN | Post-stay 2026 |
| Q-08 | How friendly was our staff? | Rating 1–5 | Front Office | EN | Post-stay 2026 |
| Q-09 | How was the value for money? | Rating 1–5 | Management | EN | Post-stay 2026 |
| Q-10 | How was the Wi-Fi? | Rating 1–5 | IT | EN | Post-stay 2026 |
| Q-11 | Anything we could do better? | Text | Management | EN | Post-stay 2026 |
| Q-12 | How is your stay so far? | Rating 1–5 | Front Office | EN | In-stay check |
| Q-13 | Anything we can do for you? | Text | Front Office | EN | In-stay check |

## Invitations (RPS-08), cases (RPS-09), compensation (RPS-10)

- Invitations: Google + Tripadvisor, 26 h after check-out, email, same message for every guest, delay-if-open-case Off, Tripadvisor Review Express Off (to confirm), A/B subjects On.
- Cases: Urgent 15 min, High / in-house 30 min, Medium 24 h, Low 72 h; level 1 Department Head, level 2 at 2 × → GM, level 3 Duty Manager (urgent); auto-close resolved 48 h; number CS-YYYY-nnnnn; auto-cases from reviews below 60, survey answers, alert topics.

| Code | Category | Department | Default priority | Override | Creates task in |
|---|---|---|---|---|---|
| CLN | Cleanliness | Housekeeping | Medium | – | HK |
| MNT | Maintenance | Engineering | High | – | MT |
| NOI | Noise | Front Office | Medium | – | None |
| STF | Staff | Front Office | Medium | – | None |
| FNB | F&B | F&B | Medium | – | None |
| BIL | Billing | Front Office | Medium | – | None |
| WIF | Wi-Fi | IT | Low | 8 h | None |
| OTH | Other | Management | Low | – | None |

| Compensation type | Folio reason code | Posts to folio | HK amenity task | Max value (₹) |
|---|---|---|---|---|
| Fruit basket / cake | SR-AMN · Service recovery – amenity | No | Yes | 1,500 |
| F&B credit | SR-FNB · Service recovery – F&B credit | Yes | No | 2,500 |
| Room discount | SR-DSC · Service recovery – room discount | Yes | No | 2,500 |
| Late check-out | SR-LCO · Service recovery – late check-out | No | No | – |
| Room upgrade | SR-UPG · Service recovery – upgrade | No | No | – |

Limits per stay: Front Office Manager ₹2,500, Guest Relations Manager ₹2,500, Duty Manager ₹1,000 (to confirm), GM no limit; above the limit goes to the approvals inbox (DA-03).

## Alerts (RPS-11), competitors (RPS-12), reports (RPS-13)

| Rule | Event | Condition | Recipients | Channels |
|---|---|---|---|---|
| New bad review | New review | Score below the bad-review limit (60) | Vikram Nair, Neha Mathew; department head of the topic | App, WhatsApp |
| Reply waiting approval | Approval waiting | Waiting more than 4 hours | Vikram Nair | App (reminder every 4 h) |
| Low in-stay score | Survey answer | In-stay answer 2 or below | Anita Menon, Rahul Varma | App, Mobile push |
| Case overdue | Case overdue | Past due time; 2 × time limit goes to GM | Department head; GM at 2 × time limit | App, Mobile push |
| Connection broken | Connection problem | Website Expired or Error | Rohit Das, Vikram Nair | Email |
| Reply rejected by website | Reply rejected | Website rejected the reply | Author of the reply | App |

Quiet hours 23:00–07:00 (urgent topics ignore them), daily digest 08:00. Competitors: Competitor 1 (to confirm), Competitor 2 (to confirm), Competitor 3 (to confirm), Competitor 4 (to confirm) (no real hotel names). Report schedules:

| Report | Frequency | Day / time | Recipients | Format | Active |
|---|---|---|---|---|---|
| RPM-R01 Monthly reputation report | Monthly | 2nd of the month, 09:00 | Vikram Nair, owner | PDF | Yes |
| RPM-R02 Department scorecard | Weekly | Every Monday, 09:00 | Each department head | PDF | Yes |
| RPM-R06 Owner pack | Monthly | 2nd of the month, 09:30 | Owner / asset manager | PDF | Yes |
| RPM-R04 Survey & NPS report | Monthly | 3rd of the month, 09:00 | Neha Mathew, Vikram Nair | Excel | No |

## Consent (RPS-14), mobile (RPS-15)

Consent texts in English (approved wording), Hindi and Malayalam (to be checked); at most 3 messages per stay; keep contact 12 months, answers 36 months; who sees email / phone: GM, Guest Relations Manager, Front Office Manager; data requests: Rohit Das. Mobile: push for 5 alert kinds, quick reply On, approve On, photo for maintenance On, languages English; WhatsApp number and SMS sender ID empty (to confirm).

## Setup status (RPS-01)

11 of 15 areas complete (73 %): Warning – Review sources, Reply templates, Competitors; Missing – Mobile & notifications. 8 of 8 go-live checks pass; 6 open items (Agoda expired, MakeMyTrip error, no Hindi / Malayalam templates, placeholder competitors, WhatsApp / SMS missing, Recreation head to confirm).

## Settings audit (RPS-16) – 17 lines

| When | User | Screen | Setting | Old | New | Approval |
|---|---|---|---|---|---|---|
| 21-10-2026 16:20 | Neha Mathew | RPS-03 | Reply time limit – bad review | 24 hours | 12 hours | Waiting GM approval |
| 20-10-2026 11:05 | Vikram Nair | RPS-03 | Bad review below | 65 | 60 | Approved |
| 19-10-2026 15:42 | System (connection monitor) | RPS-02 | Agoda – connection status | Connected | Expired | Not needed |
| 19-10-2026 10:12 | Neha Mathew | RPS-04 | Template “Complaint – general apology” | Text v1 | Text v2 | Not needed |
| 18-10-2026 17:30 | Rohit Das | RPS-05 | AI reply drafts | Off | On | Approved |
| 18-10-2026 12:10 | Vikram Nair | RPS-14 | Keep guest contact in this module | 6 months | 12 months | Approved |
| 17-10-2026 09:50 | Anita Menon | RPS-09 | Level 1 at due time | Duty Manager | Department Head | Rejected |
| 16-10-2026 14:22 | Rohit Das | RPS-02 | Google – check for new reviews every | 60 minutes | 30 minutes | Not needed |
| 16-10-2026 11:00 | Neha Mathew | RPS-06 | Topic “Wi-Fi” – department | Engineering | IT | Not needed |
| 15-10-2026 16:40 | Rohit Das | RPS-15 | Quick reply from mobile | Off | On | Not needed |
| 15-10-2026 10:05 | Anita Menon | RPS-10 | Duty Manager limit per stay | ₹500 | ₹1,000 | Approved |
| 14-10-2026 18:15 | Neha Mathew | RPS-07 | Post-stay send after check-out | 48 hours | 24 hours | Not needed |
| 14-10-2026 12:30 | Rohit Das | RPS-11 | Quiet hours | 22:00–06:00 | 23:00–07:00 | Not needed |
| 13-10-2026 17:20 | Neha Mathew | RPS-08 | Review invitation – send after check-out | 24 hours | 26 hours | Not needed |
| 13-10-2026 09:30 | Vikram Nair | RPS-03 | Approval needed for | All replies | Rating ≤ 2/5 | Approved |
| 12-10-2026 14:40 | Vikram Nair | RPS-03 | Reply time limit – other reviews | 96 hours | 72 hours | Approved |
| 12-10-2026 15:00 | Rohit Das | RPS-12 | Competitors seeded | – | 4 placeholder rows | Not needed |

