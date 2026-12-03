"""Find and add Wikimedia Commons photos (freely licensed only), self-hosted as WebP.

    python3 tools/commons_images.py search "mobile home tie down"        # list candidates with license and author
    python3 tools/commons_images.py add "File:Some photo.jpg" ...         # record credit + license, save public/assets/img/<slug>.webp

`add` writes data/commons_images.json (the key is the file name without "File:"), which build.py uses for
<!--IMG:<file name>|<caption>--> markers and article hero images. Commons rate-limits cloud IPs (HTTP 429):
this script backs off and retries, and asks for standard thumbnail sizes instead of originals.
Only licenses in ALLOWED are accepted; never guess a license.
"""
import html
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

from PIL import Image

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
DB = os.path.join(ROOT, 'data', 'commons_images.json')
IMG_DIR = os.path.join(ROOT, 'public', 'assets', 'img')
UA = 'MobileHomeInsuranceGuide/1.0 (https://github.com/mattriedl; mattriedl@users.noreply.github.com)'
ALLOWED = ('Public domain', 'CC0', 'CC BY', 'CC BY-SA')   # matched as prefixes, e.g. "CC BY-SA 4.0"


def api(params):
    params.update(format='json', maxlag='5')
    req = urllib.request.Request('https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode(params), headers={'User-Agent': UA})
    for i in range(8):
        time.sleep(3 + i * 20)
        try:
            return json.load(urllib.request.urlopen(req, timeout=40))
        except urllib.error.HTTPError as ex:
            if ex.code != 429:
                raise
            print(f'  Commons 429, waiting (try {i + 1}/8)', file=sys.stderr)
    raise SystemExit('Commons API kept returning 429; try again later.')


def clean(s):
    return html.unescape(re.sub(r'<[^>]+>', '', s or '')).strip()


def search(q):
    d = api(dict(action='query', generator='search', gsrsearch=q, gsrnamespace=6, gsrlimit=25, prop='imageinfo', iiprop='size|extmetadata|mime'))
    for p in d.get('query', {}).get('pages', {}).values():
        ii = p['imageinfo'][0]
        if ii.get('mime') not in ('image/jpeg', 'image/png', 'image/webp'):
            continue
        m = ii.get('extmetadata', {})
        lic = clean(m.get('LicenseShortName', {}).get('value'))
        ok = 'OK ' if lic.startswith(ALLOWED) else 'NO '
        print(f"{ok}{p['title']} | {ii['width']}x{ii['height']} | {lic} | {clean(m.get('Artist', {}).get('value'))[:50]}")


def download(url, raw):
    m = re.match(r'https://upload\.wikimedia\.org/wikipedia/commons/(\w)/(\w\w)/([^/?]+)$', url.split('?')[0])
    if m:   # originals are rate-limited hard; use a standard thumbnail width
        a, b, f = m.groups()
        url = f'https://upload.wikimedia.org/wikipedia/commons/thumb/{a}/{b}/{f}/960px-{f}'
    for i in range(8):
        time.sleep(5 + i * 25)
        subprocess.run(['curl', '-s', '-m', '60', '-A', UA, '-o', raw, url.split('?')[0]])
        try:
            Image.open(raw).load()
            return
        except Exception:
            print(f'  image download failed or rate-limited (try {i + 1}/8)', file=sys.stderr)
    raise SystemExit(f'Could not download {url}')


def add(titles):
    db = json.load(open(DB)) if os.path.exists(DB) else {}
    titles = [t if t.startswith('File:') else 'File:' + t for t in titles]
    d = api(dict(action='query', titles='|'.join(titles), prop='imageinfo', iiprop='url|size|extmetadata', iiurlwidth=1200))
    os.makedirs(IMG_DIR, exist_ok=True)
    for p in d['query']['pages'].values():
        if 'imageinfo' not in p:
            print('NOT FOUND:', p.get('title'))
            continue
        key = p['title'][5:]
        ii = p['imageinfo'][0]
        m = ii.get('extmetadata', {})
        lic = clean(m.get('LicenseShortName', {}).get('value'))
        if not lic.startswith(ALLOWED):
            print(f'SKIPPED (license "{lic}" not allowed): {key}')
            continue
        slug = re.sub(r'[^a-z0-9]+', '-', key.rsplit('.', 1)[0].lower()).strip('-')[:70]
        raw = os.path.join('/tmp', f'commons-{slug}.raw')
        download(ii.get('thumburl') or ii['url'], raw)
        im = Image.open(raw).convert('RGB')
        if im.height > im.width:   # portrait: crop to 4:3 around the middle
            h = round(im.width * 3 / 4)
            top = (im.height - h) // 2
            im = im.crop((0, top, im.width, top + h))
        if im.width > 1100:
            im = im.resize((1100, round(im.height * 1100 / im.width)), Image.LANCZOS)
        im.save(os.path.join(IMG_DIR, slug + '.webp'), 'WEBP', quality=76, method=6)
        db[key] = dict(src=f'/assets/img/{slug}.webp', w=im.width, h=im.height, page=ii['descriptionurl'],
                       artist=clean(m.get('Artist', {}).get('value')) or 'Unknown author', license=lic,
                       license_url=m.get('LicenseUrl', {}).get('value', ''), remote=ii.get('thumburl') or ii['url'])
        json.dump(db, open(DB, 'w'), indent=1)
        print(f'ADDED {key} -> /assets/img/{slug}.webp ({im.width}x{im.height}) | {db[key]["artist"]} | {lic}')


if __name__ == '__main__':
    if len(sys.argv) < 3 or sys.argv[1] not in ('search', 'add'):
        raise SystemExit(__doc__)
    search(' '.join(sys.argv[2:])) if sys.argv[1] == 'search' else add(sys.argv[2:])
