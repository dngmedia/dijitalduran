import sys,html,json
sys.path.insert(0,'/home/claude/gen')
from lib import *
src=open('/home/claude/gen/rehber_old.py').read()
ns={}
exec(src[src.index('A=['):src.index('def nav')],ns)
A=ns['A']
for a in A: a['date']='2026-12-16'; a['date_tr']='16 Aralık 2026'; a['img']={'web-sitesi-mi-instagram-mi':'sosyal','google-isletme-profili-rehberi':'yerel','meta-mi-google-reklam-mi':'reklam'}[a['slug']]
A+= [
dict(slug='web-sitesi-yaptirirken-dikkat-edilmesi-gerekenler',cat='Web sitesi',read='6 dk',img='web',date='2026-12-17',date_tr='17 Aralık 2026',
 title='Web sitesi yaptırırken dikkat edilmesi gereken 9 şey',
 desc='Web sitesi yaptırmadan önce sorman gereken sorular: alan adı kimin adına, site kimin, mobil hız, SEO, güncelleme ve gizli maliyetler. İşletme sahipleri için kontrol listesi.',
 lead='Web sitesi yaptırmak bir kez verilen ama yıllarca etkisi süren bir karar. Yanlış seçimde para gitmesi bir yana, alan adını kaybeden, siteye erişemeyen ya da her küçük değişiklik için para ödeyen işletmeler var. Teklif almadan önce bu 9 maddeyi kontrol et.',
 body='''
<h2 id="alan-adi">1. Alan adı senin adına mı kayıtlı?</h2>
<p>En kritik madde. Alan adı (ornek.com) işletmenin ya da senin adına kayıtlı olmalı. Ajans adına kayıtlıysa ayrılmak istediğinde adresini kaybedebilirsin. Teklifte bunu yazılı olarak iste.</p>
<h2 id="sahiplik">2. Site satılıyor mu, kiralanıyor mu?</h2>
<p>Bazı firmalar aylık ücretle "site kiralar"; ödemeyi kestiğin an site kapanır. Tek seferlik ödemeyle sitenin sana ait olup olmadığını sor.</p>
<h2 id="mobil">3. Telefonda nasıl görünüyor?</h2>
<p>Ziyaretçilerin çoğu telefondan geliyor. Firmanın daha önce yaptığı sitelere kendi telefonundan gir: hızlı açılıyor mu, butonlara rahat basılıyor mu, yazılar okunuyor mu?</p>
<h2 id="hiz">4. Hız</h2>
<p>Ağır temalar ve onlarca eklenti siteyi yavaşlatır. Yavaş site hem müşteriyi kaçırır hem de Google sıralamasını olumsuz etkiler. Örnek siteleri Google\'ın PageSpeed Insights aracında test edebilirsin.</p>
<h2 id="seo">5. SEO gerçekten yapılıyor mu?</h2>
<ul>
<li>Her sayfanın kendi başlığı ve açıklaması var mı?</li>
<li>Hizmetler ayrı sayfalarda mı anlatılıyor?</li>
<li>Google Search Console ve İşletme Profili kurulumu dahil mi?</li>
</ul>
<h2 id="iletisim">6. İletişim butonları</h2>
<p>WhatsApp, arama ve yol tarifi her ekranda tek dokunuş uzaklıkta olmalı. Sitenin amacı ziyaretçiyi müşteriye çevirmek.</p>
<h2 id="icerik">7. İçeriği kim hazırlayacak?</h2>
<p>Metinler ve fotoğraflar sitenin kalitesini belirler. Kimin hazırlayacağını, çekim gerekip gerekmediğini baştan konuşun.</p>
<h2 id="guncelleme">8. Güncelleme ve destek</h2>
<p>Telefon, fiyat ya da kampanya değiştiğinde ne olacak? Kendin mi güncelleyeceksin, ücretli mi? Teslimden sonraki destek süresini sor.</p>
<h2 id="maliyet">9. Toplam maliyet</h2>
<p>Tasarım ücreti, alan adı, barındırma, varsa aylık ücretler ve ek özellikleri tek tabloda gör. Ucuz görünen teklif, yıllık ücretlerle pahalı çıkabiliyor.</p>
<div class="note"><b>Kısaca</b>Alan adı ve site senin olmalı, telefonda hızlı açılmalı, Google için doğru kurulmalı ve tüm maliyetler yazılı olmalı. Fiyatlarımızı ve dahil olanları web sitesi fiyatları sayfamızda açıkça yazdık.</div>
'''),
dict(slug='google-aramalarinda-ust-siralara-cikmak',cat='SEO',read='7 dk',img='yerel',date='2026-12-17',date_tr='17 Aralık 2026',
 title='Yerel işletmeler Google aramalarında nasıl üst sıralara çıkar?',
 desc='Küçük ve yerel işletmeler için SEO: Google İşletme Profili, hizmet sayfaları, yorumlar, site hızı ve Search Console ile aramalarda görünür olmanın adım adım yolu.',
 lead='"Bursa kuaför", "Nilüfer diş kliniği", "yakınımda veteriner". Yerel aramalarda üst sıralara çıkmak için büyük bütçeler gerekmiyor. Google\'ın neye baktığını bilip temel işleri doğru ve düzenli yapmak çoğu zaman yeterli.',
 body='''
<h2 id="nasil">Google yerel sonuçları nasıl sıralar?</h2>
<p>Google yerel sonuçlarda üç şeye bakıyor: <b>alaka</b> (işletme aranan şeyi gerçekten yapıyor mu), <b>mesafe</b> (arayan kişiye ne kadar yakın) ve <b>bilinirlik</b> (yorumlar, bahsedilme, web sitesinin gücü). Mesafeyi değiştiremezsin ama diğer ikisini güçlendirebilirsin.</p>
<h2 id="profil">1. Google İşletme Profili</h2>
<p>Yerel aramanın temeli. Doğru birincil kategori, eksiksiz hizmetler, gerçek fotoğraflar ve güncel saatler. Detaylı adımları Google Haritalar rehberimizde anlattık.</p>
<h2 id="sayfa">2. Her hizmete bir sayfa</h2>
<p>Sitende tüm hizmetler tek sayfada sıralanıyorsa Google hangi aramada seni göstereceğini bilemez. "Balayaj", "keratin", "gelin saçı" gibi ana hizmetlerin her biri için ayrı, açıklayıcı bir sayfa ya da bölüm aç. Başlıkta hizmeti ve bölgeyi doğal şekilde kullan.</p>
<h2 id="teknik">3. Teknik temeller</h2>
<ul>
<li><b>Hız:</b> Sayfalar telefonda hızlı açılmalı.</li>
<li><b>Başlık ve açıklama:</b> Her sayfanın kendine özgü başlığı ve açıklaması olmalı.</li>
<li><b>Schema işaretlemesi:</b> Adres, telefon ve saatleri Google\'a yapısal veriyle bildir.</li>
<li><b>Search Console:</b> Siteyi ekle, site haritasını gönder, hataları takip et.</li>
</ul>
<h2 id="yorum">4. Yorumlar</h2>
<p>Yorum sayısı, puanı ve yorumlara verilen cevaplar sıralamayı ve tıklanma oranını doğrudan etkiliyor. Memnun müşteriden yorum istemeyi bir alışkanlık haline getir; sahte yorumdan uzak dur.</p>
<h2 id="tutarlilik">5. Bilgi tutarlılığı</h2>
<p>İşletme adı, adres ve telefon (NAP) sitede, Google\'da, Instagram\'da ve rehber sitelerinde birebir aynı olmalı. Farklı yazımlar Google\'ın kafasını karıştırır.</p>
<h2 id="icerik">6. Faydalı içerik</h2>
<p>Müşterilerinin sık sorduğu soruları cevaplayan kısa yazılar hem güven veriyor hem de yeni aramalarda görünmeni sağlıyor. Bu rehber de aynı amaçla yazıldı.</p>
<div class="note"><b>Sabır</b>SEO\'nun etkisi bir günde görünmez. Profil düzenlemeleri birkaç haftada, site içerikleri genelde birkaç ayda etkisini gösterir. Düzenli olmak, tek seferlik büyük çabadan daha değerli.</div>
'''),
dict(slug='isletme-instagram-hesabi-nasil-buyutulur',cat='Sosyal medya',read='6 dk',img='sosyal',date='2026-12-17',date_tr='17 Aralık 2026',
 title='İşletme Instagram hesabı nasıl büyütülür? Müşteri getiren 7 alışkanlık',
 desc='Yerel işletmeler için Instagram rehberi: profil düzeni, Reels formatları, paylaşım sıklığı, hikâye ve öne çıkanlar, reklam ve ölçüm. Takipçiden çok müşteri getiren hesap için.',
 lead='İşletme hesabında amaç ünlü olmak değil, müşteri kazanmak. 50 bin takipçili ama mesaj gelmeyen bir hesap, 2 bin takipçili ama her gün randevu alan bir hesaptan daha değersiz. Bu yazıda müşteri getiren hesapların ortak alışkanlıklarını topladık.',
 body='''
<h2 id="profil">1. Profil 3 saniyede anlatmalı</h2>
<p>Biyografide ne yaptığın, nerede olduğun ve nasıl ulaşılacağı olmalı: "Nilüfer\'de bayan kuaförü · Randevu için WhatsApp". Bağlantı alanına web siteni ya da WhatsApp linkini koy.</p>
<h2 id="reels">2. Reels: tek video, tek konu</h2>
<p>Bir videoda tek bir şey anlat. İlk saniyede soruyu ya da sonucu göster: "Bu saç 3 saatte nasıl değişti?" Önce/sonra, süreç, sık yapılan hata ve ipucu videoları yerel işletmelerde en çok izlenen formatlar.</p>
<h2 id="duzen">3. Düzen, mükemmellikten önemli</h2>
<p>Ayda bir mükemmel video yerine haftada birkaç iyi video daha çok iş getirir. İçerikleri önceden planlamak, "bugün ne paylaşsam" stresini ortadan kaldırır.</p>
<h2 id="hikaye">4. Hikâyeler ve öne çıkanlar</h2>
<p>Hikâyeler mevcut takipçiyle ilişkiyi canlı tutar: günün randevu boşlukları, yeni ürünler, ekipten anlar. Öne çıkanlarda Fiyat, Hizmetler, Yorumlar ve Konum gibi kalıcı bilgileri topla.</p>
<h2 id="cevap">5. Mesajlara hızlı cevap</h2>
<p>Geç cevaplanan mesaj kaybedilmiş müşteri demek. Sık sorulan sorular için hazır cevaplar oluştur.</p>
<h2 id="reklam">6. Doğru reklam</h2>
<p>"Gönderiyi öne çıkar" yerine Reklam Yöneticisi\'nden mesaj hedefli kampanyalar kur ve sadece işletmenin çevresini hedefle. Reklam rehberimizde Meta ve Google reklamlarını karşılaştırdık.</p>
<h2 id="olcum">7. Neyi ölçtüğünü bil</h2>
<p>Takipçi sayısı yerine şu soruya bak: Bu ay Instagram\'dan kaç mesaj, kaç randevu geldi? Kaydedilen ve paylaşılan içerikler de hangi konuların ilgi çektiğini gösterir.</p>
<div class="note"><b>Bizden bir örnek</b>@dijitalduran hesabımızda her videoyu yayınlamadan önce şu sorularla kontrol ediyoruz: İzleyen sonuna kadar kalır mı, kaydeder mi, takip eder mi, yorum yazar mı?</div>
'''),
dict(slug='alan-adi-nasil-secilir',cat='Web sitesi',read='5 dk',img='web',date='2026-12-17',date_tr='17 Aralık 2026',
 title='Alan adı nasıl seçilir? .com mu, .com.tr mi?',
 desc='İşletmen için doğru alan adını seçme rehberi: .com ve .com.tr farkı, kısa ve akılda kalan isim, Türkçe karakter sorunu, marka koruma ve sık yapılan hatalar.',
 lead='Alan adı, işletmenin internetteki adresi ve yıllarca değişmeden kullanılacak. Tabelayı değiştirmek kolay ama alan adını değiştirmek; kartvizitleri, Google kaydını ve müşterinin hafızasını değiştirmek demek. Bu yüzden ilk seferde doğru seçmek önemli.',
 body='''
<h2 id="uzanti">.com mu, .com.tr mi?</h2>
<p><b>.com</b> dünyada en bilinen uzantı; kısa, akılda kalıcı ve herkes tarafından tanınıyor. <b>.com.tr</b> ise Türkiye\'ye özel ve bir zamanlar belge isteniyordu; bugün daha kolay alınabiliyor ve Türkiye\'de hizmet veren işletmeler için güven veren bir uzantı. Yerel işletme için ikisi de iş görür; mümkünse ikisini birden alıp birini diğerine yönlendirmek en sağlam yol.</p>
<h2 id="kisa">Kısa ve söylenebilir olsun</h2>
<ul>
<li>Telefonda harf harf kodlamadan söylenebilmeli.</li>
<li>Tire ve rakamdan kaçın; "ornek-kuafor-16.com" akılda kalmaz.</li>
<li>Marka adını kullan; anahtar kelime doldurmak artık bir avantaj sağlamıyor.</li>
</ul>
<h2 id="turkce">Türkçe karakter sorunu</h2>
<p>ş, ğ, ü, ö, ç, ı içeren alan adları teknik olarak mümkün ama paylaşırken ve e-postada sorun çıkarıyor. "kuaförmarketi" yerine "kuaformarketi" gibi Türkçe karaktersiz hali tercih et; istersen Türkçe karakterli versiyonu da alıp yönlendir.</p>
<h2 id="kimin">Kimin adına kayıtlı?</h2>
<p>Alan adı mutlaka işletmenin ya da senin adına kayıtlı olmalı. Ajans ya da tanıdık adına alınan alan adları, yollar ayrıldığında kaybedilebiliyor. Yenileme tarihini de takvime ekle; süresi dolan alan adı başkası tarafından alınabiliyor.</p>
<h2 id="hata">Sık yapılan hatalar</h2>
<ol>
<li>Çok uzun ve açıklama gibi bir alan adı seçmek.</li>
<li>Instagram kullanıcı adıyla tutarsız bir isim almak.</li>
<li>Sadece bir uzantı alıp benzerini rakibe bırakmak.</li>
<li>Ücretsiz alt alan adlarıyla (ornek.platform.com) uzun süre devam etmek.</li>
</ol>
<div class="note"><b>İpucu</b>Alan adını, Instagram kullanıcı adını ve Google İşletme Profili adını aynı tutmak müşterinin seni her yerde kolayca bulmasını sağlar.</div>
'''),
dict(slug='web-sitesine-neden-kimse-girmiyor',cat='SEO',read='6 dk',img='yerel',date='2026-12-17',date_tr='17 Aralık 2026',
 title='Web sitesi yaptırdım ama kimse girmiyor: 6 neden ve çözümü',
 desc='Web siten ziyaretçi almıyorsa sebebi büyük ihtimalle bu altısından biri: Google\'a kayıtlı değil, sayfa yok, harita profili bağlı değil, yavaş, paylaşılmıyor ya da ölçülmüyor.',
 lead='Site yayına girdi, birkaç gün geçti ve hiçbir şey olmadı. Çok yaygın bir durum ve çoğu zaman tasarımla ilgisi yok. Web sitesi bir dükkân gibi; kapıyı açmak yetmiyor, yolu göstermek gerekiyor.',
 body='''
<h2 id="kayit">1. Google siteden haberdar değil</h2>
<p>Google yeni siteleri kendiliğinden bulabilir ama bu haftalar sürebilir. Siteyi Google Search Console\'a ekleyip site haritasını göndermek bu süreyi kısaltır ve hangi aramalarda göründüğünü görmeni sağlar.</p>
<h2 id="sayfa">2. Aranacak bir sayfa yok</h2>
<p>Tek sayfalık bir sitede tüm hizmetler birkaç satırda geçiyorsa Google seni hangi aramada göstereceğini bilemez. Ana hizmetlerin ve hizmet verdiğin bölgeler için ayrı, açıklayıcı sayfalar ya da bölümler oluştur.</p>
<h2 id="harita">3. Google İşletme Profili siteye bağlı değil</h2>
<p>Yerel işletmeler için en çok trafik haritadan gelir. Profildeki "web sitesi" alanına siteni ekle; profil ile sitedeki adres, telefon ve saatler aynı olsun.</p>
<h2 id="hiz">4. Site yavaş ya da telefonda bozuk</h2>
<p>Telefonda geç açılan ya da kayan bir site, gelen ziyaretçiyi de kaçırır. PageSpeed Insights ile hızını test et; özellikle büyük görseller en sık sebep.</p>
<h2 id="paylasim">5. Kimse siteyi görmüyor</h2>
<ul>
<li>Instagram biyografisine site linkini ekle.</li>
<li>Paylaşımlarda ilgili sayfaya yönlendir.</li>
<li>Kartvizit, menü ve faturaya adresi yaz.</li>
<li>WhatsApp mesajlarında link paylaş.</li>
</ul>
<h2 id="olcum">6. Ölçmüyorsun</h2>
<p>Google Analytics ya da Search Console olmadan sitenin gerçekten ziyaretçi alıp almadığını bilemezsin. Kaç kişinin geldiği, nereden geldiği ve kaçının arayıp mesaj attığı, neyi düzeltmen gerektiğini gösterir.</p>
<div class="note"><b>Sabır</b>Yeni bir site için Google\'da oturmak birkaç hafta ile birkaç ay sürebilir. Bu sürede Instagram ve harita profili gibi hızlı kanallardan trafik getirmek en doğrusu.</div>
'''),
]
def card(a,n,pre):
    return f'<a class="post" href="{pre}{a["slug"]}.html" data-label="Rehber" data-cursor="Oku"><span class="n">{n:02d}</span><h2>{html.escape(a["title"])}</h2><small>{a["cat"]} · {a["read"]} okuma</small><span class="ar2">→</span></a>'
REL={'web-sitesi-mi-instagram-mi':['bursa-web-tasarim','sosyal-medya-yonetimi-bursa'],'google-isletme-profili-rehberi':['google-haritalar-seo-bursa','nilufer-web-tasarim'],'meta-mi-google-reklam-mi':['reklam-yonetimi-bursa','sosyal-medya-yonetimi-bursa'],'web-sitesi-yaptirirken-dikkat-edilmesi-gerekenler':['web-sitesi-fiyatlari','bursa-web-tasarim'],'google-aramalarinda-ust-siralara-cikmak':['google-haritalar-seo-bursa','bursa-web-tasarim'],'isletme-instagram-hesabi-nasil-buyutulur':['sosyal-medya-yonetimi-bursa','video-cekim-bursa'],'alan-adi-nasil-secilir':['bursa-web-tasarim','web-sitesi-fiyatlari'],'web-sitesine-neden-kimse-girmiyor':['google-haritalar-seo-bursa','bursa-web-tasarim']}
PJ={s:(h,i) for s,h,i in json.load(open('/home/claude/gen/pages.json'))}
for a in A:
    url=f'{BASE}/rehber/{a["slug"]}.html'
    ld={"@context":"https://schema.org","@graph":[{"@type":"Article","headline":a['title'],"description":a['desc'],"datePublished":a['date'],"dateModified":'2026-12-17',"inLanguage":"tr","mainEntityOfPage":url,"image":f"{BASE}/img/og/r-{a['slug']}.jpg","author":{"@type":"Organization","name":"Dijital Duran","url":BASE+"/"},"publisher":{"@id":BASE+"/#org"}},ORG,
        crumbs([("Ana sayfa",BASE+"/"),("Rehber",BASE+"/rehber/"),(a['title'],url)])]}
    others=''.join(card(o,j+1,'') for j,o in enumerate(A) if o is not a)
    svc=''.join(f'<a class="ul" href="../hizmetler/{s}.html" style="display:block;margin:6px 0">→ {html.escape(PJ[s][0])}</a>' for s in REL[a['slug']])
    page=head('../',a['title']+' | Dijital Duran',a['desc'],url,'article',ld,og=f"img/og/r-{a['slug']}.jpg",extra_css=('svc.css',))+'\n<div class="prog"></div>\n'+nav('../')+f'''
<header class="ah">
  <div class="crumb"><a class="ul" href="../index.html" data-label="Dijital Duran">Ana sayfa</a><span>/</span><a class="ul" href="index.html" data-label="Rehber">Rehber</a><span>/</span><span>{a['cat']}</span></div>
  <div class="lbl">{a['cat']}</div>
  <h1>{wrap_title(a['title'])}</h1>
  <div class="meta"><span><b>Dijital Duran</b></span><span>{a['date_tr']}</span><span>{a['read']} okuma</span></div>
</header>
<figure class="hf"><img src="../img/seo/{a['img']}.webp" srcset="../img/seo/{a['img']}-800.webp 800w, ../img/seo/{a['img']}.webp 1600w" sizes="(max-width:900px) 100vw, 1500px" width="1600" height="1000" alt="{html.escape(a['title'])} yazısı için görsel" fetchpriority="high"></figure>
<div class="ab">
  <aside class="toc"><b>Bu yazıda</b></aside>
  <article class="art">
    <p class="lead">{html.escape(a['lead'])}</p>
    {a['body']}
    <div class="note"><b>İlgili hizmetler</b>{svc}</div>
    <div class="acta"><h3>Senin işletmen nerede duruyor?</h3><p>6 soruluk dijital karne testiyle 1 dakikada puanını öğren ya da doğrudan ücretsiz analiz iste.</p>
      <div class="row"><a class="btn" href="../karne.html" data-label="Dijital karne">Karne testini çöz<span class="ar">{ARW}{ARW}</span></a><a class="btn ln" href="https://wa.me/905072065717?text=Merhaba%20Duran%2C%20%C3%BCcretsiz%20analiz%20istiyorum." target="_blank" rel="noopener">Ücretsiz analiz<span class="ar">{ARW}{ARW}</span></a></div></div>
  </article>
</div>
<section class="more-a"><h2>Diğer <em>yazılar</em></h2><div class="posts" style="padding:0">{others}</div></section>
'''+foot('../')+JS_ART+'\n</body>\n</html>\n'
    open(ROOT+f'rehber/{a["slug"]}.html','w').write(page)
ld={"@context":"https://schema.org","@type":"Blog","name":"Dijital Duran Rehber","url":BASE+"/rehber/","publisher":{"@type":"Organization","name":"Dijital Duran","url":BASE+"/"},"blogPost":[{"@type":"BlogPosting","headline":a['title'],"url":f"{BASE}/rehber/{a['slug']}.html","datePublished":a['date']} for a in A]}
lst=head('../','Rehber · İşletmeler için dijital pazarlama yazıları | Dijital Duran','Web sitesi, Google Haritalar, SEO, Instagram ve reklam üzerine küçük işletmeler için sade ve uygulanabilir rehberler.',BASE+'/rehber/','website',ld,og='img/og/rehber.jpg')+'\n'+nav('../')+f'''
<header class="rl"><div class="lbl">Rehber</div><h1 data-rv><span class="rv"><span>İşine yarayan</span></span><span class="rv"><span><em>yazılar.</em></span></span></h1><p>Web sitesi, Google Haritalar, sosyal medya ve reklam hakkında; jargon olmadan, işletme sahibi için yazılmış rehberler.</p></header>
<section class="posts">{''.join(card(a,i+1,'') for i,a in enumerate(A))}</section>
'''+foot('../')+'''<script>(()=>{const D=window.DD;if(!D||!D.ok)return;D.ready(()=>gsap.from('.post',{y:40,opacity:0,duration:1,stagger:.1,ease:'expo.out'}))})();</script>
</body>
</html>
'''
open(ROOT+'rehber/index.html','w').write(lst)
json.dump([(a['slug'],a['title'],a['date']) for a in A],open('/home/claude/gen/articles.json','w'),ensure_ascii=False)
print(len(A))
