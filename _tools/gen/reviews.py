import json,html,re,sys
R=json.load(open(sys.argv[1]))  # list of {name,stars,comment,date,reply}
MAPS='https://maps.google.com/maps?cid=11547643536061337499'
NEW='https://search.google.com/local/writereview?placeid=ChIJib_eIc4TyhQRm4_FL514QaA'
ARW='''<svg width="12" height="12" viewBox="0 0 12 12"><path d="M1 6h10M6.5 1.5 11 6l-4.5 4.5" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>'''
TR=['Ocak','Şubat','Mart','Nisan','Mayıs','Haziran','Temmuz','Ağustos','Eylül','Ekim','Kasım','Aralık']
def short(n):
    p=n.split();return (p[0].capitalize()+' '+p[-1][0].upper()+'.') if len(p)>1 else n.capitalize()
def orig(c):
    m=re.search(r'\(Original\)\s*(.*)$',c,re.S);return (m.group(1) if m else c).strip()
cards=''
for r in R:
    y,mo,d=r['date'][:10].split('-')
    st='★'*r['stars']+'☆'*(5-r['stars'])
    cards+=f'<figure class="gr"><div class="gr-s" aria-label="{r["stars"]} yıldız">{st}</div><blockquote>{html.escape(orig(r["comment"]))}</blockquote><figcaption><i>{html.escape(short(r["name"])[0])}</i><span><b>{html.escape(short(r["name"]))}</b><small>Google yorumu · {int(d)} {TR[int(mo)-1]} {y}</small></span></figcaption></figure>'
avg=sum(r['stars'] for r in R)/len(R) if R else 0
sec=f'''<!--REVIEWS--><section class="grs" id="yorumlar"><div class="grs-h"><div class="lbl">Google yorumları</div><h2>Müşterilerimiz <em>ne diyor?</em></h2><div class="grs-sc"><b>{avg:.1f}</b><span>★★★★★</span><small>Google'da {len(R)} yorum</small></div></div><div class="grs-g">{cards}</div><div class="grs-a"><a class="btn" href="{MAPS}" target="_blank" rel="noopener">Tüm yorumlar Google'da<span class="ar">{ARW}{ARW}</span></a><a class="btn ln" href="{NEW}" target="_blank" rel="noopener">Bizimle çalıştın mı? Yorum yaz<span class="ar">{ARW}{ARW}</span></a></div></section><!--/REVIEWS-->'''.replace('.0</b>',',0</b>')
f=sys.argv[2];s=open(f).read()
if '<!--REVIEWS-->' in s: s=re.sub(r'<!--REVIEWS-->.*?<!--/REVIEWS-->',lambda m:sec,s,flags=re.S)
else:
    i=s.find('<section class="reel" id="showreel">');s=s[:i]+sec+'\n'+s[i:]
open(f,'w').write(s);print(len(R),'reviews')
