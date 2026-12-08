"""RV-02 / RV-03 / RV-04 / RV-05 (client notes 42-45)."""
import re
from cr import *


def banner(text):
    return f'<div class="fd-banner fd-banner--info rv-src" role="status"><div class="fd-banner__t">{text}</div></div>'


def first_kpis(s, html):
    i = s.find('<ul class="cc-kpis">')
    return s[:i] + html + s[i:] if i > 0 else s


# RV-02 Business on the Books – data from Front Desk (42)
f = 'revenue-management/rv-02-business-on-the-books/index.html'
s = rd(f)
if 'rv-src' not in s:
    s = first_kpis(s, banner('<strong>Data source:</strong> rooms in house and today\'s arrivals / departures come from Front Desk (FD-02, FD-07, FD-14); future stays from Reservations (RS-06). '
                             '<a class="fd-link" href="/front-desk/fd-32-house-status-live/" data-leads-to="FD-32">House status →</a>'))
    wr(f, s)

# RV-03 Pickup & Pace – data from Reservations (43)
f = 'revenue-management/rv-03-pickup-and-pace/index.html'
s = rd(f)
if 'rv-src' not in s:
    s = first_kpis(s, banner('<strong>Data source:</strong> every booking made, changed or cancelled in Reservations (RS-05, RS-08, RS-12) with its creation date – that is how pickup and pace are counted. '
                             '<a class="fd-link" href="/reservation/rs-27-pick-up-performance/" data-leads-to="RS-27">Pick-up performance (RS-27) →</a>'))
    wr(f, s)

# RV-04 Forecast – same date last year, competitor trend (44)
f = 'revenue-management/rv-04-forecast/index.html'
s = rd(f)
if 'rv04-method' not in s:
    sec = ('<section class="fd-sec cc-sec" id="rv04-method" data-code="RV-04-method"><h2 class="fd-sec__t">How the forecast is made</h2><div class="s-grid2">'
           + radios('Forecast method', 'rv04-m', ['Same date last year – last year\'s occupancy for that date (simple)', 'Same date last year + competitor trend (advanced)'],
                    'Same date last year – last year\'s occupancy for that date (simple)',
                    'Simple: forecast = last year\'s occupancy of the same weekday-matched date, plus what is already on the books ahead of last year. Advanced: adjusted by the competitor rate trend of RV-08 (rates rising = demand rising).')
           + sel('rv04-match', 'Match last year by', ['Same weekday (Thu 22 Oct 2026 ↔ Thu 23 Oct 2025)', 'Same calendar date'], 'Same weekday (Thu 22 Oct 2026 ↔ Thu 23 Oct 2025)', fw='l')
           + sel('rv04-ct', 'Competitor trend weight', ['Off', 'Light (±3 %)', 'Normal (±6 %)'], 'Off', 'Used by the advanced method', fw='m')
           + '</div><div class="s-scroll"><table class="dt__table dt--hug" data-nosort data-mc><caption class="sr-only">Forecast from last year</caption><thead><tr><th scope="col">Date</th>'
             '<th scope="col">Same date last year</th><th scope="col" class="dt__th--right">Occupancy last year</th><th scope="col" class="dt__th--right">Competitor trend</th><th scope="col" class="dt__th--right">Forecast occupancy</th></tr></thead><tbody>'
           + ''.join(f'<tr><td class="dt__td nw">{a}</td><td class="dt__td nw">{b}</td><td class="dt__td dt__td--right num">{c}</td><td class="dt__td dt__td--right num">{d}</td><td class="dt__td dt__td--right num"><b>{e}</b></td></tr>'
                     for a, b, c, d, e in [('Thu 22 Oct', 'Thu 23 Oct 2025', '74 %', '+4 % rates up', '76 %'), ('Fri 23 Oct', 'Fri 24 Oct 2025', '70 %', '+6 %', '73 %'),
                                           ('Sat 24 Oct', 'Sat 25 Oct 2025', '86 %', '+2 %', '88 %'), ('Sun 25 Oct', 'Sun 26 Oct 2025', '61 %', '−1 %', '63 %'),
                                           ('Mon 26 Oct', 'Mon 27 Oct 2025', '57 %', '0 %', '58 %')])
           + '</tbody></table></div></section>')
    i = s.find('<section class="fd-sec cc-sec"')
    s = s[:i] + sec + s[i:]
    wr(f, s)

# RV-05 Demand Calendar – create and save events and notes (45)
f = 'revenue-management/rv-05-demand-calendar/index.html'
s = rd(f)
if 'rv05-event' not in s:
    s = s.replace('adding or removing an event is done in Events (RVS-03).', 'add an event or a note with the buttons above – they are saved here and in Events (RVS-03).')
    s = re.sub(r'(<div class="page-header__actions">)', r'\1' + btn('Add note', '#rv05-note', icon='pencil') + btn('Add event', '#rv05-event', True, 'plus'), s, count=1)
    ev = modal('rv05-event', 'Add an event', 'Festival, conference, wedding season, holiday – shown on the calendar and used by the forecast and pricing.',
               '<div class="s-grid2">' + inp('rv05e-n', 'Event name', '', req=True, ph='e.g. Kochi-Muziris Biennale opening', wide=True)
               + inp('rv05e-f', 'From', '2026-12-12', 'date', req=True, fw='s') + inp('rv05e-t', 'To', '2026-12-14', 'date', req=True, fw='s')
               + sel('rv05e-i', 'Impact on demand', ['High', 'Medium', 'Low', 'Negative'], 'High', fw='s')
               + sel('rv05e-c', 'Type', ['Festival', 'Conference / MICE', 'Sports', 'Holiday', 'Wedding season', 'In-house group', 'Other'], 'Festival', fw='m')
               + area('rv05e-note', 'Note for pricing', '', 2) + sw('rv05e-rep', 'Repeat every year', True) + '</div>',
               btn('Cancel', '#main') + btn('Save event', '#rv05-saved', True, 'check'))
    nt = modal('rv05-note', 'Add a note to a date', 'A short note on a day (e.g. "city-wide wedding – push rate").',
               '<div class="s-grid2">' + inp('rv05n-d', 'Date', '2026-11-07', 'date', req=True, fw='s') + inp('rv05n-d2', 'To date', '2026-11-07', 'date', fw='s')
               + area('rv05n-t', 'Note', '', 3, req=True) + sel('rv05n-v', 'Visible to', ['Revenue and Reservations', 'Everyone'], 'Revenue and Reservations', fw='m') + '</div>',
               btn('Cancel', '#main') + btn('Save note', '#rv05-saved', True, 'check'))
    s = insert_before(s, '</main>', ev + nt + toast('rv05-saved', 'Saved', 'On the demand calendar and in Events (RVS-03).'))
    wr(f, s)
print('rv misc ok')
