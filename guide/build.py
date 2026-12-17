"""Builds the RAFIQ guide: guide/index.html (EN) and guide/ar.html (AR),
plus print pages guide/print-en.html and guide/print-ar.html (A4, for the PDFs).
v4 magazine layout. Five chapters, in this order: what it is, why it helps, set it up, use it, what it tracks.
Edit the copy below, then run:  python3 guide/build.py   and   node guide/pdf.js
The setup videos live in guide/video/ and are made by guide/video.py."""
import os, hashlib, pathlib
HERE = os.path.dirname(os.path.abspath(__file__))
APP = '../next/'
CSSV = hashlib.md5(pathlib.Path(__file__).with_name('guide.css').read_bytes()).hexdigest()[:8]
SITE = 'https://oshakkman.github.io/Rafiq-by-OOS/'

L = lambda s: f'<span class="lat">{s}</span>'   # app words stay in English, isolated inside Arabic

C = {
'en': dict(
  lang='en', dir='ltr', file='full.html', other='full-ar.html', home='./', priv='../privacy/', pdf='RAFIQ-guide-EN.pdf',
  title='RAFIQ guide · Know what you can spend today',
  desc='What RAFIQ is, why it helps, how to set it up, how to use it, and exactly what it tracks. Free, private, no sign-up.',
  switch='عربي', open='Open the app', dl='Download the PDF',
  chap=['What it is', 'Why it helps', 'Set it up', 'Use it', 'What it tracks'],
  # 01
  h1='know what you can spend today.',
  sub='RAFIQ is a free money coach on your iPhone. You tell it your cash, salary, payday, bills and debts. Every morning it gives you one number: how much you can safely spend today and still make it to payday.',
  cta='Open RAFIQ', watch='Watch the 30-second setup',
  chips=['Free', 'Private', 'No sign-up', 'Works offline'],
  st=('10.0 JOD', 'safe to spend today'),
  howH='How it works, in three lines.',
  how=[('You enter', 'what you have and what you owe.'),
       ('RAFIQ sets aside', 'every bill and debt payment due before payday.'),
       ('You get', 'what is left, split across the days until payday.')],
  # 02
  vH='why it helps.', vS='Six everyday money problems, and what RAFIQ does about each.',
  vals=[('Salary gone by the 20th?', 'Your daily number spreads your money evenly until payday.'),
        ('Bills catch you off guard?', 'Bills and debt payments are set aside before you see your number.'),
        ('Not sure you will make it?', 'Ahead shows your cash for the next 45 days, payday included.'),
        ('Debt feels endless?', 'See your debt-free date. Slide to see what paying extra changes.'),
        ('Big yearly bill coming?', 'RAFIQ splits it across your salaries so the money is ready on time.'),
        ('Worried about privacy?', 'No account and no server. Your numbers never leave your phone.')],
  xH='A quick example.',
  xr=[('Cash now', '420.00'), ('Bills and debt payments before payday', '− 190.00'), ('Regular costs until payday', '− 20.00'), ('Free until payday', '= 210.00'), ('Days until payday', '÷ 12')],
  xo=('Safe to spend today', '17.5 JOD'), xn='Spend 12 today and “left today” shows 5.5. Spend less, and tomorrow’s number goes up.',
  facts=[('1', 'number to check each morning'), ('10s', 'to log a payment'), ('0', 'servers that see your numbers')],
  # 03
  sH='set it up in 2 minutes.', sS='Watch it once, then do it on your iPhone.',
  steps=[('safari', 'Open the link in Safari', 'Or scan the code with your camera.'),
         ('share', 'Tap Share, then Add to Home Screen', 'RAFIQ now opens like an app, even offline.'),
         ('list', 'Tap “Set up in 2 minutes”', 'Answer a few questions. The list below is all you need.'),
         ('spark', 'Tap “Show my number”', 'Your safe amount for today is ready.')],
  readyH='Have these ready.',
  ready=[('Cash now', 'What is in your bank and wallet today.'),
         ('Salary and payday', 'Your monthly salary and the day it arrives.'),
         ('Bills', 'Amount, due day, and how often (monthly, yearly or once).'),
         ('Debts', 'What you owe, your monthly payment, and the interest rate if you know it.'),
         ('Regular costs', 'Optional. Costs with no fixed date, like fuel or subscriptions.')],
  # 04
  uH='how to use it.', uS='Ten seconds a day. Four screens. Three extras.',
  rhythmH='Your daily rhythm.',
  rhythm=[('Morning', 'Open RAFIQ. Read your number.'), ('When you pay', 'Tap + and log it. Ten seconds.'),
          ('Spent nothing?', 'Tap “Nothing”. It keeps the numbers right.'), ('Payday', 'Tap “Got it” when your salary lands.')],
  scrH='Four screens. Four answers.',
  screens=[('today', 'Today', 'How much can I spend today?', 'Your safe number, what is left today, and the + button.'),
           ('ahead', 'Ahead', 'Will I make it to payday?', 'Your cash for 45 days. Switch between plan and your real pace.'),
           ('debts', 'Debts', 'When will I be debt-free?', 'Every debt, your debt-free date, and the extra-payment slider.'),
           ('coach', 'Coach', 'How am I doing?', 'Money health, heads-ups, “can I afford it?” and your promises.')],
  exH='Three extras worth two minutes.',
  ex=[('Apple Pay payments, noted for you.',
       ['In <b>Notes</b>, make a note called <code>RAFIQ inbox</code>.',
        'In <b>Shortcuts</b>: <b>Automation</b> → <b>+</b> → <b>Transaction</b>. Pick your cards, choose <b>Run Immediately</b>.',
        'Tap <b>New Blank Automation</b>. Add <b>Text</b> with <b>Current Date</b> · <b>Merchant</b> · <b>Amount</b> (date format <code>yyyy-MM-dd</code>).',
        'Add <b>Append to Note</b> → <code>RAFIQ inbox</code>. Done.',
        'Any time: copy the note. In RAFIQ tap <b>+</b> → <b>Apple Pay import</b> → <b>Paste</b> → <b>Save</b>.'],
       'iOS 17 or later. Payments you already saved are skipped.'),
      ('Reminders on your iPhone.',
       ['Go to <b>My data</b> → <b>Reminders and iPhone alerts</b>.',
        'Pick what to be reminded of: logging, cash checks, bills, payday, backup.',
        'Tap <b>Make my iPhone alerts</b>, open the file, then tap <b>Add All</b>.'],
       'The alerts live in your Calendar. RAFIQ itself sends nothing.'),
      ('A weekly backup.',
       ['Go to <b>My data</b> → <b>Save backup</b>. Save the file to Files or iCloud Drive.',
        'New phone? Add RAFIQ to the Home Screen, then <b>Restore a backup file</b>.'],
       'Your data lives only on this phone, so the backup is your safety net.')],
  # 05
  tH='what it tracks, and how.', tS='Everything below is worked out on your phone, from what you enter. Nothing is sent anywhere.',
  fxH='The main number.',
  fx=('safe to spend today', '=', '( cash now', '− bills and debt payments due before payday', '− regular costs until payday', '− money set aside for big bills )', '÷ days until payday'),
  fxN='Rounded down to 0.1 JOD. What you log today does not shrink today’s number; it lowers “left today” instead.',
  colh=('Data point', 'What it tells you', 'How it is worked out'),
  dts=[('Safe to spend today', 'Your daily amount.', 'The formula above.'),
       ('Left today', 'What is still yours today.', 'Safe today − what you logged today.'),
       ('Free until payday', 'Money not yet promised to anything.', 'Cash now − everything due before payday.'),
       ('Days to payday', 'How long your money must last.', 'Counted from your payday date.'),
       ('Status', 'On track, Tight or Short.', 'Short: not enough for your daily minimum. Tight: your real pace or today’s spending is above plan. On track: neither.'),
       ('Your pace', 'What you really spend per day.', 'Average daily spending over the last 14 days (after 3 days).'),
       ('Spent 7 days', 'Last week’s spending.', 'Total of the last 7 days.'),
       ('Run-out date', 'When cash would reach zero.', 'Free money ÷ your pace.'),
       ('45-day forecast', 'Your cash on every day ahead.', 'Salary in on payday; bills, debts and daily spending out on their days.'),
       ('Debt-free date', 'When every debt reaches zero.', 'Month by month: interest added, payment taken, extra goes to the highest-rate debt first.'),
       ('Interest left', 'What your debts still cost you.', 'Total interest in that same simulation.'),
       ('Big-bill jars', 'Saving for a large bill ahead.', 'Bill ÷ number of salaries before it is due.'),
       ('Regular costs', 'Costs without a fixed date.', 'Monthly × 12 ÷ 365 per day (yearly ÷ 365).'),
       ('Daily limits', 'Your floor and your ceiling.', 'A minimum per day, and an optional cap. Money above the cap shows as spare.'),
       ('Streak', 'Your logging habit.', 'Days in a row you logged spending or tapped “Nothing”.')],
  stH='Where your data lives.',
  st_=['Stored only in this iPhone’s browser storage, for RAFIQ alone.',
       'A security rule in the app blocks it from sending data anywhere.',
       'If you remove RAFIQ from the Home Screen, its data goes too. Keep a backup.'],
  pH='your numbers stay on your phone.', pS='No account. No server. No tracking.', pL='Privacy policy',
  fH='ready?', fS='Free. Takes two minutes.',
  by='brought to you by', legal='RAFIQ helps you plan. It is not financial advice. Screens show sample numbers.',
  pdf_scan='Scan to open RAFIQ', pdf_page='RAFIQ guide'),

'ar': dict(
  lang='ar', dir='rtl', file='full-ar.html', other='full.html', home='ar.html', priv='../privacy/ar.html', pdf='RAFIQ-guide-AR.pdf',
  title='دليل RAFIQ · اعرفوا قديش بتقدروا تصرفوا اليوم',
  desc='شو هو RAFIQ، ليش بيفرق، كيف تجهزوه، كيف تستعملوه، وشو بالزبط بيحسب. مجاني، خاص، بدون تسجيل.',
  switch='English', open='افتحوا التطبيق', dl='نزّلوا الـ PDF',
  chap=['شو هو', 'ليش بيفرق', 'التجهيز', 'الاستعمال', 'شو بيحسب'],
  h1='اعرفوا قديش بتقدروا تصرفوا اليوم.',
  sub='RAFIQ مدرّب مصاري مجاني على الآيفون. بتحكوله قديش معكم، الراتب، يوم الراتب، الفواتير والديون. وكل صبح بيعطيكم رقم واحد: قديش بتقدروا تصرفوا اليوم وتضلّوا واصلين للراتب.',
  cta='افتحوا RAFIQ', watch='شوفوا التجهيز بـ 30 ثانية',
  chips=['مجاني', 'خاص', 'بدون تسجيل', 'بيشتغل بدون إنترنت'],
  st=('10.0 JOD', 'آمن تصرفوه اليوم'),
  howH='كيف بيشتغل، بثلاث سطور.',
  how=[('انتو بتدخّلوا', 'شو معكم وشو عليكم.'),
       ('RAFIQ بيحجز', 'كل فاتورة وقسط مستحق قبل الراتب.'),
       ('وبتاخدوا', 'اللي ضايل، مقسوم على الأيام لحد الراتب.')],
  vH='ليش بيفرق.', vS='ست مشاكل مصاري بنعيشها كل يوم، وشو بيعمل RAFIQ بكل وحدة.',
  vals=[('الراتب بيخلص قبل 20 بالشهر؟', 'رقمكم اليومي بيوزّع المصاري بالتساوي لحد الراتب.'),
        ('الفواتير بتفاجئكم؟', 'الفواتير والأقساط بتنحجز قبل ما تشوفوا رقمكم.'),
        ('مش متأكدين رح توصلوا للراتب؟', f'{L("Ahead")} بيورجيكم مصاريكم لـ 45 يوم لقدّام، مع يوم الراتب.'),
        ('الدين حاسّينه ما بيخلص؟', 'شوفوا تاريخ خلاص الدين، وحرّكوا المؤشر لتشوفوا شو بيغيّر الدفع الزيادة.'),
        ('في فاتورة سنوية كبيرة جاية؟', 'RAFIQ بيقسمها على رواتبكم، عشان تكون المصاري جاهزة بوقتها.'),
        ('قلقانين على الخصوصية؟', 'بدون حساب وبدون سيرفر. أرقامكم ما بتطلع من تلفونكم.')],
  xH='مثال سريع.',
  xr=[('المصاري اللي معكم', '420.00'), ('فواتير وأقساط قبل الراتب', '− 190.00'), ('مصاريف ثابتة لحد الراتب', '− 20.00'), ('الحر لحد الراتب', '= 210.00'), ('أيام لحد الراتب', '÷ 12')],
  xo=('الآمن تصرفوه اليوم', '17.5 JOD'), xn='اصرفوا 12 اليوم، وبيصير الضايل لليوم 5.5. اصرفوا أقل، ورقم بكرا بيطلع.',
  facts=[('1', 'رقم تشوفوه كل صبح'), ('10s', 'لتسجيل أي دفعة'), ('0', 'سيرفرات بتشوف أرقامكم')],
  sH='جهّزوه بدقيقتين.', sS='شوفوه مرة، وبعدين اعملوها على الآيفون.',
  steps=[('safari', 'افتحوا الرابط على Safari', 'أو امسحوا الكود بكاميرا التلفون.'),
         ('share', 'اضغطوا مشاركة، وبعدين Add to Home Screen', 'هيك بيفتح زي التطبيق، حتى بدون إنترنت.'),
         ('list', f'اضغطوا {L("Set up in 2 minutes")}', 'جاوبوا على كم سؤال. القائمة تحت هي كل اللي بدكم إياه.'),
         ('spark', f'اضغطوا {L("Show my number")}', 'المبلغ الآمن لليوم جاهز.')],
  readyH='جهّزوا هدول.',
  ready=[('المصاري اللي معكم', 'اللي بالبنك وبالجزدان اليوم.'),
         ('الراتب ويوم الراتب', 'الراتب الشهري واليوم اللي بينزل فيه.'),
         ('الفواتير', 'المبلغ، يوم الاستحقاق، وكل قديش (شهري، سنوي أو مرة وحدة).'),
         ('الديون', 'قديش عليكم، القسط الشهري، ونسبة الفايدة إذا بتعرفوها.'),
         ('مصاريف ثابتة', 'اختياري. مصاريف ما إلها تاريخ محدد، زي البنزين أو الاشتراكات.')],
  uH='كيف تستعملوه.', uS='عشر ثواني باليوم. أربع شاشات. وثلاث إضافات.',
  rhythmH='روتينكم اليومي.',
  rhythm=[('الصبح', 'افتحوا RAFIQ واقرأوا رقمكم.'), ('لما تدفعوا', 'اضغطوا + وسجّلوها. عشر ثواني.'),
          ('ما صرفتوا اشي؟', f'اضغطوا {L("Nothing")}. هيك الأرقام بتضل مزبوطة.'), ('يوم الراتب', f'اضغطوا {L("Got it")} لما ينزل الراتب.')],
  scrH='أربع شاشات. أربع أجوبة.',
  screens=[('today', 'Today', 'قديش أصرف اليوم؟', 'رقمكم الآمن، اللي ضايل لليوم، وزر +.'),
           ('ahead', 'Ahead', 'رح أوصل للراتب؟', 'مصاريكم لـ 45 يوم. بدّلوا بين الخطة ومصروفكم الحقيقي.'),
           ('debts', 'Debts', 'إمتى أخلص ديوني؟', 'كل ديونكم، تاريخ الخلاص، ومؤشر الدفع الزيادة.'),
           ('coach', 'Coach', 'كيف وضعي؟', f'صحة مصاريكم، تنبيهات، {L("can I afford it?")} ووعودكم.')],
  exH='ثلاث إضافات بتستاهل دقيقتين.',
  ex=[('دفعات Apple Pay بتنكتب لحالها.',
       ['بتطبيق <b>Notes</b>، اعملوا نوت اسمها <code>RAFIQ inbox</code>.',
        'بـ <b>Shortcuts</b>: <b>Automation</b> ← <b>+</b> ← <b>Transaction</b>. اختاروا بطاقاتكم و<b>Run Immediately</b>.',
        'اضغطوا <b>New Blank Automation</b>. ضيفوا <b>Text</b> فيه <b>Current Date</b> · <b>Merchant</b> · <b>Amount</b> (صيغة التاريخ <code>yyyy-MM-dd</code>).',
        'ضيفوا <b>Append to Note</b> ← <code>RAFIQ inbox</code>. خلصنا.',
        'وقت ما بدكم: انسخوا النوت. بـ RAFIQ اضغطوا <b>+</b> ← <b>Apple Pay import</b> ← <b>Paste</b> ← <b>Save</b>.'],
       'iOS 17 أو أحدث. الدفعات المحفوظة قبل بتنتجاهل.'),
      ('تذكيرات على الآيفون.',
       ['روحوا على <b>My data</b> ← <b>Reminders and iPhone alerts</b>.',
        'اختاروا شو بدكم يذكّركم: التسجيل، فحص المصاري، الفواتير، الراتب، النسخة الاحتياطية.',
        'اضغطوا <b>Make my iPhone alerts</b>، افتحوا الملف، وبعدين <b>Add All</b>.'],
       'التذكيرات بتنحفظ بالتقويم. RAFIQ نفسه ما بيبعت اشي.'),
      ('نسخة احتياطية كل أسبوع.',
       ['روحوا على <b>My data</b> ← <b>Save backup</b>. احفظوا الملف على Files أو iCloud Drive.',
        'تلفون جديد؟ ضيفوا RAFIQ للشاشة الرئيسية، وبعدين <b>Restore a backup file</b>.'],
       'بياناتكم موجودة بس على هالتلفون، فالنسخة الاحتياطية هي أمانكم.')],
  tH='شو بيحسب، وكيف.', tS='كل اشي تحت بينحسب على تلفونكم، من اللي بتدخّلوه. ولا اشي بيطلع لبرّا.',
  fxH='الرقم الأساسي.',
  fx=('الآمن تصرفوه اليوم', '=', '( المصاري اللي معكم', '− الفواتير والأقساط المستحقة قبل الراتب', '− المصاريف الثابتة لحد الراتب', '− المحجوز للفواتير الكبيرة )', '÷ الأيام لحد الراتب'),
  fxN=f'بيتقرّب لتحت لأقرب 0.1 دينار. اللي بتسجلوه اليوم ما بيصغّر رقم اليوم، بينزّل {L("left today")} بداله.',
  colh=('المعلومة', 'شو بتحكيلكم', 'كيف بتنحسب'),
  dts=[('الآمن تصرفوه اليوم', 'مبلغكم اليومي.', 'المعادلة فوق.'),
       ('الضايل لليوم', 'اللي لسا إلكم اليوم.', 'الآمن لليوم − اللي سجلتوه اليوم.'),
       ('الحر لحد الراتب', 'مصاري مش محجوزة لاشي.', 'اللي معكم − كل المستحق قبل الراتب.'),
       ('أيام لحد الراتب', 'قديش لازم تكفّي المصاري.', 'محسوبة من يوم الراتب.'),
       ('الوضع', f'{L("On track")} أو {L("Tight")} أو {L("Short")}.', 'Short: ما بيكفّي للحد الأدنى اليومي. Tight: مصروفكم الحقيقي أو مصروف اليوم أعلى من الخطة. On track: ولا وحدة منهم.'),
       ('معدّل صرفكم', 'قديش بتصرفوا فعلاً باليوم.', 'معدّل الصرف اليومي لآخر 14 يوم (بعد 3 أيام).'),
       ('صرف 7 أيام', 'مصروف الأسبوع الماضي.', 'مجموع آخر 7 أيام.'),
       ('تاريخ الخلوص', 'إمتى المصاري بتوصل صفر.', 'المصاري الحرة ÷ معدّل صرفكم.'),
       ('توقّع 45 يوم', 'مصاريكم بكل يوم جاي.', 'الراتب بيدخل يوم الراتب؛ الفواتير والديون والصرف اليومي بيطلعوا بأيامهم.'),
       ('تاريخ خلاص الدين', 'إمتى كل الديون بتصير صفر.', 'شهر بشهر: بتنضاف الفايدة، بينخصم القسط، والزيادة بتروح لأعلى فايدة أول.'),
       ('الفايدة الضايلة', 'قديش لسا بتكلّفكم ديونكم.', 'مجموع الفايدة بنفس الحسبة.'),
       ('حصّالات الفواتير الكبيرة', 'توفير لفاتورة كبيرة جاية.', 'الفاتورة ÷ عدد الرواتب قبل موعدها.'),
       ('مصاريف ثابتة', 'مصاريف ما إلها تاريخ.', 'الشهري × 12 ÷ 365 باليوم (السنوي ÷ 365).'),
       ('حدود يومية', 'الحد الأدنى والسقف.', 'حد أدنى باليوم، وسقف اختياري. اللي فوق السقف بيظهر كفايض.'),
       ('السلسلة', 'عادة التسجيل.', f'أيام ورا بعض سجلتوا فيها صرف أو ضغطتوا {L("Nothing")}.')],
  stH='وين بياناتكم.',
  st_=['محفوظة بس بذاكرة المتصفح على هالآيفون، لـ RAFIQ لحاله.',
       'في قاعدة أمان بالتطبيق بتمنعه يبعت بيانات لأي مكان.',
       'إذا شلتوا RAFIQ من الشاشة الرئيسية، بياناته بتروح معه. خلّوا عندكم نسخة احتياطية.'],
  pH='أرقامكم ما بتطلع من تلفونكم.', pS='بدون حساب. بدون سيرفر. بدون تتبّع.', pL='سياسة الخصوصية',
  fH='جاهزين؟', fS='مجاني، وبياخد دقيقتين.',
  by='من', legal='RAFIQ بيساعدكم تخططوا، ومش نصيحة مالية. الأرقام بالصور مثال.',
  pdf_scan='امسحوا الكود وافتحوا RAFIQ', pdf_page='دليل RAFIQ'),
}


# ---------- v4 "magazine" extras: layout labels only; the approved copy above is unchanged ----------
X = {
 'en': dict(issue='The RAFIQ guide', no='No. 01', inside='Inside', brief='In brief',
            toc=['A daily number for your money', 'Six problems it solves', 'Two minutes, four taps', 'Ten seconds a day', 'Every number, explained'],
            groups=['Today', 'Your pace', 'What’s ahead', 'Debts', 'Planning'], split='Where 420 JOD goes', perday='per day, for 12 days',
            q='Q', fold='The RAFIQ guide'),
 'ar': dict(issue='دليل RAFIQ', no='العدد 01', inside='بهالعدد', brief='باختصار',
            toc=['رقم يومي لمصاريكم', 'ست مشاكل بيحلّها', 'دقيقتين، أربع ضغطات', 'عشر ثواني باليوم', 'كل رقم، مشروح'],
            groups=['اليوم', 'معدّل صرفكم', 'اللي جاي', 'الديون', 'التخطيط'], split='وين بتروح الـ 420 دينار', perday='باليوم، لمدة 12 يوم',
            q='س', fold='دليل RAFIQ'),
}
for k in C: C[k].update(X[k])
GROUPS = [(0, 5), (5, 8), (8, 9), (9, 11), (11, 15)]

ICON = {
 'safari': '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9.5"/><path d="M15.5 8.5l-2.2 4.8-4.8 2.2 2.2-4.8z"/></svg>',
 'share': '<svg viewBox="0 0 24 24"><path d="M8.5 9.5H6.5v11h11v-11h-2"/><path d="M12 3v11M8.5 6.5L12 3l3.5 3.5"/></svg>',
 'list': '<svg viewBox="0 0 24 24"><path d="M9 6.5h11M9 12h11M9 17.5h11"/><circle cx="4.5" cy="6.5" r="1"/><circle cx="4.5" cy="12" r="1"/><circle cx="4.5" cy="17.5" r="1"/></svg>',
 'spark': '<svg viewBox="0 0 24 24"><path d="M12 3v4M12 17v4M3 12h4M17 12h4M5.6 5.6l2.8 2.8M15.6 15.6l2.8 2.8M18.4 5.6l-2.8 2.8M8.4 15.6l-2.8 2.8"/></svg>',
 'play': '<svg viewBox="0 0 24 24"><path d="M8 5.5v13l10.5-6.5z" fill="currentColor" stroke="none"/></svg>',
 'arrow': '<svg viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 'lock': '<svg viewBox="0 0 24 24"><rect x="5" y="10.5" width="14" height="10" rx="2.5"/><path d="M8.5 10.5V7.5a3.5 3.5 0 017 0v3"/></svg>',
 'down': '<svg viewBox="0 0 24 24"><path d="M12 4v12M6 11l6 6 6-6M5 20h14"/></svg>',
 'sun': '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/><path d="M12 2.5v2.5M12 19v2.5M2.5 12H5M19 12h2.5M5.3 5.3l1.8 1.8M16.9 16.9l1.8 1.8M18.7 5.3l-1.8 1.8M7.1 16.9l-1.8 1.8"/></svg>',
 'plus': '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9.5"/><path d="M12 8v8M8 12h8"/></svg>',
 'check': '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9.5"/><path d="M8 12.5l2.7 2.7L16 9.8"/></svg>',
 'wallet': '<svg viewBox="0 0 24 24"><rect x="3" y="6" width="18" height="13" rx="3"/><path d="M3 10h18M16 14.5h2"/></svg>',
 'phone': '<svg viewBox="0 0 24 24"><rect x="6.5" y="2.5" width="11" height="19" rx="2.5"/><path d="M10.5 18.5h3"/></svg>',
 'shield': '<svg viewBox="0 0 24 24"><path d="M12 3l7.5 3v5.5c0 4.5-3.2 8-7.5 9.5-4.3-1.5-7.5-5-7.5-9.5V6z"/></svg>',
 'save': '<svg viewBox="0 0 24 24"><path d="M12 3v11M7.5 9.5L12 14l4.5-4.5M4 16.5v2a2 2 0 002 2h12a2 2 0 002-2v-2"/></svg>',
}
RH_IC = ['sun', 'plus', 'check', 'wallet']
ST_IC = ['phone', 'shield', 'save']

def dot(s):
    """Headlines end in a gold full stop."""
    if s.endswith('.'): return s[:-1] + '<i>.</i>'
    if s.endswith('؟'): return s[:-1] + '<i>؟</i>'
    return s

FONTS = ('https://fonts.googleapis.com/css2?family=Unbounded:wght@300;600;700&family=Readex+Pro:wght@300;400;500;600'
         '&family=Alexandria:wght@700;800&display=swap')
IDS = ['what', 'why', 'setup', 'use', 'tracks']

def by(c):
    return (f'<p class="by"><span class="bt">{c["by"]}</span><img src="img/logo-black.png" alt="OOS">'
            f'<span class="sep" aria-hidden="true"></span><span class="eg" dir="ltr" lang="en">engineering change<b>.</b></span></p>')

def opener(c, k, h, deck):
    """Magazine chapter opener: running head, big numeral, title, deck."""
    return (f'<header class="op"><div class="rh"><span><b class="u">0{k+1}</b> {c["chap"][k]}</span><span>{c["fold"]}</span></div>'
            f'<div class="opg"><span class="bign u" aria-hidden="true">0{k+1}</span><div><h2>{dot(h)}</h2><p class="deck">{deck}</p></div></div></header>')

def split(c):
    """The worked example as a picture: 420 split into bills, regular costs and free money, then 12 daily tiles."""
    xr = c['xr']
    seg = [('b', xr[1][0], '190', 45.24), ('r', xr[2][0], '20', 4.76), ('f', xr[3][0], '210', 50)]
    bar = ''.join(f'<span class="s {k}" style="flex:{w}"><b class="u">{v}</b></span>' for k, _, v, w in seg)
    key = ''.join(f'<li><i class="{k}"></i>{t}<b class="u">{v}</b></li>' for k, t, v, _ in seg)
    tiles = ''.join('<span class="t"></span>' for _ in range(12))
    return (f'<figure class="xv"><figcaption><span class="kk">{c["xH"]}</span><b>{c["split"]}</b></figcaption>'
            f'<div class="bar">{bar}</div><ul class="key">{key}</ul>'
            f'<div class="days"><div class="tiles">{tiles}</div><p><span class="u res">{c["xo"][1]}</span><span>{c["xo"][0]} · {c["perday"]}</span></p></div>'
            f'<p class="note">{c["xn"]}</p></figure>')

def blocks(c):
    """The formula as coloured blocks."""
    a = c['fx']
    clean = lambda s: s.replace('( ', '').replace(' )', '').replace('− ', '')
    parts = [('cash', clean(a[2]), ''), ('bills', clean(a[3]), '−'), ('reg', clean(a[4]), '−'), ('jar', clean(a[5]), '−'), ('days', a[6].replace('÷ ', ''), '÷')]
    out = ''.join(f'{f"<span class=op>{o}</span>" if o else ""}<span class="bk {k}">{t}</span>' for k, t, o in parts)
    return f'<div class="fxb">{out}<span class="op">=</span><span class="bk res"><b>{a[0]}</b></span></div>'

def index(c):
    h = c['colh']; g = ''
    for gi, (a, b) in enumerate(GROUPS):
        rows = ''.join(f'<tr><th scope="row">{x}</th><td>{y}</td><td>{z}</td></tr>' for x, y, z in c['dts'][a:b])
        g += f'<tbody><tr class="gh"><td colspan="3"><span class="u">{gi+1:02d}</span>{c["groups"][gi]}</td></tr>{rows}</tbody>'
    return f'<table class="ix"><thead><tr><th>{h[0]}</th><th>{h[1]}</th><th>{h[2]}</th></tr></thead>{g}</table>'

def parts(c, pr=False):
    """Shared bits for web and print."""
    ic = ICON if not pr else {k: v.replace('<svg ', '<svg fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" ') for k, v in ICON.items()}
    P = {}
    P['toc'] = ''.join(f'<li><a href="#{IDS[k]}"><span class="u">0{k+1}</span><b>{c["chap"][k]}</b><em>{c["toc"][k]}</em></a></li>' for k in range(5))
    P['how'] = ''.join(f'<li><span class="u n">0{k+1}</span><p><b>{a}</b> {b}</p></li>' for k, (a, b) in enumerate(c['how']))
    P['chips'] = ''.join(f'<li>{x}</li>' for x in c['chips'])
    P['vals'] = ''.join(f'<li><span class="u n">{k+1:02d}</span><h3>{a}</h3><p>{b}</p></li>' for k, (a, b) in enumerate(c['vals']))
    P['facts'] = ''.join(f'<li><b class="u">{a}</b><span>{b}</span></li>' for a, b in c['facts'])
    P['steps'] = ''.join(f'<li><span class="ic">{ic[i]}</span><span class="n u">0{k+1}</span><h3>{h}</h3><p>{p}</p></li>' for k, (i, h, p) in enumerate(c['steps']))
    P['ready'] = ''.join(f'<li><span class="tick"></span><div><b>{a}</b><span>{b}</span></div></li>' for a, b in c['ready'])
    P['rhythm'] = ''.join(f'<li><span class="ic">{ic[RH_IC[k]]}</span><span class="when">{w}</span><b>{h}</b></li>' for k, (w, h) in enumerate(c['rhythm']))
    P['store'] = ''.join(f'<li><span class="ic">{ic[ST_IC[k]]}</span><p>{x}</p></li>' for k, x in enumerate(c['st_']))
    return P, ic

def page(c):
    ar = c['lang'] == 'ar'
    me, other = ('ar', 'en') if ar else ('en', 'ar')
    redirect = "if(s==='en')location.replace('full.html');" if ar else "if(s==='ar')location.replace('full-ar.html');"
    arrow = f'<span class="arw">{ICON["arrow"]}</span>'
    vid = f'video/setup-{c["lang"]}'
    P, ic = parts(c)
    nav = ''.join(f'<a href="#{IDS[k]}"><span class="u">0{k+1}</span>{t}</a>' for k, t in enumerate(c['chap']))
    screens = ''.join(f'<li><figure><img class="shot" src="img/{s}.jpg" alt="{t}" width="780" height="1688"></figure><span class="tag">{t}</span><h3>{q}</h3><p>{d}</p></li>'
                      for s, t, q, d in c['screens'])
    ex = ''.join(f'<details><summary><span class="u n">0{k+1}</span><span class="t">{h}</span><span class="pm" aria-hidden="true"></span></summary><ol>{"".join(f"<li>{x}</li>" for x in li)}</ol><p class="note">{n}</p></details>'
                 for k, (h, li, n) in enumerate(c['ex']))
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
<link rel="alternate" hreflang="en" href="{SITE}guide/full.html"><link rel="alternate" hreflang="ar" href="{SITE}guide/full-ar.html">
<script>try{{var s=localStorage.getItem('rafiq.lang');{redirect}}}catch(e){{}}</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FONTS}" rel="stylesheet">
<link rel="stylesheet" href="guide.css?{CSSV}">
</head>
<body class="{me}">
<header class="top"><div class="wrap">
  <a class="brand" href="{c['home']}"><img src="img/mark.png" alt=""><span class="u">rafiq<i>.</i></span></a>
  <nav><a class="lang" href="{c['other']}" data-lang="{other}" hreflang="{other}">{c['switch']}</a><a class="btn sm" href="{APP}">{c['open']}{arrow}</a></nav>
</div>
<div class="chap"><div class="wrap">{nav}</div><span class="prog" aria-hidden="true"></span></div></header>

<main>
<section class="cover" id="what"><div class="wrap">
  <div class="mast"><span>{c['issue']}</span><span class="u">{c['no']}</span><span>{c['chips'][0]} · {c['chips'][1]} · {c['chips'][3]}</span></div>
  <div class="cg">
    <div class="copy">
      <h1>{dot(c['h1'])}</h1>
      <p class="sub">{c['sub']}</p>
      <div class="ctas"><a class="btn big" href="{APP}">{c['cta']}{arrow}</a><a class="play" href="#setup"><span>{ICON['play']}</span>{c['watch']}</a></div>
    </div>
    <div class="visual"><span class="ring" aria-hidden="true"></span><img class="shot" src="img/today.jpg" alt="RAFIQ · Today" width="780" height="1688"><div class="sticker"><b class="u">{c['st'][0]}</b><span>{c['st'][1]}</span></div></div>
    <nav class="toc" aria-label="{c['inside']}"><p class="kk">{c['inside']}</p><ol>{P['toc']}</ol></nav>
  </div>
</div></section>

<section class="brief"><div class="wrap">
  <p class="kk">{c['brief']}</p><h2>{dot(c['howH'])}</h2>
  <ol class="how">{P['how']}</ol>
  <ul class="chips">{P['chips']}</ul>
</div></section>

<section class="ch why" id="why"><div class="wrap">
  {opener(c, 1, c['vH'], c['vS'])}
  <ol class="vals">{P['vals']}</ol>
  {split(c)}
  <ul class="facts">{P['facts']}</ul>
</div></section>

<section class="ch setup" id="setup"><div class="wrap">
  {opener(c, 2, c['sH'], c['sS'])}
  <div class="vgrid">
    <div class="vbox"><video id="v" src="{vid}.mp4" poster="{vid}.jpg" playsinline muted controls preload="metadata" width="1080" height="1350"></video></div>
    <ol class="steps">{P['steps']}</ol>
  </div>
  <div class="ready"><h3>{c['readyH']}</h3><ul>{P['ready']}</ul></div>
  <p class="vcta"><a class="btn big gold" href="{APP}">{c['cta']}{arrow}</a></p>
</div></section>

<section class="ch use" id="use"><div class="wrap">
  {opener(c, 3, c['uH'], c['uS'])}
  <h3 class="sh">{c['rhythmH']}</h3>
  <ol class="rhythm">{P['rhythm']}</ol>
  <h3 class="sh">{c['scrH']}</h3>
  <ul class="scr">{screens}</ul>
  <h3 class="sh">{c['exH']}</h3>
  <div class="exs">{ex}</div>
</div></section>

<section class="ch tracks" id="tracks"><div class="wrap">
  {opener(c, 4, c['tH'], c['tS'])}
  <h3 class="sh">{c['fxH']}</h3>
  {blocks(c)}
  <p class="note">{c['fxN']}</p>
  <div class="tw">{index(c)}</div>
  <h3 class="sh">{c['stH']}</h3>
  <ul class="store">{P['store']}</ul>
</div></section>

<section class="priv"><div class="wrap">
  <span class="ic">{ICON['lock']}</span>
  <h2>{dot(c['pH'])}</h2><p>{c['pS']} <a href="{c['priv']}">{c['pL']}</a></p>
</div></section>

<section class="final"><div class="wrap">
  <div><h2>{dot(c['fH'])}</h2><p>{c['fS']}</p>
  <div class="ctas"><a class="btn big" href="{APP}">{c['cta']}{arrow}</a><a class="play" href="{c['pdf']}" download><span>{ICON['down']}</span>{c['dl']}</a></div></div>
  <figure class="qr"><img src="img/qr.svg" alt=""><figcaption>{c['pdf_scan']}</figcaption></figure>
</div></section>
</main>

<footer class="wrap">
  {by(c)}
  <p class="legal">{c['legal']}</p>
  <p class="links"><a href="{c['priv']}">{c['pL']}</a><a href="{c['pdf']}" download>PDF</a><a href="{c['other']}" data-lang="{other}" hreflang="{other}">{c['switch']}</a></p>
</footer>

<script>
try{{localStorage.setItem('rafiq.lang','{me}')}}catch(e){{}}
document.querySelectorAll('[data-lang]').forEach(function(a){{a.addEventListener('click',function(){{try{{localStorage.setItem('rafiq.lang',a.dataset.lang)}}catch(e){{}}}})}});
var v=document.getElementById('v');
if('IntersectionObserver' in window&&v){{new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{var p=v.play();if(p&&p.catch)p.catch(function(){{}})}}else v.pause()}})}},{{threshold:.6}}).observe(v)}}
var cl=document.querySelectorAll('.chap a'),ss=['what','why','setup','use','tracks'].map(function(i){{return document.getElementById(i)}});
if('IntersectionObserver' in window){{var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{var k=ss.indexOf(e.target);cl.forEach(function(a,j){{a.classList.toggle('on',j===k)}});var a=cl[k];if(a&&a.parentNode.scrollWidth>a.parentNode.clientWidth)a.parentNode.scrollTo({{left:a.offsetLeft-20,behavior:'smooth'}})}}}})}},{{rootMargin:'-45% 0px -50% 0px'}});ss.forEach(function(s){{s&&io.observe(s)}})}}
var pg=document.querySelector('.prog');function sp(){{var h=document.documentElement;pg.style.transform='scaleX('+Math.min(1,h.scrollTop/(h.scrollHeight-h.clientHeight||1))+')'}}addEventListener('scroll',sp,{{passive:true}});sp();
if('IntersectionObserver' in window){{document.documentElement.classList.add('js');var ro=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{e.target.classList.add('in');ro.unobserve(e.target)}}}})}},{{rootMargin:'0px 0px -12% 0px'}});document.querySelectorAll('.op,.vals li,.xv,.facts,.steps li,.ready,.rhythm,.scr li,.fxb,.ix,.store li').forEach(function(x){{ro.observe(x)}})}}
</script>
</body>
</html>
'''

# ---------- print version: A4 magazine, cover + five chapters (rendered by pdf.js) ----------
def print_page(c):
    P, ic = parts(c, pr=True)
    def head(k): return f'<div class="ph"><span class="u">rafiq<i>.</i></span><span class="pn"><b class="u">0{k+1}</b> {c["chap"][k]}</span></div>'
    def foot(n): return f'<div class="pf">{by(c)}<span class="fo"><span class="url">oshakkman.github.io/Rafiq-by-OOS</span><b class="u">{n:02d}</b></span></div>'
    def op(k, h, d): return f'<div class="opg"><span class="bign u">0{k+1}</span><div><h2>{dot(h)}</h2><p class="deck">{d}</p></div></div>'
    shots = ''.join(f'<li><img class="shot" src="img/{s}.jpg"><span class="tag">{t}</span><h3>{q}</h3><p>{d}</p></li>' for s, t, q, d in c['screens'])
    ex = ''.join(f'<div class="exb"><h3><span class="u n">0{k+1}</span>{h}</h3><ol>{"".join(f"<li>{x}</li>" for x in li)}</ol><p class="note">{n}</p></div>' for k, (h, li, n) in enumerate(c['ex']))
    toc = ''.join(f'<li><span class="u">0{k+1}</span><b>{c["chap"][k]}</b><em>{c["toc"][k]}</em><span class="u pgn">{k+2:02d}</span></li>' for k in range(5))
    return f'''<!DOCTYPE html><html lang="{c['lang']}" dir="{c['dir']}"><head><meta charset="utf-8">
<link href="{FONTS}" rel="stylesheet"><link rel="stylesheet" href="print.css"></head>
<body class="{c['lang']}">
<section class="pg cov">
  <div class="mast"><span class="u logo">rafiq<i>.</i></span><span>{c['issue']} · <b class="u">{c['no']}</b></span></div>
  <h1>{dot(c['h1'])}</h1>
  <div class="cvg">
    <div class="vis"><span class="ring"></span><img class="shot" src="img/today.jpg"><div class="sticker"><b class="u">{c['st'][0]}</b><span>{c['st'][1]}</span></div></div>
    <div class="side"><p class="kk">{c['inside']}</p><ol class="toc">{toc}</ol>
      <div class="qr"><img src="img/qr.svg"><div><b>{c['pdf_scan']}</b><span class="url">oshakkman.github.io/Rafiq-by-OOS</span></div></div></div>
  </div>
  <ul class="chips">{P['chips']}</ul>
  {foot(1)}</section>
<section class="pg p1">{head(0)}
  {op(0, c['howH'], c['sub'])}
  <ol class="how">{P['how']}</ol>
  <ul class="facts">{P['facts']}</ul>
  {foot(2)}</section>
<section class="pg p2">{head(1)}
  {op(1, c['vH'], c['vS'])}
  <ol class="vals">{P['vals']}</ol>
  {split(c)}
  {foot(3)}</section>
<section class="pg p3">{head(2)}
  {op(2, c['sH'], c['sS'])}
  <ol class="steps">{P['steps']}</ol>
  <div class="ready"><h3>{c['readyH']}</h3><ul>{P['ready']}</ul></div>
  {foot(4)}</section>
<section class="pg p4">{head(3)}
  {op(3, c['uH'], c['uS'])}
  <ol class="rhythm">{P['rhythm']}</ol>
  <ul class="scr">{shots}</ul>
  <div class="exs">{ex}</div>
  {foot(5)}</section>
<section class="pg p5">{head(4)}
  {op(4, c['tH'], c['tS'])}
  {blocks(c)}<p class="note">{c['fxN']}</p>
  {index(c)}
  <div class="store"><h3>{c['stH']}</h3><ul>{P['store']}</ul></div>
  <p class="legal">{c['legal']}</p>
  {foot(6)}</section>
</body></html>'''

from landing import landing
import front
if __name__ == '__main__':
    front.build(C, ICON, dot, by, FONTS, APP, SITE)  # front door: index.html + ar.html (scroll story, then the guide in five steps)
    for c in C.values():
        open(os.path.join(HERE, 'overview.html' if c['lang'] == 'en' else 'overview-ar.html'), 'w', encoding='utf-8').write(landing(c, ICON, dot, by, FONTS, APP, SITE))
        open(os.path.join(HERE, c['file']), 'w', encoding='utf-8').write(page(c))
        open(os.path.join(HERE, f'print-{c["lang"]}.html'), 'w', encoding='utf-8').write(print_page(c))
    print('built', ', '.join(c['file'] for c in C.values()), '+ print-en.html, print-ar.html')
