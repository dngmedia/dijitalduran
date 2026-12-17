(()=>{
const D=window.DD; if(!D||!D.ok)return;
const {$,$$}=D;
gsap.set('#ch1 .rv>span',{yPercent:110});
D.ready(()=>{
  gsap.to('#ch1 .rv>span',{yPercent:0,duration:1.4,ease:'expo.out'});
  gsap.from('#cover',{y:120,scale:.94,duration:1.6,ease:'expo.out',delay:.15});
});
/* cover: unclip + inner parallax */
gsap.fromTo('#coverImg',{scale:1.15},{scale:1,ease:'none',scrollTrigger:{trigger:'#cover',start:'top bottom',end:'bottom top',scrub:true}});
gsap.to('#cover',{borderRadius:0,ease:'none',scrollTrigger:{trigger:'#cover',start:'top 60%',end:'bottom 40%',scrub:true}});
/* goal word scrub */
const gw=D.split($('#goal'));gsap.set(gw,{opacity:.15});
gsap.to(gw,{opacity:1,stagger:.04,ease:'none',scrollTrigger:{trigger:'.two',start:'top 70%',end:'bottom 60%',scrub:true}});
/* long page scroller */
const img=$('#scImg');
if(img){gsap.matchMedia().add('(min-width:861px)',()=>{
  ScrollTrigger.create({trigger:'#scroller',start:'top top',end:'bottom bottom',scrub:true,onUpdate:s=>{const v=img.parentElement;gsap.set(img,{y:-(img.offsetHeight-v.offsetHeight)*s.progress})}});
  gsap.from('.sc-win',{rotateX:16,y:60,scale:.92,transformPerspective:1400,transformOrigin:'center bottom',ease:'none',scrollTrigger:{trigger:'#scroller',start:'top bottom',end:'top top',scrub:true}});
})}
/* phone */
gsap.fromTo('#mobPh',{y:120,rotate:-8},{y:-60,rotate:3,ease:'none',scrollTrigger:{trigger:'.mob',start:'top bottom',end:'bottom top',scrub:true}});
gsap.from('.next',{borderRadius:'90px 90px 0 0',scrollTrigger:{trigger:'.next',start:'top bottom',end:'top 40%',scrub:true}});
/* next image follows cursor */
const nx=$('.next'), ni=$('.next-f');
if(matchMedia('(hover:hover)').matches&&nx){
  const xT=gsap.quickTo(ni,'x',{duration:.8,ease:'power3'}),yT=gsap.quickTo(ni,'y',{duration:.8,ease:'power3'});
  nx.addEventListener('pointermove',e=>{const r=nx.getBoundingClientRect();xT((e.clientX-r.left-r.width*.7)*.25);yT((e.clientY-r.top-r.height/2)*.25)});
}
})();
