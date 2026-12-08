"""Items 224–228, Sales – Corporate & Agents (SL-01), Corporate & Agent Rates (SL-02), New account (SL-06).
224 – no Parent account.
225 – 'Non-commissionable rate' in Commission payout / Rate type / Commission paid on / Rate basis.
226 – Valid from / to are picked from a calendar, never typed (SL-06, SL-02 calendars; SL-01 season dates open the
      season's calendar form instead of a typed date box).
227 – rates can be typed straight into a grid on SL-06 (room type × meal plan × single / double / triple), the upload stays.
228 – commission payout bank account in full (holder, number, IFSC, bank), paid monthly. Idempotent."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr
from dpk import dpk

MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
NONCOM = 'Non-commissionable rate (no commission)'

# ---------------- SL-06 ----------------
P = 'sales/sl-06-new-corporate-agent-account/index.html'
s = rd(P)
src01 = rd('sales/sl-01-corporate-and-agents/index.html')
# 224
s = re.sub(r'<div class="field"><label class="field__label">Parent account</label><div class="field__wrap"><select aria-label="Parent account".*?</select></div>(?:<span class="field__hint">[^<]*</span>)?</div>\s*', '', s, count=1, flags=re.S)
# 225
if NONCOM not in s:
    s = s.replace('<option value="s">After each stay</option></select>', '<option value="s">After each stay</option><option value="none">%s</option></select>' % NONCOM, 1)
    s = s.replace('<option value="bar">BAR with commission</option></select>', '<option value="bar">BAR with commission</option><option value="noncom">Non-commissionable rate</option></select>', 1)
# 228
if 'sl6-bank' not in s:
    s = s.replace('<div class="field"><label class="field__label">Bank account for commission</label><input aria-label="Bank account for commission" class="field__input" type="text" value="" placeholder="Account number and IFSC"><span class="field__hint">Shown masked after saving</span></div>',
                  '<div class="field sl6-bank"><label class="field__label">Commission paid to – account holder</label><input aria-label="Account holder" class="field__input" type="text" value="" placeholder="As on the bank account"></div>'
                  '<div class="field" data-fw="m"><label class="field__label">Bank account number</label><input aria-label="Bank account number" class="field__input num" type="text" inputmode="numeric" value="" placeholder="Account number"><span class="field__hint">Shown masked after saving</span></div>'
                  '<div class="field" data-fw="s"><label class="field__label">IFSC</label><input aria-label="IFSC" class="field__input" type="text" value="" placeholder="For example SBIN0070123" maxlength="11"></div>'
                  '<div class="field"><label class="field__label">Bank and branch</label><input aria-label="Bank and branch" class="field__input" type="text" value="" placeholder="Filled from the IFSC"><span class="field__hint">The monthly commission statement is paid to this account (Payments, FN-06)</span></div>', 1)
# 226
if 'id="sl06-from"' not in s:
    s = s.replace('<div class="field"><label class="field__label">Valid from – to</label><input aria-label="Valid from – to" class="field__input" type="text" value="1 Apr 2026 – 31 Mar 2027" placeholder=""></div>',
                  '<div class="field" data-fw="s"><label class="field__label" for="sl06-from">Valid from</label>' + dpk(src01, 'sl06-from', '2026-04-01') + '</div>'
                  '<div class="field" data-fw="s"><label class="field__label" for="sl06-to">Valid to</label>' + dpk(src01, 'sl06-to', '2027-03-31') + '</div>', 1)
# 227 – direct rate grid
if 'rs19-direct' not in s:
    BASE = [('GDLX', 'Garden Deluxe Room', 6159), ('PDLX', 'Pool Deluxe Room', 6863), ('DLXS', 'Deluxe Suite', 11439), ('PRMS', 'Premium Suite', 19359)]
    MEAL = [('EP', -799), ('CP', 0), ('MAP', 1399), ('AP', 2598)]
    fmt = lambda v: '{:,}'.format(v) if v < 100000 else str(v)

    def inr(v):
        t = str(v)
        if len(t) <= 3:
            return t
        head, tail = t[:-3], t[-3:]
        head = re.sub(r'(\d)(?=(\d\d)+$)', r'\1,', head)
        return head + ',' + tail
    rows = ''
    for code, name, b in BASE:
        for mp, add in MEAL:
            single = b + add
            double = b + 800 + 2 * add
            triple = double + 1500 + add
            cell = lambda v, occ: ('<td class="dt__td dt__td--right" data-label="%s"><div class="field__wrap field__wrap--money"><span class="field__prefix">₹</span>'
                                   '<input class="field__input num" inputmode="decimal" value="%s" aria-label="%s %s %s rate"></div></td>') % (occ, inr(v), code, mp, occ)
            rows += ('<tr><td class="dt__td nw" data-label="Room type" data-t><span class="code-chip">%s</span> %s</td><td class="dt__td" data-label="Meal plan">%s</td>' % (code, name, mp)
                     + cell(single, 'Single') + cell(double, 'Double') + cell(triple, 'Triple') + '</tr>')
    grid = ('<div class="rs19-direct"><h4 class="rs19-sub">Or type the rates here <small>Per night before GST, for the season chosen – no upload needed</small></h4>'
            '<div class="s-grid3"><div class="field" data-fw="s"><label class="field__label" for="sl06-dseason">Season</label><div class="field__wrap"><select class="field__input field__input--select" id="sl06-dseason">'
            '<option>Shoulder</option><option>Monsoon</option><option selected>Regular</option><option>Peak</option></select>'
            '<svg class="icon field__chevron" viewBox="0 0 24 24" aria-hidden="true"><use href="/assets/icons/sprite.svg#chevron-down"/></svg></div>'
            '<span class="field__hint">Each season keeps its own grid; the factor above fills the others</span></div></div>'
            '<div class="s-scroll"><table class="dt__table dt--hug rs19-dtab" data-nosort><caption class="sr-only">Account rates by room type, meal plan and occupancy</caption>'
            '<thead><tr><th scope="col">Room type</th><th scope="col">Meal plan</th><th scope="col" class="dt__th--right">Single</th><th scope="col" class="dt__th--right">Double</th><th scope="col" class="dt__th--right">Triple</th></tr></thead>'
            '<tbody>' + rows + '</tbody></table></div></div>')
    s, n = re.subn(r'(<div class="rs19-upl">.*?</div>)', lambda m: m.group(1) + grid, s, count=1, flags=re.S)
    assert n == 1
    s = s.replace('Or leave the grid on “BAR minus the discount” and edit single rates after saving.', 'Or type the rates in the grid below, or leave it on “BAR minus the discount”.')
wr(P, s)
c = 'sales/sl-06-new-corporate-agent-account/sl-06-new-corporate-agent-account.css'
t = rd(c)
if '.rs19-direct' not in t:
    wr(c, t + '\n/* 2026-12-03 (client 227): rates typed straight into a grid */\n.rs19-direct { display: grid; gap: 10px; margin-top: 14px; }\n'
           '.rs19-direct .rs19-sub small { margin-left: 8px; font: 400 12px var(--font-ui); color: var(--ink-3); }\n'
           '.rs19-dtab .field__wrap--money { min-width: 120px; }\n')
print('SL-06 done', s.count('Parent account'), s.count(NONCOM), s.count('rs19-direct'), s.count('id="sl06-from"'))

# ---------------- SL-02 ----------------
P = 'sales/sl-02-corporate-and-agent-rates/index.html'
s = rd(P)
for fid in ('sl02-from', 'sl02-to', 'sl02-book'):
    m = re.search(r'<input class="field__input num" id="%s" type="date" value="([^"]+)">' % fid, s)
    if m:
        s = s.replace(m.group(0), dpk(src01, fid, m.group(1)), 1)
if 'Non-commissionable rate' not in s:
    s = s.replace('<option>BAR with commission</option></select>', '<option>BAR with commission</option><option>Non-commissionable rate</option></select>', 1)
wr(P, s)
print('SL-02 date boxes left', s.count('type="date"'), 'noncom', s.count('Non-commissionable rate'))

# ---------------- SL-01 ----------------
P = 'sales/sl-01-corporate-and-agents/index.html'
s = src01
if NONCOM not in s:
    s = s.replace('<option>Total bill</option>', '<option>Total bill</option><option>%s</option>' % NONCOM)


def pick(m):
    # the season dates are shown, and changed in the season's calendar form (no typing)
    seg = m.group(0)
    acct = re.search(r'href="#(RS-19a-AC-\d+)"', s[m.end():m.end() + 4000])
    y, mo, d = m.group(3).split('-')
    return ('<a class="rg2-d rg2-d--pick" href="#%s" title="Change the dates in the calendar"><span class="sr-only">%s</span>'
            '<span class="rg2-dt num" id="%s">%d %s %s</span></a>') % (acct.group(1) if acct else 'RS-19a-AC-001', m.group(1), m.group(2), int(d), MON[int(mo) - 1], y)


s = re.sub(r'<label class="rg2-d"><span class="sr-only">(From|To)</span><input class="rg2-dt num" id="([^"]+)" type="date" value="([^"]+)"></label>', pick, s)
wr(P, s)
print('SL-01 typed dates left', s.count('class="rg2-dt num" id="rgAC') - s.count('<span class="rg2-dt num"'), 'noncom', s.count(NONCOM))
c = 'sales/sl-01-corporate-and-agents/sl-01-corporate-and-agents.css'
t = rd(c)
if '.rg2-d--pick' not in t:
    wr(c, t + '\n/* 2026-12-03 (client 226): season dates are picked from the calendar, never typed */\n'
           '.rg2-d--pick { display: block; text-decoration: none; }\n'
           '.rg2-d--pick .rg2-dt { display: inline-flex; align-items: center; cursor: pointer; white-space: nowrap; }\n'
           '.rg2-d--pick:hover .rg2-dt, .rg2-d--pick:focus-visible .rg2-dt { background: var(--br-50); }\n')
