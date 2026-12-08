"""Item 72 – requests and complaints go to Housekeeping and F&B too.
MT-P01 New work order (MT-02): "Send to" – Engineering work order, or a guest request / complaint for Housekeeping or F&B
(departments and time limits of Guest Request & Complaint Types, FDS-17; it lands in Requests & Complaints, FD-11).
MT-02: card "Passed to Housekeeping and F&B" with the items handed over.
Idempotent."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr

SVG = '<svg class="icon" width="16" height="16" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#%s"/></svg>'
P = 'engineering-and-maintenance/mt-02-work-queue/index.html'
s = rd(P)
if 'name="send_to"' not in s:
    anchor = '<span class="field__hint">Generated – running number, as on the housekeeping and laundry screens</span></div>'
    k = s.find(anchor, s.find('id="mt-p01"'))
    assert k > 0
    k += len(anchor)
    fs = ('<fieldset class="field fd-fieldset field--wide"><legend class="field__label">Send to <span class="field__req" title="Required">*</span></legend><div class="row fd-multi">'
          '<label class="check check--radio"><input class="check__input" type="radio" name="send_to" value="Engineering" checked required><span class="check__box"></span>Engineering – work order</label>'
          '<label class="check check--radio"><input class="check__input" type="radio" name="send_to" value="Housekeeping" required><span class="check__box"></span>Housekeeping – guest request / complaint</label>'
          '<label class="check check--radio"><input class="check__input" type="radio" name="send_to" value="F&amp;B" required><span class="check__box"></span>F&amp;B – guest request / complaint</label></div>'
          '<span class="field__hint">Not an engineering job (towels, cleaning, food, in-room dining)? Send it to Housekeeping or F&amp;B – it goes to their queue in Requests &amp; Complaints (FD-11) with the time limit and escalation of <a class="fd-link" href="/front-desk-setup/fds-17-guest-request-complaint-types/" data-leads-to="FDS-17">Guest Request &amp; Complaint Types (FDS-17)</a>.</span></fieldset>')
    s = s[:k] + fs + s[k:]
    rows = [('RQ-0422-01', '08:50', 'Room 211', 'Extra pillow', 'Request', 'Housekeeping', '<span class="la-late">' + SVG % 'clock' + 'Overdue 37 min</span>', '#FD-11-1'),
            ('RQ-0422-02', '09:30', 'Room 303', 'Extra towels', 'Request', 'Housekeeping', '<span class="fd-muted">In progress · 3 min left</span>', '#RQ-0422-02'),
            ('RQ-0422-06', '08:30', 'Room 507', 'Baby cot', 'Request', 'Housekeeping', '<span class="pill pill--ready">' + SVG % 'check' + 'Done</span>', '#RQ-0422-06'),
            ('CP-0422-04', '09:05', 'Room 214', 'Breakfast served cold (in-room dining)', 'Complaint · Food', 'F&amp;B', '<span class="fd-muted">With the F&amp;B manager</span>', '')]
    body = ''.join('<tr><td class="dt__td nw" data-label="Ref." data-w2 data-t><strong>%s</strong><span class="fd-sub">%s</span></td><td class="dt__td nw" data-label="Location" data-w2>%s</td>'
                   '<td class="dt__td" data-label="What">%s<span class="fd-sub">%s</span></td><td class="dt__td nw" data-label="Department" data-w2>%s</td><td class="dt__td nw" data-label="Status" data-s>%s</td>'
                   '<td class="dt__td" data-label="Open" data-w2><a class="btn btn--xs" href="/front-desk/fd-11-requests-complaints/%s" data-leads-to="FD-11">Open</a></td></tr>'
                   % (r[0], r[1], r[2], r[3], r[4], r[5], r[6], r[7]) for r in rows)
    card = ('<section class="lf-card" id="mt-handed"><h3 class="lf-card__t">' + SVG % 'arrow-left-right' + 'Passed to Housekeeping and F&amp;B</h3>'
            '<p class="field__hint">Requests and complaints that are not engineering jobs go to the department of their type (FDS-17). Use <b>New work order → Send to</b>; they are tracked in Requests &amp; Complaints (FD-11).</p>'
            '<div class="s-scroll"><table class="dt__table" data-code="MT-02-handed" data-mc><caption class="sr-only">Passed to Housekeeping and F&amp;B</caption><thead><tr><th scope="col">Ref.</th><th scope="col">Location</th><th scope="col">What</th><th scope="col">Department</th><th scope="col">Status</th><th scope="col">Open</th></tr></thead><tbody>'
            + body + '</tbody></table></div></section>\n            ')
    k = s.find('<div class="modal modal--full" id="mt-p01"')
    s = s[:k] + card + s[k:]
    s = s.replace('<h2 class="modal__title" id="mt-p01-t">New work order ', '<h2 class="modal__title" id="mt-p01-t">New work order / request ', 1)
    wr(P, s); print('MT-02 send to + handed-over card')
