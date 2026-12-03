"""Blog article checks. Run after `python3 build.py`.

    python3 tools/blog_check.py <slug>     # one article
    python3 tools/blog_check.py --all      # every article

Last line: 'Problems: N'. Warnings don't count as problems but should be fixed when reasonable.
"""
import html
import json
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
ARTS = {a['slug']: a for a in json.load(open(os.path.join(ROOT, 'data', 'blog_articles.json')))}
IMAGES = json.load(open(os.path.join(ROOT, 'data', 'commons_images.json')))
YEAR = re.compile(r'\b(19|20)\d{2}\b')
REQUIRED = ['slug', 'title', 'seo_title', 'h1', 'description', 'excerpt', 'deck', 'date', 'category', 'keywords', 'image', 'caption', 'faq', 'sources', 'related']


def check(slug):
    probs, warns = [], []
    a = ARTS.get(slug)
    if not a:
        return [f'{slug}: not in data/blog_articles.json'], []
    for k in REQUIRED:
        if not a.get(k):
            probs.append(f'missing field "{k}"')
    src_path = os.path.join(ROOT, 'data', 'blog_content', slug + '.html')
    out_path = os.path.join(ROOT, 'public', 'blog', slug, 'index.html')
    if not os.path.exists(src_path):
        return probs + ['missing body data/blog_content/<slug>.html'], warns
    if not os.path.exists(out_path):
        return probs + ['page not built (run python3 build.py)'], warns
    src = open(src_path).read()
    page = open(out_path).read()
    text = html.unescape(re.sub(r'<[^>]+>', ' ', src))
    words = len(text.split())
    if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', slug):
        probs.append('slug must be lowercase words joined by hyphens')
    if len(a.get('seo_title', '')) > 60:
        probs.append(f'seo_title {len(a["seo_title"])} chars (max 60)')
    if not 140 <= len(a.get('description', '')) <= 160:
        probs.append(f'description {len(a.get("description", ""))} chars (need 140-160)')
    for f in ('slug', 'seo_title', 'h1', 'description'):
        if YEAR.search(str(a.get(f, ''))):
            probs.append(f'year in {f} (keep it evergreen)')
    if YEAR.search(' '.join(a.get('keywords', []))):
        probs.append('year in keywords')
    if not 1500 <= words <= 3200:
        (probs if words < 1200 else warns).append(f'{words} words (target 1,800-3,000)')
    if '<h1' in src or '<html' in src or '<head' in src:
        probs.append('body must be a fragment without <h1>, <html> or <head>')
    h2s = re.findall(r'<h2([^>]*)>(.*?)</h2>', src, re.S)
    if len(h2s) < 5:
        probs.append(f'only {len(h2s)} <h2> sections (need 5+)')
    for attrs, h in h2s:
        if 'id="' not in attrs:
            probs.append(f'<h2> without id: {h[:50]}')
    norm = lambda t: re.sub(r'[\s\-\u2010-\u2014]+', ' ', t.lower())   # ignore hyphens: "tie-downs" == "tie downs"
    kw = norm(a.get('keywords', [''])[0])
    first100 = norm(' '.join(text.split()[:100]))
    if kw and kw not in first100:
        warns.append(f'primary keyword "{kw}" not in the first 100 words')
    if kw and not any(kw in norm(html.unescape(re.sub('<[^>]+>', '', h))) for _, h in h2s):
        warns.append('primary keyword not in any <h2>')
    if '<table' not in src:
        warns.append('no comparison table')
    internal = set(re.findall(r'href="(/[^"#]*)', src))
    if len(internal) < 6:
        probs.append(f'{len(internal)} internal links in the body (need 6+)')
    if not any(l.startswith('/states/') for l in internal):
        warns.append('no link to a state page')
    external = set(re.findall(r'href="(https?://[^"]+)', src)) | {u for _, u in a.get('sources', [])}
    if len(external) < 3:
        probs.append(f'{len(external)} external sources (need 3+)')
    if len(a.get('faq', [])) < 4:
        probs.append(f'{len(a.get("faq", []))} FAQ questions (need 4-8)')
    markers = re.findall(r'<!--IMG:([^|>]+)\|', src)
    if len(markers) < 2:
        probs.append(f'{len(markers)} in-article photos (need 2+)')
    for k in markers + [a.get('image', '')]:
        if k and k.strip() not in IMAGES:
            probs.append(f'photo not in data/commons_images.json (run tools/commons_images.py add): {k}')
    if '<!--IMG' in page:
        probs.append('unresolved <!--IMG marker in the built page')
    for r in a.get('related', []):
        if not os.path.exists(os.path.join(ROOT, 'public', r.strip('/'), 'index.html')):
            probs.append(f'related page does not exist: {r}')
    return probs, warns


slugs = list(ARTS) if '--all' in sys.argv else sys.argv[1:]
if not slugs:
    raise SystemExit(__doc__)
total = 0
for s in slugs:
    p, w = check(s)
    total += len(p)
    print(f'{s}: {len(p)} problems, {len(w)} warnings')
    for x in p:
        print('  PROBLEM', x)
    for x in w:
        print('  warning', x)
print(f'Problems: {total}')
sys.exit(1 if total else 0)
