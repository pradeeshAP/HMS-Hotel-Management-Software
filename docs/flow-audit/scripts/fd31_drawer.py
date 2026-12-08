"""FD-31 Loyalty Desk: member card as an off-canvas drawer (2026-12-08).
Rebuilds every .variant inside .variants from its own data; idempotent (skips if already built)."""
import re, sys, html

P = sys.argv[1]
s = open(P, encoding='utf-8').read()
if 'class="variants lm-drawer"' in s:
    print('already built'); sys.exit()

i = s.find('<div class="variants">')
j = s.find('<section class="stabs__panel" id="FD-31-2"')
blk = s[i:j]
end = blk.rfind('</section>')            # closes the FD-31-1 panel
blk_v, tail = blk[:end], blk[end:]

spans = re.search(r'<div class="variants">(.*?)<div class="variant', blk_v, re.S).group(1)
vs = re.findall(r'<div class="variant v-(\w+)[^"]*">(.*?)</section>\s*</div>', blk_v, re.S)


def ic(n, sz=16):
    return (f'<svg class="icon" width="{sz}" height="{sz}" viewBox="0 0 24 24" aria-hidden="true" '
            f'focusable="false"><use href="/assets/icons/sprite.svg#{n}"/></svg>')


def txt(x):
    return ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', x)).split())


out = []
for key, v in vs:
    dd = [d.strip() for d in re.findall(r'<dd>(.*?)</dd>', v, re.S)]
    name = txt(dd[0]); tier = txt(dd[1]); memno = txt(dd[2]); prog = txt(dd[3])
    contact = txt(dd[4]); benefits = txt(dd[5]); stay = dd[6]; sn = txt(dd[7])
    phone, _, email = contact.partition(' · ')
    m = re.match(r'(\d+)\s+stays?\s*·\s*(\d+)\s+nights?', sn)
    stays, nights = (m.group(1), m.group(2)) if m else ('–', '–')
    acts = re.search(r'<div class="fd-qa">(.*?)</div>', v, re.S).group(1).strip()
    acts = re.sub(r'\s+', ' ', acts).replace('class="btn"', 'class="btn lmd__btn"', 1)
    acts = re.sub(r'class="btn"', 'class="btn btn--primary lmd__btn"', acts, count=1) if 'btn--primary' not in acts else acts
    # the stay link, room, state and pill as they are, tidied
    stay = re.sub(r'\s+', ' ', stay)
    initials = ''.join(w[0] for w in name.split()[1:3]).upper()
    chips = ''.join(f'<li>{ic("check", 12)}{html.escape(b.strip())}</li>'
                    for b in re.split(r',\s*', benefits) if b.strip())
    t = tier.lower()
    num = memno.replace('-', ' ')
    out.append(f'''<div class="variant v-{key}">
                    <aside class="lmd lmd--{t}" role="dialog" aria-modal="true" aria-labelledby="lmd-{key}-t" data-code="FD-31-card-{key}">
                      <header class="lmd__head">
                        <span class="lmd__eyebrow">{ic("id-card", 14)}Member card</span>
                        <a class="lmd__x" href="#" aria-label="Close the member card">{ic("x", 18)}</a>
                      </header>
                      <div class="lmd__card" aria-hidden="true">
                        <span class="lmd__prog">{html.escape(prog)}</span>
                        <span class="lmd__tier">{html.escape(tier)}</span>
                        <span class="lmd__chip"></span>
                        <span class="lmd__num">{html.escape(num)}</span>
                        <span class="lmd__holder">{html.escape(name)}</span>
                      </div>
                      <div class="lmd__who">
                        <span class="lmd__av">{html.escape(initials)}</span>
                        <div><h2 class="lmd__name" id="lmd-{key}-t">{html.escape(name)}</h2><span class="lmd__sub">{html.escape(tier)} · {html.escape(memno)}</span></div>
                      </div>
                      <div class="lmd__body">
                        <div class="lmd__stats">
                          <div><b>{stays}</b><span>Stays</span></div>
                          <div><b>{nights}</b><span>Nights</span></div>
                          <div><b class="lmd__tierv">{html.escape(tier)}</b><span>Tier</span></div>
                        </div>
                        <section class="lmd__sec"><h3>{ic("bed", 14)}Current stay</h3><p class="lmd__stay">{stay}</p></section>
                        <section class="lmd__sec"><h3>{ic("user", 14)}Contact</h3>
                          <ul class="lmd__contact"><li>{ic("phone", 14)}<span>{html.escape(phone)}</span></li><li>{ic("mail", 14)}<span>{html.escape(email)}</span></li></ul></section>
                        <section class="lmd__sec"><h3>{ic("star", 14)}Benefits</h3><ul class="lmd__perks">{chips}</ul></section>
                      </div>
                      <footer class="lmd__foot">{acts}</footer>
                    </aside>
                  </div>''')

new = ('<div class="variants lm-drawer">' + spans
       + '<a class="lm-drawer__scrim" href="#" aria-label="Close the member card" tabindex="-1"></a>\n                  '
       + '\n                  '.join(out) + '\n                </div>\n              ')
s = s[:i] + new + tail + s[j:]
open(P, 'w', encoding='utf-8').write(s)
print('built', len(out))
