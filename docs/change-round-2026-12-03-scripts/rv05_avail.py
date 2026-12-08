"""Item 247: RV-05 Demand Calendar shows the rooms still available on every future date (91 sellable rooms less
what is on the books), beside the occupancy, in the same red-to-green scale as RV-01. Idempotent."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr
P = 'revenue-management/rv-05-demand-calendar/index.html'
s = rd(P)
SELL = 91
if 'rv-av' not in s:
    s, n = re.subn(r'(<i class="rv-oc rv-oc--h\d">)(\d+)(</i>)',
                   lambda m: '%s%s %%%s<em class="rv-av">%d avl</em>' % (m.group(1), m.group(2), m.group(3), SELL - round(SELL * int(m.group(2)) / 100)), s)
    print('cells', n)
    s = re.sub(r'(<div class="rv-legend">)', r'\1<span class="rv-legend__n">Each date: % on the books · rooms still available (avl) of 91 sellable</span>', s, count=1)
    wr(P, s)
c = 'revenue-management/rv-05-demand-calendar/rv-05-demand-calendar.css'
t = rd(c) if os.path.exists(os.path.join('D:/PMS (OR) HMS/live screens', c)) else ''
if '.rv-av' not in t:
    wr(c, t + '\n/* 2026-12-03 (client 247): available rooms on every date */\n.rv-av { display: block; font-style: normal; font-size: 10.5px; line-height: 1.2; color: var(--ink-3); white-space: nowrap; }\n.rv-legend__n { margin-right: 12px; color: var(--ink-3); font-size: 12px; }\n')
