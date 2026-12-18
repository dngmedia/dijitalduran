/* Dijital Duran — shared: smooth scroll, page transitions, cursor, magnetic, small reveals */
(()=>{
const $=s=>document.querySelector(s), $$=s=>[...document.querySelectorAll(s)];
const DD=window.DD={$, $$, lenis:null, ok:false, onReady:[]};
const yr=$('#yr'); if(yr) yr.textContent=new Date().getFullYear();

/* theme toggle (works without gsap too) */
(()=>{const nav=document.querySelector('.nav');if(!nav)return;
  const cta=nav.querySelector('.cta');const wrap=document.createElement('div');wrap.className='nav-r';cta.replaceWith(wrap);wrap.appendChild(cta);
  const b=document.createElement('button');b.className='tg';b.type='button';b.setAttribute('aria-label','Tema değiştir');b.innerHTML='<i></i>';wrap.appendChild(b);
  const tc=document.querySelector('meta[name=theme-color]');
  const apply=d=>{document.documentElement.dataset.theme=d?'dark':'';try{localStorage.setItem('dd_theme',d?'dark':'light')}catch(e){}if(tc)tc.content=d?'#121212':'#eee9df'};
  b.addEventListener('click',e=>{const d=document.documentElement.dataset.theme!=='dark';
    if(!document.startViewTransition||matchMedia('(prefers-reduced-motion: reduce)').matches){apply(d);return}
    const x=e.clientX,y=e.clientY,r=Math.hypot(Math.max(x,innerWidth-x),Math.max(y,innerHeight-y));
    const t=document.startViewTransition(()=>apply(d));
    t.ready.then(()=>document.documentElement.animate({clipPath:[`circle(0px at ${x}px ${y}px)`,`circle(${r}px at ${x}px ${y}px)`]},{duration:800,easing:'cubic-bezier(.7,0,.2,1)',pseudoElement:'::view-transition-new(root)'}));
  });
})();
const reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
const pt=$('#pt');
DD.split=el=>{const w=el.textContent.trim().split(/\s+/);el.innerHTML=w.map(x=>`<span class="w" style="display:inline-block">${x}</span>`).join(' ');return el.querySelectorAll('.w')};
DD.ready=fn=>DD.started?fn():DD.onReady.push(fn);
const start=()=>{DD.started=true;DD.onReady.forEach(f=>f());DD.onReady=[]};

if(!window.gsap||reduce){pt&&pt.remove();$$('.wa').forEach(w=>w.classList.add('on'));DD.started=true;return}
DD.ok=true;
gsap.registerPlugin(ScrollTrigger);

/* smooth scroll */
if(window.Lenis){const l=DD.lenis=new Lenis({lerp:.09,smoothWheel:true});l.on('scroll',ScrollTrigger.update);gsap.ticker.add(t=>l.raf(t*1000));gsap.ticker.lagSmoothing(0)}
$$('a[href^="#"]').forEach(a=>a.addEventListener('click',e=>{const id=a.getAttribute('href');if(id.length>1&&$(id)){e.preventDefault();DD.lenis?DD.lenis.scrollTo(id,{duration:1.4}):$(id).scrollIntoView({behavior:'smooth'})}}));

/* page transition: enter */
if(pt){
  const b=pt.querySelector('b');
  gsap.set(b,{yPercent:0});
  gsap.timeline({delay:.15})
    .to(b,{yPercent:-110,duration:.6,ease:'expo.in'})
    .to(pt,{yPercent:-100,duration:1,ease:'expo.inOut'},'-=.15')
    .add(start,'-=.55')
    .set(pt,{display:'none'});
}else start();
/* page transition: leave */
$$('a[href]').forEach(a=>{
  const h=a.getAttribute('href');
  if(a.target==='_blank'||!h||h.startsWith('#')||/^(https?:|mailto:|tel:|wa\.me)/.test(h))return;
  a.addEventListener('click',e=>{
    if(e.metaKey||e.ctrlKey||e.shiftKey)return;
    e.preventDefault();
    const lab=a.dataset.label||'';
    if(pt){pt.querySelector('b').textContent=lab||'Dijital Duran';gsap.set(pt,{display:'grid',yPercent:100});
      gsap.timeline().to(pt,{yPercent:0,duration:.8,ease:'expo.inOut'}).fromTo(pt.querySelector('b'),{yPercent:110},{yPercent:0,duration:.5,ease:'expo.out'},'-=.3').add(()=>location.href=h,'+=.05')}
    else location.href=h;
  });
});
addEventListener('pageshow',e=>{if(e.persisted&&pt)gsap.set(pt,{display:'none'})});

/* reveal lines / blocks */
DD.ready(()=>{
  $$('[data-rv]').forEach(el=>{const sp=el.querySelectorAll('.rv>span');gsap.from(sp.length?sp:el,{yPercent:sp.length?110:0,y:sp.length?0:40,opacity:sp.length?1:0,duration:1.3,stagger:.08,ease:'expo.out',scrollTrigger:{trigger:el,start:'top 88%'}})});
  $$('[data-fade]').forEach(el=>gsap.from(el,{y:40,opacity:0,duration:1.1,ease:'expo.out',scrollTrigger:{trigger:el,start:'top 90%'}}));
  const wm=$('#wm'); if(wm){const tl=gsap.timeline({scrollTrigger:{trigger:wm,start:'top 92%'}});const lg=wm.querySelector('.wm-logo');if(lg)tl.from(lg,{scale:0,rotate:-140,duration:1.4,ease:'back.out(1.5)'});tl.from('#wm span',{yPercent:110,duration:1.4,stagger:.1,ease:'expo.out'},lg?'-=1.05':0)}
});

/* whatsapp fab */
const wa=$('#wa'); if(wa) ScrollTrigger.create({start:0,end:'max',onUpdate:s=>wa.classList.toggle('on',s.scroll()>innerHeight*.8)});

/* cursor + magnetic */
if(matchMedia('(hover:hover)').matches){
  const cur=$('#cur'), curL=$('#curL');
  if(cur){
    const xT=gsap.quickTo(cur,'x',{duration:.2,ease:'power3'}), yT=gsap.quickTo(cur,'y',{duration:.2,ease:'power3'});
    const lx=gsap.quickTo(curL,'x',{duration:.5,ease:'power3'}), ly=gsap.quickTo(curL,'y',{duration:.5,ease:'power3'});
    addEventListener('pointermove',e=>{xT(e.clientX);yT(e.clientY);lx(e.clientX);ly(e.clientY)});
    $$('[data-cursor]').forEach(el=>{
      el.addEventListener('pointerenter',()=>{curL.textContent=el.dataset.cursor||'İncele';gsap.to(curL,{scale:1,duration:.45,ease:'expo.out'});gsap.to(cur,{scale:0,duration:.2})});
      el.addEventListener('pointerleave',()=>{gsap.to(curL,{scale:0,duration:.4,ease:'expo.out'});gsap.to(cur,{scale:1,duration:.2})});
    });
    $$('a,button').forEach(el=>{if(el.hasAttribute('data-cursor'))return;el.addEventListener('pointerenter',()=>gsap.to(cur,{scale:3.2,duration:.35}));el.addEventListener('pointerleave',()=>gsap.to(cur,{scale:1,duration:.35}))});
  }
  $$('[data-mag]').forEach(m=>{const k=+m.dataset.mag||.3;
    m.addEventListener('pointermove',e=>{const r=m.getBoundingClientRect();gsap.to(m,{x:(e.clientX-r.left-r.width/2)*k,y:(e.clientY-r.top-r.height/2)*k,duration:.5,ease:'power3'})});
    m.addEventListener('pointerleave',()=>gsap.to(m,{x:0,y:0,duration:.9,ease:'elastic.out(1,.4)'}));
  });
}
addEventListener('load',()=>ScrollTrigger.refresh());
})();
/* mobile menu */
(()=>{const nav=document.querySelector('.nav');if(!nav)return;const wrap=nav.querySelector('.nav-r')||nav;
  const lg=nav.querySelector('.logo');const ss=document.querySelector('script[src$="js/site.js"]');const pre=ss?ss.getAttribute('src').replace(/js\/site\.js$/,''):'';
  const L=[['index.html','Ana sayfa'],['index.html#isler','İşler'],['index.html#referanslar','Referanslar'],['hizmetler/index.html','Hizmetler'],['rehber/index.html','Rehber'],['karne.html','Karne testi'],['index.html#iletisim','İletişim']];
  const S=[['bursa-web-tasarim','Web tasarım'],['web-sitesi-fiyatlari','Fiyatlar'],['sosyal-medya-yonetimi-bursa','Sosyal medya'],['reklam-yonetimi-bursa','Reklam'],['google-haritalar-seo-bursa','Google & SEO'],['video-cekim-bursa','Video']];
  const b=document.createElement('button');b.className='mb';b.type='button';b.setAttribute('aria-label','Menüyü aç');b.setAttribute('aria-expanded','false');b.innerHTML='<i></i><i></i>';wrap.appendChild(b);
  const m=document.createElement('div');m.className='mm';m.setAttribute('aria-hidden','true');
  m.innerHTML='<nav>'+L.map(([h,t])=>`<a href="${pre}${h}">${t}</a>`).join('')+'</nav><div class="mm-s">'+S.map(([h,t])=>`<a href="${pre}hizmetler/${h}.html">${t}</a>`).join('')+'</div><a class="mm-wa" href="https://wa.me/905072065717?text=Merhaba%20Duran%2C%20bilgi%20almak%20istiyorum." target="_blank" rel="noopener">WhatsApp\'tan yaz</a>';
  document.body.appendChild(m);
  const set=o=>{m.classList.toggle('on',o);b.classList.toggle('on',o);b.setAttribute('aria-expanded',o);m.setAttribute('aria-hidden',!o);document.documentElement.style.overflow=o?'hidden':'';try{window.DD&&window.DD.lenis&&(o?window.DD.lenis.stop():window.DD.lenis.start())}catch(e){}};
  b.addEventListener('click',()=>set(!m.classList.contains('on')));
  m.addEventListener('click',e=>{if(e.target.closest('a'))set(false)});
  addEventListener('keydown',e=>{if(e.key==='Escape')set(false)});
})();
/* brand logo in header (outside blended nav so colors stay true) */
(()=>{const nav=document.querySelector('.nav');const lg=nav&&nav.querySelector('.logo');if(!lg)return;
  const ss=document.querySelector('script[src$="js/site.js"]');const pre=ss?ss.getAttribute('src').replace(/js\/site\.js$/,''):'';
  const a=document.createElement('a');a.className='nlogo';a.href=pre+'index.html';a.setAttribute('aria-label','Dijital Duran ana sayfa');
  a.innerHTML=`<img src="${pre}img/logo-160.webp" alt="Dijital Duran logo" width="40" height="40">`;document.body.appendChild(a);
  lg.classList.add('has-img');
  const pos=()=>{const r=lg.getBoundingClientRect();a.style.top=(r.top+r.height/2-20)+'px';a.style.left=r.left+'px'};
  pos();addEventListener('resize',pos);addEventListener('load',pos);if(document.fonts)document.fonts.ready.then(pos);
})();
