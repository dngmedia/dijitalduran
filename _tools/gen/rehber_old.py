import json, html, re
ROOT='/home/claude/site2/'
DATE='2026-12-16'; DATE_TR='16 Aralık 2026'
ARW='<svg width="12" height="12" viewBox="0 0 12 12"><path d="M1 6h10M6.5 1.5 11 6l-4.5 4.5" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>'
WA='<svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a10 10 0 00-8.6 15.1L2 22l5-1.3A10 10 0 1012 2zm5.3 14.2c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .3-3.4-.7-2.9-1.2-4.7-4.2-4.9-4.4-.1-.2-1.2-1.6-1.2-3s.7-2.2 1-2.5c.3-.3.6-.3.8-.3h.6c.2 0 .4 0 .6.5l.9 2.1c.1.2.1.4 0 .6l-.4.6-.4.5c-.1.1-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.2 1 2.1 1.3 2.4 1.5.3.1.5.1.6-.1l.9-1.1c.2-.3.4-.2.7-.1l2 1c.3.1.5.2.5.3.1.2.1.7-.1 1.2z"/></svg>'
A=[
dict(slug='web-sitesi-mi-instagram-mi',cat='Web sitesi',read='5 dk',
 title='Instagram\'ım var, web sitesine gerçekten ihtiyacım var mı?',
 desc='Instagram hesabı olan küçük işletmeler için web sitesinin ne zaman gerekli olduğunu, ne işe yaradığını ve sitede mutlaka bulunması gerekenleri anlatan rehber.',
 lead='Çoğu işletme sahibi aynı soruyu soruyor: "Zaten Instagram\'ım var, müşteriler oradan yazıyor. Siteye ne gerek var?" Kısa cevap: Instagram vitrinin, web sitesi ise dükkânın kendisi. İkisi farklı işler görüyor.',
 body='''
<h2 id="fark">Instagram ile web sitesi arasındaki fark</h2>
<p>Instagram, seni zaten takip eden ya da keşfette denk gelen insanlara ulaşır. Web sitesi ise seni <b>arayan</b> insanlara ulaşır. "Nilüfer'de kuaför", "Bursa'da diş kliniği" gibi aramalar Google'da yapılıyor ve Google bu aramalarda Instagram profillerinden çok web sitelerini ve işletme profillerini gösteriyor.</p>
<p>Bir de kontrol meselesi var. Instagram hesabın kapanabilir, erişimin kısıtlanabilir, algoritma değişebilir. Web sitesi ve alan adı ise tamamen senin.</p>
<h2 id="ne-zaman">Hangi durumda web sitesi şart?</h2>
<ul>
<li><b>Müşterin seni Google\'da arıyorsa.</b> Klinik, avukat, inşaat, eğitim gibi araştırılarak seçilen hizmetlerde site neredeyse zorunlu.</li>
<li><b>Fiyat, menü, hizmet listesi gibi bilgiler sık soruluyorsa.</b> Aynı soruları DM\'de tekrar tekrar cevaplamak yerine tek bir sayfada toplarsın.</li>
<li><b>Online satış ya da randevu almak istiyorsan.</b> Ödeme, sepet ve randevu takvimi Instagram\'da düzgün çalışmıyor.</li>
<li><b>Reklam veriyorsan.</b> Google reklamları bir web sayfasına yönlendirilir; sitesi olmayan işletme bu kanalı tam kullanamaz.</li>
<li><b>Kurumsal görünmek istiyorsan.</b> Teklif verdiğin firmalar, okullar ya da büyük müşteriler önce web sitene bakar.</li>
</ul>
<div class="note"><b>Kısaca</b>Kapına gelen müşteriler çoğunlukla yürüyerek geçenlerse ve hep aynı kişilerse, önce Google İşletme profilini düzeltmek yeterli olabilir. Ama yeni müşteri arıyorsan site gerekiyor.</div>
<h2 id="icerik">İyi bir sitede mutlaka olması gerekenler</h2>
<ol>
<li><b>İlk ekranda ne yaptığın.</b> Ziyaretçi 3 saniyede anlamalı: kimsin, ne yapıyorsun, nerede hizmet veriyorsun.</li>
<li><b>Tek tıkla ulaşma.</b> WhatsApp, telefon ve yol tarifi butonları her sayfada görünmeli.</li>
<li><b>Gerçek fotoğraflar.</b> Hazır stok görseller yerine dükkânın, ekibin ve işlerin.</li>
<li><b>Hizmetler ve mümkünse fiyat aralığı.</b> Belirsizlik müşteriyi kaçırır.</li>
<li><b>Yorumlar.</b> Google yorumlarından birkaçını göstermek güven verir.</li>
<li><b>Mobil uyum ve hız.</b> Ziyaretçilerin çoğu telefondan geliyor; yavaş açılan siteyi kapatıp geçiyorlar.</li>
</ol>
<h2 id="hata">En sık yapılan hatalar</h2>
<p>Siteyi bir kez yaptırıp unutmak en yaygın hata. Eski kampanyalar, kapanmış şubeler, yanlış telefon numarası müşteriye "burası artık çalışmıyor" mesajı verir. İkinci hata, siteyi Instagram\'dan kopuk düşünmek: bio\'ya site linkini koymak, sitede de Instagram akışına yönlendirmek iki kanalı birbirine bağlar.</p>
<p>Üçüncü hata da sadece "güzel görünen" bir site yapmak. Site güzel olabilir ama amacı müşteriyi aramaya, mesaja ya da randevuya götürmek. Her bölüm bu hedefe hizmet etmeli.</p>
'''),
dict(slug='google-isletme-profili-rehberi',cat='Yerel SEO',read='6 dk',
 title='Google Haritalar\'da öne çıkmak için 8 adım',
 desc='Google İşletme Profili nasıl kurulur ve güçlendirilir? Kategori, fotoğraf, yorum yönetimi ve paylaşımlarla haritalarda daha görünür olmak için 8 pratik adım.',
 lead='Yakındaki müşteri "yanımdaki kuaför" ya da "Nilüfer kafe" diye arattığında karşısına önce harita sonuçları çıkıyor. Bu listede üst sıralarda olmak için reklam vermek şart değil; Google İşletme Profilini doğru kurmak ve düzenli kullanmak çok şey değiştiriyor.',
 body='''
<h2 id="kurulum">1. Profili sahiplen ve doğrula</h2>
<p>business.google.com adresinden işletmeni ara. Daha önce biri eklemişse sahipliğini talep et, yoksa yeni profil oluştur. Google doğrulama için video, telefon ya da posta yöntemlerinden birini isteyebilir. Doğrulanmamış profil düzenlenemez ve güven vermez.</p>
<h2 id="kategori">2. Doğru kategoriyi seç</h2>
<p>Birincil kategori, Google\'ın seni hangi aramalarda göstereceğini en çok etkileyen ayardır. Ne iş yaptığını en net anlatan kategoriyi birincil seç, diğer hizmetlerini ek kategori olarak ekle. Örneğin bir kuaför için "Kuaför salonu" birincil, "Güzellik salonu" ek kategori olabilir.</p>
<h2 id="bilgi">3. Bilgileri eksiksiz ve tutarlı doldur</h2>
<ul>
<li>İşletme adı tabeladaki adla aynı olmalı; içine anahtar kelime doldurmak Google kurallarına aykırı.</li>
<li>Adres, telefon ve çalışma saatleri sitende ve Instagram\'ında yazanla birebir aynı olmalı.</li>
<li>Bayram ve tatil günleri için özel saatleri önceden gir.</li>
<li>Hizmetler bölümüne yaptığın işleri tek tek ekle, kısa açıklama yaz.</li>
</ul>
<h2 id="foto">4. Gerçek fotoğraflar yükle</h2>
<p>Dış cephe (müşterinin seni bulabilmesi için), iç mekân, ekip ve yaptığın işlerin fotoğraflarını ekle. Logo ve kapak fotoğrafını unutma. Fotoğrafları tek seferde değil, zaman içinde düzenli eklemek profilin aktif göründüğünü gösterir.</p>
<h2 id="yorum">5. Yorum iste, her yoruma cevap ver</h2>
<p>Memnun kalan müşteriye ödeme sonrası kısa bir mesajla yorum bağlantını gönder. Profilindeki "Yorum iste" bölümünden bu bağlantıyı alabilirsin. Gelen her yoruma, olumlu ya da olumsuz, kısa ve kibar bir cevap yaz.</p>
<div class="note"><b>Dikkat</b>Yorum karşılığında indirim ya da hediye vermek ve sahte yorum yazdırmak Google kurallarına aykırıdır; profilin kısıtlanabilir. Gerçek müşteriden gerçek yorum, her zaman en sağlam yol.</div>
<h2 id="paylasim">6. Düzenli gönderi paylaş</h2>
<p>Profil içinden kampanya, yeni hizmet ya da etkinlik paylaşabilirsin. Gönderilere "Ara" ya da "Daha fazla bilgi" gibi butonlar ekleyerek müşteriyi doğrudan aksiyona yönlendir. Haftada bir gönderi, profilin canlı durması için iyi bir başlangıç.</p>
<h2 id="soru">7. Soru-cevap ve mesajları takip et</h2>
<p>Müşteriler profilinde soru sorabiliyor. Cevapsız kalan soru hem fırsat kaybı hem de kötü bir izlenim. Sık sorulan soruları kendin ekleyip cevaplaman da mümkün.</p>
<h2 id="site">8. Profili web sitene bağla</h2>
<p>Profildeki web sitesi alanına kendi siteni ekle. Sitende de aynı adres, telefon ve bir Google Haritalar bağlantısı bulunsun. Bilgilerin her yerde tutarlı olması, Google\'ın işletmene güvenmesine yardımcı olur.</p>
'''),
dict(slug='meta-mi-google-reklam-mi',cat='Reklam',read='5 dk',
 title='Meta reklamı mı, Google reklamı mı? Hangi işletmeye hangisi?',
 desc='Instagram ve Facebook (Meta) reklamları ile Google reklamları arasındaki fark ne? Hangi işletme hangisiyle başlamalı, bütçe nasıl düşünülmeli? Sade bir karşılaştırma.',
 lead='İkisi de reklam ama çalışma mantıkları tamamen farklı. Google\'da sen, seni arayan kişinin karşısına çıkıyorsun. Instagram ve Facebook\'ta ise henüz seni aramayan ama ilgilenebilecek kişinin karşısına çıkıyorsun.',
 body='''
<h2 id="google">Google reklamları: talep zaten var</h2>
<p>Biri "acil çilingir", "Bursa diş implantı" ya da "kombi servisi" diye arattığında ihtiyacı o an vardır. Google reklamları bu kişiyi yakalar. Bu yüzden aciliyeti olan ve araştırılarak alınan hizmetlerde Google genelde daha hızlı sonuç verir.</p>
<ul>
<li><b>Uygun olduğu işler:</b> servis ve tamir, sağlık, hukuk, eğitim, emlak, B2B hizmetler.</li>
<li><b>Gereken:</b> İyi bir açılış sayfası ya da web sitesi, doğru anahtar kelimeler ve dönüşüm takibi.</li>
</ul>
<h2 id="meta">Meta reklamları: talep oluşturuyorsun</h2>
<p>Instagram ve Facebook reklamları kişileri konuma, yaşa ve ilgi alanlarına göre hedefler. Kişi o an seni aramıyor ama gördüğü bir video ya da görsel ilgisini çekiyor. Görsel olarak güçlü işlerde ve dürtüsel kararlarda çok iyi çalışır.</p>
<ul>
<li><b>Uygun olduğu işler:</b> kuaför ve güzellik, kafe ve restoran, giyim, spor salonu, etkinlik, e-ticaret.</li>
<li><b>Gereken:</b> Dikkat çeken video ya da görseller ve gelen mesajlara hızlı cevap.</li>
</ul>
<div class="note"><b>Önemli</b>Meta reklamlarında "Gönderiyi öne çıkar" butonu en kolay yol ama genelde en verimsizi. Hedefi belli kampanyalar (mesaj, form, satış) Reklam Yöneticisi üzerinden kurulduğunda çok daha kontrollü sonuç alınır.</div>
<h2 id="hangisi">Hangisiyle başlamalıyım?</h2>
<ol>
<li><b>Müşterin seni arıyor mu?</b> Evet ise Google ile başla.</li>
<li><b>İşin görsel olarak etkileyici mi?</b> Evet ise Meta ile başla.</li>
<li><b>Web siten yok mu?</b> Meta\'nın mesaj (WhatsApp/DM) reklamları siteye ihtiyaç duymadan başlamanı sağlar.</li>
<li><b>Bütçen sınırlı mı?</b> İkisini birden küçük bütçeyle açmak yerine birini doğru kurup sonuç alınca diğerine geç.</li>
</ol>
<h2 id="butce">Bütçe ve ölçüm</h2>
<p>Reklam bütçesi doğrudan senin kartından Meta\'ya ya da Google\'a ödenir. Önemli olan harcanan tutardan çok, her bir mesajın, aramanın ya da satışın sana kaça geldiği. Bu yüzden reklama başlamadan önce neyi ölçeceğine karar ver: WhatsApp mesajı mı, telefon araması mı, form mu, satış mı?</p>
<p>İlk haftalar öğrenme dönemi gibidir; reklamı her gün değiştirmek yerine birkaç gün veri birikmesini bekleyip sonra çalışanı büyütmek, çalışmayanı kapatmak en sağlıklı yöntem.</p>
'''),
]
def nav(pre):
    return f'''<div class="pt" id="pt"><span><b>Rehber</b></span></div>
<div class="cur" id="cur"><div class="dot"></div></div>
<div class="cur-l" id="curL">Oku</div>
<nav class="nav">
  <a href="{pre}index.html" class="logo" data-label="Dijital Duran"><i></i>Dijital Duran</a>
  <ul><li><a class="roll" href="{pre}index.html#isler" data-label="İşler"><span>İşler</span><span>İşler</span></a></li><li><a class="roll" href="{pre}rehber/index.html" data-label="Rehber"><span>Rehber</span><span>Rehber</span></a></li><li><a class="roll" href="{pre}karne.html" data-label="Dijital karne"><span>Karne testi</span><span>Karne testi</span></a></li></ul>
  <a href="{pre}index.html#iletisim" class="cta" data-mag=".25" data-label="İletişim">Proje başlat</a>
</nav>'''
def foot(pre):
    return f'''<div class="dark">
<footer>
  <div class="ft">
    <div><h4>Dijital Duran</h4><span style="color:var(--dim)">Bursa'daki işletmeler için web, reklam, sosyal medya, video ve yazılım.</span></div>
    <div><h4>İletişim</h4><a class="ul" href="tel:+905072065717">0507 206 57 17</a><a class="ul" href="https://wa.me/905072065717" target="_blank" rel="noopener">WhatsApp</a><a class="ul" href="https://www.instagram.com/dijitalduran" target="_blank" rel="noopener">Instagram</a></div>
    <div><h4>Adres</h4><a class="ul" href="https://maps.google.com/maps?cid=11547643536061337499" target="_blank" rel="noopener">23 Nisan Mah. 265. Sk. No: 11B<br>Nilüfer / Bursa</a></div>
    <div><h4>Saatler</h4><span>Her gün 09:00 – 21:00</span></div>
  </div>
  <div class="wm" id="wm"><img class="wm-logo" src="{pre}img/logo.webp" alt="Dijital Duran logo" width="300" height="300" loading="lazy"><span>Dijital</span><span>Duran</span></div>
  <div class="copy"><span>© <span id="yr"></span> Dijital Duran</span><a class="ul" href="{pre}index.html" data-label="Dijital Duran">Ana sayfa</a></div>
</footer>
</div>
<a class="wa" id="wa" href="https://wa.me/905072065717?text=Merhaba%20Duran%2C%20bilgi%20almak%20istiyorum." target="_blank" rel="noopener" aria-label="WhatsApp">{WA}</a>
<script src="{pre}js/gsap.min.js"></script>
<script src="{pre}js/ScrollTrigger.min.js"></script>
<script src="{pre}js/lenis.min.js"></script>
<script src="{pre}js/site.js"></script>'''
def head(pre,title,desc,url,typ='article',ld=None):
    return f'''<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="#eee9df">
<script>try{{if(localStorage.getItem("dd_theme")==="dark"){{document.documentElement.dataset.theme="dark";document.querySelector("meta[name=theme-color]").content="#121212"}}}}catch(e){{}}</script>
<link rel="canonical" href="{url}">
<meta property="og:type" content="{typ}"><meta property="og:locale" content="tr_TR"><meta property="og:site_name" content="Dijital Duran">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="https://dijitalduran.com/img/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="32x32" href="{pre}img/favicon-32.png"><link rel="apple-touch-icon" href="{pre}img/apple-touch-icon.png">
<link rel="preload" href="{pre}fonts/inter-tight-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{pre}css/base.css">
<link rel="stylesheet" href="{pre}css/article.css">
{'<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>' if ld else ''}
</head>
<body class="no-js">
<script>document.body.classList.remove('no-js')</script>'''
def card(a,n,pre):
    return f'<a class="post" href="{pre}{a["slug"]}.html" data-label="Rehber" data-cursor="Oku"><span class="n">0{n}</span><h2>{html.escape(a["title"])}</h2><small>{a["cat"]} · {a["read"]} okuma</small><span class="ar2">→</span></a>'
JS_ART='''<script>
(()=>{const D=window.DD;
const toc=document.querySelector('.toc');document.querySelectorAll('.art h2[id]').forEach(h=>{const a=document.createElement('a');a.href='#'+h.id;a.textContent=h.textContent;toc.appendChild(a)});
if(!D||!D.ok)return;
gsap.set('.ah h1 .rv>span',{yPercent:110});
D.ready(()=>{gsap.to('.ah h1 .rv>span',{yPercent:0,duration:1.3,stagger:.08,ease:'expo.out'});gsap.from('.ah .meta,.art .lead',{y:30,opacity:0,duration:1,stagger:.1,delay:.3,ease:'expo.out'})});
gsap.to('.prog',{scaleX:1,ease:'none',scrollTrigger:{trigger:'.art',start:'top 30%',end:'bottom bottom',scrub:true}});
document.querySelectorAll('.art h2,.art .note,.art ul,.art ol,.acta').forEach(el=>gsap.from(el,{y:30,opacity:0,duration:1,ease:'expo.out',scrollTrigger:{trigger:el,start:'top 90%'}}));
const links=[...toc.querySelectorAll('a')];
document.querySelectorAll('.art h2[id]').forEach((h,i)=>ScrollTrigger.create({trigger:h,start:'top 40%',end:()=>'+='+((h.nextElementSibling&&document.querySelectorAll('.art h2[id]')[i+1])?document.querySelectorAll('.art h2[id]')[i+1].offsetTop-h.offsetTop:9999),onToggle:s=>{if(s.isActive){links.forEach(l=>l.classList.remove('on'));links[i].classList.add('on')}}}));
})();
</script>'''
def wrap_title(t):
    w=t.split(' '); half=(len(w)+1)//2
    return f'<span class="rv"><span>{html.escape(" ".join(w[:half]))}</span></span><span class="rv"><span>{html.escape(" ".join(w[half:]))}</span></span>'
for k,a in enumerate(A):
    url=f'https://dijitalduran.com/rehber/{a["slug"]}.html'
    ld={"@context":"https://schema.org","@graph":[{"@type":"Article","headline":a['title'],"description":a['desc'],"datePublished":DATE,"dateModified":DATE,"inLanguage":"tr","mainEntityOfPage":url,"image":"https://dijitalduran.com/img/og.png","author":{"@type":"Organization","name":"Dijital Duran","url":"https://dijitalduran.com/"},"publisher":{"@type":"Organization","name":"Dijital Duran","logo":{"@type":"ImageObject","url":"https://dijitalduran.com/img/logo.png"}}},
      {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Ana sayfa","item":"https://dijitalduran.com/"},{"@type":"ListItem","position":2,"name":"Rehber","item":"https://dijitalduran.com/rehber/"},{"@type":"ListItem","position":3,"name":a['title'],"item":url}]}]}
    others=''.join(card(o,j+1,'') for j,o in enumerate(A) if o is not a)
    page=head('../',a['title']+' | Dijital Duran',a['desc'],url,'article',ld)+'\n<div class="prog"></div>\n'+nav('../')+f'''
<header class="ah">
  <div class="crumb"><a class="ul" href="../index.html" data-label="Dijital Duran">Ana sayfa</a><span>/</span><a class="ul" href="index.html" data-label="Rehber">Rehber</a><span>/</span><span>{a['cat']}</span></div>
  <div class="lbl">{a['cat']}</div>
  <h1>{wrap_title(a['title'])}</h1>
  <div class="meta"><span><b>Dijital Duran</b></span><span>{DATE_TR}</span><span>{a['read']} okuma</span></div>
</header>
<div class="ab">
  <aside class="toc"><b>Bu yazıda</b></aside>
  <article class="art">
    <p class="lead">{html.escape(a['lead'])}</p>
    {a['body']}
    <div class="acta"><h3>Senin işletmen nerede duruyor?</h3><p>6 soruluk dijital karne testiyle 1 dakikada puanını öğren ya da doğrudan ücretsiz analiz iste.</p>
      <div class="row"><a class="btn" href="../karne.html" data-label="Dijital karne">Karne testini çöz<span class="ar">{ARW}{ARW}</span></a><a class="btn ln" href="https://wa.me/905072065717?text=Merhaba%20Duran%2C%20%C3%BCcretsiz%20analiz%20istiyorum." target="_blank" rel="noopener">Ücretsiz analiz<span class="ar">{ARW}{ARW}</span></a></div></div>
  </article>
</div>
<section class="more-a"><h2>Diğer <em>yazılar</em></h2><div class="posts" style="padding:0">{others}</div></section>
'''+foot('../')+JS_ART+'\n</body>\n</html>\n'
    open(ROOT+f'rehber/{a["slug"]}.html','w').write(page)
# list page
ld={"@context":"https://schema.org","@type":"Blog","name":"Dijital Duran Rehber","url":"https://dijitalduran.com/rehber/","blogPost":[{"@type":"BlogPosting","headline":a['title'],"url":f"https://dijitalduran.com/rehber/{a['slug']}.html","datePublished":DATE} for a in A]}
lst=head('../','Rehber · İşletmeler için dijital pazarlama yazıları | Dijital Duran','Web sitesi, Google Haritalar, Instagram ve reklam üzerine küçük işletmeler için sade ve uygulanabilir rehberler.','https://dijitalduran.com/rehber/','website',ld)+'\n'+nav('../')+f'''
<header class="rl"><div class="lbl">Rehber</div><h1 data-rv><span class="rv"><span>İşine yarayan</span></span><span class="rv"><span><em>yazılar.</em></span></span></h1><p>Web sitesi, Google Haritalar, sosyal medya ve reklam hakkında; jargon olmadan, işletme sahibi için yazılmış rehberler.</p></header>
<section class="posts">{''.join(card(a,i+1,'') for i,a in enumerate(A))}</section>
'''+foot('../')+'''<script>(()=>{const D=window.DD;if(!D||!D.ok)return;D.ready(()=>gsap.from('.post',{y:40,opacity:0,duration:1,stagger:.1,ease:'expo.out'}))})();</script>
</body>
</html>
'''
open(ROOT+'rehber/index.html','w').write(lst)
print('ok')
