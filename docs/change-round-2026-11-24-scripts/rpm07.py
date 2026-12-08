"""RPM-07 Competitor Analysis (client notes items 10-13): rename, no prices, consolidated review view.
Price history tab is archived; a new tab "All reviews" lists our and competitor reviews from every website."""
import re, os, shutil
from cr import *

D = 'reputation-manager/rpm-07-competitors/'
ARCH = os.path.join(ROOT, '..', 'live screens_ARCHIVE', 'removed-screens-2026-11-24')

REVIEWS = [  # hotel, website, date, rating text, stars(0-5), title, topic, sentiment
    ("Competitor 1", "Google", "22-10-2026", "5.0", 5, "Breakfast spread was the best in Kochi, staff knew our names by day two.", "Breakfast", "Good"),
    ("The Aviv Kochi", "Booking.com", "22-10-2026", "8.0/10", 4, "Lovely pool view room, check-in took a little long in the evening.", "Check-in", "Mixed"),
    ("Competitor 2", "Tripadvisor", "21-10-2026", "4.0", 4, "Fast Wi-Fi everywhere, good for a work trip. Rooms a bit dated.", "Wi-Fi", "Good"),
    ("Competitor 3", "Agoda", "21-10-2026", "6.4/10", 3, "Room was not cleaned on the second day, had to call twice.", "Cleanliness", "Bad"),
    ("The Aviv Kochi", "Google", "21-10-2026", "5.0", 5, "Travancore Restaurant dinner was excellent, the team was warm.", "Restaurant", "Good"),
    ("Competitor 1", "MakeMyTrip", "20-10-2026", "4.5/5", 4, "Quick check-in, the front office manager upgraded us.", "Check-in", "Good"),
    ("Competitor 4", "Booking.com", "20-10-2026", "7.0/10", 3, "Good location near the harbour, the AC was noisy.", "AC", "Mixed"),
    ("The Aviv Kochi", "Agoda", "20-10-2026", "7.2/10", 3, "Bathroom had a smell on arrival, fixed after we called.", "Bathroom", "Bad"),
    ("Competitor 2", "Expedia / Hotels.com", "19-10-2026", "8/10", 4, "Kind staff and a calm pool, breakfast could have more choice.", "Breakfast", "Mixed"),
    ("Competitor 3", "Google", "19-10-2026", "3.0", 3, "Lifts were slow at checkout time, otherwise fine.", "General", "Mixed"),
    ("The Aviv Kochi", "Tripadvisor", "18-10-2026", "4.0", 4, "Staff went out of their way to arrange our airport pick-up.", "Staff", "Good"),
    ("Competitor 4", "Goibibo", "18-10-2026", "3.8/5", 3, "Wi-Fi dropped often in the room, the lobby was better.", "Wi-Fi", "Bad"),
    ("Competitor 1", "Booking.com", "17-10-2026", "9.2/10", 5, "Spotless rooms and a great spa, will come back.", "Cleanliness", "Good"),
    ("The Aviv Kochi", "MakeMyTrip", "17-10-2026", "4.2/5", 4, "Comfortable beds and a quiet room facing the garden.", "Room", "Good"),
]
HOTELS = ["The Aviv Kochi", "Competitor 1", "Competitor 2", "Competitor 3", "Competitor 4"]
SITES = ["Google", "Booking.com", "Tripadvisor", "Agoda", "MakeMyTrip", "Expedia / Hotels.com", "Goibibo"]


def stars(n):
    return f'<span class="rpm-stars" role="img" aria-label="{n} of 5 stars">' + ic('star', 14) * 5 + '</span>'


def pill(sent):
    return {'Good': '<span class="pill pill--ready">Good</span>', 'Bad': '<span class="pill pill--dirty">Bad</span>',
            'Mixed': '<span class="pill pill--tentative">Mixed</span>'}[sent]


def reviews_table():
    rows = ''.join(
        f'<tr><td class="dt__td nw" data-label="Hotel"><strong>{h}</strong>{" <span class=\"pill pill--vip\">our hotel</span>" if h == "The Aviv Kochi" else ""}</td>'
        f'<td class="dt__td nw" data-label="Website">{w}</td><td class="dt__td nw num" data-label="Date">{d}</td>'
        f'<td class="dt__td nw" data-label="Rating">{stars(st)} <span class="num">{r}</span></td><td class="dt__td" data-label="Review">{t}</td>'
        f'<td class="dt__td nw" data-label="Topic">{tp}</td><td class="dt__td nw" data-label="Sentiment">{pill(se)}</td></tr>'
        for h, w, d, r, st, t, tp, se in REVIEWS)
    return ('<div class="pgw"><div class="s-scroll"><table class="dt__table dt--hug" data-code="RPM-07-5" data-mc><caption class="sr-only">All reviews of our hotel and competitors</caption>'
            '<thead><tr><th scope="col">Hotel</th><th scope="col">Website</th><th scope="col">Date</th><th scope="col">Rating</th><th scope="col">Review</th>'
            f'<th scope="col">Topic</th><th scope="col">Sentiment</th></tr></thead><tbody>{rows}</tbody></table></div></div>')


def summary_strip():
    # review count and average per hotel per website (no prices)
    head = ''.join(f'<th scope="col">{x}</th>' for x in ["Hotel"] + SITES + ["All websites"])
    data = {
        "The Aviv Kochi": ["4.1 · 22", "8.0 · 14", "3.9 · 9", "7.2 · 6", "4.2 · 5", "8.1 · 3", "4.0 · 1", "4.0 · 60"],
        "Competitor 1": ["4.6 · 48", "9.0 · 36", "4.4 · 25", "8.6 · 14", "4.5 · 12", "8.8 · 5", "4.4 · 2", "4.4 · 142"],
        "Competitor 2": ["4.1 · 31", "8.2 · 25", "4.0 · 18", "7.9 · 10", "4.0 · 7", "8.0 · 4", "3.9 · 1", "4.0 · 96"],
        "Competitor 3": ["3.9 · 26", "7.6 · 18", "3.8 · 12", "6.4 · 9", "3.9 · 6", "7.5 · 2", "3.8 · 1", "3.9 · 74"],
        "Competitor 4": ["3.8 · 20", "7.0 · 15", "3.7 · 9", "6.9 · 6", "3.8 · 5", "7.2 · 2", "3.8 · 1", "3.8 · 58"],
    }
    rows = ''.join('<tr><td class="dt__td nw" data-label="Hotel"><strong>' + h + '</strong></td>' +
                   ''.join(f'<td class="dt__td nw num" data-label="{SITES[i] if i < len(SITES) else "All websites"}">{v}</td>' for i, v in enumerate(data[h])) + '</tr>'
                   for h in HOTELS)
    return ('<section class="card rpm-card" data-code="RPM-07-6"><div class="fd-cardhead"><h2 class="s-card-title">Consolidated view · rating and number of reviews on every website</h2>'
            '<span class="fd-muted">Rating · reviews, last 90 days</span></div><div class="s-scroll"><table class="dt__table dt--hug" data-nosort data-mc>'
            f'<caption class="sr-only">Rating and reviews per website</caption><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div></section>')


def tabs(cur):
    t = [("index", "/reputation-manager/rpm-07-competitors/", "Ranking"),
         ("reviews", "/reputation-manager/rpm-07-competitors/reviews.html", "All reviews"),
         ("gaps", "/reputation-manager/rpm-07-competitors/gaps.html", "Topic gaps")]
    return ('<nav class="ltabs" aria-label="Views"><div class="ltabs__list">' +
            ''.join(f'<a href="{h}"{" aria-current=\"page\"" if k == cur else ""}>{l}</a>' for k, h, l in t) + '</div></nav>')


def rename(s):
    s = s.replace('<h1 class="page-header__title">Competitors</h1>', '<h1 class="page-header__title">Competitor Analysis</h1>')
    s = s.replace('<span aria-current="page">Competitors</span>', '<span aria-current="page">Competitor Analysis</span>')
    s = re.sub(r'<title>Competitors', '<title>Competitor Analysis', s)
    s = s.replace('placeholder="Search competitor hotels"', 'placeholder="Search hotels and reviews"')
    s = s.replace('Our score, rating and review count against nearby hotels, with rank and topic gaps.',
                  'Reviews and survey scores of our hotel against nearby hotels on every website: ranking, all reviews in one list and topic gaps. No prices – competitor rates are in Revenue Management (RV-08).')
    return s


def latest_card():
    items = ''.join(f'<li><span class="pill">{w}</span> <b>{h}</b> {stars(st)}<br><span class="fd-muted">{t}</span></li>' for h, w, d, r, st, t, tp, se in REVIEWS[:4])
    return ('<section class="card rpm-card" data-code="RPM-07-4"><div class="fd-cardhead"><h2 class="s-card-title">Latest competitor reviews</h2>'
            '<a class="fd-link" href="/reputation-manager/rpm-07-competitors/reviews.html">All reviews →</a></div>'
            f'<ul class="rpm-ul rpm-lrev">{items}</ul><p class="fd-muted">Collected from every website where the hotels are listed (RPS-02 sources, RPS-12 competitors).</p></section>')


def main():
    os.makedirs(ARCH, exist_ok=True)
    # ranking page
    f = D + 'index.html'
    s = rd(f)
    s = rename(s)
    s = re.sub(r'<nav class="ltabs".*?</nav>', tabs('index'), s, count=1, flags=re.S)
    s = re.sub(r'<span class="rpm-hc__price">.*?</span></span>', '', s)  # price block inside each hotel card
    s, n = re.subn(r'<section class="card rpm-card[^"]*" data-code="RPM-07-4">.*?</section>', latest_card(), s, count=1, flags=re.S)
    assert n == 1, 'price card'
    s = s.replace('<th scope="col">Price tonight</th>', '')
    s = re.sub(r'<td class="dt__td num" data-label="Price tonight" data-w2>.*?</td>', '', s)
    s = s.replace('--srt-cols:auto auto auto auto auto auto', '--srt-cols:auto auto auto auto auto')
    # drawers: price rows
    s = re.sub(r'<p class="fd-muted">Garden Deluxe or equal room, best available rate.*?</p>', '', s)
    if 'RPM-07-6' not in s:
        s = s.replace('<div class="rpm-sec-h"><h2 class="s-card-title">Ranking</h2>', summary_strip() + '<div class="rpm-sec-h"><h2 class="s-card-title">Ranking</h2>', 1)
    wr(f, s)
    print('index price left:', s.count('₹'), s.count('Price'))
    # gaps
    f = D + 'gaps.html'
    g = rename(rd(f))
    g = re.sub(r'<nav class="ltabs".*?</nav>', tabs('gaps'), g, count=1, flags=re.S)
    wr(f, g)
    # reviews page from gaps
    r = re.sub(r'<nav class="ltabs".*?</nav>.*?(<div class="rps-pager">)', lambda m: tabs('reviews') + reviews_table() + '\n' + m.group(1), g, count=1, flags=re.S)
    r = r.replace('Showing 1–5 of 5', f'Showing 1–{len(REVIEWS)} of {len(REVIEWS)}')
    r = r.replace('placeholder="Search hotels and reviews"', 'placeholder="Search reviews, hotels, topics"')
    wr(D + 'reviews.html', r)
    # archive price history
    ph = os.path.join(ROOT, D, 'price-history.html')
    if os.path.exists(ph):
        os.makedirs(os.path.join(ARCH, 'rpm-07-competitors'), exist_ok=True)
        shutil.move(ph, os.path.join(ARCH, 'rpm-07-competitors', 'price-history.html'))
    print('done')


if __name__ == '__main__':
    main()
