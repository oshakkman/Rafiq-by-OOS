"""The RAFIQ guide: one landing page, guide/index.html (EN) and guide/ar.html (AR).
Header: English, العربية, Privacy policy, Open RAFIQ. Nothing else.
Three full-screen sections that snap into place: 1 What it is (OOS black), 2 What you get
(RAFIQ cream), 3 Apple Pay with iPhone Shortcuts (deep blue), with the QR. Section 2 is hands-on: phone screens you tap or
swipe, played once by themselves, and the real app with sample numbers in a full-screen phone.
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
 'note': '<svg viewBox="0 0 24 24"><rect x="5" y="3.5" width="14" height="17" rx="2.5"/><path d="M8.5 8.5h7M8.5 12h7M8.5 15.5h4"/></svg>',
 'bolt': '<svg viewBox="0 0 24 24"><path d="M13 3L5 13.5h6L10 21l8-10.5h-6z"/></svg>',
 'paste': '<svg viewBox="0 0 24 24"><rect x="6" y="4.5" width="12" height="16" rx="2.5"/><path d="M9.5 4.5V3.5h5v1M9 11h6M12 8v6"/></svg>',
 'hand': '<svg viewBox="0 0 24 24"><path d="M9 11V5.5a1.5 1.5 0 013 0V10m0-1a1.5 1.5 0 013 0v2m0-1a1.5 1.5 0 013 0v4.5c0 3.6-2.4 6.5-6 6.5-2.4 0-3.8-1-5-2.8L5 15.5a1.4 1.4 0 012.2-1.7L9 15.5"/></svg>',
}

T = {
'en': dict(
  lang='en', dir='ltr', priv='../privacy/',
  title='RAFIQ · Your free money coach',
  desc='RAFIQ is a free money coach on your phone. A safe amount to spend each day, and a plan for bills, debts and payday.',
  langs=('English', 'العربية'), privacy='Privacy policy', privS='Privacy', open='Open RAFIQ', openS='Open', by='by OOS',
  l1='What it is', h1='More than a number. A money coach.',
  lead='See what you can spend today. Plan your bills, debts and payday.',
  slogan='Free. Smart. Private.',
  feats=[('free', 'Free', 'No sign-up'), ('smart', 'Smart', 'Score and tips'), ('lock', 'Private', 'Only on your phone')],
  cta='Get started', more='See what you get',
  l2='What you get', h2='Your money, clear at a glance.',
  tabs=[('today', 'Today', 'What you can spend today.'), ('plan', 'Plan', 'Where your salary goes.'),
        ('debts', 'Debts', 'Your debt-free date.'), ('coach', 'Coach', 'Your money score and tips.')],
  hint='These are pictures. Tap the phone to use the real app.', live='Try the real app', badge='Tap to try it live', back='Back to screens',
  liveNote='Sample numbers. Tap anything.', tour='Show me around', close='Close',
  start='Start in 2 minutes',
  steps=[('safari', 'Open in Safari'), ('share', 'Share, then Add to Home Screen'), ('spark', 'Open RAFIQ, set up')],
  l3='Works with your iPhone', h3='Apple Pay, logged for you.',
  sub='Set up one iPhone Shortcut. Each Apple Pay payment lands in a note. Paste it into RAFIQ once a day. No typing.',
  sc=[('bolt', 'Shortcuts app', 'Automation, +, Transaction. Pick your cards. Run Immediately.'),
      ('note', 'Append to Note', 'Note name: RAFIQ inbox. Text: Merchant, Amount, Date.'),
      ('paste', 'Paste in RAFIQ', '+, Apple Pay import, Paste. Repeats are skipped.')],
  noteT='RAFIQ inbox', noteRows=[('Carrefour', '12.50'), ('Zain', '5.00'), ('Costa', '3.25')], added='3 payments added',
  scNote='Needs iOS 17 or later. Full steps in the app: My data, Log Apple Pay automatically.',
  android='Android: Chrome menu ⋮, then Add to Home screen.',
  vidT='Watch how to set it up', vidS='Home Screen, setup, Apple Pay', vidA='Play the setup video', legal='RAFIQ helps you plan. It is not financial advice.'),

'ar': dict(
  lang='ar', dir='rtl', priv='../privacy/ar.html',
  title='RAFIQ · مدرّبكم المالي المجاني',
  desc='RAFIQ مدرّب مصاري مجاني على تلفونكم. مبلغ آمن تصرفوه كل يوم، وخطة للفواتير والديون والراتب.',
  langs=('English', 'العربية'), privacy='سياسة الخصوصية', privS='الخصوصية', open='افتحوا RAFIQ', openS='افتحوا', by='من OOS',
  l1='شو هو', h1='أكثر من رقم. مدرّب مصاري.',
  lead='اعرفوا قديش بتقدروا تصرفوا اليوم. وخطّطوا لفواتيركم وديونكم وراتبكم.',
  slogan='مجاني. ذكي. خاص.',
  feats=[('free', 'مجاني', 'بدون تسجيل'), ('smart', 'ذكي', 'علامة ونصايح'), ('lock', 'خاص', 'بيضل على تلفونكم')],
  cta='بلّشوا هلأ', more='شوفوا شو بتاخدوا',
  l2='شو بتاخدوا', h2='مصاريكم واضحة من أول نظرة.',
  tabs=[('today', 'Today', 'قديش بتقدروا تصرفوا اليوم.'), ('plan', 'Plan', 'وين بيروح راتبكم.'),
        ('debts', 'Debts', 'إمتى بتخلصوا ديونكم.'), ('coach', 'Coach', 'علامة مصاريكم ونصايح.')],
  hint='هدول صور. اضغطوا على التلفون وجرّبوا التطبيق الحقيقي.', live='جرّبوا التطبيق الحقيقي', badge='اضغطوا وجرّبوه مباشر', back='ارجعوا للشاشات',
  liveNote='أرقام تجريبية. اضغطوا على أي اشي.', tour='خدوني بجولة', close='سكّروا',
  start='جاهز بدقيقتين',
  steps=[('safari', 'افتحوه على Safari'), ('share', 'مشاركة، وبعدين Add to Home Screen'), ('spark', 'افتحوا RAFIQ وجهّزوه')],
  l3='بيشتغل مع الآيفون', h3='Apple Pay بيتسجّل لحاله.',
  sub='جهّزوا اختصار واحد على الآيفون. كل دفعة Apple Pay بتنكتب بملاحظة. الصقوها بـ RAFIQ مرة باليوم. بدون كتابة.',
  sc=[('bolt', 'تطبيق Shortcuts', 'Automation، +، Transaction. اختاروا بطاقاتكم، و Run Immediately.'),
      ('note', 'Append to Note', 'اسم الملاحظة: RAFIQ inbox. النص: المحل، المبلغ، التاريخ.'),
      ('paste', 'الصقوا بـ RAFIQ', '+، Apple Pay import، Paste. المكرر بيتجاهله.')],
  noteT='RAFIQ inbox', noteRows=[('Carrefour', '12.50'), ('Zain', '5.00'), ('Costa', '3.25')], added='انضافت 3 دفعات',
  scNote='بدها iOS 17 أو أحدث. الخطوات كاملة جوّا التطبيق: My data، Log Apple Pay automatically.',
  android='أندرويد: قائمة Chrome ⋮، وبعدين Add to Home screen.',
  vidT='شوفوا كيف تجهّزوه', vidS='الشاشة الرئيسية، التجهيز، Apple Pay', vidA='شغّلوا فيديو التجهيز', legal='RAFIQ بيساعدكم تخطّطوا. مش نصيحة مالية.'),
}


def dot(s):
    """Headlines end in a gold full stop."""
    return s[:-1] + '<i>.</i>' if s.endswith('.') else s


def page(t):
    ar = t['lang'] == 'ar'
    me = t['lang']
    redirect = ("" if ar
                else "if(s==='ar'||(!s&&/^ar/i.test(navigator.language||'')))location.replace('ar.html');")
    arw = f'<span class="arw" aria-hidden="true">{ICON["arrow"]}</span>'
    cur = ' aria-current="page"'
    en_cur, ar_cur = ('', cur) if ar else (cur, '')
    lang_sw = (f'<a href="index.html" data-lang="en" hreflang="en" lang="en"{en_cur}>{t["langs"][0]}</a>'
               f'<a href="ar.html" data-lang="ar" hreflang="ar" lang="ar"{ar_cur}>{t["langs"][1]}</a>')
    ph = lambda img, cls: f'<figure class="ph {cls}"><img src="img/{img}.jpg?v={V('img/'+img+'.jpg')}" alt="" width="780" height="1688" decoding="async"></figure>'
    lab = lambda n, s: f'<p class="lab rv"><span class="n" dir="ltr">0{n}</span>{s}</p>'

    feats = ''.join(f'<li class="rv" style="--d:{k+4}"><span class="ic">{ICON[i]}</span><b>{h}</b><span>{s}</span></li>'
                    for k, (i, h, s) in enumerate(t['feats']))
    tabs = ''.join(f'<button class="tab" type="button" role="tab" data-i="{k}" aria-selected="{str(k == 0).lower()}">'
                   f'<b dir="ltr">{n}</b><i class="fill"></i></button>' for k, (_, n, _d) in enumerate(t['tabs']))
    descs = ''.join(f'<p class="desc{" on" if k == 0 else ""}" data-i="{k}">{d}</p>' for k, (_, _n, d) in enumerate(t['tabs']))
    screens = ''.join(f'<img class="scr{" on" if k == 0 else ""}" data-i="{k}" src="img/{img}.jpg?v={V('img/'+img+'.jpg')}" alt="RAFIQ {n}" width="780" height="1688" loading="lazy" decoding="async">'
                      for k, (img, n, _d) in enumerate(t['tabs']))
    steps = ''.join(f'<li><span class="sn" dir="ltr">{k+1}</span><span class="ic">{ICON[i]}</span><p>{x}</p></li>'
                    for k, (i, x) in enumerate(t['steps']))
    sc = ''.join(f'<li class="rv" style="--d:{k+3}"><span class="sn" dir="ltr">{k+1}</span><span class="ic">{ICON[i]}</span><b>{h}</b><p>{x}</p></li>'
                 for k, (i, h, x) in enumerate(t['sc']))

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
<meta name="theme-color" content="#111214">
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
    <a class="priv" href="{t['priv']}"><span class="lg">{t['privacy']}</span><span class="sh">{t['privS']}</span></a>
    <a class="btn sm" href="{APP}"><span class="lg">{t['open']}</span><span class="sh">{t['openS']}</span></a>
  </div>
  <i class="pg" aria-hidden="true"></i>
</header>

<main>
<section id="what" class="sec s1" data-hd="dark">
  <div class="wrap sin s1-in">
    <div class="tx">
      {lab(1, t['l1'])}
      <h1 class="rv" style="--d:1">{dot(t['h1'])}</h1>
      <p class="lead rv" style="--d:2">{t['lead']}</p>
      <p class="slogan rv" style="--d:3">{t['slogan'].replace('.', '<i>.</i>')}</p>
      <ul class="feats">{feats}</ul>
      <p class="ctas rv" style="--d:7"><a class="btn lt" href="{APP}">{t['cta']}{arw}</a><a class="txt" href="#get">{t['more']}<span class="dn" aria-hidden="true">{ICON['down']}</span></a></p>
      <div class="start rv" style="--d:8"><p class="stl">{t['start']}</p><ol class="steps">{steps}</ol></div>
    </div>
    <div class="fan" aria-hidden="true"><i class="glow"></i>{ph('plan', 'f1')}{ph('today', 'f2')}{ph('coach', 'f3')}</div>
  </div>
</section>

<section id="get" class="sec s2" data-hd="light">
  <div class="wrap sin s2-in">
    <div class="tx">
      {lab(2, t['l2'])}
      <h2 class="rv" style="--d:1">{dot(t['h2'])}</h2>
      <div class="tabs rv" style="--d:2" role="tablist">{tabs}</div>
      <div class="descs rv" style="--d:3">{descs}</div>
      <p class="lv rv" style="--d:4"><button class="live" type="button"><span class="dotl"></span>{t['live']}{arw}</button></p>
      <p class="hint rv" style="--d:5"><span class="ic">{ICON['hand']}</span>{t['hint']}</p>
    </div>
    <div class="stage rv" style="--d:1">
      <div class="ph3" role="button" tabindex="0" aria-label="{t['live']}"><div class="scrn">{screens}</div><span class="tryb" aria-hidden="true"><span class="dotl"></span>{t['badge']}</span></div>
      <div class="shadow" aria-hidden="true"></div>
    </div>
  </div>
</section>

<section id="start" class="sec s3" data-hd="dark">
  <div class="wrap sin s3-in">
    <div class="tx">
      {lab(3, t['l3'])}
      <h2 class="rv" style="--d:1">{dot(t['h3'])}</h2>
      <p class="sub rv" style="--d:2">{t['sub']}</p>
      <ol class="sc">{sc}</ol>
      <p class="andr rv" style="--d:6">{t['scNote']}</p>
    </div>
    <div class="flow rv" style="--d:2">
      <button class="vc" type="button" aria-label="{t['vidA']}">
        <img src="video/setup-{me}.jpg?v={V('video/setup-'+me+'.jpg')}" alt="" width="540" height="960" loading="lazy" decoding="async">
        <span class="vp" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M8 5.5v13l11-6.5z"/></svg></span>
        <span class="vd" dir="ltr">0:33</span>
        <span class="vl"><b>{t['vidT']}</b><span>{t['vidS']}</span></span>
      </button>
      <a class="btn ink open" href="{APP}">{t['open']}{arw}</a>
    </div>
    <footer class="foot"><img src="img/logo-white.png" alt="OOS" width="74" height="20"><p>{t['legal']}</p></footer>
  </div>
</section>
</main>

<div class="sheet" role="dialog" aria-modal="true" aria-label="RAFIQ" hidden>
  <div class="sh-bar">
    <button class="tour" type="button">{t['tour']}</button>
    <p class="lnote">{t['liveNote']}</p>
    <button class="x" type="button" aria-label="{t['close']}"><svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg></button>
  </div>
  <div class="sh-ph"><div class="ph4"><div class="scrn"><img class="ph-bg" src="img/today.jpg?v={V('img/today.jpg')}" alt="" width="780" height="1688"><div class="lvbox"></div><i class="spin" aria-hidden="true"></i></div></div></div>
</div>

<div class="vs" role="dialog" aria-modal="true" aria-label="{t['vidT']}" hidden>
  <video playsinline controls preload="none" data-src="video/setup-{me}.mp4?v={V('video/setup-'+me+'.mp4')}" poster="video/setup-{me}.jpg?v={V('video/setup-'+me+'.jpg')}"></video>
  <button class="x vx" type="button" aria-label="{t['close']}"><svg viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></svg></button>
</div>

<script>try{{localStorage.setItem('rafiq.lang','{me}');document.querySelectorAll('[data-lang]').forEach(function(a){{a.addEventListener('click',function(){{localStorage.setItem('rafiq.lang',a.dataset.lang)}})}})}}catch(e){{}}</script>
<script>window.RAFIQ_APP='{APP}'</script>
<script src="home.js?{V('home.js')}" defer></script>
</body>
</html>
'''
    if ar:  # English app words inside Arabic text: keep them whole and in the right order
        for w in ['Add to Home Screen', 'Add to Home screen', 'Set up in 2 minutes', 'Log Apple Pay automatically', 'Apple Pay import', 'Append to Note', 'RAFIQ inbox', 'Run Immediately', 'Transaction', 'Automation', 'Shortcuts', 'My data', 'Apple Pay', 'iOS 17', 'Paste', 'Safari', 'Chrome', 'RAFIQ']:
            body = re.sub(rf'(?<=[\s،(>])({re.escape(w)})(?=[\s.،<)])', r'<span class="lat" dir="ltr">\1</span>', body)
    return head + body


def build():
    for t in T.values():
        name = 'index.html' if t['lang'] == 'en' else 'ar.html'
        (HERE / name).write_text(page(t), encoding='utf-8')
    print('built index.html, ar.html')
