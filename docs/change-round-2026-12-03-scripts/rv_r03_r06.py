"""Item 264: Pickup report (RV-R03) – the rooms picked up on the selected date (Thu 22 Oct 2026), by stay month; only
months with pickup are listed (January has none and is left out), future months such as March 2027 appear when something
was picked up for them; the list grows with the stay dates. The 7-day matrix below keeps only months with pickup.
Item 265: Rate change history (RV-R06) – 'Old' becomes the immediate past rate, with when it was set and the change. Idempotent."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr


def inr(v):
    t = str(int(v))
    if len(t) <= 3:
        return t
    h, tl = t[:-3], t[-3:]
    return re.sub(r'(\d)(?=(\d\d)+$)', r'\1,', h) + ',' + tl


P = 'revenue-management/rv-r03-pickup-report/index.html'
s = rd(P)
if 'rv-r03-day' not in s:
    # stay month, bookings, rooms, room nights, revenue
    M = [('Oct 2026', 6, 9, 17, 142800), ('Nov 2026', 8, 14, 31, 262400), ('Dec 2026', 4, 6, 15, 168300), ('Feb 2027', 1, 2, 6, 52200), ('Mar 2027', 2, 3, 7, 61600)]
    rows = ''.join('<tr><td data-label="Stay month" data-t>%s</td><td class=pq-r data-label="Bookings">%d</td><td class=pq-r data-label="Rooms">%d</td>'
                   '<td class=pq-r data-label="Room nights">%d</td><td class=pq-r data-label="Revenue">₹%s</td><td class=pq-r data-label="ADR">₹%s</td></tr>'
                   % (m, b, r, n, inr(v), inr(round(v / n))) for m, b, r, n, v in M)
    T = [sum(x[i] for x in M) for i in (1, 2, 3, 4)]
    rows += ('<tr class="hr-tot"><td data-label="Stay month"><b>Total</b></td><td class=pq-r data-label="Bookings"><b>%d</b></td><td class=pq-r data-label="Rooms"><b>%d</b></td>'
             '<td class=pq-r data-label="Room nights"><b>%d</b></td><td class=pq-r data-label="Revenue"><b>₹%s</b></td><td class=pq-r data-label="ADR"><b>₹%s</b></td></tr>'
             % (T[0], T[1], T[2], inr(T[3]), inr(round(T[3] / T[2]))))
    day = ('<h3 class="rv-h3 rv-r03-day">Picked up on Thu 22 Oct 2026, by stay month</h3>'
           '<table data-mc><thead><tr><th>Stay month</th><th class=pq-r>Bookings</th><th class=pq-r>Rooms</th><th class=pq-r>Room nights</th><th class=pq-r>Revenue</th><th class=pq-r>ADR</th></tr></thead>'
           '<tbody>' + rows + '</tbody></table>'
           '<p class="hr-foot">Only stay months with something picked up on the date are listed (none for Jan 2027); a booking made today for a later month, such as March, adds that month.</p>'
           '<h3 class="rv-h3">Last 7 days, by stay month</h3>')
    i = s.index('<table data-mc>')
    s = s[:i] + day + s[i:]
    s = s.replace('<b>Pickup report</b><br>bookings made 16-10 to 22-10-2026 by stay month', '<b>Pickup report</b><br>picked up on 22-10-2026 · last 7 days by stay month', 1)
    wr(P, s)
    print('RV-R03 day table')
# the filter sheet: a 'Picked up on' date
s = rd(P)
if 'name="pickup_on"' not in s:
    m = re.search(r'<form[^>]*id="[^"]*"[^>]*>|<div class="modal[^"]*" id="rep-filters"', s)
    a = s.find('id="rep-filters"')
    fld = re.search(r'<div class="field"[^>]*><label class="field__label"[^>]*>From</label>', s[a:])
    if fld:
        k = a + fld.start()
        s = s[:k] + ('<div class="field" data-fw="s"><label class="field__label" for="rv-r03-on">Picked up on</label>'
                     '<input class="field__input num" id="rv-r03-on" name="pickup_on" type="date" value="2026-10-22"><span class="field__hint">Stay months with pickup on this date</span></div>') + s[k:]
        wr(P, s)
        print('RV-R03 filter added')
    else:
        print('RV-R03 filter: From field not found')

P = 'revenue-management/rv-r06-rate-change-history/index.html'
s = rd(P)
if 'Immediate past rate' not in s:
    s = s.replace('<th class=pq-r>Old</th><th class=pq-r>New</th>', '<th class=pq-r>Immediate past rate</th><th>Past rate set</th><th class=pq-r>New</th><th class=pq-r>Change</th>', 1)
    k = [0]

    def row(m):
        r = m.group(0)
        old = int(re.sub(r'\D', '', re.search(r'data-label="Old">([^<]+)<', r).group(1)))
        new = int(re.sub(r'\D', '', re.search(r'data-label="New">([^<]+)<', r).group(1)))
        when = re.search(r'aria-label="Show all details">([^<]+)</td>', r).group(1)
        d, mo, y = when.split(' ')[0].split('-')
        k[0] += 1
        prev = '%02d-%s-%s %s' % (max(1, int(d) - 1 - k[0] % 3), mo, y, ['10:05', '16:40', '09:15'][k[0] % 3])
        ch = new - old
        r = r.replace('data-label="Old">', 'data-label="Immediate past rate">', 1)
        r = re.sub(r'(<td class=pq-r data-label="New">[^<]+</td>)', lambda q: q.group(1) + '<td class="pq-r %s" data-label="Change">%s₹%s</td>' % ('rv-up' if ch >= 0 else 'rv-dn', '+' if ch >= 0 else '−', inr(abs(ch))), r, count=1)
        r = r.replace('<td class=pq-r data-label="New">', '<td data-label="Past rate set">%s</td><td class=pq-r data-label="New">' % prev, 1)
        return r
    a = s.index('<th class=pq-r>Immediate past rate</th>')
    b = s.index('</table>', a)
    seg = re.sub(r'<tr><td data-label="When".*?</tr>', row, s[a:b], flags=re.S)
    s = s[:a] + seg + s[b:]
    s = s.replace('</table><p class="hr-foot">', '</table><p class="hr-foot">Immediate past rate: the rate that stood just before the change, and when it was set. ', 1)
    wr(P, s)
    print('RV-R06 rows', seg.count('data-label="Change"'))
