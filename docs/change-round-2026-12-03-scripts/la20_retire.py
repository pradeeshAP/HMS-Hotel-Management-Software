"""Items 20, 22, 23: Production (LA-04), Delivery & Billing (LA-05, merged into LA-02), Washing batches (LA-07, part of
production), Machines & run log (LA-10), machine setup (LAS-07), wash programmes & dosage (LAS-08) and the machine /
chemical reports (LA-R07, LA-R08) are removed; links are repointed or dropped. Machines will come under Assets later."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr, cut
from retire import retire

p = 'laundry/la-11-laundry-reports/index.html'
s = rd(p)
for c in ('LA-R07', 'LA-R08'):
    s, n = cut(s, 'data-code="%s-tile"' % c)
    for k in ('sheet-%s' % c, 'pv-%s' % c):
        s, _ = cut(s, 'id="%s"' % k)
wr(p, s)
p = 'laundry-setup/las-01-laundry-setup-home/index.html'
s = rd(p)
for c in ('LAS-07', 'LAS-08'):
    s, _ = cut(s, 'data-code="%s-card"' % c)
wr(p, s)
retire({'/laundry/la-04-production-board/': '/laundry/la-02-guest-laundry-orders/',
        '/laundry/la-05-delivery-and-billing/': '/laundry/la-02-guest-laundry-orders/',
        '/laundry/la-07-washing-batches/': '/laundry/la-12-laundry-management/',
        '/laundry/la-10-machines-and-run-log/': None,
        '/laundry-setup/las-07-machines/': None,
        '/laundry-setup/las-08-wash-programmes-and-dosage/': None,
        '/laundry/la-r07-machine-utilisation/': None,
        '/laundry/la-r08-chemical-consumption/': None})
