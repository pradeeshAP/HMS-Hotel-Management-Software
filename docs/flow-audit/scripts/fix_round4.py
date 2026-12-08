from kit import *
SOURCES=["Aviv mobile app","Aviv website","Booking.com","Agoda","Expedia","MakeMyTrip / Goibibo","EaseMyTrip","Trip.com","Walk-in","Phone","Email","WhatsApp","Travel agent","Company booking"]
VIP=["VIP-A · Owner / General Manager guest","VIP-B · Government dignitary","VIP-C · Repeat guest (5+ stays)","VIP-D · Travel media / influencer"]
log={}
def opt_add(page,must,adds):
    """add the master values a dropdown lacks; must = text that identifies the dropdown"""
    s=rd(page);n=0;out=[];pos=0
    for m in re.finditer(r'<select\b[^>]*>(.*?)</select>',s,re.S):
        body=m.group(1)
        if not re.search(must,body): continue
        have=' '.join(re.findall(r'>([^<]*)</option>',body)).lower()
        miss=[a for a in adds if a.split(' · ')[0].lower() not in have]
        if not miss: continue
        e=m.end()-len('</select>')
        out.append(s[pos:e]+''.join(f'<option>{a}</option>' for a in miss)); pos=e; n+=1
    if n: wr(page,''.join(out)+s[pos:])
    log[page.split('/')[1][:6]+':'+must[:14]]=n
opt_add('front-desk/fd-02-arrivals/index.html','All sources',SOURCES)
opt_add('front-desk/fd-22-front-desk-reports/index.html','>Booking\.com<.*>Phone<',SOURCES)
opt_add('reservation/rs-06-reservation-search-list/index.html','All sources and channel',['EaseMyTrip','Trip.com','WhatsApp','Company booking'])
opt_add('reservation/rs-27-pick-up-performance/index.html','Aviv website and mo',['EaseMyTrip','Trip.com','WhatsApp'])
opt_add('reservation/rs-26-expected-arrivals/index.html','Direct \(phone',['Booking.com','Agoda','Expedia','MakeMyTrip / Goibibo','EaseMyTrip','Trip.com','WhatsApp','Company booking'])
for p in('front-desk/fd-02-arrivals/index.html','reservation/rs-09-room-assignment/index.html'):
    opt_add(p,'All guest classes',['VIP-A','VIP-B','VIP-C','VIP-D','Repeat guest','Long stay'])
opt_add('housekeeping/hk-23-vip-and-special-preparations/index.html','All VIP',VIP)
opt_add('reservation/rs-19-company-travel-agent-account/index.html','>CORP.*>AGENT|>AGENT.*>CORP',['BAR-CP','BAR-EP','BAR-MAP','BAR-AP','GROUP'])
p='reservation/rs-01-reservation-dashboard/index.html'; s=rd(p)
if not re.search(r'\b92\b',re.sub(r'<aside.*?</aside>','',s,flags=re.S)):
    s2,n=re.subn(r'(<div class="fd-hello2__t">\s*<h1>.*?</h1>\s*<p>)',r'\1The Aviv Kochi · 92 rooms · ',s,count=1,flags=re.S); wr(p,s2); log['rs01']=n
print(log)
