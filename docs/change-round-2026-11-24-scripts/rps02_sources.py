"""RPS-02 Review Sources (client notes items 6, 15, 17): every website where guests can post a review can be connected;
a table of the review links that invitations send for each booking platform."""
import re
from cr import *

MORE = ['Trip.com', 'EaseMyTrip', 'Yatra', 'Cleartrip', 'Hostelworld', 'Facebook', 'Justdial', 'Holidify', 'Other website (manual import)']
LINKS = [('Google', 'https://g.page/r/aviv-kochi/review', 'Direct, walk-in, phone, website, corporate'),
         ('Tripadvisor', 'https://www.tripadvisor.in/UserReview-d1230495', 'Direct, walk-in, phone, website, corporate'),
         ('Agoda', 'https://www.agoda.com/review/aviv-kochi', 'Agoda'),
         ('MakeMyTrip', 'https://www.makemytrip.com/hotels/review/aviv-kochi', 'MakeMyTrip'),
         ('Goibibo', 'https://www.goibibo.com/hotels/review/aviv-kochi', 'Goibibo'),
         ('Booking.com', 'https://www.booking.com/reviews/aviv-kochi', 'Booking.com (Booking.com also sends its own request)'),
         ('Expedia / Hotels.com', 'https://www.expedia.co.in/review/aviv-kochi', 'Expedia, Hotels.com'),
         ('Trip.com', 'https://www.trip.com/hotels/review/aviv-kochi', 'Trip.com'),
         ('EaseMyTrip', 'https://www.easemytrip.com/hotels/review/aviv-kochi', 'EaseMyTrip')]


def links_section():
    rows = ''.join(f'<tr><td class="dt__td nw" data-label="Website"><b>{w}</b></td><td class="dt__td" data-label="Review link"><input class="field__input" value="{u}" aria-label="Review link for {w}"></td>'
                   f'<td class="dt__td" data-label="Sent to guests who booked through">{b}</td></tr>' for w, u, b in LINKS)
    return ('<section class="card" id="rps02-links" data-code="RPS-02-L"><div class="fd-cardhead"><h2 class="s-card-title">Review links sent in invitations</h2>'
            '<a class="fd-link" href="/reputation-manager/rpm-12-review-invitations/" data-leads-to="RPM-12">Review Invitations →</a></div>'
            '<p class="field__hint">A guest is sent the review link of the platform they booked on (booking source of the reservation). Guests who booked direct get Google and Tripadvisor.</p>'
            '<div class="s-scroll"><table class="dt__table dt--hug" data-nosort data-mc><caption class="sr-only">Review links</caption>'
            '<thead><tr><th scope="col">Website</th><th scope="col">Review link</th><th scope="col">Sent to guests who booked through</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div><div class="modal__foot">' + btn('Save links', '#flow-done', True, 'check') + '</div></section>')


if __name__ == '__main__':
    f = 'reputation-manager-setup/rps-02-review-sources/index.html'
    s = rd(f)
    s = re.sub(r'(<select[^>]*id="p01-website"[^>]*>.*?)(</select>)', lambda m: m.group(1) + ''.join(f'<option value="{x}">{x}</option>' for x in MORE if x not in m.group(1)) + m.group(2), s, count=1, flags=re.S)
    s = s.replace('<span class="field__hint">Choose the website you want to connect.</span>',
                  '<span class="field__hint">Every website where guests can post a review can be connected. Websites without an API are imported from a file (Download import template).</span>')
    if 'id="rps02-links"' not in s:
        s = insert_before(s, '<details class="helpbox"', links_section())
    if 'id="flow-done"' not in s:
        s = insert_before(s, '</main>', modal('flow-done', 'Done', '', '<p class="field__hint">The action is recorded with your name and the time.</p>', btn('OK', '#main', True), 'sm'))
    wr(f, s)
    print('ok', s.count('Trip.com'))
