# OOS community kit

Social content to build the OOS community before services launch.

**Start here:** `PLAYBOOK-EN.md` or `PLAYBOOK-AR.md` (plan, bios, hashtags, calendar, every caption).

| Folder / file | What it is |
|---|---|
| `out/posts/en`, `out/posts/ar` | 30 posts per language, 1080×1350 PNG. Carousels also have a LinkedIn PDF. |
| `out/reels/en`, `out/reels/ar` | 15 reels per language, 1080×1920 MP4, 8–10 s, silent track (add audio in the app), plus a cover JPG. |
| `out/profile` | Profile pictures, LinkedIn, YouTube, X and Facebook banners, Instagram highlight covers. |
| `captions.csv` | Every caption and hashtag set, for scheduling tools. |
| `content.js` | All the words. Edit here, then re-render. |
| `studio.html` | The design engine. |

## Re-render after editing words

1. From the repo root: `python3 -m http.server 8765`
2. In a second terminal: `node oos-community/render.js all` (or `posts`, `pdf`, `reels`, `assets`, `covers`, plus an id like `p05`)
3. `node oos-community/build-playbook.js`
