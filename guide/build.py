"""Builds the RAFIQ guide: guide/index.html (EN) and guide/ar.html (AR).
With --pdf OUTDIR it also writes print versions (A4) as HTML, ready for WeasyPrint.
Edit the copy below, then run:  python3 guide/build.py
The setup videos live in guide/video/ and are made by guide/video.py."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
APP = '../next/'
import hashlib, pathlib
CSSV = hashlib.md5(pathlib.Path(__file__).with_name('guide.css').read_bytes()).hexdigest()[:8]
SITE = 'https://oshakkman.github.io/Rafiq-by-OOS/'

C = {
'en': dict(
  lang='en', dir='ltr', file='index.html', other='ar.html', priv='../privacy/',
  title='RAFIQ · Know what you can spend today',
  desc='RAFIQ turns your salary, bills and debts into one safe number for today. Free, private, no sign-up.',
  switch='عربي', open='Open the app',
  kick='Your money coach, on your iPhone',
  h1='know what you can spend today.',
  sub='RAFIQ turns your salary, bills and debts into one safe number for today, so your salary lasts until payday.',
  cta='Open RAFIQ', watch='Watch the 30-second setup',
  chips=['Free', 'Private', 'No sign-up', 'Works offline'],
  st=('10.0 JOD', 'safe to spend today'),
  facts=[('1', 'number to check each morning'), ('10s', 'to log a payment'), ('0', 'servers that see your numbers')],
  vH='set up in 30 seconds.', vS='Watch it once. Then do it on your iPhone.',
  steps=[('safari', 'Open the link in Safari', 'Or scan the code with your camera.'),
         ('share', 'Tap Share, then Add to Home Screen', 'RAFIQ now opens like an app, even offline.'),
         ('list', 'Add your basics', 'Cash now, salary, payday and any debts.'),
         ('spark', 'Read your number', 'Your safe amount for today is ready.')],
  sH='four screens. four answers.',
  screens=[('today', 'Today', 'How much can I spend today?'), ('ahead', 'Ahead', 'Will I make it to payday?'),
           ('debts', 'Debts', 'When will I be debt-free?'), ('coach', 'Coach', 'How am I doing?')],
  hH='10 seconds a day.',
  habit=[('Morning', 'Read your number.'), ('When you pay', 'Tap + and log it.'), ('Payday', 'Tap <span class="lat">“Got it”</span>.'), ('Weekly', '<span class=\"ltr\"><span class=\"lat\">My data</span> → <span class=\"lat\">Backup</span></span>.')],
  apH='Pay with Apple Pay? Let it note your payments.',
  ap=['In <b>Notes</b>, make a note called <code>RAFIQ inbox</code>.',
      'In <b>Shortcuts</b>: <b>Automation</b> → <b>+</b> → <b>Transaction</b>. Pick your cards, choose <b>Run Immediately</b>.',
      'Tap <b>New Blank Automation</b>. Add <b>Text</b> with <b>Current Date</b> · <b>Merchant</b> · <b>Amount</b> (date format <code>yyyy-MM-dd</code>).',
      'Add <b>Append to Note</b> → <code>RAFIQ inbox</code>. Done.',
      'Any time: copy the note. In RAFIQ tap <b>+</b> → <b>Apple Pay import</b> → <b>Paste</b> → <b>Save</b>.'],
  apN='iOS 17 or later. Payments you already saved are skipped.',
  pH='your numbers stay on your phone.', pS='No account. No server. No tracking.', pL='Privacy policy',
  fH='ready?', fS='Free. Takes two minutes.',
  by='brought to you by', legal='RAFIQ helps you plan. It is not financial advice. Screens show sample numbers.',
  pdf_scan='Scan to open RAFIQ', pdf_watch='Scan to watch the 30-second setup', pdf_page='RAFIQ guide'),
'ar': dict(
  lang='ar', dir='rtl', file='ar.html', other='./', priv='../privacy/ar.html',
  title='RAFIQ · اعرفوا قديش بتقدروا تصرفوا اليوم',
  desc='RAFIQ بيحوّل الراتب والفواتير والديون لرقم واحد آمن لليوم. مجاني، خاص، بدون تسجيل.',
  switch='English', open='افتحوا التطبيق',
  kick='رفيقكم بالمصاري، على الآيفون',
  h1='اعرفوا قديش بتقدروا تصرفوا اليوم.',
  sub='RAFIQ بيحوّل الراتب والفواتير والديون لرقم واحد آمن لليوم، عشان الراتب يكفّي لآخر الشهر.',
  cta='افتحوا RAFIQ', watch='شوفوا التجهيز بـ 30 ثانية',
  chips=['مجاني', 'خاص', 'بدون تسجيل', 'بيشتغل بدون إنترنت'],
  st=('10.0 JOD', 'آمن تصرفوه اليوم'),
  facts=[('1', 'رقم تشوفوه كل صبح'), ('10s', 'لتسجيل أي دفعة'), ('0', 'سيرفرات بتشوف أرقامكم')],
  vH='جهّزوه بـ 30 ثانية.', vS='شوفوه مرة، وبعدين اعملوها على الآيفون.',
  steps=[('safari', 'افتحوا الرابط على Safari', 'أو امسحوا الكود بكاميرا التلفون.'),
         ('share', 'اضغطوا مشاركة، وضيفوه للشاشة الرئيسية', 'هيك بيفتح زي التطبيق، حتى بدون إنترنت.'),
         ('list', 'دخّلوا الأساسيات', 'المصاري اللي معكم، الراتب، يوم الراتب، وأي ديون.'),
         ('spark', 'اقرأوا رقمكم', 'المبلغ الآمن لليوم جاهز.')],
  sH='أربع شاشات. أربع أجوبة.',
  screens=[('today', 'Today', 'قديش أصرف اليوم؟'), ('ahead', 'Ahead', 'رح أوصل للراتب؟'),
           ('debts', 'Debts', 'إمتى أخلص ديوني؟'), ('coach', 'Coach', 'كيف وضعي؟')],
  hH='10 ثواني باليوم.',
  habit=[('الصبح', 'اقرأوا رقمكم.'), ('لما تدفعوا', 'اضغطوا + وسجّلوها.'), ('يوم الراتب', 'اضغطوا <span class="lat">Got it</span>.'), ('كل أسبوع', '<span class=\"ltr\"><span class=\"lat\">My data</span> → <span class=\"lat\">Backup</span></span>')],
  apH='بتدفعوا بـ Apple Pay؟ خلّوا الدفعات تنكتب لحالها.',
  ap=['بتطبيق <b>Notes</b>، اعملوا نوت اسمها <code>RAFIQ inbox</code>.',
      'بـ <b>Shortcuts</b>: <b>Automation</b> ← <b>+</b> ← <b>Transaction</b>. اختاروا بطاقاتكم و<b>Run Immediately</b>.',
      'اضغطوا <b>New Blank Automation</b>. ضيفوا <b>Text</b> فيه <b>Current Date</b> · <b>Merchant</b> · <b>Amount</b> (صيغة التاريخ <code>yyyy-MM-dd</code>).',
      'ضيفوا <b>Append to Note</b> ← <code>RAFIQ inbox</code>. خلصنا.',
      'وقت ما بدكم: انسخوا النوت. بـ RAFIQ اضغطوا <b>+</b> ← <b>Apple Pay import</b> ← <b>Paste</b> ← <b>Save</b>.'],
  apN='iOS 17 أو أحدث. الدفعات المحفوظة قبل بتنتجاهل.',
  pH='أرقامكم ما بتطلع من تلفونكم.', pS='بدون حساب. بدون سيرفر. بدون تتبّع.', pL='سياسة الخصوصية',
  fH='جاهزين؟', fS='مجاني، وبياخد دقيقتين.',
  by='من', legal='RAFIQ بيساعدكم تخططوا، ومش نصيحة مالية. الأرقام بالصور مثال.',
  pdf_scan='امسحوا الكود وافتحوا RAFIQ', pdf_watch='امسحوا الكود وشوفوا التجهيز بـ 30 ثانية', pdf_page='دليل RAFIQ'),
}

ICON = {
 'safari': '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9.5"/><path d="M15.5 8.5l-2.2 4.8-4.8 2.2 2.2-4.8z"/></svg>',
 'share': '<svg viewBox="0 0 24 24"><path d="M8.5 9.5H6.5v11h11v-11h-2"/><path d="M12 3v11M8.5 6.5L12 3l3.5 3.5"/></svg>',
 'list': '<svg viewBox="0 0 24 24"><path d="M9 6.5h11M9 12h11M9 17.5h11"/><circle cx="4.5" cy="6.5" r="1"/><circle cx="4.5" cy="12" r="1"/><circle cx="4.5" cy="17.5" r="1"/></svg>',
 'spark': '<svg viewBox="0 0 24 24"><path d="M12 3v4M12 17v4M3 12h4M17 12h4M5.6 5.6l2.8 2.8M15.6 15.6l2.8 2.8M18.4 5.6l-2.8 2.8M8.4 15.6l-2.8 2.8"/></svg>',
 'play': '<svg viewBox="0 0 24 24"><path d="M8 5.5v13l10.5-6.5z" fill="currentColor" stroke="none"/></svg>',
 'arrow': '<svg viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 'lock': '<svg viewBox="0 0 24 24"><rect x="5" y="10.5" width="14" height="10" rx="2.5"/><path d="M8.5 10.5V7.5a3.5 3.5 0 017 0v3"/></svg>',
}

def dot(s):
    """Headlines end in a gold full stop."""
    if s.endswith('.'): return s[:-1] + '<i>.</i>'
    if s.endswith('؟'): return s[:-1] + '<i>؟</i>'
    return s

FONTS = ('https://fonts.googleapis.com/css2?family=Unbounded:wght@600;700&family=Readex+Pro:wght@300;400;500;600'
         '&family=Alexandria:wght@700;800&display=swap')

def page(c):
    ar = c['lang'] == 'ar'
    chips = ''.join(f'<li>{x}</li>' for x in c['chips'])
    facts = ''.join(f'<li><b class="u">{a}</b><span>{b}</span></li>' for a, b in c['facts'])
    steps = ''.join(f'<li><span class="ic">{ICON[i]}</span><span class="n u">0{k+1}</span><div><h3>{h}</h3><p>{p}</p></div></li>'
                    for k, (i, h, p) in enumerate(c['steps']))
    screens = ''.join(f'<li><img class="shot" src="img/{s}.jpg" alt="{t}" loading="lazy" width="780" height="1688"><span class="tag">{t}</span><h3>{q}</h3></li>'
                      for s, t, q in c['screens'])
    habit = ''.join(f'<li><span class="when">{w}</span><b>{h}</b></li>' for w, h in c['habit'])
    ap = ''.join(f'<li>{x}</li>' for x in c['ap'])
    vid = f'video/setup-{c["lang"]}'
    me, other = ('ar', 'en') if ar else ('en', 'ar')
    redirect = "if(s==='en')location.replace('./');" if ar else "if(s==='ar'||(!s&&/^ar/i.test(navigator.language||'')))location.replace('ar.html');"
    arrow = f'<span class="arw">{ICON["arrow"]}</span>'
    return f'''<!DOCTYPE html>
<html lang="{c['lang']}" dir="{c['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{c['title']}</title>
<meta name="description" content="{c['desc']}">
<meta property="og:title" content="{c['title']}">
<meta property="og:description" content="{c['desc']}">
<meta property="og:image" content="{SITE}guide/{vid}.jpg">
<meta name="theme-color" content="#F4F2ED">
<link rel="icon" type="image/png" href="img/mark.png">
<link rel="alternate" hreflang="en" href="{SITE}guide/"><link rel="alternate" hreflang="ar" href="{SITE}guide/ar.html">
<script>try{{var s=localStorage.getItem('rafiq.lang');{redirect}}}catch(e){{}}</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FONTS}" rel="stylesheet">
<link rel="stylesheet" href="guide.css?{CSSV}">
</head>
<body class="{me}">
<header class="top"><div class="wrap">
  <a class="brand" href="./"><img src="img/mark.png" alt=""><span class="u">rafiq<i>.</i></span></a>
  <nav><a class="lang" href="{c['other']}" data-lang="{other}" hreflang="{other}">{c['switch']}</a><a class="btn sm" href="{APP}">{c['open']}{arrow}</a></nav>
</div></header>

<main>
<section class="hero wrap">
  <div class="copy">
    <p class="kick">{c['kick']}</p>
    <h1>{dot(c['h1'])}</h1>
    <p class="sub">{c['sub']}</p>
    <div class="ctas"><a class="btn big" href="{APP}">{c['cta']}{arrow}</a><a class="play" href="#setup"><span>{ICON['play']}</span>{c['watch']}</a></div>
    <ul class="chips">{chips}</ul>
  </div>
  <div class="visual"><img class="shot" src="img/today.jpg" alt="RAFIQ · Today" width="780" height="1688"><div class="sticker"><b class="u">{c['st'][0]}</b><span>{c['st'][1]}</span></div></div>
</section>

<section class="facts wrap"><ul>{facts}</ul></section>

<section class="setup" id="setup"><div class="wrap">
  <div class="vh"><h2>{dot(c['vH'])}</h2><p>{c['vS']}</p></div>
  <div class="vgrid">
    <div class="vbox"><video id="v" src="{vid}.mp4" poster="{vid}.jpg" playsinline muted controls preload="metadata" width="1080" height="1350"></video></div>
    <ol class="steps">{steps}</ol>
  </div>
  <p class="vcta"><a class="btn big gold" href="{APP}">{c['cta']}{arrow}</a></p>
</div></section>

<section class="screens wrap">
  <h2>{dot(c['sH'])}</h2>
  <ul>{screens}</ul>
</section>

<section class="habit wrap">
  <h2>{dot(c['hH'])}</h2>
  <ul>{habit}</ul>
  <details><summary>{c['apH']}</summary><ol>{ap}</ol><p class="note">{c['apN']}</p></details>
</section>

<section class="priv wrap"><div class="pbox">
  <span class="ic">{ICON['lock']}</span>
  <div><h2>{dot(c['pH'])}</h2><p>{c['pS']} <a href="{c['priv']}">{c['pL']}</a></p></div>
</div></section>

<section class="final wrap">
  <h2>{dot(c['fH'])}</h2><p>{c['fS']}</p>
  <a class="btn big" href="{APP}">{c['cta']}{arrow}</a>
</section>
</main>

<footer class="wrap">
  <p class="by"><span class="bt">{c['by']}</span><img src="img/logo-black.png" alt="OOS"><span class="sep" aria-hidden="true"></span><span class="eg" dir="ltr" lang="en">engineering change<b>.</b></span></p>
  <p class="legal">{c['legal']}</p>
  <p class="links"><a href="{c['priv']}">{c['pL']}</a><a href="{c['other']}" data-lang="{other}" hreflang="{other}">{c['switch']}</a></p>
</footer>

<script>
try{{localStorage.setItem('rafiq.lang','{me}')}}catch(e){{}}
document.querySelectorAll('[data-lang]').forEach(function(a){{a.addEventListener('click',function(){{try{{localStorage.setItem('rafiq.lang',a.dataset.lang)}}catch(e){{}}}})}});
var v=document.getElementById('v');
if('IntersectionObserver' in window&&v){{new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{var p=v.play();if(p&&p.catch)p.catch(function(){{}})}}else v.pause()}})}},{{threshold:.6}}).observe(v)}}
</script>
</body>
</html>
'''

# ---------- print version (A4, for WeasyPrint) ----------
def print_page(c, img, qr_app, qr_guide):
    # PDF renderers ignore CSS colours on inline icons, so spell them out
    ICON = {k: v.replace('<svg ', '<svg fill="none" stroke="#E2A811" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" ') for k, v in globals()['ICON'].items()}
    def foot(n): return f'<div class="foot"><table><tr><td class="by">{c["by"]} <img src="{img}/logo-black.png"></td><td class="pn">{c["pdf_page"]} · 0{n} / 03</td></tr></table></div>'
    facts = ''.join(f'<td><b class="u">{a}</b><span>{b}</span></td>' for a, b in c['facts'])
    chips = ''.join(f'<span class="chip">{x}</span>' for x in c['chips'])
    steps = ''.join(f'<tr><td class="ic">{ICON[i]}</td><td class="n u">0{k+1}</td><td class="tx"><h3>{h}</h3><p>{p}</p></td></tr>' for k, (i, h, p) in enumerate(c['steps']))
    habit = ''.join(f'<td><div class="hc"><span class="when">{w}</span><b>{h}</b></div></td>' for w, h in c['habit'])
    shots = ''.join(f'<td><img class="shot" src="{img}/{s}.jpg"><span class="tag">{t}</span><h3>{q}</h3></td>' for s, t, q in c['screens'])
    return f'''<!DOCTYPE html><html lang="{c['lang']}" dir="{c['dir']}"><head><meta charset="utf-8"><link rel="stylesheet" href="print.css"></head>
<body class="{c['lang']}">
<section class="pg p1">
  <div class="brand"><img src="{img}/mark.png"><span class="u">rafiq<i>.</i></span></div>
  <table class="hero"><tr><td class="copy">
    <p class="kick">{c['kick']}</p><h1>{dot(c['h1'])}</h1><p class="sub">{c['sub']}</p><div class="chips">{chips}</div>
  </td><td class="vis"><img class="shot" src="{img}/today.jpg"><div class="sticker"><b class="u">{c['st'][0]}</b><span>{c['st'][1]}</span></div></td></tr></table>
  <table class="facts"><tr>{facts}</tr></table>
  <table class="qrrow"><tr><td class="q"><img src="{qr_app}"></td><td class="qt"><h3>{c['pdf_scan']}</h3><p class="url">oshakkman.github.io/Rafiq-by-OOS</p></td></tr></table>
  {foot(1)}
</section>
<section class="pg p2">
  <h2>{dot(c['vH'])}</h2>
  <table class="steps">{steps}</table>
  <table class="qrrow"><tr><td class="q"><img src="{qr_guide}"></td><td class="qt"><h3>{c['pdf_watch']}</h3><p class="url">oshakkman.github.io/Rafiq-by-OOS/guide</p></td></tr></table>
  <h2 class="h2b">{dot(c['hH'])}</h2>
  <table class="habit"><tr>{habit}</tr></table>
  {foot(2)}
</section>
<section class="pg p3">
  <h2>{dot(c['sH'])}</h2>
  <table class="shots"><tr>{shots}</tr></table>
  <div class="pbox"><table><tr><td class="ic">{ICON['lock']}</td><td><h3>{dot(c['pH'])}</h3><p>{c['pS']}</p></td></tr></table></div>
  <p class="legal">{c['legal']}</p>
  {foot(3)}
</section>
</body></html>'''

if __name__ == '__main__':
    for c in C.values():
        open(os.path.join(HERE, c['file']), 'w', encoding='utf-8').write(page(c))
    print('built', ', '.join(c['file'] for c in C.values()))
    if '--pdf' in sys.argv:
        out = sys.argv[sys.argv.index('--pdf') + 1]
        for c in C.values():
            open(os.path.join(out, f'print-{c["lang"]}.html'), 'w', encoding='utf-8').write(
                print_page(c, os.path.join(HERE, 'img'), os.path.join(out, 'qr-app.png'), os.path.join(out, f'qr-guide-{c["lang"]}.png')))
        print('print html in', out)
