"""RAFIQ intro film: one bilingual portrait video (each scene: English line, then Arabic line).
Drawn on a 1080x1920 grid and rendered at SCALE times that (2 = 2160x3840, 4K portrait).

Run:   python3 guide/intro_video.py              -> guide/video/intro-4k.mp4, intro.mp4, intro.jpg, intro-share.jpg
       python3 guide/intro_video.py still 12.5   -> /tmp/intro-still.png (one frame, for checking)

Voice: put one clip per line in guide/video/vo/  en-0.wav ... en-6.wav  and  ar-0.wav ... ar-6.wav
       (any format ffmpeg reads; the film times itself to the clips). Missing clips: the film keeps the
       same timing estimate and plays music only.
Music: guide/video/music.mp3, the original OOS track "Clean Pulse". It is full and bright when nobody
       speaks, and drops back, softer and darker, under the voice.
Fonts: Unbounded, Readex Pro, Alexandria (Google Fonts, SIL Open Font License) in ~/.fonts or $FONTS."""
import os, sys, json, math, subprocess, functools
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import qrcode

HERE = os.path.dirname(os.path.abspath(__file__))
VID = os.path.join(HERE, 'video')
IMG = os.path.join(HERE, 'img')
FONTS = os.environ.get('FONTS', os.path.expanduser('~/.fonts'))
SCALE = float(os.environ.get('SCALE', 2))
W, H, FPS = 1080, 1920, 30                     # design grid; real pixels = grid x SCALE
RW, RH = int(W * SCALE), int(H * SCALE)
INK, SOFT, GOLD, WHITE, OCEAN = (17, 18, 20), (244, 242, 237), (226, 168, 17), (255, 255, 255), (26, 122, 163)
MUTED, LINE, PALE = (107, 107, 112), (220, 215, 205), (236, 232, 224)
SR = 48000

# What is said (and shown). The voice reads the same words.
LINES = [
    ('Meet RAFIQ.|Your money coach.', 'هاد رفيق. مدرّب مصاريكم.'),
    ('Every morning, one number: what you can safely spend today.', 'كل صبح، رقم واحد: قديش بتقدروا تصرفوا اليوم بأمان.'),
    ('Open the link in Safari.', 'افتحوا الرابط على سفاري.'),
    ('Tap Share, then Add to Home Screen.', 'اضغطوا مشاركة، وبعدين ضيفوه عالشاشة الرئيسية.'),
    ('Add your cash, salary, payday and debts.', 'دخّلوا المصاري اللي معكم، الراتب، يوم الراتب، والديون.'),
    ('Read your number,|and reach payday calm.', 'اقرأوا رقمكم، وبتوصلوا للراتب وانتو مرتاحين.'),
    ('Free. Private. No sign-up.', 'مجاني، خاص، وبدون تسجيل.'),
]
LEAD = [1.6, 0.9, 0.8, 0.8, 0.8, 0.8, 0.9]      # music alone before the English line
GAP = 0.45                                      # between the English and the Arabic line
TAIL = [0.9, 0.9, 0.9, 1.0, 0.9, 0.9, 3.2]      # music alone after the Arabic line

# ---------- timing ----------
def clip(lang, k):
    for ext in ('wav', 'mp3', 'm4a', 'aac', 'ogg', 'flac'):
        p = os.path.join(VID, 'vo', f'{lang}-{k}.{ext}')
        if os.path.exists(p): return p

def probe(p):
    out = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout
    return float(out.strip())

def estimate(s, ar):
    return 0.5 + len(s.split()) * (0.42 if ar else 0.31)

def timeline():
    tl, s = [], 0.0
    for k, (en, ar) in enumerate(LINES):
        e, a = clip('en', k), clip('ar', k)
        ed = probe(e) if e else estimate(en, False)
        ad = probe(a) if a else estimate(ar, True)
        en_s = LEAD[k]; en_e = en_s + ed; ar_s = en_e + GAP; ar_e = ar_s + ad; L = ar_e + TAIL[k]
        tl.append(dict(start=s, L=L, en_s=en_s, en_e=en_e, ar_s=ar_s, ar_e=ar_e, voice=bool(e or a)))
        s += L
    return tl

TL = timeline()
DUR = sum(x['L'] for x in TL)

# ---------- drawing helpers (all positions in grid units) ----------
def S(v): return int(round(v * SCALE))

@functools.lru_cache(None)
def font(fam, wt, size):
    f = ImageFont.truetype(os.path.join(FONTS, fam + '.ttf'), S(size))
    axes = f.get_variation_axes()
    f.set_variation_by_axes([wt] + [a['default'] for a in axes[1:]])
    return f

def is_ar(s): return any('\u0600' <= ch <= '\u06ff' for ch in s)
def kw(s): return dict(direction='rtl', language='ar') if is_ar(s) else {}

@functools.lru_cache(None)
def text_img(s, fam, wt, size, color, maxw=0, lh=1.12, align='start', gold_dot=False):
    """Wrapped text as a tight RGBA image. gold_dot: a closing full stop is drawn in gold."""
    f = font(fam, wt, size)
    dot = gold_dot and s.endswith('.')
    if dot: s = s[:-1]
    lines = []
    for part in s.split('|'):
        cur = ''
        for w_ in part.split(' '):
            t = (cur + ' ' + w_).strip()
            if maxw and cur and f.getlength(t, **kw(t)) > S(maxw): lines.append(cur); cur = w_
            else: cur = t
        lines.append(cur)
    dw = int(f.getlength('.')) if dot else 0
    lw = [int(f.getlength(l, **kw(l))) for l in lines]
    asc, desc = f.getmetrics(); lhpx = int(S(size) * lh); pad = S(6)
    wid = max(lw) + dw + pad * 2
    im = Image.new('RGBA', (wid, lhpx * (len(lines) - 1) + asc + desc + pad * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(im); rtl = is_ar(s)
    for i, l in enumerate(lines):
        y = pad + i * lhpx
        if align == 'center': x0 = (wid - lw[i] - (dw if i == len(lines) - 1 else 0)) // 2
        elif rtl: x0 = wid - pad - lw[i]
        else: x0 = pad
        if rtl and dot and align == 'center' and i == len(lines) - 1: x0 += dw
        d.text((x0 + (lw[i] if rtl else 0), y), l, font=f, fill=color, anchor='ra' if rtl else 'la', **kw(l))
        if dot and i == len(lines) - 1:
            dx = x0 - dw if rtl else x0 + lw[i]
            d.text((dx, y), '.', font=f, fill=GOLD, anchor='la')
    return im

def HD(s, size, color, maxw=0, align='start', dot=True):
    """Headline: Unbounded (EN) or Readex Pro (AR)."""
    a = is_ar(s)   # Arabic in Readex Pro: Alexandria draws a final ي without its dots
    return text_img(s, 'ReadexPro' if a else 'Unbounded', 600 if a else 700, size, color, maxw, 1.45 if a else 1.1, align, dot)

def BD(s, size, color, wt=500, maxw=0, align='start'):
    return text_img(s, 'ReadexPro', wt, size, color, maxw, 1.35, align, False)

def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3
def eio(x): x = max(0, min(1, x)); return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2
def back(x):
    x = max(0, min(1, x)); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2

def fade(im, o):
    if o >= .999: return im
    im = im.copy(); im.putalpha(im.getchannel('A').point(lambda v: int(v * max(0, o)))); return im

def put(frame, im, x, y, o=1.0, align='l', scale=1.0):
    """x, y in grid units. x is the left edge ('l'), the centre ('c') or the right edge ('r')."""
    if o <= 0.01: return
    if abs(scale - 1) > .005:
        im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.BICUBIC)
    im = fade(im, o)
    px = S(x)
    if align == 'c': px -= im.width // 2
    elif align == 'r': px -= im.width
    frame.paste(im, (px, S(y)), im)

def rounded(im, r):
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), S(r), fill=255)
    im = im.convert('RGBA'); im.putalpha(m); return im

@functools.lru_cache(None)
def card(w, h, r, fill, border=None, shadow=True):
    pad = 40 if shadow else 0
    im = Image.new('RGBA', (S(w + pad * 2), S(h + pad * 2)), (0, 0, 0, 0))
    if shadow:
        sh = Image.new('RGBA', im.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle((S(pad), S(pad + 14), S(pad + w), S(pad + h + 14)), S(r), fill=(17, 18, 20, 40))
        im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(S(18))))
    ImageDraw.Draw(im).rounded_rectangle((S(pad), S(pad), S(pad + w), S(pad + h)), S(r), fill=fill, outline=border, width=S(2) if border else 0)
    return im

def ripple(frame, cx, cy, t, color=GOLD):
    """A tap: a ring that grows and fades over 0.6 s."""
    if t < 0 or t > .6: return
    p = t / .6; R = 110
    ov = Image.new('RGBA', (S(R * 2), S(R * 2)), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    r = 30 + 70 * ease(p); a = int(200 * (1 - p)); c = R
    d.ellipse((S(c - r), S(c - r), S(c + r), S(c + r)), outline=color + (a,), width=S(8))
    d.ellipse((S(c - 22), S(c - 22), S(c + 22), S(c + 22)), fill=color + (int(160 * (1 - p)),))
    frame.paste(ov, (S(cx - R), S(cy - R)), ov)

def line(frame, pts, color, width):
    ImageDraw.Draw(frame).line([(S(x), S(y)) for x, y in pts], fill=color, width=S(width), joint='curve')

def rrect(frame, box, r, fill):
    ImageDraw.Draw(frame).rounded_rectangle(tuple(S(v) for v in box), S(r), fill=fill)

def dot_at(frame, cx, cy, r, fill):
    ImageDraw.Draw(frame).ellipse((S(cx - r), S(cy - r), S(cx + r), S(cy + r)), fill=fill)

# ---------- assets ----------
def phone_shot(path, crop_h, w):
    im = Image.open(path).convert('RGB').crop((0, 0, 780, crop_h))
    h = int(im.height * w / im.width)
    im = rounded(im.resize((S(w), S(h)), Image.LANCZOS), 46)
    base = card(w, h, 46, (0, 0, 0, 255), LINE, True).copy()
    base.alpha_composite(im, (S(40), S(40)))
    return base

def assets():
    A = {}
    A['today'] = phone_shot(os.path.join(IMG, 'today.jpg'), 1300, 560)
    mk = Image.open(os.path.join(IMG, 'mark.png')).convert('RGB')
    A['mark'] = rounded(mk.resize((S(230), S(230)), Image.LANCZOS), 52)
    A['mark_icon'] = rounded(mk.resize((S(200), S(200)), Image.LANCZOS), 46)
    lw = Image.open(os.path.join(IMG, 'logo-white.png')).convert('RGBA')
    A['logo'] = lw.resize((int(lw.width * S(50) / lw.height), S(50)), Image.LANCZOS)
    q = qrcode.QRCode(border=2, box_size=16, error_correction=qrcode.constants.ERROR_CORRECT_M)
    q.add_data('https://oshakkman.github.io/Rafiq-by-OOS/'); q.make(fit=True)
    A['qr'] = rounded(q.make_image(fill_color=INK, back_color=WHITE).convert('RGBA').resize((S(270), S(270)), Image.NEAREST), 18)
    return A

A = None

def share_glyph(size, color):
    im = Image.new('RGBA', (S(size), S(size)), (0, 0, 0, 0)); d = ImageDraw.Draw(im); s = S(size) / 100
    lw = int(7 * s)
    d.line([(35 * s, 42 * s), (24 * s, 42 * s), (24 * s, 88 * s), (76 * s, 88 * s), (76 * s, 42 * s), (65 * s, 42 * s)], fill=color, width=lw, joint='curve')
    d.line([(50 * s, 12 * s), (50 * s, 62 * s)], fill=color, width=lw)
    d.line([(34 * s, 27 * s), (50 * s, 11 * s), (66 * s, 27 * s)], fill=color, width=lw, joint='curve')
    return im

def compass(size):
    im = Image.new('RGBA', (S(size), S(size)), (0, 0, 0, 0)); d = ImageDraw.Draw(im); z = S(size)
    d.ellipse((0, 0, z - 1, z - 1), fill=OCEAN); c = z / 2
    d.polygon([(c + z * .2, c - z * .2), (c - z * .06, c - z * .06), (c + z * .06, c + z * .06)], fill=WHITE)
    d.polygon([(c - z * .2, c + z * .2), (c - z * .06, c - z * .06), (c + z * .06, c + z * .06)], fill=(255, 255, 255, 150))
    return im

def plus_box(size):
    im = Image.new('RGBA', (S(size), S(size)), (0, 0, 0, 0)); d = ImageDraw.Draw(im); z = S(size); w = S(5)
    d.rounded_rectangle((w, w, z - w, z - w), int(z * .22), outline=INK, width=w)
    m = z // 2; a = int(z * .26)
    d.line([(m, m - a), (m, m + a)], fill=INK, width=w); d.line([(m - a, m), (m + a, m)], fill=INK, width=w)
    return im

# ---------- shared pieces ----------
def bg(frame, color): ImageDraw.Draw(frame).rectangle((0, 0, RW, RH), fill=color)

def lang_weights(t, x):
    """Opacity of the English and the Arabic line: the one being spoken is full, the other is quiet."""
    sw = ease((t - x['ar_s'] + .25) / .35)
    en = 1 - .62 * sw
    ar = .38 + .62 * sw
    return en, ar

def captions(frame, k, t, y, dark=False, center=False, size=(60, 56), maxw=840, gap=26, appear=.25):
    x = TL[k]; en, ar = LINES[k]
    col = WHITE if dark else INK
    o = ease((t - appear) / .55); dy = 40 * (1 - o)
    we, wa = lang_weights(t, x)
    ie = HD(en, size[0], col, maxw, 'center' if center else 'start')
    ia = HD(ar, size[1], col, maxw, 'center' if center else 'start')
    if center:
        put(frame, ie, W / 2, y + dy, o * we, 'c')
        put(frame, ia, W / 2, y + ie.height / SCALE + gap + dy, o * wa, 'c')
    else:
        put(frame, ie, 120, y + dy, o * we, 'l')
        put(frame, ia, W - 120, y + ie.height / SCALE + gap + dy * 1.3, o * wa, 'r')
    return y + (ie.height + ia.height) / SCALE + gap

def progress(frame, step, t):
    n = 4; x0, x1, y, g = 120, W - 120, 150, 14
    seg = (x1 - x0 - g * (n - 1)) / n
    for i in range(n):
        sx = x0 + i * (seg + g)
        rrect(frame, (sx, y, sx + seg, y + 10), 5, LINE)
        f = 1 if i < step - 1 else (ease(t / .8) if i == step - 1 else 0)
        if f > 0: rrect(frame, (sx, y, sx + seg * f, y + 10), 5, GOLD)
    o = ease((t - .1) / .4)
    put(frame, BD(f'STEP {step} / 4', 28, MUTED, 600), 120, 186, o)
    put(frame, BD(f'خطوة {step} من 4', 28, MUTED, 600), W - 120, 186, o, 'r')

# ---------- scenes (local time t, x = this scene's timing) ----------
def s0(frame, t, x):
    bg(frame, INK)
    p = back((t - .1) / .55)
    if p > 0: put(frame, A['mark'], W / 2, 560 + 110 * (1 - max(.2, p)), min(1, p * 1.5), 'c', max(.2, p))
    word = HD('rafiq', 150, WHITE, dot=False)
    rv = eio((t - .45) / .7)
    if rv > 0:
        part = word.crop((0, 0, max(1, int(word.width * rv)), word.height))
        ww = word.width / SCALE + 44
        put(frame, part, W / 2 - ww / 2, 860)
        dp = back((t - 1.1) / .4)
        if dp > 0: dot_at(frame, W / 2 - ww / 2 + word.width / SCALE + 18, 860 + word.height / SCALE - 50, 15 * dp, GOLD)
    captions(frame, 0, t, 1130, dark=True, center=True, size=(46, 48), appear=1.0)

def s1(frame, t, x):
    bg(frame, SOFT)
    yb = captions(frame, 1, t, 200)
    o = ease((t - .5) / .9)
    put(frame, A['today'], W / 2, max(yb + 50, 640) + 300 * (1 - o), o, 'c')
    def sticker(txt, sub, fillc, tc, cx, cy, tt, rot):
        p = back(tt / .45)
        if p <= 0: return
        a = HD(txt, 48, tc, dot=False); b = BD(sub[0], 26, tc, 500); c = BD(sub[1], 26, tc, 500)
        w = max(a.width, b.width, c.width) / SCALE + 64; h = (a.height + b.height + c.height) / SCALE + 34
        im = card(w, h, 28, fillc, None, True).copy()
        im.alpha_composite(a, (S(72), S(56))); im.alpha_composite(b, (S(72), S(52) + a.height)); im.alpha_composite(c, (S(72), S(48) + a.height + b.height))
        im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
        put(frame, im, cx, cy, min(1, p * 1.5), 'c', max(.3, p))
    sticker('10.0 JOD', ('safe to spend today', 'آمن تصرفوه اليوم'), GOLD + (255,), INK, W / 2 + 150, 1160, t - x['en_s'] - 1.4, -4)

def s2(frame, t, x):
    bg(frame, SOFT); progress(frame, 1, t)
    yb = captions(frame, 2, t, 270)
    url = 'oshakkman.github.io/Rafiq-by-OOS'
    o = ease((t - .5) / .5); pw, ph = 860, 128; top = max(yb + 80, 860) + 40 * (1 - o)
    put(frame, card(pw, ph, 64, WHITE, LINE, True), W / 2, top - 40, o, 'c')
    if o > 0:
        put(frame, compass(70), W / 2 - pw / 2 + 30, top + 29, o)
        n = int(len(url) * max(0, min(1, (t - x['en_s']) / max(1.2, x['en_e'] - x['en_s']))))
        s = url[:n]; cx = W / 2 - pw / 2 + 120
        if s:
            ti = text_img(s, 'ReadexPro', 500, 38, INK)
            put(frame, ti, cx, top + 37, o); cx += ti.width / SCALE
        if int(t * 2.4) % 2 == 0 or t < x['en_e']: rrect(frame, (cx + 2, top + 40, cx + 6, top + 92), 1, OCEAN)
    o2 = ease((t - x['ar_s'] + .2) / .5)
    put(frame, BD('or scan this code', 32, MUTED, 400), W / 2 - 16, top + 190, o2, 'r'); put(frame, BD('أو امسحوا هالكود', 32, MUTED, 400), W / 2 + 16, top + 186, o2, 'l')
    put(frame, card(290, 290, 26, WHITE, LINE, True), W / 2, top + 260 + 30 * (1 - o2) - 40, o2, 'c')
    put(frame, A['qr'], W / 2, top + 270 + 30 * (1 - o2), o2, 'c')

def s3(frame, t, x):
    bg(frame, SOFT); progress(frame, 2, t)
    yb = captions(frame, 3, t, 270)
    base = max(yb + 80, 760); T0 = x['en_s']
    o = back((t - T0 + .2) / .45)
    put(frame, card(180, 180, 46, WHITE, LINE, True), W / 2, base - 40, min(1, o * 1.4), 'c', max(.3, o))
    if o > .3: put(frame, share_glyph(116, OCEAN), W / 2, base + 30, min(1, o), 'c')
    ripple(frame, W / 2, base + 90, t - T0 - .5, OCEAN)
    a1 = ease((t - T0 - .9) / .35)
    if a1 > 0: line(frame, [(W / 2, base + 205), (W / 2, base + 205 + 60 * a1)], (190, 184, 172), 6)
    o2 = ease((t - T0 - 1.1) / .45); rw, rh = 800, 120; top = base + 290 + 30 * (1 - o2)
    put(frame, card(rw, rh, 30, WHITE, LINE, True), W / 2, top - 40, o2, 'c')
    if o2 > 0:
        put(frame, BD('Add to Home Screen', 40, INK, 500), W / 2 - rw / 2 + 40, top + 32, o2)
        put(frame, plus_box(64), W / 2 + rw / 2 - 100, top + 28, o2)
    ripple(frame, W / 2, top + 60, t - T0 - 1.9)
    a2 = ease((t - T0 - 2.3) / .35)
    if a2 > 0: line(frame, [(W / 2, top + 150), (W / 2, top + 150 + 60 * a2)], (190, 184, 172), 6)
    o3 = back((t - x['ar_s'] + .1) / .5)
    if o3 > 0:
        put(frame, A['mark_icon'], W / 2, top + 240, min(1, o3 * 1.4), 'c', max(.2, o3))
        put(frame, BD('RAFIQ', 34, INK, 600), W / 2, top + 455, ease((t - x['ar_s'] - .2) / .4), 'c')

ROWS = [('Cash now', 'المصاري اللي معكم', '420 JOD'), ('Salary', 'الراتب', '650 JOD'), ('Payday', 'يوم الراتب', 'the 25th'), ('Debts', 'الديون', 'car loan')]

def s4(frame, t, x):
    bg(frame, SOFT); progress(frame, 3, t)
    yb = captions(frame, 4, t, 270)
    cw, rowh = 860, 170; top = max(yb + 90, 820)
    o = ease((t - .45) / .5)
    put(frame, card(cw, rowh * 4 + 40, 40, WHITE, LINE, True), W / 2, top + 40 * (1 - o) - 40, o, 'c')
    span = max(2.4, x['ar_e'] - x['en_s'])
    for i, (k, ka, v) in enumerate(ROWS):
        st = x['en_s'] + i * span / 4.4
        oi = ease((t - st) / .4); y = top + 20 + i * rowh + 20 * (1 - oi)
        if oi <= 0: continue
        if i: rrect(frame, (W / 2 - cw / 2 + 40, top + 20 + i * rowh, W / 2 + cw / 2 - 40, top + 22 + i * rowh), 1, PALE)
        put(frame, BD(k, 38, INK, 500), W / 2 - cw / 2 + 50, y + 34, oi)
        put(frame, BD(ka, 28, MUTED, 400), W / 2 - cw / 2 + 50, y + 88, oi)
        put(frame, HD(v, 44, INK, dot=False), W / 2 + cw / 2 - 50, y + 52, oi, 'r')
        ck = back((t - st - .3) / .35)
        if ck > 0: dot_at(frame, W / 2 - cw / 2 + 24, y + 62, 10 * ck, GOLD)

def s5(frame, t, x):
    bg(frame, SOFT); progress(frame, 4, t)
    yb = captions(frame, 5, t, 270)
    o = ease((t - .4) / .8)
    put(frame, A['today'], W / 2 - 90, max(yb + 60, 740) + 300 * (1 - o), o, 'c')
    def sticker(txt, sub, fillc, tc, cx, cy, tt, rot):
        p = back(tt / .45)
        if p <= 0: return
        a = HD(txt, 46, tc, dot=False); b = BD(sub[0], 26, tc, 500); c = BD(sub[1], 26, tc, 500)
        w = max(a.width, b.width, c.width) / SCALE + 64; h = (a.height + b.height + c.height) / SCALE + 34
        im = card(w, h, 28, fillc, None, True).copy()
        im.alpha_composite(a, (S(72), S(56))); im.alpha_composite(b, (S(72), S(52) + a.height)); im.alpha_composite(c, (S(72), S(48) + a.height + b.height))
        im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
        put(frame, im, cx, cy, min(1, p * 1.5), 'c', max(.3, p))
    sticker('10.0 JOD', ('safe to spend today', 'آمن تصرفوه اليوم'), GOLD + (255,), INK, W - 300, 1000, t - x['en_s'] - .3, -4)
    sticker('On track', ('you reach payday', 'بتوصلوا للراتب'), WHITE + (255,), INK, W - 280, 1300, t - x['ar_s'] - .2, 3)

def s6(frame, t, x):
    bg(frame, INK)
    words = [('Free', 'مجاني', x['en_s']), ('Private', 'خاص', x['en_s'] + .55), ('No sign-up', 'بدون تسجيل', x['en_s'] + 1.1)]
    for i, (e, a, st) in enumerate(words):
        o = ease((t - st + .15) / .45); col = WHITE if i < 2 else GOLD
        put(frame, HD(e + '.', 86, col, dot=False), W / 2, 330 + i * 230 + 40 * (1 - o), o, 'c')
        oa = ease((t - x['ar_s'] - i * .45 + .1) / .45)
        put(frame, HD(a, 60, (200, 200, 204) if i < 2 else GOLD, dot=False), W / 2, 445 + i * 230 + 30 * (1 - oa), oa, 'c')
    o = back((t - x['ar_e'] - .1) / .5)
    if o > 0:
        bw, bh = 600, 136
        im = card(bw, bh, 68, GOLD + (255,), None, False).copy()
        lab = HD('Open RAFIQ', 44, INK, dot=False); im.alpha_composite(lab, ((im.width - lab.width) // 2, (im.height - lab.height) // 2 + S(2)))
        put(frame, im, W / 2, 1100, min(1, o * 1.5), 'c', max(.3, o))
    o2 = ease((t - x['ar_e'] - .5) / .5)
    put(frame, BD('oshakkman.github.io/Rafiq-by-OOS', 34, (170, 170, 176), 400), W / 2, 1275, o2, 'c')
    o3 = ease((t - x['ar_e'] - .9) / .6)
    by = BD('brought to you by', 28, (150, 150, 156), 400)
    total = by.width / SCALE + 18 + A['logo'].width / SCALE
    put(frame, by, W / 2 - total / 2, 1606, o3); put(frame, A['logo'], W / 2 + total / 2, 1600, o3, 'r')

SCENES = [s0, s1, s2, s3, s4, s5, s6]
DARK = [True, False, False, False, False, False, True]
TR = .5

def render(tt):
    idx = max(i for i, x in enumerate(TL) if x['start'] <= tt)
    x = TL[idx]; fn = SCENES[idx]
    frame = Image.new('RGB', (RW, RH), SOFT)
    if idx > 0 and tt - x['start'] < TR:          # gold wipe from the bottom
        px = TL[idx - 1]; SCENES[idx - 1](frame, tt - px['start'], px)
        new = Image.new('RGB', (RW, RH), SOFT); fn(new, tt - x['start'], x)
        p = eio((tt - x['start']) / TR); top = int(RH * (1 - p))
        if top < RH:
            frame.paste(new.crop((0, top, RW, RH)), (0, top))
            if top > 0: ImageDraw.Draw(frame).rectangle((0, max(0, top - S(10)), RW, top), fill=GOLD)
        return frame
    fn(frame, tt - x['start'], x)
    return frame

def init():
    global A
    A = assets()

def frame_bytes(i):
    return render(i / FPS).tobytes()

# ---------- audio ----------
def decode(path, ch):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ac', str(ch), '-ar', str(SR), '-'], capture_output=True).stdout
    import numpy as np
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, ch).copy()

def mix(out_wav):
    import numpy as np
    n = int(DUR * SR) + SR
    music = decode(os.path.join(VID, 'music.mp3'), 2)
    while len(music) < n: music = np.concatenate([music, music])
    music = music[:n]
    dark = decode_filtered(os.path.join(VID, 'music.mp3'), n)
    voice = np.zeros((n, 1), np.float32)
    speak = np.zeros(n, np.float32)                 # 1 while someone speaks
    any_voice = False
    for k, x in enumerate(TL):
        for lang, s0_, s1_ in (('en', x['en_s'], x['en_e']), ('ar', x['ar_s'], x['ar_e'])):
            a, b = int((x['start'] + s0_) * SR), int((x['start'] + s1_) * SR)
            speak[max(0, a - int(.12 * SR)):b + int(.08 * SR)] = 1
            p = clip(lang, k)
            if p:
                any_voice = True
                v = decode(p, 1); voice[a:a + len(v)] += v[:n - a]
    # smooth the switch: about 0.35 s down, 0.6 s back up
    win = np.hanning(int(.45 * SR)); win /= win.sum()
    env = np.convolve(speak, win, mode='same')
    env = np.clip(env, 0, 1)
    duck = 0.20 if any_voice else 0.62             # how low the music sits under the voice
    gain = 1 - (1 - duck) * env
    m = music * (1 - env[:, None]) + dark * env[:, None]   # under the voice: softer, darker
    m *= gain[:, None]
    t = np.arange(n) / SR
    m *= np.clip(t / 1.2, 0, 1)[:, None]                    # fade in
    m *= np.clip((DUR - t) / 2.2, 0, 1)[:, None]            # fade out with the last frame
    mx = m * 0.55 + voice * 1.0
    mx = mx[:int(DUR * SR)]
    pk = np.abs(mx).max() or 1
    mx = mx / pk * 0.89
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', out_wav], input=mx.astype(np.float32).tobytes(), check=True)

def decode_filtered(path, n):
    import numpy as np
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-af', 'lowpass=f=1400,lowpass=f=1400,aecho=0.8:0.6:60:0.25',
                          '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True).stdout
    d = np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).copy()
    while len(d) < n: d = np.concatenate([d, d])
    return d[:n] * 1.15

# ---------- main ----------
if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == 'still':
        init(); render(float(sys.argv[2])).save(sys.argv[3] if len(sys.argv) > 3 else '/tmp/intro-still.png'); sys.exit()
    os.makedirs(VID, exist_ok=True)
    json.dump(dict(duration=DUR, scenes=TL), open(os.path.join(VID, 'intro-timing.json'), 'w'), indent=1)
    wav = '/tmp/rafiq-intro-mix.wav'; mix(wav)
    raw4k = '/tmp/rafiq-intro-4k-silent.mp4'
    enc = ['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{RW}x{RH}', '-r', str(FPS), '-i', '-',
           '-c:v', 'libx264', '-preset', 'medium', '-crf', '14', '-pix_fmt', 'yuv420p', raw4k]
    pr = subprocess.Popen(enc, stdin=subprocess.PIPE)
    with Pool(int(os.environ.get('JOBS', os.cpu_count() or 2)), initializer=init) as pool:
        for b in pool.imap(frame_bytes, range(int(DUR * FPS)), chunksize=4):
            pr.stdin.write(b)
    pr.stdin.close(); pr.wait()
    common = ['-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', '-shortest']
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', raw4k, '-i', wav, '-c:v', 'libx264', '-preset', 'slow', '-crf', '22',
                    '-profile:v', 'high', '-level', '5.2', '-pix_fmt', 'yuv420p', '-tune', 'animation', *common, os.path.join(VID, 'intro-4k.mp4')], check=True)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', raw4k, '-i', wav, '-vf', 'scale=1080:1920:flags=lanczos', '-c:v', 'libx264', '-preset', 'slow', '-crf', '21',
                    '-profile:v', 'high', '-level', '4.1', '-pix_fmt', 'yuv420p', '-tune', 'animation', *common, os.path.join(VID, 'intro.mp4')], check=True)
    init()
    Image.new('RGB', (1080, 1920), INK).save(os.path.join(VID, 'intro.jpg'), quality=85)             # first frame, so the start is seamless
    render(TL[1]['start'] + TL[1]['ar_e']).resize((1080, 1920), Image.LANCZOS).save(os.path.join(VID, 'intro-share.jpg'), quality=86)
    print('ok', round(DUR, 1), 's')
