"""Build the Daily Sales Report (DSR) module - client notes 27-38 + research (docs/DSR_RESEARCH.md).
SL-03 Daily Sales Report (index / history / follow-ups / plan), SL-04 Team DSR Inbox, SL-05 Sales Reports,
SL-O01 DSR document (PDF), SLS-01 Sales & DSR Setup. HTML + CSS only (Export/PDF via data-doc)."""
from cr import *
from shell import make, header, helpbox, kpis, tabs, table, FLOW
from dsr_data import *

SHELL = 'sales/sl-02-corporate-and-agent-rates/index.html'
B3 = '/sales/sl-03-daily-sales-report/'
CR = [('Reservations', '/reservation/rs-01-reservation-dashboard/'), ('Sales', '/sales/sl-01-corporate-and-agents/')]
SALES_CSS = '/css/aviv/sales.css'
ACCOUNTS = ['Periyar Infotech Solutions · Corporate', 'Kerala Trails Travel Co · Travel agent', 'Cochin Marine Services Ltd · Corporate',
            'Global Pathways DMC · DMC / tour operator', 'Arabian Sea Shipping Agency · Corporate', 'Kerala State Delegation Office · Government',
            'Skyline Airways Crew Desk · Airline (crew)', 'Backwater Analytics Pvt Ltd · Corporate', 'Southern Skies Travel · Travel agent',
            'New company / agent (not yet an account)']


def pill_outcome(o):
    k = 'ready' if o in ('Contract signed', 'Booking received') else 'tentative' if 'lead' in o or 'proposal' in o or 'sent' in o else 'occupied' if 'Prospect' in o else 'cancelled' if o.startswith(('Not', 'Lost')) else 'ooo'
    return f'<span class="pill pill--{k}">{o}</span>'


# ---------- shared pop-ups ----------
def visit_form(vid='new', v=None):
    t = v or ('', '', '', '', 'Corporate', False, CALL_TYPES[0], 'In person', '', '', '', '', '', '', 'Corporate', OUTCOMES[0], '', '', '')
    acc = f'{t[2]} · {t[4]}' if v else ACCOUNTS[0]
    accs = ACCOUNTS if acc in ACCOUNTS else [acc] + ACCOUNTS
    body = ('<div class="s-grid2">'
            + inp(f'v-{vid}-date', 'Date', '2026-10-22', 'date', 'Today by default', req=True, fw='s')
            + inp(f'v-{vid}-from', 'From', (t[1].split('–')[0] if v else '10:00'), 'time', fw='s')
            + inp(f'v-{vid}-to', 'To', (t[1].split('–')[1] if v and '–' in t[1] else '10:45'), 'time', fw='s')
            + sel(f'v-{vid}-acc', 'Company / agent name', accs, acc, 'Corporate or travel agent from Sales accounts (SL-01); pick "New company" for a prospect', req=True)
            + sel(f'v-{vid}-cat', 'Category', CATS, t[4], 'The categories of Sales accounts (SL-01)', req=True, fw='m')
            + inp(f'v-{vid}-newname', 'New company name', '', hint='Only for a new prospect – becomes an account with "Add as account"', ph='e.g. Nova Biotech Labs')
            + sel(f'v-{vid}-type', 'Type of call', CALL_TYPES, t[6], fw='m')
            + sel(f'v-{vid}-mode', 'Met by', MODES, t[7], fw='s')
            + inp(f'v-{vid}-person', 'Person met', t[8], req=True)
            + inp(f'v-{vid}-desig', 'Designation', t[9])
            + inp(f'v-{vid}-phone', 'Contact number', t[10], 'tel', req=True, fw='m')
            + inp(f'v-{vid}-email', 'Email ID', t[11], 'email', fw='l')
            + area(f'v-{vid}-disc', 'Discussion points', t[12], 3, 'A short description of what was discussed', req=True)
            + inp(f'v-{vid}-pot', 'Potential room nights / month', str(t[13]) if v else '', 'number', fw='s')
            + sel(f'v-{vid}-seg', 'Market segment', ['Corporate', 'Travel agent (FIT)', 'Travel agent (series)', 'Travel agent (DMC)', 'Government', 'Airline crew', 'MICE / groups'], t[14] if t[14] in ['Corporate', 'Travel agent (FIT)', 'Travel agent (series)', 'Travel agent (DMC)', 'Government', 'Airline crew', 'MICE / groups'] else 'Corporate', fw='m')
            + sel(f'v-{vid}-out', 'Outcome', OUTCOMES, t[15], req=True, fw='m')
            + inp(f'v-{vid}-next', 'Next action', t[16], wide=True)
            + inp(f'v-{vid}-fu', 'Follow-up date', '-'.join(reversed(t[17].split('-'))) if v else '2026-10-29', 'date', 'Shows under Follow-ups and in the visit plan', fw='s')
            + inp(f'v-{vid}-loc', 'Location', 'Infopark Phase 2, Kakkanad' if vid == 'V-2210-03' else '', hint='Optional – filled from the phone when the visit is logged on mobile')
            + '</div>')
    foot = btn('Cancel', '#main') + btn('Create contract rate', f'#sl03-rate-{vid}' if v else '/sales/sl-02-corporate-and-agent-rates/#SL-02-new', icon='tag') + btn('Save visit', '#visit-saved', True, 'check')
    title = 'New visit' if not v else f'Visit {vid} · {t[2]}'
    return modal(f'sl03-visit-{vid}', title, 'Date, company or agent, person met, contact, discussion points and outcome.', body, foot, 'full', 'SL-03a')


def rate_form(vid, acc, cat, person, email):
    code = 'CORP-' + (acc.split()[0][:3].upper()) if cat != 'Travel agent' and 'DMC' not in cat else 'AGT-' + acc.split()[0][:3].upper()
    rows = ''.join(f'<tr><td class="dt__td nw" data-label="Room type"><span class="code-chip">{rt}</span> {nm}</td>'
                   + ''.join(f'<td class="dt__td" data-label="{h}"><div class="field__wrap field__wrap--money"><span class="field__prefix">₹</span><input class="field__input num" inputmode="decimal" value="{v}" aria-label="{rt} {h}"></div></td>' for h, v in zip(['Single CP', 'Double CP', 'Single MAP', 'Double MAP'], vals))
                   + '</tr>' for rt, nm, vals in [('GDLX', 'Garden Deluxe', ['5,000', '5,500', '5,900', '7,300']), ('PDLX', 'Pool Deluxe', ['5,600', '6,100', '6,500', '7,900']),
                                                ('DLXS', 'Deluxe Suite', ['9,500', '10,000', '10,400', '11,800'])])
    body = ('<div class="s-grid2">'
            + f'<div class="field"><span class="field__label">Company / agent</span><div class="rps-static">{acc} · {cat}</div><span class="field__hint">From visit {vid}</span></div>'
            + inp(f'r-{vid}-code', 'Rate code', code, hint='Shown on bookings and invoices (SL-02)', req=True, fw='s')
            + sel(f'r-{vid}-basis', 'Rate basis', ['Fixed contract rate', '% off BAR', 'Net rate (no commission)', 'BAR with commission'], 'Fixed contract rate' if cat == 'Corporate' else 'Net rate (no commission)', fw='m')
            + inp(f'r-{vid}-from', 'Valid from', '2026-10-23', 'date', fw='s')
            + inp(f'r-{vid}-to', 'Valid to', '2027-03-31', 'date', fw='s')
            + inp(f'r-{vid}-book', 'Bookable from', '2026-10-23', 'date', 'From the next day the account books with this rate code (RS-05 picks it up)', fw='s')
            + sw(f'r-{vid}-lra', 'Last room availability (rate open while rooms are free)', True)
            + inp(f'r-{vid}-blk', 'Blackout dates', '24-12-2026 – 01-01-2027', hint='No contract rate on these dates', fw='l')
            + '</div><div class="s-scroll"><table class="dt__table dt--hug" data-nosort data-mc><caption class="sr-only">Contract rate per room type</caption><thead><tr><th scope="col">Room type</th>'
              '<th scope="col">Single CP</th><th scope="col">Double CP</th><th scope="col">Single MAP</th><th scope="col">Double MAP</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div><p class="field__hint">Per room per night before GST. The daily direct rate (RV-06) does not go below contract rates – to confirm with the client.</p>')
    foot = (btn('Cancel', '#main') + btn('Open in Corporate & Agent Rates', '/sales/sl-02-corporate-and-agent-rates/#SL-02-new', icon='external', leads='SL-02')
            + btn('Save rate', '#rate-saved', icon='check') + btn('Save and send', f'#sl03-sendrate-{vid}', True, 'send'))
    return modal(f'sl03-rate-{vid}', f'Create contract rate · {acc}', 'The rate is saved in Corporate & Agent Rates (SL-02) and linked to this account.', body, foot, 'full', 'SL-03b')


def send_rate_form(vid, acc, person, email, phone):
    body = ('<div class="s-grid2">'
            + inp(f'sr-{vid}-to', 'To', f'{person} &lt;{email}&gt;', wide=True)
            + inp(f'sr-{vid}-wa', 'WhatsApp', phone, 'tel', fw='m')
            + checks('Send by', f'sr-{vid}-ch', ['Email with the rate letter (PDF)', 'WhatsApp with the rate letter (PDF)'], ['Email with the rate letter (PDF)', 'WhatsApp with the rate letter (PDF)'])
            + sel(f'sr-{vid}-plan', 'Rate plan', [f'CORP-{acc.split()[0][:3].upper()} · contract rate (from this visit)', 'CORP-MSE · Corporate rate – Kochi', 'AGT-NET · Agent net rate', 'AGT-DMC · DMC series rate'], None, req=True)
            + inp(f'sr-{vid}-sub', 'Subject', f'The Aviv Kochi – contract rate for {acc}', wide=True)
            + area(f'sr-{vid}-msg', 'Message', f'Dear {person.split()[0]},\n\nThank you for meeting us today. Please find attached our contract rate for {acc}, valid from 23-10-2026 to 31-03-2027. Book with the rate code on the letter from tomorrow.\n\nWarm regards,\n{ME}, {ME_ROLE}, The Aviv Kochi', 6)
            + '</div><p class="field__hint">The letter is printed from the rate plan; the account sees the same rate on every booking (RS-05 → Rooms &amp; rates).</p>')
    foot = btn('Cancel', '#main') + btn('Preview letter', '/sales/sl-o01-daily-sales-report-pdf/#rate-letter', icon='eye') + btn('Send rate', '#rate-sent', True, 'send')
    return modal(f'sl03-sendrate-{vid}', f'Send the contract rate · {acc}', 'Email and / or WhatsApp to the company or agent.', body, foot, '', 'SL-03c')


def send_dsr_form():
    wa = (f'*Daily Sales Report – 22-10-2026*\n{ME} ({ME_ROLE})\nVisits: 5 · new accounts: 1 · potential: 231 room nights / month\n'
          '1. Periyar Infotech – rate proposal to send\n2. Kerala Trails – hot lead, series net rate\n3. Nova Biotech (new) – site inspection 29-10\n'
          '4. Cochin Marine – complaint closed\n5. Global Pathways – 2027 renewal, rate sent\nPDF: avivkochi.example/dsr/DSR-2026-10-0412')
    body = ('<div class="s-grid2">'
            + checks('Send to <span class="field__req" title="Required">*</span>', 'dsr-to',
                     [f'{MANAGER} · {MANAGER_ROLE} (reports to)', f'{NEXT} · {NEXT_ROLE} (next level)', 'General Manager'],
                     [f'{MANAGER} · {MANAGER_ROLE} (reports to)'], 'The reporting tiers come from Sales &amp; DSR Setup (SLS-01).')
            + checks('Send by', 'dsr-ch', ['WhatsApp', 'Email with the DSR as PDF'], ['WhatsApp', 'Email with the DSR as PDF'])
            + area('dsr-remarks', 'Remarks for the manager', 'Periyar Infotech can become our top corporate account in Q4 – rate to be approved tomorrow.', 2)
            + f'<div class="field field--wide"><span class="field__label">WhatsApp message</span><pre class="dsr-wa">{wa}</pre></div>'
            + '</div>')
    foot = btn('Cancel', '#main') + btn('Preview PDF', '/sales/sl-o01-daily-sales-report-pdf/', icon='eye', leads='SL-O01') + btn('Send DSR', '#dsr-sent', True, 'send')
    return modal('sl03-send', 'Send the Daily Sales Report', 'Goes to your reporting manager; tick the next level to send it higher.', body, foot, '', 'SL-03d')


def toasts():
    return (toast('visit-saved', 'Visit saved', 'Added to today\'s DSR; the follow-up date is in your plan.')
            + toast('rate-saved', 'Contract rate saved', 'In Corporate & Agent Rates (SL-02); bookable from tomorrow.')
            + toast('rate-sent', 'Rate sent', 'Email and WhatsApp sent with the rate letter; logged on the account (SL-01).')
            + toast('dsr-sent', 'DSR sent', f'To {MANAGER}; it is in the Team DSR Inbox (SL-04). A copy is mailed as PDF.'))


# ---------- SL-03 ----------
def sl03_header(cur):
    acts = (btn('Visit plan', B3 + 'plan.html', icon='calendar') + f'<a class="btn" href="/sales/sl-o01-daily-sales-report-pdf/" data-leads-to="SL-O01">{ic("file-text")}Preview PDF</a>'
            + btn('Send DSR', '#sl03-send', icon='send') + btn('Add visit', '#sl03-visit-new', True, 'plus'))
    flt = ('<div class="hctl"><label class="hf-f dsr-date"><span class="hf-f__l">Report date</span><input class="hf-f__c" type="date" name="date" value="2026-10-22" aria-label="Report date"></label></div>')
    return header('Daily Sales Report', 'SL-03', CR + [('Daily Sales Report', None)], acts, flt)


def sl03_tabs(cur):
    return tabs([('index', B3, 'Today', len(VISITS)), ('history', B3 + 'history.html', 'My reports', len(HISTORY)),
                 ('follow', B3 + 'follow-ups.html', 'Follow-ups', len([f for f in FOLLOW if f[5] != 'Done'])), ('plan', B3 + 'plan.html', 'Visit plan', len(PLANNED))], cur)


def strip():
    return (f'<div class="dsr-who card"><span class="avatar" style="--av-h:30;width:40px;height:40px" aria-hidden="true">DJ</span>'
            f'<div><b>{ME}</b> · {ME_ROLE}<br><span class="fd-muted">Reports to <b>{MANAGER}</b> ({MANAGER_ROLE}) → <b>{NEXT}</b> ({NEXT_ROLE})</span></div>'
            '<div class="dsr-who__st"><span class="pill pill--tentative">DSR 22-10-2026 · Draft</span><span class="fd-muted">Auto PDF mail at 19:30 if not sent (SLS-01)</span></div></div>')


def visit_card(v):
    vid, tm, acc, code, cat, new, ctype, mode, person, desig, phone, email, disc, pot, seg, out, nxt, fu, rate = v
    newb = ' <span class="pill pill--vip">New prospect</span>' if new else ''
    acc_link = (f'<a class="fd-link" href="/sales/sl-06-new-corporate-agent-account/" data-leads-to="SL-01">{ic("plus", 14)}Add as account</a>' if new
                else f'<a class="fd-link" href="/sales/sl-01-corporate-and-agents/" data-leads-to="SL-01">Account {code} →</a>')
    return (f'<article class="card dsr-visit" id="{vid}"><header class="dsr-visit__h"><span class="dsr-visit__t num">{tm}</span>'
            f'<h3 class="dsr-visit__n">{acc}</h3><span class="pill">{cat}</span>{newb}<span class="dsr-visit__k">{ctype} · {mode}</span>{pill_outcome(out)}</header>'
            f'<div class="dsr-visit__b"><dl class="s-kv dsr-kv"><dt>Person met</dt><dd><b>{person}</b> · {desig}</dd><dt>Contact</dt><dd><a class="fd-link" href="tel:{phone.replace(" ", "")}">{phone}</a> · <a class="fd-link" href="mailto:{email}">{email}</a></dd>'
            f'<dt>Potential</dt><dd>{pot} room nights / month · {seg}</dd><dt>Contract rate</dt><dd>{rate}</dd></dl>'
            f'<div class="dsr-visit__d"><span class="field__label">Discussion points</span><p>{disc}</p>'
            f'<p class="dsr-visit__nx">{ic("calendar", 16)}<b>Next:</b> {nxt} · follow-up {fu}</p></div></div>'
            f'<footer class="dsr-visit__f">{acc_link}<span class="dsr-visit__a">'
            f'{btn("Edit", "#sl03-visit-" + vid, sm=True, icon="pencil")}{btn("Create rate", "#sl03-rate-" + vid, sm=True, icon="tag")}{btn("Send rate", "#sl03-sendrate-" + vid, sm=True, icon="send")}'
            '</span></footer></article>')


def all_visit_modals():
    out = visit_form('new')
    for v in VISITS:
        out += visit_form(v[0], v) + rate_form(v[0], v[2], v[4], v[8], v[11]) + send_rate_form(v[0], v[2], v[8], v[11], v[10])
    return out + send_dsr_form() + toasts()


def sl03_index():
    k = kpis([('5', 'Visits today', 'target 5 a day (SLS-01)', 'ok'), ('1', 'New accounts', 'Nova Biotech Labs', ''),
              ('231', 'Potential room nights', 'a month, from today\'s visits', ''), ('1 / 1', 'Rates created / sent', 'CORP-PIS draft · AGT-DMC sent', ''),
              ('2', 'Follow-ups due', '1 overdue since 21-10', 'warn'), ('5', 'Visits planned', 'next 7 days', '')])
    cards = ''.join(visit_card(v) for v in VISITS)
    summ = ('<section class="card dsr-sum" data-code="SL-03-sum"><div class="fd-cardhead"><h2 class="s-card-title">Day summary</h2>'
            '<span class="fd-muted">Goes into the DSR with the visits</span></div><div class="s-grid2">'
            + area('dsr-day', 'Remarks for the day', 'Strong corporate demand from Infopark for Q4. Two rate proposals to follow tomorrow.', 2)
            + area('dsr-comp', 'Competitor news heard in the market', 'A competitor offered Kerala Trails 10 % below last year for the winter series.', 2)
            + inp('dsr-km', 'Distance travelled (km)', '38', 'number', fw='s') + inp('dsr-exp', 'Expenses (₹)', '450', 'number', 'Fuel and parking – claimed in HR', fw='s')
            + '</div><div class="dsr-sum__f">' + btn('Save draft', '#flow-done') + btn('Send DSR', '#sl03-send', True, 'send') + '</div></section>')
    main = (sl03_header('index') + strip() + k + sl03_tabs('index') + f'<section class="dsr-visits" data-code="SL-03-1" aria-label="Visits of the day">{cards}</section>' + summ
            + all_visit_modals())
    hb = helpbox('SL-03', 'The Daily Sales Report of a sales person: every visit or call to a company or travel agent, the person met, contact details, discussion points, potential business and the next step.',
                 'Add each visit (date defaults to today). Create a contract rate from a visit and send it to the company or agent. Send the DSR to your reporting manager by WhatsApp and / or email as PDF; if it is not sent, the PDF mails itself at the time set in SLS-01.',
                 'Sidebar › Sales › Daily Sales Report', 'SL-04 Team DSR Inbox, SL-O01 DSR PDF, SL-01 accounts, SL-02 contract rates, SL-05 reports')
    make(SHELL, B3 + 'index.html', 'SL-03', 'Daily Sales Report', 'Daily Sales Report – Today', main, 'sl-03-daily-sales-report.css', [*__import__('shell').STD_SHEETS, SALES_CSS], hb)


def sl03_history():
    rows = [[f'<b class="num">{d}</b>', f'<span class="num">{v}</span>', f'<span class="num">{n}</span>', f'<span class="num">{p}</span>', f'<span class="num">{r}</span>',
             f'<span class="pill {"pill--tentative" if st == "Draft" else "pill--ready" if st == "Reviewed" else "pill--occupied"}">{st}</span>', by,
             f'<a class="btn btn--xs" href="/sales/sl-o01-daily-sales-report-pdf/">Open PDF</a> <a class="btn btn--xs" href="#sl03-send">Send again</a>'] for d, v, n, p, r, st, by in HISTORY]
    main = (sl03_header('history') + strip() + sl03_tabs('history')
            + table('SL-03-2', 'My daily sales reports', ['Date', 'Visits', 'New accounts', 'Potential room nights', 'Rates sent', 'Status', 'Reviewed by', ''], rows)
            + send_dsr_form() + toasts())
    hb = helpbox('SL-03', 'Your earlier Daily Sales Reports with their status: draft, sent, reviewed by the manager or forwarded to the next level.', 'Open the PDF or send a report again.', 'SL-03 tabs', 'SL-O01, SL-04')
    make(SHELL, B3 + 'history.html', 'SL-03', 'Daily Sales Report', 'Daily Sales Report – My reports', main, 'sl-03-daily-sales-report.css', [*__import__('shell').STD_SHEETS, SALES_CSS], hb)


def sl03_follow():
    rows = [[f'<b class="num">{d}</b>', a, c, act, frm, f'<span class="pill {"pill--cancelled" if st == "Overdue" else "pill--ready" if st == "Done" else "pill--tentative"}">{st}</span>',
             '<a class="btn btn--xs" href="#sl03-visit-new">Log visit</a> <a class="btn btn--xs" href="#flow-done">Mark done</a>'] for d, a, c, act, frm, st in FOLLOW]
    main = (sl03_header('follow') + strip() + sl03_tabs('follow')
            + table('SL-03-3', 'Follow-ups', ['Due', 'Company / agent', 'Contact', 'Action', 'From visit', 'Status', ''], rows)
            + visit_form('new') + send_dsr_form() + toasts())
    hb = helpbox('SL-03', 'Next actions promised in visits, by due date.', 'Log the visit or mark the follow-up done; overdue items are shown to your manager in SL-04.', 'SL-03 tabs', 'SL-03 visit form')
    make(SHELL, B3 + 'follow-ups.html', 'SL-03', 'Daily Sales Report', 'Daily Sales Report – Follow-ups', main, 'sl-03-daily-sales-report.css', [*__import__('shell').STD_SHEETS, SALES_CSS], hb)


def sl03_plan():
    rows = [[f'<b class="num">{d}</b>', f'<span class="num">{t}</span>', a, f'<span class="pill">{c}</span>', pu, by,
             '<a class="btn btn--xs" href="#sl03-visit-new">Log as visit</a> <a class="btn btn--xs" href="#sl03-plan-new">Move</a>'] for d, t, a, c, pu, by in PLANNED]
    planform = modal('sl03-plan-new', 'Plan a visit', 'Potential visits make the plan of the week; they are counted in the Sales reports (SL-05).',
                     '<div class="s-grid2">' + inp('pl-date', 'Date', '2026-10-27', 'date', req=True, fw='s') + inp('pl-time', 'Time', '11:00', 'time', fw='s')
                     + sel('pl-acc', 'Company / agent', ACCOUNTS, ACCOUNTS[4], req=True) + sel('pl-cat', 'Category', CATS, 'Corporate', fw='m')
                     + sel('pl-type', 'Type of call', CALL_TYPES, CALL_TYPES[1], fw='m') + area('pl-purpose', 'Purpose', '', 2) + '</div>',
                     btn('Cancel', '#main') + btn('Add to plan', '#flow-done', True, 'plus'), '', 'SL-03e')
    main = (sl03_header('plan') + strip() + sl03_tabs('plan')
            + '<div class="s-toolbar" data-flow="add-row">' + btn('Plan a visit', '#sl03-plan-new', True, 'plus') + '</div>'
            + table('SL-03-4', 'Visit plan', ['Date', 'Time', 'Company / agent', 'Category', 'Purpose', 'Sales person', ''], rows)
            + planform + visit_form('new') + send_dsr_form() + toasts())
    hb = helpbox('SL-03', 'Potential (planned) visits for the coming days.', 'Plan a visit; when it happens, log it as a visit in today\'s DSR.', 'SL-03 tabs', 'SL-03 visit form, SL-05 reports')
    make(SHELL, B3 + 'plan.html', 'SL-03', 'Daily Sales Report', 'Daily Sales Report – Visit plan', main, 'sl-03-daily-sales-report.css', [*__import__('shell').STD_SHEETS, SALES_CSS], hb)


# ---------- SL-04 Team DSR Inbox ----------
def sl04():
    B = '/sales/sl-04-team-dsr-inbox/'
    rows = []
    drawers = ''
    for did, d, ex, role, v, n, pot, r, st, at, ch in TEAM:
        cls = 'pill--tentative' if st == 'Submitted' else 'pill--ready' if st == 'Reviewed' else 'pill--cancelled' if st.startswith('Not') else 'pill--occupied'
        rows.append([f'<a class="fd-link" href="#{did}"><b>{did}</b></a>', f'<span class="num">{d}</span>', f'<b>{ex}</b><span class="fd-sub">{role}</span>', f'<span class="num">{v}</span>',
                     f'<span class="num">{n}</span>', f'<span class="num">{pot}</span>', f'<span class="num">{r}</span>', f'<span class="pill {cls}">{st}</span>', at, ch,
                     f'<a class="btn btn--xs" href="#{did}">Open</a>'])
        vis = VISITS if ex == ME and d == '22-10-2026' else VISITS[:v if v < len(VISITS) else len(VISITS)][:3]
        vrows = ''.join(f'<tr><td class="dt__td nw" data-label="Time">{x[1]}</td><td class="dt__td" data-label="Company / agent"><b>{x[2]}</b><span class="fd-sub">{x[4]}</span></td>'
                        f'<td class="dt__td" data-label="Person met">{x[8]}<span class="fd-sub">{x[10]}</span></td><td class="dt__td" data-label="Discussion">{x[12]}</td>'
                        f'<td class="dt__td nw" data-label="Outcome">{pill_outcome(x[15])}</td><td class="dt__td nw" data-label="Rate">'
                        f'<a class="btn btn--xs" href="/sales/sl-03-daily-sales-report/#sl03-rate-{x[0]}">Create rate</a> <a class="btn btn--xs" href="/sales/sl-03-daily-sales-report/#sl03-sendrate-{x[0]}">Send rate</a></td></tr>' for x in vis)
        body = (kpis([(str(v), 'Visits', 'in this DSR', ''), (str(n), 'New accounts', '', ''), (str(pot), 'Potential room nights', 'a month', ''), (str(r), 'Rates sent', '', '')])
                + '<div class="s-scroll"><table class="dt__table dt--hug" data-nosort data-mc><caption class="sr-only">Visits</caption><thead><tr><th scope="col">Time</th><th scope="col">Company / agent</th>'
                  '<th scope="col">Person met</th><th scope="col">Discussion</th><th scope="col">Outcome</th><th scope="col">Rate</th></tr></thead>'
                f'<tbody>{vrows}</tbody></table></div><div class="s-grid2">'
                + area(f'{did}-c', 'Manager comment', '', 2, 'The sales person sees it in My reports')
                + sel(f'{did}-fwd', 'Forward to', ['Do not forward', f'{NEXT} · {NEXT_ROLE}', 'General Manager'], 'Do not forward', 'Next reporting tier (SLS-01)')
                + '</div>')
        foot = (btn('Close', '#main') + btn('Open PDF', '/sales/sl-o01-daily-sales-report-pdf/', icon='file-text', leads='SL-O01')
                + btn('Forward', '#dsr-fwd', icon='send') + btn('Mark reviewed', '#dsr-reviewed', True, 'check'))
        drawers += modal(did, f'{did} · {ex} · {d}', f'Sent {at} by {ch}.', body, foot, 'full', 'SL-04a')
    k = kpis([('3 of 3', 'DSRs due today', '2 sent · 1 not sent yet', 'warn'), ('12', 'Visits today', 'team of 3 executives', ''), ('345', 'Potential room nights', 'a month, today', ''),
              ('2', 'Rates sent today', '', ''), ('3', 'Follow-ups overdue', 'Anjali 2 · Devika 1', 'bad')])
    acts = btn('Sales reports', '/sales/sl-05-sales-reports/', icon='bar-chart', leads='SL-05') + btn('Remind not sent', '#flow-done', True, 'bell')
    main = (header('Team DSR Inbox', 'SL-04', CR + [('Team DSR Inbox', None)], acts)
            + f'<div class="fd-banner fd-banner--info " role="status"><div class="fd-banner__t"><strong>You are {MANAGER} ({MANAGER_ROLE}).</strong> DSRs of the people who report to you arrive here; '
              f'forward a DSR to {NEXT} ({NEXT_ROLE}) when the next level should see it. Reporting tiers: Sales &amp; DSR Setup (SLS-01).</div></div>'
            + k + table('SL-04-1', 'Daily sales reports of the team', ['DSR', 'Date', 'Sales person', 'Visits', 'New', 'Potential RN', 'Rates', 'Status', 'Sent', 'Sent by', ''], rows)
            + drawers + toast('dsr-reviewed', 'DSR reviewed', 'The sales person sees your comment in My reports.') + toast('dsr-fwd', 'DSR forwarded', f'Sent to {NEXT} by WhatsApp and email (PDF).'))
    hb = helpbox('SL-04', 'The reporting manager\'s inbox of Daily Sales Reports.', 'Open a DSR, read the visits, comment, mark it reviewed or forward it to the next level. Rate creation and sending are offered for each visit.',
                 'Sidebar › Sales › Team DSR Inbox; WhatsApp / email link of a DSR', 'SL-03, SL-O01, SL-05')
    make(SHELL, B + 'index.html', 'SL-04', 'Team DSR Inbox', 'Team DSR Inbox', main, 'sl-04-team-dsr-inbox.css', [*__import__('shell').STD_SHEETS, SALES_CSS], hb)


# ---------- SL-05 Sales Reports ----------
def sl05():
    B = '/sales/sl-05-sales-reports/'
    rows = ''
    pops = ''
    for code, name, what, cols, data in REPORTS:
        rows += (f'<article class="rep-row" data-code="{code}-tile"><span class="rep-row__icon">{ic("bar-chart")}</span><div class="rep-row__main"><h3 class="rep-row__name">{name}</h3>'
                 f'<span class="fd-sub">{what}</span></div><span class="code-chip">{code}</span><div class="rep-row__act">'
                 f'<a class="btn btn--primary" href="#sheet-{code}" data-opens="{code}">Open</a><a class="btn" href="#sch-{code}">Schedule</a></div></article>')
        sheet = ('<div class="s-grid2">' + inp(f'{code}-from', 'From', '2026-10-01', 'date', req=True, fw='s') + inp(f'{code}-to', 'To', '2026-10-22', 'date', req=True, fw='s')
                 + sel(f'{code}-ex', 'Sales person', ['All sales people', 'Devika Jacob', 'Swathy Mohan', 'Anjali Jacob'], 'All sales people', fw='m')
                 + sel(f'{code}-cat', 'Category', ['All categories'] + CATS, 'All categories', fw='m') + '</div>')
        pops += modal(f'sheet-{code}', f'{name} – filters', 'Choose the period and filters, then run the report.', sheet, btn('Cancel', '#main') + btn('Run report', f'#pv-{code}', True, 'play'), '', code)
        th = ''.join(f'<th scope="col">{c}</th>' for c in cols)
        tr = ''.join('<tr>' + ''.join(f'<td class="dt__td" data-label="{cols[i]}">{c}</td>' for i, c in enumerate(r)) + '</tr>' for r in data)
        paper = (f'<article class="paper dsr-paper" data-code="{code}"><header class="paper__head"><div><div class="paper__brand">The Aviv Kochi</div>'
                 f'<small>Sales · {name}</small></div><div class="paper__meta"><strong>{name}</strong><br>01-10-2026 to 22-10-2026 · all sales people</div></header>'
                 f'<table class="dt__table dt--hug" data-nosort><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table></article>')
        foot = (btn('Back to filters', f'#sheet-{code}') + f'<a class="btn" href="#flow-file" data-doc="pdf">{ic("download")}PDF</a>'
                f'<a class="btn" href="#flow-file" data-doc="word">{ic("download")}Word</a><a class="btn" href="#flow-file" data-doc="excel">{ic("download")}Excel</a>'
                f'<a class="btn btn--primary" href="#flow-file" data-doc="print">{ic("printer")}Print</a>')
        pops += modal(f'pv-{code}', name, 'A4 preview', paper, foot, 'full', code)
        pops += modal(f'sch-{code}', f'Schedule – {name}', '', '<div class="s-grid2">' + sel(f'{code}-fr', 'Send', ['Daily at 19:30', 'Every Monday 09:00', 'First of the month'], 'Every Monday 09:00')
                      + inp(f'{code}-rc', 'To', f'{MANAGER}, {NEXT}', wide=True) + sel(f'{code}-fm', 'Format', ['PDF', 'Excel'], 'PDF', fw='s') + '</div>',
                      btn('Cancel', '#main') + btn('Save schedule', '#flow-done', True), 'sm')
    k = kpis([('70', 'Visits this month', '22 working days', ''), ('78', 'Potential visits planned', '8 missed', 'warn'), ('12', 'New accounts', '', 'ok'),
              ('1,673', 'Potential room nights', 'a month', ''), ('13', 'Rates sent', '9 contracts signed', ''), ('83 %', 'Follow-ups on time', '', '')])
    main = (header('Sales Reports', 'SL-05', CR + [('Sales Reports', None)], btn('Team DSR Inbox', '/sales/sl-04-team-dsr-inbox/', icon='inbox', leads='SL-04'))
            + k + f'<section class="card" data-code="SL-05-1"><div class="rep-list" role="list">{rows}</div></section>' + pops)
    hb = helpbox('SL-05', 'Reports of the sales team: number of visits, potential (planned) visits, visits by category, conversion from visit to booking, follow-up compliance, DSR submission and account production.',
                 'Open a report, choose From / To and filters, run it; the A4 preview has PDF, Word, Excel and Print below it.', 'Sidebar › Sales › Sales Reports', 'Report previews')
    make(SHELL, B + 'index.html', 'SL-05', 'Sales Reports', 'Sales Reports', main, 'sl-05-sales-reports.css', [*__import__('shell').STD_SHEETS, SALES_CSS], hb)


# ---------- SL-O01 DSR PDF ----------
def slo01():
    B = '/sales/sl-o01-daily-sales-report-pdf/'
    tr = ''.join(f'<tr><td class="dt__td nw">{i + 1}</td><td class="dt__td nw">{v[1]}</td><td class="dt__td"><b>{v[2]}</b><br><small>{v[4]}{" · new" if v[5] else ""}</small></td>'
                 f'<td class="dt__td">{v[8]}<br><small>{v[9]} · {v[10]} · {v[11]}</small></td><td class="dt__td">{v[6]}<br><small>{v[7]}</small></td><td class="dt__td">{v[12]}</td>'
                 f'<td class="dt__td nw">{v[13]}</td><td class="dt__td">{v[15]}<br><small>{v[16]} · {v[17]}</small></td></tr>' for i, v in enumerate(VISITS))
    paper = ('<article class="paper dsr-paper" data-code="SL-O01"><header class="paper__head"><div><div class="paper__brand">The Aviv Kochi</div><small>Bristow Road, Willingdon Island, Kochi 682 003</small></div>'
             f'<div class="paper__meta"><strong>Daily Sales Report</strong><br>DSR-2026-10-0412 · Thu 22-10-2026<br>{ME}, {ME_ROLE} → {MANAGER}</div></header>'
             '<dl class="s-kv dsr-paper__k"><dt>Visits</dt><dd>5 (4 in person, 1 phone)</dd><dt>New accounts</dt><dd>1</dd><dt>Potential</dt><dd>231 room nights / month</dd><dt>Rates sent</dt><dd>1</dd></dl>'
             '<table class="dt__table dt--hug" data-nosort><thead><tr><th scope="col">#</th><th scope="col">Time</th><th scope="col">Company / agent</th><th scope="col">Person met · contact</th>'
             f'<th scope="col">Type</th><th scope="col">Discussion points</th><th scope="col">Potential RN</th><th scope="col">Outcome · next</th></tr></thead><tbody>{tr}</tbody></table>'
             '<p><b>Remarks:</b> Strong corporate demand from Infopark for Q4. Two rate proposals to follow tomorrow.<br><b>Market news:</b> A competitor offered Kerala Trails 10 % below last year for the winter series.</p>'
             '<p class="field__hint">Format provisional – the client (Anoop) will send the hotel\'s DSR format; the layout will follow it.</p></article>'
             '<article class="paper dsr-paper" id="rate-letter" data-code="SL-O01b"><header class="paper__head"><div><div class="paper__brand">The Aviv Kochi</div></div>'
             '<div class="paper__meta"><strong>Contract rate letter</strong><br>CORP-PIS · Periyar Infotech Solutions</div></header>'
             '<p>Dear Ramesh,<br>We are pleased to offer Periyar Infotech Solutions the following contract rates, per room per night before GST, valid 23-10-2026 to 31-03-2027 (blackout 24-12-2026 – 01-01-2027), with last room availability.</p>'
             '<table class="dt__table dt--hug" data-nosort><thead><tr><th scope="col">Room type</th><th scope="col">Single CP</th><th scope="col">Double CP</th><th scope="col">Single MAP</th><th scope="col">Double MAP</th></tr></thead>'
             '<tbody><tr><td class="dt__td">Garden Deluxe</td><td class="dt__td num">₹5,000</td><td class="dt__td num">₹5,500</td><td class="dt__td num">₹5,900</td><td class="dt__td num">₹7,300</td></tr>'
             '<tr><td class="dt__td">Pool Deluxe</td><td class="dt__td num">₹5,600</td><td class="dt__td num">₹6,100</td><td class="dt__td num">₹6,500</td><td class="dt__td num">₹7,900</td></tr>'
             '<tr><td class="dt__td">Deluxe Suite</td><td class="dt__td num">₹9,500</td><td class="dt__td num">₹10,000</td><td class="dt__td num">₹10,400</td><td class="dt__td num">₹11,800</td></tr></tbody></table>'
             f'<p>Please quote rate code <b>CORP-PIS</b> when booking. GST extra as applicable.<br>{ME}, {ME_ROLE}</p></article>')
    bar = (f'<div class="paper-bar no-print">{btn("Back to DSR", B3, icon="arrow-left")}<a class="btn" href="#flow-file" data-doc="pdf">{ic("download")}PDF</a>'
           f'<a class="btn" href="#flow-file" data-doc="word">{ic("download")}Word</a><a class="btn btn--primary" href="#flow-file" data-doc="print">{ic("printer")}Print</a>{btn("Send DSR", B3 + "#sl03-send", icon="send")}</div>')
    main = header('Daily Sales Report – PDF', 'SL-O01', CR + [('Daily Sales Report', B3), ('PDF', None)]) + bar + paper
    hb = helpbox('SL-O01', 'The Daily Sales Report as a document (PDF), and the contract rate letter sent to a company or agent.', 'Download, print or send.', 'SL-03, SL-04', 'SL-03')
    make(SHELL, B + 'index.html', 'SL-O01', 'Daily Sales Report – PDF', 'Daily Sales Report – PDF', main, 'sl-o01-daily-sales-report-pdf.css', [*__import__('shell').STD_SHEETS, SALES_CSS], hb)


# ---------- SLS-01 Sales & DSR Setup ----------
def sls01():
    B = '/sales-setup/sls-01-sales-and-dsr-setup/'
    tiers = [('Sales executive', 'Devika Jacob, Swathy Mohan, Anjali Jacob', 'Sales manager (Gayathri Gopal)', 'Director of sales (Rohit Kumar)'),
             ('Sales manager', 'Gayathri Gopal, Midhun Prem, Sandra Sebastian', 'Director of sales (Rohit Kumar)', 'General Manager'),
             ('Director of sales', 'Rohit Kumar', 'General Manager', '–')]
    trows = [[f'<b>{a}</b>', b, c, d, '<a class="btn btn--xs" href="#sls-tier">Edit</a>'] for a, b, c, d in tiers]
    ct = [[c, 'Yes' if i < 6 else 'Yes', '<a class="btn btn--xs" href="#sls-list">Edit</a>'] for i, c in enumerate(CALL_TYPES)]
    oc = [[o, 'Won' if o in ('Contract signed', 'Booking received') else 'Lost' if o.startswith(('Not', 'Lost')) else 'Open', '<a class="btn btn--xs" href="#sls-list">Edit</a>'] for o in OUTCOMES]
    secA = ('<section class="fd-sec" id="sec-a" data-code="SLS-01-A"><h2 class="fd-sec__t">A · Reporting tiers</h2><p class="fd-sec__d">Who receives the DSR. Each person sends to the tier above; the next level gets it when the sender or manager forwards it, or always when "Copy the next level" is on.</p>'
            + '<div class="s-toolbar" data-flow="add-row">' + btn('Add tier', '#sls-tier', True, 'plus') + '</div>'
            + table('SLS-01-tiers', 'Reporting tiers', ['Role', 'People (from HR)', 'Sends DSR to', 'Next level', ''], trows, nosort=True)
            + '<div class="s-grid2">' + sw('sls-copynext', 'Copy the next level on every DSR', False) + sw('sls-hr', 'Take the reporting manager from the employee record (HR-03)', True) + '</div></section>')
    secB = ('<section class="fd-sec" id="sec-b" data-code="SLS-01-B"><h2 class="fd-sec__t">B · Sending the DSR</h2><p class="fd-sec__d">WhatsApp, email PDF and the automatic daily PDF mail.</p><div class="s-grid2">'
            + sw('sls-wa', 'Send by WhatsApp', True) + sw('sls-mail', 'Send by email with the DSR as PDF', True)
            + sw('sls-auto', 'Mail the DSR as PDF automatically every day', True) + inp('sls-autot', 'Automatic mail at', '19:30', 'time', 'Sent if the sales person has not sent it by then', fw='s')
            + inp('sls-cutoff', 'DSR due by', '19:00', 'time', 'After this time the DSR counts as late (SL-05)', fw='s')
            + sel('sls-days', 'Working days', ['Monday – Saturday', 'Monday – Friday', 'Every day'], 'Monday – Saturday', fw='m')
            + inp('sls-wanum', 'WhatsApp business number', '+91 484 266 0000', 'tel', fw='m')
            + inp('sls-subj', 'Email subject', 'Daily Sales Report – {date} – {sales person}', wide=True)
            + '</div></section>')
    secC = ('<section class="fd-sec" id="sec-c" data-code="SLS-01-C"><h2 class="fd-sec__t">C · Targets</h2><div class="s-grid2">'
            + inp('sls-tv', 'Visits a day per sales person', '5', 'number', fw='s') + inp('sls-tn', 'New accounts a month', '4', 'number', fw='s')
            + inp('sls-tr', 'Potential room nights a month', '600', 'number', fw='s') + inp('sls-fu', 'Follow-up reminder (days before due)', '1', 'number', fw='s')
            + '</div></section>')
    secD = ('<section class="fd-sec" id="sec-d" data-code="SLS-01-D"><h2 class="fd-sec__t">D · Lists used on the visit form</h2>'
            '<p class="fd-sec__d">Company / agent categories come from Sales accounts (SL-01): ' + ', '.join(CATS) + '. <a class="fd-link" href="/sales/sl-01-corporate-and-agents/">Accounts →</a></p>'
            + '<div class="s-toolbar" data-flow="add-row">' + btn('Add type of call', '#sls-list', True, 'plus') + '</div>'
            + table('SLS-01-ct', 'Types of call', ['Type of call', 'In use', ''], ct, nosort=True)
            + '<div class="s-toolbar" data-flow="add-row">' + btn('Add outcome', '#sls-list', True, 'plus') + '</div>'
            + table('SLS-01-oc', 'Outcomes', ['Outcome', 'Counts as', ''], oc, nosort=True) + '</section>')
    pops = (modal('sls-tier', 'Reporting tier', '', '<div class="s-grid2">' + sel('st-role', 'Role', ['Sales executive', 'Sales manager', 'Director of sales'], 'Sales executive')
                  + sel('st-to', 'Sends DSR to', ['Sales manager (Gayathri Gopal)', 'Director of sales (Rohit Kumar)', 'General Manager'], 'Sales manager (Gayathri Gopal)')
                  + sel('st-next', 'Next level', ['Director of sales (Rohit Kumar)', 'General Manager', '–'], 'Director of sales (Rohit Kumar)') + '</div>',
                  btn('Cancel', '#main') + btn('Save', '#flow-done', True), 'sm')
            + modal('sls-list', 'List entry', '', '<div class="s-grid2">' + inp('sl-name', 'Name', '', req=True, wide=True) + sw('sl-use', 'In use', True) + '</div>',
                    btn('Cancel', '#main') + btn('Save', '#flow-done', True), 'sm'))
    foot = '<div class="fd-foot">' + btn('Cancel', '#main') + btn('Save', '#flow-done', True, 'check') + '</div>'
    main = (header('Sales &amp; DSR Setup', 'SLS-01', [('Setup', '/setup/rss-01-setup-home-checklist/'), ('Sales &amp; DSR Setup', None)],
                   btn('Daily Sales Report', '/sales/sl-03-daily-sales-report/', icon='clipboard-list', leads='SL-03'))
            + secA + secB + secC + secD + foot + pops)
    hb = helpbox('SLS-01', 'Settings of the Daily Sales Report: reporting tiers, WhatsApp and email PDF, the automatic daily mail, targets and the lists on the visit form.',
                 'Change and Save. The DSR screens read these settings.', 'Sidebar › Setup › Sales & DSR Setup', 'SL-03, SL-04, SL-05')
    make(SHELL, B + 'index.html', 'SLS-01', 'Sales & DSR Setup', 'Sales & DSR Setup', main, 'sls-01-sales-and-dsr-setup.css', [*__import__('shell').STD_SHEETS, SALES_CSS], hb)


CSS = """/* Sales – Daily Sales Report (client notes 2026-11-19, built 2026-11-24). Brand colours via tokens only. */
.dsr-who { display: flex; flex-wrap: wrap; align-items: center; gap: 12px 16px; padding: 12px 16px; }
.dsr-who__st { margin-left: auto; display: flex; flex-wrap: wrap; align-items: center; gap: 8px; }
.dsr-visits { display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 520px), 1fr)); gap: 12px; }
.dsr-visit { display: grid; gap: 10px; padding: 14px 16px; align-content: start; }
.dsr-visit__h { display: flex; flex-wrap: wrap; align-items: center; gap: 6px 10px; }
.dsr-visit__t { font-weight: 600; color: var(--em-600); }
.dsr-visit__n { margin: 0; font-size: 16px; }
.dsr-visit__k { color: #6B7280; font-size: 13px; }
.dsr-visit__b { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.1fr); gap: 12px; }
@media (max-width: 760px) { .dsr-visit__b { grid-template-columns: 1fr; } }
.dsr-kv { margin: 0; }
.dsr-visit__d p { margin: 4px 0 0; line-height: 1.5; }
.dsr-visit__nx { display: flex; gap: 6px; align-items: center; color: var(--em-600); }
.dsr-visit__f { display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 8px; border-top: 1px solid var(--mist, #E7E3DA); padding-top: 10px; }
.dsr-visit__a { display: flex; flex-wrap: wrap; gap: 6px; }
.dsr-sum__f { display: flex; justify-content: flex-end; gap: 8px; margin-top: 12px; }
.dsr-wa { white-space: pre-wrap; font: 13px/1.5 Inter, system-ui, sans-serif; background: #e7f7ee; border: 1px solid #bfe5cc; border-radius: 12px; padding: 12px; margin: 0; }
.dsr-date .hf-f__c { min-width: 150px; }
.dsr-paper table { margin: 12px 0; }
.dsr-paper__k { display: grid; grid-template-columns: repeat(4, auto 1fr); gap: 4px 10px; }
@media (max-width: 760px) { .dsr-paper__k { grid-template-columns: auto 1fr; } }
.rep-list { list-style: none; margin: 0; padding: 0; display: grid; }
@media (min-width: 1025px) { body[data-screen^="SL"] .cc-kpis { grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); } }
"""


if __name__ == '__main__':
    with open(p('css/aviv/sales.css'), 'w', encoding='utf8') as fh:
        fh.write(CSS)
    for d, f in [('sales/sl-03-daily-sales-report', 'sl-03-daily-sales-report.css'), ('sales/sl-04-team-dsr-inbox', 'sl-04-team-dsr-inbox.css'),
                 ('sales/sl-05-sales-reports', 'sl-05-sales-reports.css'), ('sales/sl-o01-daily-sales-report-pdf', 'sl-o01-daily-sales-report-pdf.css'),
                 ('sales-setup/sls-01-sales-and-dsr-setup', 'sls-01-sales-and-dsr-setup.css')]:
        os.makedirs(p(d), exist_ok=True)
        with open(p(d + '/' + f), 'w', encoding='utf8') as fh:
            fh.write(f'/* {f[:-4].upper()} – screen styles; shared DSR styles are in /css/aviv/sales.css */\n')
    sl03_index(); sl03_history(); sl03_follow(); sl03_plan(); sl04(); sl05(); slo01(); sls01()
    print('built')
