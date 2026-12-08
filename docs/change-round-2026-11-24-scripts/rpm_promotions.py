"""Client notes item 7: reviews and survey results are used for promotions.
* RPM-02 gets a tab "For promotions" (promotions.html) listing the reviews and survey comments picked for promotion,
  with where each may be used (website, social media, brochure, email) and the guest's consent.
* Every review page (RPM-03) gets a "Use in promotions" action + pop-up; survey responses (RPM-11) the same."""
import re, glob, os
from cr import *

D = 'reputation-manager/rpm-02-review-inbox/'
PICKS = [  # source, ref, guest, rating, text, use, consent, by
    ('Google', 'RV-0011', 'Ananya Iyer', '5 / 5', 'Staff went out of their way to arrange our airport pick-up and a birthday cake.', 'Website, Social media', 'Public review', 'Neha Mathew · 21-10'),
    ('Booking.com', 'RV-0002', 'Luc Moreau', '10 / 10', 'Loved the pool view room and the breakfast at Travancore Restaurant.', 'Website, Email campaign', 'Public review', 'Neha Mathew · 21-10'),
    ('Survey', 'SR-0418', 'Priya Kabir', 'NPS 10', 'Wonderful stay, the staff were very kind.', 'Brochure, Social media', 'Guest agreed in the survey', 'Anita Menon · 22-10'),
    ('Tripadvisor', 'RV-0019', 'Rohan Shetty', '5 / 5', 'Best Ayurvedic massage we have had in Kerala, calm and spotless.', 'Website', 'Public review', 'Neha Mathew · 20-10'),
    ('Survey', 'SR-0409', 'Meera Pillai', 'NPS 9', 'Quick check-in and a lovely welcome drink.', 'Social media', 'Guest agreed in the survey', 'Neha Mathew · 19-10'),
    ('Google', 'RV-0027', 'Daniel Brooks', '5 / 5', 'Quiet garden room, great for a work trip, fast Wi-Fi.', 'Email campaign', 'Public review', 'Rahul Varma · 18-10'),
]


def table():
    rows = ''.join(
        f'<tr><td class="dt__td nw" data-label="From"><span class="pill">{a}</span></td><td class="dt__td nw" data-label="Ref."><b>{b}</b></td><td class="dt__td nw" data-label="Guest">{c}</td>'
        f'<td class="dt__td nw" data-label="Score"><span class="pill pill--ready">{d}</span></td><td class="dt__td" data-label="Text">{e}</td><td class="dt__td" data-label="Use in">{u}</td>'
        f'<td class="dt__td" data-label="Consent">{cs}</td><td class="dt__td nw" data-label="Picked by">{by}</td>'
        f'<td class="dt__td nw" data-label="Actions"><a class="btn btn--xs" href="#rpm-promo" data-leads-to="RPM-PROMO">Edit</a> <a class="btn btn--xs" href="#flow-done">Remove</a></td></tr>'
        for a, b, c, d, e, u, cs, by in PICKS)
    return ('<div class="pgw"><div class="s-scroll"><table class="dt__table dt--hug" data-code="RPM-02-P" data-mc><caption class="sr-only">Reviews and survey comments for promotions</caption>'
            '<thead><tr><th scope="col">From</th><th scope="col">Ref.</th><th scope="col">Guest</th><th scope="col">Score</th><th scope="col">Text</th><th scope="col">Use in</th>'
            f'<th scope="col">Consent</th><th scope="col">Picked by</th><th scope="col"><span class="sr-only">Actions</span></th></tr></thead><tbody>{rows}</tbody></table></div></div>')


def promo_modal(pid='rpm-promo', text='', ref=''):
    body = ('<div class="s-grid2">'
            + (f'<div class="field field--wide"><span class="field__label">Text</span><div class="rps-static">{text}</div></div>' if text else '')
            + checks('Use in', 'promo-use', ['Hotel website', 'Social media', 'Email campaign', 'Brochure / print', 'OTA listing description'], ['Hotel website', 'Social media'])
            + inp(f'{pid}-quote', 'Quote to show', '', ph='Short quote, e.g. “Staff went out of their way”', wide=True)
            + sel(f'{pid}-name', 'Show the guest as', ['First name and city', 'Initials only', 'Anonymous ("A guest from Bengaluru")'], 'First name and city')
            + sel(f'{pid}-consent', 'Consent', ['Public review – may be quoted', 'Guest agreed in the survey', 'Ask the guest first (send consent request)'],
                  'Public review – may be quoted', 'Survey comments are used only with the guest\'s consent (RPS-14)')
            + inp(f'{pid}-until', 'Use until', '2027-10-31', 'date', fw='s')
            + '</div>')
    foot = btn('Cancel', '#main') + btn('Add to promotions', '#promo-added', True, 'sparkles')
    return modal(pid, 'Use in promotions' + (f' – {ref}' if ref else ''), 'Picked items appear under Review Inbox → For promotions.', body, foot, code='RPM-PROMO')


def tab_link(cur=False):
    return f'<a href="/reputation-manager/rpm-02-review-inbox/promotions.html"{" aria-current=\"page\"" if cur else ""}>For promotions<span class="ltabs__n">{len(PICKS)}</span></a>'


def add_tab(s, cur=False):
    if 'promotions.html"' in s[:s.find('</nav>', s.find('<nav class="ltabs"'))]:
        return s
    return s.replace('<a href="/reputation-manager/rpm-02-review-inbox/closed.html"', tab_link(cur) + '<a href="/reputation-manager/rpm-02-review-inbox/closed.html"', 1) \
        if '<a href="/reputation-manager/rpm-02-review-inbox/closed.html"' in s else s


def build_tab():
    s = rd(D + 'closed.html')
    a = s.find('<nav class="ltabs"'); b = s.find('</nav>', a) + 6; c = s.find('<div class="rps-pager">', b)
    nav = s[a:b].replace(' aria-current="page"', '')
    nav = nav.replace('<a href="/reputation-manager/rpm-02-review-inbox/closed.html">', tab_link(True) + '<a href="/reputation-manager/rpm-02-review-inbox/closed.html">', 1)
    s = s[:a] + nav + '\n' + table() + '\n' + s[c:]
    s = re.sub(r'<title>([^<–]*)– Closed', r'<title>\1– For promotions', s)
    s = re.sub(r'Showing 1–\d+ of \d+', f'Showing 1–{len(PICKS)} of {len(PICKS)}', s, count=1)
    if 'id="rpm-promo"' not in s:
        s = insert_before(s, '<details class="helpbox"', promo_modal() + toast('promo-added', 'Added to promotions', 'Shown under Review Inbox → For promotions.'))
    if 'id="flow-done"' not in s:
        s = insert_before(s, '</main>', modal('flow-done', 'Done', '', '<p class="field__hint">The action is recorded with your name and the time.</p>', btn('OK', '#main', True), 'sm'))
    wr(D + 'promotions.html', s)


def review_pages():
    n = 0
    for fp in glob.glob(os.path.join(ROOT, 'reputation-manager/rpm-03-review-details/rv-*.html')):
        rel = os.path.relpath(fp, ROOT).replace(os.sep, '/')
        s = rd(rel)
        if 'id="rpm-promo"' in s:
            continue
        ref = re.search(r'rv-(\d+)', rel).group(1)
        s = s.replace('<div class="rpm-rp__o">', '<div class="rpm-rp__o"><a class="btn btn--sm" href="#rpm-promo" data-leads-to="RPM-PROMO">' + ic('sparkles', 16) + 'Use in promotions</a>', 1)
        s = insert_before(s, '<details class="helpbox"', promo_modal(ref='RV-' + ref) + toast('promo-added', 'Added to promotions', 'Shown under Review Inbox → For promotions.'))
        wr(rel, s); n += 1
    print('review pages', n)


def survey_pages():
    for rel in ['reputation-manager/rpm-11-survey-results/responses.html', 'reputation-manager/rpm-11-survey-results/index.html']:
        s = rd(rel)
        if 'id="rpm-promo"' in s:
            continue
        hdr = re.search(r'<div class="page-header__actions">', s)
        if hdr:
            s = s.replace('<div class="page-header__actions">', '<div class="page-header__actions"><a class="btn" href="#rpm-promo" data-leads-to="RPM-PROMO">' + ic('sparkles') + 'Use in promotions</a>', 1)
        s = insert_before(s, '<details class="helpbox"', promo_modal() + toast('promo-added', 'Added to promotions', 'Shown under Review Inbox → For promotions.'))
        wr(rel, s)
        print(rel, 'header btn' if hdr else 'NO HEADER')


if __name__ == '__main__':
    build_tab()
    for f in ['index.html', 'needs-reply.html', 'my-reviews.html', 'replied.html', 'closed.html']:
        wr(D + f, add_tab(rd(D + f)))
    review_pages()
    survey_pages()
