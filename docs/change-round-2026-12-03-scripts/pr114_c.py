"""Items 114, 116, 117, 125 (part C): vendor approval by Finance then GM, vendor items and rates, retire PRS-04 Purchase Rules and
PR-09 Service Billing."""
import os, re, sys, glob
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import ROOT, rd, wr
from ui import svg, field
from retire import retire, pages

# ---- PRS-01 ---------------------------------------------------------------------------------------------------
P = 'purchase-setup/prs-01-vendor-master/index.html'
C = 'purchase-setup/prs-01-vendor-master/prs-01-vendor-master.css'
s = rd(P)
if 'pm--fa' not in s:
    s = s.replace('3 vendors are waiting for approval by the Financial Controller', '3 vendors are waiting for approval – Finance first, then the General Manager')
    s = s.replace('Check the GST certificate, PAN and the cancelled cheque before approving – only approved vendors appear on RFQs and POs (BR-01).',
                  'Finance (Financial Controller) checks the GST certificate, PAN and the cancelled cheque and approves first; the General Manager gives the final approval. Only vendors approved by both appear on RFQs and POs (BR-01).')
    s = s.replace('New vendors start as Pending approval; the Financial Controller verifies the documents and bank details and approves them.',
                  'A new vendor is saved as Pending approval and can be used only after Finance and then the General Manager have approved it.')
    for v in re.findall(r'id="ap-(v\d+)"', s):
        s = s.replace('<i class="pm pm--ap" id="ap-%s"></i>' % v, '<i class="pm pm--fa" id="fa-%s"></i><i class="pm pm--ap" id="ap-%s"></i>' % (v, v), 1)
        # row button: Finance approves, then GM approves
        s = re.sub(r'<a class="btn btn--sm btn--primary" href="#ap-%s">Approve</a>' % v,
                   '<a class="btn btn--sm btn--primary vn-b1" href="#fa-%s">Finance approves</a><a class="btn btn--sm btn--primary vn-b2" href="#ap-%s">GM approves</a>' % (v, v), s)
    # banner list buttons -> Finance step
    s = re.sub(r'(<li><a href="#vf-(v\d+)">[^<]*</a> <span class="fd-muted">[^<]*</span> <a class="btn btn--sm btn--primary" href=")#ap-(v\d+)(">)Approve',
               lambda m: m.group(1) + '#fa-' + m.group(3) + m.group(4) + 'Finance approves', s)
    # finance-approved state in the status cell
    s = s.replace('<span class="vn-now"><span class="pill hk-pill vn--pend">Pending approval</span></span>',
                  '<span class="vn-now"><span class="pill hk-pill vn--pend">Pending approval</span></span><span class="pill hk-pill vn--pend vn-fa">Finance approved · GM to approve</span>')
    s = re.sub(r'(<span class="fd-sub vn-now">Created by[^<]*</span>)', r'\1<span class="fd-sub vn-fa">Finance: Lakshmi Ishaan, just now – waiting for the General Manager</span>', s)
    s = s.replace('by Lakshmi Ishaan, just now', 'Finance Lakshmi Ishaan, then GM Vikram Nathan, just now')
    # items and rates section in the Add vendor form
    cats = ['Fresh produce', 'Meat & seafood', 'Dairy', 'Dry groceries', 'Beverages', 'Housekeeping supplies', 'Guest amenities', 'Linen', 'Engineering spares', 'Printing & stationery']
    items = ['Basmati rice 1121', 'Refined sunflower oil', 'Bed sheet king', 'Bath towel', 'LED panel 2 × 2 ft 36 W', 'Contactor 32 A 3-pole']
    rows = ''
    for i in range(1, 4):
        rows += ('<div class="vn5-row">%s%s%s%s%s</div>' % (
            field('Item category', 'nv-ic%d' % i, 'nv-ic%d' % i, 'select', cats, fw='s'),
            field('Item', 'nv-it%d' % i, 'nv-it%d' % i, 'select', ['– choose from the item master –'] + items, fw='s'),
            field('Unit', 'nv-un%d' % i, 'nv-un%d' % i, 'select', ['kg', 'litre', 'pc', 'box', 'set'], fw='x'),
            field('Rate (₹)', 'nv-rt%d' % i, 'nv-rt%d' % i, 'number', fw='x', extra=' min="0" step="0.01"'),
            field('Valid from', 'nv-vf%d' % i, 'nv-vf%d' % i, 'date', fw='x', value='2026-10-22')))
    sec = ('<section class="vn-sec" data-code="PRS-01-items"><h3 class="vn-sec__t">Items and rates</h3>'
           '<p class="field__hint">The items this vendor supplies and the rate for each item. Several vendors (A, B, C…) can quote the same item – Purchase compares them item by item and picks a different vendor for each item where it is cheaper (Quotations &amp; Comparison, PR-05). '
           'Item categories and items come from the item master of Stores Setup (STS-02 / STS-04); a rate change on an approved vendor is submitted for approval.</p>%s'
           '<a class="btn btn--sm" href="#prs-p01">%sAdd another item</a></section>' % (rows, svg('plus', 14)))
    m = re.search(r'<section class="vn-sec">\s*<h3 class="vn-sec__t">Bank details</h3>', s)
    s = s[:m.start()] + sec + s[m.start():]
    # save -> submit for approval
    s = s.replace('Saved as Pending approval – the Financial Controller is notified (in-app). Written to the setup audit log with the old and new values (PRS-X02).',
                  'Saved as Pending approval – the vendor can be used only after the Financial Controller and then the General Manager have approved it; both are notified (in-app). Written to the setup audit log with the old and new values (PRS-X02).')
    s = s.replace('<button class="btn btn--primary" type="submit">Save vendor</button>', '<button class="btn btn--primary" type="submit">Submit for approval</button>')
    wr(P, s)
    c = rd(C)
    wr(C, c + '''
.vn-fa, .vn-b2 { display: none; }
.vn-row:has(.pm--fa:target) .vn-fa { display: inline-flex; }
.vn-row:has(.pm--fa:target) .vn-fa.fd-sub { display: block; }
.vn-row:has(.pm--fa:target) .vn-b2 { display: inline-flex; }
.vn-row:has(.pm--fa:target) :is(.vn-now, .vn-b1) { display: none; }
.vn-row:has(.pm--ap:target) .vn-fa { display: none; }
.vn5-row { display: flex; flex-wrap: wrap; gap: 10px; margin-bottom: 6px; }
''')
print('PRS-01 ok')

# ---- text fixes before retiring ------------------------------------------------------------------------------
for P in ('purchase/pr-01-purchase-dashboard/index.html', 'purchase/pr-o03-comparative-statement/index.html', 'purchase-setup/prs-01-vendor-master/index.html',
          'purchase-setup/prs-02-vendor-categories/index.html', 'purchase-setup/prs-03-approval-matrix/index.html', 'purchase-setup/prs-05-terms-templates-and-numbering/index.html'):
    s = rd(P); o = s
    s = s.replace('Purchase Rules (PRS-04)', 'the Approval Matrix (PRS-03)').replace('Purchase Rules, PRS-04', 'Approval Matrix, PRS-03').replace('Purchase Rules', 'Approval Matrix')
    s = re.sub(r'[ \t]*<a href="/purchase-setup/prs-04-purchase-rules/"[^>]*>Rules</a>\r?\n?', '', s)
    if s != o:
        wr(P, s)

# remove rows of permission matrices / registries that list the retired screens
ROWRE = re.compile(r'<tr\b(?:(?!</tr>).)*?(?:PRS-04|PR-09|prs-04-purchase-rules|pr-09-service-billing)(?:(?!</tr>).)*?</tr>\s*', re.S)
n = 0
for f in pages():
    rel = os.path.relpath(f, ROOT).replace(os.sep, '/')
    if rel.startswith(('purchase-setup/prs-04', 'purchase/pr-09', 'dev-tools/', 'MY WORK/')):
        continue
    s = open(f, encoding='utf8', errors='surrogateescape', newline='').read()
    if 'PRS-04' not in s and 'PR-09' not in s and 'prs-04-purchase-rules' not in s and 'pr-09-service-billing' not in s:
        continue
    t = ROWRE.sub('', s)
    if t != s:
        open(f, 'w', encoding='utf8', errors='surrogateescape', newline='').write(t); n += 1
print('rows removed in', n, 'pages')

retire({'/purchase-setup/prs-04-purchase-rules/': '/purchase-setup/prs-03-approval-matrix/',
        '/purchase/pr-09-service-billing/': '/purchase/pr-06-purchase-orders/'}, tag='2026-12-06')
