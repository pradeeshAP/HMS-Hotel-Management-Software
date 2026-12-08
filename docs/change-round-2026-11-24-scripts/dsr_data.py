"""Demo data of the Daily Sales Report (DSR) module. Business date Thu 22-10-2026.
Sales team from HR: Rohit Kumar (Director of sales, EMP-1007), Gayathri Gopal / Midhun Prem / Sandra Sebastian (Sales managers),
Devika Jacob / Swathy Mohan / Anjali Jacob (Sales executives)."""

ME = 'Devika Jacob'
ME_ROLE = 'Sales executive'
MANAGER = 'Gayathri Gopal'
MANAGER_ROLE = 'Sales manager'
NEXT = 'Rohit Kumar'
NEXT_ROLE = 'Director of sales'

CATS = ['Corporate', 'Travel agent', 'Government', 'Airline (crew)', 'Embassy / consulate', 'Educational institution', 'Event / MICE organiser', 'DMC / tour operator']
CALL_TYPES = ['Cold call (new prospect)', 'Follow-up', 'Account review', 'Rate negotiation', 'Site inspection (hotel tour)', 'Courtesy / relationship', 'Complaint follow-up', 'Contract renewal']
MODES = ['In person', 'Phone', 'Video call', 'Email']
OUTCOMES = ['Prospect – interested', 'Hot lead – booking expected', 'Rate proposal to send', 'Rate sent – waiting', 'Contract signed', 'Booking received', 'Not interested', 'Lost to competitor']

# today's visits: id, time, account, code, category, new?, call type, mode, person, designation, phone, email, discussion, potential RN / month, segment, outcome, next action, follow-up date, rate status
VISITS = [
    ('V-2210-01', '10:00–10:45', 'Periyar Infotech Solutions', 'PIS', 'Corporate', False, 'Rate negotiation', 'In person',
     'Ramesh Pillai', 'Admin manager', '+91 98470 22311', 'ramesh.pillai@periyarinfotech.example',
     'Project team of 12 engineers from November, about 40 room nights a month. Wants a fixed corporate rate, single, breakfast included, and late check-out on Fridays.',
     40, 'Corporate', 'Rate proposal to send', 'Send the corporate rate CORP-PIS', '23-10-2026', 'Rate created – CORP-PIS (draft)'),
    ('V-2210-02', '11:30–12:15', 'Kerala Trails Travel Co', 'KTT', 'Travel agent', False, 'Follow-up', 'In person',
     'Shalini Varghese', 'Contracting manager', '+91 94460 18820', 'contracting@keralatrails.example',
     'Winter series Dec–Feb: 8 rooms every weekend for European groups. Needs a net rate and a release period of 14 days.',
     96, 'Travel agent (series)', 'Hot lead – booking expected', 'Prepare a series net rate and send', '24-10-2026', 'Not created'),
    ('V-2210-03', '14:00–14:40', 'Nova Biotech Labs', '–', 'Corporate', True, 'Cold call (new prospect)', 'In person',
     'Arvind Rao', 'HR head', '+91 99950 41207', 'arvind.rao@novabiotech.example',
     'New office at Infopark Phase 2. Trainees and visiting scientists, 15–20 room nights a month. Asked for a hotel tour.',
     20, 'Corporate', 'Prospect – interested', 'Site inspection with HR head', '29-10-2026', 'Not created'),
    ('V-2210-04', '15:30–16:00', 'Cochin Marine Services Ltd', 'CMS', 'Corporate', False, 'Complaint follow-up', 'In person',
     'Joby Mathew', 'Travel desk', '+91 98950 77310', 'travel@cochinmarine.example',
     'Late check-in for their engineer on 14 Oct was explained; Front Office manager apology accepted. Business stays at about 15 room nights a month.',
     15, 'Corporate', 'Booking received', 'Thank-you mail, check the next booking', '05-11-2026', 'Existing – CORP-MSE'),
    ('V-2210-05', '17:00–17:20', 'Global Pathways DMC', 'GPD', 'DMC / tour operator', False, 'Contract renewal', 'Phone',
     'Neil Fernandes', 'Product head', '+91 98200 55190', 'product@globalpathways.example',
     'Renewal of the 2027 contract; wants the same net rate plus 5 % for Dec–Jan peak and free airport transfer for groups above 10 rooms.',
     60, 'Travel agent (DMC)', 'Rate sent – waiting', 'Call back on the counter-offer', '27-10-2026', 'Rate sent – AGT-DMC 2027'),
]

PLANNED = [  # date, time, account, category, purpose, by
    ('23-10-2026', '10:30', 'Arabian Sea Shipping Agency', 'Corporate', 'Crew stays – introduce the airline / crew rate', ME),
    ('23-10-2026', '15:00', 'Periyar Infotech Solutions', 'Corporate', 'Hand over the corporate rate letter', ME),
    ('24-10-2026', '11:00', 'Kerala Trails Travel Co', 'Travel agent', 'Series net rate – meeting with the MD', ME),
    ('26-10-2026', '12:00', 'Kerala State Delegation Office', 'Government', 'Government rate for the 2027 delegations', ME),
    ('29-10-2026', '11:30', 'Nova Biotech Labs', 'Corporate', 'Site inspection (hotel tour) with the HR head', ME),
]

FOLLOW = [  # due, account, contact, action, from visit, status
    ('23-10-2026', 'Periyar Infotech Solutions', 'Ramesh Pillai', 'Send the corporate rate CORP-PIS', '22-10 V-2210-01', 'Due tomorrow'),
    ('24-10-2026', 'Kerala Trails Travel Co', 'Shalini Varghese', 'Series net rate', '22-10 V-2210-02', 'Open'),
    ('21-10-2026', 'Backwater Analytics Pvt Ltd', 'Suma Krishnan', 'Send a proposal for the annual offsite', '15-10 V-1510-03', 'Overdue'),
    ('27-10-2026', 'Global Pathways DMC', 'Neil Fernandes', 'Call back on the counter-offer', '22-10 V-2210-05', 'Open'),
    ('29-10-2026', 'Nova Biotech Labs', 'Arvind Rao', 'Site inspection', '22-10 V-2210-03', 'Open'),
    ('20-10-2026', 'Spice Route Hospitality Consultants', 'Kiran Nair', 'Collect signed contract', '13-10 V-1310-02', 'Done'),
]

HISTORY = [  # date, visits, new accounts, potential RN, rates sent, status, reviewed by
    ('22-10-2026', 5, 1, 231, 1, 'Draft', '–'),
    ('21-10-2026', 4, 0, 85, 2, 'Reviewed', 'Gayathri Gopal · 21-10 19:40'),
    ('20-10-2026', 6, 2, 140, 1, 'Reviewed', 'Gayathri Gopal · 20-10 20:05'),
    ('19-10-2026', 3, 0, 40, 0, 'Reviewed', 'Gayathri Gopal · 19-10 18:30'),
    ('17-10-2026', 5, 1, 110, 1, 'Forwarded to Rohit Kumar', 'Gayathri Gopal · 17-10 19:10'),
    ('16-10-2026', 4, 1, 72, 0, 'Reviewed', 'Gayathri Gopal · 16-10 19:55'),
    ('15-10-2026', 5, 0, 95, 1, 'Reviewed', 'Gayathri Gopal · 15-10 20:20'),
]

TEAM = [  # dsr id, date, executive, role, visits, new, potential RN, rates, status, sent at, channel
    ('DSR-2026-10-0412', '22-10-2026', 'Devika Jacob', 'Sales executive', 5, 1, 231, 1, 'Submitted', '22-10 18:55', 'Email PDF + WhatsApp'),
    ('DSR-2026-10-0411', '22-10-2026', 'Swathy Mohan', 'Sales executive', 4, 0, 64, 1, 'Submitted', '22-10 18:40', 'Email PDF'),
    ('DSR-2026-10-0410', '22-10-2026', 'Anjali Jacob', 'Sales executive', 3, 1, 50, 0, 'Not sent yet', '–', '–'),
    ('DSR-2026-10-0409', '21-10-2026', 'Devika Jacob', 'Sales executive', 4, 0, 85, 2, 'Reviewed', '21-10 19:02', 'Email PDF + WhatsApp'),
    ('DSR-2026-10-0408', '21-10-2026', 'Swathy Mohan', 'Sales executive', 5, 2, 120, 1, 'Reviewed', '21-10 18:48', 'Email PDF'),
    ('DSR-2026-10-0407', '21-10-2026', 'Anjali Jacob', 'Sales executive', 4, 1, 70, 0, 'Forwarded to Rohit Kumar', '21-10 19:15', 'Auto PDF mail 19:30'),
]

REPORTS = [  # code, name, what, columns, rows
    ('SL-R01', 'Visit summary', 'Number of visits by day, executive and type of call', ['Executive', 'Visits', 'In person', 'Phone / video', 'New accounts', 'Potential room nights'],
     [['Devika Jacob', '27', '21', '6', '5', '773'], ['Swathy Mohan', '24', '18', '6', '3', '512'], ['Anjali Jacob', '19', '15', '4', '4', '388'], ['Total', '70', '54', '16', '12', '1,673']]),
    ('SL-R02', 'Potential visits (planned)', 'Planned visits and follow-ups due, against visits made', ['Executive', 'Planned', 'Made', 'Missed', 'Follow-ups due', 'Overdue'],
     [['Devika Jacob', '30', '27', '3', '6', '1'], ['Swathy Mohan', '26', '24', '2', '4', '0'], ['Anjali Jacob', '22', '19', '3', '5', '2'], ['Total', '78', '70', '8', '15', '3']]),
    ('SL-R03', 'Visits by category', 'Corporate, travel agent, government, airline and other accounts visited', ['Category', 'Visits', 'Accounts', 'Potential room nights', 'Rates sent', 'Booked after visit'],
     [['Corporate', '38', '21', '820', '6', '9'], ['Travel agent', '20', '12', '610', '4', '5'], ['Government', '5', '3', '90', '1', '1'], ['Airline (crew)', '3', '2', '120', '1', '0'], ['DMC / tour operator', '4', '2', '33', '1', '1']]),
    ('SL-R04', 'Conversion – visit to booking', 'Visits that led to a rate, a contract and bookings (from Reservations)', ['Account', 'Visits', 'Rate sent', 'Contract', 'Bookings since visit', 'Room nights booked'],
     [['Periyar Infotech Solutions', '3', 'Yes', 'CORP-MSE', '20', '46'], ['TechPark Kochi Systems', '2', 'Yes', 'CORP-IT', '2', '9'], ['Southern Skies Travel', '2', 'Yes', 'AGT-NET', '3', '14'], ['Nova Biotech Labs', '1', 'No', '–', '0', '0']]),
    ('SL-R05', 'Follow-up compliance', 'Follow-ups done on time, late or still open', ['Executive', 'Follow-ups', 'On time', 'Late', 'Open', 'On time %'],
     [['Devika Jacob', '18', '15', '2', '1', '83 %'], ['Swathy Mohan', '14', '12', '1', '1', '86 %'], ['Anjali Jacob', '12', '8', '2', '2', '67 %']]),
    ('SL-R06', 'DSR submission', 'Who sent the DSR on time to the reporting manager', ['Executive', 'Working days', 'Sent on time', 'Late', 'Not sent', 'Reviewed by manager'],
     [['Devika Jacob', '20', '19', '1', '0', '20'], ['Swathy Mohan', '20', '18', '1', '1', '19'], ['Anjali Jacob', '20', '16', '2', '2', '18']]),
    ('SL-R07', 'Account production after visits', 'Room nights and room revenue of visited accounts (from Front Desk and Reservations)', ['Account', 'Category', 'Room nights', 'Room revenue', 'ADR', 'Last visit'],
     [['Periyar Infotech Solutions', 'Corporate', '46', '₹3,50,243', '₹7,614', '22-10-2026'], ['TechPark Kochi Systems', 'Corporate', '24', '₹1,82,244', '₹7,594', '12-10-2026'], ['Southern Skies Travel', 'Travel agent', '31', '₹2,10,410', '₹6,787', '08-10-2026']]),
]
