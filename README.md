# Flikked by Flokk — website

Static site (HTML + GSAP + Lenis + Three.js). No build step. Hosted on Cloudflare Pages.

## Structure
- `index.html` — the whole site.
- `data/photos.json` — every photo and where it appears (hero, zoom, series, contact, circled frames).
- `photos/full/` — originals (up to 2000px). `photos/web/` 1600px WebP. `photos/thumb/` 640px WebP.
- `scripts/build_photos.py` — generates web/thumb versions and registers new photos.

## Add new photos
1. Put the new files in `photos/full/`.
2. `python3 scripts/build_photos.py` (needs `pip install pillow`).
3. Edit titles/categories or featured spots in `data/photos.json`.
4. Commit and deploy.

## Preview locally
`python3 -m http.server 8000` → http://localhost:8000

## Deploy
`git add -A && git commit -m "update" && git push`
`npx wrangler@latest pages deploy . --project-name=flikkedbyflokk --commit-dirty=true`
