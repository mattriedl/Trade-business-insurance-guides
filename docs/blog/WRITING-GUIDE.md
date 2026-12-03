# Trade Insurance Guide blog: writing and publishing guide

The rulebook for every article on /blog/. The scheduled blog task follows it end to end; a human writer should too.

The site is an independent, plain-English resource for people who **run trade, contracting and owner-operator businesses**
(cleaners, painters, plumbers, electricians, roofers, landscapers, movers, truckers and so on).
Insurance is a "your money or your life" (YMYL) topic: Google holds it to a high standard for accuracy and trust.
Every article must be accurate, specific, sourced and genuinely more useful than what ranks on page one today.

---

## 0. Quality first (read this before every run)

The blog posts **twice a week** on purpose. In late November 2026 Google pulled
back search visibility on Matt's newest sites right after a burst of fast publishing.
Fewer, clearly better articles is the response. Every article must earn its place.

1. **Information gain or no article.** Before writing, read the top 5 results for the
   primary keyword (get_serp_results, then open them). Write down at least **3 specific
   things this article will give the reader that none of them do**: for example verified
   current dates, prices or hours; a comparison table built from official data; local
   details only a well-researched guide would have; a worked example; a decision
   checklist. If you can't find 3, choose a different topic.
2. **Refresh before you add.** If an existing article on this site already covers half or
   more of the search intent, don't write a near-duplicate. Improve that article instead
   (new verified facts, sections, FAQ entries, photos, an updated date) and report the run
   as a refresh. A refresh counts as this run's post.
3. **Can't beat page one? Skip it.** If page one is all official sites or huge publishers
   answering the question well, pick another backlog topic.
4. **No padding.** No generic intros, no restating the question, nothing written only to
   reach a word count. If a topic is fully answered in fewer words than the range, add
   real depth (tables, examples, specifics) or choose a bigger topic. Never pad.
5. **Every specific claim comes from a source you actually opened** during this run.
6. **One article per run, never more.** Don't change the schedule or publish extra posts.
7. In the final report, list the 3+ information-gain points and whether this was a new
   article or a refresh.

---

## 1. Choose the topic and keywords (OpenSEO + web search)

OpenSEO project: **Trade Business Insurance Guides**, `c0931501-a6e5-46aa-a2db-aedb653f3a7e` (US / English).
Never use another site's project. Budget about 150-400 credits per article; never start a batch over 2,000.

1. Read `docs/blog/topics.md` and the `keywords` of every article in `data/blog_articles.json`. Never reuse another
   article's primary keyword or search intent, and don't duplicate a guide or trade page (the site already has
   coverage basics, certificates of insurance, bonds, workers' comp for small businesses and for independent
   contractors, insurance for independent and general contractors, general contractor costs, small business
   insurance costs, box/dump/tow/food truck insurance, and a page for each trade in `content/trades.py`).
2. Check timing. Seasonal topics publish 2-6 weeks before their peak: starting a business and licensing (January),
   lawn care and landscaping (February-March), storm-season contractor rules and fraud (May-June),
   snow removal (September-October), tax deductions and 1099s (December-January).
3. Prefer topics close to insurance and money, where advertisers pay well: starting and licensing a trade business,
   insurance a specific trade or situation needs, contracts and certificates, workers' comp and payroll, claims,
   trucks and equipment. Generic small-business topics with no trade angle are out of scope.
4. Confirm the candidate with OpenSEO: `research_keywords` (1-3 seeds), `get_keyword_metrics` on the shortlist,
   `get_search_console_performance` if Search Console is connected, and `get_serp_results` for the primary keyword
   to see who ranks and what they miss.
5. Pick ONE primary keyword (real demand, KD preferably under 30, a beatable page one) and 4-9 secondary
   keywords/questions. They become H2/H3 headings and FAQ questions.
6. Evergreen: no years in the slug, title, seo_title, h1, description or keywords.

## 2. Research the facts

- Primary sources first: SBA, IRS, U.S. Department of Labor and BLS, OSHA, EPA, FMCSA and eCFR, state workers'
  compensation agencies, state contractor licensing boards, state insurance departments, NAIC.
- Write down exact figures, dates and URLs as you go. Reuse figures already defined in `content/common.py` (for example Insureon's published median premiums).
- **Never invent** statistics, prices, quotes, studies, reviews or personal experiences ("when I ran my crew..."). If a
  fact can't be verified, leave it out or tell readers what to check. Don't publish average prices or premiums
  unless a credible source publishes them; explain what drives the cost instead.
- No ratings, rankings or "best company" claims we can't support. We don't sell insurance or take commissions.

## 3. Write the article

Files:
- Body: `data/blog_content/<slug>.html` - an HTML fragment (no `<html>`, `<head>` or `<h1>`).
- Metadata: append an object to `data/blog_articles.json` (2-space indent):

```json
{
  "slug": "sole-proprietor-general-liability-insurance",
  "title": "Display title for cards and breadcrumbs",
  "seo_title": "60 characters or fewer, primary keyword first",
  "h1": "The on-page headline",
  "description": "140-160 characters: primary keyword early, the concrete benefit, a reason to click.",
  "excerpt": "1-2 sentences for article cards.",
  "deck": "1-2 sentences shown under the H1.",
  "date": "YYYY-MM-DD (today, America/Los_Angeles)",
  "category": "Insurance | Starting a business | Contracts and clients | Trucks and equipment",
  "keywords": ["primary keyword", "secondary 1", "..."],
  "image": "<Commons file name, without File:, already in data/commons_images.json>",
  "caption": "What the hero photo shows",
  "faq": [["Question?", "Answer (HTML allowed)."]],
  "sources": [["Source name", "https://..."]],
  "related": ["/insurance-basics/...", "/trades/.../", "/blog/.../"]
}
```

Structure of the body:
- Lede: answer the search in 2-3 sentences, primary keyword in **bold** within the first 100 words.
- A "Quick answer" callout: `<div class="note"><p><b>Quick answer:</b> ...</p></div>`.
- 6-10 `<h2 id="...">` sections, question-style where natural; the primary keyword in at least one H2.
  (The page builds its own table of contents from these H2s, adds the FAQ from `faq`, the sources list from
  `sources` and "Keep reading" cards from `related` - don't repeat them in the body.)
- At least one comparison `<table>` (use `<div class="tablewrap"><table>...</table></div>`).
- Photos: at least 2 in-article photo markers `<!--IMG:<Commons file name>|<caption>-->` plus the hero `image`.
- 6+ internal links in the body: relevant guides (`/insurance-basics/...`, `/contractors/...`, `/trucks/...`),
  trade pages (`/trades/<slug>/`), the cost page (`/costs/small-business-insurance-cost/`) and related blog posts. 3+ external sources, 2+ of them official (.gov or the regulator/plan itself), linked
  inline where the fact appears and listed in `sources`.
- 1,800-3,000 words, plain friendly US English, short paragraphs, no hype, filler or "in today's world".
- Tie the topic back to insurance where it genuinely matters (eligibility, claims, deductibles, exclusions), and
  remind readers to confirm details with their insurer or a licensed professional where safety or money is at stake.
- Model article: `data/blog_content/sole-proprietor-general-liability-insurance.html`.

## 4. Photos

Wikimedia Commons only, freely licensed (public domain, CC0, CC BY, CC BY-SA). Never guess a license.

```
python3 tools/commons_images.py search "roofer working"           # candidates; OK = allowed license
python3 tools/commons_images.py add "File:Exact file name.jpg" ...  # self-hosts WebP + records credit/license
```
Commons rate-limits cloud IPs; the script waits and retries. Avoid photos where a private person is the subject.
Existing photos in `data/commons_images.json` may be reused, but prefer at least one new, relevant photo per article.

## 5. Check (all must pass before publishing)

```
python3 build.py
python3 tools/blog_check.py <slug>      # must end "Problems: 0"; fix warnings you reasonably can
python3 tools/blog_check.py --all       # Problems: 0
python3 tools/check.py                  # Problems: 0 (links, titles, descriptions, H1s)
```
Then serve `public/` (`python3 -m http.server 8765 -d public`) and load `/blog/<slug>/` with Playwright at 390px and
1440px: no sideways scroll, photos load, TOC links jump, FAQ opens. Look at the screenshots. Re-read the article
once as an editor, checking every fact against its source.

## 6. Publish

- Move the topic from Backlog to Published in `docs/blog/topics.md`; add good new keyword ideas to the backlog.
- Commit only the article, its metadata, topics.md, new photos (`public/assets/img`, `data/commons_images.json`),
  `data/lastmod.json` and the rebuilt `public/`. Message: `Blog: <title>`.
- `git pull --rebase origin main`, rebuild and re-check if anything changed, then `git push origin main`.
  Pushing to main deploys through Cloudflare Workers Builds once the repo is connected.
- Save the article's keywords to the OpenSEO project (save_keywords, free) and append a research-log entry.
