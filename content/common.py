"""Shared facts and source links. Every figure used on the site is defined here once, with its source."""

# Insureon, "Small business insurance costs" (page updated February 6, 2026): figures sourced from the median cost of
# policies purchased by 100,000 Insureon customers. Per month.
INSUREON = {'General liability': '$45', 'Business owner&rsquo;s policy (BOP)': '$83', 'Professional liability (E&amp;O)': '$88',
            'Workers&rsquo; compensation': '$54', 'Commercial umbrella': '$86', 'Commercial property': '$108', 'Cyber': '$129'}
INSUREON_GL_YEAR = '$538'
INSUREON_BOP_YEAR = '$990'

S_INSUREON = ('Insureon: small business insurance costs (median cost of policies bought by 100,000 Insureon customers)', 'https://www.insureon.com/small-business-insurance/cost')
S_SBA = ('U.S. Small Business Administration: get business insurance', 'https://www.sba.gov/business-guide/launch-your-business/get-business-insurance')
S_IRS = ('IRS: independent contractor (self-employed) or employee?', 'https://www.irs.gov/businesses/small-businesses-self-employed/independent-contractor-self-employed-or-employee')
S_FMCSA_387 = ('49 CFR 387.9: minimum levels of financial responsibility for motor carriers (Cornell LII)', 'https://www.law.cornell.edu/cfr/text/49/387.9')
S_FMCSA_DOT = ('FMCSA: do I need a USDOT number?', 'https://www.fmcsa.dot.gov/registration/do-i-need-usdot-number')
S_FMCSA_MOVE = ('FMCSA Protect Your Move: valuation and insurance', 'https://www.fmcsa.dot.gov/protect-your-move/how-to/valuation-insurance')
S_EPA_RRP = ('EPA: Lead Renovation, Repair and Painting (RRP) program for contractors', 'https://www.epa.gov/lead/renovation-repair-and-painting-program-contractors')
S_EPA_608 = ('EPA: Section 608 technician certification', 'https://www.epa.gov/section608/section-608-technician-certification-0')
S_TX_WC = ('Texas Department of Insurance, Division of Workers&rsquo; Compensation: employer resources', 'https://www.tdi.texas.gov/wc/employer/index.html')
S_FL_WC = ('Florida Division of Workers&rsquo; Compensation: coverage requirements', 'https://www.myfloridacfo.com/division/wc/employer/coverage-requirements')
S_ACORD = ('Sample ACORD 25 certificate of liability insurance (New York DFS)', 'https://www.dfs.ny.gov/system/files/documents/2025/12/acord-25-2025-12-liability.pdf')
S_NAIC = ('National Association of Insurance Commissioners: consumer resources', 'https://content.naic.org/consumer')


def ul(items):
    return '<ul>' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'


def ol(items):
    return '<ol>' + ''.join(f'<li>{i}</li>' for i in items) + '</ol>'


def table(head, rows):
    h = ''.join(f'<th scope="col">{c}</th>' for c in head)
    b = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
    return f'<div class="tablewrap"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'


def note(html, cls=''):
    return f'<div class="note {cls}">{html}</div>'


def a(name, url):
    return f'<a href="{url}" target="_blank" rel="noopener">{name}</a>'

# Photos (Wikimedia Commons file names, keys in data/commons_images.json). Filled in once photos are added.
IMG = {}


def img(name):
    """Commons file name for a photo slot; falls back to the generic hero photo."""
    return IMG.get(name) or IMG.get('hero')
