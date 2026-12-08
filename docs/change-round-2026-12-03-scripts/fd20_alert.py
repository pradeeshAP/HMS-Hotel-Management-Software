"""Item 273: Form III – a red alert when the arrival report is not submitted 6 hours after check-in (the 24-hour deadline
stays); 'Mark submitted' records it as Submitted; departure reports have their own 'Mark departure submitted' within 24 h
after departure (already on departure-due.html, FD-P48).
FDS-07 gets the setting 'Red alert if not submitted after check-in (hours)' = 6. Mr Hans Mueller (FK10096, checked in
at 02:30 after a night flight) shows the alert on FD-20 with his own submit form. Idempotent."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr

ALERT = '<svg class="icon" width="14" height="14" viewBox="0 0 24 24" aria-hidden="true" focusable="false"><use href="/assets/icons/sprite.svg#alert"/></svg>'

S = 'front-desk-setup/fds-07-form-c-form-iii-settings/index.html'
s = rd(S)
NL = '\r\n' if '\r\n' in s else '\n'
if 'alert_h' not in s:
    s = s.replace('''                <div class="field" data-fw="x">
                  <label class="field__label" for="f197">Reminder every (hours)</label>'''.replace('\n', NL), '''                <div class="field" data-fw="x">
                  <label class="field__label" for="f197a">Red alert if not submitted after check-in (hours)</label>
                  <input class="field__input num" id="f197a" type="number" value="6" name="alert_h" min="1" max="24">
                  <span class="field__hint">Shown in red on Form III (FD-20) and Front Desk Home</span>
                </div>
                <div class="field" data-fw="x">
                  <label class="field__label" for="f197">Reminder every (hours)</label>'''.replace('\n', NL), 1)
    assert 'alert_h' in s
    wr(S, s)
    print('FDS-07 alert hours added')

P = 'front-desk/fd-20-form-c-form-iii-register/index.html'
s = rd(P)
if 'FD-P32-FK10096' not in s:
    a = s.index('data-code="FD-20-1-table"')
    b = s.index('</table>', a)
    rows = re.findall(r'<tr\b[^>]*>.*?</tr>', s[a:b], re.S)
    r = [x for x in rows if 'FK10096' in x][0]
    n = r.replace('<tr class="', '<tr class="r-bad ', 1) if '<tr class="' in r else r.replace('<tr', '<tr class="r-bad"', 1)
    n = re.sub(r'(<td class="dt__td nw" data-label="Due by"[^>]*>).*?</td>',
               lambda m: m.group(1) + '23 Oct 02:30<span class="fd-sub"><span class="pill pill--cancelled">' + ALERT + 'Not submitted 7 h 12 min after check-in</span></span></td>', n, count=1, flags=re.S)
    n = re.sub(r'(<td class="dt__td" data-label="Status"[^>]*>).*?</td>',
               lambda m: m.group(1) + '<span class="pill pill--cancelled">' + ALERT + 'Alert – over 6 h</span><span class="fd-sub">checked in 22 Oct 02:30</span></td>', n, count=1, flags=re.S)
    n = re.sub(r'<span class="fd-muted">Opens after check-in</span>',
               '<a class="btn btn--primary" href="#FD-P32-FK10096" title="Mark the arrival report as submitted">Mark submitted</a>', n, count=1, flags=re.S)
    assert 'FD-P32-FK10096' in n, n[-800:]
    s = s.replace(r, n, 1)
    # its own submit form, cloned from Mr Oliver Hughes's
    i = s.index('<div class="modal modal--lg" id="FD-P32"')
    d = 0
    for q in re.finditer(r'<div\b|</div>', s[i:]):   # the end of the whole modal, not its first inner div
        d += 1 if q.group(0) != '</div>' else -1
        if d == 0:
            j = i + q.end()
            break
    m = s[i:j]
    m = m.replace('id="FD-P32"', 'id="FD-P32-FK10096"', 1).replace('data-code="FD-P32"', 'data-code="FD-P32"', 1)
    m = m.replace('FD-P32-t', 'FD-P32-FK10096-t').replace('Mr Oliver Hughes (British) · FK10200', 'Mr Hans Mueller (German, OCI) · FK10096')
    m = m.replace('Form III arrival submitted – Mr Oliver Hughes', 'Form III arrival submitted – Mr Hans Mueller')
    m = m.replace('submitted.html#arr-FK10200', 'submitted.html', 1).replace('FRRO-26-81400', 'FRRO-26-81466')
    m = re.sub(r'\b(id|for|name)="(f\d+|on__\d+[^"]*)"', lambda q: '%s="%s-b"' % (q.group(1), q.group(2)), m)
    s = s[:j] + m + s[j:]
    # tile: overdue or over the alert time
    s = s.replace('<span class="st-tile__l">Arrival reports overdue</span>\n              <span class="st-tile__v">\n                <b class="st-tile__n">1</b>',
                  '<span class="st-tile__l">Overdue or past 6 h</span>\n              <span class="st-tile__v">\n                <b class="st-tile__n">2</b>', 1)
    s = s.replace('title="Shown on Home and in the night audit"', 'title="Red 6 h after check-in (FDS-07), overdue after 24 h – shown on Home and in the night audit"', 1)
    wr(P, s)
    print('FD-20 alert row + form')
