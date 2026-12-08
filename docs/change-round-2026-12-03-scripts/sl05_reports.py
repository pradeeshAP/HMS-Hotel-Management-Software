"""Items 170, 171 – Sales Reports (SL-05).
170 – Potential visits (planned): every planned visit is listed with the company name (date, company, category, executive,
      purpose, status), under the summary by executive.
171 – Account production after visits: the sales person who made the visit and their mobile number (from HR-03).
Idempotent."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr

P = 'sales/sl-05-sales-reports/index.html'
s = rd(P)
EX = {'Devika Jacob': '+91 97559 48632', 'Swathy Mohan': '+91 96241 49112', 'Anjali Jacob': '+91 93006 97460'}
td = lambda lab, v, extra='': '<td class="dt__td" data-label="%s"%s>%s</td>' % (lab, extra, v)

if 'sl05-plan' not in s:
    V = [('23-10-2026', 'Malabar Spice Exports Pvt Ltd', 'Corporate', 'Devika Jacob', 'Rate renewal 2027', 'Planned'),
         ('23-10-2026', 'Southern Skies Travel', 'Travel agent', 'Swathy Mohan', 'Winter series allotment', 'Planned'),
         ('24-10-2026', 'Cochin Marine Services Ltd', 'Corporate', 'Devika Jacob', 'Crew contract', 'Planned'),
         ('24-10-2026', 'Kerala State Delegation Office', 'Government', 'Anjali Jacob', 'Delegation stays, Dec', 'Planned'),
         ('26-10-2026', 'Backwater Analytics Pvt Ltd', 'Corporate', 'Swathy Mohan', 'Account on hold – follow-up', 'Follow-up due'),
         ('26-10-2026', 'Spice Route Hospitality Consultants', 'Corporate', 'Anjali Jacob', 'Training programme rooms', 'Planned'),
         ('21-10-2026', 'Ernakulam Pharma Distributors', 'Corporate', 'Devika Jacob', 'First meeting', 'Missed – moved to 28-10'),
         ('20-10-2026', 'Kerala Trails Travel Co', 'Travel agent', 'Swathy Mohan', 'Contract signature', 'Made'),
         ('20-10-2026', 'Skyline Airways Crew Desk', 'Airline (crew)', 'Anjali Jacob', 'Crew rate review', 'Overdue')]
    rows = ''.join('<tr>' + td('Date', d, ' data-w2 data-t') + td('Company', '<b>%s</b>' % c, ' data-w2') + td('Category', k) + td('Executive', e, ' data-w2')
                   + td('Purpose', p) + td('Status', st, ' data-w2') + '</tr>' for d, c, k, e, p, st in V)
    tbl = ('<h3 class="rv-h3 sl05-plan">Planned visits by company</h3><table class="dt__table dt--hug" data-nosort data-mc><thead><tr><th scope="col">Date</th><th scope="col">Company</th>'
           '<th scope="col">Category</th><th scope="col">Executive</th><th scope="col">Purpose</th><th scope="col">Status</th></tr></thead><tbody>' + rows + '</tbody></table>')
    a = s.index('id="pv-SL-R02"')
    b = s.index('</table>', a) + len('</table>')
    s = s[:b] + tbl + s[b:]
    print('170 planned visits by company')

if 'data-label="Sales person"' not in s[s.index('id="pv-SL-R07"'):]:
    a = s.index('id="pv-SL-R07"')
    b = s.index('</table>', a)
    i = s.rfind('<table', a, b)
    seg = s[i:b]
    seg = seg.replace('<th scope="col">Last visit</th>', '<th scope="col">Last visit</th><th scope="col">Sales person</th>', 1)
    names = list(EX)
    k = [0]

    def row(m):
        r = m.group(0)
        if '<th' in r:
            return r
        n = names[k[0] % 3]
        k[0] += 1
        return r[:-5] + '<td class="dt__td nw" data-label="Sales person" data-w2>%s<span class="fd-sub num">%s</span></td></tr>' % (n, EX[n])
    seg = re.sub(r'<tr>.*?</tr>', row, seg, flags=re.S)
    s = s[:i] + seg + s[b:]
    print('171 sales person on', k[0], 'rows')
wr(P, s)
