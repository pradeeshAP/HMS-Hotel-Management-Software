"""RPS-05: customisable AI replies (item 19) - section C with opening / closing lines, hotel facts, instructions, style per rating."""
from cr import *
f = 'reputation-manager-setup/rps-05-ai-replies/index.html'
s = rd(f)
if 'id="sec-c-ai"' not in s:
    sec = ('<section class="fd-sec" id="sec-c-ai" data-code="RPS-05-C"><h2 class="fd-sec__t">C · Customise the replies</h2>'
           '<p class="fd-sec__d">How the AI writes for this hotel. Replies are always in English; staff can still edit every draft before sending.</p><div class="s-grid2">'
           + inp('rps05-open', 'Opening line', 'Dear {guest_first_name}, thank you for taking the time to share your stay at The Aviv Kochi.', wide=True)
           + inp('rps05-close', 'Closing line', 'We look forward to welcoming you back to Kochi.', wide=True)
           + area('rps05-facts', 'Hotel facts the AI may mention', 'Pool and garden view rooms · Travancore Restaurant · Ayurvedic Centre · 10 minutes from Ernakulam railway station', 2, 'Only facts typed here are used.')
           + area('rps05-instr', 'Extra instructions', 'Thank the guest by name. For a complaint, say what was fixed and invite them to contact Guest Relations directly. Never mention prices.', 3)
           + sel('rps05-good', 'Style for good reviews (4–5)', ['Warm and short', 'Warm and detailed', 'Formal'], 'Warm and short', fw='m')
           + sel('rps05-bad', 'Style for bad reviews (1–2)', ['Apologise, explain the fix, invite contact', 'Formal apology', 'Short apology'], 'Apologise, explain the fix, invite contact', fw='m')
           + sel('rps05-lang', 'Reply language', ['English'], 'English', 'English only (client decision 19-11-2026)', fw='s')
           + '</div></section>')
    s = once(s, '<section class="fd-sec" id="sec-b"', sec + '<section class="fd-sec" id="sec-b"', 'sec-b')
    wr(f, s)
print('ok')
