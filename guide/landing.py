"""RAFIQ overview page ("Get to know RAFIQ"): guide/overview.html (EN) and guide/overview-ar.html (AR).
The guide's front door (index.html / ar.html) is made by front.py and links here as the live demo.
Short, interactive, made for launch and sharing. The full magazine guide lives in full.html / full-ar.html.
Built by build.py; looks come from landing.css."""
import hashlib, pathlib
CSSV = hashlib.md5(pathlib.Path(__file__).with_name('landing.css').read_bytes()).hexdigest()[:8]

T = {
'en': dict(
  title='RAFIQ · Know what you can spend today',
  desc='One number every morning: what you can safely spend and still reach payday. Free, private, no sign-up. Try the live demo.',
  kick='Get to know RAFIQ',
  sub='Your money coach. One calm number every morning: what you can safely spend today and still reach payday. Free, private, on any phone, tablet or computer.',
  try_='Try the live demo', tour='Take the guided tour', demo='The real app, with sample numbers. Tap anything.',
  wH='What it does, in three lines.',
  calcH='Try your own number.', calcS='Move the sliders. RAFIQ does this every morning, with your bills, debts and regular costs.',
  cl=('Cash now', 'Bills and debt payments before payday', 'Days to payday'), res='safe to spend today', per='JOD',
  calcN='A simplified version, to get a feel. The app counts everything.',
  setH='set up in 2 minutes.', bubble=('Tap Share.', 'Then Add to Home Screen.', 'Open RAFIQ. Done.'), a2h='Add to Home Screen',
  vidH='Watch the 30-second setup.', snd=('Sound on', 'Sound off'),
  full='Read the full guide', fullS='Every screen, every number, explained.',
  free='Free', priv='Private', nosign='No sign-up', off='Works offline', anyd='Any device',
  dev=('Android', 'Chrome menu ⋮, then Add to Home screen.', 'iPad, Windows, Mac', 'Open the link in any browser. Bookmark it, or tap Install in the address bar.')),
'ar': dict(
  title='RAFIQ · اعرفوا قديش بتقدروا تصرفوا اليوم',
  desc='رقم واحد كل صبح: قديش بتقدروا تصرفوا بأمان وتضلّوا واصلين للراتب. مجاني، خاص، بدون تسجيل. جرّبوه هلّق.',
  kick='تعرّفوا على RAFIQ',
  sub='مدرّب مصاريكم. رقم واحد هادي كل صبح: قديش بتقدروا تصرفوا اليوم بأمان وتضلّوا واصلين للراتب. مجاني، خاص، على أي تلفون أو تابلت أو كمبيوتر.',
  try_='جرّبوا التطبيق', tour='خذوا جولة', demo='هاد التطبيق الحقيقي بأرقام مثال، وواجهته بالإنجليزي حالياً. اضغطوا على أي اشي.',
  wH='شو بيعمل، بثلاث سطور.',
  calcH='جرّبوا رقمكم.', calcS='حرّكوا المؤشرات. RAFIQ بيعمل هالحسبة كل صبح، مع فواتيركم وديونكم ومصاريفكم الثابتة.',
  cl=('المصاري اللي معكم', 'فواتير وأقساط قبل الراتب', 'أيام لحد الراتب'), res='آمن تصرفوه اليوم', per='JOD',
  calcN='نسخة مبسّطة عشان تاخدوا فكرة. التطبيق بيحسب كل اشي.',
  setH='جهّزوه بدقيقتين.', bubble=('اضغطوا مشاركة.', 'وبعدين Add to Home Screen.', 'افتحوا RAFIQ. خلصنا.'), a2h='Add to Home Screen',
  vidH='شوفوا التجهيز بـ 30 ثانية.', snd=('شغّلوا الصوت', 'سكّروا الصوت'),
  full='اقرأوا الدليل الكامل', fullS='كل شاشة وكل رقم، مشروح.',
  free='مجاني', priv='خاص', nosign='بدون تسجيل', off='بيشتغل بدون إنترنت', anyd='على أي جهاز',
  dev=('أندرويد', 'من قائمة Chrome ⋮، اختاروا Add to Home screen.', 'آيباد، ويندوز، ماك', 'افتحوا الرابط بأي متصفح. احفظوه بالمفضّلة، أو اضغطوا Install بشريط العنوان.')),
}

def landing(c, ICON, dot, by, FONTS, APP, SITE):
    t = T[c['lang']]; ar = c['lang'] == 'ar'
    me, other = ('ar', 'en') if ar else ('en', 'ar')
    other_url = 'overview.html' if ar else 'overview-ar.html'
    full = c['file']
    redirect = "if(s==='en')location.replace('overview.html');" if ar else "if(s==='ar'||(!s&&/^ar/i.test(navigator.language||'')))location.replace('overview-ar.html');"
    arrow = f'<span class="arw">{ICON["arrow"]}</span>'
    vid = f'video/setup-{c["lang"]}'
    how = ''.join(f'<li><span class="n u">0{k+1}</span><p><b>{a}</b> {b}</p></li>' for k, (a, b) in enumerate(c['how']))
    steps = ''.join(f'<li><span class="ic">{ICON[i]}</span><div><h3>{h}</h3><p>{p}</p></div></li>' for i, h, p in c['steps'])
    vals = ''.join(f'<li><h3>{a}</h3><p>{b}</p></li>' for a, b in c['vals'][:3])
    chips = ''.join(f'<li>{x}</li>' for x in (t['free'], t['priv'], t['nosign'], t['off'], t['anyd']))
    share = '<svg viewBox="0 0 24 24"><path d="M8.5 9.5H6.5v11h11v-11h-2"/><path d="M12 3v11M8.5 6.5L12 3l3.5 3.5"/></svg>'
    plus = '<svg viewBox="0 0 24 24"><rect x="4" y="4" width="16" height="16" rx="4"/><path d="M12 8v8M8 12h8"/></svg>'
    back = '<svg viewBox="0 0 24 24"><path d="M14 6l-6 6 6 6"/></svg>'
    book = '<svg viewBox="0 0 24 24"><path d="M4 5.5A2.5 2.5 0 016.5 3H20v15H6.5A2.5 2.5 0 004 20.5zM4 20.5A2.5 2.5 0 006.5 23H20v-5"/></svg>'
    return f'''<!DOCTYPE html>
<html lang="{c['lang']}" dir="{c['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<meta property="og:title" content="{t['title']}">
<meta property="og:description" content="{t['desc']}">
<meta property="og:image" content="{SITE}guide/{vid}.jpg">
<meta name="theme-color" content="#F4F2ED">
<link rel="icon" type="image/png" href="img/mark.png">
<link rel="alternate" hreflang="en" href="{SITE}guide/overview.html"><link rel="alternate" hreflang="ar" href="{SITE}guide/overview-ar.html">
<script>try{{var s=localStorage.getItem('rafiq.lang');{redirect}}}catch(e){{}}</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FONTS}" rel="stylesheet">
<link rel="stylesheet" href="landing.css?{CSSV}">
</head>
<body class="{me}">
<header class="top"><div class="wrap">
  <a class="brand" href="{c['home']}"><img src="img/mark.png" alt=""><span class="u">rafiq<i>.</i></span></a>
  <nav><a class="lnk" href="{full}">{t['full']}</a><a class="lang" href="{other_url}" data-lang="{other}" hreflang="{other}">{c['switch']}</a><a class="btn sm" href="{APP}">{c['open']}{arrow}</a></nav>
</div></header>

<main>
<section class="hero"><div class="wrap">
  <div class="copy">
    <p class="kk">{t['kick']}</p>
    <h1>{dot(c['h1'])}</h1>
    <p class="sub">{t['sub']}</p>
    <div class="ctas"><a class="btn big" href="{APP}">{c['cta']}{arrow}</a><button class="ghost" id="tourBtn" type="button"><span class="pulse"></span>{t['tour']}</button></div>
    <ul class="chips">{chips}</ul>
  </div>
  <div class="demo" id="demo">
    <div class="glow" aria-hidden="true"></div>
    <div class="screen"><iframe id="app" title="RAFIQ live demo" src="{APP}?demo=1" loading="eager"></iframe></div>
    <p class="dnote"><span class="live"></span>{t['demo']}</p>
  </div>
</div></section>

<section class="three"><div class="wrap">
  <h2>{dot(t['wH'])}</h2>
  <ol class="how">{how}</ol>
  <ul class="vals">{vals}</ul>
</div></section>

<section class="calc"><div class="wrap">
  <div class="ch"><h2>{dot(t['calcH'])}</h2><p>{t['calcS']}</p></div>
  <div class="cbox">
    <div class="sl">
      <label><span>{t['cl'][0]}</span><output id="o1" class="u">420</output><input type="range" id="i1" min="0" max="2000" step="10" value="420"></label>
      <label><span>{t['cl'][1]}</span><output id="o2" class="u">190</output><input type="range" id="i2" min="0" max="1000" step="5" value="190"></label>
      <label><span>{t['cl'][2]}</span><output id="o3" class="u">12</output><input type="range" id="i3" min="1" max="31" step="1" value="12"></label>
    </div>
    <div class="out"><p class="res"><b class="u" id="res">19.1</b><span class="u cur">{t['per']}</span></p><p class="rl">{t['res']}</p>
      <div class="dots" id="dots" aria-hidden="true"></div><p class="cn">{t['calcN']}</p></div>
  </div>
</div></section>

<section class="setup"><div class="wrap">
  <div class="sh"><h2>{dot(t['setH'])}</h2></div>
  <div class="sgrid">
    <div class="pointer" aria-hidden="true">
      <div class="ph">
        <div class="st s1"><div class="bub">{t['bubble'][0]}</div><div class="fing">&#x1F447;</div></div>
        <div class="st s2"><div class="menu"><span>{share}Copy</span><span class="hi">{plus}{t['a2h']}</span><span>{book}Add Bookmark</span></div><div class="bub b2">{t['bubble'][1]}</div><div class="fing f2">&#x1F447;</div></div>
        <div class="st s3"><div class="home"><span></span><span></span><span class="app"><img src="img/mark.png" alt=""><em>RAFIQ</em></span><span></span></div><div class="bub b3">{t['bubble'][2]}</div></div>
        <div class="bar"><i>{back}</i><b>oshakkman.github.io</b><i class="sh">{share}</i></div>
      </div>
    </div>
    <div><ol class="steps">{steps}</ol><dl class="devs"><div><dt>{t['dev'][0]}</dt><dd>{t['dev'][1]}</dd></div><div><dt>{t['dev'][2]}</dt><dd>{t['dev'][3]}</dd></div></dl></div>
  </div>
  <div class="vid"><div class="vbox"><video id="v" src="{vid}.mp4" poster="{vid}.jpg" playsinline muted loop preload="metadata" width="1080" height="1350"></video>
    <button class="snd" id="snd" type="button" aria-pressed="false"><span class="eq"><i></i><i></i><i></i></span><em>{t['snd'][0]}</em></button></div>
    <div><h3>{t['vidH']}</h3><p class="vcta"><a class="btn big gold" href="{APP}">{c['cta']}{arrow}</a></p></div></div>
</div></section>

<section class="priv"><div class="wrap">
  <span class="ic">{ICON['lock']}</span><h2>{dot(c['pH'])}</h2><p>{c['pS']} <a href="{c['priv']}">{c['pL']}</a></p>
</div></section>

<section class="final"><div class="wrap">
  <h2>{dot(c['fH'])}</h2><p>{c['fS']}</p>
  <div class="ctas cc"><a class="btn big" href="{APP}">{c['cta']}{arrow}</a></div>
  <div class="more"><a href="{full}"><b>{t['full']}</b><span>{t['fullS']}</span>{arrow}</a><a href="{c['pdf']}" download><b>{c['dl']}</b><span>PDF · A4</span><span class="arw">{ICON['down']}</span></a></div>
  <figure class="qr"><img src="img/qr.svg" alt=""><figcaption>{c['pdf_scan']}</figcaption></figure>
</div></section>
</main>

<footer class="wrap">
  {by(c)}
  <p class="legal">{c['legal']}</p>
  <p class="links"><a href="{c['priv']}">{c['pL']}</a><a href="{full}">{t['full']}</a><a href="{other_url}" data-lang="{other}" hreflang="{other}">{c['switch']}</a></p>
</footer>

<script>
try{{localStorage.setItem('rafiq.lang','{me}')}}catch(e){{}}
document.querySelectorAll('[data-lang]').forEach(function(a){{a.addEventListener('click',function(){{try{{localStorage.setItem('rafiq.lang',a.dataset.lang)}}catch(e){{}}}})}});
/* live demo + guided tour */
var fr=document.getElementById('app');
document.getElementById('tourBtn').addEventListener('click',function(){{
  document.getElementById('demo').scrollIntoView({{behavior:'smooth',block:'center'}});
  setTimeout(function(){{try{{fr.contentWindow.RAFIQ.tour()}}catch(e){{fr.src='{APP}?demo=1&tour=1'}}}},450)}});
/* your own number */
var i1=document.getElementById('i1'),i2=document.getElementById('i2'),i3=document.getElementById('i3'),res=document.getElementById('res'),dots=document.getElementById('dots'),cur=19.1,raf;
function calc(){{var c=+i1.value,b=+i2.value,d=+i3.value;document.getElementById('o1').textContent=c;document.getElementById('o2').textContent=b;document.getElementById('o3').textContent=d;
  var to=Math.max(0,Math.floor((c-b)/d*10)/10),from=cur,t0=performance.now();cancelAnimationFrame(raf);
  (function f(t){{var p=Math.min(1,(t-t0)/350),e=1-Math.pow(1-p,3);cur=from+(to-from)*e;res.textContent=cur.toFixed(1);if(p<1)raf=requestAnimationFrame(f);else{{cur=to;res.textContent=to.toFixed(1)}}}})(t0);
  res.parentNode.classList.toggle('zero',to<=0);
  var h='';for(var k=0;k<d;k++)h+='<i'+(k===0?' class="t"':'')+'></i>';dots.innerHTML=h;
  [i1,i2,i3].forEach(function(x){{x.style.setProperty('--p',(x.value-x.min)/(x.max-x.min)*100+'%')}})}}
[i1,i2,i3].forEach(function(x){{x.addEventListener('input',calc)}});calc();
/* video: plays when seen; music starts on the first tap anywhere (browsers block sound before that) */
var v=document.getElementById('v'),snd=document.getElementById('snd'),userMuted=false,L=['{t['snd'][0]}','{t['snd'][1]}'];
function setSnd(on){{v.muted=!on;v.volume=.55;snd.setAttribute('aria-pressed',on);snd.querySelector('em').textContent=on?L[1]:L[0];snd.classList.toggle('on',on);if(on){{var p=v.play();if(p&&p.catch)p.catch(function(){{}})}}}}
snd.addEventListener('click',function(e){{e.stopPropagation();touched=true;userMuted=!v.muted;setSnd(v.muted)}});
var seen=false,touched=false;
function tryPlay(){{var p=v.play();if(p&&p.catch)p.catch(function(){{if(!v.muted){{setSnd(false);var q=v.play();if(q&&q.catch)q.catch(function(){{}})}}}})}}
if('IntersectionObserver' in window){{new IntersectionObserver(function(es){{es.forEach(function(e){{seen=e.isIntersecting;if(seen)tryPlay();else v.pause()}})}},{{threshold:.5}}).observe(v)}}
function firstTouch(e){{if(touched||(e&&e.target&&e.target.closest&&e.target.closest('#snd')))return;touched=true;if(!userMuted){{v.muted=false;v.volume=.55;snd.setAttribute('aria-pressed',true);snd.querySelector('em').textContent=L[1];snd.classList.add('on');if(seen)tryPlay()}}}}
addEventListener('pointerdown',firstTouch);addEventListener('keydown',firstTouch);
/* reveal */
if('IntersectionObserver' in window){{document.documentElement.classList.add('js');var ro=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{e.target.classList.add('in');ro.unobserve(e.target)}}}})}},{{rootMargin:'0px 0px -10% 0px'}});document.querySelectorAll('.three h2,.how li,.vals li,.cbox,.pointer,.steps li,.vid,.priv .wrap,.final .wrap').forEach(function(x){{ro.observe(x)}})}}
</script>
</body>
</html>
'''
