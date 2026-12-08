"""Item 7: only the GM, the Front Office Manager, the Operations Manager or a department head can send a reply.
RPS-03 section C sets the roles and the people; every review reply (RPM-03, RPM-M03) and the survey inbox say so, and the
policy check before sending shows the sender check. Others (Guest Relations, Duty Manager) can write and save a draft. Idempotent."""
import os, re, sys, glob
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr, ROOT

P = 'reputation-manager-setup/rps-03-scores-and-reply-rules/index.html'
s = rd(P)
if 'name="rps03-roles"' not in s:
    i = s.find('<section class="fd-sec" id="sec-c"')
    e = s.find('</section>', i) + len('</section>')
    old = s[i:e]
    lc = old[old.find('<p class="rps-lc">'):old.find('</section>')]

    def chk(name, val, on=True, hint=''):
        return ('<label class="check"><input class="check__input" type="checkbox" name="%s" value="%s"%s><span class="check__box"></span>%s%s</label>'
                % (name, val, ' checked' if on else '', val, (' <span class="fd-muted">– %s</span>' % hint) if hint else ''))
    roles = ''.join(chk('rps03-roles', r) for r in ('General Manager', 'Front Office Manager', 'Operations Manager', 'Department heads'))
    people = ''.join([
        chk('repliers', 'Vikram Nair (General Manager)'), chk('repliers', 'Anita Menon (Front Office Manager)'),
        chk('repliers', 'Operations Manager', hint='post to confirm'),
        chk('repliers', 'Sunita Ranjan (Head – Housekeeping)'), chk('repliers', 'Rajeev Krishnan (Head – Engineering)'),
        chk('repliers', 'Sanal Raj (Head – IT)'), chk('repliers', 'Farhan Ali (Head – F&amp;B)'),
        chk('repliers', 'Deepak Chacko (Head – Recreation)', hint='to confirm'), chk('repliers', 'Anil Das (Head – Security)'),
        chk('repliers', 'Neha Mathew (Guest Relations Manager)', on=False, hint='drafts only'),
        chk('repliers', 'Rahul Varma (Duty Manager)', on=False, hint='drafts only')])
    new = ('<section class="fd-sec" id="sec-c" data-code="RPS-03-C"><h2 class="fd-sec__t">C · Who sends replies</h2>'
           '<p class="fd-sec__d">Only the GM, the Front Office Manager, the Operations Manager or a department head can send a reply to a review or a survey. '
           'Anyone else with access (for example Guest Relations) can write a reply and save it as a draft; one of these people sends it. '
           'Department heads come from Departments &amp; topics (<a class="fd-link" href="/reputation-manager-setup/rps-06-departments-and-topics/" data-leads-to="RPS-06">RPS-06</a>).</p>'
           '<div class="s-grid2"><fieldset class="field fd-fieldset field--wide"><legend class="field__label">Roles that can send a reply <span class="field__req" title="Required">*</span></legend>'
           '<div class="row fd-multi">' + roles + '</div><span class="field__hint">A reply goes out under the sender\'s own name and staff ID. No GM approval step.</span></fieldset>'
           '<fieldset class="field fd-fieldset field--wide"><legend class="field__label">People who can send a reply</legend><div class="row fd-multi">' + people + '</div>'
           '<span class="field__hint">Filled from the roles above and the department heads; untick a person to stop them sending. Users without the right only save drafts.</span></fieldset>'
           '<div class="field field--toggle"><label class="sw" for="rps03-sign"><input id="rps03-sign" type="checkbox" role="switch" checked><span class="sw__track"></span>Sign every reply with the sender\'s name, designation and staff ID</label></div>'
           '<div class="field field--toggle"><label class="sw" for="rps03-gmcopy"><input id="rps03-gmcopy" type="checkbox" role="switch" checked><span class="sw__track"></span>Copy the GM on replies to bad reviews (for information, no approval)</label></div></div>'
           + lc.replace('on 24-11-2026', 'on 04-12-2026') + '</section>')
    s = s[:i] + new + s[e:]
    wr(P, s)
    print('RPS-03 section C rewritten')

OLD = 'No approval is needed: anyone with access sends the reply, under their own name and staff ID. AI drafts are never posted by themselves.'
NEW = ('Only the GM, Front Office Manager, Operations Manager or a department head can send a reply (<a class="fd-link" href="/reputation-manager-setup/rps-03-scores-and-reply-rules/#sec-c" data-leads-to="RPS-03">RPS-03</a>); '
       'others save a draft for them. No GM approval step. AI drafts are never posted by themselves.')
CHECK = ('<div class="s-note s-note--ok"><span><strong>Sender check passed:</strong> you hold a role that can send replies – GM, Front Office Manager, Operations Manager or department head (RPS-03).</span></div>')
n = 0
for f in glob.glob(ROOT + '/reputation-manager/**/*.html', recursive=True):
    p = os.path.relpath(f, ROOT).replace(os.sep, '/')
    s = rd(p); o = s
    s = s.replace(OLD, NEW)
    s = re.sub(r'(<div class="modal modal--sm" id="rpm-p11-[^"]*"[^>]*>.*?<div class="modal__body">)(?!<div class="s-note s-note--ok"><span><strong>Sender check)',
               lambda m: m.group(1) + CHECK, s, flags=re.S)
    if s != o:
        wr(p, s); n += 1
print('pages updated', n)
