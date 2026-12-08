"""Move the Reputation context bar / filter rows into the standard header (hctl search + Filter panel).
Run: python rpm_header.py  (from project root)  [--dry]"""
import re, glob, sys, os
sys.stdout.reconfigure(encoding='utf8')
DRY = '--dry' in sys.argv
ROOT = r'D:/PMS (OR) HMS/live screens'
os.chdir(ROOT)

SVG = '<svg class="icon" width="{n}" height="{n}" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#{i}"/></svg>'
def svg(i, n=16): return SVG.format(i=i, n=n)

BAR_RE = re.compile(r'<div class="rpm-bar no-print" data-code="RPM-global">.*?</a></div>\n?', re.S)
FILT_SEC_RE = re.compile(r'<section class="rps-filters rpm-filters" aria-label="Filters">(<form class="rps-filterrow"[^>]*>)(.*?)</form></section>\n?', re.S)
FILT_BARE_RE = re.compile(r'(<form class="rps-filterrow"[^>]*>)(.*?)</form>\n?', re.S)
QF_RE = re.compile(r'<form class="rpm-qf"[^>]*>(.*?)</form>\n?', re.S)
LABEL_RE = re.compile(r'<label class="hf-f">.*?</label>', re.S)

# search placeholder per folder; None = filter only, '-' = no search at all
SEARCH = {
    'rpm-01-reputation-dashboard': 'Search reviews, guests, bookings, cases',
    'rpm-06-insights': 'Search topics, departments, words',
    'rpm-07-competitors': 'Search competitor hotels',
    'rpm-09-survey-builder': 'Search surveys and questions',
    'rpm-10-survey-sending-rules': 'Search sending rules',
    'rpm-11-survey-results': 'Search surveys, questions, responses',
    'rpm-12-review-invitations': 'Search guest name or booking number',
    'rpm-15-reports': 'Search reports',
}
# detail pages that get no search
NO_SEARCH_FILES = ('rv-', 's-', 'in-stay-check.html')

def alert_btn(n):
    return ('<a class="btn btn--ph-ic ph-ic rpm-alert" href="#rpm-d01" data-leads-to="RPM-D01" '
            'aria-label="Notifications, %s unread">%sAlerts<b class="rpm-alert__n">%s</b></a>' % (n, svg('bell'), n))

def hctl(uid, placeholder, labels, extra_action='#applied'):
    out = '<div class="page-header__filters"><div class="hctl">'
    if placeholder:
        out += ('<div class="hsearch"><input class="hsearch__input" id="%s-q" type="search" name="q" placeholder="%s" '
                'aria-label="%s" autocomplete="off"><label class="hsearch__ic" for="%s-q" title="Search">%s'
                '<span class="sr-only">Search</span></label></div>' % (uid, placeholder, placeholder, uid, svg('search', 18)))
    if labels:
        out += ('<label class="hfilter__btn" for="%s-f" title="Show or hide the filters">%s<span>Filter</span>'
                '<i class="hfilter__dot" aria-hidden="true"></i>%s</label>'
                '<input class="hfilter__tg" type="checkbox" id="%s-f" aria-label="Show filters">'
                '<form class="hfilter" method="get" action="%s" role="search" aria-label="Filters">'
                '<span class="hfilter__hic" title="Filters">%s</span>'
                '<div class="hfilter__grid">%s</div>'
                '<div class="hfilter__acts"><button class="hfilter__clear" type="reset" title="Clear all filters">%s<span>Clear</span></button>'
                '<label class="hfilter__done" for="%s-f">%sDone</label></div></form>'
                % (uid, svg('filter'), svg('chevron-down', 14), uid, extra_action, svg('filter'), ''.join(labels),
                   svg('x', 14), uid, svg('check', 14)))
    out += '</div></div>'
    return out

changed = 0
for f in sorted(glob.glob('reputation-manager*/*/*.html')):
    s = open(f, encoding='utf8', newline='').read()
    f_ = f.replace('\\', '/')
    if 'rpm-bar no-print' not in s and 'rps-filterrow' not in s:
        continue
    folder = f_.split('/')[1]
    name = f_.split('/')[-1]
    o = s

    n = '6'
    m = re.search(r'aria-label="Notifications, (\d+) unread"', s)
    if m: n = m.group(1)
    had_bar = bool(BAR_RE.search(s))
    s = BAR_RE.sub('', s, count=1)

    labels, action = [], '#applied'
    m = FILT_SEC_RE.search(s)
    if m:
        labels += LABEL_RE.findall(m.group(2))
        a = re.search(r'action="([^"]*)"', m.group(1)); action = a.group(1) if a else action
        s = FILT_SEC_RE.sub('', s, count=1)
    else:
        m = FILT_BARE_RE.search(s)
        if m:
            labels += LABEL_RE.findall(m.group(2))
            a = re.search(r'action="([^"]*)"', m.group(1)); action = a.group(1) if a else action
            s = FILT_BARE_RE.sub('', s, count=1)
    qf_labels = []
    m = QF_RE.search(s)
    if m:
        qf_labels = LABEL_RE.findall(m.group(1))
        s = QF_RE.sub('', s, count=1)

    # header
    hm = re.search(r'(<div class="page-header__row">)(.*?)(</div></header>)', s, re.S)
    if not hm:
        print('NO HEADER', f); continue
    inner = hm.group(2)
    uid = 'rpmh'
    if 'class="hctl"' in inner:
        # existing standard search + filter: add the quick-filter fields to its grid
        if qf_labels or labels:
            add = ''.join(labels + qf_labels)
            if 'hfilter__grid">' in inner:
                inner = inner.replace('hfilter__grid">', 'hfilter__grid">', 1)
                gi = inner.find('hfilter__grid">') + len('hfilter__grid">')
                ge = inner.find('</div><div class="hfilter__acts">', gi)
                inner = inner[:ge] + add + inner[ge:]
            else:
                print('HCTL WITHOUT GRID', f)
    else:
        ph = SEARCH.get(folder)
        if ph and name.startswith(NO_SEARCH_FILES): ph = None
        lab = labels + qf_labels
        if ph or lab:
            block = hctl(uid, ph, lab, action)
            # after the code chip, before the actions
            if '<div class="page-header__actions">' in inner:
                inner = inner.replace('<div class="page-header__actions">', block + '<div class="page-header__actions">', 1)
            else:
                inner += block
    # alerts button (only where the bar used to be) + the drawer button label
    if had_bar and 'rpm-alert' not in inner:
        if '<div class="page-header__actions">' in inner:
            inner = inner.replace('<div class="page-header__actions">', '<div class="page-header__actions">' + alert_btn(n), 1)
        else:
            inner += '<div class="page-header__actions">' + alert_btn(n) + '</div>'
    inner = re.sub(r'(data-leads-to="RPM-D0\d"><svg[^>]*><use href="/assets/icons/sprite.svg#)filter("/></svg>)Filter</a>',
                   r'\1sliders\2More filters</a>', inner)
    s = s[:hm.start(2)] + inner + s[hm.end(2):]

    if s != o:
        changed += 1
        if not DRY:
            open(f, 'w', encoding='utf8', newline='').write(s)
print('changed', changed, 'dry' if DRY else '')
