// Writes PLAYBOOK-EN.md, PLAYBOOK-AR.md and captions.csv from content.js.
// Usage: node oos-community/build-playbook.js
const fs = require('fs'), path = require('path');
global.window = {}; require('./content.js'); const C = window.CONTENT;
const D = __dirname, pad = n => String(n).padStart(2, '0');

const TAGS = {
  en: {
    core: '#OOS #OrderOfSystems #engineeringchange',
    s101: '#BusinessSystems #SmallBusiness #Operations #SOP #Founders',
    say: '#BusinessCulture #Founders #SmallBusiness #Jordan #Amman',
    steal: '#Templates #Checklist #Productivity #Operations #SOP',
    ask: '#Founders #SmallBusiness #Community #Operations',
    built: '#DigitalTools #PersonalFinance #BuiltInJordan #Amman',
    note: '#Operations #ProcessImprovement #Leadership #SmallBusiness #MENA',
  },
  ar: {
    core: '#OOS #ترتيب_الأنظمة #engineeringchange',
    s101: '#ريادة_أعمال #مشاريع_صغيرة #إدارة #الأردن #عمان',
    say: '#ريادة_أعمال #أصحاب_المشاريع #الأردن #عمان',
    steal: '#نماذج_جاهزة #إدارة_الوقت #تنظيم #ريادة_أعمال',
    ask: '#ريادة_أعمال #مجتمع #أصحاب_المشاريع',
    built: '#تطبيقات #إدارة_المصاريف #صنع_في_الأردن',
    note: '#إدارة #تطوير_العمليات #قيادة #الأردن',
  },
};

const REELCAP = {
  r01: ['Order of Systems: when the work runs the same way every day, whoever is in the room. Follow for one useful system every week.', 'ترتيب الأنظمة: لما الشغل يمشي بنفس الطريقة كل يوم، مهما كان مين موجود. تابعونا: كل أسبوع نظام واحد مفيد.'],
  r02: ['Three phrases that quietly cost money. Decide once. Write it down. Which one do you hear most?', 'تلات جمل بتكلفنا مصاري بهدوء. قرّروا مرة واكتبوها. أي وحدة بتسمعوها أكثر؟'],
  r03: ['If everything connects through you, the business stops when you do. Write down one thing only you do. Start there.', 'إذا كل اشي بيمر من عندكم، المشروع بيوقف لما توقفوا. اكتبوا شغلة وحدة بس انتو بتعملوها. ومن هون ابدأوا.'],
  r04: ['Five things to sort before you take leave. Save this for your next holiday.', 'خمس أشياء رتّبوها قبل الإجازة. احفظوها لإجازتكم الجاية.'],
  r05: ['Chat groups are for talking. Tasks, files and decisions need a home. Move the work out of the group.', 'الجروب للحكي. المهام والملفات والقرارات بدها مكان. انقلوا الشغل من الجروب.'],
  r06: ['Likely (1 to 3) × Impact (1 to 3). A 9 means act this week. Try it on one risk today.', 'الاحتمال (1 لـ 3) × الأثر (1 لـ 3). العلامة 9 يعني تحرّكوا هالأسبوع. جرّبوها على خطر واحد اليوم.'],
  r07: ['A standard operating procedure (SOP) is just verbs. One line each. One page. Save this.', 'الـ SOP (طريقة الشغل المكتوبة) مجرد أفعال. سطر لكل وحدة. صفحة وحدة. احفظوها.'],
  r08: ['One approval rule can give you days back. Set a limit. Below it, people decide.', 'قاعدة موافقة وحدة بترجعلكم أيام. حطوا حد. تحته، الناس بتقرر.'],
  r09: ['Five numbers, once a month. That is your report. Save it for the 1st.', 'خمس أرقام، مرة بالشهر. هاد تقريركم. احفظوها لأول الشهر.'],
  r10: ['Four versions of one file is zero versions. One source of truth.', 'أربع نسخ من نفس الملف يعني ولا نسخة. مصدر واحد للحقيقة.'],
  r11: ['Every meeting ends with an owner, a date and a next step. Or it was just a chat.', 'كل اجتماع لازم يخلص بمسؤول وتاريخ وخطوة جاية. وإلا كان مجرد حكي.'],
  r12: ['The work is fast. The waiting is slow. Find your longest wait and fix it first.', 'الشغل سريع. الانتظار هو البطيء. لاقوا أطول انتظار وصلّحوه أول.'],
  r13: ['Hustle gets you started. Systems get you further. Small steps, every week.', 'التعب بيبلّشكم. الأنظمة بتوصّلكم. خطوات صغيرة، كل أسبوع.'],
  r14: ['We built RAFIQ: one number every morning, what is safe to spend today. Free, private, on your phone. Guide in bio.', 'عملنا RAFIQ: رقم واحد كل صبح، قديش آمن تصرفوا اليوم. مجاني، خاص، على تلفونكم. الدليل بالبايو.'],
  r15: ['Could your business run two weeks without you? Comment "not yet". Next week, we start there.', 'مشروعكم بيمشي أسبوعين بدونكم؟ اكتبوا "لسا". الأسبوع الجاي، من هون بنبلّش.'],
};

const T = {
  en: {
    title: 'OOS community playbook (English)',
    intro: 'Everything you need to launch and run the OOS social presence: what to post, where, when, and what to write. Files are in `out/`.',
    s1: '1. The plan in one minute',
    plan: [
      'Goal: build a community that trusts OOS before any service is announced. No selling yet.',
      'Promise to followers: one useful system every week, in plain words, that they can use the same day.',
      'Rhythm: 3 posts a week for 10 weeks (30 posts) + 15 reels (about 1–2 a week).',
      'Success after 10 weeks: saves and shares, not likes. Saves mean "this was useful". Track saves per post.',
      'Risk: posting stops after week 3. Fix: schedule the first 6 weeks in one sitting (Meta Business Suite and LinkedIn both allow scheduling).',
    ],
    s2: '2. Where to post and how',
    plat: [
      ['Instagram', 'Feed: upload the PNG slides of a post as one carousel (4:5, 1080×1350). Reels: upload the MP4 and add trending audio inside Instagram (the files have a silent track on purpose). Pick the cover frame or upload the `-cover.jpg`.'],
      ['LinkedIn', 'Upload the `LinkedIn-…pdf` as a document post: it shows as a swipeable carousel. Give the document a title (use the post headline). Single posts: upload the PNG. Post from your personal profile first and reshare to the OOS page: personal posts reach more people.'],
      ['YouTube', 'Upload reels as Shorts (vertical, under 60 s). Title = reel headline + #Shorts. Use the Community tab for single posts and polls.'],
      ['TikTok', 'Reels as videos (add trending audio in-app). Carousels as photo posts.'],
      ['Facebook', 'Same as Instagram (cross-post from Meta Business Suite).'],
      ['X and Threads', 'Post the first slide + the caption shortened to its first two lines. Optional.'],
    ],
    s3: '3. Profile setup',
    prof: [
      'Profile picture: `out/profile/profile-picture-ink.png` (use the gold one if your photo sits on a dark app theme).',
      'LinkedIn banner: `linkedin-banner-1584x396.png`. YouTube: `youtube-banner-2560x1440.png`. X: `x-header-1500x500.png`. Facebook: `facebook-cover-1640x624.png`.',
      'Instagram highlights: `out/profile/highlights/` (Start here, Systems 101, Steal this, Ask OOS, Built by OOS, Notes).',
      'Name on every platform: OOS — Order of Systems. Handle: pick one free on all platforms and keep it identical.',
    ],
    s4: '4. Bios (copy and paste)',
    s5: '5. Hashtags',
    tagnote: 'Use the core set on every post, plus the set for that post\'s series. Instagram: put them at the end of the caption. LinkedIn: 3 to 5 tags only.',
    s6: '6. Posting calendar (10 weeks)',
    calhead: '| Week | Mon | Wed | Fri | Reel |',
    s7: '7. Posts: captions and alt text',
    s8: '8. Reels: captions',
    s9: '9. Weekly routine (20 minutes)',
    rout: [
      'Reply to every comment within 24 hours. Ask a question back.',
      'Comment on 5 posts by founders or business pages in Jordan and the region.',
      'Every Friday, note the saves of each post. Make more of what gets saved.',
      'Keep a list of questions people ask. These become future "Ask OOS" posts and, later, your service list.',
    ],
    s10: '10. Rules to keep it on brand',
    rules: [
      'Never invent clients, numbers or testimonials.',
      'Slogan is always lowercase: engineering change.',
      'No selling for the first 10 weeks. The only links: the RAFIQ guide and osamashakman.net.',
      'English and Arabic go out as separate posts (or Arabic in the first comment on LinkedIn). Never mix both on one slide.',
    ],
    slides: 'Slides', file: 'Files', cap: 'Caption', alt: 'Alt text', tags: 'Hashtags', single: 'single image', carousel: 'carousel',
  },
  ar: {
    title: 'دليل مجتمع OOS (عربي)',
    intro: 'كل اللي بتحتاجوه لإطلاق وتشغيل حسابات OOS: شو تنزّلوا، وين، إمتى، وشو تكتبوا. الملفات بمجلد `out/`.',
    s1: '1. الخطة بدقيقة',
    plan: [
      'الهدف: نبني مجتمع بيثق بـ OOS قبل ما نعلن عن أي خدمة. لسا ما في بيع.',
      'الوعد للمتابعين: كل أسبوع نظام واحد مفيد، بكلام واضح، بتقدروا تستعملوه بنفس اليوم.',
      'الإيقاع: 3 بوستات بالأسبوع لمدة 10 أسابيع (30 بوست) + 15 ريل (تقريباً 1–2 بالأسبوع).',
      'النجاح بعد 10 أسابيع: الحفظ والمشاركة، مش اللايكات. الحفظ يعني "هاد مفيد". تابعوا عدد الحفظ لكل بوست.',
      'الخطر: النشر يوقف بعد الأسبوع الثالث. الحل: جدولوا أول 6 أسابيع بقعدة وحدة (Meta Business Suite ولينكدإن بيسمحوا بالجدولة).',
    ],
    s2: '2. وين ننشر وكيف',
    plat: [
      ['إنستغرام', 'الفيد: نزّلوا صور البوست ككاروسيل واحد (4:5، 1080×1350). الريلز: نزّلوا الـ MP4 وزيدوا صوت ترند من داخل إنستغرام (الملفات فيها صوت صامت عن قصد). اختاروا صورة الغلاف أو نزّلوا ملف `-cover.jpg`.'],
      ['لينكدإن', 'نزّلوا ملف `LinkedIn-…pdf` كـ document post: بيطلع كاروسيل بينسحب. سمّوا الملف بعنوان البوست. البوستات المفردة: نزّلوا الصورة. انشروا من حسابكم الشخصي أول وبعدين شاركوها على صفحة OOS: الحساب الشخصي بيوصل لناس أكثر.'],
      ['يوتيوب', 'الريلز كـ Shorts. العنوان = عنوان الريل + #Shorts. استعملوا تبويب Community للبوستات المفردة والاستفتاءات.'],
      ['تيك توك', 'الريلز كفيديوهات (زيدوا صوت ترند من التطبيق). الكاروسيل كبوست صور.'],
      ['فيسبوك', 'نفس إنستغرام (انشروا مع بعض من Meta Business Suite).'],
      ['X وثريدز', 'أول صورة + أول سطرين من الكابشن. اختياري.'],
    ],
    s3: '3. تجهيز الحسابات',
    prof: [
      'صورة البروفايل: `out/profile/profile-picture-ink.png` (أو الذهبية).',
      'غلاف لينكدإن: `linkedin-banner-1584x396.png`. يوتيوب: `youtube-banner-2560x1440.png`. X: `x-header-1500x500.png`. فيسبوك: `facebook-cover-1640x624.png`.',
      'هايلايتس إنستغرام: `out/profile/highlights/` (فيها نسخ عربي وإنجليزي).',
      'الاسم بكل المنصات: OOS — Order of Systems. اليوزرنيم: اختاروا واحد فاضي بكل المنصات وخلوه نفسه.',
    ],
    s4: '4. البايو (انسخوا والصقوا)',
    s5: '5. الهاشتاغات',
    tagnote: 'استعملوا المجموعة الأساسية بكل بوست، وزيدوا مجموعة السلسلة. لينكدإن: 3 لـ 5 هاشتاغات بس.',
    s6: '6. جدول النشر (10 أسابيع)',
    calhead: '| الأسبوع | الاثنين | الأربعاء | الجمعة | ريل |',
    s7: '7. البوستات: الكابشن والنص البديل',
    s8: '8. الريلز: الكابشن',
    s9: '9. الروتين الأسبوعي (20 دقيقة)',
    rout: [
      'ردّوا على كل تعليق خلال 24 ساعة، وارجعوا اسألوا سؤال.',
      'علّقوا على 5 بوستات لأصحاب مشاريع أو صفحات أعمال بالأردن والمنطقة.',
      'كل جمعة سجّلوا عدد الحفظ لكل بوست. اعملوا أكثر من اللي بينحفظ.',
      'خلّوا قائمة بالأسئلة اللي بتوصلكم. بتصير بوستات "اسألوا OOS"، ولاحقاً قائمة خدماتكم.',
    ],
    s10: '10. قواعد الهوية',
    rules: [
      'ما نخترع زباين أو أرقام أو آراء.',
      'الشعار دايماً بحرف صغير: engineering change.',
      'ما في بيع بأول 10 أسابيع. الروابط الوحيدة: دليل RAFIQ وموقع osamashakman.net.',
      'العربي والإنجليزي ينزلوا كبوستات منفصلة (أو العربي بأول تعليق على لينكدإن). ما نخلط اللغتين بنفس الصورة.',
    ],
    slides: 'صور', file: 'الملفات', cap: 'الكابشن', alt: 'النص البديل', tags: 'هاشتاغات', single: 'صورة وحدة', carousel: 'كاروسيل',
  },
};

const BIOS = {
  en: [
    ['Instagram (150 chars)', 'OOS — Order of Systems\nOne useful system for your business, every week.\nSimple. Practical. Free.\nengineering change.\n↓ Free RAFIQ guide'],
    ['LinkedIn page tagline', 'Practical systems for growing businesses. One useful system every week. engineering change.'],
    ['LinkedIn page About', 'OOS — Order of Systems (ترتيب الأنظمة) is an Amman-based studio for founders and teams who want their business to run on systems, not on one person.\n\nEvery week we share one practical system you can use the same day: checklists, templates and plain-language guides on operations, approvals, handovers, risk and digital tools.\n\nWe also build small tools. RAFIQ, a free and private money coach for your phone, is the first.\n\nengineering change.'],
    ['YouTube channel description', 'Short, practical videos on running a business on systems, not on memory. One useful system every week, in English and Arabic. By OOS — Order of Systems, Amman. engineering change.'],
    ['TikTok (80 chars)', 'One useful business system a week. Simple. Free. engineering change.'],
    ['X / Threads', 'OOS — Order of Systems. One useful system for your business, every week. Amman. engineering change.'],
  ],
  ar: [
    ['إنستغرام (150 حرف)', 'OOS — ترتيب الأنظمة\nكل أسبوع نظام واحد مفيد لشغلكم.\nبسيط. عملي. مجاني.\nengineering change.\n↓ دليل RAFIQ المجاني'],
    ['سطر صفحة لينكدإن', 'أنظمة عملية للمشاريع اللي عم تكبر. كل أسبوع نظام واحد مفيد. engineering change.'],
    ['نبذة صفحة لينكدإن', 'OOS — Order of Systems (ترتيب الأنظمة) استوديو من عمّان لأصحاب المشاريع والفرق اللي بدهم شغلهم يمشي على أنظمة، مش على شخص واحد.\n\nكل أسبوع بنشارك نظام عملي واحد بتقدروا تستعملوه بنفس اليوم: قوائم ونماذج وأدلة بكلام بسيط عن التشغيل والموافقات والتسليم والمخاطر والأدوات الرقمية.\n\nوكمان بنبني أدوات صغيرة. أولها RAFIQ: مدرب مصاري مجاني وخاص على تلفونكم.\n\nengineering change.'],
    ['وصف قناة يوتيوب', 'فيديوهات قصيرة وعملية عن إدارة الشغل بأنظمة مش بالذاكرة. كل أسبوع نظام واحد مفيد، بالعربي والإنجليزي. من OOS — ترتيب الأنظمة، عمّان. engineering change.'],
    ['تيك توك', 'كل أسبوع نظام شغل مفيد. بسيط. مجاني. engineering change.'],
    ['X / ثريدز', 'OOS — ترتيب الأنظمة. كل أسبوع نظام واحد مفيد لشغلكم. عمّان. engineering change.'],
  ],
};

const txt = s => s.t === 'cover' || s.t === 'pt' ? s.h : s.t === 'def' ? s.w + ' ' + s.d : s.t === 'quote' ? s.q : s.t === 'poll' ? s.q : s.h || '';
const alt = (p, l) => {
  const sl = p[l], first = sl[0];
  const bits = sl.filter(s => s.t !== 'end').map(s => [txt(s), s.b, s.s, (s.items || []).join(', '), (s.steps || []).join(', '), (s.opts || []).join(', ')].filter(Boolean).join(' ')).join(' | ');
  return (l === 'en' ? `OOS ${sl.length > 1 ? 'carousel' : 'post'}. ` : `بوست من OOS. `) + bits;
};
const dir = (p, l) => `out/posts/${l}/${p.id.slice(1)}-${p.slug}/`;

for (const l of ['en', 'ar']) {
  const t = T[l], o = [];
  o.push(`# ${t.title}\n`, t.intro, '', `## ${t.s1}`, ...t.plan.map(x => `- ${x}`), '', `## ${t.s2}`);
  t.plat.forEach(([a, b]) => o.push(`- **${a}:** ${b}`));
  o.push('', `## ${t.s3}`, ...t.prof.map(x => `- ${x}`), '', `## ${t.s4}`);
  BIOS[l].forEach(([a, b]) => o.push(`**${a}**`, '```', b, '```'));
  o.push('', `## ${t.s5}`, t.tagnote, '');
  Object.entries(TAGS[l]).forEach(([k, v]) => o.push(`- **${k === 'core' ? (l === 'en' ? 'Core' : 'أساسية') : C.series[k][l]}:** ${v}`));
  o.push('', `## ${t.s6}`, t.calhead, '|---|---|---|---|---|');
  for (let w = 0; w < 10; w++) {
    const ps = C.posts.slice(w * 3, w * 3 + 3).map(p => { const f = p[l][0], h = f.t === 'def' ? f.w : txt(f); return `${p.id.slice(1)} ${h.length > 44 ? h.slice(0, 42) + '…' : h}`; });
    const rs = [C.reels[w * 1.5 | 0], w % 2 ? C.reels[(w * 1.5 | 0) + 1] : null].filter(Boolean).map(r => r.id);
    o.push(`| ${w + 1} | ${ps.join(' | ')} | ${rs.join(', ')} |`);
  }
  o.push('', `## ${t.s7}`);
  for (const p of C.posts) {
    const sl = p[l];
    o.push('', `### ${p.id.slice(1)} · ${txt(sl[0])}`,
      `*${C.series[p.series][l]} · ${sl.length > 1 ? `${t.carousel}${l === 'ar' ? '،' : ','} ${sl.length} ${t.slides}` : t.single}*  `,
      `${t.file}: \`${dir(p, l)}\`${sl.length > 1 ? ` + \`LinkedIn-${p.id.slice(1)}-${p.slug}-${l.toUpperCase()}.pdf\`` : ''}`, '',
      `**${t.cap}**`, '```', p.cap[l], '', `${TAGS[l].core} ${TAGS[l][p.series]}`, '```',
      `**${t.alt}:** ${alt(p, l)}`);
  }
  o.push('', `## ${t.s8}`);
  C.reels.forEach((r, i) => o.push('', `### ${r.id} · ${r.slug} (${r.dur}s)`, `\`out/reels/${l}/${r.id}-${r.slug}.mp4\``, '```', REELCAP[r.id][l === 'en' ? 0 : 1], '', `${TAGS[l].core} ${TAGS[l].s101}`, '```'));
  o.push('', `## ${t.s9}`, ...t.rout.map(x => `- ${x}`), '', `## ${t.s10}`, ...t.rules.map(x => `- ${x}`), '');
  fs.writeFileSync(path.join(D, `PLAYBOOK-${l.toUpperCase()}.md`), o.join('\n'));
}
// CSV for schedulers
const q = s => '"' + String(s).replace(/"/g, '""') + '"';
const rows = [['type', 'id', 'lang', 'files', 'caption', 'hashtags']];
for (const p of C.posts) for (const l of ['en', 'ar']) rows.push(['post', p.id, l, dir(p, l), p.cap[l], `${TAGS[l].core} ${TAGS[l][p.series]}`]);
for (const r of C.reels) for (const l of ['en', 'ar']) rows.push(['reel', r.id, l, `out/reels/${l}/${r.id}-${r.slug}.mp4`, REELCAP[r.id][l === 'en' ? 0 : 1], `${TAGS[l].core} ${TAGS[l].s101}`]);
fs.writeFileSync(path.join(D, 'captions.csv'), '\ufeff' + rows.map(r => r.map(q).join(',')).join('\n'));
console.log('playbook written');
