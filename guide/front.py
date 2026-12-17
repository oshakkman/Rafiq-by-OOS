"""The guide's front door: guide/index.html (EN) and guide/ar.html (AR).
A scroll story in the OOS style: the mark opens into the RAFIQ wordmark, a short pitch, what you get,
how it works, then the guide in five clear steps, privacy, and the way in.
Built by build.py from its copy (C) plus the short lines below. Looks: front.css. Motion: front.js."""
import hashlib, pathlib
HERE = pathlib.Path(__file__).parent
V = lambda f: hashlib.md5((HERE / f).read_bytes()).hexdigest()[:8]

T = {
'en': dict(
  title='RAFIQ · Your money coach',
  desc='One calm number every morning: what you can safely spend today and still reach payday. Free, private, no sign-up. A short guide in five steps.',
  skip='Skip to the guide', menu=('Open menu', 'Close menu'),
  nav=[('get', 'What you get'), ('how', 'How it works'), ('guide', 'The guide'), ('privacy', 'Privacy')],
  meta=('Your money coach', 'Free · Private · No sign-up', 'Scroll to open'),
  pitch='One calm number, every morning.', pitchS='What you can safely spend today, and still reach payday.',
  seeHow='See how it works',
  prob=['Salary gone by the 20th?', 'Bills catch you off guard?', 'Not sure you’ll reach payday?'], ans='One number fixes that.',
  getK='What you get', getH='Less guessing. More calm.',
  get=[('today', 'Know today’s number', 'Wake up to what you can spend. Nothing to work out.'),
       ('ahead', 'See payday coming', 'Your cash for the next 45 days, payday included.'),
       ('debts', 'Get debt-free sooner', 'See the date, and what a little extra changes.')],
  howK='How it works', howH='Three lines. One number.',
  split=('Where 420 JOD goes', 'Bills and debts', 'Regular costs', 'Free until payday', '÷ 12 days to payday', 'safe to spend each day'),
  calcH='Try your own number.', cl=('Cash now', 'Bills and debt payments before payday', 'Days to payday'),
  res='safe to spend today', calcN='A simplified version, to get a feel. The app counts everything.',
  guideK='The guide', guideH='Five short steps.', guideS='Do them once. After that, it takes ten seconds a day.',
  step='Step',
  names=['Get it', 'Set it up', 'Daily rhythm', 'Four screens', 'Extras'],
  s1H='Get it on your phone.', s1S='No App Store. It opens from a link, then lives on your Home Screen.',
  bubble=('Tap Share.', 'Then Add to Home Screen.', 'Open RAFIQ. Done.'),
  dev=('Android', 'Chrome menu ⋮, then Add to Home screen.', 'iPad, Windows, Mac', 'Open the link in any browser and bookmark it.'),
  qr='On a computer? Scan this with your phone.',
  s2S='Have these ready, then answer a few questions.', s2T='Then two taps.',
  s3S='Ten seconds a day. That is the whole habit.', s3C='Logging a payment: amount, type, save.',
  s4S='Tap a screen to see what it answers.',
  s5S='Optional. Open one when you have a moment.',
  privK='Privacy',
  liveDemo='Try the live demo', fullS='Every screen and every number, explained.', demoS='The real app with sample numbers.',
  full='Read the full guide', sec='Sections', of='of'),
'ar': dict(
  title='RAFIQ · مدرّب مصاريكم',
  desc='رقم واحد هادي كل صبح: قديش بتقدروا تصرفوا اليوم بأمان وتضلّوا واصلين للراتب. مجاني، خاص، بدون تسجيل. دليل قصير بخمس خطوات.',
  skip='روحوا للدليل', menu=('افتحوا القائمة', 'سكّروا القائمة'),
  nav=[('get', 'شو بتاخدوا'), ('how', 'كيف بيشتغل'), ('guide', 'الدليل'), ('privacy', 'الخصوصية')],
  meta=('مدرّب مصاريكم', 'مجاني · خاص · بدون تسجيل', 'انزلوا لتحت'),
  pitch='رقم واحد هادي، كل صبح.', pitchS='قديش بتقدروا تصرفوا اليوم بأمان، وتضلّوا واصلين للراتب.',
  seeHow='شوفوا كيف بيشتغل',
  prob=['الراتب بيخلص قبل 20 بالشهر؟', 'الفواتير بتفاجئكم؟', 'مش متأكدين رح توصلوا للراتب؟'], ans='رقم واحد بيحلّها.',
  getK='شو بتاخدوا', getH='حسبة أقل. راحة أكثر.',
  get=[('today', 'اعرفوا رقم اليوم', 'بتصحوا وبتعرفوا قديش بتقدروا تصرفوا. بدون حسابات.'),
       ('ahead', 'شوفوا الراتب جاي', 'مصاريكم لـ 45 يوم لقدّام، مع يوم الراتب.'),
       ('debts', 'خلّصوا ديونكم أسرع', 'شوفوا التاريخ، وشو بيغيّر لو دفعتوا شوي زيادة.')],
  howK='كيف بيشتغل', howH='ثلاث سطور. رقم واحد.',
  split=('وين بتروح الـ 420 دينار', 'فواتير وأقساط', 'مصاريف ثابتة', 'حر لحد الراتب', '÷ 12 يوم لحد الراتب', 'آمن تصرفوه كل يوم'),
  calcH='جرّبوا رقمكم.', cl=('المصاري اللي معكم', 'فواتير وأقساط قبل الراتب', 'أيام لحد الراتب'),
  res='آمن تصرفوه اليوم', calcN='نسخة مبسّطة عشان تاخدوا فكرة. التطبيق بيحسب كل اشي.',
  guideK='الدليل', guideH='خمس خطوات قصيرة.', guideS='بتعملوها مرة وحدة. وبعدها عشر ثواني باليوم.',
  step='خطوة',
  names=['جيبوه', 'جهّزوه', 'روتينكم', 'أربع شاشات', 'إضافات'],
  s1H='جيبوه على تلفونكم.', s1S='بدون App Store. بيفتح من رابط، وبيضل على الشاشة الرئيسية.',
  bubble=('اضغطوا مشاركة.', 'وبعدين Add to Home Screen.', 'افتحوا RAFIQ. خلصنا.'),
  dev=('أندرويد', 'من قائمة Chrome ⋮، اختاروا Add to Home screen.', 'آيباد، ويندوز، ماك', 'افتحوا الرابط بأي متصفح واحفظوه بالمفضّلة.'),
  qr='على الكمبيوتر؟ امسحوا الكود بتلفونكم.',
  s2S='جهّزوا هدول، وبعدين جاوبوا على كم سؤال.', s2T='وبعدين ضغطتين.',
  s3S='عشر ثواني باليوم. هاي كل العادة.', s3C='تسجيل دفعة: المبلغ، النوع، وحفظ.',
  s4S='اضغطوا على شاشة لتشوفوا شو بتجاوب.',
  s5S='اختياري. افتحوا وحدة لما يكون عندكم وقت.',
  privK='الخصوصية',
  liveDemo='جرّبوا التطبيق', fullS='كل شاشة وكل رقم، مشروح.', demoS='التطبيق الحقيقي بأرقام مثال.',
  full='اقرأوا الدليل الكامل', sec='الأقسام', of='من'),
}

def front(c, ICON, dot, by, FONTS, APP, SITE):
    t = T[c['lang']]; ar = c['lang'] == 'ar'
    me, other = ('ar', 'en') if ar else ('en', 'ar')
    other_url = 'index.html' if ar else 'ar.html'
    demo = 'overview-ar.html' if ar else 'overview.html'
    redirect = ("if(s==='en')location.replace('index.html');" if ar
                else "if(s==='ar'||(!s&&/^ar/i.test(navigator.language||'')))location.replace('ar.html');")
    arw = f'<span class="arw" aria-hidden="true">{ICON["arrow"]}</span>'
    down = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M8 3v10M4 9l4 4 4-4"/></svg>'
    share = '<svg viewBox="0 0 24 24"><path d="M8.5 9.5H6.5v11h11v-11h-2"/><path d="M12 3v11M8.5 6.5L12 3l3.5 3.5"/></svg>'
    plus = '<svg viewBox="0 0 24 24"><rect x="4" y="4" width="16" height="16" rx="4"/><path d="M12 8v8M8 12h8"/></svg>'
    back = '<svg viewBox="0 0 24 24"><path d="M14 6l-6 6 6 6"/></svg>'
    book = '<svg viewBox="0 0 24 24"><path d="M4 5.5A2.5 2.5 0 016.5 3H20v15H6.5A2.5 2.5 0 004 20.5zM4 20.5A2.5 2.5 0 006.5 23H20v-5"/></svg>'
    chev = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="m6 3 5 5-5 5"/></svg>'
    cap = lambda s: s[:1].upper() + s[1:]

    # --- pieces ---
    prob = ''.join(f'<p class="ph" aria-hidden="true">{x}</p>' for x in t['prob'])
    get = ''.join(f'<li class="rv"><figure class="shotf"><img src="img/{img}.jpg" alt="" width="780" height="1688" loading="lazy"></figure>'
                  f'<h3>{dot(h + ".")}</h3><p>{p}</p></li>' for img, h, p in t['get'])
    chips = ''.join(f'<li>{x}</li>' for x in c['chips'])
    how = ''.join(f'<li class="rv"><span class="n u">0{k+1}</span><p><b>{a}</b> {b}</p></li>' for k, (a, b) in enumerate(c['how']))
    tiles = ''.join('<i></i>' for _ in range(12))
    names = t['names']
    def head(k, h, s):
        return (f'<div class="sh rv"><p class="kk"><span class="u">{t["step"]} 0{k+1}</span><span class="kn">{names[k]}</span></p>'
                f'<h2>{dot(h)}</h2><p class="sub">{s}</p></div>')
    inst = ''.join(f'<li class="rv"><span class="ic">{ICON[i]}</span><div><h3>{h}</h3><p>{p}</p></div></li>' for i, h, p in c['steps'][:2])
    taps = ''.join(f'<li class="rv"><span class="ic">{ICON[i]}</span><div><h3>{h}</h3><p>{p}</p></div></li>' for i, h, p in c['steps'][2:]).replace('The list below is all you need.', 'The list above is all you need.').replace('القائمة تحت هي', 'القائمة فوق هي')
    ready = ''.join(f'<li class="rv" style="--i:{k}"><span class="tick" aria-hidden="true"></span><div><b>{a}</b><span>{b}</span></div></li>' for k, (a, b) in enumerate(c['ready']))
    RH = ['sun', 'plus', 'check', 'wallet']
    rhythm = ''.join(f'<li class="rv" style="--i:{k}"><span class="ic">{ICON[RH[k]]}</span><span class="when">{w}</span><b>{h}</b></li>' for k, (w, h) in enumerate(c['rhythm']))
    tabs = ''.join(f'<button class="tab" type="button" role="tab" id="tb{k}" aria-controls="tp{k}" aria-selected="{str(k == 0).lower()}" tabindex="{0 if k == 0 else -1}">'
                   f'<span class="n u">0{k+1}</span><span class="tn" dir="ltr">{tg}</span><span class="tq">{q}</span>{chev}</button>'
                   for k, (s, tg, q, d) in enumerate(c['screens']))
    panels = ''.join(f'<div class="tp" role="tabpanel" id="tp{k}" aria-labelledby="tb{k}"{"" if k == 0 else " hidden"}>'
                     f'<figure class="shotf big"><img src="img/{s}.jpg" alt="RAFIQ · {tg}" width="780" height="1688" loading="lazy"></figure>'
                     f'<div><p class="tg" dir="ltr">{tg}</p><h3>{q}</h3><p>{d}</p></div></div>'
                     for k, (s, tg, q, d) in enumerate(c['screens']))
    extras = ''.join(f'<details class="ex rv"{" open" if k == 0 else ""}><summary><span class="n u">0{k+1}</span><span class="et">{h}</span><span class="pm" aria-hidden="true"></span></summary>'
                     f'<ol>{"".join(f"<li>{x}</li>" for x in st)}</ol><p class="note">{note}</p></details>'
                     for k, (h, st, note) in enumerate(c['ex']))
    store = ''.join(f'<li class="rv"><span class="ic">{ICON[i]}</span><p>{x}</p></li>' for i, x in zip(['phone', 'shield', 'save'], c['st_']))
    sx = t['split']

    return f'''<!DOCTYPE html>
<html lang="{c['lang']}" dir="{c['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<meta property="og:title" content="{t['title']}">
<meta property="og:description" content="{t['desc']}">
<meta property="og:image" content="{SITE}guide/video/setup-{c['lang']}.jpg">
<meta name="theme-color" content="#111214">
<link rel="icon" type="image/png" href="img/mark.png">
<link rel="alternate" hreflang="en" href="{SITE}guide/"><link rel="alternate" hreflang="ar" href="{SITE}guide/ar.html">
<script>try{{var s=localStorage.getItem('rafiq.lang');{redirect}}}catch(e){{}}</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FONTS}" rel="stylesheet">
<link rel="stylesheet" href="front.css?{V('front.css')}">
</head>
<body class="{me}" data-tone="ink">
<a class="sk" href="#guide">{t['skip']}</a>

<header class="top clear" id="top">
  <div class="bar">
    <a class="brand" href="#hero"><img src="img/mark.png" alt="" width="28" height="28"><span class="u">rafiq<i>.</i></span></a>
    <nav class="mid">{''.join(f'<a class="lk" href="#{i}">{n}</a>' for i, n in t['nav'])}</nav>
    <div class="rt"><a class="lang" href="{other_url}" data-lang="{other}" hreflang="{other}">{c['switch']}</a><a class="btn gp" href="{APP}">{c['open']}</a>
      <button class="mb" id="mb" type="button" aria-expanded="false" aria-controls="mm" aria-label="{t['menu'][0]}" data-l="{t['menu'][0]}|{t['menu'][1]}"><i></i><i></i></button></div>
  </div>
  <nav class="mm" id="mm" hidden>{''.join(f'<a href="#{i}">{n}</a>' for i, n in t['nav'])}<a class="btn gp" href="{APP}">{c['open']}</a></nav>
  <div class="prog" id="prog"></div>
</header>
<nav class="sn" aria-label="{t['sec']}"><ol id="snl"></ol></nav>
<p class="cur" aria-hidden="true"><b class="u" id="snN">01</b><span id="snOf" data-of="{t['of']}"></span><span id="snT"></span></p>

<main>
<section class="hero" id="hero" data-tone="ink" data-name="RAFIQ">
  <div class="hstg" id="hstg">
    <svg class="cash" viewBox="0 0 1000 400" preserveAspectRatio="none" aria-hidden="true">
      <g class="grid"><path d="M0 100H1000M0 200H1000M0 300H1000"/></g>
      <path class="ln" pathLength="1" d="M0 250L70 262L140 276L210 292L280 305L320 312L320 120L400 140L480 160L560 182L640 204L720 228L800 252L860 268L860 96L930 112L1000 128"/>
      <circle class="pd" cx="320" cy="120" r="6"/><circle class="pd" cx="860" cy="96" r="6"/>
    </svg>
    <div class="pnl l" aria-hidden="true"></div><div class="pnl r" aria-hidden="true"></div>
    <div class="ttl"><h1 class="wm u" dir="ltr" aria-label="RAFIQ"><span aria-hidden="true">r</span><span class="tl" aria-hidden="true"><b>a</b><b>f</b><b>i</b><b>q</b></span><i aria-hidden="true">.</i></h1></div>
    <p class="meta m1">{t['meta'][0]}</p><p class="meta m2">{t['meta'][1]}</p><p class="meta m3" aria-hidden="true">{t['meta'][2]}<span class="mo"></span></p>
    <div class="aft" id="aft">
      <p class="pitch">{dot(t['pitch'])}</p>
      <div class="num"><b class="u" dir="ltr">{c['st'][0]}</b><span>{c['st'][1]}</span></div>
      <p class="ps">{t['pitchS']}</p>
      <div class="ctas"><a class="btn gp big" href="{APP}">{c['cta']}{arw}</a><a class="ghost" href="#get">{t['seeHow']}{down}</a></div>
    </div>
  </div>
</section>

<section class="prob" id="problem" data-tone="ink" data-name="{t['prob'][0]}">
  <div class="stage"><div class="say">{prob}<h2 class="ph ans">{dot(t['ans'])}</h2></div></div>
</section>

<section class="band get" id="get" data-tone="soft" data-name="{t['getK']}">
  <div class="hd rv"><p class="kk"><span class="kn">{t['getK']}</span></p><h2>{dot(t['getH'])}</h2></div>
  <ul class="cards">{get}</ul>
  <ul class="chips rv">{chips}</ul>
</section>

<section class="band how" id="how" data-tone="white" data-name="{t['howK']}">
  <div class="hd rv"><p class="kk"><span class="kn">{t['howK']}</span></p><h2>{dot(t['howH'])}</h2></div>
  <div class="hgrid">
    <ol class="lines">{how}</ol>
    <figure class="split rv" aria-label="{sx[0]}">
      <figcaption>{sx[0]}</figcaption>
      <div class="sbar" dir="ltr"><span class="b1" style="--w:45.2%"><em class="u">190</em></span><span class="b2" style="--w:4.8%"></span><span class="b3" style="--w:50%"><em class="u">210</em></span></div>
      <ul class="lg"><li><i class="k1"></i>{sx[1]} <b class="u" dir="ltr">190</b></li><li><i class="k2"></i>{sx[2]} <b class="u" dir="ltr">20</b></li><li><i class="k3"></i>{sx[3]} <b class="u" dir="ltr">210</b></li></ul>
      <p class="div">{sx[4]}</p>
      <div class="tiles" dir="ltr">{tiles}</div>
      <p class="per"><b class="u" dir="ltr">17.5 JOD</b> <span>{sx[5]}</span></p>
    </figure>
  </div>
  <div class="calc rv">
    <h3>{dot(t['calcH'])}</h3>
    <div class="cbox">
      <div class="sl">
        <label><span>{t['cl'][0]}</span><output id="o1" class="u">420</output><input type="range" id="i1" min="0" max="2000" step="10" value="420"></label>
        <label><span>{t['cl'][1]}</span><output id="o2" class="u">190</output><input type="range" id="i2" min="0" max="1000" step="5" value="190"></label>
        <label><span>{t['cl'][2]}</span><output id="o3" class="u">12</output><input type="range" id="i3" min="1" max="31" step="1" value="12"></label>
      </div>
      <div class="out"><p class="res"><b class="u" id="res">19.1</b><span class="u">JOD</span></p><p class="rl">{t['res']}</p><div class="dots" id="dots" aria-hidden="true"></div><p class="cn">{t['calcN']}</p></div>
    </div>
  </div>
</section>

<section class="band gdiv" id="guide" data-tone="ink" data-name="{t['guideK']}">
  <div class="hd rv"><p class="kk"><span class="kn">{t['guideK']}</span></p><h2 class="huge">{dot(t['guideH'])}</h2><p class="sub">{t['guideS']}</p></div>
  <ol class="gtoc rv">{''.join(f'<li><a href="#s{k+1}"><span class="n u">0{k+1}</span><span>{n}</span>{chev}</a></li>' for k, n in enumerate(names))}</ol>
</section>

<section class="band step s1" id="s1" data-tone="ink" data-name="{names[0]}">
  {head(0, t['s1H'], t['s1S'])}
  <div class="sgrid">
    <div class="inst rv" aria-hidden="true">
      <div class="phn">
        <div class="st t1"><div class="bub">{t['bubble'][0]}</div><div class="fing">&#x1F447;</div></div>
        <div class="st t2"><div class="menu"><span>{share}Copy</span><span class="hi">{plus}Add to Home Screen</span><span>{book}Add Bookmark</span></div><div class="bub b2">{t['bubble'][1]}</div><div class="fing f2">&#x1F447;</div></div>
        <div class="st t3"><div class="home"><span></span><span></span><span class="app"><img src="img/mark.png" alt=""><em>RAFIQ</em></span><span></span></div><div class="bub b3">{t['bubble'][2]}</div></div>
        <div class="sbr"><i>{back}</i><b>oshakkman.github.io</b><i class="sh">{share}</i></div>
      </div>
    </div>
    <div>
      <ol class="steps">{inst}</ol>
      <dl class="devs rv"><div><dt>{t['dev'][0]}</dt><dd>{t['dev'][1]}</dd></div><div><dt>{t['dev'][2]}</dt><dd>{t['dev'][3]}</dd></div></dl>
      <figure class="qr rv"><img src="img/qr.svg" alt="" width="96" height="96"><figcaption>{t['qr']}</figcaption></figure>
    </div>
  </div>
</section>

<section class="band step s2" id="s2" data-tone="soft" data-name="{names[1]}">
  {head(1, cap(c['sH']), t['s2S'])}
  <div class="sgrid r">
    <div><h3 class="lh">{dot(c['readyH'])}</h3><ul class="ready">{ready}</ul></div>
    <div><h3 class="lh">{t['s2T']}</h3><ol class="steps lt">{taps}</ol>
      <div class="mini rv" aria-hidden="true"><span class="ok">On track</span><b class="u" id="mini">0.0</b><span class="ml">{c['st'][1]}</span><i class="mb2"></i></div></div>
  </div>
</section>

<section class="band step s3" id="s3" data-tone="gold" data-name="{names[2]}">
  {head(2, c['rhythmH'], t['s3S'])}
  <div class="sgrid r">
    <ol class="rhythm">{rhythm}</ol>
    <figure class="shotf mid rv"><img src="img/add.jpg" alt="" width="780" height="1688" loading="lazy"><figcaption>{t['s3C']}</figcaption></figure>
  </div>
</section>

<section class="band step s4" id="s4" data-tone="ink" data-name="{names[3]}">
  {head(3, c['scrH'], t['s4S'])}
  <div class="tabs rv"><div class="tl2" role="tablist" id="tabs">{tabs}</div><div class="tps">{panels}</div></div>
</section>

<section class="band step s5" id="s5" data-tone="soft" data-name="{names[4]}">
  {head(4, c['exH'], t['s5S'])}
  <div class="exs">{extras}</div>
</section>

<section class="band priv" id="privacy" data-tone="ocean" data-name="{t['privK']}">
  <div class="hd rv"><span class="lock">{ICON['lock']}</span><p class="kk"><span class="kn">{t['privK']}</span></p><h2>{dot(cap(c['pH']))}</h2><p class="sub">{c['pS']}</p></div>
  <ul class="store">{store}</ul>
  <p class="rv"><a class="btn wt" href="{c['priv']}">{c['pL']}{arw}</a></p>
</section>

<section class="band final" id="start" data-tone="gold" data-name="{cap(c['fH']).rstrip('.؟?')}">
  <div class="fgrid">
    <div class="rv"><h2 class="huge">{dot(cap(c['fH']))}</h2><p class="sub">{c['fS']}</p>
      <p class="ctas"><a class="btn dk big" href="{APP}">{c['cta']}{arw}</a></p>
      <figure class="qr"><img src="img/qr.svg" alt="" width="96" height="96"><figcaption>{c['pdf_scan']}</figcaption></figure></div>
    <ul class="more rv">
      <li><a href="{c['file']}"><b>{t['full']}</b><span>{t['fullS']}</span>{arw}</a></li>
      <li><a href="{demo}"><b>{t['liveDemo']}</b><span>{t['demoS']}</span>{arw}</a></li>
      <li><a href="{c['priv']}"><b>{c['pL']}</b><span>{c['pS']}</span>{arw}</a></li>
      <li><a href="{c['pdf']}" download><b>{c['dl']}</b><span>PDF · A4</span><span class="arw" aria-hidden="true">{ICON['down']}</span></a></li>
    </ul>
  </div>
</section>
</main>

<footer class="foot">
  {by(c)}
  <p class="legal">{c['legal']}</p>
  <p class="links"><a href="{c['priv']}">{c['pL']}</a><a href="{c['file']}">{t['full']}</a><a href="{other_url}" data-lang="{other}" hreflang="{other}">{c['switch']}</a></p>
</footer>
<script>try{{localStorage.setItem('rafiq.lang','{me}')}}catch(e){{}}</script>
<script src="front.js?{V('front.js')}"></script>
</body>
</html>
'''

def build(C, ICON, dot, by, FONTS, APP, SITE):
    for c in C.values():
        name = 'index.html' if c['lang'] == 'en' else 'ar.html'
        (HERE / name).write_text(front(c, ICON, dot, by, FONTS, APP, SITE), encoding='utf-8')
