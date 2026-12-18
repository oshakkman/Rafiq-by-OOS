"""The guide's home page: guide/index.html (EN) and guide/ar.html (AR).
A plain app guide in simple words: what RAFIQ is, what it does, how it works, what you get,
then how to start, daily use, the four screens, extras, privacy and common questions.
Everything shows at once. No menu, no scroll effects. Looks: home.css.
Built by build.py, which passes its copy (C) for the setup steps, screens, extras and links."""
import hashlib, pathlib, re
HERE = pathlib.Path(__file__).parent
V = lambda f: hashlib.md5((HERE / f).read_bytes()).hexdigest()[:8]

T = {
'en': dict(
  title='RAFIQ app guide · How much can I spend today?',
  desc='RAFIQ is a free money app for your phone. It tells you how much you can spend each day so your money lasts until payday. This guide shows what it does and how to start.',
  langs=('English', 'العربية'), privacy='Privacy policy', open='Open RAFIQ', by='by OOS',
  kicker='App guide',
  h1='RAFIQ tells you how much money you can spend today.',
  lead='RAFIQ is a free app for your phone. You type in your money, your bills and your payday. RAFIQ works out how much you can spend each day, so your money lasts until your next salary.',
  chips=['Free', 'No sign-up', 'Private', 'Works offline'],
  start='How to start',
  shotAlt='The RAFIQ Today screen showing the amount you can spend today',
  onPage='On this page',
  toc=[('what', 'What is RAFIQ?'), ('does', 'What it does'), ('how', 'How it works'), ('get', 'What you get'),
       ('start', 'How to start'), ('daily', 'Daily use'), ('screens', 'The four screens'), ('privacy', 'Privacy'), ('faq', 'Questions')],
  whatH='What is RAFIQ?',
  what=['RAFIQ is a money app. It helps you plan your spending between one salary and the next.',
        'It is not a bank, and it does not connect to your bank. You type in the amounts yourself.',
        'It opens from a link in your phone’s browser. You can add it to your Home Screen, and then it opens like any other app.'],
  whatBox=('In one line', 'Every morning, RAFIQ gives you one number: how much you can safely spend today.'),
  doesH='What RAFIQ does',
  does=[('sun', 'Today', 'Shows your daily number', 'How much you can spend today, and how much is left after what you spent.'),
        ('arrow', 'Ahead', 'Checks if you will reach payday', 'Your money for the next 45 days, day by day.'),
        ('wallet', 'Debts', 'Plans your debts', 'The date your debts will be paid off, and how paying a little extra changes it.'),
        ('check', 'Coach', 'Tells you how you are doing', 'Warnings before problems, and a quick “Can I afford it?” check.')],
  doesX='It also saves for big bills. If a large yearly bill is coming, RAFIQ splits it across your salaries so the money is ready on time.',
  howH='How RAFIQ works',
  howS='Three steps. RAFIQ does the maths for you.',
  howSteps=[('You type in your numbers', 'Your cash now, your salary and payday, your bills and your debts.'),
            ('RAFIQ sets money aside', 'It takes away every bill and debt payment due before payday, and your regular costs.'),
            ('You get your daily number', 'It divides the money that is left by the days until payday.')],
  exH='Example',
  exRows=[('Cash now', '420.00'), ('Bills and debt payments before payday', '− 190.00'), ('Regular costs until payday', '− 20.00'),
          ('Money left until payday', '= 210.00'), ('Days until payday', '÷ 12')],
  exOut=('You can spend today', '17.5 JOD'),
  exN='If you spend 12 today, RAFIQ shows 5.5 left for today. If you spend less, tomorrow’s number goes up.',
  getH='What you get',
  get=['You know each morning how much you can spend.',
       'Bills do not surprise you. They are set aside before you see your number.',
       'You can see early if your money will not last until payday.',
       'You know when your debts will be paid off.',
       'Your numbers stay on your phone. No account and no server.',
       'It is free.'],
  startH='How to start',
  startS='It takes about two minutes.',
  s1='1. Add RAFIQ to your phone',
  inst=[('iPhone', ['Open the link in <b>Safari</b>.', 'Tap <b>Share</b>.', 'Tap <b>Add to Home Screen</b>.']),
        ('Android', ['Open the link in <b>Chrome</b>.', 'Tap the menu <b>⋮</b>.', 'Tap <b>Add to Home screen</b>.']),
        ('Computer', ['Open the link in any browser.', 'Bookmark it.'])],
  qr='On a computer? Scan this code with your phone camera.',
  s2='2. Have these numbers ready',
  s3='3. Set it up',
  setup=['Open RAFIQ from your Home Screen.', 'Tap <b>Set up in 2 minutes</b> and answer the questions.', 'Tap <b>Show my number</b>. Your daily number is ready.'],
  dailyH='Daily use',
  dailyS='About ten seconds a day.',
  screensH='The four screens',
  screensS='RAFIQ has four main screens. Each one answers one question.',
  exxH='Extras',
  exxS='Optional. You can set these up later.',
  privH='Privacy',
  privMore='Read the privacy policy',
  faqH='Common questions',
  faq=[('Is RAFIQ free?', 'Yes. It is free to use.'),
       ('Do I need an account?', 'No. There is no sign-up and no password.'),
       ('Does it connect to my bank?', 'No. You type in the amounts yourself. On iPhone you can also bring in Apple Pay payments (see Extras).'),
       ('Does it need the internet?', 'Only to open it the first time. After you add it to your Home Screen, it also works offline.'),
       ('Where are my numbers kept?', 'Only on your phone. If you remove RAFIQ from your Home Screen, its data goes too, so save a backup.'),
       ('Is this financial advice?', 'No. RAFIQ helps you plan. It is not financial advice.')],
  endH='Ready to start?', endS='It is free and takes about two minutes.',
  moreH='More help',
  more=[('Full guide', 'Every screen and every number, explained.'), ('Live demo', 'The real app with sample numbers.'),
        ('PDF guide', 'Download and print.')],
  legal='RAFIQ helps you plan. It is not financial advice. Screens show sample numbers.'),

'ar': dict(
  title='دليل تطبيق RAFIQ · قديش بقدر أصرف اليوم؟',
  desc='RAFIQ تطبيق مصاري مجاني على تلفونكم. بيحكيلكم قديش بتقدروا تصرفوا كل يوم عشان مصاريكم تكفّي لحد الراتب. هالدليل بيشرح شو بيعمل وكيف تبلّشوا.',
  langs=('English', 'العربية'), privacy='سياسة الخصوصية', open='افتحوا RAFIQ', by='من OOS',
  kicker='دليل التطبيق',
  h1='RAFIQ بيحكيلكم قديش بتقدروا تصرفوا اليوم.',
  lead='RAFIQ تطبيق مجاني على تلفونكم. بتكتبوا فيه مصاريكم، فواتيركم ويوم الراتب. وهو بيحسب قديش بتقدروا تصرفوا كل يوم، عشان مصاريكم تكفّي لحد الراتب الجاي.',
  chips=['مجاني', 'بدون تسجيل', 'خاص', 'بيشتغل بدون إنترنت'],
  start='كيف تبلّشوا',
  shotAlt='شاشة Today بـ RAFIQ وفيها المبلغ اللي بتقدروا تصرفوه اليوم',
  onPage='بهالصفحة',
  toc=[('what', 'شو هو RAFIQ؟'), ('does', 'شو بيعمل'), ('how', 'كيف بيشتغل'), ('get', 'شو بتستفيدوا'),
       ('start', 'كيف تبلّشوا'), ('daily', 'الاستعمال اليومي'), ('screens', 'الشاشات الأربعة'), ('privacy', 'الخصوصية'), ('faq', 'أسئلة')],
  whatH='شو هو RAFIQ؟',
  what=['RAFIQ تطبيق مصاري. بيساعدكم تخططوا صرفكم من راتب للراتب اللي بعده.',
        'مش بنك، ومش مربوط بحسابكم بالبنك. انتو بتكتبوا المبالغ بإيدكم.',
        'بيفتح من رابط على متصفح التلفون. بتقدروا تضيفوه للشاشة الرئيسية، وبعدها بيفتح زي أي تطبيق.'],
  whatBox=('بسطر واحد', 'كل صبح، RAFIQ بيعطيكم رقم واحد: قديش بتقدروا تصرفوا اليوم وانتو مرتاحين.'),
  doesH='شو بيعمل RAFIQ',
  does=[('sun', 'Today', 'بيورجيكم رقمكم اليومي', 'قديش بتقدروا تصرفوا اليوم، وقديش ضايل بعد اللي صرفتوه.'),
        ('arrow', 'Ahead', 'بيشوف إذا رح توصلوا للراتب', 'مصاريكم لـ 45 يوم جايين، يوم بيوم.'),
        ('wallet', 'Debts', 'بيخطط ديونكم', 'التاريخ اللي بتخلص فيه ديونكم، وشو بيغيّر لو دفعتوا شوي زيادة.'),
        ('check', 'Coach', 'بيحكيلكم كيف وضعكم', 'تنبيهات قبل ما تصير مشكلة، وسؤال سريع: «بقدر أشتريه؟»')],
  doesX='وكمان بيحوّش للفواتير الكبيرة. إذا في فاتورة سنوية كبيرة جاية، RAFIQ بيقسمها على رواتبكم عشان تكون المصاري جاهزة بوقتها.',
  howH='كيف بيشتغل RAFIQ',
  howS='ثلاث خطوات، والحساب عليه.',
  howSteps=[('بتكتبوا أرقامكم', 'المصاري اللي معكم، الراتب ويومه، الفواتير والديون.'),
            ('RAFIQ بيحجز المصاري', 'بيطرح كل فاتورة وقسط مستحق قبل الراتب، ومصاريفكم الثابتة.'),
            ('بتاخدوا رقمكم اليومي', 'بيقسم المصاري الضايلة على الأيام لحد الراتب.')],
  exH='مثال',
  exRows=[('المصاري اللي معكم', '420.00'), ('فواتير وأقساط قبل الراتب', '− 190.00'), ('مصاريف ثابتة لحد الراتب', '− 20.00'),
          ('الضايل لحد الراتب', '= 210.00'), ('أيام لحد الراتب', '÷ 12')],
  exOut=('بتقدروا تصرفوا اليوم', '17.5 JOD'),
  exN='إذا صرفتوا 12 اليوم، RAFIQ بيورجيكم إنه ضايل 5.5 لليوم. وإذا صرفتوا أقل، رقم بكرا بيطلع.',
  getH='شو بتستفيدوا',
  get=['بتعرفوا كل صبح قديش بتقدروا تصرفوا.',
       'الفواتير ما بتفاجئكم، لأنها بتنحجز قبل ما تشوفوا رقمكم.',
       'بتعرفوا بكير إذا مصاريكم مش رح تكفّي لحد الراتب.',
       'بتعرفوا إمتى رح تخلص ديونكم.',
       'أرقامكم بتضل على تلفونكم. بدون حساب وبدون سيرفر.',
       'وهو مجاني.'],
  startH='كيف تبلّشوا',
  startS='بياخد تقريباً دقيقتين.',
  s1='1. ضيفوا RAFIQ لتلفونكم',
  inst=[('آيفون', ['افتحوا الرابط على <b>Safari</b>.', 'اضغطوا <b>مشاركة</b>.', 'اضغطوا <b>Add to Home Screen</b>.']),
        ('أندرويد', ['افتحوا الرابط على <b>Chrome</b>.', 'اضغطوا القائمة <b>⋮</b>.', 'اضغطوا <b>Add to Home screen</b>.']),
        ('كمبيوتر', ['افتحوا الرابط على أي متصفح.', 'احفظوه بالمفضلة.'])],
  qr='على الكمبيوتر؟ امسحوا الكود بكاميرا التلفون.',
  s2='2. جهّزوا هالأرقام',
  s3='3. جهّزوا التطبيق',
  setup=['افتحوا RAFIQ من الشاشة الرئيسية.', 'اضغطوا <b>Set up in 2 minutes</b> وجاوبوا على الأسئلة.', 'اضغطوا <b>Show my number</b>. رقمكم اليومي جاهز.'],
  dailyH='الاستعمال اليومي',
  dailyS='تقريباً عشر ثواني باليوم.',
  screensH='الشاشات الأربعة',
  screensS='بـ RAFIQ أربع شاشات أساسية. كل وحدة بتجاوب على سؤال.',
  exxH='إضافات',
  exxS='اختياري. بتقدروا تجهّزوها بعدين.',
  privH='الخصوصية',
  privMore='اقرأوا سياسة الخصوصية',
  faqH='أسئلة بتتكرر',
  faq=[('RAFIQ مجاني؟', 'آه، مجاني.'),
       ('بدي أعمل حساب؟', 'لا. ما في تسجيل وما في كلمة سر.'),
       ('بيرتبط بالبنك؟', 'لا. انتو بتكتبوا المبالغ بإيدكم. وعلى الآيفون بتقدروا كمان تجيبوا دفعات Apple Pay (شوفوا الإضافات).'),
       ('بدّه إنترنت؟', 'بس أول مرة بتفتحوه. بعد ما تضيفوه للشاشة الرئيسية، بيشتغل كمان بدون إنترنت.'),
       ('وين بتنحفظ أرقامي؟', 'بس على تلفونكم. إذا شلتوا RAFIQ من الشاشة الرئيسية، بياناته بتروح معه، فاحفظوا نسخة احتياطية.'),
       ('هاي نصيحة مالية؟', 'لا. RAFIQ بيساعدكم تخططوا، ومش نصيحة مالية.')],
  endH='جاهزين تبلّشوا؟', endS='مجاني، وبياخد تقريباً دقيقتين.',
  moreH='مساعدة أكثر',
  more=[('الدليل الكامل', 'كل شاشة وكل رقم، مشروح.'), ('جرّبوا التطبيق', 'التطبيق الحقيقي بأرقام مثال.'),
        ('الدليل PDF', 'نزّلوه واطبعوه.')],
  legal='RAFIQ بيساعدكم تخططوا، ومش نصيحة مالية. الأرقام بالصور مثال.'),
}


def page(c, ICON, dot, FONTS, APP, SITE):
    t = T[c['lang']]; ar = c['lang'] == 'ar'
    me, other = ('ar', 'en') if ar else ('en', 'ar')
    en_url, ar_url = 'index.html', 'ar.html'
    demo = 'overview-ar.html' if ar else 'overview.html'
    redirect = ("if(s==='en')location.replace('index.html');" if ar
                else "if(s==='ar'||(!s&&/^ar/i.test(navigator.language||'')))location.replace('ar.html');")
    lat = lambda s: f'<span class="lat" dir="ltr">{s}</span>'
    arw = f'<span class="arw" aria-hidden="true">{ICON["arrow"]}</span>'

    cur = ' aria-current="page"'
    en_cur, ar_cur = ('', cur) if ar else (cur, '')
    lang_sw = (f'<a href="{en_url}" data-lang="en" hreflang="en" lang="en"{en_cur}>{t["langs"][0]}</a>'
               f'<a href="{ar_url}" data-lang="ar" hreflang="ar" lang="ar"{ar_cur}>{t["langs"][1]}</a>')
    chips = ''.join(f'<li>{ICON["check"]}{x}</li>' for x in t['chips'])
    toc = ''.join(f'<a href="#{i}">{x}</a>' for i, x in t['toc'])
    what = ''.join(f'<p>{x}</p>' for x in t['what'])
    does = ''.join(f'<li><span class="ic">{ICON[i]}</span><div><p class="tag">{lat(s)}</p><h3>{h}</h3><p>{p}</p></div></li>'
                   for i, s, h, p in t['does'])
    how = ''.join(f'<li><span class="num">{k+1}</span><div><h3>{h}</h3><p>{p}</p></div></li>' for k, (h, p) in enumerate(t['howSteps']))
    sumc = ' class="sum"'
    rows = ''.join(f'<tr{sumc if k == 3 else ""}><th scope="row">{a}</th><td><span dir="ltr">{b}</span></td></tr>' for k, (a, b) in enumerate(t['exRows']))
    get = ''.join(f'<li>{ICON["check"]}<span>{x}</span></li>' for x in t['get'])
    inst = ''.join(f'<div class="dev"><h4>{d}</h4><ol>{"".join(f"<li>{x}</li>" for x in st)}</ol></div>' for d, st in t['inst'])
    ready = ''.join(f'<li><b>{a}</b><span>{b}</span></li>' for a, b in c['ready'])
    setup = ''.join(f'<li>{x}</li>' for x in t['setup'])
    RH = ['sun', 'plus', 'check', 'wallet']
    daily = ''.join(f'<li><span class="ic">{ICON[RH[k]]}</span><div><h3>{w}</h3><p>{h}</p></div></li>' for k, (w, h) in enumerate(c['rhythm']))
    screens = ''.join(f'<figure class="scr"><img src="img/{s}.jpg" alt="RAFIQ {tg}" width="780" height="1688" loading="lazy">'
                      f'<figcaption><p class="tag">{lat(tg)}</p><h3>{q}</h3><p>{d}</p></figcaption></figure>'
                      for s, tg, q, d in c['screens'])
    extras = ''.join(f'<details><summary>{h}</summary><ol>{"".join(f"<li>{x}</li>" for x in st)}</ol><p class="note">{note}</p></details>'
                     for h, st, note in c['ex'])
    priv = ''.join(f'<li><span class="ic">{ICON[i]}</span><p>{x}</p></li>' for i, x in zip(['phone', 'shield', 'save'], c['st_']))
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in t['faq'])
    more_links = [c['file'], demo, c['pdf']]
    more = ''.join(f'<li><a href="{u}"{" download" if u.endswith(".pdf") else ""}><b>{h}</b><span>{s}</span>{arw}</a></li>'
                   for u, (h, s) in zip(more_links, t['more']))
    x_out = t['exOut']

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
<script>try{{var s=localStorage.getItem('rafiq.lang');{redirect}}}catch(e){{}}</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FONTS}" rel="stylesheet">
<link rel="stylesheet" href="home.css?{V('home.css')}">
</head>
<body class="{me}">

<header class="bar">
  <div class="wrap bar-in">
    <a class="brand" href="#top" aria-label="RAFIQ"><img src="img/mark.png" alt="" width="36" height="36"><span class="nm" dir="ltr">RAFIQ</span><span class="byo">{t['by']}</span></a>
    <nav class="links">
      <span class="lang">{lang_sw}</span>
      <a class="priv" href="{c['priv']}">{t['privacy']}</a>
      <a class="btn sm" href="{APP}">{t['open']}</a>
    </nav>
  </div>
</header>

<main id="top">
<section class="hero">
  <div class="wrap hero-in">
    <div>
      <p class="kick">{t['kicker']}</p>
      <h1>{dot(t['h1'])}</h1>
      <p class="lead">{t['lead']}</p>
      <ul class="chips">{chips}</ul>
      <p class="ctas"><a class="btn" href="{APP}">{t['open']}{arw}</a><a class="btn ghost" href="#start">{t['start']}</a></p>
    </div>
    <figure class="phone"><img src="img/today.jpg" alt="{t['shotAlt']}" width="780" height="1688"></figure>
  </div>
</section>

<div class="wrap"><nav class="toc" aria-label="{t['onPage']}"><p>{t['onPage']}</p><div>{toc}</div></nav></div>

<section id="what" class="sec"><div class="wrap two">
  <div><h2>{dot(t['whatH'])}</h2>{what}</div>
  <aside class="note-box"><p class="kick">{t['whatBox'][0]}</p><p class="big">{t['whatBox'][1]}</p></aside>
</div></section>

<section id="does" class="sec alt"><div class="wrap">
  <h2>{dot(t['doesH'] + '.')}</h2>
  <ul class="cards">{does}</ul>
  <p class="aside">{t['doesX']}</p>
</div></section>

<section id="how" class="sec"><div class="wrap two">
  <div><h2>{dot(t['howH'] + '.')}</h2><p class="sub">{t['howS']}</p><ol class="steps">{how}</ol></div>
  <div class="example"><p class="kick">{t['exH']}</p><table>{rows}</table>
    <p class="out"><span>{x_out[0]}</span><b dir="ltr">{x_out[1]}</b></p><p class="small">{t['exN']}</p></div>
</div></section>

<section id="get" class="sec alt"><div class="wrap">
  <h2>{dot(t['getH'] + '.')}</h2>
  <ul class="ticks">{get}</ul>
  <p class="ctas"><a class="btn" href="{APP}">{t['open']}{arw}</a></p>
</div></section>

<section id="start" class="sec"><div class="wrap">
  <h2>{dot(t['startH'] + '.')}</h2><p class="sub">{t['startS']}</p>
  <h3 class="step-h">{t['s1']}</h3>
  <div class="devs">{inst}<figure class="qr"><img src="img/qr.svg" alt="" width="104" height="104"><figcaption>{t['qr']}</figcaption></figure></div>
  <h3 class="step-h">{t['s2']}</h3>
  <ul class="ready">{ready}</ul>
  <h3 class="step-h">{t['s3']}</h3>
  <ol class="plain">{setup}</ol>
</div></section>

<section id="daily" class="sec alt"><div class="wrap">
  <h2>{dot(t['dailyH'] + '.')}</h2><p class="sub">{t['dailyS']}</p>
  <ul class="cards four">{daily}</ul>
</div></section>

<section id="screens" class="sec"><div class="wrap">
  <h2>{dot(t['screensH'] + '.')}</h2><p class="sub">{t['screensS']}</p>
  <div class="scrs">{screens}</div>
  <h3 class="step-h">{t['exxH']}</h3><p class="sub">{t['exxS']}</p>
  <div class="acc">{extras}</div>
</div></section>

<section id="privacy" class="sec alt"><div class="wrap">
  <h2>{dot(t['privH'] + '.')}</h2>
  <ul class="cards three">{priv}</ul>
  <p><a class="txt" href="{c['priv']}">{t['privMore']}{arw}</a></p>
</div></section>

<section id="faq" class="sec"><div class="wrap narrow">
  <h2>{dot(t['faqH'] + '.')}</h2>
  <div class="acc">{faq}</div>
</div></section>

<section class="end"><div class="wrap">
  <h2>{dot(t['endH'])}</h2><p>{t['endS']}</p>
  <p class="ctas"><a class="btn gold" href="{APP}">{t['open']}{arw}</a></p>
</div></section>
</main>

<footer class="foot"><div class="wrap">
  <h2 class="mh">{t['moreH']}</h2>
  <ul class="more">{more}</ul>
  <div class="fb">
    <p class="made"><span>{c['by']}</span><img src="img/logo-black.png" alt="OOS" width="96" height="26"></p>
    <p class="fl"><span class="lang">{lang_sw}</span><a href="{c['priv']}">{t['privacy']}</a></p>
  </div>
  <p class="legal">{t['legal']}</p>
</div></footer>
<script>try{{localStorage.setItem('rafiq.lang','{me}');document.querySelectorAll('[data-lang]').forEach(function(a){{a.addEventListener('click',function(){{localStorage.setItem('rafiq.lang',a.dataset.lang)}})}})}}catch(e){{}}</script>
</body>
</html>
'''
    if ar:  # English app words inside Arabic: keep them whole and in the right order
        html = re.sub(r'<b>([A-Za-z][^<]*)</b>', r'<b class="lat" dir="ltr">\1</b>', html)
    return html


def build(C, ICON, dot, FONTS, APP, SITE):
    for c in C.values():
        name = 'index.html' if c['lang'] == 'en' else 'ar.html'
        (HERE / name).write_text(page(c, ICON, dot, FONTS, APP, SITE), encoding='utf-8')
