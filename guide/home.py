"""The RAFIQ guide: one landing page, guide/index.html (EN) and guide/ar.html (AR).
Header: English, العربية, Privacy policy, Open RAFIQ. Nothing else.
Three sections: 1 What it is (white), 2 What you get (blue), 3 How to start (yellow).
Section 2 is hands-on: phone screens you tap or swipe, the real app with sample numbers,
and a small calculator. Each plays once by itself the first time it comes into view.
Looks: home.css. Motion: home.js. Run:  python3 guide/build.py"""
import hashlib, pathlib, re
HERE = pathlib.Path(__file__).parent
V = lambda f: hashlib.md5((HERE / f).read_bytes()).hexdigest()[:8]
APP = '../next/'
SITE = 'https://oshakkman.github.io/Rafiq-by-OOS/'
FONTS = ('https://fonts.googleapis.com/css2?family=Unbounded:wght@500;600;700&family=Readex+Pro:wght@300;400;500;600'
         '&family=Alexandria:wght@600;700;800&display=swap')

ICON = {
 'safari': '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9.5"/><path d="M15.5 8.5l-2.2 4.8-4.8 2.2 2.2-4.8z"/></svg>',
 'share': '<svg viewBox="0 0 24 24"><path d="M8.5 9.5H6.5v11h11v-11h-2"/><path d="M12 3v11M8.5 6.5L12 3l3.5 3.5"/></svg>',
 'spark': '<svg viewBox="0 0 24 24"><path d="M12 3v4M12 17v4M3 12h4M17 12h4M5.6 5.6l2.8 2.8M15.6 15.6l2.8 2.8M18.4 5.6l-2.8 2.8M8.4 15.6l-2.8 2.8"/></svg>',
 'arrow': '<svg viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 'down': '<svg viewBox="0 0 24 24"><path d="M12 5v14M6 13l6 6 6-6"/></svg>',
 'free': '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9.5"/><path d="M8 12.5l2.7 2.7L16 9.8"/></svg>',
 'smart': '<svg viewBox="0 0 24 24"><path d="M9 18h6M10 21h4M12 3a6 6 0 00-3.5 10.9c.6.5 1 1.2 1 2V16h5v-.1c0-.8.4-1.5 1-2A6 6 0 0012 3z"/></svg>',
 'lock': '<svg viewBox="0 0 24 24"><rect x="5" y="10.5" width="14" height="10" rx="2.5"/><path d="M8.5 10.5V7.5a3.5 3.5 0 017 0v3"/></svg>',
 'hand': '<svg viewBox="0 0 24 24"><path d="M9 11V5.5a1.5 1.5 0 013 0V10m0-1a1.5 1.5 0 013 0v2m0-1a1.5 1.5 0 013 0v4.5c0 3.6-2.4 6.5-6 6.5-2.4 0-3.8-1-5-2.8L5 15.5a1.4 1.4 0 012.2-1.7L9 15.5"/></svg>',
}

T = {
'en': dict(
  lang='en', dir='ltr', priv='../privacy/',
  title='RAFIQ · Your free money coach',
  desc='RAFIQ is a free money coach on your phone. A safe amount to spend each day, and a plan for bills, debts and payday.',
  langs=('English', 'العربية'), privacy='Privacy policy', open='Open RAFIQ', by='by OOS',
  l1='What it is', h1='More than a number. A money coach.',
  lead='See what you can spend today. Plan your bills, debts and payday.',
  slogan='Free. Smart. Private.',
  feats=[('free', 'Free', 'No sign-up'), ('smart', 'Smart', 'Score and tips'), ('lock', 'Private', 'Stays on your phone')],
  cta='Get started', more='See what you get',
  l2='What you get', h2='Your money, clear at a glance.',
  tabs=[('today', 'Today', 'What you can spend today.'), ('ahead', 'Ahead', 'Your next 45 days.'),
        ('debts', 'Debts', 'Your debt-free date.'), ('coach', 'Coach', 'Your money score and tips.')],
  hint='Tap a screen, or swipe.', live='Try it live', back='Back to screens',
  liveNote='Sample numbers. Tap anything.', tour='Show me around',
  cH='Try your number.', cl=('Cash now', 'Due before payday', 'Days to payday'),
  per='JOD a day', cNote='RAFIQ works this out for you, every day.', drag='Drag me',
  l3='How to start', h3='Ready in 2 minutes.',
  steps=[('safari', 'Open the link in Safari'), ('share', 'Tap Share, then Add to Home Screen'), ('spark', 'Open RAFIQ, tap “Set up in 2 minutes”')],
  android='Android: Chrome menu ⋮, then Add to Home screen.',
  qr='Scan to open', legal='RAFIQ helps you plan. It is not financial advice.'),

'ar': dict(
  lang='ar', dir='rtl', priv='../privacy/ar.html',
  title='RAFIQ · مدرّبكم المالي المجاني',
  desc='RAFIQ مدرّب مصاري مجاني على تلفونكم. مبلغ آمن تصرفوه كل يوم، وخطة للفواتير والديون والراتب.',
  langs=('English', 'العربية'), privacy='سياسة الخصوصية', open='افتحوا RAFIQ', by='من OOS',
  l1='شو هو', h1='أكثر من رقم. مدرّب مصاري.',
  lead='اعرفوا قديش بتقدروا تصرفوا اليوم. وخطّطوا لفواتيركم وديونكم وراتبكم.',
  slogan='مجاني. ذكي. خاص.',
  feats=[('free', 'مجاني', 'بدون تسجيل'), ('smart', 'ذكي', 'علامة ونصايح'), ('lock', 'خاص', 'بيضل على تلفونكم')],
  cta='بلّشوا هلأ', more='شوفوا شو بتاخدوا',
  l2='شو بتاخدوا', h2='مصاريكم واضحة من أول نظرة.',
  tabs=[('today', 'Today', 'قديش بتقدروا تصرفوا اليوم.'), ('ahead', 'Ahead', 'الـ 45 يوم الجايين.'),
        ('debts', 'Debts', 'إمتى بتخلصوا ديونكم.'), ('coach', 'Coach', 'علامة مصاريكم ونصايح.')],
  hint='اضغطوا على شاشة، أو اسحبوا.', live='جرّبوه مباشر', back='ارجعوا للشاشات',
  liveNote='أرقام تجريبية. اضغطوا على أي اشي.', tour='خدوني بجولة',
  cH='جرّبوا رقمكم.', cl=('المصاري اللي معكم', 'المستحق قبل الراتب', 'أيام لحد الراتب'),
  per='دينار باليوم', cNote='RAFIQ بيحسبها عنكم كل يوم.', drag='اسحبوني',
  l3='كيف تبلّشوا', h3='جاهز بدقيقتين.',
  steps=[('safari', 'افتحوا الرابط على Safari'), ('share', 'اضغطوا مشاركة، وبعدين Add to Home Screen'), ('spark', 'افتحوا RAFIQ واضغطوا Set up in 2 minutes')],
  android='أندرويد: قائمة Chrome ⋮، وبعدين Add to Home screen.',
  qr='امسحوا وافتحوا', legal='RAFIQ بيساعدكم تخطّطوا. مش نصيحة مالية.'),
}


def dot(s):
    """Headlines end in a gold full stop."""
    return s[:-1] + '<i>.</i>' if s.endswith('.') else s


def page(t):
    ar = t['lang'] == 'ar'
    me = t['lang']
    redirect = ("if(s==='en')location.replace('index.html');" if ar
                else "if(s==='ar'||(!s&&/^ar/i.test(navigator.language||'')))location.replace('ar.html');")
    arw = f'<span class="arw" aria-hidden="true">{ICON["arrow"]}</span>'
    cur = ' aria-current="page"'
    en_cur, ar_cur = ('', cur) if ar else (cur, '')
    lang_sw = (f'<a href="index.html" data-lang="en" hreflang="en" lang="en"{en_cur}>{t["langs"][0]}</a>'
               f'<a href="ar.html" data-lang="ar" hreflang="ar" lang="ar"{ar_cur}>{t["langs"][1]}</a>')
    ph = lambda img, cls: f'<figure class="ph {cls}"><img src="img/{img}.jpg" alt="" width="780" height="1688" decoding="async"></figure>'
    lab = lambda n, s: f'<p class="lab rv"><span class="n" dir="ltr">0{n}</span>{s}</p>'

    feats = ''.join(f'<li class="rv" style="--d:{k+4}"><span class="ic">{ICON[i]}</span><b>{h}</b><span>{s}</span></li>'
                    for k, (i, h, s) in enumerate(t['feats']))
    tabs = ''.join(f'<button class="tab" type="button" role="tab" data-i="{k}" aria-selected="{str(k == 0).lower()}">'
                   f'<b dir="ltr">{n}</b><i class="fill"></i></button>' for k, (_, n, _d) in enumerate(t['tabs']))
    descs = ''.join(f'<p class="desc{" on" if k == 0 else ""}" data-i="{k}">{d}</p>' for k, (_, _n, d) in enumerate(t['tabs']))
    screens = ''.join(f'<img class="scr{" on" if k == 0 else ""}" data-i="{k}" src="img/{img}.jpg" alt="RAFIQ {n}" width="780" height="1688" loading="lazy" decoding="async">'
                      for k, (img, n, _d) in enumerate(t['tabs']))
    steps = ''.join(f'<li class="rv" style="--d:{k+2}"><span class="sn" dir="ltr">{k+1}</span><span class="ic">{ICON[i]}</span><p>{x}</p></li>'
                    for k, (i, x) in enumerate(t['steps']))
    cl = t['cl']
    sl = lambda k, mx, st, v: (f'<label class="sl"><span class="sk">{cl[k-1]}</span><output id="o{k}" dir="ltr">{v}</output>'
                               f'<input type="range" id="i{k}" min="{1 if k == 3 else 0}" max="{mx}" step="{st}" value="{v}" dir="ltr"></label>')

    head = f'''<!DOCTYPE html>
<html lang="{t['lang']}" dir="{t['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<meta property="og:title" content="{t['title']}">
<meta property="og:description" content="{t['desc']}">
<meta property="og:image" content="{SITE}guide/img/today.jpg">
<meta name="theme-color" content="#FFFFFF">
<link rel="icon" type="image/png" href="img/mark.png">
<link rel="alternate" hreflang="en" href="{SITE}guide/"><link rel="alternate" hreflang="ar" href="{SITE}guide/ar.html">
<script>try{{var s=localStorage.getItem('rafiq.lang');{redirect}}}catch(e){{}}document.documentElement.classList.add('js')</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FONTS}" rel="stylesheet">
<link rel="stylesheet" href="home.css?{V('home.css')}">
</head>
'''
    body = f'''<body class="{me}">

<header class="top">
  <div class="wrap top-in">
    <a class="brand" href="#what" aria-label="RAFIQ"><img src="img/mark.png" alt="" width="30" height="30"><span class="nm" dir="ltr">RAFIQ</span><span class="byo">{t['by']}</span></a>
    <span class="lang">{lang_sw}</span>
    <a class="priv" href="{t['priv']}">{t['privacy']}</a>
    <a class="btn sm" href="{APP}">{t['open']}</a>
  </div>
  <i class="pg" aria-hidden="true"></i>
</header>

<main>
<section id="what" class="s1">
  <div class="wrap s1-in">
    <div class="tx">
      {lab(1, t['l1'])}
      <h1 class="rv" style="--d:1">{dot(t['h1'])}</h1>
      <p class="lead rv" style="--d:2">{t['lead']}</p>
      <p class="slogan rv" style="--d:3">{t['slogan'].replace('.', '<i>.</i>')}</p>
      <ul class="feats">{feats}</ul>
      <p class="ctas rv" style="--d:7"><a class="btn" href="{APP}">{t['cta']}{arw}</a><a class="txt" href="#get">{t['more']}<span class="dn" aria-hidden="true">{ICON['down']}</span></a></p>
    </div>
    <div class="fan" aria-hidden="true">{ph('ahead', 'f1')}{ph('today', 'f2')}{ph('coach', 'f3')}</div>
  </div>
</section>

<section id="get" class="s2">
  <div class="wrap">
    <div class="s2-top">
      <div class="tx">
        {lab(2, t['l2'])}
        <h2 class="rv" style="--d:1">{dot(t['h2'])}</h2>
        <div class="tabs rv" style="--d:2" role="tablist">{tabs}</div>
        <div class="descs rv" style="--d:3">{descs}</div>
        <p class="hint" aria-hidden="true"><span class="ic">{ICON['hand']}</span>{t['hint']}</p>
        <p class="lv rv" style="--d:4"><button class="live" type="button" data-on="{t['live']}" data-off="{t['back']}"><span class="dotl"></span><span class="lt">{t['live']}</span></button><button class="tour" type="button">{t['tour']}</button></p>
        <p class="lnote">{t['liveNote']}</p>
      </div>
      <div class="stage rv" style="--d:1">
        <div class="ph3"><div class="scrn">{screens}<div class="lvbox"></div></div></div>
        <div class="shadow" aria-hidden="true"></div>
      </div>
    </div>

    <div class="calc rv">
      <div class="ch"><h3>{dot(t['cH'])}</h3><p>{t['cNote']}</p></div>
      <div class="cs">
        {sl(1, 2000, 10, 420)}
        {sl(2, 1000, 5, 190)}
        {sl(3, 31, 1, 12)}
        <span class="drag" aria-hidden="true"><span class="ic">{ICON['hand']}</span>{t['drag']}</span>
      </div>
      <div class="res"><b id="res" dir="ltr">19.1</b><span>{t['per']}</span><div class="days" id="days" aria-hidden="true"></div></div>
    </div>
  </div>
</section>

<section id="start" class="s3">
  <div class="wrap">
    {lab(3, t['l3'])}
    <h2 class="rv" style="--d:1">{dot(t['h3'])}</h2>
    <div class="go">
      <ol class="steps">{steps}</ol>
      <div class="qrc rv" style="--d:3">
        <img src="img/qr.svg" alt="" width="128" height="128">
        <p>{t['qr']}</p>
        <a class="btn ink" href="{APP}">{t['open']}{arw}</a>
      </div>
    </div>
    <p class="andr rv" style="--d:5">{t['android']}</p>
    <footer class="foot"><img src="img/logo-black.png" alt="OOS" width="74" height="20"><p>{t['legal']}</p></footer>
  </div>
</section>
</main>

<script>try{{localStorage.setItem('rafiq.lang','{me}');document.querySelectorAll('[data-lang]').forEach(function(a){{a.addEventListener('click',function(){{localStorage.setItem('rafiq.lang',a.dataset.lang)}})}})}}catch(e){{}}</script>
<script>window.RAFIQ_APP='{APP}'</script>
<script src="home.js?{V('home.js')}" defer></script>
</body>
</html>
'''
    if ar:  # English app words inside Arabic text: keep them whole and in the right order
        for w in ['Add to Home Screen', 'Add to Home screen', 'Set up in 2 minutes', 'Safari', 'Chrome', 'RAFIQ']:
            body = re.sub(rf'(?<=[\s،(>])({re.escape(w)})(?=[\s.،<)])', r'<span class="lat" dir="ltr">\1</span>', body)
    return head + body


def build():
    for t in T.values():
        name = 'index.html' if t['lang'] == 'en' else 'ar.html'
        (HERE / name).write_text(page(t), encoding='utf-8')
    print('built index.html, ar.html')
