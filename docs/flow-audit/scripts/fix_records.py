"""Bookings and guests listed on FD-02, FD-14, RS-09 with no record on RS-07 / RS-18: add their records."""
from kit import *
import os
srcs=["front-desk/fd-02-arrivals/index.html","front-desk/fd-14-departures/index.html","reservation/rs-09-room-assignment/index.html"]
rows={};gp={}
for p in srcs:
    s=rd(p)
    for m in re.finditer(r'<tr\b[^>]*>(?:(?!</tr>).)*?data-label="Booking no\."(?:(?!</tr>).)*</tr>',s,re.S):
        r=m.group(0); b=re.search(r'FK\d{5}',r)
        if not b: continue
        d={}
        for lab,val in re.findall(r'data-label="([^"]+)"[^>]*>(.*?)</td>',r,re.S):
            d[lab]=re.sub(r'\s+',' ',re.sub(r'<svg.*?</svg>|<input[^>]*>|<[^>]+>',' ',val,flags=re.S)).strip()
        g=re.search(r'#(GP-\d+)',r)
        if g: d['_gp']=g.group(1); gp.setdefault(g.group(1),d)
        rows.setdefault(b.group(0),d)
F7="reservation/rs-07-reservation-details/index.html"; C7="reservation/rs-07-reservation-details/rs-07-reservation-details.css"
s=rd(F7); css=rd(C7)
have=set(re.findall(r'class="va" id="(FK\d+)"',s))
want=set()
for p in srcs+["reservation/rs-25-room-allocation/index.html","reservation/rs-26-expected-arrivals/index.html"]:
    want|=set(re.findall(r'rs-07-reservation-details/#(FK\d{5})"',rd(p)))
miss=sorted(want-have)
sp="";vr="";cs="";n=0
for b in miss:
    d=rows.get(b)
    if not d: print('no row',b); continue
    kv="".join(f"<dt>{k}</dt><dd>{v}</dd>" for k,v in d.items() if v and not k.startswith('_') and k not in('Booking no.',''))
    gl=f'<a class="btn" href="/reservation/rs-18-guest-profile/#{d["_gp"]}" data-leads-to="RS-18">Guest profile</a>' if d.get('_gp') else ''
    sp+=f'<span class="va" id="{b}"></span>'
    vr+=f'<div class="variant v-{b}" data-flow="rs07-rec"><div class="bk-bar"><span class="field__hint">Actions</span><a class="btn btn--primary" href="/reservation/rs-08-modify-reservation/" data-leads-to="RS-08">Modify</a><a class="btn" href="/reservation/rs-09-room-assignment/" data-leads-to="RS-09">Assign room</a><a class="btn" href="/reservation/rs-10-payments-and-deposits/" data-leads-to="RS-10">Payments</a>{gl}</div><section class="card"><h2 class="s-card-title">Booking {b}</h2><dl class="s-kv">{kv}</dl></section></div>'
    cs+=f'#{b}:target ~ .v-{b} {{\n  display: block;\n}}\n'
    n+=1
if n:
    i=s.find('<div class="variant ')
    s=s[:i]+sp+vr+s[i:]
    wr(F7,s); wr(C7,css+"\n"+cs)
F18="reservation/rs-18-guest-profile/index.html"; C18="reservation/rs-18-guest-profile/rs-18-guest-profile.css"
s=rd(F18); css=rd(C18)
have=set(re.findall(r'class="va" id="(GP-\d+)"',s))
want=set()
for p in srcs+["reservation/rs-25-room-allocation/index.html","reservation/rs-26-expected-arrivals/index.html"]:
    want|=set(re.findall(r'rs-18-guest-profile/#(GP-\d+)"',rd(p)))
sp=vr=cs="";m2=0
for g in sorted(want-have):
    d=gp.get(g)
    if not d: print('no row',g); continue
    kv=f"<dt>Name</dt><dd>{d.get('Guest name','')}</dd><dt>Guest class</dt><dd>{d.get('Guest class','Regular')}</dd><dt>Language</dt><dd>English</dd><dt>Latest booking</dt><dd>{d.get('Arrival','')} → {d.get('Departure','')} · {d.get('Room type','')}</dd>"
    sp+=f'<span class="va" id="{g}"></span>'
    vr+=f'<div class="variant v-{g}" data-flow="rs18-rec"><section class="card"><h2 class="s-card-title">{d.get("Guest name","")} · {g}</h2><dl class="s-kv">{kv}</dl></section></div>'
    cs+=f'#{g}:target ~ .v-{g} {{\n  display: block;\n}}\n'
    m2+=1
if m2:
    i=s.find('<div class="variant ')
    s=s[:i]+sp+vr+s[i:]; wr(F18,s); wr(C18,css+"\n"+cs)
# RS-09: a row whose own panel does not exist opens the booking record instead
s=rd("reservation/rs-09-room-assignment/index.html")
ids=set(re.findall(r'id="(FK\d{5})"',s))
s2,n3=re.subn(r'href="#(FK\d{5})"',lambda m:m.group(0) if m.group(1) in ids else f'href="/reservation/rs-07-reservation-details/#{m.group(1)}"',s)
wr("reservation/rs-09-room-assignment/index.html",s2)
print('bookings',n,'guests',m2,'rs09',n3)
