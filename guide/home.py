"""The guide's home page: guide/index.html (EN) and guide/ar.html (AR).
RAFIQ as your money coach, shown more than told: phone mockups, numbered sections,
a "you are here" bar under the header, and gentle 3D reveals as each section comes in.
The header always shows English, العربية, Privacy policy and Open RAFIQ. No menu.
Looks: home.css. Motion: home.js (the page reads fine without it).
Built by build.py, which passes its copy (C) for the extras and links."""
import hashlib, pathlib, re
HERE = pathlib.Path(__file__).parent
V = lambda f: hashlib.md5((HERE / f).read_bytes()).hexdigest()[:8]

T = {
'en': dict(
  title='RAFIQ · Your money coach',
  desc='RAFIQ is a free money coach on your phone. It plans your salary, bills and debts, and tells you each day what you can safely spend.',
  langs=('English', 'العربية'), privacy='Privacy policy', open='Open RAFIQ', by='by OOS', here='You are here',
  kicker='Free money coach app',
  h1='Your money coach, in your pocket.',
  lead='RAFIQ plans your salary, bills and debts, and tells you each day what you can safely spend.',
  chips=['Free', 'No sign-up', 'Private', 'Works offline'],
  seeHow='See how it works',
  s1=('What it does', 'Four jobs. One coach.', 'Each screen answers one money question.'),
  jobs=[('today', 'Today', 'What can I spend today?', 'Your safe amount for the day.'),
        ('ahead', 'Ahead', 'Will I reach payday?', 'Your money for the next 45 days.'),
        ('debts', 'Debts', 'When will I be debt-free?', 'Your date, and what paying extra changes.'),
        ('coach', 'Coach', 'How am I doing?', 'Your money health, warnings and tips.')],
  s2=('How it works', 'You type it in. RAFIQ does the maths.', None),
  flow=[('wallet', 'You add', 'cash, salary, bills, debts'), ('shield', 'It sets aside', 'what is due before payday'), ('sun', 'You get', 'one safe number a day')],
  bar=('Example', 'Cash now', 'Bills and debts', 'Regular costs', 'Free until payday', 'days to payday', 'a day'),
  s3=('What you get', 'Less guessing. More control.', None),
  stats=[('1', 'number to check each morning'), ('45', 'days of money seen ahead'), ('10s', 'to log a payment'), ('0', 'servers that see your numbers')],
  plus='Also: savings for big yearly bills, iPhone reminders and backups.',
  s4=('Get started', 'Ready in two minutes.', None),
  start=[('safari', 'Open the link in Safari'), ('share', 'Tap Share, then Add to Home Screen'), ('spark', 'Tap “Set up in 2 minutes”')],
  android='Android: Chrome menu ⋮, then Add to Home screen.',
  readyH='Have these ready', ready=['Cash now', 'Salary and payday', 'Bills', 'Debts'],
  qr='Scan with your phone',
  s5=('Every day', 'Ten seconds a day.', None),
  day=[('sun', 'Morning', 'Check your number'), ('plus', 'You pay', 'Tap + and save'), ('check', 'Spent nothing', 'Tap “Nothing”'), ('wallet', 'Payday', 'Tap “Got it”')],
  s6=('Privacy', 'Your numbers stay on your phone.', None),
  priv=['No account', 'No server', 'No tracking'],
  privMore='Read the privacy policy',
  s7=('Questions', 'Quick answers.', None),
  faq=[('Is it free?', 'Yes.'),
       ('Do I need an account?', 'No. No sign-up and no password.'),
       ('Does it connect to my bank?', 'No. You type in the amounts yourself.'),
       ('Does it need the internet?', 'Only the first time. Once it is on your Home Screen, it works offline.'),
       ('Is it financial advice?', 'No. RAFIQ helps you plan. It is not financial advice.')],
  endH='Meet your money coach.', endS='Free. Ready in two minutes.',
  more=[('Full guide', 'Every screen and number, explained.'), ('Live demo', 'The real app with sample numbers.'), ('PDF guide', 'Download and print.')],
  legal='RAFIQ helps you plan. It is not financial advice. Screens show sample numbers.'),

'ar': dict(
  title='RAFIQ · مدرّبكم المالي',
  desc='RAFIQ مدرّب مصاري مجاني على تلفونكم. بيخطط راتبكم وفواتيركم وديونكم، وبيحكيلكم كل يوم قديش بتقدروا تصرفوا وانتو مرتاحين.',
  langs=('English', 'العربية'), privacy='سياسة الخصوصية', open='افتحوا RAFIQ', by='من OOS', here='انتو هون',
  kicker='تطبيق مدرّب مصاري مجاني',
  h1='مدرّبكم المالي، بجيبتكم.',
  lead='RAFIQ بيخطط راتبكم وفواتيركم وديونكم، وبيحكيلكم كل يوم قديش بتقدروا تصرفوا وانتو مرتاحين.',
  chips=['مجاني', 'بدون تسجيل', 'خاص', 'بيشتغل بدون إنترنت'],
  seeHow='شوفوا كيف بيشتغل',
  s1=('شو بيعمل', 'أربع شغلات. مدرّب واحد.', 'كل شاشة بتجاوب على سؤال مصاري.'),
  jobs=[('today', 'Today', 'قديش بقدر أصرف اليوم؟', 'المبلغ الآمن لليوم.'),
        ('ahead', 'Ahead', 'رح أوصل للراتب؟', 'مصاريكم لـ 45 يوم جايين.'),
        ('debts', 'Debts', 'إمتى بخلص ديوني؟', 'التاريخ، وشو بيغيّر الدفع الزيادة.'),
        ('coach', 'Coach', 'كيف وضعي؟', 'صحة مصاريكم، تنبيهات ونصايح.')],
  s2=('كيف بيشتغل', 'انتو بتكتبوا، وهو بيحسب.', None),
  flow=[('wallet', 'بتضيفوا', 'المصاري، الراتب، الفواتير، الديون'), ('shield', 'بيحجز', 'كل اللي مستحق قبل الراتب'), ('sun', 'بتاخدوا', 'رقم آمن واحد كل يوم')],
  bar=('مثال', 'المصاري اللي معكم', 'فواتير وديون', 'مصاريف ثابتة', 'الحر لحد الراتب', 'يوم لحد الراتب', 'باليوم'),
  s3=('شو بتستفيدوا', 'تخمين أقل. تحكّم أكثر.', None),
  stats=[('1', 'رقم تشوفوه كل صبح'), ('45', 'يوم بتشوفوا مصاريكم فيها لقدّام'), ('10s', 'لتسجيل أي دفعة'), ('0', 'سيرفرات بتشوف أرقامكم')],
  plus='وكمان: توفير للفواتير السنوية الكبيرة، تذكيرات على الآيفون، ونسخ احتياطية.',
  s4=('بلّشوا', 'جاهز بدقيقتين.', None),
  start=[('safari', 'افتحوا الرابط على Safari'), ('share', 'اضغطوا مشاركة، وبعدين Add to Home Screen'), ('spark', 'اضغطوا Set up in 2 minutes')],
  android='أندرويد: قائمة Chrome ⋮، وبعدين Add to Home screen.',
  readyH='جهّزوا هدول', ready=['المصاري اللي معكم', 'الراتب ويومه', 'الفواتير', 'الديون'],
  qr='امسحوا بالتلفون',
  s5=('كل يوم', 'عشر ثواني باليوم.', None),
  day=[('sun', 'الصبح', 'شوفوا رقمكم'), ('plus', 'لما تدفعوا', 'اضغطوا + واحفظوا'), ('check', 'ما صرفتوا اشي', 'اضغطوا Nothing'), ('wallet', 'يوم الراتب', 'اضغطوا Got it')],
  s6=('الخصوصية', 'أرقامكم بتضل على تلفونكم.', None),
  priv=['بدون حساب', 'بدون سيرفر', 'بدون تتبّع'],
  privMore='اقرأوا سياسة الخصوصية',
  s7=('أسئلة', 'أجوبة سريعة.', None),
  faq=[('مجاني؟', 'آه.'),
       ('بدي أعمل حساب؟', 'لا. ما في تسجيل وما في كلمة سر.'),
       ('بيرتبط بالبنك؟', 'لا. انتو بتكتبوا المبالغ بإيدكم.'),
       ('بدّه إنترنت؟', 'بس أول مرة. بعد ما تضيفوه للشاشة الرئيسية، بيشتغل بدون إنترنت.'),
       ('هاي نصيحة مالية؟', 'لا. RAFIQ بيساعدكم تخططوا، ومش نصيحة مالية.')],
  endH='تعرّفوا على مدرّبكم المالي.', endS='مجاني. جاهز بدقيقتين.',
  more=[('الدليل الكامل', 'كل شاشة وكل رقم، مشروح.'), ('جرّبوا التطبيق', 'التطبيق الحقيقي بأرقام مثال.'), ('الدليل PDF', 'نزّلوه واطبعوه.')],
  legal='RAFIQ بيساعدكم تخططوا، ومش نصيحة مالية. الأرقام بالصور مثال.'),
}

IDS = ['does', 'how', 'get', 'start', 'daily', 'privacy', 'faq']


def page(c, ICON, dot, FONTS, APP, SITE):
    t = T[c['lang']]; ar = c['lang'] == 'ar'
    me = 'ar' if ar else 'en'
    demo = 'overview-ar.html' if ar else 'overview.html'
    redirect = ("if(s==='en')location.replace('index.html');" if ar
                else "if(s==='ar'||(!s&&/^ar/i.test(navigator.language||'')))location.replace('ar.html');")
    arw = f'<span class="arw" aria-hidden="true">{ICON["arrow"]}</span>'
    cur = ' aria-current="page"'
    en_cur, ar_cur = ('', cur) if ar else (cur, '')
    lang_sw = (f'<a href="index.html" data-lang="en" hreflang="en" lang="en"{en_cur}>{t["langs"][0]}</a>'
               f'<a href="ar.html" data-lang="ar" hreflang="ar" lang="ar"{ar_cur}>{t["langs"][1]}</a>')
    phone = lambda img, alt, cls='': f'<figure class="ph {cls}"><img src="img/{img}.jpg" alt="{alt}" width="780" height="1688" loading="lazy"></figure>'

    def head(k, s):
        lab, h, sub = s
        subp = f'<p class="sub">{sub}</p>' if sub else ''
        return (f'<div class="bh rv"><p class="bn"><span class="num">0{k}</span><span class="lab">{lab}</span></p>'
                f'<h2>{dot(h)}</h2>{subp}</div>')

    def sec(k, s, body, cls=''):
        return f'<section id="{IDS[k-1]}" class="blk {cls}" data-n="0{k}" data-t="{s[0]}"><div class="wrap">{head(k, s)}{body}</div></section>\n'

    chips = ''.join(f'<li>{ICON["check"]}{x}</li>' for x in t['chips'])
    jobs = ''.join(f'<li class="job rv" style="--d:{k}">{phone(img, "RAFIQ " + tg, "tilt")}'
                   f'<div class="jt"><p class="tag" dir="ltr">{tg}</p><h3>{q}</h3><p>{d}</p></div></li>'
                   for k, (img, tg, q, d) in enumerate(t['jobs']))
    flow = ''.join(f'<li class="rv" style="--d:{k}"><span class="ic">{ICON[i]}</span><b>{h}</b><span>{p}</span></li>' for k, (i, h, p) in enumerate(t['flow']))
    b = t['bar']
    bar = (f'<div class="ex rv"><p class="tag">{b[0]}</p>'
           f'<div class="sbar" aria-hidden="true"><i class="s1" style="flex:190">190</i><i class="s2" style="flex:20"></i><i class="s3" style="flex:210">210</i></div>'
           f'<ul class="key"><li><i class="s0"></i>{b[1]} <b dir="ltr">420</b></li><li><i class="s1"></i>{b[2]} <b dir="ltr">190</b></li>'
           f'<li><i class="s2"></i>{b[3]} <b dir="ltr">20</b></li><li><i class="s3"></i>{b[4]} <b dir="ltr">210</b></li></ul>'
           f'<p class="eq"><span dir="ltr">210 ÷ 12</span> <span class="muted">{b[5]}</span> <span class="eqs">=</span> <b dir="ltr">17.5 JOD</b> <span class="muted">{b[6]}</span></p></div>')
    stats = ''.join(f'<li class="rv" style="--d:{k}"><b dir="ltr">{n}</b><span>{x}</span></li>' for k, (n, x) in enumerate(t['stats']))
    start = ''.join(f'<li class="rv" style="--d:{k}"><span class="sn">{k+1}</span><span class="ic">{ICON[i]}</span><p>{x}</p></li>' for k, (i, x) in enumerate(t['start']))
    ready = ''.join(f'<li>{x}</li>' for x in t['ready'])
    day = ''.join(f'<li class="rv" style="--d:{k}"><span class="ic">{ICON[i]}</span><b>{w}</b><span>{x}</span></li>' for k, (i, w, x) in enumerate(t['day']))
    priv = ''.join(f'<li>{ICON["check"]}{x}</li>' for x in t['priv'])
    extras = ''.join(f'<details><summary>{h}</summary><ol>{"".join(f"<li>{x}</li>" for x in st)}</ol><p class="note">{note}</p></details>'
                     for h, st, note in c['ex'])
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in t['faq'])
    more = ''.join(f'<li><a href="{u}"{" download" if u.endswith(".pdf") else ""}><b>{h}</b><span>{s}</span>{arw}</a></li>'
                   for u, (h, s) in zip([c['file'], demo, c['pdf']], t['more']))

    body = (
      sec(1, t['s1'], f'<ul class="jobs">{jobs}</ul>')
      + sec(2, t['s2'], f'<div class="how"><ol class="flow">{flow}</ol>{bar}</div>', 'alt')
      + sec(3, t['s3'], f'<ul class="stats">{stats}</ul><p class="plus rv">{t["plus"]}</p>')
      + sec(4, t['s4'], f'<div class="go"><ol class="startl">{start}</ol>'
                        f'<figure class="qr rv"><img src="img/qr.svg" alt="" width="120" height="120"><figcaption>{t["qr"]}</figcaption></figure></div>'
                        f'<p class="andr rv">{t["android"]}</p>'
                        f'<div class="ready rv"><p class="tag">{t["readyH"]}</p><ul>{ready}</ul></div>', 'alt')
      + sec(5, t['s5'], f'<div class="daily"><ol class="dayl">{day}</ol>{phone("add", "RAFIQ +", "tilt side rv")}</div>')
      + sec(6, t['s6'], f'<div class="pv"><span class="lock rv" aria-hidden="true">{ICON["lock"]}</span><ul class="pchips rv">{priv}</ul>'
                        f'<p class="rv"><a class="txt" href="{c["priv"]}">{t["privMore"]}{arw}</a></p></div>', 'dark')
      + sec(7, t['s7'], f'<div class="acc">{faq}{extras}</div>')
    )

    html = f'''<!DOCTYPE html>
<html lang="{c['lang']}" dir="{c['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<meta property="og:title" content="{t['title']}">
<meta property="og:description" content="{t['desc']}">
<meta property="og:image" content="{SITE}guide/img/today.jpg">
<meta name="theme-color" content="#F4F2ED">
<link rel="icon" type="image/png" href="img/mark.png">
<link rel="alternate" hreflang="en" href="{SITE}guide/"><link rel="alternate" hreflang="ar" href="{SITE}guide/ar.html">
<script>try{{var s=localStorage.getItem('rafiq.lang');{redirect}}}catch(e){{}}document.documentElement.classList.add('js')</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FONTS}" rel="stylesheet">
<link rel="stylesheet" href="home.css?{V('home.css')}">
</head>
<body class="{me}">

<header class="bar-top">
  <div class="wrap bar-in">
    <a class="brand" href="#top" aria-label="RAFIQ"><img src="img/mark.png" alt="" width="36" height="36"><span class="nm" dir="ltr">RAFIQ</span><span class="byo">{t['by']}</span></a>
    <nav class="links">
      <span class="lang">{lang_sw}</span>
      <a class="priv" href="{c['priv']}">{t['privacy']}</a>
      <a class="btn sm" href="{APP}">{t['open']}</a>
    </nav>
  </div>
  <div class="here" aria-hidden="true"><div class="wrap here-in"><span class="hk">{t['here']}</span><span class="hn"></span><span class="ht"></span></div><i class="pg"></i></div>
</header>

<main id="top">
<section class="hero">
  <div class="wrap hero-in">
    <div class="hx">
      <p class="kick">{t['kicker']}</p>
      <h1>{dot(t['h1'])}</h1>
      <p class="lead">{t['lead']}</p>
      <ul class="chips">{chips}</ul>
      <p class="ctas"><a class="btn" href="{APP}">{t['open']}{arw}</a><a class="btn ghost" href="#does">{t['seeHow']}</a></p>
    </div>
    <div class="fan" aria-hidden="true">{phone('ahead', '', 'f1')}{phone('today', '', 'f2')}{phone('coach', '', 'f3')}</div>
  </div>
</section>
{body}
<section class="end"><div class="wrap">
  <img class="endmark rv" src="img/mark.png" alt="" width="72" height="72">
  <h2 class="rv">{dot(t['endH'])}</h2><p class="rv">{t['endS']}</p>
  <p class="ctas rv"><a class="btn gold" href="{APP}">{t['open']}{arw}</a></p>
</div></section>
</main>

<footer class="foot"><div class="wrap">
  <ul class="more">{more}</ul>
  <div class="fb">
    <p class="made"><span>{c['by']}</span><img src="img/logo-black.png" alt="OOS" width="96" height="26"></p>
    <p class="fl"><span class="lang">{lang_sw}</span><a href="{c['priv']}">{t['privacy']}</a></p>
  </div>
  <p class="legal">{t['legal']}</p>
</div></footer>
<script>try{{localStorage.setItem('rafiq.lang','{me}');document.querySelectorAll('[data-lang]').forEach(function(a){{a.addEventListener('click',function(){{localStorage.setItem('rafiq.lang',a.dataset.lang)}})}})}}catch(e){{}}</script>
<script src="home.js?{V('home.js')}" defer></script>
</body>
</html>
'''
    if ar:  # English app words inside Arabic: keep them whole and in the right order
        html = re.sub(r'<b>([A-Za-z][^<]*)</b>', r'<b class="lat" dir="ltr">\1</b>', html)
        for w in ['Add to Home Screen', 'Add to Home screen', 'Set up in 2 minutes', 'Safari', 'Chrome', 'Nothing', 'Got it']:
            html = re.sub(rf'(?<=[\s،(])({re.escape(w)})(?=[\s.،<)])', r'<span class="lat" dir="ltr">\1</span>', html)
    return html


def build(C, ICON, dot, FONTS, APP, SITE):
    for c in C.values():
        name = 'index.html' if c['lang'] == 'en' else 'ar.html'
        (HERE / name).write_text(page(c, ICON, dot, FONTS, APP, SITE), encoding='utf-8')
