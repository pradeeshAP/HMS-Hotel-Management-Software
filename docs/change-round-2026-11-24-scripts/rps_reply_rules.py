"""Reputation setup (client notes items 19, 20): replies need no approval, are signed with the sender's own name and
staff ID, AI replies are customisable and written in English only."""
import re
from cr import *

SEC_C = ('<section class="fd-sec" id="sec-c" data-code="RPS-03-C"><h2 class="fd-sec__t">C · Who sends replies</h2>'
         '<p class="fd-sec__d">No approval step: anyone with the “Reply to reviews” right (User &amp; Access, LG-05) sends a reply, and it goes out under their own name and staff ID.</p>'
         '<div class="s-grid2">'
         + radios('Replies are sent by', 'rps03-who', ['Anyone with the reply right', 'Only the users ticked below'], 'Anyone with the reply right',
                  'No GM approval is needed before a reply is posted.')
         + checks('Users who may reply', 'repliers', ['Neha Mathew (Guest Relations Manager)', 'Anita Menon (Front Office Manager)', 'Rahul Varma (Duty Manager)', 'Vikram Nair (GM)'],
                  ['Neha Mathew (Guest Relations Manager)', 'Anita Menon (Front Office Manager)', 'Rahul Varma (Duty Manager)', 'Vikram Nair (GM)'],
                  'Used only when “Only the users ticked below” is chosen.')
         + sw('rps03-sign', 'Sign every reply with the sender\'s name, designation and staff ID', True)
         + sw('rps03-gmcopy', 'Copy the GM on replies to bad reviews (for information, no approval)', True)
         + '</div><p class="rps-lc">' + ic('history') + 'Last changed by Vikram Nair on 24-11-2026 · <a class="fd-link" href="/reputation-manager-setup/rps-16-settings-audit/" data-leads-to="RPS-16">History</a></p></section>')


def rps03():
    f = 'reputation-manager-setup/rps-03-scores-and-reply-rules/index.html'
    s = rd(f)
    i = s.find('<section class="fd-sec" id="sec-c" data-code="RPS-03-C">')
    j = s.find('</section>', i) + len('</section>')
    assert i > 0
    s = s[:i] + SEC_C + s[j:]
    # signatures: English only (drop Hindi / Malayalam rows), sender signature
    s = re.sub(r'<tr[^>]*>(?:(?!</tr>).)*?>(?:Hindi|Malayalam)<(?:(?!</tr>).)*</tr>', '', s, flags=re.S)
    s = re.sub(r'(<select[^>]*name="language"[^>]*>).*?(</select>)', r'\1<option value="English" selected>English</option>\2', s, flags=re.S)
    s = s.replace('Name and designation printed under replies, per language.',
                  'Designation printed under the sender\'s name and staff ID. Replies are in English only.')
    s = s.replace('Which replies wait for an approver, and who approves.', '')
    s = s.replace('which replies need approval and how replies are signed', 'who sends replies and how replies are signed')
    s = s.replace('Review Inbox time left (RPM-02), approval queue (RPM-04), dashboard targets (RPM-01), alert rules (RPS-11)',
                  'Review Inbox time left (RPM-02), review replies (RPM-03), dashboard targets (RPM-01), alert rules (RPS-11)')
    s = s.replace('Changes to limits, time limits and approval rules need GM approval', 'Changes to limits and time limits need GM approval')
    s = s.replace('An approver gets a reminder when a reply has waited this long. Default 4.', '')
    wr(f, s)
    print('rps03 Hindi left', s[s.find('<main'):].count('Hindi'), 'approver', s[s.find('<main'):].count('pprover'))


def rps05():
    f = 'reputation-manager-setup/rps-05-ai-replies/index.html'
    s = rd(f)
    # languages: English only
    s = re.sub(r'<label class="check"><input class="check__input" type="checkbox" name="languages" value="(?:Hindi|Malayalam|Tamil)"[^>]*><span class="check__box"></span>(?:Hindi|Malayalam|Tamil)</label>', '', s)
    s = s.replace('The AI drafts in the language of the review when it is in this list, otherwise in English.',
                  'AI replies are written in English only, whatever the language of the review (client decision 19-11-2026).')
    s = s.replace('choose tone, languages and length', 'customise the tone, length, opening and closing lines (English only)')
    wr(f, s)
    print('rps05 Hindi left', s[s.find('<main'):].count('Hindi'))


def rps15():
    f = 'reputation-manager-setup/rps-15-mobile-and-notifications/index.html'
    s = rd(f)
    s = re.sub(r'<label class="check"><input class="check__input" type="checkbox" name="push" value="Approval waiting"[^>]*><span class="check__box"></span>Approval waiting</label>', '', s)
    s = re.sub(r'<div class="field field--toggle"><label class="sw" for="rps15-approve">.*?</label></div>', '', s, count=1, flags=re.S)
    wr(f, s)
    print('rps15 approve left', s[s.find('<main'):].count('pprov'))


def rps01():
    f = 'reputation-manager-setup/rps-01-reputation-setup-home/index.html'
    s = rd(f)
    s = s.replace('reply within 24 h (bad) / 72 h (other) · approver Vikram Nair', 'reply within 24 h (bad) / 72 h (other) · no approval, signed by the sender')
    s = s.replace('AI drafts On (to confirm) · tone Warm · English, Hindi, Malayalam · Post is always manual', 'AI drafts On (to confirm) · tone Warm · English only · customisable · Post is always manual')
    s = s.replace('Push alerts, quick reply and approve from mobile are set', 'Push alerts and quick reply from mobile are set')
    s = s.replace('No Hindi or Malayalam reply templates (the AI drafts in these languages)', 'Reply templates are in English (replies are English only)')
    s = s.replace('No Hindi or Malayalam templates – 6 language / type combinations missing (to confirm)', 'English reply templates for every review type')
    s = s.replace('replies to Agoda and MakeMyTrip reviews and the Hindi and Malayalam templates depend on them', 'replies to Agoda and MakeMyTrip reviews depend on them')
    s = s.replace('>Approver set<', '>Reply signature set<').replace('>View approvers<', '>View who can reply<')
    wr(f, s)


def rpm_m03():
    f = 'reputation-manager/rpm-m03-review-and-quick-reply/index.html'
    s = rd(f)
    s = s.replace('Send for approval (2 stars or less)', 'Send reply (signed with your name and staff ID)').replace('Sent for approval', 'Reply sent')
    wr(f, s)


if __name__ == '__main__':
    rps03(); rps05(); rps15(); rps01(); rpm_m03()
