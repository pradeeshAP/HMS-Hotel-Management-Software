"""Item 223: RS-27 Pick-up Performance – no '+' in front of figures; negative figures show '-' and are red
(on screen and therefore in the A4 preview / exports, which read the page). Idempotent."""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr
P = 'reservation/rs-27-pick-up-performance/index.html'
s = rd(P)
a = s.find('<main'); b = s.find('</main>')
m = s[a:b]
m = re.sub(r'>\+(?=[\d₹])', '>', m)                                      # no plus sign
m = re.sub(r'>−(?=[\d₹])', '>-', m)                                      # a plain minus
# negative figures that are not yet red
m = re.sub(r'(<td class="dt__td[^"]*"[^>]*>)-([\d₹][^<]*)(</td>)', r'\1<span class="pu-dn">-\2</span>\3', m)
s = s[:a] + m + s[b:]
wr(P, s)
print('plus left', len(re.findall(r'>\+[\d₹]', m)), 'minus red', m.count('class="pu-dn"'), 'unicode minus left', len(re.findall(r'>−[\d₹]', m)))
