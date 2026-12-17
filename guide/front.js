/* RAFIQ guide front door: scroll-driven opening, section tones and rail, reveals, tabs, calculator. */
(function(){
var D=document,root=D.documentElement,$=function(s){return D.querySelector(s)},$$=function(s){return [].slice.call(D.querySelectorAll(s))};
var RM=matchMedia('(prefers-reduced-motion: reduce)').matches;
root.classList.add('js');if(RM)root.classList.add('rm');
var clamp=function(x,a,b){a=a||0;b=b==null?1:b;return Math.min(b,Math.max(a,x))},ez=function(x){return x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2};
var H=innerHeight;

/* language links remember the choice */
$$('[data-lang]').forEach(function(a){a.addEventListener('click',function(){try{localStorage.setItem('rafiq.lang',a.dataset.lang)}catch(e){}})});

/* reveal on scroll */
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -10% 0px'});
$$('.rv').forEach(function(e){RM?e.classList.add('in'):io.observe(e)});
$$('.tiles i').forEach(function(t,k){t.style.setProperty('--k',k)});

/* section tones, rail and current label */
var secs=$$('main>section'),two=function(n){return (n<10?'0':'')+n};
var snl=$('#snl');
secs.forEach(function(s,i){var li=D.createElement('li'),a=D.createElement('a'),sp=D.createElement('span'),ic=D.createElement('i');a.href='#'+s.id;sp.textContent=two(i+1)+' · '+s.dataset.name;a.append(sp,ic);li.append(a);snl.append(li)});
var of=$('#snOf');of.textContent=of.dataset.of+' '+two(secs.length);
var snA=$$('#snl a'),navA=$$('.top .mid .lk');
function here(el){var i=secs.indexOf(el);snA.forEach(function(a,k){a.setAttribute('aria-current',k===i)});$('#snN').textContent=two(i+1);$('#snT').textContent=el.dataset.name;
  $('.cur').classList.toggle('off',i<2);navA.forEach(function(a){a.setAttribute('aria-current',a.hash==='#'+el.id||(a.hash==='#guide'&&/^s\d/.test(el.id)))})}
var tio=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;D.body.dataset.tone=e.target.dataset.tone;here(e.target)})},{rootMargin:'-50% 0px -50% 0px'});
secs.forEach(function(s){tio.observe(s)});
here(secs[0]);

/* install animation runs only while seen */
var inst=$('.inst');if(inst)new IntersectionObserver(function(es){es.forEach(function(e){inst.classList.toggle('live',e.isIntersecting&&!RM)})}).observe(inst);

/* setup: the number counts up when seen */
var mini=$('#mini');if(mini){var mo=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;mo.disconnect();
  if(RM){mini.textContent='10.0';return}var t0=performance.now();(function f(t){var p=Math.min(1,(t-t0)/1200),v=10*(1-Math.pow(1-p,3));mini.textContent=v.toFixed(1);if(p<1)requestAnimationFrame(f)})(t0)})},{threshold:.6});mo.observe(mini)}

/* hero: the mark opens into the wordmark */
var hero=$('#hero'),hstg=$('#hstg'),aft=$('#aft'),wm=$('.wm'),tl=$('.wm .tl'),chars=$$('.wm .tl b');
function sizeTail(){wm.classList.add('measure');tl.style.setProperty('--mw',Math.ceil(tl.scrollWidth+2)+'px');wm.classList.remove('measure')}
function portal(){var span=Math.max(1,hero.offsetHeight-H),q=RM?1:clamp(scrollY/span);
  var P=clamp(q/.5),O=clamp((q-.05)/.6),X=clamp((q-.12)/.42),W=clamp((q-.48)/.22),C=clamp((q-.66)/.24);
  hstg.style.setProperty('--p',P);hstg.style.setProperty('--o',O);hstg.style.setProperty('--x',X);hstg.style.setProperty('--w',ez(W));hstg.style.setProperty('--c',ez(C));
  aft.classList.toggle('on',C>.6);
  var n=chars.length;chars.forEach(function(c,k){c.style.setProperty('--a',ez(clamp(X*n*1.15-k-.15)))})}

/* worries: in, struck out, out; then the answer */
var prob=$('#problem'),pls=$$('#problem .ph');
var TL=[[0,300,380,700,820,1000],[1000,1300,1380,1700,1820,2000],[2000,2300,2380,2700,2820,3000],[3000,3350,1e9,1e9,1e9,1e9]];
function sayAt(t){pls.forEach(function(l,i){var a=TL[i];l.style.setProperty('--in',ez(clamp((t-a[0])/(a[1]-a[0]))));l.style.setProperty('--st',ez(clamp((t-a[2])/(a[3]-a[2]))));l.style.setProperty('--out',ez(clamp((t-a[4])/(a[5]-a[4]))))})}
function prog(el){var r=el.getBoundingClientRect();return clamp(-r.top/Math.max(1,el.offsetHeight-H))}

/* bands tilt into place */
var bands=$$('.band');
function depth(){if(RM)return;for(var i=0;i<bands.length;i++){var b=bands[i],r=b.getBoundingClientRect(),e=clamp((H-r.top)/(H*.8)),l=clamp((-r.top-Math.max(0,r.height-H))/H);b.style.setProperty('--e',e.toFixed(3));b.style.setProperty('--l',l.toFixed(3))}}

var top=$('#top'),mm=$('#mm'),mb=$('#mb'),bar=$('#prog');
function onScroll(){portal();depth();top.classList.toggle('clear',scrollY<hero.offsetHeight-H*.6&&mm.hidden);
  bar.style.transform='scaleX('+clamp(scrollY/Math.max(1,root.scrollHeight-H))+')';
  sayAt(RM?9e9:clamp(prog(prob)/.85)*3400)}
var tick=false;addEventListener('scroll',function(){if(tick)return;tick=true;requestAnimationFrame(function(){tick=false;onScroll()})},{passive:true});
addEventListener('resize',function(){H=innerHeight;sizeTail();onScroll()});

/* mobile menu */
var ml=(mb.dataset.l||'|').split('|');
function setM(o){mb.setAttribute('aria-expanded',o);mb.setAttribute('aria-label',o?ml[1]:ml[0]);mm.hidden=!o;onScroll()}
mb.addEventListener('click',function(){setM(mm.hidden)});mm.addEventListener('click',function(e){if(e.target.closest('a'))setM(false)});
addEventListener('keydown',function(e){if(e.key==='Escape'&&!mm.hidden){setM(false);mb.focus()}});

/* four screens: tabs */
var tabs=$$('.tab'),tps=$$('.tp'),rtl=root.dir==='rtl';
function pick(i,f){tabs.forEach(function(b,k){b.setAttribute('aria-selected',k===i);b.tabIndex=k===i?0:-1});tps.forEach(function(p,k){p.hidden=k!==i});if(f)tabs[i].focus()}
tabs.forEach(function(b,i){b.addEventListener('click',function(){pick(i)});b.addEventListener('keydown',function(e){var m={ArrowDown:1,ArrowUp:-1,ArrowRight:rtl?-1:1,ArrowLeft:rtl?1:-1}[e.key];if(m){e.preventDefault();pick((i+m+tabs.length)%tabs.length,true)}})});

/* your own number */
var i1=$('#i1'),i2=$('#i2'),i3=$('#i3'),res=$('#res'),dots=$('#dots'),cur=19.1,raf;
function calc(){var c=+i1.value,b=+i2.value,d=+i3.value;$('#o1').textContent=c;$('#o2').textContent=b;$('#o3').textContent=d;
  var to=Math.max(0,Math.floor((c-b)/d*10)/10),from=cur,t0=performance.now();cancelAnimationFrame(raf);
  (function f(t){var p=Math.min(1,(t-t0)/350),e=1-Math.pow(1-p,3);cur=from+(to-from)*e;res.textContent=cur.toFixed(1);if(p<1)raf=requestAnimationFrame(f);else{cur=to;res.textContent=to.toFixed(1)}})(t0);
  res.parentNode.classList.toggle('zero',to<=0);
  var h='';for(var k=0;k<d;k++)h+='<i'+(k===0?' class="t"':'')+'></i>';dots.innerHTML=h}
[i1,i2,i3].forEach(function(x){x.addEventListener('input',calc)});calc();

sizeTail();if(D.fonts&&D.fonts.ready)D.fonts.ready.then(function(){sizeTail();onScroll()});
onScroll();addEventListener('load',onScroll);
})();
