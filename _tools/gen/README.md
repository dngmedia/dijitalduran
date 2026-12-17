# dijitalduran.com üretim betikleri
- lib.py: ortak head/nav/foot, BASE=https://dijitalduran.com, ROOT='/home/claude/site2/' (çalıştırmadan önce ROOT'u reponun klon yoluna çevir).
- pages.py: /hizmetler/ sayfaları (hizmet, sektör, bölge, ajans) + hizmetler/index.html. Görseller img/seo/<key>.webp ve -800.webp, OG img/og/<slug>.jpg hazır olmalı.
- rehber2.py: /rehber/ yazıları (rehber_old.py'deki ilk 3 yazı + yeniler).
- reviews.py: `python3 reviews.py yorumlar.json index.html` → index.html'deki <!--REVIEWS-->...<!--/REVIEWS--> bloğunu yeniler. JSON: [{"name","stars","date":"YYYY-MM-DD","comment"}].
- index.html, karne.html, isler/*.html elle düzenlenir (bu betikler footer'ı lib.foot ile günceller).
Yayın: GitHub Pages (main, /), CNAME dijitalduran.com.
