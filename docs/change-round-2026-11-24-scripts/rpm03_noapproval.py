"""RPM-03 review pages (client notes items 19, 20): no GM approval, anyone sends a reply under their own name / staff ID,
AI replies in English only."""
import re, glob, os
from cr import *

ME = 'Neha Mathew · staff ID EMP-0142 · Guest Relations (you)'
SIGN = ('<div class="field"><span class="field__label">Signature <span class="rps-auto" title="Filled by the system">auto</span></span>'
        f'<div class="rps-static">{ME}</div><span class="field__hint">Every reply goes out under the name and staff ID of the person who sends it.</span></div>')


def english_only(s):
    s = re.sub(r'(<select[^>]*name="(?:language|lang)"[^>]*>).*?(</select>)', r'\1<option value="English" selected>English</option>\2', s, flags=re.S)
    s = s.replace('Languages of the hotel templates; default: the review language.', 'Replies are written in English only (RPS-05).')
    s = s.replace('<span class="field__hint">Default: the review language.</span>', '<span class="field__hint">English only (RPS-05).</span>')
    return s


def fix(s):
    s = english_only(s)
    # signature = sender, approver removed
    s = re.sub(r'<div class="field"><label class="field__label" for="rp[^"]*-signature">Signature </label>.*?</div>(?:<span class="field__hint">[^<]*</span>)?</div>', SIGN, s, count=1, flags=re.S)
    s = re.sub(r'<div class="field"><label class="field__label" for="rp[^"]*-approver">Approver .*?</div><span class="field__hint">[^<]*</span></div>', '', s, count=1, flags=re.S)
    # buttons
    s = re.sub(r'(<a class="btn btn--primary" href="#rpm-p11-[^"]*" data-leads-to="RPM-P11">)Send for approval</a>', r'\1' + ic('send') + 'Send reply</a>', s)
    s = re.sub(r'(<a class="btn btn--primary" href="#rpm-p11-[^"]*" data-leads-to="RPM-P11">)Post reply</a>', r'\1' + ic('send') + 'Send reply</a>', s)
    s = re.sub(r'<a class="btn btn--primary" href="#rpm-p12-(rv-\d+)">Continue</a>', r'<a class="btn btn--primary" href="#rpm-p13-\1">Continue</a>', s)
    s = s.replace('Checked before approval or posting.', 'Checked before the reply is sent.')
    # the approval pop-up goes
    s = re.sub(r'<div class="modal[^"]*" id="rpm-p12-rv-\d+".*?</form></div>\n?', '', s, count=1, flags=re.S)
    s = s.replace('Replies to 2 stars or less need approval; AI drafts are never posted by themselves.',
                  'No approval is needed: anyone with access sends the reply, under their own name and staff ID. AI drafts are never posted by themselves.')
    # banner
    s = re.sub(r'<div class="fd-banner fd-banner--warn " role="status"><div class="fd-banner__t"><strong>Waiting approval\.</strong> Sent to ([^·]*)· ([0-9-]+) · <a[^>]*>Open the approval queue →</a></div></div>',
               r'<div class="fd-banner fd-banner--info " role="status"><div class="fd-banner__t"><strong>Draft ready.</strong> Written \2 · no approval needed – send it below; it goes out under your name and staff ID.</div></div>', s)
    s = re.sub(r'<div class="fd-toast__text">Sent for approval<small>[^<]*</small></div>',
               '<div class="fd-toast__text">Reply sent<small>Posted under your name and staff ID; logged in the audit (RPM-X11).</small></div>', s)
    s = s.replace('Waiting approval', 'Draft ready')
    return s


if __name__ == '__main__':
    n = 0
    for f in sorted(glob.glob(os.path.join(ROOT, 'reputation-manager/rpm-03-review-details/rv-*.html'))):
        rel = os.path.relpath(f, ROOT).replace('\\', '/')
        s = rd(rel)
        t = fix(s)
        if t != s:
            wr(rel, t); n += 1
    print('changed', n)
