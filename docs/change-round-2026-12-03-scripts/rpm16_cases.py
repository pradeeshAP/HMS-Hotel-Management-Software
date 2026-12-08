"""Item 16: a case is raised by the Front Office team from any review (Review Inbox drawer, review detail) or survey
answer and tagged to the department that must act. Cases (RPM-13) no longer has its own "New case" option.
Also (item 7) the review drawers in the inbox no longer say "needs approval": replies are sent by the allowed roles. Idempotent."""
import os, re, sys, glob
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr, span, cut, ROOT

DET = 'reputation-manager/rpm-03-review-details/'
has_case = {os.path.basename(f)[:-5] for f in glob.glob(ROOT + '/' + DET + 'rv-*.html') if 'id="rpm-p15-' in open(f, encoding='utf8').read()}

# 1. Review Inbox drawers
for f in glob.glob(ROOT + '/reputation-manager/rpm-02-review-inbox/*.html'):
    p = os.path.relpath(f, ROOT).replace(os.sep, '/')
    s = rd(p); o = s
    s = s.replace('<span class="field__hint">Post is allowed only for good reviews without an approval rule; AI drafts are never posted by themselves.</span>',
                  '<span class="field__hint">Sent by the GM, Front Office Manager, Operations Manager or a department head (RPS-03); AI drafts are never posted by themselves.</span>')
    out, pos = [], 0
    for m in re.finditer(r'<div class="modal modal--drawer" id="rpm-d04-(rv-\d+)"', s):
        a, b = span(s, m.start(), 'div')
        if a < pos:
            continue
        rid = m.group(1); d = s[a:b]
        d = d.replace('<span class="btn is-disabled" aria-disabled="true" title="Replies to 2 stars or less need approval">Post (needs approval)</span>',
                      '<a class="btn" href="/%s%s.html#rpm-p11-%s" data-leads-to="RPM-P11">Send reply</a>' % (DET, rid, rid))
        if 'data-leads-to="RPM-P15"' not in d and rid in has_case:
            d = d.replace('<a class="btn btn--primary" href="/%s%s.html" data-leads-to="RPM-03">Open full</a>' % (DET, rid),
                          '<a class="btn" href="/%s%s.html#rpm-p15-%s" data-leads-to="RPM-P15">Create case</a>'
                          '<a class="btn btn--primary" href="/%s%s.html" data-leads-to="RPM-03">Open full</a>' % (DET, rid, rid, DET, rid))
        out.append(s[pos:a]); out.append(d); pos = b
    out.append(s[pos:]); s = ''.join(out)
    if s != o:
        wr(p, s); print('inbox', p)

# 2. review detail: the case form says it is tagged to a department
for f in glob.glob(ROOT + '/' + DET + 'rv-*.html'):
    p = os.path.relpath(f, ROOT).replace(os.sep, '/')
    s = rd(p); o = s
    s = re.sub(r'(<p class="modal__desc">From review (RV-\d+)\.)</p>',
               r'\1 Tag the department that must act – its head is alerted and the case shows in Cases.</p>', s)
    s = s.replace('<span class="field__hint">Default from the topic.</span>', '<span class="field__hint">Concerned department – default from the topic (RPS-06).</span>')
    if s != o:
        wr(p, s)

# 3. Cases: no "New case" here
for f in glob.glob(ROOT + '/reputation-manager/rpm-13-cases/*.html'):
    p = os.path.relpath(f, ROOT).replace(os.sep, '/')
    s = rd(p); o = s
    s = re.sub(r'<a class="btn btn--primary" href="#rpm-p15-new" data-leads-to="RPM-P15">(?:<svg.*?</svg>)?New case</a>', '', s, flags=re.S)
    s, _ = cut(s, 'id="rpm-p15-new"')
    if 'rpm13-from' not in s:
        k = s.find('</header>', s.find('<main')) + len('</header>')
        s = s[:k] + ('\n<div class="fd-banner fd-banner--info rpm13-from" role="status"><div class="fd-banner__t"><strong>Cases are raised from a review or a survey answer.</strong> '
                     'The Front Office team opens any review in the <a class="fd-link" href="/reputation-manager/rpm-02-review-inbox/" data-leads-to="RPM-02">Review Inbox</a> '
                     '(or an answer in the <a class="fd-link" href="/reputation-manager/rpm-08-surveys/" data-leads-to="RPM-08">Survey Inbox</a>), chooses Create case and tags the concerned department. '
                     'A low score opens a case by itself.</div></div>') + s[k:]
    s = s.replace('RPM-P15 create', 'RPM-P15 create (from a review)')
    if s != o:
        wr(p, s); print('cases', p, 'new-case left', s.count('#rpm-p15-new'))
