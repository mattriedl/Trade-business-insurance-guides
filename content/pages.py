"""Home page, directories and trust pages."""
import json

from .common import INSUREON, S_INSUREON

SITE = 'Trade Insurance Guide'
EMAIL = 'contact@tradeinsuranceguide.com'
BLOG = []   # set by build.py before simple_pages() runs


def _cards(items, go='Read guide'):
    return '<div class="cards">' + ''.join(
        f'<a class="card" href="{p}"><h3>{t}</h3><p>{d}</p><span class="go">{go} &rarr;</span></a>' for p, t, d in items) + '</div>'


def _guide(guides, prefix):
    return [(g['path'], g['nav'], g['card']) for g in guides.GUIDES if g['path'].startswith(prefix)]


def simple_pages(trades, guides, figure):
    trade_cards = [(t['path'], f'{t["name"]} Insurance', t['card']) for t in trades.TRADES]
    pages = []

    # ------------------------------------------------------------ home
    faq = [('What insurance does a contractor need?', 'Most contractors carry general liability, commercial auto, tools and equipment coverage, and workers&rsquo; compensation once they have employees. Licensing boards and clients may also require bonds, higher limits or professional liability.'),
           ('How much is business insurance for a trade business?', f'Insureon reports median premiums of {INSUREON["General liability"]} a month for general liability and {INSUREON["Workers&rsquo; compensation"]} for workers&rsquo; comp across its small business customers. Trade businesses with field crews usually pay more.'),
           ('Do I need workers&rsquo; comp if I work alone?', 'Often not by law, because workers&rsquo; comp covers employees, but many general contractors require proof of coverage from subcontractors. Rules vary by state.'),
           ('What is a certificate of insurance?', 'A one-page summary of your coverage that clients and general contractors ask for before you start work. It is information only; extending coverage to a client requires an additional insured endorsement.')]
    faq_html = '<section class="faq">' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in faq) + '</section>'
    clean = lambda t: t.replace('&rsquo;', '’')
    faq_ld = ('<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': clean(q), 'acceptedAnswer': {'@type': 'Answer', 'text': clean(a)}} for q, a in faq]}) + '</script>')
    site_ld = '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@type': 'WebSite', 'name': SITE, 'url': 'https://tradeinsuranceguide.com/'}) + '</script>'
    hero = figure(guides.img('hero'), 'A residential job site', eager=True)
    blog_band = ''
    if BLOG:
        blog_band = ('<section class="band"><div class="wrap"><h2>Latest from the blog</h2>'
                     + _cards([(b['path'], b['display_title'], b['excerpt']) for b in BLOG[:3]], 'Read article')
                     + '<p><a href="/blog/">All articles &rarr;</a></p></div></section>')
    home = ('<main id="main"><section class="hero"><div class="wrap grid"><div>'
            '<p class="eyebrow">For contractors, tradespeople and owner-operators</p>'
            '<h1>Business Insurance, Explained Trade by Trade</h1>'
            '<p class="lead">What coverage your trade actually needs, what clients and licensing boards will ask for, and what drives the price, in plain English and without the sales pitch.</p>'
            '<div class="btns"><a class="btn" href="/trades/">Find your trade</a><a class="btn ghost" href="/insurance-basics/">Coverage explained</a></div>'
            f'</div>{hero}</div></section>'
            '<section class="band"><div class="wrap"><h2>Insurance by trade</h2>'
            '<p class="sub">Every trade has its own claims, rules and client requirements. Start with yours.</p>'
            + _cards(trade_cards[:9]) + '<p><a href="/trades/">All trades &rarr;</a></p></div></section>'
            '<section class="band alt"><div class="wrap split"><div><h2>Before you buy a policy</h2>'
            '<p class="sub">Five checks that decide whether a claim actually gets paid.</p><ul class="checks">'
            '<li>Does the policy classification match <i>every</i> service you offer?</li>'
            '<li>Are there exclusions for height, tree work, inflatables, roofing or pollution?</li>'
            '<li>Do you need <a href="/insurance-basics/certificate-of-insurance/">additional insured</a> endorsements for your clients?</li>'
            '<li>Is <a href="/contractors/workers-comp-for-small-business/">workers&rsquo; comp</a> required in your state for your crew size?</li>'
            '<li>Are your tools covered on the job site, not just at the shop?</li></ul></div>'
            '<div><h2>Common questions</h2>' + faq_html + '</div></div></section>'
            '<section class="band"><div class="wrap"><h2>Trucks and owner-operators</h2>'
            + _cards(_guide(guides, '/trucks/')) + '</div></section>'
            '<section class="band alt"><div class="wrap"><h2>Contractors and coverage basics</h2>'
            + _cards(_guide(guides, '/contractors/') + _guide(guides, '/insurance-basics/') + _guide(guides, '/costs/')) + '</div></section>'
            + blog_band + '</main>')
    pages.append({'path': '/', 'raw': True, 'title': 'Trade Insurance Guide: Business Insurance for Contractors',
                  'desc': 'Plain-English business insurance guides for contractors, tradespeople and owner-operators: coverage by trade, client requirements and what it really costs.',
                  'html': home, 'extra': site_ld + faq_ld})

    # ------------------------------------------------------------ directories
    pages.append({'path': '/trades/', 'crumbs': [('Trades', None)],
                  'title': 'Business Insurance by Trade: Coverage Guides for Contractors',
                  'desc': 'Insurance guides for 19 trades, from cleaning and painting to roofing and tree service: the coverage each needs, licensing rules and client requirements.',
                  'h1': 'Business Insurance by Trade',
                  'deck': 'Choose your trade for its common claims, the coverage that matters most, licensing rules and what clients ask for.',
                  'html': _cards(trade_cards)})
    pages.append({'path': '/trucks/', 'crumbs': [('Trucks', None)],
                  'title': 'Commercial Truck Insurance Guides for Owner-Operators',
                  'desc': 'Insurance guides for box trucks, dump trucks, tow trucks and food trucks: required coverage, federal minimums for for-hire carriers and what drives cost.',
                  'h1': 'Truck Insurance for Owner-Operators and Small Fleets',
                  'deck': 'Coverage, federal rules and cost factors for the trucks small businesses run.',
                  'html': _cards(_guide(guides, '/trucks/'))})
    pages.append({'path': '/contractors/', 'crumbs': [('Contractors', None)],
                  'title': 'Contractor Insurance Guides: GCs, 1099s and Workers Comp',
                  'desc': 'Insurance guides for general contractors and independent contractors: workers comp rules, subcontractor risk, certificates and what the coverage costs.',
                  'h1': 'Insurance for General and Independent Contractors',
                  'deck': 'How contractors structure coverage, manage subcontractor risk and handle workers&rsquo; comp.',
                  'html': _cards(_guide(guides, '/contractors/'))})

    # ------------------------------------------------------------ trust pages
    pages.append({'path': '/about/', 'crumbs': [('About', None)], 'title': f'About {SITE}',
                  'desc': f'Who runs {SITE}, why we built it, how the site is funded, and how we keep our insurance guides for contractors accurate and independent.',
                  'h1': f'About {SITE}', 'deck': 'An independent, reader-first resource for people who run trade and contracting businesses.',
                  'html': '<p>Insurance for a trade business is confusing: every trade has different risks, every state has different rules, and policies are full of exclusions that only matter after a claim. '
                          'We built this site to explain all of that in plain English, with links to the government sources behind the rules.</p>'
                          '<h2>Who we are</h2><p>The site is written and maintained by a small independent editorial team. We are not an insurance company, agency or broker, and we are not licensed to sell insurance. We don&rsquo;t take commissions from insurers or let them review our content.</p>'
                          '<h2>How the site is funded</h2><p>The site may display advertising. Advertisers have no say in what we write, and ads are clearly separated from our content.</p>'
                          '<h2>Accuracy</h2><p>Every guide follows our <a href="/editorial-policy/">editorial policy</a>. If you spot an error, please <a href="/contact/">tell us</a>.</p>'})
    pages.append({'path': '/editorial-policy/', 'crumbs': [('Editorial policy', None)], 'title': f'Editorial Policy | {SITE}',
                  'desc': 'How we research, source, fact-check and update our business insurance guides for contractors, how we handle corrections, and why we never accept payment.',
                  'h1': 'Editorial Policy', 'deck': 'How we research and maintain the guides on this site.',
                  'html': '<h2>Sources</h2><ul><li>Rules and requirements come from government sources such as the SBA, IRS, EPA, FMCSA and state workers&rsquo; compensation agencies, linked on the page where they are used.</li>'
                          f'<li>Premium figures come only from published sources, such as <a href="{S_INSUREON[1]}" target="_blank" rel="noopener">Insureon&rsquo;s cost data</a>, and are labeled with their source.</li>'
                          '<li>We don&rsquo;t publish rankings of insurers or invented &ldquo;average&rdquo; prices.</li></ul>'
                          '<h2>Independence</h2><p>We don&rsquo;t accept payment from insurers to be mentioned or ranked.</p>'
                          '<h2>Updates and corrections</h2><p>We review pages when rules change and show the date of the last update on every guide. Send corrections through our <a href="/contact/">contact page</a>.</p>'
                          '<h2>Not advice</h2><p>Our guides are educational, not insurance, legal, tax or financial advice. Read our full <a href="/disclaimer/">disclaimer</a>.</p>'})
    pages.append({'path': '/disclaimer/', 'crumbs': [('Disclaimer', None)], 'title': f'Disclaimer | {SITE}',
                  'desc': 'Information on this site is general and educational, not insurance, legal, tax or financial advice. We are not an insurer or agency and do not sell policies.',
                  'h1': 'Disclaimer', 'deck': 'Please read this before relying on anything on the site.',
                  'html': '<p>The content on this website is for general information and education only. It is not insurance, legal, tax or financial advice, and it does not create any professional relationship.</p>'
                          '<p>We are not an insurance company, agent or broker, and we do not sell, quote or bind insurance. Coverage, eligibility, licensing rules and prices vary by insurer, policy and state, and change over time. '
                          'Always read your policy and confirm details with a licensed insurance professional, your state insurance department or your licensing board before making decisions.</p>'
                          '<p>Mentions of companies, products or data sources are for reference and are not endorsements.</p>'})
    pages.append({'path': '/contact/', 'crumbs': [('Contact', None)], 'title': f'Contact {SITE}',
                  'desc': 'Contact the Trade Insurance Guide editorial team with corrections, questions about our guides, or suggestions for trades and topics we should cover next.',
                  'h1': 'Contact Us', 'deck': 'Corrections, questions and topic suggestions are welcome.',
                  'html': f'<p>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></p><p>We can&rsquo;t give advice about individual policies or claims, provide quotes, or contact insurers for you.</p>'})
    pages.append({'path': '/privacy/', 'crumbs': [('Privacy policy', None)], 'title': f'Privacy Policy | {SITE}',
                  'desc': 'How Trade Insurance Guide handles visitor data, including analytics, advertising cookies, third-party services and the choices available to you as a reader.',
                  'h1': 'Privacy Policy', 'deck': 'What we collect and how we use it.',
                  'html': '<h2>Information we collect</h2><p>We don&rsquo;t ask you to create an account or submit personal information to read the site. If you email us, we use your address only to reply.</p>'
                          '<h2>Analytics</h2><p>We may use Google Analytics to understand how visitors use the site, using cookies.</p>'
                          '<h2>Advertising</h2><p>We may show ads from Google AdSense. Google and its partners use cookies to serve ads based on prior visits to this and other websites. '
                          'You can opt out of personalized advertising at <a href="https://adssettings.google.com/" target="_blank" rel="noopener">Google Ads Settings</a> or <a href="https://www.aboutads.info/choices/" target="_blank" rel="noopener">aboutads.info</a>.</p>'
                          '<h2>Third-party content</h2><p>Fonts load from Google Fonts, which may receive your IP address.</p>'
                          f'<h2>Contact</h2><p>Questions about privacy: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>'})
    return pages
