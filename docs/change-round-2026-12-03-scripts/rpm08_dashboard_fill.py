"""Item 8, fourth pass: reply performance under the topics, set average and gaps under the competitor rank. Idempotent."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'lib'))
from ed import rd, wr, span

P = 'reputation-manager/rpm-01-reputation-dashboard/index.html'
CSS = 'reputation-manager/rpm-01-reputation-dashboard/rpm-01-reputation-dashboard.css'
s = rd(P)
if 'rd-rp' not in s:
    k = s.find('Complained about'); e = s.find('</div></div></section>', k)
    rp = ('<div class="rd-rp"><h3 class="rd-h3">Replies · last 90 days</h3>'
          '<span class="rd-stack" role="img" aria-label="27 replied on time, 11 replied late, 21 not replied"><i class="a" style="--w:46%">27</i><i class="b" style="--w:18%">11</i><i class="c" style="--w:36%">21</i></span>'
          '<ul class="rd-rp__l"><li class="a">27 on time</li><li class="b">11 late</li><li class="c">21 not replied</li>'
          '<li><a class="fd-link" href="/reputation-manager/rpm-02-review-inbox/needs-reply.html" data-leads-to="RPM-02">Reply now →</a></li></ul></div>')
    s = s[:e + len('</div></div>')] + rp + s[e + len('</div></div>'):]
    k = s.find('class="rpm-rank__l"'); e = s.find('</ol>', k) + len('</ol>')
    add = ('<span class="rd-rk"><span><small>Set average</small><b class="num">79.6</b></span><span><small>Our lead over average</small><b class="num rd-d--ok">+0.7</b></span>'
           '<span><small>Best website for us</small><b>Google 90</b></span><span><small>Weakest</small><b>Expedia 62</b></span></span>')
    s = s[:e] + add + s[e:]
    wr(P, s)
c = rd(CSS)
if '/* fill v4 */' not in c:
    c += r'''
/* fill v4 */
.rd-rp{margin-top:auto;padding-top:14px;border-top:1px solid #EEF0F2;display:flex;flex-direction:column;gap:10px}
.rd-stack{display:flex;height:22px;border-radius:8px;overflow:hidden;gap:2px}
.rd-stack i{width:var(--w);display:grid;place-items:center;font:600 11px var(--font-ui);font-style:normal;color:#fff}
.rd-stack .a,.rd-rp__l .a::before{background:#2F855A}.rd-stack .b,.rd-rp__l .b::before{background:#B7791F}.rd-stack .c,.rd-rp__l .c::before{background:#C53030}
.rd-rp__l{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:6px 16px;font-size:12.5px}
.rd-rp__l li{display:flex;align-items:center;gap:6px}.rd-rp__l li[class]::before{content:"";width:10px;height:10px;border-radius:3px}
.rd-rp__l li:last-child{margin-left:auto}
.rd-rk{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:auto}
.rd-rk>span{display:flex;flex-direction:column;gap:2px;padding:8px 10px;border-radius:10px;background:#F6F7F9}
.rd-rk small{font-size:11.5px;color:var(--ink-3)}.rd-rk b{font-size:14px;color:var(--em-900)}
body[data-code="RPM-01"] .rd-rank{display:flex;flex-direction:column}
'''
    wr(CSS, c)
print('fill v4')
