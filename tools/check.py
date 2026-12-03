"""Site checks: internal links, SEO title/description length, one H1, no years in titles/H1/descriptions,
no double-escaped entities. Last line: 'Problems: N'."""
import html
import os
import re
import sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'public')
problems = []
pages = {}
for d, _, files in os.walk(ROOT):
    for f in files:
        if f == 'index.html':
            rel = '/' + os.path.relpath(d, ROOT).replace('\\', '/').strip('.') + '/'
            rel = re.sub(r'/+', '/', rel)
            pages[rel] = open(os.path.join(d, f)).read()

YEAR = re.compile(r'\b(19|20)\d{2}\b')
for path, h in sorted(pages.items()):
    title = html.unescape(re.search(r'<title>(.*?)</title>', h).group(1))
    desc = html.unescape(re.search(r'<meta name="description" content="(.*?)">', h).group(1))
    h1s = re.findall(r'<h1[^>]*>(.*?)</h1>', h, re.S)
    if len(title) >= 70:
        problems.append(f'{path}: title {len(title)} chars: {title}')
    if not 150 <= len(desc) <= 160:
        problems.append(f'{path}: description {len(desc)} chars: {desc}')
    if len(h1s) != 1:
        problems.append(f'{path}: {len(h1s)} H1 tags')
    for label, text in (('title', title), ('description', desc), ('h1', html.unescape(re.sub('<[^>]+>', '', h1s[0]) if h1s else ''))):
        if YEAR.search(text):
            problems.append(f'{path}: year in {label}: {text}')
    if '&amp;rsquo;' in h or '&amp;amp;' in h or '&amp;ldquo;' in h or '&amp;mdash;' in h or '&amp;hellip;' in h:
        problems.append(f'{path}: double-escaped entity')
    if path not in ('/about/', '/contact/', '/privacy/', '/disclaimer/', '/editorial-policy/', '/'):
        if 'class="toc"' not in h and path.count('/') > 2:
            problems.append(f'{path}: no table of contents')
        if 'class="toc"' in h and 'class="faq"' not in h:
            problems.append(f'{path}: no FAQ section')
    for href in re.findall(r'href="(/[^"#?]*)', h):
        if href.startswith('/assets/'):
            if not os.path.exists(os.path.join(ROOT, href.lstrip('/'))):
                problems.append(f'{path}: missing asset {href}')
            continue
        target = href if href.endswith('/') else href + '/'
        if target not in pages:
            problems.append(f'{path}: broken link {href}')
    for frag in re.findall(r'href="(/[^"#]*)#([^"]+)"', h):
        tgt = pages.get(frag[0])
        if tgt is not None and f'id="{frag[1]}"' not in tgt:
            problems.append(f'{path}: missing anchor {frag[0]}#{frag[1]}')

print(f'Pages: {len(pages)}')
for p in problems:
    print(' -', p)
print(f'Problems: {len(problems)}')
sys.exit(1 if problems else 0)
