# trade-business-insurance-guides

Static site for **Trade Insurance Guide** (planned domain: tradeinsuranceguide.com, not yet registered): plain-English business insurance guides for contractors, tradespeople and owner-operators. Built to earn AdSense revenue once established. See `SITE_PLAN.md` for the keyword map.

## Build
```
python3 build.py          # writes every page, 404.html, sitemap.xml and robots.txt into public/
python3 tools/check.py    # links, anchors, title <70 chars, description 150-160 chars, one H1, no years in titles, TOC + FAQ present
```
Content lives in `content/` as Python dicts:
- `content/common.py` - every published figure and source link, defined once; photo slots (`IMG`)
- `content/guides.py` - coverage basics, contractor, workers' comp, truck and cost guides
- `content/trades.py` - one entry per trade and the trade page template
- `content/pages.py` - home, directories, about, editorial policy, disclaimer, contact, privacy

Blog: metadata in `data/blog_articles.json`, bodies in `data/blog_content/<slug>.html`, rules in `docs/blog/WRITING-GUIDE.md`, topic backlog in `docs/blog/topics.md`. Check an article with `python3 tools/blog_check.py <slug>`; add photos with `python3 tools/commons_images.py search|add`.

Each page keeps its last-modified date until its content changes (`data/lastmod.json`). Photos are from Wikimedia Commons, self-hosted as WebP in `public/assets/img/`, with credits in `data/commons_images.json`.

## Preview / deploy
`wrangler.jsonc` publishes `public/` as static files on Cloudflare Workers (worker `trade-insurance-guide`). Connect the repo to Cloudflare Workers Builds so every push to `main` deploys.

## Before launch
- Register the domain; update `BASE_URL` / `CONTACT_EMAIL` in `build.py` and `EMAIL` in `content/pages.py` if it changes.
- Set `GTM_ID` / `ANALYTICS_ID` in `build.py`; after AdSense approval set `ADSENSE_CLIENT` and add `public/ads.txt`.
