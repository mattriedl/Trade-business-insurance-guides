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
IMG = {
    'hero': 'Light Framing Construction Picture.jpg',
    'construction': 'Light Framing Construction Picture.jpg',
    'fall': 'Framing fall prevention (9253620155).jpg',
    'roofer': 'Roofing P9070523.jpg',
    'painter': 'Exterior Painting Clackamas-Cascade Painting and restoration - panoramio.jpg',
    'plumber': 'Plumber uses two wrenches to tighten a fitting.jpg',
    'box_truck': '2016 Hino 338 Box Truck in White, Front Left, 01-21-2023.jpg',
    'moving_truck': '2016 Hino 338 Box Truck in White, Front Left, 01-21-2023.jpg',
    'contractor_truck': '2016 Hino 338 Box Truck in White, Front Left, 01-21-2023.jpg',
    'dump_truck': 'Dump truck in St. Louis, Missouri.JPEG',
    'tow_truck': '1987 Autocar DK-64 wrecker truck.jpg',
    'food_truck': 'Austin Texas food truck.jpg',
    'bounce_house': 'Bouncy castle for children.jpg',
    'arborist': '2008-04-21 Tree trimming on Gregson St 2.jpg',
    'hvac': 'HVAC Techs Bring Lasting Impact to rural Panamanian Clinic (9328737).jpg',
    'electrician': 'Electrician installing socket.jpg',
    'welder': 'Sparks fly at metal tech 150623-F-CB366-073.jpg',
    'cleaning': 'Floor Stripping and Rewaxing in Frederick Md.jpg',
    'pressure_washing': 'Pressure washing Portland Cascade Painting and Restoration - panoramio.jpg',
    'home_care': None,
    'auto_repair': 'DSC 6745 A mechanic sitting on a small wooden stool working on the front suspension of a raised pickup truck in a garage.jpg',
    'detailing': 'Fort Bragg hosts 3M Car Detailing Event and Thank You Celebration.jpg',
    'handyman': 'Plumber uses two wrenches to tighten a fitting.jpg',
    'remodel': 'Light Framing Construction Picture.jpg',   # framing photo; caption set to match
    'flooring': 'CLASSEN Verlegung Laminat.jpg',
    'pool': 'Swimming Pool Construction Grove Center Oak Ridge (8169228522).jpg',
    'dog_grooming': 'Grooming Poodle.jpg',
}


def img(name):
    """Commons file name for a photo slot, or None (no photo) when no matching photo has been added yet."""
    return IMG.get(name)
