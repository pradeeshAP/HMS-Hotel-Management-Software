"""Client notes item 5: Reputation alerts move to the dashboard (RPM-01). The Alerts button is taken off the other
Reputation pages; RPM-01 shows the alert list as a card. Alert rules stay in Reputation Setup (RPS-11, reached from RPS-01)."""
import re, glob, os
from cr import *

BTN = re.compile(r'<a class="btn btn--ph-ic ph-ic rpm-alert" href="#rpm-d01"[^>]*>.*?</a>', re.S)


def dashboard():
    f = 'reputation-manager/rpm-01-reputation-dashboard/index.html'
    s = rd(f)
    if 'data-code="RPM-01-AL"' in s:
        return
    i = s.find('id="rpm-d01"'); j = s.find('<ul class="rpm-als">', i); k = s.find('</ul>', j) + 5
    lst = s[j:k]
    card = ('<section class="card rpm-card rpm-alcard" data-code="RPM-01-AL" aria-labelledby="t-al"><div class="fd-cardhead"><h2 class="s-card-title" id="t-al">Alerts</h2>'
            '<span class="rpm-alcard__a"><a class="fd-link" href="#rpm-p38" data-leads-to="RPM-P38">My alert preferences</a> · '
            '<a class="fd-link" href="/reputation-manager-setup/rps-11-alerts/" data-leads-to="RPS-11">Alert rules (setup) →</a></span></div>'
            + lst + '</section>')
    s = once(s, '<section class="card rpm-card rpm-att" data-code="RPM-01-3"', card + '<section class="card rpm-card rpm-att" data-code="RPM-01-3"', 'att card')
    # header button scrolls to the card instead of opening the drawer
    s = BTN.sub(lambda m: m.group(0).replace('href="#rpm-d01"', 'href="#t-al"'), s)
    wr(f, s)
    print('dashboard card added')


def others():
    n = 0
    for fp in glob.glob(os.path.join(ROOT, 'reputation-manager', '**', '*.html'), recursive=True):
        rel = os.path.relpath(fp, ROOT).replace(os.sep, '/')
        if 'rpm-01-reputation-dashboard' in rel:
            continue
        s = rd(rel)
        t = BTN.sub('', s)
        if t != s:
            wr(rel, t); n += 1
    print('alert buttons removed on', n, 'pages')


if __name__ == '__main__':
    dashboard(); others()
