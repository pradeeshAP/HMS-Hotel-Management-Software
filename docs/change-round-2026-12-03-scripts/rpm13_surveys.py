"""Items 13, 14, 15: survey design moves to Reputation Setup; only the Survey Inbox stays in Reputation Management.
- RPM-08 survey list (Active / Draft / Archived)  -> RPS-17 Survey List   (reputation-manager-setup/rps-17-survey-list/)
- RPM-09 Survey Builder                           -> RPS-18 Survey Builder (reputation-manager-setup/rps-18-survey-builder/)
- RPM-10 Survey Sending Rules                     -> RPS-19 Sending Rules  (reputation-manager-setup/rps-19-survey-sending-rules/)
- RPM-08 becomes the Survey Inbox: every answered survey, open / read / reply (item 15).
- The builder starts with no questions: each hotel writes its own (item 13).
Idempotent (the moves run once; text edits check before writing)."""
import os, re, sys, glob, shutil
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr, span, cut, ROOT

RM, RS = 'reputation-manager/', 'reputation-manager-setup/'
L17, B18, S19 = RS + 'rps-17-survey-list/', RS + 'rps-18-survey-builder/', RS + 'rps-19-survey-sending-rules/'
A = lambda p: os.path.join(ROOT, p)

# ---------------------------------------------------------------- 1. move / copy the folders
if not os.path.isdir(A(L17)):
    os.makedirs(A(L17))
    for f in ('index.html', 'draft.html', 'archived.html'):
        shutil.copy(A(RM + 'rpm-08-surveys/' + f), A(L17 + f))
    shutil.copy(A(RM + 'rpm-08-surveys/rpm-08-surveys.css'), A(L17 + 'rps-17-survey-list.css'))
    for f in ('draft.html', 'archived.html'):
        os.remove(A(RM + 'rpm-08-surveys/' + f))
    print('RPS-17 made')
for src, dst, old_css, new_css in ((RM + 'rpm-09-survey-builder/', B18, 'rpm-09-survey-builder.css', 'rps-18-survey-builder.css'),
                                   (RM + 'rpm-10-survey-sending-rules/', S19, 'rpm-10-survey-sending-rules.css', 'rps-19-survey-sending-rules.css')):
    if os.path.isdir(A(src)):
        shutil.move(A(src), A(dst))
        os.rename(A(dst + old_css), A(dst + new_css))
        print('moved', src, '->', dst)

# ---------------------------------------------------------------- 2. links and codes everywhere
PATHS = [('/reputation-manager/rpm-09-survey-builder/', '/' + B18), ('/reputation-manager/rpm-10-survey-sending-rules/', '/' + S19),
         ('/reputation-manager/rpm-08-surveys/draft.html', '/' + L17 + 'draft.html'),
         ('/reputation-manager/rpm-08-surveys/archived.html', '/' + L17 + 'archived.html')]
pages = [p for p in glob.glob(ROOT + '/**/*.html', recursive=True) if 'node_modules' not in p]
for f in pages:
    s = open(f, encoding='utf8', errors='surrogateescape', newline='').read()
    o = s
    for a, b in PATHS:
        s = s.replace(a, b)
    if 'reputation' in f.replace('\\', '/'):
        s = re.sub(r'\bRPM-09\b', 'RPS-18', s)
        s = re.sub(r'\bRPM-10\b', 'RPS-19', s)
    if s != o:
        open(f, 'w', encoding='utf8', errors='surrogateescape', newline='').write(s)

SETUP_CRUMB = ('<ol><li><a href="/common/cm-06-home-launcher/">Home</a></li><li><a href="/reputation-manager-setup/rps-01-reputation-setup-home/">Reputation Setup</a></li>'
               '<li><a href="/reputation-manager-setup/rps-07-surveys/">Surveys</a></li><li><span aria-current="page">%s</span></li></ol>')


def to_setup(p, code, title):
    s = rd(p); o = s
    s = re.sub(r'<ol><li><a href="/common/cm-06-home-launcher/">Home</a></li>.*?</ol>', lambda m: SETUP_CRUMB % title, s, count=1, flags=re.S)
    s = re.sub(r'rpm-0[89]-[a-z-]+\.css|rpm-10-[a-z-]+\.css', lambda m: {'rpm-08-surveys.css': 'rps-17-survey-list.css'}.get(m.group(0), m.group(0)), s)
    # sidebar: the page is part of Reputation Setup
    s = s.replace(' is-active" href="/reputation-manager/rpm-08-surveys/" data-nav="RPM-08" aria-current="page"', '" href="/reputation-manager/rpm-08-surveys/" data-nav="RPM-08"')
    s = re.sub(r'<a class="nav__item is-active" (href="[^"]*" data-nav="RPM-[^"]*") aria-current="page"', r'<a class="nav__item" \1', s)
    if 'aria-current="page" title="Reputation Setup Home"' not in s:
        s = s.replace('<a class="nav__item" href="/reputation-manager-setup/rps-01-reputation-setup-home/" data-nav="RPS-01" title="Reputation Setup Home">',
                      '<a class="nav__item is-active" href="/reputation-manager-setup/rps-01-reputation-setup-home/" data-nav="RPS-01" aria-current="page" title="Reputation Setup Home">', 1)
    if s != o:
        wr(p, s)


for f in ('index.html', 'draft.html', 'archived.html'):
    p = L17 + f
    s = rd(p); o = s
    s = s.replace('<a href="/reputation-manager/rpm-08-surveys/" aria-current="page">', '<a href="/' + L17 + '" aria-current="page">')
    s = s.replace('<a href="/reputation-manager/rpm-08-surveys/">Active', '<a href="/' + L17 + '">Active')
    s = re.sub(r'\bRPM-08\b', 'RPS-17', s).replace('data-nav="RPS-17"', 'data-nav="RPM-08"')
    s = s.replace('rpm-08-surveys.css', 'rps-17-survey-list.css')
    s = s.replace('<h1 class="page-header__title">Surveys</h1>', '<h1 class="page-header__title">Survey List</h1>')
    s = s.replace('<dd>Sidebar › Surveys</dd>', '<dd>Reputation Setup › Surveys (RPS-07) › Survey list</dd>')
    if s != o:
        wr(p, s)
    to_setup(p, 'RPS-17', 'Survey list')
for f in glob.glob(A(B18) + '*.html'):
    to_setup(os.path.relpath(f, ROOT).replace('\\', '/'), 'RPS-18', 'Survey builder')
for f in glob.glob(A(S19) + '*.html'):
    to_setup(os.path.relpath(f, ROOT).replace('\\', '/'), 'RPS-19', 'Sending rules')

# ---------------------------------------------------------------- 3. item 13: a new survey starts with no questions
p = B18 + 'index.html'
s = rd(p)
if 'sv-empty' not in s:
    s = s.replace('<main class="app__content"', '<main class="app__content"', 1)
    k = s.find('</header>', s.find('<main')) + len('</header>')
    note = ('\n<div class="fd-banner fd-banner--info sv-empty" role="status"><div class="fd-banner__t"><strong>No ready-made questions.</strong> '
            'Each hotel writes its own survey questions – add them here one by one or pick them from the hotel\'s question bank '
            '(<a class="fd-link" href="/reputation-manager-setup/rps-07-surveys/" data-leads-to="RPS-07">Survey defaults &amp; question bank</a>). '
            'The surveys listed in the Survey list are the questions this hotel has written so far.</div></div>')
    s = s[:k] + note + s[k:]
    wr(p, s)
    print('builder note added')

# ---------------------------------------------------------------- 4. RPS-07: links to the three moved screens
p = RS + 'rps-07-surveys/index.html'
s = rd(p)
if 'rps-17-survey-list/"' not in s:
    k = s.find('<a class="btn ph-ic" href="/' + B18 + '"')
    add = ('<a class="btn ph-ic" href="/' + L17 + '" data-leads-to="RPS-17"><svg class="icon" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#list"/></svg>Survey list</a>'
           '<a class="btn ph-ic" href="/' + S19 + '" data-leads-to="RPS-19"><svg class="icon" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#send"/></svg>Sending rules</a>')
    assert k > 0
    s = s[:k] + add + s[k:]
    wr(p, s)
    print('RPS-07 buttons')
p = RS + 'rps-01-reputation-setup-home/index.html'
s = rd(p)
s2 = s.replace('Post-stay 2026 and In-stay check are the defaults and active · 13 questions in the bank',
               'Survey list, builder and sending rules (RPS-17 · 18 · 19) · Post-stay 2026 and In-stay check active · 13 questions in the bank')
if s2 != s:
    wr(p, s2)

# ---------------------------------------------------------------- 5. RPM-08 = Survey Inbox
p = RM + 'rpm-08-surveys/index.html'
s = rd(p)
if 'data-code="RPM-08-inbox"' not in s:
    R11 = rd(RM + 'rpm-11-survey-results/responses.html')
    body = R11[R11.find('<tbody'):]
    rows = re.findall(r'<tr[^>]*>(.*?)</tr>', body[:body.find('</tbody>')], re.S)
    data = []
    for i, r in enumerate(rows):
        c = re.findall(r'<td[^>]*>(.*?)</td>', r, re.S)
        txt = lambda x: re.sub(r'<[^>]+>', '', x).strip()
        data.append(dict(i=i, when=txt(c[0]), guest=txt(c[1]), room=txt(c[2]), nps=txt(c[3]), score=c[4], comment=txt(c[5]), case=c[6]))
    REPLIED = {0: ('Neha Mathew', '22-10-2026 10:05'), 1: ('Neha Mathew', '22-10-2026 10:12'), 3: ('Arjun Pillai', '21-10-2026 14:40'),
               4: ('Neha Mathew', '21-10-2026 11:30'), 6: ('Neha Mathew', '20-10-2026 19:30'), 8: ('Arjun Pillai', '19-10-2026 18:00'),
               10: ('Neha Mathew', '19-10-2026 09:15')}
    tr = []
    for d in data:
        low = 'low' in d['score']
        if d['i'] in REPLIED:
            who, at = REPLIED[d['i']]
            st = '<span class="pill pill--ready">Replied</span><span class="fd-sub">%s · %s</span>' % (who, at)
            act = '<a class="btn btn--sm" href="#rpm-d13-%d" data-leads-to="RPM-D13">Open</a>' % d['i']
        else:
            st = '<span class="pill pill--%s">%s</span>' % ('cancelled' if low else 'tentative', 'Reply due' if low else 'To reply')
            act = ('<a class="btn btn--sm" href="#rpm-d13-%d" data-leads-to="RPM-D13">Open</a> '
                   '<a class="btn btn--sm btn--primary" href="#sv-reply-%d" data-leads-to="RPM-P46">Reply</a>') % (d['i'], d['i'])
        tr.append('<tr><td class="dt__td"><a class="fd-link" href="#rpm-d13-%d" data-leads-to="RPM-D13">%s</a></td><td class="dt__td"><strong>%s</strong></td>'
                  '<td class="dt__td">%s</td><td class="dt__td"><span class="num">%s</span></td><td class="dt__td">%s</td><td class="dt__td">%s</td>'
                  '<td class="dt__td">%s</td><td class="dt__td">%s</td><td class="dt__td">%s</td></tr>'
                  % (d['i'], d['when'], d['guest'], d['room'], d['nps'], d['score'], d['comment'], d['case'], st, act))
    n_rep = len(REPLIED); n_all = len(data)
    table = ('<div class="pgw"><div class="s-scroll"><table class="dt__table dt--hug" data-code="RPM-08-inbox" data-mc><caption class="sr-only">Survey inbox – answered surveys</caption>'
             '<thead><tr><th scope="col">Answered</th><th scope="col">Guest</th><th scope="col">Room</th><th scope="col">NPS</th><th scope="col">Overall</th>'
             '<th scope="col">Comment</th><th scope="col">Case</th><th scope="col">Reply</th><th scope="col"></th></tr></thead><tbody>'
             + ''.join(tr) + '</tbody></table></div>'
             '<div class="pager"><span class="pager__info">Showing 1–%d of 87 answered surveys · 50 rows per page</span></div></div>' % n_all)
    tiles = ('<div class="st-tiles" data-n="4" aria-label="Summary">'
             '<div class="st-tile"><span class="st-tile__l">Answered (30 days)</span><span class="st-tile__v">87</span></div>'
             '<div class="st-tile st-tile--bad"><span class="st-tile__l">Low score – reply due</span><span class="st-tile__v">3</span></div>'
             '<div class="st-tile st-tile--warn"><span class="st-tile__l">To reply</span><span class="st-tile__v">%d</span></div>'
             '<div class="st-tile st-tile--good"><span class="st-tile__l">Replied</span><span class="st-tile__v">%d</span></div></div>') % (n_all - n_rep - 3, n_rep)
    banner = ('<div class="fd-banner fd-banner--info " role="status"><div class="fd-banner__t"><strong>Every answered survey lands here.</strong> '
              'Open a response to read all the answers and reply to the guest; a low score also opens a case. Surveys are designed and '
              'sent from Reputation Setup (<a class="fd-link" href="/' + L17 + '" data-leads-to="RPS-17">Survey list</a>, '
              '<a class="fd-link" href="/' + B18 + '" data-leads-to="RPS-18">Survey builder</a>, '
              '<a class="fd-link" href="/' + S19 + '" data-leads-to="RPS-19">Sending rules</a>).</div></div>\n')
    m = s.find('<main'); h = s.find('</header>', m) + len('</header>')
    e = s.find('<div class="modal', h)
    s = s[:h] + '\n' + banner + tiles + '\n' + table + '\n' + s[e:]
    # header
    s = s.replace('<h1 class="page-header__title">Surveys</h1>', '<h1 class="page-header__title">Survey Inbox</h1>', 1)
    s = s.replace('<span aria-current="page">Surveys</span>', '<span aria-current="page">Survey Inbox</span>', 1)
    s = s.replace('placeholder="Search survey name" aria-label="Search survey name"', 'placeholder="Search guest, room or comment" aria-label="Search guest, room or comment"', 1)
    s = s.replace('<span class="hf-f__l">Type</span><select class="hf-f__c"><option>All</option><option>In-stay</option><option>Post-stay</option><option>Event</option><option>Restaurant</option></select>',
                  '<span class="hf-f__l">Survey</span><select class="hf-f__c"><option>All surveys</option><option>Post-stay 2026</option><option>In-stay check</option><option>Restaurant feedback</option></select>'
                  '</label><label class="hf-f"><span class="hf-f__l">Reply</span><select class="hf-f__c"><option>All</option><option>Reply due</option><option>To reply</option><option>Replied</option></select>', 1)
    # pop-ups: response drawers + reply forms
    mods = []
    for d in data:
        k = R11.find('id="rpm-d13-%d"' % d['i']); i = R11.rfind('<div', 0, k); a, b = span(R11, i, 'div')
        drw = R11[a:b]
        if d['i'] not in REPLIED:
            drw = drw.replace('<a class="btn btn--primary" href="#main">Close</a>', '<a class="btn btn--primary" href="#sv-reply-%d" data-leads-to="RPM-P46">Reply to guest</a>' % d['i'])
        else:
            who, at = REPLIED[d['i']]
            drw = drw.replace('</dl>', '<dt>Reply</dt><dd>Sent by %s on %s by email – “Thank you for your kind words, we hope to welcome you back soon.”</dd></dl>' % (who, at), 1)
        mods.append(drw)
        k = R11.find('id="rpm-p15-%d"' % d['i'])
        if k > 0:
            i = R11.rfind('<div', 0, k); a, b = span(R11, i, 'div'); mods.append(R11[a:b])
        if d['i'] not in REPLIED:
            first = d['guest'].split()[0]
            mods.append(
                '<div class="modal" id="sv-reply-%d" data-code="RPM-P46" role="dialog" aria-modal="true" aria-labelledby="sv-reply-%d-t"><a class="modal__backdrop" href="#main" aria-label="Close without saving" tabindex="-1"></a>'
                '<form class="modal__box" action="#sv-replied" method="get"><div class="modal__head"><div><h2 class="modal__title" id="sv-reply-%d-t">Reply to %s</h2>'
                '<p class="modal__desc">Survey answered %s · %s · NPS %s</p></div><a class="modal__close" href="#main" aria-label="Close"><svg class="icon" width="18" height="18" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#x"/></svg></a></div>'
                '<div class="modal__body"><p class="fd-muted">“%s”</p><div class="s-grid2">'
                '<div class="field"><label class="field__label" for="svr%d-ch">Send by <span class="field__req" title="Required">*</span></label><div class="field__wrap"><select class="field__input field__input--select" id="svr%d-ch" name="ch" required><option>Email</option><option>WhatsApp</option><option>SMS</option></select><svg class="icon field__chevron" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#chevron-down"/></svg></div><span class="field__hint">Channel order of the survey defaults (RPS-07)</span></div>'
                '<div class="field"><label class="field__label" for="svr%d-tp">Template</label><div class="field__wrap"><select class="field__input field__input--select" id="svr%d-tp" name="tp"><option>Survey – thank you</option><option>Survey – sorry, we are fixing it</option><option>No template</option></select><svg class="icon field__chevron" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#chevron-down"/></svg></div><span class="field__hint">Reply templates (RPS-04)</span></div>'
                '<div class="field" style="grid-column:1/-1"><label class="field__label" for="svr%d-tx">Message <span class="field__req" title="Required">*</span></label><textarea class="field__input" id="svr%d-tx" name="tx" rows="4" required maxlength="1000">Dear %s, thank you for taking the time to answer our survey. %s</textarea></div>'
                '</div><p class="fd-muted">Only the GM, Front Office Manager, Operations Manager or a department head can send a reply (RPS-03).</p></div>'
                '<div class="modal__foot"><a class="btn" href="#main">Cancel</a><button class="btn btn--primary" type="submit">Send reply</button></div></form></div>'
                % (d['i'], d['i'], d['i'], d['guest'], d['when'], d['room'], d['nps'], d['comment'], d['i'], d['i'], d['i'], d['i'], d['i'], d['i'], first,
                   'We are sorry about your experience and have asked the team to put it right.' if 'low' in d['score'] else 'We are glad you enjoyed your stay and hope to welcome you back.'))
    mods.append('<div class="modal modal--sm" id="sv-replied" role="status"><a class="modal__backdrop" href="#main" aria-label="Close" tabindex="-1"></a><div class="modal__box"><div class="modal__body"><p><strong>Reply sent.</strong></p><p class="fd-muted">The guest gets the message; the response shows as Replied.</p></div><div class="modal__foot"><a class="btn btn--primary" href="#main">Done</a></div></div></div>')
    mods.append('<div class="modal modal--sm" id="case-created" role="status"><a class="modal__backdrop" href="#main" aria-label="Close" tabindex="-1"></a><div class="modal__box"><div class="modal__body"><p><strong>Case created.</strong></p><p class="fd-muted">The department head is alerted (RPM-X06).</p></div><div class="modal__foot"><a class="btn btn--primary" href="#main">Done</a></div></div></div>')
    k = s.find('<div class="modal', s.find(table))
    s = s[:k] + '\n'.join(mods) + '\n' + s[k:]
    # help text
    s = re.sub(r'<dd>List of all guest surveys with type, status, sent count, answer rate and NPS\.</dd>',
               '<dd>Every survey a guest has answered – open it, read all the answers and reply to the guest.</dd>', s)
    s = re.sub(r'<dd>Open a survey to edit it, view its results, pause it or archive it\. New survey starts from the hotel template, a copy or blank\.</dd>',
               '<dd>Open a response, read the answers, reply by email, WhatsApp or SMS; low scores show “Reply due” and can open a case. Survey design is in Reputation Setup.</dd>', s)
    s = s.replace('<dd>RPM-P23 create, RPS-18 builder, RPM-11 results, RPM-P43 confirm</dd>', '<dd>RPM-D13 response, RPM-P46 reply, RPM-P15 case, guest profile</dd>')
    wr(p, s)
    print('RPM-08 Survey Inbox built', n_all, 'rows')

# sidebar label everywhere: Surveys -> Survey Inbox
for f in pages:
    s = open(f, encoding='utf8', errors='surrogateescape', newline='').read()
    o = s
    s = re.sub(r'(href="/reputation-manager/rpm-08-surveys/" data-nav="RPM-08"(?: aria-current="page")? title=")Surveys(">\s*<svg.*?</svg>\s*<span class="nav__label">)Surveys<',
               r'\1Survey Inbox\2Survey Inbox<', s, flags=re.S)
    if s != o:
        open(f, 'w', encoding='utf8', errors='surrogateescape', newline='').write(s)
print('done')

# stylesheet names of the moved pages + the menu registry label
for d, old, new in ((B18, 'rpm-09-survey-builder.css', 'rps-18-survey-builder.css'), (S19, 'rpm-10-survey-sending-rules.css', 'rps-19-survey-sending-rules.css')):
    for f in glob.glob(A(d) + '*.html'):
        p = os.path.relpath(f, ROOT).replace(os.sep, '/')
        s = rd(p)
        if old in s:
            wr(p, s.replace(old, new))
p = 'js/core/nav.js'
s = rd(p)
if '{ code: "RPM-08", label: "Surveys"' in s:
    wr(p, s.replace('{ code: "RPM-08", label: "Surveys"', '{ code: "RPM-08", label: "Survey Inbox"'))

# document titles
for p, a, b in ((RM + 'rpm-08-surveys/index.html', '<title>Surveys – Active · Aviv PMS</title>', '<title>Survey Inbox · Aviv PMS</title>'),
                (L17 + 'index.html', '<title>Surveys – Active', '<title>Survey List – Active'),
                (L17 + 'draft.html', '<title>Surveys – Draft', '<title>Survey List – Draft'),
                (L17 + 'archived.html', '<title>Surveys – Archived', '<title>Survey List – Archived')):
    s = rd(p)
    if a in s:
        wr(p, s.replace(a, b))
