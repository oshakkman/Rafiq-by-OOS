// Renders the OOS community kit from studio.html + content.js.
// Needs a static server at the repo root:  python3 -m http.server 8765
// Usage:  node oos-community/render.js [posts|pdf|reels|assets|all] [id filter]
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const fs = require('fs'), path = require('path');
const ROOT = __dirname, OUT = path.join(ROOT, 'out');
const BASE = 'http://localhost:8765/oos-community/studio.html';
global.window = {}; require('./content.js'); const C = window.CONTENT;
const what = process.argv[2] || 'all', only = process.argv[3];
const pad = n => String(n).padStart(2, '0');
const mk = d => fs.mkdirSync(d, { recursive: true });

async function pool(items, n, fn) { let i = 0; await Promise.all([...Array(n)].map(async () => { while (i < items.length) await fn(items[i++]); })); }
async function open(browser, q, w, h) {
  const p = await browser.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
  await p.goto(`${BASE}?${q}`); await p.waitForSelector('body[data-ready]'); await p.waitForTimeout(150); return p;
}
const postDir = (p, lang) => path.join(OUT, 'posts', lang, `${p.id.slice(1)}-${p.slug}`);

async function posts(b) {
  const jobs = [];
  for (const p of C.posts) if (!only || p.id === only) for (const lang of ['en', 'ar']) p[lang].forEach((_, n) => jobs.push([p, lang, n]));
  await pool(jobs, 6, async ([p, lang, n]) => {
    const d = postDir(p, lang); mk(d);
    const pg = await open(b, `kind=post&id=${p.id}&lang=${lang}&n=${n}`, 1080, 1350);
    await pg.screenshot({ path: path.join(d, `${pad(n + 1)}.png`) }); await pg.close();
  });
  console.log('posts', jobs.length);
}
async function pdfs(b) {
  for (const p of C.posts) if ((!only || p.id === only) && p.en.length > 1) for (const lang of ['en', 'ar']) {
    const d = postDir(p, lang), files = fs.readdirSync(d).filter(f => f.endsWith('.png')).sort();
    const html = `<style>@page{size:1080px 1350px;margin:0}body{margin:0}img{display:block;width:1080px;height:1350px;page-break-after:always}</style>` +
      files.map(f => `<img src="data:image/png;base64,${fs.readFileSync(path.join(d, f)).toString('base64')}">`).join('');
    const pg = await b.newPage(); await pg.setContent(html);
    await pg.pdf({ path: path.join(d, `LinkedIn-${p.id.slice(1)}-${p.slug}-${lang.toUpperCase()}.pdf`), width: '1080px', height: '1350px', printBackground: true });
    await pg.close();
  }
  console.log('pdfs done');
}
const FMTS = { '9x16': ['instagram-tiktok-shorts', 1080, 1920], '1x1': ['linkedin', 1080, 1080], '16x9': ['youtube-facebook', 1920, 1080] };
const MOOD = { r01: 'deep', r02: 'drive', r03: 'deep', r04: 'bright', r05: 'drive', r06: 'drive', r07: 'bright', r08: 'launch', r09: 'bright', r10: 'launch', r11: 'drive', r12: 'deep', r13: 'drive', r14: 'bright', r15: 'launch' };
function music(r) { // original track per reel, cached in .music/ (not committed)
  const d = path.join(ROOT, '.music'); mk(d); const f = path.join(d, `${r.id}.wav`);
  if (!fs.existsSync(f)) require('child_process').execFileSync('python3', [path.join(ROOT, 'music.py'), f, String(r.dur), MOOD[r.id], String(r.dur - 1.3), String(C.reels.indexOf(r) + 3)]);
  return f;
}
async function reel(b, r, lang, fmt) {
  const [folder, W, H] = FMTS[fmt], d = path.join(OUT, 'reels', folder, lang); mk(d);
  const file = path.join(d, `${r.id}-${r.slug}.mp4`), FPS = 30, N = r.dur * FPS;
  const pg = await open(b, `kind=reel&id=${r.id}&lang=${lang}&fmt=${fmt}`, W, H);
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-i', '-',
    '-i', music(r), '-filter:a', 'loudnorm=I=-16:TP=-1.5:LRA=7', '-ar', '48000', '-shortest', '-c:v', 'libx264', '-preset', 'medium', '-crf', '18',
    '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', file]);
  for (let i = 0; i < N; i++) {
    await pg.evaluate(t => window.STUDIO.seek(t), i / FPS);
    const buf = await pg.screenshot({ type: 'jpeg', quality: 92 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await pg.close();
  console.log('reel', fmt, lang, r.id);
}
async function reels(b) {
  const jobs = []; for (const fmt of (process.env.FMTS || '9x16,1x1,16x9').split(','))
    for (const r of C.reels) if (!only || r.id === only) for (const lang of (process.env.LANGS || 'en,ar').split(',')) jobs.push([r, lang, fmt]);
  C.reels.forEach(music);
  await pool(jobs, 4, ([r, lang, fmt]) => reel(b, r, lang, fmt));
  // one long YouTube video per language: all 15 widescreen reels back to back
  if (!only) for (const lang of ['en', 'ar']) {
    const d = path.join(OUT, 'reels', 'youtube-facebook', lang), list = path.join(d, 'list.txt');
    if (!fs.existsSync(d)) continue;
    fs.writeFileSync(list, C.reels.map(r => `file '${r.id}-${r.slug}.mp4'`).join('\n'));
    require('child_process').execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', list, '-c', 'copy', '-movflags', '+faststart', path.join(OUT, 'reels', 'youtube-facebook', `OOS-15-systems-${lang.toUpperCase()}.mp4`)]);
    fs.unlinkSync(list);
  }
}
async function covers(b) { // reel cover frames (for the grid) at 1080x1920
  for (const r of C.reels) if (!only || r.id === only) for (const lang of ['en', 'ar']) {
    const d = path.join(OUT, 'reels', 'covers', lang); mk(d);
    const pg = await open(b, `kind=reel&id=${r.id}&lang=${lang}&t=${r.dur - 2.6}`, 1080, 1920);
    await pg.screenshot({ path: path.join(d, `${r.id}-${r.slug}-cover.jpg`), type: 'jpeg', quality: 92 }); await pg.close();
  }
}
const ASSETS = [
  ['avatar', 1080, 1080, 'profile-picture-ink.png'], ['avatar-gold', 1080, 1080, 'profile-picture-gold.png'],
  ['li-banner', 1584, 396, 'linkedin-banner-1584x396.png'], ['yt-banner', 2560, 1440, 'youtube-banner-2560x1440.png'],
  ['x-banner', 1500, 500, 'x-header-1500x500.png'], ['fb-cover', 1640, 624, 'facebook-cover-1640x624.png'],
];
async function assets(b) {
  const d = path.join(OUT, 'profile'); mk(d);
  for (const [id, w, h, f] of ASSETS) { const pg = await open(b, `kind=asset&id=${id}`, w, h); await pg.screenshot({ path: path.join(d, f) }); await pg.close(); }
  const names = ['start-here', 'systems-101', 'steal-this', 'ask', 'built-by-oos', 'notes'];
  for (const lang of ['en', 'ar']) for (let i = 1; i <= 6; i++) {
    const pg = await open(b, `kind=asset&id=hl-${i}&lang=${lang}`, 1080, 1920);
    mk(path.join(d, 'highlights')); await pg.screenshot({ path: path.join(d, 'highlights', `${i}-${names[i - 1]}-${lang}.png`) }); await pg.close();
  }
  console.log('assets done');
}
(async () => {
  const b = await chromium.launch();
  if (what === 'posts' || what === 'all') await posts(b);
  if (what === 'pdf' || what === 'all') await pdfs(b);
  if (what === 'assets' || what === 'all') await assets(b);
  if (what === 'covers' || what === 'all') await covers(b);
  if (what === 'reels' || what === 'all') await reels(b);
  await b.close();
})();
