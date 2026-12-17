import sys, html, json
sys.path.insert(0,'/home/claude/gen')
from lib import *

DATE='2026-12-17'
WAQ='https://wa.me/905072065717?text='

STEPS_WEB=[('Kısa görüşme','İşini, müşterini ve sitenin neyi başarmasını istediğini konuşuyoruz.'),('Taslak tasarım','Sayfa yapısını ve ilk ekranı çiziyor, onayına sunuyoruz.'),('Geliştirme','Mobil öncelikli, hızlı açılan ve Google\'ın okuyabildiği bir yapıyla kodluyoruz.'),('Yayın ve takip','Siteyi yayına alıyor, Google kaydını yapıyor ve ilk haftalarda birlikte takip ediyoruz.')]

def svc_page(p):
    slug=p['slug']; url=f"{BASE}/hizmetler/{slug}.html"
    faq=p.get('faq',[])
    ld={"@context":"https://schema.org","@graph":[ORG,
        {"@type":"Service","name":p['h1'],"serviceType":p.get('stype',p['h1']),"description":p['desc'],"provider":{"@id":BASE+"/#org"},"areaServed":[{"@type":"City","name":"Bursa"},{"@type":"AdministrativeArea","name":"Nilüfer"}],"url":url,"image":f"{BASE}/img/seo/{p['img']}.webp"},
        crumbs([("Ana sayfa",BASE+"/"),("Hizmetler",BASE+"/hizmetler/"),(p['h1'],url)])]+
        ([{"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}] if faq else [])}
    steps=p.get('steps')
    st=('<h2 id="surec">'+p.get('steps_title','Nasıl çalışıyoruz?')+'</h2><div class="steps">'+''.join(f'<div><b>0{i+1}</b><h3>{html.escape(a)}</h3><p>{html.escape(b)}</p></div>' for i,(a,b) in enumerate(steps))+'</div>') if steps else ''
    fq=('<h2 id="sss">Sık sorulan sorular</h2><div class="faq">'+''.join(f'<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>' for q,a in faq)+'</div>') if faq else ''
    rel=''.join(rel_card(r,'') for r in p['rel'])
    wa=WAQ+html.escape(p.get('wa','Merhaba Duran, '+p['h1']+' için bilgi almak istiyorum.').replace(' ','%20'))
    page=head('../',p['title'],p['desc'],url,'website',ld,og=f"img/og/{slug}.jpg",extra_css=('svc.css',))+'\n<div class="prog"></div>\n'+nav('../','Hizmetler')+f'''
<header class="ah">
  <div class="crumb"><a class="ul" href="../index.html" data-label="Dijital Duran">Ana sayfa</a><span>/</span><a class="ul" href="index.html" data-label="Hizmetler">Hizmetler</a><span>/</span><span>{html.escape(p['h1'])}</span></div>
  <div class="lbl">{html.escape(p['cat'])}</div>
  <h1>{wrap_title(p['h1'])}</h1>
  <div class="meta"><span><b>Dijital Duran</b></span><span>Nilüfer / Bursa</span><span>Güncelleme: 17 Aralık 2026</span></div>
</header>
<figure class="hf"><img src="../img/seo/{p['img']}.webp" srcset="../img/seo/{p['img']}-800.webp 800w, ../img/seo/{p['img']}.webp 1600w" sizes="(max-width:900px) 100vw, 1500px" width="1600" height="1000" alt="{html.escape(p['alt'])}" fetchpriority="high"><figcaption>{html.escape(p['cap'])}</figcaption></figure>
<div class="ab">
  <aside class="toc"><b>Bu sayfada</b></aside>
  <article class="art">
    <p class="lead">{html.escape(p['lead'])}</p>
    {p['body']}
    {st}
    {fq}
    <div class="acta"><h3>{html.escape(p.get('cta','Ücretsiz örnek tasarım ister misin?'))}</h3><p>{html.escape(p.get('ctap','İşletmeni yaz, sana özel bir örnek hazırlayıp WhatsApp\'tan gönderelim. Hiçbir yükümlülüğü yok.'))}</p>
      <div class="row"><a class="btn" href="{wa}" target="_blank" rel="noopener">WhatsApp'tan yaz<span class="ar">{ARW}{ARW}</span></a><a class="btn ln" href="tel:+905072065717">0507 206 57 17<span class="ar">{ARW}{ARW}</span></a></div></div>
  </article>
</div>
<section class="rel"><h2>İlgili <em>sayfalar</em></h2><div class="rg">{rel}</div></section>
'''+foot('../')+JS_ART+'\n</body>\n</html>\n'
    open(ROOT+f'hizmetler/{slug}.html','w').write(page)

PAGES=[]
def P(**k): PAGES.append(k)

# ---------- WEB TASARIM ----------
P(slug='bursa-web-tasarim',cat='Web tasarım',img='web',stype='Web tasarım',
 title='Bursa Web Tasarım · Web Sitesi Yaptırma | Dijital Duran',
 h1='Bursa web tasarım',
 desc='Bursa\'da işletmeler için mobil uyumlu, hızlı ve Google\'da bulunabilen web siteleri. Tanıtım sitesi, kurumsal site ve e-ticaret. Nilüfer\'den ücretsiz örnek tasarım.',
 alt='Dijital Duran\'ın tasarladığı Nam Arch. kurumsal sitesi ve Saç Ürünleri e-ticaret sitesinin laptop ve telefon görünümü',
 cap='Dijital Duran işlerinden: Nam Arch. kurumsal sitesi ve Saç Ürünleri e-ticaret sitesi.',
 lead='Bursa\'da bir işletmeyi arayan kişi önce telefonunu açıp Google\'a yazıyor. Karşısına düzgün bir site çıkarsa arıyor, çıkmazsa bir sonrakine geçiyor. Biz Nilüfer\'den, Bursa\'daki işletmeler için aramada bulunan ve ziyaretçiyi müşteriye çeviren web siteleri yapıyoruz.',
 body='''
<div class="kw"><span>Web sitesi yaptırma</span><span>Kurumsal web sitesi</span><span>Mobil uyumlu site</span><span>SEO uyumlu web tasarım</span></div>
<h2 id="ne">Nasıl bir site yapıyoruz?</h2>
<p>Hazır tema satmıyoruz. Her site işletmenin kendi rengine, müşterisine ve hedefine göre sıfırdan tasarlanıyor. Ortak noktaları şunlar:</p>
<ul>
<li><b>Mobil öncelikli.</b> Ziyaretçilerin çoğu telefondan geliyor; tasarım önce telefonda kusursuz olacak şekilde kuruluyor.</li>
<li><b>Hızlı açılış.</b> Gereksiz eklenti ve ağır tema yok. Sayfalar saniyeler içinde açılıyor; bu hem müşteri hem Google için önemli.</li>
<li><b>Tek dokunuşla iletişim.</b> WhatsApp, arama ve yol tarifi butonları her ekranda görünür.</li>
<li><b>Google\'ın okuyabildiği yapı.</b> Doğru başlıklar, açıklamalar, schema işaretlemeleri ve site haritasıyla teslim ediliyor.</li>
<li><b>Senin alan adın, senin siten.</b> Alan adı ve içerik işletmeye ait; bir platforma kilitlenmiyorsun.</li>
</ul>
<h2 id="turler">Hangi site türleri?</h2>
<p><b>Tanıtım sitesi:</b> Kuaför, klinik, kafe, usta gibi yerel işletmeler için hizmetleri, saatleri, fotoğrafları ve iletişimi anlatan sade site. <b>Kurumsal site:</b> Hizmet sayfaları, referanslar ve blog alanıyla çok sayfalı yapı. <b>E-ticaret:</b> Ürün, sepet, ödeme ve kargo altyapısıyla online satış. Hangisinin sana uygun olduğunu ilk görüşmede birlikte netleştiriyoruz.</p>
<div class="note"><b>Gerçek işlerden</b>Nam Arch. (mimarlık), Saç Ürünleri ve Kuaförmarketi (e-ticaret) ile Hesaplarsın (hesaplama platformu) bizim tasarlayıp geliştirdiğimiz siteler. Detaylarını aşağıdaki ilgili sayfalarda görebilirsin.</div>
<h2 id="bolge">Bursa\'nın her ilçesine</h2>
<p>Ofisimiz Nilüfer 23 Nisan Mahallesi\'nde. Nilüfer, Osmangazi, Yıldırım, Mudanya, Gemlik ve İnegöl\'deki işletmelerle yüz yüze, Bursa dışındakilerle online çalışıyoruz. İstersen işletmene gelip fotoğraf ve içerik çekimini de aynı gün yapıyoruz.</p>
''',steps=STEPS_WEB,
 faq=[('Bursa\'da web sitesi yaptırmak ne kadar sürer?','Tanıtım sitelerinde içerik ve fotoğraflar hazırsa süreç genelde birkaç gün ile iki hafta arasında tamamlanıyor. Çok sayfalı kurumsal siteler ve e-ticaret projeleri kapsamına göre daha uzun sürebiliyor; net süreyi ilk görüşmede veriyoruz.'),
      ('Web sitesi fiyatları ne kadar?','Tanıtım sitesi 5.000 TL\'den başlıyor. Kurumsal site ve e-ticaret fiyatı sayfa sayısı ve özelliklere göre değişiyor. Detaylar için web sitesi fiyatları sayfamıza bakabilirsin.'),
      ('Siteyi sonradan kendim güncelleyebilir miyim?','Evet. İstersen güncellemeleri biz yapıyoruz, istersen yönetebileceğin bir yapı kuruyoruz.'),
      ('Google\'da çıkmamı garanti ediyor musunuz?','Hiç kimse Google\'da belirli bir sırayı garanti edemez. Biz siteyi Google\'ın kurallarına uygun, hızlı ve doğru işaretlenmiş şekilde kuruyor, Google İşletme Profili ve Search Console kaydını yapıyoruz. Bu, bulunabilmenin temeli.'),
      ('Alan adı ve hosting kimin adına oluyor?','İşletmenin adına. Site ve içerik tamamen senin.')],
 rel=['nilufer-web-tasarim','web-sitesi-fiyatlari','e-ticaret-sitesi-bursa','google-haritalar-seo-bursa'])

P(slug='nilufer-web-tasarim',cat='Web tasarım',img='nilufer',stype='Web tasarım',
 title='Nilüfer Web Tasarım · Nilüfer\'de Web Sitesi Yaptırma | Dijital Duran',
 h1='Nilüfer web tasarım',
 desc='Nilüfer, Bursa\'da web tasarım ajansı. Görükle, Özlüce, Beşevler, Ataevler, İhsaniye ve 23 Nisan\'daki işletmelere yüz yüze çalışan, mobil uyumlu ve SEO uyumlu web siteleri.',
 alt='Kuaförmarketi e-ticaret sitesi ve Hesaplarsın platformunun laptop ve telefon ekranları',
 cap='Dijital Duran işlerinden: Kuaförmarketi ve Hesaplarsın.',
 lead='Ofisimiz Nilüfer\'de, 23 Nisan Mahallesi\'nde. Nilüfer\'deki bir işletmeyle çalışırken dükkâna gelip konuşuyor, gerekirse fotoğraf ve video çekimini aynı gün yapıyoruz. Mesafe kısa olunca iş de hızlı ilerliyor.',
 body='''
<div class="kw"><span>Nilüfer web sitesi</span><span>Görükle</span><span>Özlüce</span><span>Beşevler</span><span>Ataevler</span><span>İhsaniye</span><span>Fethiye</span></div>
<h2 id="neden">Nilüfer\'deki işletmeler neden web sitesine ihtiyaç duyuyor?</h2>
<p>Nilüfer, Bursa\'nın en kalabalık ve en hızlı büyüyen ilçelerinden biri. Yeni taşınan aileler, öğrenciler ve çalışanlar çevredeki kuaförü, kliniği, kafeyi ya da ustayı Google\'da "Nilüfer" ya da "yakınımda" diye arayarak buluyor. Bu aramalarda Google İşletme Profili ve web sitesi olan işletmeler bir adım önde.</p>
<p>Rakip çok olduğu için ilk izlenim belirleyici. Telefonda düzgün açılan, fiyat ve hizmetleri net anlatan, tek dokunuşla aranabilen bir site müşterinin kararını hızlandırıyor.</p>
<h2 id="hizmet">Nilüfer\'de neler yapıyoruz?</h2>
<ul>
<li><b>Web sitesi:</b> Tanıtım, kurumsal ve e-ticaret siteleri.</li>
<li><b>Google Haritalar:</b> İşletme profilinin kurulumu ve düzenlenmesi.</li>
<li><b>Fotoğraf ve video:</b> Site ve sosyal medya için işletmende çekim.</li>
<li><b>Reklam:</b> Nilüfer ve çevresini hedefleyen Instagram ve Google reklamları.</li>
</ul>
<div class="note"><b>Ücretsiz örnek</b>İşletmenin adını ve sektörünü yaz; sana özel tek sayfalık bir örnek siteyi hazırlayıp linkini WhatsApp\'tan gönderelim. Beğenirsen devam ederiz, beğenmezsen hiçbir yükümlülüğün yok.</div>
<h2 id="mahalle">Hizmet verdiğimiz mahalleler</h2>
<p>23 Nisan, Beşevler, Ataevler, Görükle, Özlüce, İhsaniye, Fethiye, Konak, Cumhuriyet, 29 Ekim, Üçevler, Esentepe, Kurtuluş ve Nilüfer\'in diğer tüm mahalleleri. Osmangazi, Yıldırım ve Mudanya\'daki işletmelerle de yüz yüze çalışıyoruz.</p>
''',steps=STEPS_WEB,
 faq=[('Ofisiniz nerede?','Nilüfer 23 Nisan Mahallesi 265. Sokak No: 11B adresindeyiz. Her gün 09:00 – 21:00 arası ulaşabilirsin.'),
      ('İşletmeme gelip görüşebilir misiniz?','Evet. Nilüfer ve yakın ilçelerdeki işletmelere gelip yüz yüze görüşüyoruz.'),
      ('Sadece Google Haritalar profilimi düzeltebilir misiniz?','Evet, web sitesi olmadan da Google İşletme Profili kurulumu ve düzenlemesi yapıyoruz.')],
 rel=['bursa-web-tasarim','google-haritalar-seo-bursa','kuafor-web-sitesi','web-sitesi-fiyatlari'])

P(slug='web-sitesi-fiyatlari',cat='Fiyatlar',img='fiyat',stype='Web tasarım',
 title='Web Sitesi Fiyatları 2027 · Bursa\'da Web Sitesi Ne Kadar? | Dijital Duran',
 h1='Web sitesi fiyatları',
 desc='2027 web sitesi fiyatları: tanıtım sitesi, kurumsal site ve e-ticaret sitesi ne kadar tutar, fiyatı neler belirler, gizli maliyetler nelerdir? Bursa\'dan şeffaf bir rehber.',
 alt='Tanıtım sitesi, kurumsal site ve e-ticaret paketlerini gösteren fiyat kartları',
 cap='Paket örnekleri. Kesin fiyat, ihtiyaçları konuştuktan sonra yazılı olarak veriliyor.',
 lead='"Web sitesi ne kadar?" sorusunun tek bir cevabı yok; bir araba fiyatı sormak gibi. Ama fiyatı neyin belirlediğini bilirsen hem doğru teklifi tanırsın hem de ihtiyacın olmayan şeye para vermezsin. Bu sayfada kendi fiyatlarımızı ve fiyatı etkileyen her şeyi açıkça yazdık.',
 body='''
<h2 id="paket">Paketler</h2>
<div class="price">
<div><small>Tanıtım sitesi</small><b>5.000 ₺\'den</b><p>Yerel işletmeler için tek ya da birkaç sayfalık site: hizmetler, galeri, saatler, harita, WhatsApp.</p></div>
<div class="on"><small>Kurumsal site</small><b>Teklifle</b><p>Çok sayfalı yapı, hizmet sayfaları, referanslar, blog ve SEO altyapısı.</p></div>
<div><small>E-ticaret</small><b>Teklifle</b><p>Ürün yönetimi, sepet, ödeme ve kargo altyapısı, kampanya alanları.</p></div>
</div>
<h2 id="belirleyen">Fiyatı ne belirler?</h2>
<ol>
<li><b>Sayfa sayısı ve içerik.</b> Tek sayfalık bir tanıtım sitesi ile her hizmeti ayrı sayfada anlatan bir kurumsal site arasında ciddi iş farkı var.</li>
<li><b>Özel tasarım mı, hazır tema mı?</b> Hazır tema ucuzdur ama herkese benzer ve gereksiz kodla yavaşlar. Özel tasarım markana göre yapılır.</li>
<li><b>Özellikler.</b> Online randevu, çok dil, üyelik, ödeme, stok gibi özellikler işi büyütür.</li>
<li><b>İçerik hazırlığı.</b> Metinleri ve fotoğrafları sen mi vereceksin, biz mi hazırlayacağız? Çekim ve metin yazımı ayrıca planlanır.</li>
<li><b>SEO çalışması.</b> Sadece "SEO uyumlu altyapı" ile düzenli içerik ve sayfa üretimi farklı işlerdir.</li>
</ol>
<h2 id="gizli">Gizli maliyetlere dikkat</h2>
<ul>
<li><b>Alan adı ve barındırma:</b> Yıllık yenilenir. Kimin adına kayıtlı olduğunu mutlaka sor; işletmenin adına olmalı.</li>
<li><b>Aylık zorunlu ücret:</b> Bazı firmalar siteyi kiralar; ödemeyi kesince site kapanır. Bizde site senin.</li>
<li><b>Güncelleme ücreti:</b> Küçük bir telefon değişikliği için bile ücret alınıyor mu, baştan netleştir.</li>
</ul>
<div class="note"><b>Önce örnek, sonra karar</b>İşletmen için ücretsiz bir örnek tasarım hazırlıyoruz. Fiyatı konuşmadan önce ne alacağını görmüş oluyorsun.</div>
''',
 faq=[('En ucuz web sitesi ne kadar?','Bizde tanıtım siteleri 5.000 TL\'den başlıyor. Daha düşük fiyatlı hazır şablon çözümler de piyasada var; aradaki fark özel tasarım, hız ve sitenin sana ait olması.'),
      ('Fiyata alan adı dahil mi?','Teklifte alan adı ve barındırma ayrı kalem olarak yazılı belirtiliyor; kayıt işletmenin adına yapılıyor.'),
      ('Taksit ya da bölümlü ödeme var mı?','Ödeme planını proje başlangıcında birlikte belirliyoruz; genelde başlangıç ve teslimde olmak üzere bölünüyor.'),
      ('Teklif almak için ne gerekiyor?','WhatsApp\'tan işletmenin adını, sektörünü ve varsa örnek beğendiğin siteleri yazman yeterli.')],
 cta='Önce ücretsiz örneğini görmek ister misin?',
 rel=['bursa-web-tasarim','e-ticaret-sitesi-bursa','nilufer-web-tasarim','kuafor-web-sitesi'])

P(slug='e-ticaret-sitesi-bursa',cat='E-ticaret',img='eticaret',stype='E-ticaret sitesi',
 title='Bursa E-Ticaret Sitesi Kurulumu · Online Satış | Dijital Duran',
 h1='Bursa e-ticaret sitesi',
 desc='Bursa\'da e-ticaret sitesi kurulumu: ürün yönetimi, ödeme, kargo, kampanya ve SEO. Saç Ürünleri ve Kuaförmarketi gibi gerçek projelerden örneklerle.',
 alt='Saç Ürünleri e-ticaret sitesi ve Kuaförmarketi mobil görünümü',
 cap='Dijital Duran işlerinden: Saç Ürünleri ve Kuaförmarketi e-ticaret siteleri.',
 lead='Instagram\'dan DM ile satış bir noktaya kadar gidiyor. Ürün sayısı artınca, siparişler karışınca ve müşteri gece 2\'de almak isteyince bir e-ticaret sitesi şart oluyor. Biz Bursa\'dan, satmaya odaklı ve yönetmesi kolay e-ticaret siteleri kuruyoruz.',
 body='''
<div class="kw"><span>E-ticaret sitesi kurmak</span><span>Shopify kurulum</span><span>Online mağaza</span><span>Sanal pos</span></div>
<h2 id="dahil">Neler dahil?</h2>
<ul>
<li><b>Ürün ve kategori yapısı:</b> Varyant (renk, beden, hacim), stok ve fiyat yönetimi.</li>
<li><b>Ödeme:</b> Kredi kartı, havale ve kapıda ödeme seçenekleri.</li>
<li><b>Kargo:</b> Kargo ücretleri, ücretsiz kargo eşiği ve sipariş takibi.</li>
<li><b>Kampanya alanları:</b> İndirim kodu, sepette indirim, öne çıkan ürünler.</li>
<li><b>Yasal sayfalar:</b> Mesafeli satış sözleşmesi, KVKK, iade koşulları için sayfa yapısı.</li>
<li><b>SEO ve ürün açıklamaları:</b> Google\'da ürün aramalarında bulunacak sayfa yapısı.</li>
</ul>
<h2 id="altyapi">Hangi altyapı?</h2>
<p>İhtiyaca göre seçiyoruz. Hızlı başlamak ve kolay yönetmek isteyen işletmeler için Shopify gibi hazır altyapılar; özel ihtiyaçlar için özel geliştirme. Saç Ürünleri projesinde Shopify, Kuaförmarketi\'nde ise hızlı açılan özel bir yapı kullandık.</p>
<div class="note"><b>Satıştan önce</b>E-ticaret sitesi açmak satışın yarısı. Diğer yarısı trafik: Instagram ve Google reklamları, ürün fotoğrafları ve kampanyalar. Bunları da aynı ekipten alabilirsin.</div>
''',steps=STEPS_WEB,
 faq=[('E-ticaret sitesi kurmak için şirket gerekli mi?','Online ödeme almak için genelde şahıs ya da limited şirket ve vergi levhası isteniyor. Ödeme altyapısı firmaları şartlarını ayrıca belirtiyor; başlangıçta birlikte kontrol ediyoruz.'),
      ('Ürünleri kim yükleyecek?','İstersen ilk ürün yüklemesini biz yapıyoruz, sonrası için yönetim panelinin kullanımını gösteriyoruz.'),
      ('Trendyol\'da satıyorum, ayrıca siteye gerek var mı?','Pazaryerleri komisyon alıyor ve müşteri senin değil, pazaryerinin oluyor. Kendi siten tekrar eden müşteriyi ve markayı senin elinde tutuyor.')],
 rel=['bursa-web-tasarim','reklam-yonetimi-bursa','web-sitesi-fiyatlari','sosyal-medya-yonetimi-bursa'])

# ---------- DİĞER HİZMETLER ----------
P(slug='sosyal-medya-yonetimi-bursa',cat='Sosyal medya',img='sosyal',stype='Sosyal medya yönetimi',
 title='Bursa Sosyal Medya Ajansı · Instagram Yönetimi | Dijital Duran',
 h1='Bursa sosyal medya ajansı',
 desc='Bursa\'da Instagram ve sosyal medya yönetimi: içerik planı, Reels çekimi ve kurgusu, gönderi ve hikâye tasarımı, yorum ve mesaj takibi. İşletmende çekim, düzenli paylaşım.',
 alt='@dijitalduran Instagram hesabından üç Reels ve story karesi',
 cap='@dijitalduran hesabımızdan içerikler. Müşteri hesaplarında da aynı özenle çalışıyoruz.',
 lead='Hesap açmak kolay, düzenli ve iyi içerik üretmek zor. İşletme sahibi gün boyu işindeyken hesap haftalarca sessiz kalıyor. Biz Bursa\'daki işletmelerin hesabını planlı şekilde yönetiyor, çekimden paylaşıma kadar her şeyi üstleniyoruz.',
 body='''
<div class="kw"><span>Instagram yönetimi</span><span>Reels çekimi</span><span>İçerik planı</span><span>Sosyal medya ajansı Bursa</span></div>
<h2 id="dahil">Neler dahil?</h2>
<ul>
<li><b>Aylık içerik planı:</b> Ne paylaşılacağı önceden belli, onayın alınıyor.</li>
<li><b>İşletmede çekim:</b> Ayda belirli günlerde gelip video ve fotoğraf çekiyoruz.</li>
<li><b>Reels ve kurgu:</b> Kısa, tek konuya odaklı, ilk saniyede dikkat çeken videolar.</li>
<li><b>Gönderi ve hikâye tasarımı:</b> Markana uygun, tutarlı bir görsel dil.</li>
<li><b>Profil düzeni:</b> Biyografi, öne çıkanlar ve kapaklar.</li>
<li><b>Aylık rapor:</b> Erişim, takipçi ve mesaj sayılarının sade özeti.</li>
</ul>
<h2 id="yaklasim">Yaklaşımımız</h2>
<p>Her içeriği üç soruyla kontrol ediyoruz: İzleyen videoyu sonuna kadar izler mi, kaydeder mi, işletmeye mesaj atar mı? Beğeni tek başına hedef değil; hesap, işletmeye müşteri getirmeli. Kendi hesabımız @dijitalduran\'da denediğimiz formatları müşteri hesaplarında da kullanıyoruz.</p>
<div class="note"><b>Reklamla birlikte</b>Organik içerik güven oluşturuyor, reklam erişimi hızlandırıyor. İkisi birlikte planlandığında en iyi sonuç alınıyor.</div>
''',steps=[('Hesap analizi','Mevcut hesabı, rakipleri ve hedef müşteriyi inceliyoruz.'),('Plan ve onay','Aylık içerik takvimi hazırlanıp onayına sunuluyor.'),('Çekim ve üretim','İşletmede çekim yapıp videoları ve tasarımları hazırlıyoruz.'),('Paylaşım ve rapor','Düzenli paylaşıyor, ay sonunda sonuçları birlikte değerlendiriyoruz.')],
 faq=[('Haftada kaç paylaşım yapılıyor?','İşletmenin hedefine ve bütçesine göre değişiyor; plan başta birlikte belirleniyor.'),
      ('Mesajlara siz mi cevap veriyorsunuz?','Genelde fiyat ve randevu soruları işletmenin kendisine yönlendiriliyor; yorum ve genel mesaj takibini planlayabiliyoruz.'),
      ('Reklam bütçesi dahil mi?','Hayır. Reklam bütçesi doğrudan senin kartından Meta\'ya ödeniyor; yönetim ayrı planlanıyor.')],
 cta='Hesabını birlikte inceleyelim mi?',ctap='Instagram kullanıcı adını yaz, hesabın için ücretsiz kısa bir değerlendirme gönderelim.',
 rel=['reklam-yonetimi-bursa','video-cekim-bursa','bursa-web-tasarim','google-haritalar-seo-bursa'])

P(slug='reklam-yonetimi-bursa',cat='Reklam',img='reklam',stype='Dijital reklam yönetimi',
 title='Bursa Google Ads ve Instagram Reklam Yönetimi | Dijital Duran',
 h1='Bursa reklam yönetimi',
 desc='Bursa\'da Meta (Instagram, Facebook) ve Google Ads reklam yönetimi. WhatsApp mesaj reklamları, arama reklamları, yerel hedefleme ve ölçüm. Bütçe senin kartından, yönetim bizden.',
 alt='Google aramasında sponsorlu bir işletme sonucu ve Instagram reklam görselini gösteren temsili görsel',
 cap='Temsili görsel. Arama reklamları seni arayan kişinin karşısına çıkarır.',
 lead='Reklam vermek kolay, para kaybetmek daha da kolay. "Gönderiyi öne çıkar" butonuna basıp bütçeyi harcayan çok işletme var. Biz Bursa\'daki işletmeler için hedefi belli, ölçülen ve her hafta iyileştirilen reklamlar kuruyoruz.',
 body='''
<div class="kw"><span>Google Ads ajansı Bursa</span><span>Instagram reklamı</span><span>WhatsApp reklamı</span><span>Facebook reklam</span></div>
<h2 id="meta">Meta reklamları (Instagram ve Facebook)</h2>
<p>Henüz seni aramayan ama ilgilenebilecek kişiye ulaşır. Kuaför, güzellik, kafe, spor salonu ve e-ticaret gibi görsel işlerde çok iyi çalışır. En sık kurduğumuz kampanya türü, kişiyi doğrudan WhatsApp\'ına mesaj attıran reklamlar; web sitesi olmadan bile başlanabiliyor.</p>
<h2 id="google">Google Ads</h2>
<p>"Bursa diş kliniği", "Nilüfer kombi servisi" gibi aramalarda seni arayanın karşısına çıkarır. Talep zaten var; doğru anahtar kelime ve iyi bir açılış sayfasıyla en hızlı sonuç veren kanal. Harita reklamlarıyla Google Haritalar\'da da öne çıkabilirsin.</p>
<h2 id="dahil">Neler dahil?</h2>
<ul>
<li><b>Hedef ve ölçüm kurulumu:</b> Mesaj, arama, form ya da satış; neyi ölçeceğimizi baştan belirliyoruz.</li>
<li><b>Yerel hedefleme:</b> Bursa ya da sadece işletmenin çevresindeki birkaç kilometre.</li>
<li><b>Reklam görselleri ve videoları:</b> Gerekirse çekim de yapıyoruz.</li>
<li><b>Haftalık iyileştirme:</b> Çalışanı büyütüp çalışmayanı kapatıyoruz.</li>
<li><b>Sade rapor:</b> Harcanan bütçe ve gelen mesaj, arama, satış sayısı.</li>
</ul>
<div class="note"><b>Bütçe</b>Reklam bütçesi doğrudan senin kartından Meta\'ya ya da Google\'a ödeniyor. Bizim aldığımız ücret yönetim ücreti; hesabın ve verilerin her zaman sende kalıyor.</div>
''',
 faq=[('Ne kadar reklam bütçesi gerekir?','Sektöre ve hedefe göre değişiyor. Küçük bir günlük bütçeyle başlayıp sonuçlara göre artırmak en sağlıklı yol; başlangıç bütçesini görüşmede birlikte belirliyoruz.'),
      ('Meta mı Google mı?','Müşterin seni arıyorsa Google, işin görsel ve dürtüsel karar gerektiriyorsa Meta ile başlamanı öneriyoruz. Rehberimizde detaylı karşılaştırma var.'),
      ('Sonuç ne zaman gelir?','İlk günlerde mesaj ve tıklamalar başlıyor, ancak reklamın verimli hale gelmesi için birkaç haftalık veri gerekiyor.')],
 cta='Reklam hesabını ücretsiz inceleyelim mi?',ctap='Şu an reklam veriyorsan ya da başlamak istiyorsan yaz; nereden başlaman gerektiğini kısaca anlatalım.',
 rel=['sosyal-medya-yonetimi-bursa','google-haritalar-seo-bursa','bursa-web-tasarim','video-cekim-bursa'])

P(slug='google-haritalar-seo-bursa',cat='Yerel SEO',img='yerel',stype='Yerel SEO',
 title='Bursa SEO ve Google Haritalar Optimizasyonu | Dijital Duran',
 h1='Google Haritalar ve SEO',
 desc='Bursa\'da yerel SEO: Google İşletme Profili kurulumu ve optimizasyonu, harita sonuçlarında görünürlük, web sitesi SEO\'su, Search Console ve yorum yönetimi.',
 alt='Haritada işaretlenmiş bir işletme ve Google İşletme Profili kartını gösteren temsili görsel',
 cap='Temsili görsel. "Yakınımda" aramalarında önce harita sonuçları görünür.',
 lead='"Nilüfer kuaför", "Bursa veteriner", "yakınımda kafe"... Bu aramalarda ilk görünen şey harita sonuçları. Orada yer almayan işletme, müşterinin gözünde yok gibi. Biz Bursa\'daki işletmelerin hem haritada hem de normal arama sonuçlarında bulunabilmesi için çalışıyoruz.',
 body='''
<div class="kw"><span>Bursa SEO</span><span>Google İşletme Profili</span><span>Haritalarda üst sıra</span><span>Yerel SEO</span></div>
<h2 id="harita">Google İşletme Profili</h2>
<ul>
<li><b>Kurulum ve doğrulama:</b> Profilin yoksa açıyor, varsa sahipliğini alıyoruz.</li>
<li><b>Doğru kategori ve hizmetler:</b> Google\'ın seni hangi aramalarda göstereceğini en çok etkileyen ayarlar.</li>
<li><b>Fotoğraflar:</b> Dış cephe, iç mekân ve işlerinden gerçek fotoğraflar.</li>
<li><b>Yorum sistemi:</b> Memnun müşteriden yorum isteme akışı ve yorumlara cevap.</li>
<li><b>Düzenli gönderiler:</b> Profilin canlı ve güncel görünmesi.</li>
</ul>
<h2 id="site">Web sitesi SEO\'su</h2>
<p>Sitenin her hizmeti ayrı sayfada, doğru başlık ve açıklamalarla anlatması; hızlı açılması; schema işaretlemeleriyle Google\'a işletme bilgilerini net vermesi; Search Console\'da takip edilmesi. Bu sayfayı okuduğun site de aynı yöntemle kuruldu.</p>
<div class="note"><b>Dürüst olalım</b>Hiç kimse Google\'da belirli bir sırayı garanti edemez. Sıralama; mesafe, alaka ve işletmenin bilinirliğine göre belirleniyor. Bizim işimiz, kontrol edilebilen her şeyi doğru yapmak ve sonucu birlikte takip etmek.</div>
<h2 id="tutarlilik">Bilgi tutarlılığı</h2>
<p>Adres, telefon ve çalışma saatlerinin web sitesi, Google profili, Instagram ve diğer rehberlerde birebir aynı olması Google\'ın işletmene güvenmesini sağlıyor. Dağınık bilgileri tek tek düzeltiyoruz.</p>
''',
 faq=[('Haritalarda üst sıraya ne kadar sürede çıkarım?','Rekabete ve başlangıç durumuna göre değişiyor. Profil düzenlemelerinin etkisi genelde birkaç hafta içinde görülmeye başlıyor.'),
      ('Sahte yorum yaptırabilir miyiz?','Hayır. Sahte yorum Google kurallarına aykırı ve profilin kısıtlanmasına yol açabiliyor. Gerçek müşterilerden yorum toplamanın düzenli bir yolunu kuruyoruz.'),
      ('Web sitem yoksa SEO yapılabilir mi?','Google İşletme Profili tek başına çok şey sağlıyor. Ama hizmet sayfaları ve içerikle aramada çıkmak için web sitesi gerekiyor.')],
 cta='Google\'da nerede duruyorsun?',ctap='İşletmenin adını yaz; harita profilini ve aramadaki durumunu ücretsiz kontrol edip kısa bir not gönderelim.',
 rel=['bursa-web-tasarim','nilufer-web-tasarim','reklam-yonetimi-bursa','sosyal-medya-yonetimi-bursa'])

P(slug='video-cekim-bursa',cat='Video',img='video',stype='Video prodüksiyon',
 title='Bursa Tanıtım Videosu ve Reels Çekimi | Dijital Duran',
 h1='Bursa video çekim ve kurgu',
 desc='Bursa\'da işletmeler için tanıtım videosu, Reels ve kampanya videosu çekimi ve kurgusu. İşletmende çekim, sosyal medya ve reklam için dikey video.',
 alt='Dijital Duran\'ın hazırladığı dört dikey video karesi ve kurgu zaman çizelgesi',
 cap='Dijital Duran kurgu örnekleri: proje tanıtım story\'leri.',
 lead='İnsanlar bir işletmeyi artık fotoğraftan çok videodan tanıyor. Kısa, net ve ilk saniyede dikkat çeken bir video; uzun bir açıklamadan daha çok müşteri getiriyor. Bursa\'da işletmene gelip çekiyor, sosyal medya ve reklam için kurguluyoruz.',
 body='''
<div class="kw"><span>Tanıtım videosu Bursa</span><span>Reels çekimi</span><span>Kampanya videosu</span><span>Video kurgu</span></div>
<h2 id="tur">Hangi videolar?</h2>
<ul>
<li><b>Reels ve TikTok:</b> Tek konuya odaklı, 15–40 saniyelik dikey videolar.</li>
<li><b>Kampanya videoları:</b> Reklamda kullanılmak üzere net bir teklif anlatan kısa videolar.</li>
<li><b>Tanıtım videosu:</b> İşletmeyi, ekibi ve mekânı anlatan web sitesi ve profil videosu.</li>
<li><b>Önce/sonra ve süreç videoları:</b> Kuaför, güzellik, tadilat gibi işlerde en çok izlenen format.</li>
</ul>
<h2 id="nasil">Nasıl ilerliyoruz?</h2>
<p>Çekimden önce kısa bir senaryo hazırlıyoruz: ilk saniyede ne görünecek, video hangi soruya cevap verecek, sonunda izleyici ne yapacak? Çekimi işletmende yapıp altyazı, müzik ve kapak görseliyle teslim ediyoruz. Her videoyu izleyici gözüyle kontrol ediyoruz: sonuna kadar izlenir mi, kaydedilir mi, mesaj getirir mi?</p>
''',
 faq=[('Çekim ne kadar sürer?','Birkaç kısa video için işletmende genelde birkaç saatlik bir çekim yeterli oluyor.'),
      ('Videoda benim görünmem gerekiyor mu?','Gerekmiyor ama işletme sahibinin ya da ekibin göründüğü videolar genelde daha çok güven veriyor. Kamera karşısında rahat etmen için yönlendiriyoruz.'),
      ('Müzik telif sorunu olur mu?','Platformların lisanslı müzik kütüphanelerini ya da telifsiz müzikleri kullanıyoruz.')],
 cta='İşletmen için video fikri ister misin?',ctap='Sektörünü yaz; işine uygun 3 video fikrini ücretsiz gönderelim.',
 rel=['sosyal-medya-yonetimi-bursa','reklam-yonetimi-bursa','bursa-web-tasarim','ozel-yazilim-bursa'])

P(slug='ozel-yazilim-bursa',cat='Yazılım',img='yazilim',stype='Özel yazılım geliştirme',
 title='Bursa Özel Yazılım · Randevu, Stok ve Müşteri Takip Sistemi | Dijital Duran',
 h1='İşletmeye özel yazılım',
 desc='Bursa\'da işletmelere özel randevu sistemi, müşteri takibi, stok, prim ve gelir-gider paneli. Excel ve defterde kaybolan işleri telefondan yönetilen sade bir panele taşıyoruz.',
 alt='Randevu, müşteri, stok ve gelir-gider menüleri olan bir işletme yönetim paneli (temsili görsel)',
 cap='Temsili görsel. Her panel işletmenin kendi iş akışına göre tasarlanıyor.',
 lead='Randevular deftere, stok Excel\'e, prim hesabı hesap makinesine dağılmışsa her ay saatler kayboluyor ve hata kaçınılmaz. Hazır programlar ise ya çok karmaşık ya da işine tam uymuyor. Biz işletmenin kendi akışına göre sade paneller yapıyoruz.',
 body='''
<div class="kw"><span>Randevu sistemi</span><span>Stok takip programı</span><span>Müşteri takip</span><span>Prim hesaplama</span></div>
<h2 id="ornek">Neler yapılabilir?</h2>
<ul>
<li><b>Randevu sistemi:</b> Personel bazlı takvim, hatırlatma, müşteri geçmişi.</li>
<li><b>Müşteri ve prim takibi:</b> Hangi personel hangi işi yaptı, ay sonu primi otomatik.</li>
<li><b>Stok takibi:</b> Barkod ya da seri numarası ile giriş-çıkış, birden fazla şube.</li>
<li><b>Gelir-gider kasası:</b> Rol bazlı erişim, günlük kasa, aylık özet.</li>
<li><b>Teklif ve sipariş takibi:</b> Müşteriye teklif hazırlama ve siparişin durumunu izleme.</li>
</ul>
<h2 id="nasil">Nasıl çalışıyoruz?</h2>
<p>Önce bir gün işletmenin nasıl çalıştığını izliyoruz. Sonra sadece gerçekten kullanılacak ekranları tasarlıyoruz. İlk sürüm kısa sürede teslim ediliyor, kullandıkça birlikte geliştiriyoruz. Panel telefondan ve bilgisayardan açılıyor, kurulum gerektirmiyor.</p>
''',
 faq=[('Hazır programlardan farkı ne?','Sadece senin kullandığın özellikler var; ekip öğrenmekte zorlanmıyor ve iş akışın programa göre değil, program iş akışına göre şekilleniyor.'),
      ('Verilerim güvende mi?','Veriler bulutta, yetki bazlı erişimle tutuluyor; kimin neyi görebileceğini sen belirliyorsun.'),
      ('Fiyatı nasıl belirleniyor?','Ekran ve özellik sayısına göre. İhtiyacı konuştuktan sonra yazılı teklif veriyoruz.')],
 cta='Hangi işin seni en çok yoruyor?',ctap='Yaz, nasıl bir panelle çözülebileceğini kısaca anlatalım.',
 rel=['bursa-web-tasarim','e-ticaret-sitesi-bursa','sosyal-medya-yonetimi-bursa','video-cekim-bursa'])

# ---------- SEKTÖR ----------
def sector(slug,img,name,h1,title,desc,lead,needs,extra,faq,rel):
    body='<div class="kw">'+''.join(f'<span>{k}</span>' for k in extra['kw'])+'</div>'+f'''
<h2 id="neden">{html.escape(extra['why_t'])}</h2>
<p>{extra['why']}</p>
<h2 id="icerik">Sitede neler olmalı?</h2>
<ul>{''.join(f"<li><b>{a}</b> {b}</li>" for a,b in needs)}</ul>
<div class="note"><b>Örnek tasarım</b>Yukarıdaki görsel, {name} için hazırladığımız örnek bir tasarım. İşletmen için de adın, saatlerin ve hizmetlerinle kişiye özel bir örneği ücretsiz hazırlayıp WhatsApp\'tan gönderiyoruz.</div>
<h2 id="google">Google\'da bulunmak</h2>
<p>{extra['google']}</p>'''
    P(slug=slug,cat='Sektörler',img=img,stype='Web tasarım',title=title,h1=h1,desc=desc,lead=lead,body=body,steps=STEPS_WEB,faq=faq,rel=rel,
      alt=f'{name} için örnek web sitesi tasarımının laptop ve telefon görünümü',cap=f'Örnek tasarım: {name} için hazırlanmış tanıtım sitesi. İsim ve bilgiler temsilidir.',
      wa=f'Merhaba Duran, {name.lower()} için örnek site istiyorum.')

sector('kuafor-web-sitesi','kuafor','kuaför salonları','Kuaför web sitesi','Kuaför Web Sitesi · Bayan Kuaförü ve Saç Salonu Sitesi | Dijital Duran',
 'Kuaför ve bayan kuaförleri için web sitesi: online randevu, hizmet ve fiyat listesi, öncesi-sonrası galeri, Google Haritalar. Bursa\'dan ücretsiz örnek tasarım.',
 'Kuaför seçerken insanlar önce çalışmalarına, sonra yorumlarına bakıyor. Instagram çalışmaları gösteriyor ama hizmetleri, fiyat aralığını, saatleri ve randevuyu tek yerde toplayamıyor. İyi bir kuaför sitesi bunları tek ekranda veriyor.',
 [('Randevu butonu:','WhatsApp\'tan hazır mesajla ya da online takvimle.'),('Hizmetler ve fiyat aralığı:','Kesim, renk, keratin, gelin saçı gibi hizmetler ayrı ayrı.'),('Öncesi/sonrası galeri:','En güçlü satış aracı.'),('Ekip:','Kimin hangi işte uzman olduğu.'),('Yorumlar ve harita:','Google puanı ve tek dokunuşla yol tarifi.')],
 dict(kw=['Kuaför sitesi','Bayan kuaförü web sitesi','Saç salonu sitesi','Online randevu'],why_t='Kuaförlerin web sitesine neden ihtiyacı var?',
  why='Yeni bir mahalleye taşınan ya da özel gün için kuaför arayan kişi "Nilüfer kuaför", "Bursa balayaj" gibi aramalar yapıyor. Google bu aramalarda harita profillerini ve web sitelerini öne çıkarıyor. Sitesi olan salon hem daha profesyonel görünüyor hem de aynı soruları DM\'de tekrar tekrar cevaplamaktan kurtuluyor.',
  google='Her hizmet için açıklayıcı başlıklar (örneğin "Nilüfer\'de balayaj"), Google İşletme Profili ile tutarlı adres ve saatler, gerçek fotoğraflar ve düzenli yorumlar kuaförlerin aramada çıkmasını sağlayan temel adımlar.'),
 [('Kuaför sitesinde online randevu olur mu?','Evet. En basit hali hazır mesajlı WhatsApp butonu; istenirse personel bazlı online randevu takvimi de kurulabiliyor.'),('Fiyatları sitede yazmalı mıyım?','Kesin fiyat yerine "başlayan fiyat" ya da aralık yazmak hem müşteriyi aydınlatıyor hem de esneklik bırakıyor.'),('Instagram galerimi siteye bağlayabilir miyiz?','Evet, sitede Instagram\'a yönlendiren bir galeri alanı kurulabiliyor.')],
 ['berber-web-sitesi','guzellik-salonu-web-sitesi','sosyal-medya-yonetimi-bursa','web-sitesi-fiyatlari'])

sector('berber-web-sitesi','berber','berber ve erkek kuaförleri','Berber web sitesi','Berber Web Sitesi · Erkek Kuaförü ve Barber Shop Sitesi | Dijital Duran',
 'Berber ve erkek kuaförleri için web sitesi: WhatsApp randevu, hizmetler, çalışma saatleri, galeri ve harita. Barber shop\'lar için koyu, şık tasarımlar. Bursa\'dan ücretsiz örnek.',
 'Erkek müşteri hızlı karar veriyor: yakın mı, açık mı, sıra var mı, randevu alabilir miyim? Bu dört sorunun cevabını tek ekranda veren bir site, telefonu açmadan müşteriyi koltuğa getiriyor.',
 [('Açık/kapalı ve saatler:','Özellikle akşam geç saate kadar açık berberler için önemli.'),('WhatsApp randevu:','Tek dokunuşla hazır mesaj.'),('Hizmetler:','Saç, sakal, çocuk tıraşı, bakım.'),('Galeri:','Kesim örnekleri.'),('Yol tarifi:','Harita butonu ve park bilgisi.')],
 dict(kw=['Berber sitesi','Barber shop web sitesi','Erkek kuaförü','Sakal tasarımı'],why_t='Berberin web sitesi olur mu?',
  why='"Yakınımda berber" en sık yapılan yerel aramalardan biri. Bu aramada harita profili ve sitesi olan, yorumları güçlü berberler öne çıkıyor. Site ayrıca randevu sistemiyle sıra beklemeyi azaltıyor ve barber shop\'un tarzını Instagram\'dan daha derli toplu anlatıyor.',
  google='Google İşletme Profilinde doğru kategori ("Berber" ya da "Erkek kuaförü"), açık-kapalı saatlerin güncel tutulması ve sitede aynı bilgilerin bulunması yerel aramalarda görünürlüğü artırıyor.'),
 [('Berber için site pahalı mı?','Tek sayfalık bir tanıtım sitesi çoğu berber için yeterli; fiyatlar sayfamızda başlangıç fiyatını görebilirsin.'),('Sıra sistemi kurulabilir mi?','Evet, basit bir online randevu ya da sıra alma sistemi eklenebiliyor.')],
 ['kuafor-web-sitesi','guzellik-salonu-web-sitesi','video-cekim-bursa','web-sitesi-fiyatlari'])

sector('guzellik-salonu-web-sitesi','guzellik','güzellik salonları','Güzellik salonu web sitesi','Güzellik Salonu Web Sitesi · Nail Art, Kirpik ve Cilt Bakım | Dijital Duran',
 'Güzellik salonu, tırnak stüdyosu, kirpik ve kaş uzmanları için web sitesi: hizmetler, fiyat aralığı, galeri, hijyen bilgisi ve WhatsApp randevu. Bursa\'dan ücretsiz örnek tasarım.',
 'Tırnak, kirpik ya da cilt bakımı için salon seçen kişi iki şeye bakıyor: işin kalitesi ve hijyen. Bunları göstermenin en güçlü yolu düzenli bir galeri ve net anlatılmış hizmetler. Güzel bir site salonun özenini ilk saniyede hissettiriyor.',
 [('Hizmet menüsü:','Kalıcı oje, protez tırnak, kirpik lifting, kaş tasarımı gibi hizmetler ve süreleri.'),('Galeri:','Model ve renk örnekleri.'),('Hijyen bilgisi:','Sterilizasyon ve kullanılan ürünler.'),('WhatsApp randevu:','Model fotoğrafıyla birlikte mesaj atılabilmesi.'),('Konum ve saatler:','Harita ve yol tarifi.')],
 dict(kw=['Güzellik salonu sitesi','Nail art','Kirpik ve kaş','Cilt bakım salonu'],why_t='Güzellik salonları için site neden önemli?',
  why='Güzellik hizmetlerinde müşteri çoğu zaman yeni bir salonu denemeden önce araştırıyor. Google\'da "Nilüfer protez tırnak" ya da "Bursa kirpik lifting" diye aratan kişi düzenli bir site ve iyi yorumlar gördüğünde güveniyor. Site ayrıca sık sorulan fiyat ve süre sorularını DM\'den alıp tek sayfada topluyor.',
  google='Her ana hizmet için ayrı başlık ve açıklama, gerçek çalışma fotoğrafları ve Google profilinde düzenli yorum toplamak güzellik salonlarının yerel aramalarda görünmesini sağlıyor.'),
 [('Fiyat listesi koymak doğru mu?','Aralık ya da "başlayan fiyat" yazmak, kararsız müşterinin mesaj atma eşiğini düşürüyor.'),('Instagram yeterli değil mi?','Instagram vitrin; site ise Google\'da bulunmanı ve bilgilerin düzenli durmasını sağlıyor. İkisi birlikte en iyi sonucu veriyor.')],
 ['kuafor-web-sitesi','sosyal-medya-yonetimi-bursa','reklam-yonetimi-bursa','web-sitesi-fiyatlari'])

sector('veteriner-web-sitesi','veteriner','veteriner klinikleri','Veteriner web sitesi','Veteriner Kliniği Web Sitesi · Pet Otel ve Acil İletişim | Dijital Duran',
 'Veteriner klinikleri için web sitesi: hizmetler, aşı takibi, pet otel, çalışma saatleri, tek dokunuşla arama ve yol tarifi. Bursa\'dan ücretsiz örnek tasarım.',
 'Hayvanı rahatsızlanan kişi panik halinde telefonuna sarılıyor. O anda ihtiyacı olan şey saatler, telefon numarası ve yol tarifi; hepsi tek dokunuş uzaklıkta. Veteriner sitesi önce bu ihtiyaca, sonra da düzenli bakım müşterisine hizmet ediyor.',
 [('Tek dokunuşla arama:','Her ekranda görünen arama butonu.'),('Çalışma saatleri ve acil durum bilgisi:','Hangi saatlerde açık olunduğu net.'),('Hizmetler:','Muayene, aşı, cerrahi, diş, pet otel.'),('Ekip:','Hekimlerin tanıtımı güven veriyor.'),('Harita ve otopark:','Kliniğe kolay ulaşım.')],
 dict(kw=['Veteriner sitesi','Veteriner kliniği','Pet otel','Hayvan hastanesi'],why_t='Veteriner kliniğinin web sitesi neden önemli?',
  why='"Nilüfer veteriner", "Bursa nöbetçi veteriner" gibi aramalar ihtiyaç anında yapılıyor ve kişi en hızlı ulaşabileceği kliniği seçiyor. Sitesi olan, saatleri ve numarası net görünen klinik bu kritik anda öne çıkıyor. Aşı takvimi ve pet otel gibi düzenli hizmetler de sitede anlatıldığında sadık müşteriye dönüşüyor.',
  google='Google İşletme Profilinde doğru kategori, güncel saatler ve özel gün saatleri; sitede her hizmet için ayrı bölüm ve aynı iletişim bilgileri veterinerlerin yerel aramalarda bulunmasını sağlıyor.'),
 [('Sitede randevu alınabilir mi?','Evet, WhatsApp ya da online randevu formu eklenebiliyor.'),('Pet otel için ayrı sayfa gerekir mi?','Pet otel ayrı bir arama konusu olduğu için kendi bölümü ya da sayfası olması aramada bulunmayı kolaylaştırıyor.')],
 ['diyetisyen-web-sitesi','google-haritalar-seo-bursa','nilufer-web-tasarim','web-sitesi-fiyatlari'])

sector('diyetisyen-web-sitesi','diyetisyen','diyetisyenler','Diyetisyen web sitesi','Diyetisyen Web Sitesi · Online Diyet ve Randevu | Dijital Duran',
 'Diyetisyenler için web sitesi: hakkımda, programlar, online danışmanlık, randevu ve blog. Danışan kazandıran, güven veren sade tasarımlar. Bursa\'dan ücretsiz örnek tasarım.',
 'Danışan bir diyetisyenle çalışmaya başlamadan önce onu tanımak istiyor: eğitimi, yaklaşımı, programları ve çalışma şekli. Instagram bunun bir kısmını anlatıyor ama düzenli bir site güveni çok daha hızlı kuruyor.',
 [('Hakkımda:','Eğitim, uzmanlık alanları ve yaklaşım.'),('Programlar:','Kilo yönetimi, sporcu beslenmesi, online diyet gibi programlar.'),('Online danışmanlık:','Görüntülü görüşmeyle nasıl çalışıldığı.'),('Randevu:','WhatsApp ya da form.'),('Blog:','Google\'da bulunmayı sağlayan yazılar.')],
 dict(kw=['Diyetisyen sitesi','Online diyet','Beslenme danışmanlığı','Diyetisyen randevu'],why_t='Diyetisyenler neden web sitesi kullanmalı?',
  why='Diyetisyen seçimi araştırılarak verilen bir karar. "Bursa diyetisyen", "online diyetisyen" gibi aramalarda sitesi ve içerikleri olan uzmanlar öne çıkıyor. Online danışmanlıkla Bursa dışından danışan almak isteyen diyetisyenler için site neredeyse zorunlu.',
  google='Beslenme üzerine düzenli blog yazıları, her program için ayrı başlık ve Google İşletme Profili diyetisyenlerin aramada görünmesini güçlendiriyor. Sağlık içeriklerinde doğru ve kaynaklı bilgi vermek de güven için önemli.'),
 [('Online diyet için sitede ödeme alınabilir mi?','Evet, ödeme altyapısı eklenebiliyor; ancak birçok diyetisyen ön görüşme sonrası ödeme almayı tercih ediyor.'),('Blog yazılarını kim yazacak?','Uzmanlık gerektiren içerikleri senin bilgilerinle birlikte hazırlıyoruz; son onay her zaman sende.')],
 ['veteriner-web-sitesi','sosyal-medya-yonetimi-bursa','bursa-web-tasarim','web-sitesi-fiyatlari'])


# ---------- İLÇELER ----------
def ilce(slug,img,ad,title,desc,lead,why,sectors,mahalle,faq,rel,cap):
    body=f'''<div class="kw"><span>{ad} web tasarım</span><span>{ad} web sitesi</span><span>{ad} dijital ajans</span><span>{ad} sosyal medya</span></div>
<h2 id="isletmeler">{ad}\'daki işletmeler için dijital</h2>
<p>{why}</p>
<h2 id="sektor">{ad}\'da en çok çalıştığımız işler</h2>
<ul>{''.join(f"<li><b>{a}</b> {b}</li>" for a,b in sectors)}</ul>
<h2 id="hizmet">Neler yapıyoruz?</h2>
<p>Web sitesi ve e-ticaret, Google İşletme Profili ve yerel SEO, Instagram yönetimi, Meta ve Google reklamları, işletmede fotoğraf ve video çekimi. İhtiyacın olan parçayı seçiyorsun, gerisini tek elden yürütüyoruz.</p>
<div class="note"><b>Ücretsiz örnek</b>İşletmenin adını yaz; {ad}\'daki işletmen için tek sayfalık bir örnek siteyi hazırlayıp linkini WhatsApp\'tan gönderelim. Beğenmezsen hiçbir yükümlülüğün yok.</div>
<h2 id="bolge">Hizmet verdiğimiz bölgeler</h2>
<p>{mahalle} Ofisimiz Nilüfer 23 Nisan Mahallesi\'nde; {ad}\'daki işletmelere gelip yüz yüze görüşüyor, gerekirse çekimi aynı gün yapıyoruz.</p>'''
    P(slug=slug,cat='Bölgeler',img=img,stype='Web tasarım',title=title,h1=f'{ad} web tasarım',desc=desc,lead=lead,body=body,steps=STEPS_WEB,faq=faq,rel=rel,
      alt=f'{ad} işletmeleri için web sitesi örneklerinin laptop ve telefon görünümü',cap=cap,wa=f'Merhaba Duran, {ad}\'daki işletmem için web sitesi hakkında bilgi almak istiyorum.')

FQ=lambda ad:[(f'{ad}\'a gelip görüşebilir misiniz?',f'Evet. {ad}\'daki işletmelere gelip yüz yüze görüşüyoruz; uzak bir konumdaysan ilk görüşmeyi telefonla ya da görüntülü yapabiliyoruz.'),
              ('Web sitesi fiyatları ne kadar?','Tanıtım siteleri 5.000 TL\'den başlıyor. Kurumsal site ve e-ticaret için ihtiyacı konuştuktan sonra yazılı teklif veriyoruz.'),
              ('Sadece Instagram ya da reklam hizmeti alabilir miyim?','Evet. Web sitesi olmadan da sosyal medya yönetimi, reklam ve Google Haritalar hizmetlerini ayrı ayrı alabilirsin.')]

ilce('osmangazi-web-tasarim','osmangazi','Osmangazi','Osmangazi Web Tasarım · Osmangazi\'de Web Sitesi Yaptırma | Dijital Duran',
 'Osmangazi, Bursa\'da web tasarım ve dijital ajans hizmeti. Çarşı esnafı, mağazalar, klinikler ve ofisler için mobil uyumlu web sitesi, Google Haritalar ve sosyal medya.',
 'Osmangazi Bursa\'nın ticaret merkezi: Kapalıçarşı\'dan Altıparmak\'a, Heykel\'den Demirtaş\'a binlerce dükkân, mağaza ve ofis. Bu yoğunlukta fark edilmenin yolu, müşteri seni aradığında Google\'da düzgün bir sitenle karşısına çıkmak.',
 'Osmangazi\'de rekabet sokak sokak. Aynı caddede onlarca benzer dükkân olduğu için müşteri çoğu zaman telefonundan karşılaştırıp karar veriyor. Saatlerini, ürünlerini ve konumunu net gösteren bir web sitesi ve güncel bir Google profili seni bu karşılaştırmada öne taşıyor. Toptan ve perakende satış yapan işletmeler için e-ticaret, Bursa dışına satış kapısını da açıyor.',
 [('Çarşı ve mağazalar:','Ürün tanıtımı, katalog ve e-ticaret siteleri.'),('Klinik ve ofisler:','Güven veren kurumsal siteler ve randevu.'),('Kuaför ve güzellik:','Randevu odaklı tanıtım siteleri ve Instagram.'),('Restoran ve kafeler:','Menü, rezervasyon ve Google Haritalar.')],
 'Altıparmak, Heykel, Çekirge, Demirtaş, Hamitler, Panayır, Soğanlı, Kükürtlü, Bağlarbaşı ve Osmangazi\'nin tüm mahalleleri.',
 FQ('Osmangazi'),['bursa-web-tasarim','e-ticaret-sitesi-bursa','google-haritalar-seo-bursa','nilufer-web-tasarim'],'Dijital Duran işlerinden: Nam Arch. ve Kuaförmarketi.')

ilce('yildirim-web-tasarim','yildirim','Yıldırım','Yıldırım Web Tasarım · Yıldırım\'da Web Sitesi Yaptırma | Dijital Duran',
 'Yıldırım, Bursa\'da web tasarım ve dijital ajans. Mahalle esnafı, sanayi ve üretim firmaları, servisler ve mağazalar için web sitesi, Google Haritalar ve reklam.',
 'Yıldırım\'da işletmelerin çoğu yıllardır aynı mahallede, müşterisini tanıyarak çalışıyor. Ama yeni müşteri artık kapıdan değil, Google\'dan geliyor. Yıldırım\'daki esnaf ve üretim firmaları için sade, hızlı ve bulunabilir siteler yapıyoruz.',
 'Setbaşı\'ndan Yiğitler\'e, Davutkadı\'dan Millet\'e kadar Yıldırım\'da hem mahalle esnafı hem de sanayi ve üretim yoğun. Mahalle esnafı için en önemli şey Google Haritalar\'da doğru görünmek; üretim firmaları içinse ürünlerini ve kapasitesini anlatan, teklif istenebilen kurumsal bir site. İkisinde de ilk adım, işletmeyi arayan kişinin onu kolayca bulması.',
 [('Sanayi ve üretim:','Ürün ve kapasite anlatan kurumsal siteler, teklif formu.'),('Oto servis ve ustalar:','Randevu ve konum odaklı tanıtım siteleri.'),('Mahalle esnafı:','Google İşletme Profili kurulumu ve düzenlemesi.'),('Mağazalar:','Instagram ve yerel reklamlar.')],
 'Setbaşı, Yiğitler, Davutkadı, Millet, Değirmenönü, Mimar Sinan, Arabayatağı, Duaçınarı ve Yıldırım\'ın tüm mahalleleri.',
 FQ('Yıldırım'),['ozel-yazilim-bursa','oto-servis-web-sitesi','google-haritalar-seo-bursa','bursa-web-tasarim'],'Dijital Duran işlerinden: Hesaplarsın ve Nam Arch.')

ilce('mudanya-web-tasarim','mudanya','Mudanya','Mudanya Web Tasarım · Restoran, Otel ve Kafe Siteleri | Dijital Duran',
 'Mudanya\'da web tasarım ve dijital ajans: restoran, kafe, otel, pansiyon ve sahil işletmeleri için menü, rezervasyon, Google Haritalar ve Instagram yönetimi.',
 'Mudanya\'ya gelen çoğu kişi nereye oturacağına, nerede yiyeceğine ve nerede kalacağına yoldayken telefonundan karar veriyor. Haritada görünen, menüsü ve fotoğrafları net olan işletme masayı dolduruyor.',
 'Mudanya\'da işletmelerin büyük kısmı sahil, turizm ve hafta sonu ziyaretçisine dayanıyor. Bu müşteri bölgeyi tanımıyor; "Mudanya balık restoranı", "Mudanya kahvaltı" ya da "Mudanya otel" diye arıyor. Google Haritalar\'da güçlü bir profil, güncel menü ve fotoğraflar, rezervasyonu tek dokunuşa indiren bir site bu ziyaretçiyi senin masana getiriyor. Sezona göre değişen saat ve menüleri güncel tutmak da en az site kadar önemli.',
 [('Restoran ve kafeler:','Menü, fotoğraf, rezervasyon ve harita.'),('Otel ve pansiyonlar:','Oda tanıtımı, WhatsApp rezervasyonu, çok dilli sayfa.'),('Sahil işletmeleri:','Instagram yönetimi ve Reels çekimi.'),('Yerel üreticiler:','Zeytin, zeytinyağı ve yöresel ürünler için e-ticaret.')],
 'Mudanya merkez, Güzelyalı, Tirilye, Kumyaka, Yalıçiftlik, Ömerbey ve çevresi.',
 FQ('Mudanya'),['restoran-kafe-web-sitesi','google-haritalar-seo-bursa','sosyal-medya-yonetimi-bursa','video-cekim-bursa'],'Örnek tasarım: Mudanya\'da bir kafe-restoran için tanıtım sitesi. İsim ve bilgiler temsilidir.')

ilce('inegol-web-tasarim','inegol','İnegöl','İnegöl Web Tasarım · Mobilya ve E-ticaret Siteleri | Dijital Duran',
 'İnegöl\'de web tasarım ve dijital ajans: mobilya üreticileri ve mağazaları için katalog ve e-ticaret siteleri, Google reklamları, Instagram ve ürün çekimi.',
 'İnegöl\'ün adı mobilyayla anılıyor ve mobilya artık büyük ölçüde internetten araştırılarak alınıyor. Ürününü düzgün gösteren, Türkiye\'nin her yerinden sipariş alabilen bir site İnegöl\'deki üretici ve mağazalar için en güçlü vitrin.',
 'İnegöl\'de üretim güçlü ama dijital vitrin çoğu zaman zayıf kalıyor: ürünler WhatsApp\'tan fotoğrafla gönderiliyor, katalog PDF\'lerde kayboluyor. Ürünleri kategori kategori gösteren bir katalog sitesi ya da e-ticaret, Instagram ve Google reklamlarıyla birleşince İnegöl dışından gelen talebi düzenli hale getiriyor. Mağazalar için de "İnegöl mobilya" aramalarında haritada görünmek kritik.',
 [('Mobilya üreticileri:','Katalog siteleri, bayi ve teklif formları.'),('Mobilya mağazaları:','E-ticaret, Instagram ve Meta reklamları.'),('Ürün çekimi:','Site ve reklam için fotoğraf ve video.'),('Teklif ve sipariş takibi:','Mağazaya özel teklif ve sipariş paneli.')],
 'İnegöl merkez, sanayi bölgeleri, Cerrah, Mahmudiye, Yeni Mahalle ve çevresi.',
 FQ('İnegöl'),['e-ticaret-sitesi-bursa','reklam-yonetimi-bursa','ozel-yazilim-bursa','video-cekim-bursa'],'Dijital Duran işlerinden: Kuaförmarketi ve Saç Ürünleri e-ticaret siteleri.')

ilce('gemlik-web-tasarim','gemlik','Gemlik','Gemlik Web Tasarım · Gemlik\'te Web Sitesi Yaptırma | Dijital Duran',
 'Gemlik\'te web tasarım ve dijital ajans: zeytin ve zeytinyağı üreticileri için e-ticaret, sahil restoranları, liman ve lojistik firmaları için kurumsal siteler.',
 'Gemlik zeytiniyle bilinen bir marka ama bu markadan en çok yararlanan, ürününü internetten satabilen üretici. Sahil işletmeleri ve liman çevresindeki firmalar için de görünür olmak artık Google\'da başlıyor.',
 'Gemlik\'te üç farklı işletme profili öne çıkıyor: zeytin ve zeytinyağı üreticileri, sahildeki restoran ve kafeler, liman ve lojistik çevresindeki firmalar. Üreticiler için doğrudan satış yapan bir e-ticaret sitesi aracıyı azaltıyor; restoranlar için harita ve menü; lojistik firmaları için ise güven veren, hizmetleri net anlatan kurumsal bir site.',
 [('Zeytin ve zeytinyağı:','E-ticaret siteleri ve ürün çekimi.'),('Restoran ve kafeler:','Menü, rezervasyon ve Google Haritalar.'),('Lojistik ve liman firmaları:','Kurumsal siteler ve teklif formları.'),('Yerel esnaf:','Google İşletme Profili ve Instagram.')],
 'Gemlik merkez, Kumla, Kurşunlu, Umurbey, Narlı ve çevresi.',
 FQ('Gemlik'),['e-ticaret-sitesi-bursa','restoran-kafe-web-sitesi','bursa-web-tasarim','google-haritalar-seo-bursa'],'Dijital Duran işlerinden: Saç Ürünleri ve Hesaplarsın.')

# ---------- YENİ SEKTÖRLER ----------
sector('dis-klinigi-web-sitesi','dis','diş klinikleri','Diş kliniği web sitesi','Diş Kliniği Web Sitesi · Diş Hekimi Sitesi ve Randevu | Dijital Duran',
 'Diş klinikleri ve diş hekimleri için web sitesi: tedaviler, hekim kadrosu, online randevu ve Google Haritalar. Sağlık reklam kurallarına uygun, güven veren tasarım. Bursa\'dan ücretsiz örnek.',
 'Diş hekimi seçimi güvene dayanıyor. Hasta kliniği aramadan önce hekimleri, tedavileri ve kliniğin nasıl bir yer olduğunu görmek istiyor. Sade ve güven veren bir site bu ilk adımı kolaylaştırıyor.',
 [('Tedaviler:','İmplant, ortodonti, kanal tedavisi, estetik diş hekimliği gibi tedavilerin sade anlatımı.'),('Hekim kadrosu:','Hekimlerin eğitim ve uzmanlıkları.'),('Online randevu:','WhatsApp ya da randevu formu.'),('Klinik:','Gerçek klinik fotoğrafları ve hijyen bilgisi.'),('Ulaşım:','Harita, otopark ve çalışma saatleri.')],
 dict(kw=['Diş kliniği sitesi','Diş hekimi web sitesi','İmplant','Online randevu'],why_t='Diş klinikleri için site neden önemli?',
  why='"Bursa implant", "Nilüfer diş hekimi", "ortodonti fiyatları" gibi aramalar araştırma aşamasında yapılıyor ve hasta birkaç klinik arasında karşılaştırma yapıyor. Düzenli bir site, hekimlerin tanıtımı ve tedavilerin anlaşılır anlatımı bu karşılaştırmada güven veriyor. Sağlık alanında tanıtım ve reklamla ilgili yasal sınırlamalar olduğu için içerikleri abartıdan uzak, bilgilendirici şekilde hazırlıyoruz.',
  google='Her ana tedavi için ayrı ve bilgilendirici bölümler, Google İşletme Profilinde güncel saatler ve gerçek yorumlar, hekim bilgilerinin net olması klinikleri yerel aramalarda öne çıkarıyor.'),
 [('Sitede fiyat yazabilir miyiz?','Sağlık hizmetlerinde fiyat ve tanıtımla ilgili mevzuat bulunuyor; fiyat yazmak yerine muayene sonrası bilgilendirme yapmayı öneriyoruz. İçeriklerin mevzuata uygunluğunu klinikle birlikte kontrol ediyoruz.'),('Önce/sonra fotoğrafı kullanabilir miyiz?','Sağlık alanındaki tanıtım kuralları nedeniyle önce/sonra görselleri konusunda dikkatli olmak gerekiyor; bunun yerine klinik, ekip ve süreç anlatımını öne çıkarıyoruz.')],
 ['veteriner-web-sitesi','diyetisyen-web-sitesi','google-haritalar-seo-bursa','web-sitesi-fiyatlari'])

sector('avukat-web-sitesi','avukat','hukuk büroları','Avukat web sitesi','Avukat Web Sitesi · Hukuk Bürosu Sitesi | Dijital Duran',
 'Avukatlar ve hukuk büroları için web sitesi: çalışma alanları, avukat profilleri, makaleler ve iletişim. Meslek kurallarına uygun, sade ve kurumsal tasarım. Bursa\'dan ücretsiz örnek.',
 'Avukat arayan kişi genelde zor bir süreçten geçiyor ve güvenebileceği birini arıyor. Hukuk bürosu sitesinin işi reklam yapmak değil; büroyu, çalışma alanlarını ve avukatları sade ve güvenilir şekilde tanıtmak.',
 [('Çalışma alanları:','Aile, iş, ticaret, ceza, gayrimenkul gibi alanların ayrı ayrı anlatımı.'),('Avukat profilleri:','Eğitim, baro sicil bilgisi ve uzmanlıklar.'),('Makaleler:','Sık sorulan hukuki konularda bilgilendirici yazılar.'),('İletişim:','Ön görüşme için randevu, adres ve harita.'),('Gizlilik:','KVKK aydınlatma metni ve güvenli iletişim formu.')],
 dict(kw=['Avukat sitesi','Hukuk bürosu web sitesi','Bursa avukat','Arabuluculuk'],why_t='Avukatlar web sitesi kullanabilir mi?',
  why='Avukatlık meslek kuralları reklamı sınırlıyor ama bilgilendirici bir web sitesi bu kuralların içinde kalarak büroyu tanıtmanın en doğru yolu. "Bursa boşanma avukatı", "işçi alacağı" gibi aramalar yapan kişi; çalışma alanlarını ve avukatları açıkça anlatan, bilgilendirici makaleleri olan bir büroya güveniyor. İçerikleri abartı, iddia ve yönlendirmeden uzak tutuyoruz.',
  google='Her çalışma alanı için ayrı ve bilgilendirici sayfa, düzenli hukuki makaleler ve Google İşletme Profilinde doğru bilgiler hukuk bürolarının aramada bulunmasını sağlıyor.'),
 [('Sitede reklam yasağı sorun olur mu?','Site tanıtım ve bilgilendirme amacıyla, meslek kurallarına uygun şekilde hazırlanıyor; "en iyi", "kesin sonuç" gibi ifadeler kullanılmıyor. İçerikleri büroyla birlikte kontrol ediyoruz.'),('Makaleleri kim yazacak?','Hukuki içerikleri avukatın bilgisi ve onayıyla hazırlıyoruz; son kontrol her zaman büroda.')],
 ['bursa-web-tasarim','google-haritalar-seo-bursa','osmangazi-web-tasarim','web-sitesi-fiyatlari'])

sector('restoran-kafe-web-sitesi','restoran','restoran ve kafeler','Restoran ve kafe web sitesi','Restoran ve Kafe Web Sitesi · Menü ve Rezervasyon | Dijital Duran',
 'Restoran ve kafeler için web sitesi: QR menü, rezervasyon, fotoğraf galerisi, Google Haritalar ve Instagram. Bursa\'dan ücretsiz örnek tasarım.',
 'Restoran seçimi çoğu zaman yolda, telefondan ve birkaç saniyede yapılıyor. Menüsü, fotoğrafları ve konumu net olan yer kazanıyor. Restoran sitesi bu birkaç saniyeye göre tasarlanmalı.',
 [('Menü:','Hem sitede hem masadaki QR kodla açılan, kolay güncellenen menü.'),('Fotoğraflar:','Yemekler ve mekândan gerçek fotoğraflar.'),('Rezervasyon:','WhatsApp ya da form ile.'),('Saatler ve konum:','Harita, otopark ve paket servis bilgisi.'),('Instagram:','Güncel paylaşımlara yönlendirme.')],
 dict(kw=['Restoran sitesi','Kafe web sitesi','QR menü','Rezervasyon'],why_t='Restoranların web sitesine ihtiyacı var mı?',
  why='Restoranlar için en önemli kanal Google Haritalar; ama haritadaki "web sitesi" butonuna basan kişi menüyü görmek istiyor. Menüsü PDF ya da eski bir fotoğraf olan yer müşteriyi kaybediyor. Kolay güncellenen bir menü sitesi, aynı zamanda masadaki QR menü olarak da kullanılıyor ve basılı menü maliyetini azaltıyor.',
  google='Google İşletme Profilinde menü bağlantısı, güncel saatler, bol fotoğraf ve yorumlara cevap vermek restoranları "yakınımda" aramalarında öne çıkarıyor.'),
 [('QR menüyü kendimiz güncelleyebilir miyiz?','Evet, fiyat ve ürün değişikliklerini kolayca yapabileceğin bir yapı kuruyoruz.'),('Paket servis platformlarına bağlanabilir mi?','Sitede Yemeksepeti, Getir gibi platformlardaki sayfana yönlendiren butonlar eklenebiliyor.')],
 ['mudanya-web-tasarim','google-haritalar-seo-bursa','video-cekim-bursa','sosyal-medya-yonetimi-bursa'])

sector('emlak-web-sitesi','emlak','emlak ofisleri','Emlak ofisi web sitesi','Emlak Ofisi Web Sitesi · Gayrimenkul Portföy Sitesi | Dijital Duran',
 'Emlak ofisleri ve gayrimenkul danışmanları için web sitesi: portföy ilanları, filtreleme, danışman profilleri, WhatsApp ve harita. Bursa\'dan ücretsiz örnek tasarım.',
 'İlan siteleri müşteri getiriyor ama müşteri orada senin değil, ilan sitesinin. Kendi portföy siten seni bir ilan numarasından çıkarıp güvenilir bir ofis olarak tanıtıyor.',
 [('Portföy:','Satılık ve kiralık ilanlar, fotoğraf galerisi ve detaylar.'),('Filtreleme:','Bölge, fiyat ve oda sayısına göre arama.'),('Danışmanlar:','Ekip ve iletişim bilgileri.'),('Değerleme talebi:','Evini satmak isteyenler için form.'),('WhatsApp:','Her ilanda ilan bilgisiyle hazır mesaj.')],
 dict(kw=['Emlak sitesi','Gayrimenkul web sitesi','Portföy sitesi','Emlak ofisi Bursa'],why_t='Emlak ofisleri neden kendi sitesine ihtiyaç duyuyor?',
  why='Evini satmak isteyen kişi emlakçı seçerken ofisin profesyonelliğine bakıyor. Kendi portföy sitesi olan, ilanları düzenli ve fotoğrafları kaliteli bir ofis, mal sahibine de alıcıya da güven veriyor. Ayrıca "Nilüfer satılık daire" gibi bölgesel aramalarda kendi sitenle de görünme şansın oluyor.',
  google='Bölge bazlı sayfalar (örneğin "Nilüfer satılık daire"), düzenli güncellenen ilanlar ve Google İşletme Profilinde güçlü yorumlar emlak ofislerinin yerel aramada görünmesini sağlıyor.'),
 [('İlan sitelerindeki ilanlarım siteye aktarılabilir mi?','İhtiyaca göre ilanlar elle ya da toplu şekilde eklenebiliyor; en uygun yöntemi portföy büyüklüğüne göre belirliyoruz.'),('İlanları kendim ekleyebilir miyim?','Evet, ilan eklemeyi kolayca yapabileceğin bir yönetim paneli kuruyoruz.')],
 ['nilufer-web-tasarim','reklam-yonetimi-bursa','ozel-yazilim-bursa','web-sitesi-fiyatlari'])

sector('spor-salonu-web-sitesi','spor','spor salonları','Spor salonu web sitesi','Spor Salonu Web Sitesi · Fitness ve Pilates Stüdyosu | Dijital Duran',
 'Spor salonları, fitness ve pilates stüdyoları için web sitesi: ders programı, üyelik paketleri, eğitmenler, ücretsiz deneme dersi formu. Bursa\'dan ücretsiz örnek tasarım.',
 'Spor salonuna başlama kararı genelde bir an\'lık motivasyonla veriliyor ve o an kaçırılmamalı. Ders programını, paketleri ve deneme dersini tek ekranda gösteren bir site o motivasyonu üyeliğe çeviriyor.',
 [('Ders programı:','Haftalık grup dersleri ve saatler.'),('Üyelik paketleri:','Aylık, 3 aylık ve PT paketleri.'),('Eğitmenler:','Eğitmen tanıtımları ve uzmanlıkları.'),('Deneme dersi:','Tek dokunuşla ücretsiz deneme talebi.'),('Salon:','Ekipman ve mekân fotoğrafları.')],
 dict(kw=['Spor salonu sitesi','Fitness web sitesi','Pilates stüdyosu','Deneme dersi'],why_t='Spor salonları için site neden önemli?',
  why='"Nilüfer spor salonu", "Bursa reformer pilates" aramaları ocak ayında ve yaz öncesinde patlıyor. Bu dönemlerde ders programı ve fiyat aralığı net görünen, deneme dersi alınabilen salonlar üye topluyor. Instagram motivasyonu yaratıyor, site ise kararı tamamlatıyor.',
  google='Google İşletme Profilinde doğru kategori ve güncel saatler, sitede her ders türü için ayrı bölüm ve gerçek salon fotoğrafları spor salonlarının yerel aramalarda öne çıkmasını sağlıyor.'),
 [('Online üyelik satışı yapılabilir mi?','Evet, ödeme altyapısıyla paket satışı eklenebiliyor; çoğu salon ise önce deneme dersiyle başlamayı tercih ediyor.'),('Ders programını kendimiz değiştirebilir miyiz?','Evet, programı kolayca güncelleyebileceğin bir yapı kuruyoruz.')],
 ['sosyal-medya-yonetimi-bursa','video-cekim-bursa','reklam-yonetimi-bursa','web-sitesi-fiyatlari'])

sector('oto-servis-web-sitesi','oto','oto servisler','Oto servis web sitesi','Oto Servis Web Sitesi · Oto Tamir ve Bakım Sitesi | Dijital Duran',
 'Oto servisler, tamirhaneler ve lastikçiler için web sitesi: hizmetler, randevu, çalışılan markalar, konum ve Google Haritalar. Bursa\'dan ücretsiz örnek tasarım.',
 'Aracı arıza yapan kişi en yakın ve güvenilir servisi arıyor; çoğu zaman da acil. Haritada görünen, hizmetlerini ve çalıştığı markaları net söyleyen servis telefonu ilk alıyor.',
 [('Hizmetler:','Periyodik bakım, mekanik, elektrik, kaporta, lastik.'),('Markalar:','Uzman olunan araç markaları.'),('Randevu:','WhatsApp ile hızlı randevu.'),('Konum:','Sanayi sitesindeki yerin tarifi, harita.'),('Güven:','Garanti, kullanılan parça ve süreç bilgisi.')],
 dict(kw=['Oto servis sitesi','Oto tamirci web sitesi','Periyodik bakım','Lastikçi'],why_t='Oto servisler neden web sitesi kullanmalı?',
  why='"Bursa oto elektrikçi", "Yıldırım periyodik bakım" gibi aramalar ihtiyaç anında yapılıyor ve en çok aranan şey güven. Sanayi sitesinde onlarca servis varken hizmetlerini, uzman olduğu markaları ve konumunu net gösteren servis bir adım önde. Site ayrıca "hangi markaya bakıyorsunuz?" gibi telefonda sık sorulan soruları cevaplıyor.',
  google='Google İşletme Profilinde doğru kategori, sanayi sitesi içinde doğru konum işareti, iş fotoğrafları ve müşteri yorumları oto servislerin haritada bulunmasını sağlıyor.'),
 [('Sanayi sitesinde adresimi nasıl bulduracağım?','Google Haritalar\'da konum işaretini dükkânın tam üstüne koymak ve sitede blok/no bilgisini net yazmak en etkili yol.'),('Fiyat yazmalı mıyım?','Periyodik bakım gibi standart işler için başlangıç fiyatı yazmak müşterinin karar vermesini kolaylaştırıyor.')],
 ['yildirim-web-tasarim','google-haritalar-seo-bursa','bursa-web-tasarim','web-sitesi-fiyatlari'])

# ---------- AJANS SAYFALARI ----------
REFS_HTML='''<div class="refmini">
<div><b>Usta Tuning</b><span>Meta reklam · Google Ads</span></div>
<div><b>SG Tuning</b><span>Meta reklam · Google Ads · E-ticaret</span></div>
<div><b>Enes Duman Hair</b><span>Meta reklam · Google Ads · Video çekim</span></div>
<div><b>Çaça Güzellik Merkezi</b><span>Çekim · Meta reklam · Google Ads</span></div>
<div><b>Nam Arch.</b><span>Web sitesi · Reklam · Çekim</span></div>
<div><b>Saç Ürünleri</b><span>E-ticaret · Reklam · Tüm süreç</span></div>
<div><b>Hesaplarsın</b><span>Web sitesi · Reklam</span></div>
</div>'''
P(slug='bursa-dijital-ajans',cat='Ajans',img='ajans',stype='Dijital pazarlama ajansı',
 title='Bursa Dijital Ajans · Sosyal Medya, Reklam ve Web | Dijital Duran',
 h1='Bursa dijital ajans',
 desc='Bursa\'da dijital ajans: sosyal medya yönetimi, Meta ve Google reklamları, web sitesi, video çekim ve SEO tek elden. Nilüfer\'deki ofisimizden Bursa\'daki işletmelere yüz yüze hizmet.',
 alt='Dijital Duran\'ın çalıştığı Bursa işletmelerinin logoları',
 cap='Referanslarımızdan bazıları: reklamlarını yönettiğimiz, sitelerini yaptığımız ve çekimlerini üstlendiğimiz işletmeler.',
 lead='Bir işletmenin dijitalde büyümesi tek bir işle olmuyor: Instagram hesabı düzenli içerik ister, reklam bütçesi doğru hedefleme ister, reklamdan gelen kişi düzgün bir site görmek ister. Bu parçaları ayrı ayrı kişilere dağıtınca kimse sonuçtan sorumlu olmuyor. Dijital Duran olarak Bursa\'daki işletmelerin bu parçalarının hepsini tek elden yürütüyoruz.',
 body=f'''<div class="kw"><span>Bursa dijital ajans</span><span>Bursa dijital pazarlama ajansı</span><span>Bursa ajans</span><span>Nilüfer ajans</span></div>
<h2 id="ne">Dijital ajans ne yapar?</h2>
<p>İşletmenin internette bulunmasını, güven vermesini ve müşteri kazanmasını sağlayan işlerin hepsini planlar ve yürütür. Bizde bu işler şunlar:</p>
<ul>
<li><b>Sosyal medya yönetimi:</b> İçerik planı, Reels çekimi ve kurgusu, gönderi ve hikâye tasarımı.</li>
<li><b>Meta ve Google reklamları:</b> Instagram, Facebook ve Google Ads kampanyalarının kurulumu, takibi ve raporu.</li>
<li><b>Web sitesi ve e-ticaret:</b> Hızlı, mobil uyumlu ve Google\'da bulunabilen siteler.</li>
<li><b>Video ve fotoğraf çekimi:</b> İşletmede çekim, reklam ve sosyal medya için kurgu.</li>
<li><b>Google Haritalar ve SEO:</b> İşletme profili, yerel aramalarda görünürlük.</li>
<li><b>Özel yazılım:</b> Randevu, stok, prim ve müşteri takibi için sade paneller.</li>
</ul>
<h2 id="referans">Birlikte çalıştığımız işletmeler</h2>
<p>Oto tuningden güzellik merkezine, mimarlıktan e-ticarete farklı sektörlerde çalışıyoruz:</p>
{REFS_HTML}
<h2 id="neden">Neden Dijital Duran?</h2>
<ul>
<li><b>Tek muhatap:</b> İçerik, reklam ve site aynı ekipte; sonuçtan da aynı ekip sorumlu.</li>
<li><b>Yüz yüze:</b> Ofisimiz Nilüfer 23 Nisan Mahallesi\'nde. Bursa\'daki işletmelere gelip görüşüyor, çekimi işletmede yapıyoruz.</li>
<li><b>Şeffaf bütçe:</b> Reklam bütçesi doğrudan senin hesabından ödeniyor; hesaplar ve veriler her zaman sende.</li>
<li><b>Ölçülen iş:</b> Beğeni değil; mesaj, arama, randevu ve satış sayısına bakıyoruz.</li>
</ul>
<div class="note"><b>Başlamadan önce</b>İşletmenin Instagram hesabını, Google profilini ve varsa reklam hesabını ücretsiz inceleyip neyin önce yapılması gerektiğini kısa bir notla gönderiyoruz.</div>''',
 steps=[('Ücretsiz analiz','Hesaplarını, rakiplerini ve hedef müşterini inceliyoruz.'),('Plan','Hangi kanaldan, hangi bütçeyle başlanacağını birlikte belirliyoruz.'),('Uygulama','İçerik, reklam ve site işlerini aynı takvimde yürütüyoruz.'),('Rapor','Her ay sade bir raporla sonuçları konuşup planı güncelliyoruz.')],
 faq=[('Bursa\'da dijital ajans hizmeti ne kadar?','Hangi hizmetlerin alınacağına göre değişiyor. Tanıtım sitesi 5.000 TL\'den başlıyor; sosyal medya ve reklam yönetimi için ihtiyacı konuştuktan sonra aylık yazılı teklif veriyoruz.'),
      ('Sadece bir hizmet alabilir miyim?','Evet. Sadece reklam, sadece sosyal medya ya da sadece web sitesi hizmeti de alabilirsin; hepsi zorunlu değil.'),
      ('Ajansla mı freelancer ile mi çalışmalıyım?','Tek bir iş için freelancer yeterli olabilir. İçerik, reklam ve sitenin birlikte planlanması gerekiyorsa tek elden yürüten bir ekip sonuç almayı kolaylaştırıyor.'),
      ('Bursa dışındaki işletmelerle çalışıyor musunuz?','Evet. Reklam, sosyal medya ve web işlerini online yürütüyoruz; çekim gereken işlerde planlama yapıyoruz.')],
 cta='Ücretsiz analizle başlayalım mı?',ctap='İşletmenin adını ve Instagram hesabını yaz; nereden başlaman gerektiğini kısa bir notla gönderelim.',
 rel=['sosyal-medya-yonetimi-bursa','bursa-reklam-ajansi','bursa-web-tasarim','video-cekim-bursa'])

P(slug='bursa-reklam-ajansi',cat='Ajans',img='reklam',stype='Reklam ajansı',
 title='Bursa Reklam Ajansı · Instagram ve Google Reklamları | Dijital Duran',
 h1='Bursa reklam ajansı',
 desc='Bursa\'da reklam ajansı: Instagram, Facebook ve Google Ads kampanyaları, reklam videosu çekimi ve açılış sayfası. Bütçen senin hesabında, sonuçlar her ay raporda.',
 alt='Google arama reklamı ve Instagram reklamını gösteren temsili görsel',
 cap='Temsili görsel. Reklam; doğru hedefleme, iyi bir görsel ve düzgün bir açılış sayfasının toplamı.',
 lead='Reklamın sonucunu üç şey belirliyor: kime gösterildiği, ne gösterildiği ve tıklayan kişinin nereye gittiği. Çoğu işletme sadece ilkine odaklanıp bütçeyi harcıyor. Biz Bursa\'daki işletmeler için üçünü birlikte kuruyoruz: hedeflemeyi, reklam videosunu ve kişinin geldiği sayfayı.',
 body=f'''<div class="kw"><span>Bursa reklam ajansı</span><span>Bursa Google Ads ajansı</span><span>Bursa Instagram reklam</span><span>Meta reklam ajansı</span></div>
<h2 id="ne">Bir reklam ajansından ne beklemelisin?</h2>
<ul>
<li><b>Hedefin netleşmesi:</b> Mesaj mı, arama mı, randevu mu, satış mı? Neyin ölçüleceği baştan belli olmalı.</li>
<li><b>Doğru kanal:</b> Seni arayanlara Google Ads, henüz aramayanlara Instagram ve Facebook.</li>
<li><b>Reklam görseli ve videosu:</b> Aynı bütçeyle en büyük farkı yaratan şey reklamın kendisi. Çekimi ve kurguyu da biz yapıyoruz.</li>
<li><b>Açılış sayfası:</b> Reklamdan gelen kişi WhatsApp\'a, aramaya ya da düzgün bir sayfaya ulaşmalı.</li>
<li><b>Haftalık iyileştirme ve aylık rapor:</b> Çalışan reklam büyütülür, çalışmayan kapatılır.</li>
</ul>
<h2 id="referans">Reklamlarını yönettiğimiz işletmeler</h2>
{REFS_HTML}
<h2 id="butce">Bütçe nasıl işliyor?</h2>
<p>Reklam bütçesi doğrudan senin kartından Meta\'ya ve Google\'a ödeniyor. Bizim aldığımız ücret yönetim ücreti. Reklam hesapları senin işletmenin adına açılıyor; ayrılsan bile hesaplar, veriler ve kitleler sende kalıyor.</p>
<div class="note"><b>Önce bakalım</b>Şu an reklam veriyorsan hesabını ücretsiz inceleyip bütçenin nereye gittiğini ve neyin hemen düzeltilebileceğini söylüyoruz. Detaylı kanal karşılaştırması için Meta ve Google reklam yönetimi sayfamıza bakabilirsin.</div>''',
 faq=[('Reklama ne kadar bütçe ayırmalıyım?','Sektöre ve hedefe göre değişiyor. Küçük bir günlük bütçeyle başlayıp sonuçlara göre artırmak en sağlıklısı; başlangıç bütçesini görüşmede birlikte belirliyoruz.'),
      ('Reklam videosunu siz mi çekiyorsunuz?','Evet. Bursa\'daki işletmelerde reklam için kısa videolar çekip kurguluyoruz; istersen mevcut görüntülerinle de çalışabiliyoruz.'),
      ('Sonuçları nasıl göreceğim?','Her ay harcanan bütçeyi ve gelen mesaj, arama, form ya da satış sayısını gösteren sade bir rapor gönderiyoruz. Reklam hesabına kendin de her zaman erişebiliyorsun.'),
      ('Sözleşme süresi var mı?','Çalışma şeklini ve süreyi başlangıçta birlikte belirliyoruz; reklamın verimli hale gelmesi için genelde birkaç aylık bir süre öneriyoruz.')],
 cta='Reklam hesabını ücretsiz inceleyelim mi?',ctap='Şu an reklam veriyorsan ya da başlamak istiyorsan yaz; nereden başlaman gerektiğini kısaca anlatalım.',
 rel=['reklam-yonetimi-bursa','bursa-dijital-ajans','video-cekim-bursa','sosyal-medya-yonetimi-bursa'])

TITLES={p['slug']:(p['h1'],p['desc'],p['img']) for p in PAGES}
def rel_card(slug,pre):
    h,d,img=TITLES[slug]
    short=d if len(d)<120 else d[:d.rfind(' ',0,115)]+'…'
    return f'<a href="{pre}{slug}.html"><img src="{pre}../img/seo/{img}-800.webp" alt="{html.escape(h)}" width="800" height="500" loading="lazy"><b>{html.escape(h)}</b><small>{html.escape(short)}</small></a>'

import os
os.makedirs(ROOT+'hizmetler',exist_ok=True)
for p in PAGES: svc_page(p)

# hub
url=BASE+'/hizmetler/'
groups=[('Hizmetler',[p for p in PAGES if p['cat'] not in ('Sektörler','Bölgeler')]),('Sektörlere göre web sitesi',[p for p in PAGES if p['cat']=='Sektörler']),('Bölgeler',[p for p in PAGES if p['cat']=='Bölgeler' or p['slug']=='nilufer-web-tasarim'])]
ld={"@context":"https://schema.org","@graph":[ORG,{"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i+1,"url":f"{BASE}/hizmetler/{p['slug']}.html","name":p['h1']} for i,p in enumerate(PAGES)]},crumbs([("Ana sayfa",BASE+"/"),("Hizmetler",url)])]}
hub=head('../','Hizmetler · Bursa Web Tasarım, Reklam, Sosyal Medya | Dijital Duran','Dijital Duran\'ın Bursa\'daki işletmelere sunduğu hizmetler: web tasarım, e-ticaret, sosyal medya yönetimi, Meta ve Google reklamları, yerel SEO, video çekim ve özel yazılım.',url,'website',ld,og='img/og/hizmetler.jpg',extra_css=('svc.css',))+'\n'+nav('../','Hizmetler')+f'''
<header class="hub"><div class="lbl">Hizmetler</div><h1 data-rv><span class="rv"><span>Ne lazımsa,</span></span><span class="rv"><span><em>tek elden.</em></span></span></h1><p>Bursa\'daki işletmeler için web sitesi, reklam, sosyal medya, video ve yazılım. Nilüfer\'deki ofisimizden, yüz yüze.</p></header>
'''+''.join(f'<section class="rel"><h2>{g}</h2><div class="rg">{"".join(rel_card(p["slug"],"") for p in L)}</div></section>' for g,L in groups)+foot('../')+'''<script>(()=>{const D=window.DD;if(!D||!D.ok)return;D.ready(()=>gsap.from('.rg a',{y:40,opacity:0,duration:1,stagger:.05,ease:'expo.out'}))})();</script>
</body>
</html>
'''
open(ROOT+'hizmetler/index.html','w').write(hub)
json.dump([(p['slug'],p['h1'],p['img']) for p in PAGES],open('/home/claude/gen/pages.json','w'),ensure_ascii=False)
print(len(PAGES),'pages')
