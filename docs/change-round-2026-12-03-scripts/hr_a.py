"""Items 145, 146 (HR): issue offer / appointment letters from HR-04 with the formats of HRS-08; duty roster create -> publish by rights,
punching machine."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr
from ui import svg, field, modal, ensure_flow_done


def after_header(s, html):
    m = s.find('<main')
    k = s.find('</header>', m) + 9
    return s[:k] + '\n          ' + html + s[k:]


# ---- HR-04: create and issue a letter -----------------------------------------------------------------------------
P = 'hr-and-payroll/hr-04-joining-and-exit/index.html'
s = rd(P)
if 'id="hr-letter"' not in s:
    a = s.find('<div class="page-header__actions">') + len('<div class="page-header__actions">')
    s = s[:a] + '<a class="btn btn--primary" href="#hr-letter">%sCreate and issue letter</a>' % svg('file-text', 16) + s[a:]
    fl = (field('Letter', 'hl-t', 'letter', 'select', ['Offer letter – Engineering', 'Appointment letter – probation 6 months', 'Appointment letter – permanent'], fw='s', req=True,
                hint='The format (wording, placeholders, signatories) is kept in Documents, Templates & Numbering (HRS-08)') +
          field('Candidate / employee', 'hl-n', 'name', req=True, fw='s', ph='Name') + field('Designation', 'hl-d', 'designation', 'select', ['Electrician', 'Room attendant', 'Commis chef', 'Front office associate', 'Security guard'], fw='s') +
          field('Department', 'hl-p', 'department', 'select', ['Engineering', 'Housekeeping', 'Kitchen', 'Front office', 'F&amp;B service'], fw='s') +
          field('Joining date', 'hl-j', 'joining', 'date', fw='s', value='2026-11-02') + field('Monthly gross (₹)', 'hl-g', 'gross', 'number', fw='s', req=True) +
          field('Letter date', 'hl-l', 'date', 'date', fw='s', value='2026-10-22'))
    mod = modal('hr-letter', 'Create and issue a letter', 'The letter is created from the format in Setup, numbered by the letter series and opened for printing or e-mail.',
                '<div class="s-grid2">%s</div>' % fl,
                foot='<a class="btn" href="#main">Cancel</a><a class="btn" href="/hr-and-payroll/hr-o03-letters/" data-leads-to="HR-O03">Preview in Letters</a><a class="btn btn--primary" href="#flow-done">Issue letter</a>',
                size='modal--lg', code='HR-P04', close='#main')
    k = s.rfind('</main>')
    s = s[:k] + mod + s[k:]
    wr(P, ensure_flow_done(s))
print('HR-04 ok')

# ---- HR-05: roster rights + punching machine ---------------------------------------------------------------------
P = 'hr-and-payroll/hr-05-duty-roster/index.html'
s = rd(P)
if 'data-code="HR-05-rule"' not in s:
    ban = ('<div class="fd-banner fd-banner--info" data-code="HR-05-rule">%s<div class="fd-banner__t"><strong>Create, then publish</strong>'
           'The roster is first created as a draft by the department head, or by anyone who has the “Duty roster – create” right in User &amp; Access (LG-05); staff see it only after it is published. '
           'Attendance comes from the punching machine (biometric device, Integrations IN-02) and is checked against this roster in Attendance (HR-06).</div></div>' % svg('calendar', 20))
    s = after_header(s, ban)
    wr(P, s)
print('HR-05 ok')
