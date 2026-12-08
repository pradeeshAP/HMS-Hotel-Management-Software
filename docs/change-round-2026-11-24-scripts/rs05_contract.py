"""RS-05 (client notes item 57): a corporate / agent booking picks the account's contract rate automatically.
A "Contract rate" auto field follows the GST number on every booking form; CSS :has() shows the plan of the chosen account
(the plans and accounts are read from SL-02). Group bookings keep a manual rate (item 58, RS-14b)."""
import re
from cr import *

sl02 = rd('sales/sl-02-corporate-and-agent-rates/index.html')
body = sl02[sl02.find('data-code="SL-02-list"'):]
body = body[:body.find('</tbody>')]
acc_plan = {}
for row in re.findall(r'<tr[^>]*>(.*?)</tr>', body, re.S):
    code = re.search(r'<b>([A-Z0-9-]+)</b><br><span class="field__hint">([^<]*)</span>', row)
    if not code:
        continue
    rate = re.search(r'data-label="GDLX double"[^>]*>([^<]*)<', row)
    meal = re.search(r'data-label="Meal plan"[^>]*>([^<]*)<', row)
    for a in re.findall(r'<span class="code-chip" title="[^"]*">([A-Z]+)</span>', row):
        acc_plan.setdefault(a, (code.group(1), code.group(2), rate.group(1) if rate else '', meal.group(1) if meal else ''))
print(len(acc_plan), 'accounts with a plan')

f = 'reservation/rs-05-new-reservation/index.html'
s = rd(f)
accounts = sorted(set(re.findall(r'rs05-gstin__x" data-co="([A-Z]+)"', s)))
spans = ''.join(
    f'<span class="rs05-crate__x" data-co="{a}">{acc_plan[a][0]} · {acc_plan[a][1]} – GDLX {acc_plan[a][3]} double {acc_plan[a][2]}</span>' if a in acc_plan
    else f'<span class="rs05-crate__x" data-co="{a}">No contract plan – BAR applies (add one in SL-02)</span>' for a in accounts)
field = ('<div class="field rs05-crate"><span class="field__label">Contract rate <span class="rb__auto">auto</span></span><div class="rs05-gstin__v rs05-crate__v num">'
         '<span class="rs05-crate__none">Pick the account – its contract rate is applied</span>' + spans + '</div>'
         '<span class="field__hint">From Corporate &amp; Agent Rates (SL-02); the nightly rates below use it. <a class="fd-link" href="/sales/sl-02-corporate-and-agent-rates/">Rates →</a></span></div>')
if 'rs05-crate' not in s:
    n = 0
    def add(m):
        global n
        n += 1
        return field + m.group(0)
    s = re.sub(r'<div class="field rs05-gstin">', add, s)
    wr(f, s)
    print('fields added', n)
css = '\n/* 2026-11-24 contract rate picked up from the account (client notes 57) */\n.rs05-crate { display: none; }\n.rs05:has(.rs05-billto option:is([value="company"],[value="agent"]):checked) .rs05-crate { display: grid; }\n.rs05-crate__x { display: none; }\n.rs05:has(.rs05-bacs option:not([value=""]):checked) .rs05-crate__none { display: none; }\n.rs05-crate__none { color: var(--ink-3); font-weight: 400; }\n' + \
      ''.join(f'.rs05:has(.rs05-bacs option[value="{a}"]:checked) .rs05-crate__x[data-co="{a}"] {{ display: inline; }}\n' for a in accounts)
cf = 'reservation/rs-05-new-reservation/rs-05-new-reservation.css'
c = rd(cf)
if 'rs05-crate' not in c:
    wr(cf, c + css)
print('ok')
