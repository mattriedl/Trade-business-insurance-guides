"""Trade Insurance Guide - static site generator.

Writes every page into public/ (plus sitemap.xml and robots.txt). Cloudflare Workers Builds publishes public/
on every push to main (see wrangler.jsonc). Page content lives in content/*.py as plain Python dicts.

    python3 build.py            # build the site
    python3 tools/check.py      # links, titles, descriptions, headings
"""
import hashlib
import html
import json
import os
import re
import shutil
from datetime import date

from content import guides, pages, trades

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, 'public')

SITE_NAME = 'Trade Insurance Guide'
BASE_URL = 'https://tradeinsuranceguide.com'   # planned domain, not yet registered
CONTACT_EMAIL = 'contact@tradeinsuranceguide.com'
ANALYTICS_ID = ''     # GA4 measurement ID, e.g. G-XXXXXXX. Empty = no analytics tag.
GTM_ID = ''           # Google Tag Manager container ID, e.g. GTM-XXXXXXX
ADSENSE_CLIENT = ''   # ca-pub-XXXXXXXXXXXXXXXX once AdSense is approved. Empty = ad slots render nothing.
INDEXNOW_KEY = '06a263fa60b6429a8f5b826dde17a3c0'   # served at /<key>.txt so search engines accept IndexNow submissions
TODAY = date.today().isoformat()
# Each page keeps its last-modified date until its content changes (data/lastmod.json), so the sitemap
# and 'Updated' lines only move when a page really changes.
LASTMOD_ISO, LASTMOD_HUMAN = '__LASTMOD_ISO__', '__LASTMOD_HUMAN__'
LASTMOD_FILE = os.path.join(ROOT, 'data', 'lastmod.json')
LASTMOD = json.load(open(LASTMOD_FILE)) if os.path.exists(LASTMOD_FILE) else {}
PAGE_DATES = {}

IMAGES = json.load(open(os.path.join(ROOT, 'data', 'commons_images.json')))
DEFAULT_IMAGE = 'hero'   # key in data/commons_images.json used for social cards


def e(s):
    # unescape first so content may use either plain text or HTML entities without double-escaping
    return html.escape(html.unescape(str(s)), quote=True)


def strip_tags(h):
    return html.unescape(re.sub(r'<[^>]+>', '', h))


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, separators=(',', ':')) + '</script>'


# ------------------------------------------------------------------ design
CSS = """
:root{--ink:#22262b;--mu:#5d656d;--navy:#24292f;--navy2:#16191d;--link:#0b6e78;--accent:#d35a14;--accent2:#fdebdc;
--paper:#f7f6f2;--card:#fff;--line:#e2ded5;--soft:#f1ede4;--ok:#2d6a46;--warn:#8a5a00;--r:6px;
--serif:"Archivo",system-ui,-apple-system,"Segoe UI",sans-serif;--sans:"Source Sans 3",system-ui,-apple-system,"Segoe UI",sans-serif}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{background:var(--paper);color:var(--ink);font-family:var(--sans);font-size:18px;line-height:1.65}
a{color:var(--link);text-underline-offset:2px}a:hover{color:var(--accent)}
img{max-width:100%;height:auto;display:block}
.wrap{max-width:1140px;margin:0 auto;padding:0 20px}
.skip{position:absolute;left:-9999px}.skip:focus{left:12px;top:12px;background:#fff;padding:8px 12px;z-index:9}
/* header */
.top{background:var(--navy);color:#fff;border-bottom:3px solid var(--accent)}
.top .wrap{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:64px;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:10px;color:#fff;text-decoration:none;font-family:var(--serif);font-weight:700;font-size:1.22rem;letter-spacing:-.01em}
.brand svg{flex:none}.brand:hover{color:#fff}
.nav{display:flex;gap:4px;flex-wrap:wrap}
.nav a{color:#dfe9f1;text-decoration:none;font-weight:600;font-size:.95rem;padding:8px 12px;border-radius:6px}
.nav a:hover,.nav a[aria-current]{background:rgba(255,255,255,.1);color:#fff}
/* hero */
.hero{background:linear-gradient(180deg,var(--navy) 0,var(--navy2) 100%);color:#fff;padding:56px 0 64px;border-bottom:6px solid var(--accent)}
.hero .grid{display:grid;grid-template-columns:1.15fr .85fr;gap:44px;align-items:center}
.eyebrow{font-weight:700;font-size:.8rem;letter-spacing:.12em;text-transform:uppercase;color:#f5a46b}
.hero h1{font-family:var(--serif);font-size:2.6rem;line-height:1.15;margin:12px 0 16px;letter-spacing:-.015em}
.hero p.lead{font-size:1.15rem;color:#d6e2eb;max-width:600px}
.hero figure{border-radius:14px;overflow:hidden;box-shadow:0 18px 50px rgba(0,0,0,.35)}
.hero figcaption{background:rgba(0,0,0,.35);color:#c9d6df;font-size:.75rem;padding:6px 10px}
.hero figcaption a{color:#c9d6df}
.btns{display:flex;gap:12px;flex-wrap:wrap;margin-top:26px}
.btn{display:inline-block;background:var(--accent);color:#fff;text-decoration:none;font-weight:700;padding:13px 22px;border-radius:8px}
.btn:hover{background:#9b4313;color:#fff}
.btn.ghost{background:transparent;border:2px solid rgba(255,255,255,.45)}.btn.ghost:hover{border-color:#fff;background:rgba(255,255,255,.08)}
/* article */
.crumbs{font-size:.88rem;color:var(--mu);padding:18px 0 0}.crumbs a{color:var(--mu)}
.page{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:48px;padding:10px 0 60px}
.page.full{grid-template-columns:minmax(0,1fr)}
article{min-width:0}
article h1{font-family:var(--serif);font-size:2.35rem;line-height:1.18;letter-spacing:-.015em;color:var(--navy2);margin:14px 0 12px}
.deck{font-size:1.18rem;color:#3d4a52;margin-bottom:16px}
.byline{font-size:.9rem;color:var(--mu);border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:10px 0;margin:18px 0 22px;display:flex;flex-wrap:wrap;gap:6px 18px}
.byline b{color:var(--ink)}
article h2{font-family:var(--serif);font-size:1.6rem;line-height:1.25;color:var(--navy2);margin:42px 0 12px;scroll-margin-top:16px}
article h3{font-size:1.15rem;color:var(--navy);margin:26px 0 8px}
article p{margin:0 0 16px}
article ul,article ol{margin:0 0 18px 1.3em}article li{margin:6px 0}
article figure{margin:26px 0;border-radius:var(--r);overflow:hidden;background:var(--card);border:1px solid var(--line)}
article figcaption,.credit{font-size:.8rem;color:var(--mu);padding:8px 12px}
.note{background:var(--soft);border-left:4px solid var(--accent);border-radius:0 var(--r) var(--r) 0;padding:16px 20px;margin:22px 0;font-size:.97rem}
.note.blue{border-left-color:var(--link);background:#eef4f8}
.note p:last-child{margin:0}
.disclaim{font-size:.88rem;color:#4a565e;background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:12px 16px;margin:0 0 24px}
.toc{background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:18px 22px;margin:8px 0 26px}
.toc b{font-family:var(--serif);font-size:1.05rem;color:var(--navy2)}
.toc ol{margin:10px 0 0 1.2em;columns:2;column-gap:36px;font-size:.96rem}.toc li{margin:4px 0;break-inside:avoid}
.toc a{text-decoration:none}.toc a:hover{text-decoration:underline}
table{width:100%;border-collapse:collapse;margin:16px 0 24px;font-size:.95rem;background:#fff;border:1px solid var(--line);border-radius:var(--r);overflow:hidden}
th,td{text-align:left;padding:10px 14px;border-bottom:1px solid var(--line);vertical-align:top}
th{background:var(--soft);color:var(--navy2);font-weight:700}
tr:last-child td{border-bottom:0}
.tablewrap{overflow-x:auto}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px;margin:18px 0 26px}
.fact{background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:14px 16px}
.fact b{display:block;font-family:var(--serif);font-size:1.5rem;color:var(--navy);line-height:1.2}
.fact span{font-size:.85rem;color:var(--mu)}
.faq details{background:#fff;border:1px solid var(--line);border-radius:var(--r);margin:10px 0;padding:0 18px}
.faq summary{cursor:pointer;font-weight:700;padding:14px 0;color:var(--navy2);list-style:none}
.faq summary::-webkit-details-marker{display:none}
.faq summary:after{content:"+";float:right;color:var(--accent);font-size:1.3rem;line-height:1}
.faq details[open] summary:after{content:"\\2212"}
.faq details p{padding:0 0 14px}
.sources{font-size:.9rem}.sources li{margin:4px 0}
.related{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;margin:14px 0}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:16px;margin:18px 0 8px}
a.card{display:block;background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:18px;text-decoration:none;color:var(--ink);transition:transform .15s,box-shadow .15s}
a.card:hover{transform:translateY(-2px);box-shadow:0 8px 22px rgba(22,59,87,.12);color:var(--ink)}
a.card h3{font-family:var(--serif);font-size:1.12rem;color:var(--navy2);margin:0 0 6px}
a.card p{font-size:.92rem;color:var(--mu);margin:0}
a.card .go{display:block;margin-top:10px;font-weight:700;font-size:.9rem;color:var(--accent)}
.states{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:8px;margin:14px 0 20px}
.states a,.states span{display:block;background:#fff;border:1px solid var(--line);border-radius:8px;padding:9px 12px;text-decoration:none;font-weight:600;font-size:.95rem}
.states span{color:#9aa3a9;font-weight:400}
.states a:hover{border-color:var(--link)}
/* sidebar */
aside .box{background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:18px;margin-bottom:18px}
aside h4{font-family:var(--serif);font-size:1.05rem;color:var(--navy2);margin-bottom:8px}
aside ul{list-style:none}aside li{margin:6px 0;font-size:.94rem}aside li a{text-decoration:none}aside li a:hover{text-decoration:underline}
aside .sticky{position:sticky;top:16px}
.ad{margin:26px 0;min-height:0}
/* home sections */
.band{padding:52px 0}.band.alt{background:#fff;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.band h2{font-family:var(--serif);font-size:1.9rem;color:var(--navy2);margin-bottom:8px;letter-spacing:-.01em}
.band .sub{color:var(--mu);max-width:720px;margin-bottom:10px}
.split{display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:start}
.checks{list-style:none;margin:14px 0 0}.checks li{padding:8px 0 8px 30px;position:relative;border-bottom:1px dashed var(--line)}
.checks li:before{content:"";position:absolute;left:4px;top:15px;width:12px;height:7px;border-left:3px solid var(--ok);border-bottom:3px solid var(--ok);transform:rotate(-45deg)}
/* footer */
footer{background:var(--navy2);color:#b9c8d3;font-size:.92rem;padding:44px 0 30px}
footer .cols{display:grid;grid-template-columns:1.4fr 1fr 1fr 1fr;gap:30px}
footer h5{color:#fff;font-size:.95rem;margin-bottom:10px}
footer ul{list-style:none}footer li{margin:5px 0}footer a{color:#d4e0e8;text-decoration:none}footer a:hover{color:#fff;text-decoration:underline}
footer .legal{border-top:1px solid rgba(255,255,255,.12);margin-top:30px;padding-top:18px;font-size:.84rem;color:#94a7b5}
@media (max-width:960px){.page{grid-template-columns:minmax(0,1fr)}aside{display:none}.hero .grid,.split{grid-template-columns:1fr}footer .cols{grid-template-columns:1fr 1fr}}
@media (max-width:600px){body{font-size:17px}.hero{padding:36px 0 44px}.hero h1{font-size:2rem}article h1{font-size:1.85rem}article h2{font-size:1.38rem}.toc ol{columns:1}footer .cols{grid-template-columns:1fr}.wrap{padding:0 16px}}
"""

LOGO = ('<svg width="30" height="30" viewBox="0 0 32 32" aria-hidden="true">'
        '<path d="M6 21a10 10 0 0 1 20 0z" fill="#d35a14"/><rect x="14" y="8" width="4" height="8" rx="1.5" fill="#f5a46b"/>'
        '<rect x="3" y="21" width="26" height="4" rx="2" fill="#fff"/></svg>')

NAV = [('Trades', '/trades/'), ('Trucks', '/trucks/'), ('Contractors', '/contractors/'), ('Coverage', '/insurance-basics/'), ('Blog', '/blog/')]


def head(title, desc, path, extra='', og_type='article', image=None):
    url = BASE_URL + path
    pick = image if image in IMAGES else DEFAULT_IMAGE
    img = BASE_URL + IMAGES[pick]['src'] if pick in IMAGES else BASE_URL + '/assets/favicon.svg'
    tags = ''
    if GTM_ID:
        tags += ("<script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':new Date().getTime(),event:'gtm.js'});"
                 "var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;"
                 f"j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','{GTM_ID}');</script>")
    if ANALYTICS_ID:
        tags += (f'<script async src="https://www.googletagmanager.com/gtag/js?id={ANALYTICS_ID}"></script><script>window.dataLayer=window.dataLayer||[];'
                 f'function gtag(){{dataLayer.push(arguments);}}gtag("js",new Date());gtag("config","{ANALYTICS_ID}");</script>')
    if ADSENSE_CLIENT:
        tags += f'<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={ADSENSE_CLIENT}" crossorigin="anonymous"></script>'
    return ('<!DOCTYPE html><html lang="en-US"><head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{url}">'
            '<meta name="robots" content="index, follow, max-image-preview:large">'
            f'<meta property="og:site_name" content="{SITE_NAME}"><meta property="og:type" content="{og_type}"><meta property="og:locale" content="en_US">'
            f'<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}">'
            f'<meta property="og:image" content="{e(img)}"><meta name="twitter:card" content="summary_large_image">'
            '<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">'
            '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
            '<link href="https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@400;600;700&family=Archivo:wght@600;700;800&display=swap" rel="stylesheet">'
            f'<style>{CSS}</style>{tags}{extra}</head><body><a class="skip" href="#main">Skip to content</a>')


def header(path):
    links = ''.join(f'<a href="{u}"' + (' aria-current="page"' if path.startswith(u) else '') + f'>{t}</a>' for t, u in NAV)
    return (f'<header class="top"><div class="wrap"><a class="brand" href="/">{LOGO}<span>{SITE_NAME}</span></a>'
            f'<nav class="nav" aria-label="Main">{links}</nav></div></header>')


def footer():
    tl = ''.join(f'<li><a href="{t["path"]}">{e(t["name"])}</a></li>' for t in trades.TRADES[:8])
    gd = ''.join(f'<li><a href="{g["path"]}">{e(g["nav"])}</a></li>' for g in guides.GUIDES if g.get('footer'))
    return ('<footer><div class="wrap"><div class="cols">'
            f'<div><a class="brand" href="/">{LOGO}<span>{SITE_NAME}</span></a><p style="margin-top:12px">Plain-English insurance guides for contractors, tradespeople and owner-operators: '
            'what coverage each trade needs, what clients and states require, and what drives the price. We are an independent information site, not an insurance company or agency.</p></div>'
            f'<div><h5>Trades</h5><ul>{tl}<li><a href="/trades/">All trades &rarr;</a></li></ul></div>'
            f'<div><h5>Guides</h5><ul>{gd}</ul></div>'
            '<div><h5>About</h5><ul><li><a href="/about/">About us</a></li><li><a href="/editorial-policy/">Editorial policy</a></li>'
            '<li><a href="/disclaimer/">Disclaimer</a></li><li><a href="/privacy/">Privacy policy</a></li><li><a href="/contact/">Contact</a></li></ul></div>'
            '</div><div class="legal">Information on this site is general and educational. It is not insurance, legal, tax or financial advice, and we do not sell insurance. '
            'Coverage, eligibility, licensing rules and prices vary by insurer and state; confirm details with a licensed agent, your state insurance department or licensing board. '
            f'&copy; {SITE_NAME}.</div></div></footer>')


def ad_slot(name):
    """AdSense placeholder. Renders nothing until ADSENSE_CLIENT is set, so there is no empty space before approval."""
    if not ADSENSE_CLIENT:
        return f'<!-- ad:{name} -->'
    return (f'<div class="ad"><ins class="adsbygoogle" style="display:block" data-ad-client="{ADSENSE_CLIENT}" data-ad-format="auto" '
            'data-full-width-responsive="true"></ins><script>(adsbygoogle=window.adsbygoogle||[]).push({});</script></div>')


def figure(key, caption='', cls='', eager=False):
    if not key or key not in IMAGES:
        return ''
    im = IMAGES[key]
    lic = f'<a href="{e(im["license_url"])}" rel="license noopener" target="_blank">{e(im["license"])}</a>' if im['license_url'] else e(im['license'])
    credit = f'Photo: <a href="{e(im["page"])}" target="_blank" rel="noopener">{e(im["artist"])}</a> via Wikimedia Commons, {lic}'
    cap = (e(caption) + ' &middot; ' if caption else '') + credit
    return (f'<figure class="{cls}"><img src="{e(im["src"])}" width="{im["w"]}" height="{im["h"]}" alt="{e(caption or key.rsplit(".", 1)[0])}" '
            + ('fetchpriority="high"' if eager else 'loading="lazy" decoding="async"') + f'><figcaption>{cap}</figcaption></figure>')


def crumbs(items):
    parts = ['<a href="/">Home</a>'] + [f'<a href="{u}">{e(t)}</a>' if u else e(t) for t, u in items]
    trail = [{'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': BASE_URL + '/'}]
    for i, (t, u) in enumerate(items, 2):
        trail.append({'@type': 'ListItem', 'position': i, 'name': t, **({'item': BASE_URL + u} if u else {})})
    return ('<nav class="crumbs" aria-label="Breadcrumb">' + ' &rsaquo; '.join(parts) + '</nav>',
            ld({'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': trail}))


DISCLAIMER = ('<p class="disclaim"><b>Independent information, not advice.</b> We don&rsquo;t sell insurance or receive commissions from insurers. '
              'Coverage, licensing rules and prices vary by company and state; confirm the details of any policy with a licensed agent, your state '
              'insurance department or your licensing board. <a href="/editorial-policy/">How we research</a>.</p>')


def sidebar(current):
    tl = ''.join(f'<li><a href="{t["path"]}">{e(t["name"])}</a></li>' for t in trades.TRADES if t['path'] != current)
    gl = ''.join(f'<li><a href="{g["path"]}">{e(g["nav"])}</a></li>' for g in guides.GUIDES if g.get('footer') and g['path'] != current)
    return (f'<aside><div class="box"><h4>Key guides</h4><ul>{gl}</ul></div>'
            f'<div class="box sticky"><h4>Insurance by trade</h4><ul>{tl}<li><a href="/trades/"><b>All trades &rarr;</b></a></li></ul></div></aside>')


def render_article(p, kind):
    """p: dict with path,title,desc,h1,deck,sections[(id,h2,html)],faq[(q,a)],sources[(name,url)],image,caption,crumbs,related."""
    nav, crumb_ld = crumbs(p['crumbs'])
    if p.get('body') is not None:   # blog article: sections come from the body's <h2 id="..."> headings
        p = dict(p, sections=[(sid, strip_tags(h), None) for sid, h in re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', p['body'], re.S)])
    toc = ''.join(f'<li><a href="#{sid}">{e(h)}</a></li>' for sid, h, _ in p['sections'])
    if p.get('faq'):
        toc += '<li><a href="#faq">Frequently asked questions</a></li>'
    body = ''
    if p.get('body') is not None:
        parts = re.split(r'(?=<h2 id=)', p['body'])
        body = ''.join(part + (ad_slot('mid') if i == 2 else '') for i, part in enumerate(parts))
    for i, (sid, h, content) in enumerate(p['sections'] if p.get('body') is None else []):
        body += f'<h2 id="{sid}">{e(h)}</h2>{content}'
        if i == 1:
            body += ad_slot('mid')
    faq_html = faq_ld = ''
    if p.get('faq'):
        faq_html = '<h2 id="faq">Frequently asked questions</h2><section class="faq">' + ''.join(
            f'<details><summary>{e(q)}</summary><p>{a}</p></details>' for q, a in p['faq']) + '</section>'
        faq_ld = ld({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': strip_tags(a)}} for q, a in p['faq']]})
    src = ''
    if p.get('sources'):
        src = '<h2 id="sources">Sources</h2><ol class="sources">' + ''.join(
            f'<li><a href="{e(u)}" target="_blank" rel="noopener">{e(n)}</a></li>' for n, u in p['sources']) + '</ol>'
    rel = ''
    if p.get('related'):
        cards = ''
        for path in p['related']:
            t = TITLES.get(path)
            if t:
                cards += f'<a class="card" href="{path}"><h3>{e(t[0])}</h3><p>{e(t[1])}</p><span class="go">Read guide &rarr;</span></a>'
        rel = f'<h2 id="related">Keep reading</h2><div class="related">{cards}</div>'
    art_ld = ld({'@context': 'https://schema.org', '@type': 'Article', 'headline': p['h1'], 'description': p['desc'],
                 'mainEntityOfPage': BASE_URL + p['path'], 'dateModified': LASTMOD_ISO, **({'datePublished': p['date']} if p.get('date') else {}),
                 'image': BASE_URL + IMAGES[p['image']]['src'] if p.get('image') in IMAGES else None,
                 'author': {'@type': 'Organization', 'name': f'{SITE_NAME} editorial team', 'url': BASE_URL + '/about/'},
                 'publisher': {'@type': 'Organization', 'name': SITE_NAME, 'url': BASE_URL + '/'}})
    fig = figure(p['image'], p.get('caption', '')) if p.get('image') else ''
    byline = (f'<div class="byline"><span>By <b><a href="/about/">{SITE_NAME} editorial team</a></b></span>'
              + (f'<span>Published {date.fromisoformat(p["date"]).strftime("%B %-d, %Y")}</span>' if p.get('date') else '')
              + f'<span>Updated {LASTMOD_HUMAN}</span>'
              '<span><a href="/editorial-policy/">Editorial policy</a></span></div>')
    return (head(p['title'], p['desc'], p['path'], extra=crumb_ld + art_ld + faq_ld, image=p.get('image')) + header(p['path'])
            + f'<div class="wrap">{nav}<div class="page"><article id="main">'
            + f'<h1>{e(p["h1"])}</h1><p class="deck">{p["deck"]}</p>{byline}{DISCLAIMER}'
            + f'<nav class="toc" aria-label="On this page"><b>On this page</b><ol>{toc}</ol></nav>{ad_slot("top")}'
            + fig + body + faq_html + src + rel + ad_slot('bottom') + '</article>'
            + sidebar(p['path']) + '</div></div>' + footer() + '</body></html>')


def render_simple(p):
    nav, crumb_ld = crumbs(p['crumbs'])
    return (head(p['title'], p['desc'], p['path'], extra=crumb_ld, og_type='website') + header(p['path'])
            + f'<div class="wrap">{nav}<div class="page full"><article id="main" style="max-width:780px">'
            + f'<h1>{e(p["h1"])}</h1><p class="deck">{p["deck"]}</p>{p["html"]}</article></div></div>' + footer() + '</body></html>')


def write(path, html_text):
    digest = hashlib.sha1(html_text.encode()).hexdigest()
    rec = LASTMOD.get(path)
    if not rec or rec['hash'] != digest:
        rec = LASTMOD[path] = {'hash': digest, 'date': TODAY}
    PAGE_DATES[path] = rec['date']
    html_text = (html_text.replace(LASTMOD_ISO, rec['date'])
                 .replace(LASTMOD_HUMAN, date.fromisoformat(rec['date']).strftime('%B %-d, %Y')))
    d = os.path.join(OUT, path.strip('/'))
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, 'index.html'), 'w') as f:
        f.write(html_text)


TITLES = {}
BLOG_JSON = os.path.join(ROOT, 'data', 'blog_articles.json')
BLOG_DIR = os.path.join(ROOT, 'data', 'blog_content')


def load_blog():
    """Blog articles: metadata in data/blog_articles.json, body HTML in data/blog_content/<slug>.html.
    Photo markers in the body, <!--IMG:<Commons file name>|<caption>-->, become credited figures."""
    if not os.path.exists(BLOG_JSON):
        return []
    out = []
    for a in json.load(open(BLOG_JSON)):
        body = open(os.path.join(BLOG_DIR, a['slug'] + '.html')).read()
        body = re.sub(r'<!--IMG:([^|>]+)\|([^>]*?)-->', lambda m: figure(m.group(1).strip(), m.group(2).strip()), body)
        out.append(dict(a, path=f'/blog/{a["slug"]}/', title=a['seo_title'], desc=a['description'], body=body,
                        crumbs=[('Blog', '/blog/'), (a['title'], None)], faq=[tuple(x) for x in a.get('faq', [])],
                        sources=[tuple(x) for x in a.get('sources', [])], display_title=a['title']))
    return sorted(out, key=lambda a: (a['date'], a['slug']), reverse=True)


def main():
    if os.path.isdir(OUT):
        for name in os.listdir(OUT):
            if name != 'assets':
                p = os.path.join(OUT, name)
                shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    for g in guides.GUIDES:
        TITLES[g['path']] = (g['nav'], g['card'])
    for t in trades.TRADES:
        TITLES[t['path']] = (f'{t["name"]} Insurance', t['card'])
    articles = load_blog()
    for a in articles:
        TITLES[a['path']] = (a['display_title'], a['excerpt'])
    pages.BLOG = articles
    urls = []
    for a in articles:
        write(a['path'], render_article(a, 'blog'))
        urls.append(a['path'])
    blog_cards = ''.join(f'<a class="card" href="{a["path"]}"><h3>{e(a["display_title"])}</h3><p>{e(a["excerpt"])}</p>'
                         f'<span class="go">{date.fromisoformat(a["date"]).strftime("%B %-d, %Y")} &middot; Read &rarr;</span></a>' for a in articles)
    write('/blog/', render_simple({'path': '/blog/', 'crumbs': [('Blog', None)], 'title': 'Trade Insurance Blog: Coverage, Contracts and Claims',
                                   'desc': 'Articles for contractors and tradespeople on business insurance, client contracts, certificates, licensing, claims and keeping coverage costs under control.',
                                   'h1': 'Trade Insurance Guide Blog',
                                   'deck': 'Practical, sourced articles on insuring and protecting a trade or contracting business.',
                                   'html': f'<div class="cards">{blog_cards}</div>' if articles else '<p>New articles are coming soon.</p>'}))
    urls.append('/blog/')
    for g in guides.GUIDES:
        write(g['path'], render_article(g, 'guide'))
        urls.append(g['path'])
    for t in trades.TRADES:
        p = trades.build_page(t, figure)
        write(p['path'], render_article(p, 'trade'))
        urls.append(p['path'])
    for p in pages.simple_pages(trades, guides, figure):
        if p.get('raw'):
            write(p['path'], head(p['title'], p['desc'], p['path'], extra=p.get('extra', ''), og_type='website') + header(p['path']) + p['html'] + footer() + '</body></html>')
        else:
            write(p['path'], render_simple(p))
        urls.append(p['path'])
    with open(os.path.join(OUT, '404.html'), 'w') as f:
        f.write(head('Page Not Found | ' + SITE_NAME, 'The page you were looking for could not be found on Trade Insurance Guide. Browse our insurance guides by trade and coverage type instead.', '/404.html', og_type='website')
                .replace('index, follow, max-image-preview:large', 'noindex') + header('/404')
                + '<div class="wrap"><div class="page full"><article id="main" style="max-width:720px;padding:40px 0">'
                '<h1>Page not found</h1><p class="deck">That page doesn&rsquo;t exist or has moved.</p>'
                '<p><a class="btn" href="/">Go to the home page</a></p><p style="margin-top:18px"><a href="/trades/">Insurance by trade</a> &middot; '
                '<a href="/guides/">All guides</a></p></article></div></div>' + footer() + '</body></html>')
    with open(os.path.join(OUT, 'sitemap.xml'), 'w') as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        for u in sorted(set(urls)):
            f.write(f'<url><loc>{BASE_URL}{u}</loc><lastmod>{PAGE_DATES[u]}</lastmod></url>\n')
        f.write('</urlset>\n')
    with open(os.path.join(OUT, INDEXNOW_KEY + '.txt'), 'w') as f:
        f.write(INDEXNOW_KEY)
    with open(os.path.join(OUT, 'robots.txt'), 'w') as f:
        f.write(f'User-agent: *\nAllow: /\n\nSitemap: {BASE_URL}/sitemap.xml\n')
    for stale in set(LASTMOD) - set(PAGE_DATES):
        del LASTMOD[stale]
    with open(LASTMOD_FILE, 'w') as f:
        json.dump(dict(sorted(LASTMOD.items())), f, indent=1)
    print(f'Built {len(set(urls))} pages into public/')


if __name__ == '__main__':
    main()
