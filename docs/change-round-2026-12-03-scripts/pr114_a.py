"""Items 118-131 (part A) - Material Requisition (was Purchase Requisition): global rename, Store field, flow strips,
approval wording (Finance first, then GM), approve + reject need a reason, only Finance and GM see approvals (PR-04)."""
import os, re, sys, glob
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import ROOT, rd, wr
from ui import svg, field, modal, ensure_flow_done

# ---- 120: global rename -----------------------------------------------------------------------------------
n = 0
for f in glob.glob(ROOT + '/**/*.html', recursive=True):
    rel = os.path.relpath(f, ROOT).replace(os.sep, '/')
    if rel.startswith(('dev-tools/', 'MY WORK/', 'node_modules/')):
        continue
    s = rd(rel)
    if 'urchase requisition' not in s and 'urchase Requisition' not in s:
        continue
    o = s
    s = s.replace('Purchase Requisition', 'Material Requisition').replace('Purchase requisition', 'Material requisition').replace('purchase requisition', 'material requisition')
    if s != o:
        wr(rel, s); n += 1
print('renamed in', n, 'pages')

FLOW = ('<div class="fd-banner fd-banner--info" data-code="%s-flow">%s<div class="fd-banner__t"><strong>%s</strong>%s</div></div>')


def flow(code, title, text):
    return FLOW % (code, svg('arrow-right', 20), title, text)


# ---- PR-03 index + variants ----------------------------------------------------------------------------------
pages = ['purchase/pr-03-purchase-requisition/index.html'] + sorted(
    os.path.relpath(f, ROOT).replace(os.sep, '/') for f in glob.glob(ROOT + '/purchase/pr-03-purchase-requisition/pr-2026-*.html'))
for P in pages:
    s = rd(P)
    if 'data-code="PR-03-store"' in s:
        continue
    m = re.search(r'for="(\d+)-need"', s)
    pid = m.group(1)
    # store select right after "Required by"
    k = s.find('for="%s-need"' % pid)
    a = s.rfind('<div class="field"', 0, k)
    b = s.find('</div>', s.find('field__hint', k)) + 6
    # the block ends at the closing div of the field: find the end after the hint span
    b = s.find('</div>', k) + 6
    store = ('<div class="field" data-fw="s" data-code="PR-03-store"><label class="field__label" for="%s-store">Store <span class="field__req" title="Required">*</span></label>'
             '<div class="field__wrap"><select class="field__input field__input--select" id="%s-store" name="%s-store" required>'
             '<option>General Store</option><option>Food Store</option></select>%s</div>'
             '<span class="field__hint">The store that receives and issues the goods – General Store or Food Store (Stores Setup, STS-01)</span></div>' % (pid, pid, pid, svg('chevron-down')))
    s = s[:b] + '\n                    ' + store + s[b:]
    # type hint: items not in the list, no stock location, direct service
    s = s.replace('<legend class="field__label">Type</legend>', '<legend class="field__label">Type</legend>', 1)
    # item not in list: hint under the items card heading
    s = re.sub(r'(<section class="lf-card" data-code="PR-03-lines-card"><h3 class="lf-card__t">.*?</h3>)',
               lambda mm: mm.group(1) + '<p class="field__hint">An item that is not in the item list can be typed by name – Purchase adds it to the item master after approval. '
               'Use “Non-stock / direct” for a location that keeps no stock (the goods go straight to the department) and “Service” for direct service work.</p>', s, count=1, flags=re.S)
    # flow strip before the first card
    fl = flow('PR-03', 'Flow', 'Material Requisition → Purchase Order → Purchase Receiving → Issue. The store checks its stock first: if the items are in stock they are issued directly to the department (Material Requisitions, ST-02); '
              'if not, Purchase raises the Purchase Order from this requisition.')
    k = s.find('<section class="lf-card" data-code="PR-03-header">')
    s = s[:k] + fl + '\n                ' + s[k:]
    # approval path: Finance first, GM final
    s = s.replace('<b>HOD</b>', '<b>HOD (endorses)</b>')
    s = s.replace('Each level has 24 hours (PR-X01).', 'Finance approves first and the General Manager gives the final approval – only these two see it in My Approvals (PR-04), and a reason is recorded for every approval or rejection. Each level has 24 hours (PR-X01).')
    wr(P, s)
print('PR-03 done', len(pages))

# ---- PR-04: banner + approve modals --------------------------------------------------------------------------
P = 'purchase/pr-04-my-approvals/index.html'
s = rd(P)
if 'data-code="PR-04-rule"' not in s:
    ban = ('<div class="fd-banner fd-banner--info" data-code="PR-04-rule">%s<div class="fd-banner__t"><strong>Only Finance and the General Manager see these approvals</strong>'
           'Finance (Financial Controller) approves first; once Finance has approved, the final approval goes to the General Manager. A reason is required for every approval and every rejection – it is kept in the history of the document.</div></div>' % svg('user-check', 20))
    k = s.find('<p class="pq-hi">')
    s = s[:k] + ban + '\n            ' + s[k:]
    # approve buttons open the reason pop-up
    s = re.sub(r'href="#ok-(\d+)"', r'href="#ap-\1"', s)
    s = s.replace('>Reject / send back<', '>Reject / send back<')
    # modals before each article
    done = set()

    def addmodal(m):
        no = m.group(1)
        if no in done:
            return m.group(0)
        done.add(no)
        mm = modal('ap-' + no, 'Approve this requisition – reason', 'Your reason is saved in the history of the document with your name, the date and the time.',
                   '<div class="field field--wide"><label class="field__label" for="ap-%s-c">Reason for approving <span class="field__req" title="Required">*</span></label>'
                   '<textarea class="field__input" id="ap-%s-c" name="reason" rows="3" maxlength="250" required></textarea><span class="field__hint">Required – for example “Within budget, rate checked against the last purchase”</span></div>' % (no, no),
                   foot='<a class="btn" href="#main">Cancel</a><button class="btn btn--primary" type="submit" formaction="/purchase/pr-04-my-approvals/#ok-%s">%sApprove</button>' % (no, svg('check', 16)),
                   size='modal--sm', code='PR-P02', form_action='/purchase/pr-04-my-approvals/')
        return mm + '\n              ' + m.group(0)
    s = re.sub(r'<article class="pq-ap [^>]*id="a-(\d+)"', addmodal, s)
    s = s.replace('for="rj-%s-c">Comment' , 'for="rj-%s-c">Comment')
    s = re.sub(r'(<label class="field__label" for="rj-\d+-c">)Comment', r'\1Reason', s)
    s = s.replace('<span class="field__hint">Required – the requester reads this</span>', '<span class="field__hint">Required – the requester reads this and it stays in the history</span>')
    wr(P, s)
print('PR-04 done')
