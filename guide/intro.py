"""RAFIQ guide front door: guide/index.html and guide/ar.html.
A full-screen intro film (video/intro*.mp4, made by intro_video.py) plays by itself, then a minimal bilingual
screen offers three choices: the full guide, the privacy policy, the app.
The old interactive landing (live demo, calculator, setup) is now overview.html / overview-ar.html.
Built by build.py; looks come from intro.css."""
import hashlib, pathlib, os
HERE = os.path.dirname(os.path.abspath(__file__))
CSSV = hashlib.md5(pathlib.Path(HERE, 'intro.css').read_bytes()).hexdigest()[:8]
SITE = 'https://oshakkman.github.io/Rafiq-by-OOS/'
FONTS = 'https://fonts.googleapis.com/css2?family=Unbounded:wght@600;700&family=Readex+Pro:wght@400;500;600&display=swap'
ARW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
ARW_L = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M19 12H5M11 6l-6 6 6 6"/></svg>'

META = {
 'en': dict(title='RAFIQ · Your money coach', desc='Watch the 50-second intro, then read the guide or open the app. Free, private, no sign-up.'),
 'ar': dict(title='RAFIQ · مدرّب مصاريكم', desc='شوفوا المقدّمة، وبعدين اقرأوا الدليل أو افتحوا التطبيق. مجاني، خاص، بدون تسجيل.'),
}

def row(cls, en_href, en, ar_href, ar, n):
    return f'''<li class="opt {cls}"><span class="n u">0{n}</span>
  <a class="en" lang="en" dir="ltr" href="{en_href}" data-lang="en"><span>{en}</span>{ARW}</a>
  <a class="ar" lang="ar" dir="rtl" href="{ar_href}" data-lang="ar"><span>{ar}</span>{ARW_L}</a></li>'''

def page(lang):
    m = META[lang]
    opts = ''.join([
        row('', 'full.html', 'Read the full guide', 'full-ar.html', 'اقرأوا الدليل الكامل', 1),
        row('', '../privacy/', 'Privacy policy', '../privacy/ar.html', 'سياسة الخصوصية', 2),
    ])
    return f'''<!DOCTYPE html>
<html lang="{lang}" dir="ltr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{m['title']}</title>
<meta name="description" content="{m['desc']}">
<meta property="og:title" content="{m['title']}">
<meta property="og:description" content="{m['desc']}">
<meta property="og:image" content="{SITE}guide/video/intro-share.jpg">
<meta name="theme-color" content="#111214">
<link rel="icon" type="image/png" href="img/mark.png">
<link rel="apple-touch-icon" href="../next/icon-180.png">
<link rel="alternate" hreflang="en" href="{SITE}guide/"><link rel="alternate" hreflang="ar" href="{SITE}guide/ar.html">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FONTS}" rel="stylesheet">
<link rel="stylesheet" href="intro.css?{CSSV}">
<script>try{{if(sessionStorage.getItem('rafiq.intro')==='done')document.documentElement.className='seen'}}catch(e){{}}</script>
</head>
<body>
<section class="film" id="film" aria-label="RAFIQ intro film">
  <video id="v" playsinline webkit-playsinline muted autoplay preload="auto" poster="video/intro.jpg" disablepictureinpicture></video>
  <button class="skip" id="skip" type="button"><span lang="en">Skip</span><i aria-hidden="true"></i><span lang="ar">تخطّي</span></button>
  <button class="snd" id="snd" type="button" aria-pressed="false"><span class="eq" aria-hidden="true"><i></i><i></i><i></i></span><span class="lb"><span lang="en">Tap for sound</span><span lang="ar">اضغطوا للصوت</span></span></button>
  <button class="play" id="play" type="button" aria-label="Play · شغّلوا"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l10.5-6.5z"/></svg></button>
  <div class="bar" aria-hidden="true"><i id="bar"></i></div>
</section>

<main class="menu" id="menu">
  <div class="in">
    <header class="hd">
      <img class="mk" src="img/mark.png" alt="" width="64" height="64">
      <h1 class="u">rafiq<i>.</i></h1>
      <p class="tag"><span lang="en">Your money coach.</span><span class="sep" aria-hidden="true"></span><span lang="ar" dir="rtl">مدرّب مصاريكم.</span></p>
    </header>
    <ol class="opts">
      {opts}
      <li class="opt go"><span class="n u">03</span><a href="../next/" data-lang="keep"><span lang="en">Open the app</span><span lang="ar" dir="rtl">افتحوا التطبيق</span>{ARW}</a></li>
    </ol>
    <footer class="ft">
      <button class="replay" id="replay" type="button"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12a8 8 0 1 0 2.4-5.7M4 4v4h4"/></svg><span lang="en">Watch again</span><span lang="ar">شوفوها مرّة ثانية</span></button>
      <p class="more"><a href="overview.html" data-lang="en">Live demo</a><a href="overview-ar.html" data-lang="ar" lang="ar">جرّبوا التطبيق</a></p>
      <p class="by"><span>brought to you by</span><img src="img/logo-white.png" alt="OOS" height="18"></p>
    </footer>
  </div>
</main>
<noscript><style>.film{{display:none}}.menu{{opacity:1;visibility:visible}}</style></noscript>

<script>
(function(){{
var d=document,root=d.documentElement,v=d.getElementById('v'),film=d.getElementById('film'),menu=d.getElementById('menu'),
    snd=d.getElementById('snd'),play=d.getElementById('play'),bar=d.getElementById('bar'),wantSound=false,shown=false;
/* the sharpest file the screen can use: 4K portrait on big, sharp screens with a good connection */
var c=navigator.connection||{{}},px=Math.max(screen.width,screen.height)*(window.devicePixelRatio||1);
var hi=px>=2400&&!c.saveData&&!/(^|-)(2g|3g)$/.test(c.effectiveType||'');
v.src='video/'+(hi?'intro-4k.mp4':'intro.mp4');
function showMenu(){{if(shown)return;shown=true;try{{sessionStorage.setItem('rafiq.intro','done')}}catch(e){{}}
  root.classList.add('done');v.pause();menu.querySelector('a').focus({{preventScroll:true}})}}
function start(){{var p=v.play();if(p&&p.catch)p.catch(function(){{root.classList.add('tap')}})}}
function sound(on){{wantSound=on;v.muted=!on;v.volume=1;snd.setAttribute('aria-pressed',on);snd.classList.toggle('on',on);if(on){{root.classList.remove('tap');start()}}}}
if(root.classList.contains('seen')){{shown=true;root.classList.add('done');v.preload='metadata'}}
else{{start();v.addEventListener('playing',function(){{root.classList.remove('tap');root.classList.add('playing')}})}}
v.addEventListener('timeupdate',function(){{if(v.duration)bar.style.transform='scaleX('+(v.currentTime/v.duration)+')'}});
v.addEventListener('ended',showMenu);
d.getElementById('skip').addEventListener('click',function(e){{e.stopPropagation();showMenu()}});
snd.addEventListener('click',function(e){{e.stopPropagation();sound(v.muted)}});
play.addEventListener('click',function(e){{e.stopPropagation();sound(true)}});
/* a first tap anywhere on the film turns the sound on (browsers only allow sound after a tap) */
film.addEventListener('click',function(){{if(v.muted)sound(true);else if(v.paused)start()}});
d.getElementById('replay').addEventListener('click',function(){{shown=false;root.classList.remove('done','seen');v.currentTime=0;bar.style.transform='scaleX(0)';sound(true)}});
d.addEventListener('keydown',function(e){{if(e.key==='Escape'&&!shown)showMenu()}});
/* remember the language people pick, so the guide and privacy pages open in it */
d.querySelectorAll('[data-lang]').forEach(function(a){{a.addEventListener('click',function(){{var l=a.dataset.lang;if(l!=='keep')try{{localStorage.setItem('rafiq.lang',l)}}catch(e){{}}}})}});
}})();
</script>
</body>
</html>
'''

def build():
    for lang, name in (('en', 'index.html'), ('ar', 'ar.html')):
        open(os.path.join(HERE, name), 'w', encoding='utf-8').write(page(lang))

if __name__ == '__main__':
    build(); print('built index.html, ar.html')
