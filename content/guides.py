"""Coverage, contractor, truck and cost guides. Each dict becomes one article page."""
from .common import (INSUREON, INSUREON_BOP_YEAR, INSUREON_GL_YEAR, S_ACORD, S_FL_WC, S_FMCSA_387, S_FMCSA_DOT, S_FMCSA_MOVE,
                     S_INSUREON, S_IRS, S_NAIC, S_SBA, S_TX_WC, a, img, note, ol, table, ul)

B, C, T, K = '/insurance-basics/', '/contractors/', '/trucks/', '/costs/'

FMCSA_TABLE = table(['Carrier and cargo', 'Vehicle (GVWR)', 'Federal minimum liability'], [
    ['For-hire, interstate, non-hazardous property', '10,001 lbs or more', '$750,000'],
    ['Oil, hazardous waste and other listed hazardous materials', '10,001 lbs or more', '$1,000,000'],
    ['Certain bulk hazardous materials (for example, in cargo tanks)', '10,001 lbs or more', '$5,000,000'],
])

GUIDES = [
    # ================================================================== coverage basics
    {
        'path': B, 'footer': True,
        'nav': 'Business insurance types explained',
        'card': 'General liability, workers&rsquo; comp, commercial auto, tools, bonds and the rest, in plain English.',
        'title': 'Business Insurance for Contractors: Every Coverage Explained',
        'desc': 'The business insurance policies contractors and tradespeople actually use: general liability, workers comp, commercial auto, tools, BOPs, E&O and bonds.',
        'h1': 'Business Insurance Types for Contractors and Tradespeople',
        'deck': 'Most trade businesses end up with the same handful of policies. Here is what each one covers, who needs it, and the gaps that catch small contractors out.',
        'crumbs': [('Insurance basics', None)],
        'image': img('construction'), 'caption': 'A residential job site',
        'sections': [
            ('overview', 'The short version',
             '<p>A trade business faces three kinds of risk: <b>hurting someone or damaging their property</b> while working, <b>an employee getting hurt</b>, and <b>losing the vehicles, tools and equipment</b> the business runs on. '
             'Each risk has its own policy, and most small contractors carry three to five of them. The U.S. Small Business Administration notes that businesses with employees must carry certain coverage, such as workers&rsquo; compensation, unemployment and disability insurance, and that requirements vary by state.</p>'
             + table(['Policy', 'What it pays for', 'Who usually needs it'], [
                 ['General liability (GL)', 'Injuries to other people and damage to their property caused by your work, plus legal defense', 'Almost every trade; clients and licensing boards often require it'],
                 ['Workers&rsquo; compensation', 'Medical bills and lost wages for employees hurt on the job', 'Businesses with employees (rules vary by state)'],
                 ['Commercial auto', 'Accidents in vehicles the business owns or uses for work', 'Anyone driving to jobs in a business vehicle'],
                 ['Hired and non-owned auto', 'Liability when employees drive their own or rented vehicles for work', 'Businesses whose staff use personal cars on the job'],
                 ['Tools and equipment (inland marine)', 'Theft or damage to tools and equipment on job sites and in transit', 'Trades with valuable portable tools'],
                 ['Business owner&rsquo;s policy (BOP)', 'General liability and business property bundled together', 'Small businesses with a shop, office or inventory'],
                 ['Professional liability (E&amp;O)', 'Claims that your advice, design or service caused a financial loss', 'Trades that design, inspect, consult or give estimates clients rely on'],
                 ['Commercial umbrella', 'Extra liability above your GL, auto and employer&rsquo;s liability limits', 'Contractors whose clients require higher limits'],
                 ['Surety bonds', 'A guarantee to your client or the state that you&rsquo;ll meet your obligations', 'Licensed contractors, janitorial firms, public-works bidders'],
             ])),
            ('gl', 'General liability: the policy everyone asks for',
             '<p>Commercial general liability covers bodily injury and property damage you cause to <i>other people</i> during your work, and it pays for your legal defense. '
             'Typical examples are a homeowner who trips over your cord, paint spilled on a client&rsquo;s floor, or water damage from a fitting you installed. Most policies also include products-completed operations coverage for damage that shows up after the job is finished.</p>'
             + ul(['<b>What it doesn&rsquo;t cover:</b> injuries to your own employees (that&rsquo;s workers&rsquo; comp), your own tools, vehicle accidents, faulty workmanship itself (the cost of redoing your own work), and many professional mistakes.',
                   '<b>Common limits:</b> $1 million per occurrence and $2 million aggregate is the figure many clients, general contractors and property managers write into contracts.',
                   '<b>Watch for exclusions</b> that matter to your trade: height limits for roofers, tree-removal exclusions, residential or new-construction exclusions, and &ldquo;classification limitations&rdquo; that restrict coverage to the work you described when you applied.'])),
            ('wc', 'Workers&rsquo; compensation',
             '<p>Workers&rsquo; comp pays medical bills and part of lost wages for employees injured on the job, and its employer&rsquo;s liability section defends you if an injured employee sues. '
             'Almost every state requires it once you have employees, but the thresholds differ. Florida, for example, requires coverage for construction businesses with <b>one or more</b> employees and for non-construction businesses with <b>four or more</b>. '
             'Texas is the notable exception: private employers can generally choose not to carry it, but must report that choice to the state.</p>'
             '<p>Read the full guide to <a href="/contractors/workers-comp-for-small-business/">workers&rsquo; comp for small businesses</a>, or the guide for <a href="/contractors/workers-comp-for-independent-contractors/">independent contractors</a>.</p>'),
            ('auto', 'Commercial auto and hired/non-owned auto',
             '<p>A personal auto policy usually excludes or limits business use, especially for vehicles titled to a business, trucks above a certain weight, or vehicles that haul for pay. '
             'Commercial auto covers liability and physical damage for vehicles the business owns. If employees drive their own cars for work, <b>hired and non-owned auto</b> coverage protects the business when it is sued over their accident.</p>'
             '<p>Box trucks, dump trucks, tow trucks and food trucks have their own considerations; see our <a href="/trucks/">truck insurance guides</a>.</p>'),
            ('tools', 'Tools, equipment and property',
             '<p>Contractors&rsquo; tools and equipment coverage, a form of inland marine insurance, follows tools and equipment wherever they go: on the job site, in the truck or in storage. '
             'A <b>BOP</b> bundles general liability with commercial property for a shop or office and is often cheaper than buying them separately, but property coverage in a BOP may not follow tools to a job site.</p>'),
            ('eo', 'Professional liability, umbrella and bonds',
             ul(['<b>Professional liability (errors and omissions)</b> covers financial losses from your advice or professional judgment, such as a design error or an inspection that missed a problem. Pure installation trades often don&rsquo;t need it; design-build, inspection and consulting work often does.',
                 '<b>Commercial umbrella</b> raises liability limits above your GL, auto and employer&rsquo;s liability policies. Larger commercial clients often require $2 million to $5 million in total limits.',
                 '<b>Surety bonds</b> are not insurance for you: they protect your client or the state, and the surety expects to be repaid if it pays a claim. See <a href="/insurance-basics/contractor-bonds/">bonds vs insurance</a>.'])),
            ('buy', 'How to buy the right mix',
             ol(['List your real risks: where you work, who works for you, what you drive and what your tools are worth.',
                 'Check what your state licensing board, your clients and any general contractor you work under require.',
                 'Get quotes from an independent agent who writes your trade, and from at least one online broker, on the same limits.',
                 'Read the exclusions and classification of every quote before comparing price.',
                 'Ask for a <a href="/insurance-basics/certificate-of-insurance/">certificate of insurance</a> template you can send to clients.'])
             + note('<p>See what a policy actually costs in our <a href="/costs/small-business-insurance-cost/">small business insurance cost guide</a>, or find your trade in the <a href="/trades/">insurance by trade directory</a>.</p>')),
        ],
        'faq': [
            ('What insurance does a contractor need?', 'Most contractors need general liability, commercial auto if they drive a business vehicle, workers&rsquo; compensation once they have employees, and tools and equipment coverage. Licensing boards and clients may add bonds, umbrella limits or professional liability.'),
            ('Is general liability insurance required by law?', 'Not by a general federal law, but many state and local contractor licensing programs require proof of liability coverage, and most commercial clients and general contractors require it in their contracts.'),
            ('What does general liability not cover?', 'Injuries to your own employees, damage to your own tools and vehicles, auto accidents, the cost of redoing faulty work, and most professional errors. Each needs a different policy.'),
            ('What is a business owner&rsquo;s policy?', 'A package that combines general liability and commercial property coverage, usually at a lower price than buying them separately. It suits small businesses with a shop, office or inventory.'),
        ],
        'sources': [S_SBA, S_FL_WC, S_TX_WC, S_INSUREON],
        'related': ['/insurance-basics/certificate-of-insurance/', '/contractors/workers-comp-for-small-business/', '/costs/small-business-insurance-cost/'],
    },
    # ================================================================== certificate of insurance
    {
        'path': B + 'certificate-of-insurance/', 'footer': True,
        'nav': 'Certificates of insurance (COIs)',
        'card': 'What a COI shows, what it doesn&rsquo;t, and how to get one for a client fast.',
        'title': 'Certificate of Insurance for Small Business: How COIs Work',
        'desc': 'What a certificate of insurance shows, why clients ask for one, how additional insured status really works, and how to get a COI for a new job quickly.',
        'h1': 'Certificate of Insurance: What Contractors Need to Know',
        'deck': 'Before you start a job, many clients will ask for a COI. It takes minutes to get, but the wording on it, and what it doesn&rsquo;t do, matters more than most contractors realize.',
        'crumbs': [('Insurance basics', B), ('Certificates of insurance', None)],
        'image': img('contractor_truck'), 'caption': 'A contractor&rsquo;s work truck',
        'sections': [
            ('what', 'What a certificate of insurance is',
             '<p>A certificate of insurance (COI) is a one-page summary showing that your business has insurance: the insurers, policy numbers, policy dates and limits. '
             'Most use the standard <b>ACORD 25</b> form, which lists commercial general liability, automobile liability, umbrella or excess liability, and workers&rsquo; compensation and employer&rsquo;s liability.</p>'
             '<p>The form itself says, at the top, that it is &ldquo;issued as a matter of information only and confers no rights upon the certificate holder,&rdquo; and that it &ldquo;does not affirmatively or negatively amend, extend or alter the coverage&rdquo; of the policies.</p>'),
            ('why', 'Why clients ask for one',
             ul(['General contractors need proof that subcontractors are insured, partly because their own insurer may charge them for uninsured subs.',
                 'Property managers, HOAs and commercial clients make it a contract condition.',
                 'Licensing boards and permit offices may require proof of coverage.',
                 'Homeowners increasingly ask, especially for roofing, tree work and remodeling.'])),
            ('ai', 'Additional insured: the part that actually matters',
             '<p>Being listed as the <b>certificate holder</b> only means the client receives the certificate. To actually extend your coverage to the client, your policy needs an <b>additional insured</b> provision or endorsement. '
             'The ACORD 25 form itself says that if the certificate holder is an additional insured, the policy must have additional insured provisions or be endorsed.</p>'
             + table(['Request', 'What it means', 'What you need'], [
                 ['Certificate holder', 'The client receives proof of your insurance', 'Just the certificate'],
                 ['Additional insured', 'The client is covered under your liability policy for claims arising from your work', 'An additional insured endorsement (blanket or scheduled)'],
                 ['Waiver of subrogation', 'Your insurer gives up the right to recover from the client after paying a claim', 'A waiver endorsement on the relevant policy'],
                 ['Primary and non-contributory', 'Your policy pays before the client&rsquo;s own insurance', 'Specific policy wording or endorsement'],
             ])
             + note('<p><b>Tip:</b> ask your insurer for <b>blanket</b> additional insured and waiver of subrogation endorsements &ldquo;where required by written contract.&rdquo; They save you from requesting a new endorsement for every job.</p>')),
            ('get', 'How to get a COI quickly',
             ol(['Ask your agent or insurer, or download one from your online account. Many online insurers issue them instantly.',
                 'Give the exact legal name and address of the certificate holder.',
                 'Say whether the client needs additional insured status, a waiver of subrogation or specific wording, and send the contract clause.',
                 'Check the dates, limits and names before forwarding it.'])),
            ('check', 'When you hire subcontractors: check their COI',
             '<p>Collect a certificate from every subcontractor before they start, check that the policies are current and the limits meet your contract, and diary the expiration dates. '
             'Because a certificate &ldquo;confers no rights,&rdquo; ask to be named as additional insured and keep a copy of the endorsement when the job justifies it. '
             'See our guide for <a href="/contractors/general-contractor-insurance/">general contractors</a>.</p>'),
        ],
        'faq': [
            ('How much does a certificate of insurance cost?', 'A standard certificate is usually free from your agent or insurer. Adding endorsements such as additional insured or waiver of subrogation can change your premium.'),
            ('Does a certificate of insurance prove coverage?', 'It shows coverage on the date it was issued, but it is information only and confers no rights on the holder. Policies can be canceled after a certificate is issued.'),
            ('What is the difference between a certificate holder and an additional insured?', 'A certificate holder only receives proof of insurance. An additional insured is actually covered by your policy for claims arising from your work, which requires an endorsement.'),
            ('What is an ACORD 25?', 'The standard certificate of liability insurance form used by most U.S. insurers and agents. It lists general liability, auto, umbrella and workers&rsquo; compensation coverage.'),
        ],
        'sources': [S_ACORD, S_SBA],
        'related': ['/insurance-basics/', '/contractors/general-contractor-insurance/', '/insurance-basics/contractor-bonds/'],
    },
    # ================================================================== bonds
    {
        'path': B + 'contractor-bonds/',
        'nav': 'Bonds vs insurance',
        'card': 'License bonds, janitorial bonds and performance bonds, and how they differ from insurance.',
        'title': 'Bonds vs Insurance for Small Business: What Contractors Need',
        'desc': 'How surety bonds differ from business insurance, the bonds contractors and cleaning companies are asked for, and what a bond really costs you after a claim.',
        'h1': 'Bonds vs Insurance: What Small Contractors Need to Know',
        'deck': '&ldquo;Licensed, bonded and insured&rdquo; sounds like three versions of the same thing. It isn&rsquo;t. A bond protects your customer, and you pay back any claim.',
        'crumbs': [('Insurance basics', B), ('Bonds vs insurance', None)],
        'image': img('construction'), 'caption': 'Construction work in progress',
        'sections': [
            ('difference', 'The key difference',
             table(['', 'Insurance', 'Surety bond'], [
                 ['Who it protects', 'You (the policyholder)', 'Your client, the public or a government agency'],
                 ['Number of parties', 'Two: you and the insurer', 'Three: you (principal), the obligee and the surety'],
                 ['After a claim', 'The insurer pays and absorbs the loss', 'The surety pays, then expects you to repay it'],
                 ['How price is set', 'Your risk and claims history', 'Mostly your credit and financial strength'],
             ])
             + '<p>Because the surety expects repayment, a bond works more like a line of credit than an insurance policy. Most sureties ask you to sign an indemnity agreement.</p>'),
            ('types', 'Bonds trade businesses are asked for',
             ul(['<b>Contractor license bonds</b>, required by many states and cities before they issue a contractor license, guarantee you&rsquo;ll follow licensing laws.',
                 '<b>Janitorial or business service bonds</b> (a type of fidelity bond) reimburse clients if an employee steals from them. Cleaning, home care and maid services are often asked for one.',
                 '<b>Bid, performance and payment bonds</b> guarantee you&rsquo;ll sign the contract, finish the work and pay subcontractors and suppliers. Public projects commonly require them.',
                 '<b>Permit bonds</b> required by some cities for work in the public right of way.'])),
            ('buy', 'How to get bonded',
             ol(['Find out exactly which bond, amount and form your state, city or client requires.',
                 'Apply through an insurance agent or a surety bond company; small license bonds are often issued quickly online.',
                 'Expect a premium based on the bond amount and your credit. Larger performance bonds need financial statements.',
                 'File the bond with the agency that requires it and keep it renewed.'])),
            ('both', 'Do you need both?',
             '<p>Usually yes. A bond doesn&rsquo;t pay for injuries or property damage your work causes; general liability does. And insurance doesn&rsquo;t satisfy a state&rsquo;s bond requirement. '
             'See <a href="/insurance-basics/">the business insurance types contractors use</a> and our guide to <a href="/trades/cleaning-business-insurance/">cleaning business insurance</a>, where both come up most.</p>'),
        ],
        'faq': [
            ('Is a bond the same as insurance?', 'No. Insurance protects you; a surety bond protects your client or the government, and you must repay the surety for any claim it pays.'),
            ('What does &ldquo;licensed, bonded and insured&rdquo; mean?', 'The business holds the required license, has posted any required surety bond, and carries liability insurance (and workers&rsquo; comp if it has employees).'),
            ('What is a janitorial bond?', 'A fidelity-type bond that reimburses a client if an employee of a cleaning business steals from them. Many require proof, such as a conviction, before they pay.'),
        ],
        'sources': [S_SBA],
        'related': ['/insurance-basics/', '/trades/cleaning-business-insurance/', '/contractors/general-contractor-insurance/'],
    },
    # ================================================================== workers comp small business
    {
        'path': C + 'workers-comp-for-small-business/', 'footer': True,
        'nav': 'Workers&rsquo; comp for small businesses',
        'card': 'When it&rsquo;s required, how premiums are calculated and how to keep them down.',
        'title': 'Workers Comp Insurance for Small Business: Rules and Costs',
        'desc': 'When small businesses must carry workers compensation, how premiums are calculated from payroll and class codes, state differences, and how to lower the cost.',
        'h1': 'Workers&rsquo; Compensation Insurance for Small Businesses',
        'deck': 'Workers&rsquo; comp is required in almost every state once you hire, and for trade businesses it is often the most expensive policy. Here is how it works and how premiums are set.',
        'crumbs': [('Contractors', C), ('Workers&rsquo; comp for small business', None)],
        'image': img('roofer'), 'caption': 'Roofing, one of the higher-risk trades for workers&rsquo; comp',
        'sections': [
            ('what', 'What workers&rsquo; comp covers',
             ul(['<b>Medical care</b> for work-related injuries and illnesses.',
                 '<b>Part of lost wages</b> while the employee recovers.',
                 '<b>Disability and death benefits</b> set by state law.',
                 '<b>Employer&rsquo;s liability</b>, which defends the business if an employee sues over a workplace injury.'])
             + '<p>In exchange, employees generally can&rsquo;t sue the employer for the injury itself. That trade-off is the reason most states make coverage mandatory.</p>'),
            ('required', 'When is it required?',
             '<p>The SBA lists workers&rsquo; compensation among the coverages businesses with employees must have, with details set by each state. Thresholds vary widely:</p>'
             + table(['State example', 'Rule'], [
                 ['Florida, construction', 'Required with one or more employees, including corporate officers and LLC members'],
                 ['Florida, non-construction', 'Required with four or more employees'],
                 ['Texas', 'Private employers can generally choose not to carry it, but must report non-coverage to the state'],
                 ['Most other states', 'Required with one or a few employees; check your state&rsquo;s workers&rsquo; comp agency'],
             ])
             + '<p>Construction trades often face stricter rules than other businesses, and general contractors may be responsible for the employees of uninsured subcontractors. Always confirm with your state agency.</p>'),
            ('price', 'How premiums are calculated',
             '<p>Workers&rsquo; comp is priced per $100 of payroll, using a <b>class code</b> that matches the work each employee does:</p>'
             + note('<p><b>Premium &asymp; (payroll &divide; 100) &times; class rate &times; experience modifier</b>, plus state fees and discounts.</p>', 'blue')
             + ul(['<b>Class codes</b> carry very different rates. Roofing and tree work sit near the top; clerical work near the bottom. Getting employees in the right class matters.',
                   '<b>Experience modification rate (EMR)</b> compares your claims to similar businesses. Below 1.0 lowers your premium; above 1.0 raises it. Many general contractors ask for your EMR.',
                   '<b>Payroll is estimated</b> at the start of the policy and audited at the end, so the final premium can go up or down.'])
             + f'<p>For a sense of scale, Insureon reports a median of {INSUREON["Workers&rsquo; compensation"]} a month for workers&rsquo; comp across its small business customers, but trade businesses with field crews usually pay far more than office-based ones.</p>'),
            ('lower', 'How to lower the cost',
             ol(['Classify payroll correctly, splitting clerical and sales staff from field work where the rules allow.',
                 'Report accurate payroll so the audit doesn&rsquo;t produce a surprise bill.',
                 'Run a written safety program and report injuries promptly; claims drive your experience modifier.',
                 'Collect certificates from subcontractors, or their uninsured workers may be added to your payroll at audit.',
                 'Look at pay-as-you-go billing to match premium to actual payroll.',
                 'If no insurer will write you, ask about your state&rsquo;s assigned-risk or residual market.'])),
            ('owners', 'Do owners need to be covered?',
             '<p>It depends on the state and your business structure. Sole proprietors and partners are often excluded unless they choose coverage, while corporate officers and LLC members may be counted as employees or may file for an exemption. '
             'In Florida, for example, construction corporate officers and LLC members count toward the one-employee threshold, and owners may opt out only by meeting the state&rsquo;s exemption rules. '
             'If you work alone, see <a href="/contractors/workers-comp-for-independent-contractors/">workers&rsquo; comp for independent contractors</a>.</p>'),
        ],
        'faq': [
            ('Do I need workers&rsquo; comp with one employee?', 'In many states, yes, especially in construction. Some states set higher thresholds for non-construction businesses, and Texas lets most private employers opt out. Check your state&rsquo;s workers&rsquo; comp agency.'),
            ('How much does workers&rsquo; comp cost for a small business?', f'It depends mainly on payroll and the class code for the work. Insureon reports a median of {INSUREON["Workers&rsquo; compensation"]} a month across its small business customers, but high-risk trades such as roofing pay much more per $100 of payroll.'),
            ('What is an experience modifier?', 'A factor that compares your past claims with similar businesses. A modifier below 1.0 lowers your premium and above 1.0 raises it. General contractors often ask subcontractors for their EMR.'),
            ('What happens at a workers&rsquo; comp audit?', 'The insurer checks your actual payroll and job classifications for the policy period and adjusts the premium. Uninsured subcontractors may be added to your payroll.'),
        ],
        'sources': [S_SBA, S_FL_WC, S_TX_WC, S_INSUREON],
        'related': ['/contractors/workers-comp-for-independent-contractors/', '/contractors/general-contractor-insurance/', '/trades/roofing-company-insurance/'],
    },
    # ================================================================== WC independent contractors
    {
        'path': C + 'workers-comp-for-independent-contractors/',
        'nav': 'Workers&rsquo; comp for independent contractors',
        'card': 'Whether a 1099 worker needs it, ghost policies, and what hiring contractors require.',
        'title': 'Workers Comp for Independent Contractors: Do You Need It?',
        'desc': 'Do independent contractors need workers compensation? How 1099 status works, when clients require coverage, ghost policies, exemptions and alternatives.',
        'h1': 'Workers&rsquo; Comp for Independent Contractors',
        'deck': 'Workers&rsquo; comp is built for employees, so a one-person trade business often doesn&rsquo;t legally need it. But many general contractors won&rsquo;t hire you without proof of coverage.',
        'crumbs': [('Contractors', C), ('Workers&rsquo; comp for independent contractors', None)],
        'image': img('handyman'), 'caption': 'A tradesperson at work',
        'sections': [
            ('need', 'Do independent contractors need workers&rsquo; comp?',
             '<p>Usually not by law, if you work alone. Workers&rsquo; comp laws require coverage for <i>employees</i>, and sole proprietors are often excluded unless they choose to cover themselves. '
             'In Florida, for instance, sole proprietors and partners don&rsquo;t count as employees unless they elect coverage. The picture changes as soon as you hire help, and construction trades often face stricter rules.</p>'),
            ('why', 'Why you may want it anyway',
             ul(['<b>General contractors require it.</b> If you can&rsquo;t show coverage, a GC&rsquo;s insurer may treat you as their employee at audit and charge them, so many GCs either require a certificate or deduct a fee.',
                 '<b>Your health insurance may not pay</b> for injuries suffered at work.',
                 '<b>Misclassification risk.</b> If you&rsquo;re really working like an employee, the hiring business may owe coverage for you.'])),
            ('status', 'Are you really an independent contractor?',
             '<p>The IRS looks at the whole relationship, grouping evidence into three categories: <b>behavioral control</b> (who controls how the work is done), <b>financial control</b> (who controls the business side, such as tools, expenses and payment), and the <b>type of relationship</b> (contracts, benefits, permanence). '
             'No single factor decides it. State workers&rsquo; comp agencies may apply their own tests, which can be stricter. If status is unclear, either party can ask the IRS for a determination on Form SS-8.</p>'),
            ('options', 'Your options',
             table(['Option', 'What it does', 'Good for'], [
                 ['Owner-only workers&rsquo; comp', 'Covers you as the owner if you elect coverage', 'Subcontractors whose GCs insist on a policy'],
                 ['&ldquo;Ghost&rdquo; or minimum-premium policy', 'A policy with no covered payroll, mainly to produce a certificate; it usually doesn&rsquo;t cover the owner', 'Meeting a certificate requirement at low cost, where allowed'],
                 ['State exemption certificate', 'Official exemption from coverage for qualifying owners', 'States that offer exemptions, such as Florida'],
                 ['Occupational accident insurance', 'Pays medical and disability benefits for work injuries; not workers&rsquo; comp', '1099 drivers and others whose clients accept it'],
                 ['Disability insurance', 'Replaces income if you can&rsquo;t work, on or off the job', 'Self-employed people protecting income'],
             ])
             + '<p>Before buying a ghost policy, confirm the general contractor will accept it, and understand that it typically won&rsquo;t pay if <i>you</i> are hurt.</p>'),
            ('hire', 'If you hire help',
             '<p>Once you take on employees, even part-time, you&rsquo;re an employer and your state&rsquo;s rules apply. Paying helpers as 1099 contractors when they work like employees is a common and costly mistake. '
             'See <a href="/contractors/workers-comp-for-small-business/">workers&rsquo; comp for small businesses</a> and <a href="/contractors/independent-contractor-insurance/">insurance for independent contractors</a>.</p>'),
        ],
        'faq': [
            ('Do 1099 contractors need workers&rsquo; comp?', 'Often not by law if they work alone, because workers&rsquo; comp covers employees. But many general contractors require proof of coverage before hiring them, and rules differ by state, especially in construction.'),
            ('What is a ghost workers&rsquo; comp policy?', 'An informal name for a minimum-premium policy with no covered employees, bought mainly to provide a certificate. It usually doesn&rsquo;t cover the owner&rsquo;s own injuries.'),
            ('Can an independent contractor buy workers&rsquo; comp for themselves?', 'In many states, yes, by electing owner coverage. Rules on sole proprietors, partners, officers and LLC members vary by state.'),
            ('How does the IRS decide if someone is an independent contractor?', 'It weighs behavioral control, financial control and the type of relationship. No single factor decides, and Form SS-8 can be used to request an official determination.'),
        ],
        'sources': [S_IRS, S_FL_WC, S_TX_WC],
        'related': ['/contractors/independent-contractor-insurance/', '/contractors/workers-comp-for-small-business/', '/contractors/general-contractor-insurance/'],
    },
    # ================================================================== independent contractor insurance
    {
        'path': C + 'independent-contractor-insurance/', 'footer': True,
        'nav': 'Insurance for independent contractors',
        'card': 'The coverage a one-person trade business needs, and what clients will ask for.',
        'title': 'Insurance for Independent Contractors: What You Need',
        'desc': 'The insurance independent contractors and 1099 tradespeople need: general liability, tools, auto, workers comp options, and what your clients will require.',
        'h1': 'Insurance for Independent Contractors',
        'deck': 'Working for yourself means no employer&rsquo;s policy to fall back on. Here is the coverage a one-person trade business actually needs, in order of priority.',
        'crumbs': [('Contractors', C), ('Independent contractors', None)],
        'image': img('handyman'), 'caption': 'A self-employed tradesperson',
        'sections': [
            ('priority', 'Coverage in order of priority',
             table(['Coverage', 'Why', 'Priority'], [
                 ['General liability', 'Pays if your work injures someone or damages their property; most clients require it', 'Essential'],
                 ['Commercial or business-use auto', 'Personal auto policies often limit business use', 'Essential if you drive to jobs'],
                 ['Tools and equipment', 'Replaces stolen or damaged tools, which can be your whole livelihood', 'High'],
                 ['Disability or occupational accident', 'Replaces income if you can&rsquo;t work', 'High'],
                 ['Workers&rsquo; comp (owner-only)', 'Often required by general contractors', 'When clients require it'],
                 ['Professional liability (E&amp;O)', 'Covers advice, design or inspection mistakes', 'If you design, inspect or consult'],
                 ['Health insurance', 'Covers medical care on and off the job', 'Essential (separate from business insurance)'],
             ])),
            ('clients', 'What clients and general contractors will ask for',
             ul(['A <a href="/insurance-basics/certificate-of-insurance/">certificate of insurance</a> showing general liability, often $1 million per occurrence and $2 million aggregate.',
                 'Additional insured status and a waiver of subrogation for larger jobs.',
                 'Proof of workers&rsquo; comp or an exemption, especially in construction. See <a href="/contractors/workers-comp-for-independent-contractors/">workers&rsquo; comp for independent contractors</a>.',
                 'A business license or contractor license number, and sometimes a bond.'])),
            ('status', 'Make sure you&rsquo;re really independent',
             '<p>The IRS weighs behavioral control, financial control and the type of relationship to decide whether a worker is an employee or an independent contractor. '
             'If a client controls how, when and where you work and supplies your tools, you may legally be an employee, which changes who must insure you.</p>'),
            ('cost', 'What it costs',
             f'<p>Insureon reports a median general liability premium of {INSUREON["General liability"]} a month ({INSUREON_GL_YEAR} a year) across its small business customers. '
             'Trade contractors usually pay more than that median because of their risk class. Price depends on your trade, revenue, location, claims history and limits. '
             'See our <a href="/costs/small-business-insurance-cost/">cost guide</a> and find your trade in the <a href="/trades/">trade directory</a>.</p>'),
        ],
        'faq': [
            ('What insurance do I need as a 1099 contractor?', 'General liability first, then business-use auto if you drive to jobs, tools coverage and income protection. Add workers&rsquo; comp or professional liability when clients or your work require it.'),
            ('Do independent contractors need general liability insurance?', 'It isn&rsquo;t generally required by federal law, but most clients and general contractors require it, and many state contractor licenses do too.'),
            ('Does my personal auto insurance cover driving to jobs?', 'Often only partly. Many personal policies exclude or limit business use, especially for work trucks or hauling equipment. Tell your insurer how you use the vehicle.'),
        ],
        'sources': [S_IRS, S_SBA, S_INSUREON],
        'related': ['/contractors/workers-comp-for-independent-contractors/', '/insurance-basics/certificate-of-insurance/', '/trades/handyman-insurance/'],
    },
    # ================================================================== general contractor
    {
        'path': C + 'general-contractor-insurance/', 'footer': True,
        'nav': 'General contractor insurance',
        'card': 'The policies GCs carry, managing subcontractor risk, and builder&rsquo;s risk.',
        'title': 'Insurance for General Contractors: Coverage and Sub Risk',
        'desc': 'Insurance for general contractors: liability, workers comp, builder&rsquo;s risk, umbrella and bonds, plus how to manage subcontractor certificates and audits.',
        'h1': 'Insurance for General Contractors',
        'deck': 'A general contractor answers for the whole job: its own crew, every subcontractor and the building itself until it&rsquo;s handed over. Here is how GCs structure their coverage.',
        'crumbs': [('Contractors', C), ('General contractors', None)],
        'image': img('construction'), 'caption': 'House framing on a residential job',
        'sections': [
            ('core', 'Core coverage for general contractors',
             table(['Policy', 'Why a GC needs it'], [
                 ['Commercial general liability', 'Third-party injury and property damage, including completed operations after handover'],
                 ['Workers&rsquo; compensation', 'Your employees, and potentially uninsured subcontractors&rsquo; workers at audit'],
                 ['Commercial auto', 'Trucks and trailers, plus hired and non-owned auto'],
                 ['Builder&rsquo;s risk', 'The structure and materials during construction, against fire, theft, wind and vandalism'],
                 ['Contractor&rsquo;s equipment', 'Tools and heavy equipment on and off site'],
                 ['Commercial umbrella', 'Higher limits that owners and lenders often require'],
                 ['Professional liability', 'Design-build or construction management work'],
                 ['License, performance and payment bonds', 'Licensing and public or bonded private projects'],
             ])),
            ('subs', 'Managing subcontractor risk',
             '<p>Uninsured or underinsured subcontractors are one of the biggest hidden costs for a GC. At audit, an insurer may add an uninsured sub&rsquo;s payroll to your workers&rsquo; comp or liability exposure, and a sub&rsquo;s accident can land on your policy.</p>'
             + ol(['Require a <a href="/insurance-basics/certificate-of-insurance/">certificate of insurance</a> from every sub before they start, and track expiration dates.',
                   'Require additional insured status on the sub&rsquo;s general liability, including completed operations, and a waiver of subrogation.',
                   'Put insurance requirements and indemnity in a written subcontract.',
                   'Check workers&rsquo; comp or a valid exemption for each sub, especially in states with strict construction rules.'])),
            ('builders', 'Builder&rsquo;s risk',
             '<p>Builder&rsquo;s risk insures the project itself while it&rsquo;s under construction. The contract decides whether the owner or the GC buys it. Check what causes of loss it covers (theft of materials and wind are common gaps), when it ends, and whether it covers existing structures in a remodel.</p>'),
            ('limits', 'Limits clients ask for',
             '<p>Residential clients rarely specify limits, but commercial owners, property managers and lenders usually do. $1 million per occurrence and $2 million aggregate on general liability is common, with umbrella coverage on top for larger jobs. '
             'Read the insurance section of every contract before you bid; endorsement costs can change your price.</p>'),
            ('cost', 'What general contractor insurance costs',
             '<p>Cost depends on revenue, payroll, the share of work you subcontract, the type of construction and your claims history. Read our guide to <a href="/contractors/general-contractor-insurance-cost/">general contractor insurance costs</a> for the factors that move the price.</p>'),
        ],
        'faq': [
            ('What insurance does a general contractor need?', 'General liability, workers&rsquo; compensation, commercial auto, contractor&rsquo;s equipment and often builder&rsquo;s risk, an umbrella and bonds. Contracts and licensing rules usually set the minimums.'),
            ('Does a general contractor&rsquo;s insurance cover subcontractors?', 'Not their own businesses. But if a sub is uninsured, the GC&rsquo;s insurer may charge for the sub&rsquo;s payroll at audit, and the GC can be sued over the sub&rsquo;s work. That&rsquo;s why GCs require certificates and additional insured status.'),
            ('Who pays for builder&rsquo;s risk insurance?', 'Whoever the contract says: sometimes the owner, sometimes the general contractor.'),
            ('What limits do general contractors need?', 'Commonly $1 million per occurrence and $2 million aggregate for general liability, with an umbrella for larger or commercial jobs. Contracts and licensing boards set the actual minimums.'),
        ],
        'sources': [S_SBA, S_ACORD, S_FL_WC],
        'related': ['/contractors/general-contractor-insurance-cost/', '/insurance-basics/certificate-of-insurance/', '/contractors/workers-comp-for-small-business/'],
    },
    {
        'path': C + 'general-contractor-insurance-cost/',
        'nav': 'General contractor insurance cost',
        'card': 'What moves the price for a GC, and how to keep audits from surprising you.',
        'title': 'General Contractor Insurance Cost: What Drives the Price',
        'desc': 'What general contractor insurance costs depends on revenue, payroll, subcontracting and claims. Here is how each policy is priced and how to lower the premium.',
        'h1': 'How Much Does General Contractor Insurance Cost?',
        'deck': 'Two general contractors with the same revenue can pay very different premiums. The difference usually comes down to payroll, how much work is subcontracted and how well the subs are insured.',
        'crumbs': [('Contractors', C), ('General contractor insurance cost', None)],
        'image': img('construction'), 'caption': 'A residential construction site',
        'sections': [
            ('benchmarks', 'Benchmarks to start from',
             '<p>Insureon publishes median monthly premiums across its small business customers. They are a starting point, not a quote: general contractors typically pay more than the all-industry median.</p>'
             + table(['Policy', 'Insureon median per month (all small businesses)'], [[k, v] for k, v in INSUREON.items()])),
            ('how', 'How each policy is priced',
             table(['Policy', 'Main rating basis', 'What raises it'], [
                 ['General liability', 'Revenue or payroll, by classification', 'Residential new construction, height work, uninsured subs, claims'],
                 ['Workers&rsquo; comp', 'Payroll per $100 by class code &times; experience modifier', 'High-risk classes, poor claims history, uninsured subs at audit'],
                 ['Commercial auto', 'Vehicles, drivers and radius', 'Heavy trucks, young drivers, violations'],
                 ['Builder&rsquo;s risk', 'Project value and construction type', 'Wood frame, coastal or wildfire locations'],
                 ['Equipment', 'Value of tools and equipment', 'Theft history, unsecured storage'],
             ])),
            ('lower', 'How general contractors lower the cost',
             ol(['Collect certificates and additional insured endorsements from every sub; audits are where uninsured subs get expensive.',
                 'Classify payroll correctly and keep good records for the audit.',
                 'Keep a written safety program and manage claims to improve your experience modifier.',
                 'Choose higher deductibles where cash flow allows.',
                 'Bundle policies with one carrier or package program for your trade.',
                 'Shop through an agent who specializes in construction at least every few years.'])),
            ('audit', 'Why the final bill can change',
             '<p>General liability and workers&rsquo; comp are usually auditable. You pay a deposit based on estimated revenue or payroll, and the insurer adjusts the premium after the policy ends based on actual figures. '
             'Report estimates honestly and set money aside if the year is busier than expected. See <a href="/contractors/workers-comp-for-small-business/">how workers&rsquo; comp premiums work</a>.</p>'),
        ],
        'faq': [
            ('How much is general liability insurance for a general contractor?', 'It depends on revenue, the type of construction, subcontracting and claims. Insureon&rsquo;s median for all small businesses is $45 a month, and general contractors usually pay more than that median.'),
            ('Why did my contractor insurance go up after the audit?', 'Your actual revenue or payroll was higher than estimated, or uninsured subcontractors were added to your exposure. Collect certificates from subs to avoid the second problem.'),
            ('Is general contractor insurance tax deductible?', 'Business insurance premiums are generally deductible as a business expense. Check with a tax professional for your situation.'),
        ],
        'sources': [S_INSUREON, S_SBA],
        'related': ['/contractors/general-contractor-insurance/', '/costs/small-business-insurance-cost/', '/contractors/workers-comp-for-small-business/'],
    },
    # ================================================================== cost
    {
        'path': K + 'small-business-insurance-cost/', 'footer': True,
        'nav': 'What business insurance costs',
        'card': 'Median premiums by policy, and the factors that move the price for trades.',
        'title': 'How Much Is Insurance for a Small Business? Costs by Policy',
        'desc': 'How much small business insurance costs: median monthly premiums for general liability, workers comp, BOP and more, and why trade businesses pay more or less.',
        'h1': 'How Much Does Small Business Insurance Cost?',
        'deck': 'Published median premiums give you a starting point, but a trade business&rsquo;s price depends far more on its work, payroll and claims than on any average.',
        'crumbs': [('Costs', None)],
        'image': img('contractor_truck'), 'caption': 'A trade business vehicle',
        'sections': [
            ('medians', 'Median premiums by policy',
             f'<p>Insureon, an online insurance agency, publishes the median cost of policies bought by 100,000 of its small business customers. These are the figures it reports per month:</p>'
             + table(['Policy', 'Median per month'], [[k, v] for k, v in INSUREON.items()])
             + f'<p>That works out to about {INSUREON_GL_YEAR} a year for general liability and {INSUREON_BOP_YEAR} a year for a business owner&rsquo;s policy. Insureon&rsquo;s customers include many low-risk office businesses, so trade businesses with field work usually pay more.</p>'),
            ('liability', 'How much is liability insurance for a small business?',
             '<p>For general liability, the biggest price drivers for a trade business are:</p>'
             + ul(['<b>Your trade classification:</b> roofing, tree work and remodeling cost more than cleaning or painting interiors.',
                   '<b>Revenue or payroll</b>, which most liability policies use as the rating base.',
                   '<b>Limits:</b> $1 million per occurrence / $2 million aggregate is standard; higher limits cost more.',
                   '<b>Location:</b> state and county affect claim costs and legal environment.',
                   '<b>Claims history</b> and years in business.',
                   '<b>Subcontracting</b>, especially to uninsured subs.'])),
            ('other', 'What drives the other policies',
             table(['Policy', 'Main price driver'], [
                 ['Workers&rsquo; comp', 'Payroll and class code, adjusted by your experience modifier'],
                 ['Commercial auto', 'Number and type of vehicles, drivers&rsquo; records, radius and cargo'],
                 ['Tools and equipment', 'Value of tools and theft risk'],
                 ['Professional liability', 'Type of service, revenue and claims history'],
                 ['Bonds', 'Bond amount and your credit'],
             ])),
            ('save', 'How trade businesses keep premiums down',
             ol(['Bundle general liability and property in a BOP if you qualify.',
                 'Describe your work accurately so you&rsquo;re classified correctly, and avoid exclusions that leave you uninsured.',
                 'Raise deductibles where it makes sense.',
                 'Collect certificates from subcontractors.',
                 'Keep a clean claims record and a written safety program.',
                 'Compare quotes from a specialist agent and an online broker every renewal.'])),
        ],
        'faq': [
            ('How much is small business insurance per month?', 'Insureon reports median monthly premiums of $45 for general liability, $83 for a business owner&rsquo;s policy and $54 for workers&rsquo; comp across its small business customers. Trade businesses usually pay more than these medians.'),
            ('How much is liability insurance for a small contractor?', 'It depends on the trade, revenue, limits, location and claims. The $45-a-month median is for all small businesses; contractors in higher-risk trades pay more.'),
            ('Is business insurance cheaper if I pay annually?', 'Many insurers offer a discount or avoid installment fees when you pay in full, but terms vary by insurer.'),
        ],
        'sources': [S_INSUREON, S_SBA],
        'related': ['/insurance-basics/', '/contractors/general-contractor-insurance-cost/', '/trades/'],
    },
]

# ================================================================== trucks
TRUCKS = [
    {
        'path': T + 'box-truck-insurance/', 'footer': True,
        'nav': 'Box truck insurance',
        'card': 'Liability, cargo and physical damage for box trucks, plus federal minimums.',
        'title': 'Box Truck Insurance: Coverage, Federal Rules and Cost',
        'desc': 'Box truck insurance explained: liability, cargo and physical damage coverage, federal minimums for for-hire carriers, USDOT rules and what drives the cost.',
        'h1': 'Box Truck Insurance: What You Need and What It Costs',
        'deck': 'Whether you run a moving business, deliver freight under your own authority or haul your own equipment, a box truck usually needs a commercial policy. What kind depends on how you use it.',
        'crumbs': [('Trucks', T), ('Box truck insurance', None)],
        'image': img('box_truck'), 'caption': 'A box truck',
        'sections': [
            ('use', 'How you use the truck decides the policy',
             table(['Use', 'Typical coverage', 'Federal rules'], [
                 ['Carrying your own tools and materials (private carrier)', 'Commercial auto liability and physical damage', 'USDOT number if over 10,001 lbs and crossing state lines'],
                 ['Hauling other people&rsquo;s freight for pay (for-hire)', 'Primary liability meeting federal minimums, motor truck cargo, physical damage', 'USDOT number and operating authority for interstate work'],
                 ['Under a carrier&rsquo;s authority (leased on)', 'Often non-trucking liability and physical damage; the carrier provides primary liability', 'Depends on the lease agreement'],
                 ['Household goods moving', 'Liability, cargo, physical damage; valuation obligations to customers', 'Interstate movers must offer valuation options'],
             ])),
            ('coverages', 'Box truck coverages explained',
             ul(['<b>Primary auto liability</b> pays for injuries and damage you cause to others. It&rsquo;s required by law.',
                 '<b>Physical damage</b> (collision and comprehensive) covers your truck. Lenders require it on financed trucks.',
                 '<b>Motor truck cargo</b> covers freight you haul for others against damage or theft.',
                 '<b>Non-trucking liability</b> covers a leased-on truck when it&rsquo;s not under dispatch.',
                 '<b>General liability</b> covers business risks off the road, such as damage at a customer&rsquo;s dock.',
                 '<b>Uninsured/underinsured motorist</b> and <b>medical payments</b>, where available.'])),
            ('federal', 'Federal minimum liability for for-hire carriers',
             '<p>Under 49 CFR 387.9, for-hire motor carriers in interstate commerce using vehicles of 10,001 pounds or more must carry at least these liability limits:</p>'
             + FMCSA_TABLE
             + '<p>The FMCSA also says carriers operating vehicles of 10,001 pounds or more in interstate commerce need a USDOT number, and many states require one for intrastate carriers too. Many box trucks are rated just above or below 10,001 pounds, so check your truck&rsquo;s GVWR on the door sticker.</p>'),
            ('cost', 'What box truck insurance costs',
             '<p>Box truck premiums vary widely, so be wary of any single &ldquo;average.&rdquo; The main factors are:</p>'
             + ul(['Whether you&rsquo;re for-hire under your own authority (usually the most expensive) or a private carrier.',
                   'New authority versus years in business. New ventures often pay much more in their first years.',
                   'Drivers&rsquo; records and experience.',
                   'Cargo type, operating radius and where the truck is garaged.',
                   'Limits, deductibles and the truck&rsquo;s value.'])
             + '<p>Get quotes from agents who specialize in trucking and compare them on identical limits. See <a href="/trucks/">all truck insurance guides</a>.</p>'),
            ('moving', 'If you move household goods',
             '<p>Interstate household goods movers must offer customers two valuation options: <b>Full Value Protection</b>, where the mover is liable for the replacement value of lost or damaged goods, or <b>Released Value</b>, which is free but limits liability to 60 cents per pound per article, according to the FMCSA. '
             'Valuation is not insurance, so check that your cargo coverage supports the liability you take on. See <a href="/trades/moving-company-insurance/">moving company insurance</a>.</p>'),
        ],
        'faq': [
            ('Do I need commercial insurance for a box truck?', 'Almost always if you use it for business. Personal auto policies usually exclude larger trucks and business use, and for-hire carriers must meet federal or state minimums.'),
            ('What is the minimum insurance for a box truck?', 'For-hire interstate carriers hauling non-hazardous property in vehicles of 10,001 pounds or more need at least $750,000 in liability under 49 CFR 387.9. State minimums apply to other trucks.'),
            ('Does a box truck need a USDOT number?', 'If it has a GVWR of 10,001 pounds or more and operates in interstate commerce, yes. Many states also require USDOT numbers for intrastate carriers.'),
            ('Why is box truck insurance so expensive?', 'Trucks cause costly accidents, many box truck businesses are new ventures with no track record, and cargo and federal minimums add cost. Experience, clean drivers and a few claim-free years usually bring the price down.'),
        ],
        'sources': [S_FMCSA_387, S_FMCSA_DOT, S_FMCSA_MOVE],
        'related': ['/trucks/dump-truck-insurance/', '/trades/moving-company-insurance/', '/insurance-basics/'],
    },
    {
        'path': T + 'dump-truck-insurance/',
        'nav': 'Dump truck insurance',
        'card': 'Coverage for owner-operators and contractors hauling gravel, dirt and debris.',
        'title': 'Dump Truck Insurance: Coverage for Owner-Operators',
        'desc': 'Dump truck insurance for owner-operators and contractors: liability, physical damage, cargo, general liability and what makes dump truck premiums higher.',
        'h1': 'Dump Truck Insurance for Owner-Operators and Contractors',
        'deck': 'Dump trucks work on job sites and public roads, so they need coverage for both. Here is how owner-operators and contractors put a policy together.',
        'crumbs': [('Trucks', T), ('Dump truck insurance', None)],
        'image': img('dump_truck'), 'caption': 'A dump truck',
        'sections': [
            ('coverages', 'Coverage a dump truck needs',
             table(['Coverage', 'What it covers'], [
                 ['Commercial auto liability', 'Injuries and damage caused on the road; required by law'],
                 ['Physical damage', 'The truck and its body against collision, fire, theft and vandalism'],
                 ['General liability', 'Damage at the job site, such as a driveway cracked while dumping'],
                 ['Motor truck cargo', 'Loads you haul for others (aggregate is often low-value, so needs vary)'],
                 ['Equipment or inland marine', 'Attached equipment and tools'],
                 ['Workers&rsquo; comp', 'Employees, including drivers'],
             ])),
            ('risks', 'Risks specific to dump trucks',
             ul(['<b>Rollover and tip-over</b> while dumping on uneven ground.',
                 '<b>Falling or spilling debris</b> damaging cars behind you, such as a cracked windshield from loose gravel.',
                 '<b>Overhead contact</b> with power lines when the bed is raised.',
                 '<b>Property damage at the dump site</b>, like cracked driveways or damaged landscaping.'])
             + note('<p>Ask how your policy handles property damage at the job site: auto liability may apply while the truck is &ldquo;in use,&rdquo; and general liability may cover the rest. Gaps between the two are common.</p>')),
            ('federal', 'Federal and state rules',
             '<p>Dump trucks hauling for hire across state lines with a GVWR of 10,001 pounds or more need a USDOT number and must meet the federal minimum liability of $750,000 for non-hazardous property under 49 CFR 387.9. '
             'Many dump trucks work only within one state, where state minimums and permit rules apply. Check with your state&rsquo;s motor carrier agency.</p>' + FMCSA_TABLE),
            ('cost', 'What drives dump truck premiums',
             ul(['Years in business and driver experience.', 'Hauling radius and whether you cross state lines.', 'Truck value and age.', 'Claims and violations.', 'Whether you haul for hire or only for your own projects.'])
             + '<p>See also <a href="/trucks/box-truck-insurance/">box truck insurance</a> and <a href="/contractors/general-contractor-insurance/">general contractor insurance</a>.</p>'),
        ],
        'faq': [
            ('How much is dump truck insurance?', 'It varies widely with experience, radius, truck value and claims. New owner-operators typically pay the most. Compare quotes from trucking specialists on identical limits.'),
            ('Do dump trucks need cargo insurance?', 'Not always. Aggregate loads are often low in value, but contracts may still require motor truck cargo coverage.'),
            ('Does auto insurance cover damage while dumping?', 'It depends on the policy wording. Damage while the truck is in use may fall under auto liability, while other job-site damage falls under general liability. Ask your agent how gaps are handled.'),
        ],
        'sources': [S_FMCSA_387, S_FMCSA_DOT],
        'related': ['/trucks/box-truck-insurance/', '/contractors/general-contractor-insurance/', '/insurance-basics/'],
    },
    {
        'path': T + 'tow-truck-insurance/',
        'nav': 'Tow truck insurance',
        'card': 'On-hook, garagekeepers and liability for towing businesses.',
        'title': 'Tow Truck Insurance: On-Hook, Garagekeepers and Liability',
        'desc': 'Tow truck insurance explained: on-hook towing coverage, garagekeepers for stored vehicles, auto liability and physical damage, and what drives the cost.',
        'h1': 'Tow Truck Insurance: What Towing Businesses Need',
        'deck': 'A towing business is responsible for its own trucks and for every customer&rsquo;s car it hooks, carries or stores. That takes a few coverages most other trucks never need.',
        'crumbs': [('Trucks', T), ('Tow truck insurance', None)],
        'image': img('tow_truck'), 'caption': 'A tow truck',
        'sections': [
            ('coverages', 'Coverage towing businesses need',
             table(['Coverage', 'What it covers', 'Why towers need it'], [
                 ['Commercial auto liability', 'Injuries and damage you cause on the road', 'Required by law; motor clubs and police rotation lists often require higher limits'],
                 ['On-hook (towing) coverage', 'Damage to a customer&rsquo;s vehicle while it&rsquo;s being towed or carried', 'Auto liability usually excludes property in your care'],
                 ['Garagekeepers', 'Customer vehicles stored at your lot against fire, theft and vandalism', 'Impound and storage yards'],
                 ['Physical damage', 'Your trucks and equipment', 'Lenders require it'],
                 ['General liability', 'Business premises and roadside operations off the truck', 'Slip-and-falls at your lot'],
                 ['Workers&rsquo; comp', 'Drivers and yard staff', 'Roadside work is high risk'],
             ])),
            ('onhook', 'Why on-hook coverage matters',
             '<p>Your auto liability policy pays for damage you cause to <i>other people&rsquo;s</i> property, but it usually excludes property in your care, custody or control, which includes the car on your hook. '
             'On-hook coverage fills that gap. Check the limit per vehicle; a standard limit may not cover a high-value vehicle.</p>'),
            ('requirements', 'Who sets your requirements',
             ul(['Federal and state minimum liability for your truck class and the type of towing you do.', 'Police and municipal rotation lists, which often set their own limits.',
                 'Motor clubs and roadside assistance networks.', 'Lenders on financed trucks.'])),
            ('cost', 'What drives the cost',
             ul(['Type of towing: light-duty, heavy-duty, flatbed, repossession.', 'Number and value of trucks.', 'Driver records and experience.',
                 'On-hook and garagekeepers limits.', 'Claims history.'])
             + '<p>See also <a href="/trades/auto-repair-shop-insurance/">auto repair shop insurance</a>, where garagekeepers coverage also comes up, and <a href="/trucks/">all truck guides</a>.</p>'),
        ],
        'faq': [
            ('What is on-hook towing insurance?', 'Coverage for damage to a customer&rsquo;s vehicle while it is attached to or carried by your tow truck. Standard auto liability usually excludes it.'),
            ('What is garagekeepers insurance?', 'Coverage for customers&rsquo; vehicles in your care at your premises, such as a storage or impound lot, against fire, theft, vandalism and similar losses.'),
            ('How much is tow truck insurance?', 'It varies with truck type, the work you do, limits required by police lists and motor clubs, and your experience. Heavy-duty and repossession towing usually cost more.'),
        ],
        'sources': [S_FMCSA_387, S_FMCSA_DOT],
        'related': ['/trucks/box-truck-insurance/', '/trades/auto-repair-shop-insurance/', '/insurance-basics/'],
    },
    {
        'path': T + 'food-truck-insurance/',
        'nav': 'Food truck insurance',
        'card': 'Auto, liability, equipment and spoilage coverage for mobile food businesses.',
        'title': 'Food Truck Insurance: What It Covers and What Events Require',
        'desc': 'Food truck insurance explained: commercial auto, general and product liability, kitchen equipment, spoilage and the coverage events and commissaries require.',
        'h1': 'Food Truck Insurance: Coverage for a Kitchen on Wheels',
        'deck': 'A food truck is a vehicle, a restaurant and a piece of expensive equipment at the same time. A good policy covers all three, plus whatever the event organizer asks for.',
        'crumbs': [('Trucks', T), ('Food truck insurance', None)],
        'image': img('food_truck'), 'caption': 'A food truck',
        'sections': [
            ('coverages', 'Coverage a food truck needs',
             table(['Coverage', 'What it covers'], [
                 ['Commercial auto', 'Accidents while driving; personal auto policies usually exclude a food truck'],
                 ['General liability', 'Customer injuries and property damage while serving'],
                 ['Product liability', 'Foodborne illness and injury from what you sell (often part of GL)'],
                 ['Equipment / inland marine', 'Kitchen equipment, generators and the custom build-out'],
                 ['Spoilage', 'Food lost after a power or refrigeration failure'],
                 ['Workers&rsquo; comp', 'Employees; burns and cuts are common'],
                 ['Liquor liability', 'If you serve alcohol'],
             ])),
            ('events', 'What events and venues require',
             ul(['A <a href="/insurance-basics/certificate-of-insurance/">certificate of insurance</a> naming the organizer, venue or city as additional insured.',
                 'Minimum liability limits, often $1 million per occurrence.', 'Proof of commercial auto and workers&rsquo; comp.', 'Fire safety and health permits, which are separate from insurance.'])
             + note('<p>Ask your insurer for blanket additional insured coverage so you can add event organizers quickly without paying for each endorsement.</p>')),
            ('risks', 'Risks specific to food trucks',
             ul(['Fires from fryers, propane and generators.', 'Burns, slips and cuts in a tight kitchen.', 'Foodborne illness claims.', 'Collisions and damage to the build-out while driving or parking.', 'Theft of equipment overnight.'])),
            ('cost', 'What drives the cost',
             ul(['The value of the truck and build-out.', 'Cooking methods (open flame and deep frying cost more).', 'Liability limits and number of events.', 'Driving radius and where the truck is parked overnight.', 'Employees and payroll.'])
             + '<p>See <a href="/costs/small-business-insurance-cost/">what business insurance costs</a> for published median premiums by policy.</p>'),
        ],
        'faq': [
            ('Do food trucks need commercial auto insurance?', 'Yes, in almost every case. Personal auto policies usually exclude vehicles used as a business, especially with commercial kitchen equipment.'),
            ('What insurance do I need for a food truck at events?', 'Usually general liability of at least $1 million per occurrence with the organizer named as additional insured, plus commercial auto and workers&rsquo; comp. Check each event&rsquo;s vendor requirements.'),
            ('Does food truck insurance cover equipment?', 'Only if you add equipment or inland marine coverage, or the auto policy includes the build-out. Confirm the custom equipment is listed.'),
        ],
        'sources': [S_SBA, S_ACORD],
        'related': ['/insurance-basics/certificate-of-insurance/', '/trucks/box-truck-insurance/', '/costs/small-business-insurance-cost/'],
    },
]
GUIDES += TRUCKS
