"""Item 213: an enquiry can be closed (not only 'marked lost'). RS-02, RS-03 and every RS-03a page say
'Close enquiry'; the reasons come from RSS-20 Reason codes, type 'Closed enquiry' (old 'Lost enquiry'), which gets
two more reasons (guest cancelled the trip, duplicate enquiry). Idempotent."""
import os, re, sys, glob
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr, ROOT

NEW = [('TRIPCXL', 'Guest cancelled the trip'), ('DUPL', 'Duplicate enquiry')]
REP = [('Mark enquiries lost', 'Close enquiries'), ('Mark enquiry lost', 'Close enquiry'), ('Mark as lost', 'Close enquiry'),
       ('Mark selected lost', 'Close selected'), ('>Mark lost<', '>Close enquiry<'), ('send a quote, mark lost or convert', 'send a quote, close or convert'),
       ('Lost: ', 'Closed: '), ('Stage · Lost', 'Stage · Closed'), ('>Lost<', '>Closed<')]
pages = ['reservation/rs-02-enquiry-entry/index.html', 'reservation/rs-03-enquiry-list/index.html'] + \
    [os.path.relpath(p, ROOT).replace(os.sep, '/') for p in glob.glob(os.path.join(ROOT, 'reservation/rs-03a-enquiry-detail/*.html'))]
for p in pages:
    s = rd(p)
    o = s
    for a, b in REP:
        s = s.replace(a, b)
    # the reason list of the close pop-up = RSS-20 'Closed enquiry'
    s = re.sub(r'(<option>No response</option>)(\s*)(</select>)',
               lambda m: m.group(1) + ''.join(m.group(2) + '<option>%s</option>' % r for _, r in NEW) + m.group(2) + m.group(3)
               if NEW[0][1] not in s else m.group(0), s)
    s = re.sub(r'(<label class="field__label" for="f\d+">)Reason( <span class="field__req">\*</span></label>\s*<div class="field__wrap">\s*<select class="field__input field__input--select" id="f\d+">\s*<option selected>Price too high)',
               r'\1Closing reason\2', s)
    if s != o:
        wr(p, s)
        print('changed', p)

# RSS-20 – type 'Closed enquiry' with two more reasons
p = 'setup/rss-20-reason-codes/index.html'
s = rd(p)
s = s.replace('Lost enquiry', 'Closed enquiry')
LAST = 25  # highest RSS-P17 pop-up before this round
if 'TRIPCXL' not in s:
    row = [m.group(0) for m in re.finditer(r'[ \t]*<tr[^>]*>(?:(?!</tr>).)*</tr>\n', s, re.S) if '>NORESP<' in m.group(0)][0]
    s = s.replace(row, row + ''.join(row.replace('NORESP', c).replace('No response', r).replace('rc-16', 'rc-%d' % (LAST + k))
                                     for k, (c, r) in enumerate(NEW, 1)), 1)
if 'id="RSS-P17-rc-%d"' % (LAST + 1) not in s:
    i = s.find('<div class="modal" id="RSS-P17-rc-16"')
    j = s.find('<div class="modal" id="RSS-P17-rc-17"')  # a whole pop-up: from its opening to the next one
    md = s[i:j]
    mds = ''
    for k, (code, reason) in enumerate(NEW, 1):
        n = LAST + k
        m2 = md.replace('rc-16', 'rc-%d' % n).replace('NORESP', code).replace('No response', reason)
        m2 = re.sub(r'(id|for)="f(\d{3,5})"', lambda q: '%s="f%sc%d"' % (q.group(1), q.group(2), n), m2)  # unique field ids
        mds += m2
    s = s[:j] + mds + s[j:]
wr(p, s)
print('RSS-20 done')
