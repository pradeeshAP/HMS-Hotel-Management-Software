"""Items 116, 119, 121, 122, 124, 128 (part B): PO approval wording, PR-05 quotation PDF + item-wise vendor + rate change,
PR-06 banner, PRS-03 approvals rule."""
import os, re, sys, glob
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import ROOT, rd, wr
from ui import svg, field, modal, ensure_flow_done


def banner(code, title, text, kind='info', icon='user-check'):
    return '<div class="fd-banner fd-banner--%s" data-code="%s">%s<div class="fd-banner__t"><strong>%s</strong>%s</div></div>' % (kind, code, svg(icon, 20), title, text)


# ---- PR-07 pages: PO approval = Finance, then GM ---------------------------------------------------------
RULE = 'Approval: Finance (Financial Controller) first, then the General Manager for the final approval (Approval Matrix, PRS-03) – the Purchase Manager raises the PO. A reason is recorded for every approval and rejection.'
n = 0
for f in sorted(glob.glob(ROOT + '/purchase/pr-07-purchase-order/*.html')):
    P = os.path.relpath(f, ROOT).replace(os.sep, '/')
    s = rd(P); o = s
    s = re.sub(r'Approval by value before GST \([^)]*\):[^<]*?\(Approval Matrix, PRS-03\)\.', RULE, s)
    s = re.sub(r'By value before GST – up to ₹25,000 the Purchase Manager;[^<]*?24 hours per level\.', RULE + ' 24 hours per level.', s)
    s = s.replace('<b>Purchase Manager</b>', '<b>Purchase Manager (raises)</b>')
    if s != o:
        wr(P, s); n += 1
print('PO pages', n)

# ---- PR-06: banner -----------------------------------------------------------------------------------------
P = 'purchase/pr-06-purchase-orders/index.html'
s = rd(P)
if 'data-code="PR-06-rule"' not in s:
    k = s.find('<div class="law')
    if k < 0:
        k = s.find('<main')
        k = s.find('</header>', k) + 9
    s = s[:k] + '\n          ' + banner('PR-06-rule', 'Every Purchase Order needs Finance and the General Manager', 'The Purchase Manager creates the PO from the requisitions or the quotation comparison; Finance (Financial Controller) approves first and the General Manager gives the final approval. Only these two see the approval (My Approvals, PR-04).') + s[k:]
    wr(P, s)
print('PR-06 ok')

# ---- PR-05 ----------------------------------------------------------------------------------------------------
P = 'purchase/pr-05-quotations-and-comparison/index.html'
C = 'purchase/pr-05-quotations-and-comparison/pr-05-quotations-and-comparison.css'
s = rd(P)
if 'data-code="PR-05-pdf"' not in s:
    s = s.replace('(Purchase Rules, PRS-04)', '(Approval Matrix, PRS-03)')
    # PDF attach + record, in the "Enter quotes" form, before its foot
    pdf = ('<fieldset class="field fd-fieldset field--wide pq5-pdf" data-code="PR-05-pdf"><legend class="field__label">%sQuotation PDF <small>attach the vendor’s quotation – every file is recorded</small></legend>'
           '<div class="pq5-up"><div class="field__wrap"><select class="field__input field__input--select" name="pdf_vendor" aria-label="Vendor of the quotation"><option>Bharat Electricals Kochi · V-3012</option><option>Lumen Lighting Solutions Pvt Ltd · V-3018</option><option>Sree Gokulam Power Systems · V-2014</option></select>%s</div>'
           '<input class="field__input" type="file" name="quote_pdf" accept="application/pdf" aria-label="Quotation PDF"><button class="btn btn--sm" type="submit" formnovalidate formaction="#flow-done">%sAttach</button></div>'
           '<ul class="pq5-files">'
           '<li>%s<b>Bharat_Electricals_Q-1187.pdf</b><span>Bharat Electricals Kochi · 312 KB · attached by Sanjay Mohan, 22 Oct 2026 10:12</span></li>'
           '<li>%s<b>Lumen_Lighting_QT-4410.pdf</b><span>Lumen Lighting Solutions Pvt Ltd · 268 KB · attached by Sanjay Mohan, 22 Oct 2026 11:40</span></li>'
           '<li>%s<b>SreeGokulam_Quote_0921.pdf</b><span>Sree Gokulam Power Systems · 341 KB · attached by Sanjay Mohan, 22 Oct 2026 14:05</span></li></ul>'
           '<span class="field__hint">PDF only, up to 5 MB. The file name, vendor, size, the person and the time are kept with the RFQ and shown to the approver.</span></fieldset>'
           % (svg('paperclip', 16), svg('chevron-down'), svg('upload', 14), svg('file-text', 14), svg('file-text', 14), svg('file-text', 14)))
    k = s.find('<div class="pq-foot"><span class="pq-sp">Send RFQ emails')
    s = s[:k] + pdf + s[k:]
    # item-wise vendor + editable rates, before the "reason" block of the comparison form
    rows = [('LED panel 2 × 2 ft 36 W', '40 pc', [('Lumen Lighting Solutions Pvt Ltd', 1090), ('Bharat Electricals Kochi', 1150), ('Sree Gokulam Power Systems', 1240)]),
            ('Contactor 32 A 3-pole', '6 pc', [('Sree Gokulam Power Systems', 1390), ('Bharat Electricals Kochi', 1420), ('Lumen Lighting Solutions Pvt Ltd', 1560)])]
    tr = ''
    for i, (it, q, vs) in enumerate(rows, 1):
        qty = int(q.split()[0])
        opts = ''.join('<option%s>%s – ₹%s%s</option>' % (' selected' if j == 0 else '', v, '{:,}'.format(r), ' (lowest)' if j == 0 else '') for j, (v, r) in enumerate(vs))
        best = vs[0][1] * qty
        tr += ('<tr><td class="dt__td" data-label="Item"><strong>%s</strong></td><td class="dt__td num" data-label="Quantity">%s</td>'
               '<td class="dt__td" data-label="Vendor and rate"><div class="field__wrap"><select class="field__input field__input--select" name="item_vendor_%d" aria-label="Vendor for %s">%s</select>%s</div></td>'
               '<td class="dt__td dt__td--right num" data-label="Amount">₹%s</td></tr>' % (it, q, i, it, opts, svg('chevron-down'), '{:,}.00'.format(best)))
    itemwise = ('<div class="pq5-iw" data-code="PR-05-itemwise"><h4 class="ol-sec">%sVendor for each item <small>compare price item by item – different items can go to different vendors</small></h4>'
                '<div class="s-scroll"><table class="dt__table"><caption class="sr-only">Vendor chosen for each item</caption><thead><tr><th scope="col">Item</th><th scope="col">Quantity</th><th scope="col">Vendor and rate</th><th scope="col" class="dt__th--right">Amount</th></tr></thead><tbody>%s</tbody></table></div>'
                '<p class="field__hint">Lowest rate per item is pre-selected: LED panels from Lumen (₹43,600.00) and contactors from Sree Gokulam (₹8,340.00) = ₹51,940.00 before freight and GST. One PO is created for each vendor chosen.</p>'
                '<details class="pq5-edit"><summary>%sEdit quotation rates</summary>'
                '<div class="s-grid2">%s</div>'
                '<p class="field__hint">Any change of a quoted rate is submitted for approval (Finance, then the General Manager) with the reason; the old rate stays visible in the history.</p>'
                '<div class="la-add__a"><button class="btn btn--sm" type="submit" formnovalidate formaction="#flow-done">Submit rate change for approval</button></div></details></div>'
                % (svg('layers', 16), tr, svg('pencil', 14),
                   field('Item', 'rc-i', 'rc_item', 'select', ['LED panel 2 × 2 ft 36 W', 'Contactor 32 A 3-pole'], fw='s') + field('Vendor', 'rc-v', 'rc_vendor', 'select', ['Bharat Electricals Kochi', 'Lumen Lighting Solutions Pvt Ltd', 'Sree Gokulam Power Systems'], fw='s') +
                   field('New rate (₹)', 'rc-r', 'rc_rate', 'number', fw='x', req=True) + field('Reason', 'rc-w', 'rc_reason', fw='l', req=True, ph='Why the rate changes, for example revised quotation dated 23 Oct')))
    mm = re.search(r'<div class="pq-if"><div class="field field--wide">\s*<label class="field__label" for="sel-why">', s)
    k = mm.start()
    s = s[:k] + itemwise + s[k:]
    s = ensure_flow_done(s)
    wr(P, s)
    c = rd(C)
    wr(C, c + '''
.pq5-up { display: grid; grid-template-columns: minmax(180px, 1fr) minmax(180px, 1fr) auto; gap: 8px; align-items: center; margin-bottom: 8px; }
.pq5-files { list-style: none; margin: 0 0 6px; padding: 0; display: grid; gap: 4px; }
.pq5-files li { display: flex; flex-wrap: wrap; gap: 4px 10px; align-items: center; font-size: 13px; padding: 6px 10px; border: 1px solid var(--line, #e7e3da); border-radius: 10px; }
.pq5-files li .icon { color: var(--em-600, #1f3d33); }
.pq5-files li span { color: var(--muted, #6b7280); }
.pq5-iw { margin: 12px 0; }
.pq5-edit { margin-top: 8px; border: 1px solid var(--line, #e7e3da); border-radius: 12px; padding: 8px 12px; }
.pq5-edit summary { cursor: pointer; font-weight: 600; display: flex; align-items: center; gap: 6px; }
@media (max-width: 760px) { .pq5-up { grid-template-columns: 1fr; } }
''')
print('PR-05 ok')

# ---- PRS-03: approval rule banner ---------------------------------------------------------------------------
P = 'purchase-setup/prs-03-approval-matrix/index.html'
s = rd(P)
if 'data-code="PRS-03-rule"' not in s:
    k = s.find('<div class="law')
    if k < 0:
        k = s.find('</nav>', s.find('<main')) + 6
    s = s[:k] + '\n          ' + banner('PRS-03-rule', 'Purchase approvals – Finance first, then the General Manager',
                                         'Material Requisitions and Purchase Orders are approved by the Financial Controller first; after Finance has approved, the final approval goes to the General Manager. Only these two see the approval list (My Approvals, PR-04). A reason is required for approval and for rejection. A new vendor and a change of rate follow the same two steps.') + s[k:]
    wr(P, s)
print('PRS-03 ok')
