# OOS community kit

Social content to build the OOS community before services launch.

**Start here:** `PLAYBOOK-EN.md` or `PLAYBOOK-AR.md` (plan, bios, hashtags, calendar, every caption).

| Folder / file | What it is |
|---|---|
| `out/posts/en`, `out/posts/ar` | 30 posts per language, 1080×1350 PNG. Carousels also have a LinkedIn PDF. |
| `out/reels/instagram-tiktok-shorts/<lang>` | 15 vertical reels per language, 1080×1920 (9:16). Instagram Reels, TikTok, YouTube Shorts. |
| `out/reels/linkedin/<lang>` | Same 15 reels, square 1080×1080 (1:1). Best fit for the LinkedIn and Facebook feed. |
| `out/reels/youtube-facebook/<lang>` | Same 15 reels, widescreen 1920×1080 (16:9), with the caption on the side. YouTube videos and Facebook. |
| `out/reels/youtube-facebook/OOS-15-systems-EN.mp4` / `-AR.mp4` | All 15 widescreen reels joined into one 2-minute YouTube video per language. |
| `out/reels/covers/<lang>` | A cover JPG per reel. |

Every video has an original tech-house music bed (made by `music.py`, no licence needed), mastered quietly at about -16 LUFS so platforms don't turn it down. You can still swap in a trending sound inside Instagram or TikTok.
| `out/profile` | Profile pictures, LinkedIn, YouTube, X and Facebook banners, Instagram highlight covers. |
| `captions.csv` | Every caption and hashtag set, for scheduling tools. |
| `content.js` | All the words. Edit here, then re-render. |
| `studio.html` | The design engine. |

## Re-render after editing words

1. From the repo root: `python3 -m http.server 8765`
2. In a second terminal: `node oos-community/render.js all` (or `posts`, `pdf`, `reels`, `assets`, `covers`, plus an id like `p05`)
3. `node oos-community/build-playbook.js`
