import json, html
ROOT='/home/claude/site2/'
BASE='https://dijitalduran.com'
_src=open('/home/claude/gen/rehber_old.py').read()
exec(_src[_src.index('ARW='):_src.index('A=[')])  # ARW, WA
exec(_src[_src.index('JS_ART='):_src.index('def wrap_title')])
exec(_src[_src.index('def wrap_title'):_src.index('for k,a in enumerate(A)')])
SVC=[('bursa-dijital-ajans','Dijital ajans'),('bursa-reklam-ajansi','Reklam ajansı'),('bursa-web-tasarim','Web tasarım'),('e-ticaret-sitesi-bursa','E-ticaret sitesi'),('sosyal-medya-yonetimi-bursa','Sosyal medya yönetimi'),('reklam-yonetimi-bursa','Meta & Google reklam'),('google-haritalar-seo-bursa','Google Haritalar & SEO'),('video-cekim-bursa','Video çekim'),('ozel-yazilim-bursa','Özel yazılım'),('web-sitesi-fiyatlari','Web sitesi fiyatları')]
def nav(pre,label='Rehber'):
    L=[('index.html#isler','İşler'),('index.html#referanslar','Referanslar'),('hizmetler/index.html','Hizmetler'),('rehber/index.html','Rehber'),('karne.html','Karne testi')]
    return f'''<div class="pt" id="pt"><span><b>{label}</b></span></div>
<div class="cur" id="cur"><div class="dot"></div></div>
<div class="cur-l" id="curL">Oku</div>
<nav class="nav">
  <a href="{pre}index.html" class="logo" data-label="Dijital Duran"><i></i>Dijital Duran</a>
  <ul>{''.join(f'<li><a class="roll" href="{pre}{h}" data-label="{t}"><span>{t}</span><span>{t}</span></a></li>' for h,t in L)}</ul>
  <a href="{pre}index.html#iletisim" class="cta" data-mag=".25" data-label="İletişim">Proje başlat</a>
</nav>'''
def foot(pre):
    sv=''.join(f'<a class="ul" href="{pre}hizmetler/{s}.html">{t}</a>' for s,t in SVC)
    sec=''.join(f'<a class="ul" href="{pre}hizmetler/{s}-web-sitesi.html">{t}</a>' for s,t in [('kuafor','Kuaför'),('berber','Berber'),('guzellik-salonu','Güzellik salonu'),('dis-klinigi','Diş kliniği'),('avukat','Avukat'),('restoran-kafe','Restoran & kafe'),('emlak','Emlak'),('spor-salonu','Spor salonu'),('oto-servis','Oto servis'),('veteriner','Veteriner'),('diyetisyen','Diyetisyen')])
    return f'''<div class="dark">
<footer>
  <div class="ft">
    <div><h4>Dijital Duran</h4><span style="color:var(--dim)">Bursa'daki işletmeler için web, reklam, sosyal medya, video ve yazılım.</span><h4 style="margin-top:22px">Bölgeler</h4>{''.join(f'<a class="ul" href="{pre}hizmetler/{s}-web-tasarim.html">{t}</a>' for s,t in [('nilufer','Nilüfer'),('osmangazi','Osmangazi'),('yildirim','Yıldırım'),('mudanya','Mudanya'),('inegol','İnegöl'),('gemlik','Gemlik')])}</div>
    <div><h4>Hizmetler</h4>{sv}</div>
    <div><h4>Sektörler</h4>{sec}</div>
    <div><h4>İletişim</h4><a class="ul" href="tel:+905072065717">0507 206 57 17</a><a class="ul" href="https://wa.me/905072065717" target="_blank" rel="noopener">WhatsApp</a><a class="ul" href="https://www.instagram.com/dijitalduran" target="_blank" rel="noopener">Instagram</a><a class="ul" href="https://maps.google.com/maps?cid=11547643536061337499" target="_blank" rel="noopener">23 Nisan Mah. 265. Sk. No: 11B<br>Nilüfer / Bursa</a><span>Her gün 09:00 – 21:00</span></div>
  </div>
  <div class="wm" id="wm"><img class="wm-logo" src="{pre}img/logo.webp" alt="Dijital Duran logo" width="300" height="300" loading="lazy"><span>Dijital</span><span>Duran</span></div>
  <div class="copy"><span>© <span id="yr"></span> Dijital Duran</span><span>Nilüfer · Osmangazi · Yıldırım · Mudanya · Gemlik · İnegöl</span></div>
</footer>
</div>
<a class="wa" id="wa" href="https://wa.me/905072065717?text=Merhaba%20Duran%2C%20bilgi%20almak%20istiyorum." target="_blank" rel="noopener" aria-label="WhatsApp">{WA}</a>
<script src="{pre}js/gsap.min.js"></script>
<script src="{pre}js/ScrollTrigger.min.js"></script>
<script src="{pre}js/lenis.min.js"></script>
<script src="{pre}js/site.js"></script>'''
def head(pre,title,desc,url,typ='article',ld=None,og='img/og.png',extra_css=()):
    ogu=f'{BASE}/{og}'
    return f'''<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#eee9df">
<script>try{{if(localStorage.getItem("dd_theme")==="dark"){{document.documentElement.dataset.theme="dark";document.querySelector("meta[name=theme-color]").content="#121212"}}}}catch(e){{}}</script>
<link rel="canonical" href="{url}">
<meta name="geo.region" content="TR-16"><meta name="geo.placename" content="Nilüfer, Bursa">
<meta property="og:type" content="{typ}"><meta property="og:locale" content="tr_TR"><meta property="og:site_name" content="Dijital Duran">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{ogu}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{ogu}">
<link rel="icon" type="image/png" sizes="32x32" href="{pre}img/favicon-32.png"><link rel="apple-touch-icon" href="{pre}img/apple-touch-icon.png">
<link rel="preload" href="{pre}fonts/inter-tight-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{pre}css/base.css">
<link rel="stylesheet" href="{pre}css/article.css">
{''.join(f'<link rel="stylesheet" href="{pre}css/{c}">' for c in extra_css)}
{'<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>' if ld else ''}
</head>
<body class="no-js">
<script>document.body.classList.remove('no-js')</script>'''
ORG={"@type":"ProfessionalService","@id":BASE+"/#org","name":"Dijital Duran","url":BASE+"/","logo":BASE+"/img/logo.png","image":BASE+"/img/og.png","telephone":"+905072065717","address":{"@type":"PostalAddress","streetAddress":"23 Nisan Mahallesi 265. Sokak No: 11B","addressLocality":"Nilüfer","addressRegion":"Bursa","postalCode":"16230","addressCountry":"TR"},"areaServed":{"@type":"City","name":"Bursa"},"sameAs":["https://www.instagram.com/dijitalduran","https://maps.google.com/maps?cid=11547643536061337499"]}
def crumbs(items):
    return {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":u} for i,(n,u) in enumerate(items)]}
