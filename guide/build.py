"""Builds guide/index.html (EN) and guide/ar.html (AR) from one template.
Edit the copy below, then run:  python3 guide/build.py"""
import os
HERE = os.path.dirname(os.path.abspath(__file__))

C = {
'en': dict(
  lang='en', dir='ltr', file='index.html', title='RAFIQ by OOS — Know what you can spend today',
  nav=['English', 'العربية', 'PDF', 'Open the app'], pdf='RAFIQ-guide-EN.pdf',
  by='a product by',
  pron=['/ra·fiq/', 'noun', 'رفيق'],
  defs=['<b>a companion</b> who walks with you.',
        '<b>the app</b> that tells you what you can safely spend today, so your salary makes it to payday.'],
  hook='Salary gone by the 20th?<br><span class="g">Not this month.</span>',
  hookp='RAFIQ turns your salary, bills and debts into one daily number. Spend it without guessing. Keep the rest without trying.',
  proofs=[('1', 'number to check each morning'), ('10s', 'to log a payment'), ('0', 'people who can see your data')],
  st=[('10.0 JOD', 'safe to spend today'), ('On track', 'you reach payday'), ('20 days', 'logged in a row')],
  bandH='Free. Private. No sign-up.', chips=['Works offline', 'Built for JOD', 'English UI', 'No ads, no tracking'],
  how='Scan with your iPhone camera → Add to Home Screen → done.',
  f1='RAFIQ Guide',
  getH='What you get.', getS='Four screens. Each one answers one question.',
  feats=[('Today', 'One number. Spend it guilt-free.', 'Your safe amount for today, and the next best step.'),
         ('Ahead', 'See payday coming.', 'Your cash for the next 45 days, with every bill on the way.'),
         ('Debts', 'Get your debt-free date.', 'Slide to pay extra and watch the date move closer.'),
         ('Coach', 'A score that grows with you.', 'Money health out of 100, your patterns, and “can I afford it?”.')],
  whyN='10', whyNb='seconds a day.', whyNs='That is the whole habit.',
  why=[('No spreadsheets.', 'RAFIQ does the maths. You get one clear number.'),
       ('No judgement.', 'It tells you where you stand, then the next step. That is it.'),
       ('No one sees it.', 'No account, no cloud. Your numbers stay on your phone.')],
  startH='Set up in 2 minutes.',
  steps=[('Open', 'Scan the code on the cover, or open the link in Safari.'),
         ('Install', 'Tap Share, then “Add to Home Screen”. It now works like an app, even offline.'),
         ('Add your basics', 'Cash you have now, salary and payday, and any debts.'),
         ('Read your number', 'Your safe amount for today is ready. Check it each morning.')],
  useH='How to use it.', useS='A rhythm, not a chore.',
  rhythm=[('Morning', 'Read your number.', 'Open RAFIQ. Today’s safe amount is at the top.'),
          ('When you pay', 'Log it in 10 seconds.', 'Tap +, type the amount, pick a category. Or let Wallet do it (right).'),
          ('At night', 'Spent nothing? Tap “Nothing”.', 'It keeps your streak and your numbers honest.'),
          ('Payday', 'Tap “Got it”.', 'Your salary goes in and the new month plans itself.'),
          ('Weekly', 'Save a backup.', 'My data → Backup. Keep the file in iCloud Drive.')],
  scK='Apple Wallet × RAFIQ', scH='Pay with Apple Pay. It gets noted for you.',
  scL='A 3-minute setup in the Shortcuts app (iOS 17 or later). Every Apple Pay tap is saved to a note. Paste the note into RAFIQ when you like.',
  sc=['In <b>Notes</b>, make a note called <code>RAFIQ inbox</code>.',
      'In <b>Shortcuts</b>, open <b>Automation</b> → <b>+</b> → <b>Transaction</b>. Pick your cards, choose <b>Run Immediately</b>, then <b>Next</b>.',
      'Tap <b>New Blank Automation</b>. Add a <b>Text</b> action and fill it with: <b>Current Date</b> · <b>Merchant</b> · <b>Amount</b>. Tap Current Date and set Date Format to Custom <code>yyyy-MM-dd</code>.',
      'Add <b>Append to Note</b> and choose <code>RAFIQ inbox</code>. Tap Done.',
      'Any time: open the note, Select All, Copy. In RAFIQ tap <b>+</b> → <b>Apple Pay import</b> → <b>Paste</b> → <b>Read payments</b> → <b>Save</b>.'],
  scN='Already-saved payments are skipped, so you never need to clear the note.',
  privN='0', privH='Your numbers never leave your phone.',
  privP='No account, no server, no tracking. A built-in lock blocks RAFIQ from contacting any server. Your note and backup stay with you.',
  oosTag='Engineering digital clarity.',
  oosP='RAFIQ is built by OOS — Order of Systems. We make businesses run on systems, not on one person: risk, operations and governance, digital enablement and change, workflows and systems setup.',
  cta='Book a 15-minute call', ctaS='OOS · Order of Systems',
  legal='RAFIQ helps you plan. It is not financial advice. Screens show sample numbers. Apple Pay, Wallet and Shortcuts are Apple trademarks.',
  alt='RAFIQ Today screen'),
'ar': dict(
  lang='ar', dir='rtl', file='ar.html', title='RAFIQ by OOS — اعرفوا قديش بتقدروا تصرفوا اليوم',
  nav=['English', 'العربية', 'PDF', 'افتحوا التطبيق'], pdf='RAFIQ-guide-AR.pdf',
  by='منتج من',
  pron=['/ra·fiq/', 'اسم', 'رفيق'],
  defs=['<b>صاحب</b> بيمشي معكم.',
        '<b>التطبيق</b> اللي بيحكيلكم قديش بتقدروا تصرفوا اليوم بأمان، عشان الراتب يوصل للراتب.'],
  hook='الراتب بيخلص قبل ٢٠؟<br><span class="g">مش هالشهر.</span>',
  hookp='RAFIQ بيحوّل الراتب والفواتير والديون لرقم واحد كل يوم. اصرفوه بدون تخمين، والباقي بيضل بدون ما تحاولوا.',
  proofs=[('1', 'رقم تشوفوه كل صبح'), ('10s', 'لتسجيل أي دفعة'), ('0', 'أشخاص بيشوفوا بياناتكم')],
  st=[('10.0 JOD', 'آمن تصرفوه اليوم'), ('On track', 'بتوصلوا للراتب'), ('20 يوم', 'تسجيل ورا بعض')],
  bandH='مجاني. خاص. بدون تسجيل.', chips=['بيشتغل بدون إنترنت', 'معمول للدينار', 'واجهة إنجليزي', 'بدون إعلانات ولا تتبّع'],
  how='امسحوا الكود بكاميرا الآيفون ← إضافة إلى الشاشة الرئيسية ← خلصنا.',
  f1='دليل RAFIQ',
  getH='شو بتاخدوا.', getS='أربع شاشات. كل وحدة بتجاوب على سؤال واحد.',
  feats=[('Today', 'رقم واحد. اصرفوه وإنتو مرتاحين.', 'المبلغ الآمن لليوم، وأحسن خطوة جاية.'),
         ('Ahead', 'شوفوا الراتب جاي.', 'مصاريكم لـ 45 يوم جايين، مع كل فاتورة بالطريق.'),
         ('Debts', 'اعرفوا إمتى بتخلصوا من الديون.', 'حرّكوا الدفعة الزيادة وشوفوا الموعد بيقرب.'),
         ('Coach', 'علامة بتكبر معكم.', 'صحتكم المالية من 100، عاداتكم، و«بقدر أشتريه؟».')],
  whyN='10', whyNb='ثواني باليوم.', whyNs='وهاي كل العادة.',
  why=[('بدون جداول.', 'RAFIQ بيحسبها، وإنتو بتاخدوا رقم واحد واضح.'),
       ('بدون حكم عليكم.', 'بيحكيلكم وين واقفين، والخطوة الجاية. وبس.'),
       ('ما حدا بيشوفه.', 'بدون حساب ولا سحابة. أرقامكم بتضل على تلفونكم.')],
  startH='جهّزوه بدقيقتين.',
  steps=[('افتحوا', 'امسحوا الكود اللي على الغلاف، أو افتحوا الرابط على Safari.'),
         ('نزّلوه', 'اضغطوا مشاركة، بعدين «إضافة إلى الشاشة الرئيسية». بيشتغل زي التطبيق، حتى بدون إنترنت.'),
         ('دخّلوا الأساسيات', 'المصاري اللي معكم هلأ، الراتب ويوم نزوله، وأي ديون.'),
         ('اقرأوا رقمكم', 'المبلغ الآمن لليوم جاهز. شوفوه كل صبح.')],
  useH='كيف تستعملوه.', useS='روتين، مش شغلة زيادة.',
  rhythm=[('الصبح', 'اقرأوا رقمكم.', 'افتحوا RAFIQ. المبلغ الآمن لليوم فوق.'),
          ('لما تدفعوا', 'سجّلوها بـ 10 ثواني.', 'اضغطوا +، اكتبوا المبلغ، اختاروا النوع. أو خلّوا Wallet يعملها (عالجنب).'),
          ('بالليل', 'ما صرفتوا شي؟ اضغطوا «Nothing».', 'بيحافظ على السلسلة وعلى دقّة الأرقام.'),
          ('يوم الراتب', 'اضغطوا «Got it».', 'الراتب بيدخل والشهر الجديد بيتخطط لحاله.'),
          ('كل أسبوع', 'اعملوا نسخة احتياطية.', 'My data ← Backup. احفظوا الملف على iCloud Drive.')],
  scK='Apple Wallet × RAFIQ', scH='ادفعوا بـ Apple Pay، وهي بتنكتب لحالها.',
  scL='تجهيز 3 دقايق بتطبيق Shortcuts (iOS 17 أو أحدث). كل دفعة Apple Pay بتنحفظ بنوت، وبتلصقوها بـ RAFIQ وقت ما بدكم.',
  sc=['بتطبيق <b>Notes</b>، اعملوا نوت اسمها <code>RAFIQ inbox</code>.',
      'بـ <b>Shortcuts</b>، افتحوا <b>Automation</b> ← <b>+</b> ← <b>Transaction</b>. اختاروا بطاقاتكم و<b>Run Immediately</b>، بعدين <b>Next</b>.',
      'اضغطوا <b>New Blank Automation</b>. ضيفوا <b>Text</b> وحطوا فيه: <b>Current Date</b> · <b>Merchant</b> · <b>Amount</b>. اضغطوا على Current Date وخلّوا الصيغة Custom <code>yyyy-MM-dd</code>.',
      'ضيفوا <b>Append to Note</b> واختاروا <code>RAFIQ inbox</code>. اضغطوا Done.',
      'وقت ما بدكم: افتحوا النوت، Select All، Copy. بـ RAFIQ اضغطوا <b>+</b> ← <b>Apple Pay import</b> ← <b>Paste</b> ← <b>Read payments</b> ← <b>Save</b>.'],
  scN='الدفعات المحفوظة قبل بتنتجاهل، فما في داعي تمسحوا النوت.',
  privN='0', privH='أرقامكم ما بتطلع من تلفونكم.',
  privP='بدون حساب، بدون سيرفر، بدون تتبّع. وفي قفل داخلي بيمنع RAFIQ يتواصل مع أي سيرفر. النوت والنسخة الاحتياطية بيضلوا معكم.',
  oosTag='Engineering digital clarity.',
  oosP='RAFIQ من OOS — Order of Systems. بنخلّي الشركات تشتغل على أنظمة، مش على شخص واحد: المخاطر، العمليات والحوكمة، التحوّل الرقمي والتغيير، وتجهيز سير العمل والأنظمة.',
  cta='احجزوا مكالمة 15 دقيقة', ctaS='OOS · Order of Systems',
  legal='RAFIQ بيساعدكم تخططوا، ومش نصيحة مالية. الأرقام بالصور مثال. Apple Pay وWallet وShortcuts علامات تجارية لـ Apple.',
  alt='شاشة Today في RAFIQ'),
}

def page(c):
    ar = c['lang'] == 'ar'
    dot = lambda s: s[:-1] + '<span class="g">.</span>' if s.endswith('.') else s
    other = 'ar.html' if not ar else './'
    nav = c['nav']
    navh = (f'<a class="{"" if ar else "on"}" href="./">{nav[0]}</a><a class="{"on" if ar else ""}" href="ar.html">{nav[1]}</a>'
            f'<a href="{c["pdf"]}" download>{nav[2]}</a><a href="../next/">{nav[3]}</a>')
    foot = lambda n, logo='logo-black.png': f'<div class="foot"><img src="img/{logo}" alt="OOS"><span>{c["f1"]}&nbsp;&nbsp;<span class="ltr">0{n} / 03</span></span></div>'
    defs = ''.join(f'<li><span class="n">{i+1}</span><span>{d}</span></li>' for i, d in enumerate(c['defs']))
    proofs = ''.join(f'<div><span class="U">{a}</span><span>{b}</span></div>' for a, b in c['proofs'])
    st = c['st']
    chips = ''.join(f'<span class="chip"><i></i>{x}</span>' for x in c['chips'])
    shots = ['today', 'ahead', 'debts', 'coach']
    feats = ''.join(f'<div class="feat brut"><div class="shot"><img src="img/{s}.jpg" alt=""></div><div class="tx"><div class="tag ltr">{t}</div><div class="H">{dot(h)}</div><p>{p}</p></div></div>'
                    for s, (t, h, p) in zip(shots, c['feats']))
    why = ''.join(f'<li><span class="H">{h}</span><span>{p}</span></li>' for h, p in c['why'])
    steps = ''.join(f'<div class="step brut"><div class="n">{i+1}</div><div class="H">{h}</div><p>{p}</p></div>' for i, (h, p) in enumerate(c['steps']))
    rhythm = ''.join(f'<li><span class="when">{w}</span><div><div class="H">{h}</div><p>{p}</p></div></li>' for w, h, p in c['rhythm'])
    sc = ''.join(f'<li><span>{x}</span></li>' for x in c['sc'])
    fonts = 'family=Unbounded:wght@700&family=Readex+Pro:wght@400;600' + ('&family=Alexandria:wght@800' if ar else '')
    return f'''<!DOCTYPE html>
<html lang="{c['lang']}" dir="{c['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{c['title']}</title>
<meta name="description" content="{c['title']}">
<meta property="og:title" content="{c['title']}">
<meta property="og:image" content="img/today.jpg">
<link rel="icon" type="image/png" href="img/mark.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{fonts}&display=swap" rel="stylesheet">
<link rel="stylesheet" href="guide.css">
</head>
<body>
<nav class="bar">{navh}</nav>
<div class="pages">

<!-- 01 · marketing cover -->
<section class="page p1">
  <div class="abs top"><div class="rq"><img src="img/mark.png" alt=""><span class="ltr">rafiq<span class="g">.</span></span></div><div class="by">{c['by']} <img src="img/logo-white.png" alt="OOS"></div></div>
  <div class="abs dict">
    <div class="word">rafiq<span class="g">.</span></div>
    <div class="pr"><span class="ltr">{c['pron'][0]}</span><span>·</span><span>{c['pron'][1]}</span><span>·</span><span>{c['pron'][2]}</span></div>
    <ol>{defs}</ol>
  </div>
  <div class="abs hook"><div class="H">{c['hook']}</div><p>{c['hookp']}</p></div>
  <div class="abs proofs">{proofs}</div>
  <div class="abs phone"><img src="img/today.jpg" alt="{c['alt']}"></div>
  <div class="sticker s1"><span class="U">{st[0][0]}</span>{st[0][1]}</div>
  <div class="sticker w s2"><span class="U">{st[1][0]}</span>{st[1][1]}</div>
  <div class="sticker o s3"><span class="U">{st[2][0]}</span>{st[2][1]}</div>
  <div class="abs band">
    <div><div class="H">{dot(c['bandH'])}</div><div class="chips">{chips}</div><p class="how">{c['how']}</p></div>
    <div class="qr"><img src="img/qr.svg" alt="QR"></div>
  </div>
  {foot(1)}
</section>

<!-- 02 · what you get + start -->
<section class="page p2">
  <div class="abs sec" style="top:13mm"><div class="H h2">{dot(c['getH'])}</div><p class="sub">{c['getS']}</p></div>
  <div class="abs feats">{feats}</div>
  <div class="abs why"><div class="big"><span class="U">{c['whyN']}</span><span><b>{c['whyNb']}</b>{c['whyNs']}</span></div><ul>{why}</ul></div>
  <div class="abs sec start"><div class="H h2">{dot(c['startH'])}</div></div>
  <div class="abs steps">{steps}</div>
  {foot(2)}
</section>

<!-- 03 · how to use + Wallet shortcut + OOS -->
<section class="page p3">
  <div class="abs sec" style="top:13mm"><div class="H h2">{dot(c['useH'])}</div><p class="sub">{c['useS']}</p></div>
  <div class="abs rhythm"><ul>{rhythm}</ul></div>
  <div class="abs sc"><div class="kick ltr">{c['scK']}</div><div class="H">{dot(c['scH'])}</div><p class="lead">{c['scL']}</p><ol>{sc}</ol><p class="note">{c['scN']}</p></div>
  <div class="abs priv brut"><span class="U">{c['privN']}</span><div><div class="H">{dot(c['privH'])}</div><p>{c['privP']}</p></div></div>
  <div class="abs oos"><div><img src="img/logo-black.png" alt="OOS"><div class="tag ltr">Engineering digital clarity<span class="g">.</span></div><p>{c['oosP']}</p></div><div class="cta brut">{c['cta']}<span class="ltr">{c['ctaS']}</span></div></div>
  <p class="abs legal">{c['legal']}</p>
  {foot(3)}
</section>

</div>
<script>
function fit(){{const w=Math.min(1,(document.documentElement.clientWidth-16)/794);document.querySelectorAll('.page').forEach(p=>p.style.zoom=w<1?w:'')}}
addEventListener('resize',fit);fit();
</script>
</body>
</html>
'''

for c in C.values():
    open(os.path.join(HERE, c['file']), 'w', encoding='utf-8').write(page(c))
print('built', ', '.join(c['file'] for c in C.values()))
