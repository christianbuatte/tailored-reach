# Google SEO for a new, low-authority B2B domain (tailoredreach.com), late 2026

Method note: WebFetch was blocked for developers.google.com, searchengineland.com and gsqi.com in this session (network allowlist), so primary pages could not be opened. Findings below come from search-result summaries. Where a claim rests on a Google URL, the summary came from a search restricted to developers.google.com; everything else is secondary and labelled. Verify exact dates on Google's Search Status Dashboard and Search Central docs before quoting them publicly.

## 1. Google's stance on programmatic / location pages ("[trade] leads [city]")

### Takeaway
Programmatic pages are not banned. Google targets pages made "primarily to manipulate rankings" regardless of how they're produced (AI, templates, humans). Near-duplicate city-swap pages on a low-authority domain are the textbook doorway/scaled-content case. Pages that carry unique, task-completing data per URL (Zapier, Wise, Nomad List model) survive. Tailored Reach has a real per-city dataset, which is the defensible version, as long as each page shows that city's actual data.

### Cited Findings
- Scaled content abuse became a spam policy in March 2024: "many pages generated for the primary purpose of manipulating Search rankings and not helping users." Examples include mass-generating pages with gen-AI tools, or scraping/synonymizing feeds, with little value reaching users. — [Google Search Central blog, Mar 2024](https://developers.google.com/search/blog/2024/03/core-update-spam-policies); [Spam policies](https://developers.google.com/search/docs/essentials/spam-policies)
- Google says the policy applies "no matter whether content is produced through automation, human efforts, or some combination." — [Google Search Central blog, Mar 2024](https://developers.google.com/search/blog/2024/03/core-update-spam-policies). Danny Sullivan is quoted to the same effect ("We don't really care how you're doing this scaled content, whether it's AI, automation, or human beings") (secondary) — [ppc.land](https://ppc.land/scaled-content-abuse/)
- Doorway abuse: pages created to rank for specific similar queries that lead to intermediate pages less useful than the final destination; example given is multiple near-identical pages/domains targeting particular cities or regions that funnel to one page. — [Google Spam policies](https://developers.google.com/search/docs/essentials/spam-policies)
- Using gen-AI to make many pages without adding user value may violate scaled content abuse. — [Google gen-AI content guidance](https://developers.google.com/search/docs/fundamentals/using-gen-ai-content)
- Site reputation abuse policy was updated Nov 2024 (relevant only if publishing on third-party domains, not for an owned site). — [Google Search Central blog, Nov 2024](https://developers.google.com/search/blog/2024/11/site-reputation-abuse)
- The helpful content system was folded into core ranking in the March 2024 update (same announcement). — [Google Search Central blog, Mar 2024](https://developers.google.com/search/blog/2024/03/core-update-spam-policies) (note: confirmed in that post per common reporting; I couldn't open it directly)
- 2026 update calendar (secondary, sources disagree by a day here and there): core updates March 27–Apr 8, May 21–Jun 2, Nov 10–24; December core update pre-announced Nov 24 but not shown as released as of Dec 14. Spam updates Mar 24–25, Jun 24–26, Aug 18–21, Sep 24–Oct 8, Dec 8–9. Discover core update Feb 5–27. — [Masai School](https://www.masaischool.com/resources/google-algorithm-updates-timeline-2026); [Genesis Digital](https://genesisdigital.ge/blog/google-updates-2026-recap/en/); [A Digital Boom](https://adigitalboom.com/marketing/google-december-2026-spam-update/); [Keywords Everywhere](https://keywordseverywhere.com/news/google-algorithm-updates/2026/)
- Claim that the March 2026 core update "explicitly named scaled content abuse" as a target, and that thin programmatic SEO was caught too — secondary only, not confirmed from Google. — [Digital Applied](https://www.digitalapplied.com/blog/programmatic-seo-after-march-2026-surviving-scaled-content-ban); [Digital Applied](https://www.digitalapplied.com/blog/scaled-content-abuse-google-march-update-ai-pages-decimated)
- Glenn Gabe published case studies on the August 2026 spam update (one reported site with 1.5M+ indexed URLs dropping) and the May 2026 core update. Could not open the posts. — [GSQI Aug 2026 spam](https://gsqi.com/marketing-blog/august-2026-google-spam-update-case-studies/); [GSQI May 2026 core](https://www.gsqi.com/marketing-blog/core-roars-back-google-may-2026-core-update-analysis/)
- Failure pattern (older, Oct 2022 spam update): duplicate-content location pages on low-authority sites were deindexed, not just demoted; location pages with unique content and higher-authority sites were spared. Possibly outdated but consistent with current policy. — [Search Engine Land](https://searchengineland.com/location-pages-google-october-spam-update-390016)
- A founder's programmatic pages were deindexed for poor quality (no manual action) and later recovered. — [Search Engine Journal](https://www.searchenginejournal.com/why-website-deindexed-by-google-for-programmatic-seo-bounced-back/552179/)
- Anecdotes (unverified, vendor/individual): travel site, 50,000 programmatic pages, 98% deindexed in 3 months — [Nightwatch](https://nightwatch.io/blog/programmatic-seo/); 262 pages built, 56 indexed (21.4%) — [LinkedIn author](https://mt.linkedin.com/in/arnjen); 512-page program at 89% indexed, 22 pages needed manual requests — [TheStacc](https://thestacc.com/blog/programmatic-seo-case-study/); recovery from 30,000 to 5 indexed pages — [DEV](https://dev.to/kavelaltd/how-we-recovered-from-a-30000-to-5-google-deindex-on-a-programmatic-seo-site-40io)
- Success pattern: Zapier (app-pair pages), Wise (currency-pair pages with live converter), Nomad List/Nomads.com (city pages built from cost, internet speed, weather, safety, community data). Common thread in commentary: a dataset competitors can't easily copy, and pages that complete a task. Page counts conflict (Zapier 20k vs 75k+ vs 148,338 pairs; Nomads 1,384 city pages, 9,900 compare pages). — [SEOmatic](https://seomatic.ai/blog/programmatic-seo-examples); [BCMS](https://www.thebcms.com/blog/programmatic-seo-examples/); [Submitator](https://submitator.com/blog/programmatic-seo) (all vendor blogs)

### Inferences
- A "[trade] leads [city]" page is safe when the page itself shows that city's live data: last 30 days of permit counts, sample anonymized records, top project types, median valuation, trend chart, which source portal it comes from and how often it refreshes. It is risky when it is a template with the city name swapped and no data.
- Don't create pages for cities/trades where there is no machine yet. Fifty empty city pages on a new domain is the exact profile that got deindexed. Grow pages as machines go live.
- Each machine page should also lead somewhere useful (sample list, pricing, signup), so it's the destination, not a doorway.

### Gaps
- Could not read Google's exact current spam-policy wording or the 2026 Search Status Dashboard directly.
- No 2025–2026 case study specifically on lead-data or permit-data sites.

## 2. How long a new domain takes to rank, and what speeds it up

### Takeaway
Expect months, not weeks. Most top-10 pages are years old, and only a small share of new pages reach the top 10 within a year. There is no formal "sandbox"; slow early results come from Google discovering pages via links and judging site quality. Low-competition long-tail and city-specific queries are where a new domain can win first.

### Cited Findings
- Ahrefs (May 2025 update, Patrick Stox): 72.9% of top-10 pages are over 3 years old; average #1 page is ~5 years old. Reported (via secondary write-up) that only ~1.74% of new pages reach top 10 within a year, down from 5.7% in 2017. — [Ahrefs](https://ahrefs.com/blog/?p=14254); [Crowdo summary](https://crowdo.net/blog/how-long-to-rank-in-google-2025/) (verify the 1.74% figure against Ahrefs)
- Industry rule of thumb: 3–6 months for a well-optimized page to reach page one on a reasonable keyword; not a controlled study. — [Search Engine Land guide](https://searchengineland.com/guide/how-long-does-seo-take-to-work); [Whitehat SEO](https://whitehat-seo.co.uk/how-long-does-it-take-to-rank-on-google)
- Mueller: "There is no sandbox" (2019) and no fixed timeline (secondary). — [SEO Rocket](https://seorocket.ai/blog/google-sandbox/); [Wikipedia](https://en.wikipedia.org/wiki/Sandbox_effect)
- Google "primarily finds pages through links from other pages it already crawled"; new domains with few links get discovered slowly; pages can sit in "Discovered – currently not indexed" for weeks (secondary). — [SEO Rocket](https://seorocket.ai/blog/google-sandbox/)
- Mass "Crawled – currently not indexed" can signal site-wide quality doubts (Mueller/Splitt, Search Off the Record, July 2026, as reported secondhand). Also, Search Console briefly mislabeled indexed URLs with that status in Sept 2026; Mueller called it a blip. — [Digital Applied](https://www.digitalapplied.com/blog/google-crawled-not-indexed-ai-content-quality-signal-2026); [SE Roundtable](https://www.seroundtable.com/google-confirmed-indexing-reporting-bug-from-last-night-42051.html); [Patrick Stox](https://patrickstox.com/technical-seo/how-search-works/indexing/gsc-page-indexing/crawled-currently-not-indexed/)
- Google's Indexing API is officially only for job postings and livestreams; the routes for everything else are sitemap, Search Console, internal links (secondary). — [CrawlWP](https://crawlwp.com/indexnow-vs-google-indexing-api-vs-sitemaps/)

### Inferences
- Accelerators within a no-budget, one-person scope: verify the domain in Search Console and submit the sitemap; request indexing for the handful of key pages; link every machine page from the homepage and from each other; get a few real links from places that already get crawled (TikTok bio and video descriptions, LinkedIn, Product Hunt/Indie Hackers style launches, trade association directories, local business journals, Reddit/forum answers where genuinely useful). Original city data (see Q3) is the most plausible way to earn press/blog links without paying.
- Keep the site small and high quality early. With a new domain, a few strong pages index better than many thin ones.

### Gaps
- No primary-source study on how much brand mentions (unlinked) speed up a new domain. Not found.
- No 2026 controlled study on new-domain timelines; the Ahrefs numbers are the best available.

## 3. Content types that rank for B2B lead/data-service queries

### Takeaway
The current SERP for "construction leads"-type queries is full of comparison/"best X" and "alternatives" pages from vendors, plus data tools. Original local data earns links from stronger sites but not necessarily more links. For Tailored Reach, the plan that fits the evidence: machine pages with live data, a few comparison pages, monthly city data reports, and how-to guides for each buyer trade.

### Cited Findings
- SERP observation (one search, Dec 2026): results for construction lead services were dominated by 2026 comparison pages from vendors: "Construction lead services compared, 2026: Dodge, ConstructConnect, BuildCentral, Shovels and the public record" (Groundbreak), "Best Construction Lead Services in 2026, Compared" (Build Siren), "7 Best Construction Lead Generation Platforms 2026" (Builtie), "15 Best Lead Generation Companies for Contractors (2026)", and Dodge's own "The Best ConstructaLead Alternative" page. — [Groundbreak](https://pro.groundbreak.city/guides/construction-lead-services-compared-2026); [Build Siren](https://buildsiren.com/resources/best-construction-lead-services/); [Builtie](https://www.builtie.com/best-construction-lead-generation-platforms-2026/); [ConstructionLeadPro](https://constructionleadpro.com/lead-generation-companies-for-contractors/); [Dodge](https://www.construction.com/the-best-constructalead-alternative-for-commercial-contractors/)
- Competitive positioning from those pages: Dodge and ConstructConnect = national bid-stage databases; BuildZoom = residential referral (takes a cut); Shovels = permit data via API; Construction Monitor, BuildFax, BuildCentral, Build Siren also in the permit-data group. — same sources as above
- For adjacent queries, the ranking pages are niche vendors: SalesLeads "Office Relocation and Commercial Moving Leads" (office project reports aimed at furniture, movers, etc.), Leadee (office furniture meeting-booking), ConstructionLeadPro remodeling leads ($50–150 per commercial lead, self-reported). — [SalesLeads](https://salesleadsinc.com/solutions/office-project-reports); [Leadee](https://leadee.co/industries/office-furniture/); [ConstructionLeadPro](https://constructionleadpro.com/remodeling-leads/)
- Apify Store listings rank for permit-lead and liquor-license-lead queries (many "US Building Permit Leads: Chicago, LA, Austin, Seattle", "New Liquor Licenses by State" actors, $1–2 per 1,000 records). These are direct low-cost substitutes for raw data. — [Apify permit leads](https://apify.com/flecked_coffee/us-permit-leads); [Apify liquor licenses](https://apify.com/offerastudio/liquor-license-openings/issues/open); [Apify new business licenses](https://apify.com/esco.api/new-business-licenses/api)
- Data-driven content vs. links: Campfire Labs (June 2026, ~70 pages, 8 B2B SaaS domains, Ahrefs data) found data pages attract links from stronger domains, but for mid-authority sites standard content earned more referring domains per month (median 9.5 vs 4.5); most of the data advantage came from two very high-authority sites. — [Campfire Labs](https://www.campfirelabs.co/blog/data-driven-content-backlinks)
- Ahrefs self-reports a single study earning 5.9K backlinks from 2.8K referring domains (big-brand example, not typical). — [Ahrefs](https://ahrefs.com/blog/b2b-saas-marketing)
- AI Overviews reduce clicks on informational queries: Ahrefs reports 58% lower average CTR for the #1 result when an AI Overview appears (Dec 2025 data; earlier April 2025 study said 34.5%). Seer (61%), Pew (8% vs 15% click rate) and an eight-study meta-analysis (~40%) reported via secondary roundups. No B2B-specific data. — [Ahrefs](https://ahrefs.com/blog/ai-overviews-reduce-clicks-update); [Driven Metrics](https://driven-metrics.com/blog/ai-overview-click-through-rate/); [Cognizo](https://www.cognizo.ai/blog/google-ai-overviews-statistics)

### Inferences
- Comparison pages ("Tailored Reach vs Dodge / ConstructConnect / Shovels / SalesLeads", "best tenant improvement lead sources") are what currently ranks; an honest one with a clear "who should use which" angle is a realistic target. Vendor-written comparison pages are the norm in this SERP.
- City data reports (e.g., "Austin office tenant-improvement permits, Q4 2026: X permits, top buildings, top contractors") are unique to Tailored Reach, useful for local business journals and trade newsletters, and can feed TikTok content too. Per Campfire, expect few links but better ones.
- How-to guides ("how to find tenant improvement leads", "how to use building permits to find office furniture buyers") will face AI Overviews; their value is more in being cited and in feeding the buyer into a machine page than in raw clicks.
- Glossary pages are low priority for a site this size (no evidence found that they rank for a new domain).
- A small free tool (e.g., a "permits this week in [city]" lookup) fits the Wise/Zapier task-completion pattern, but no niche-specific evidence was found.

### Gaps
- No evidence found on glossary or free-tool performance specifically for lead-data sites.
- No B2B-specific AI Overview CTR data.

## 4. Technical basics for a small static site (Vercel)

### Takeaway
A static Vercel site already passes most technical bars. Core Web Vitals are a minor factor, IndexNow does nothing for Google (it helps Bing and others, which feed some AI tools), and most rich results that used to be easy wins (FAQ, HowTo) are gone. Keep Organization, BreadcrumbList, and Product/Offer markup where accurate; mark up FAQ content only as plain on-page HTML.

### Cited Findings
- FAQ rich results: limited to authoritative government/health sites since Aug 2023; HowTo rich results fully deprecated (mobile Aug 2023, desktop Sept 2023). — [Google Search Central blog, Aug 2023](https://developers.google.com/search/blog/2023/08/howto-faq-changes)
- FAQ rich results stopped appearing entirely on May 7, 2026; Search Console reporting and Rich Results Test support ended June 2026, Search Console API support Aug 2026. Google said the markup remains valid and unused structured data doesn't hurt rankings (secondary reporting; one source wrongly says 2025). — [Search Engine Journal](https://www.searchenginejournal.com/google-drops-faq-rich-results/574429/); [Bluehost](https://www.bluehost.com/blog/google-ends-faq-rich-results/); [Search Engine Land](https://searchengineland.com/google-to-no-longer-support-faq-rich-results-476957)
- June 2025: Google phased out Book Actions, Course Info, Estimated Salary, ClaimReview, Learning Video, Special Announcement, Vehicle Listing rich results, citing simplification; docs removed Sept 2025. Practice Problem support ended Jan 2026. — [Relevant Audience](https://www.relevantaudience.com/seo/google-removes-structured-data-2025-guide-for-websites/); [Google Search documentation updates](https://developers.google.com/search/updates)
- Dataset structured data is now used only by Dataset Search, not Google Search. — [Google Search documentation updates](https://developers.google.com/search/updates)
- Organization, Product, Review/AggregateRating, Event, Article, LocalBusiness, BreadcrumbList listed as still active (secondary; no deprecation notice found for Organization). — [AI Schema Gen](https://www.aischemagen.com/blog/every-google-rich-result-retired-since-2023); [Digital Applied](https://www.digitalapplied.com/blog/structured-data-after-io-2026-schema-updates)
- Core Web Vitals (LCP, INP, CLS): commentators call it a tie-breaker between similar-quality pages; Google says page experience "aligns with what our core ranking systems seek to reward" and has never published a weight. Page experience was removed as a named ranking system in 2023; the standalone Page Experience report was removed from Search Console in Nov 2024, while the CWV report remains (secondary). — [DebugBear](https://www.debugbear.com/docs/core-web-vitals-ranking-factor); [CrawlSpider](https://www.crawlspider.com/core-web-vitals-ranking-weight)
- IndexNow: Google does not participate as of 2026; supported by Bing, Yandex, Naver, Seznam, Yep. No ranking effect. — [Pressonify](https://pressonify.ai/blog/indexnow-instant-indexing-press-releases-2026); [IndexerNow](https://www.indexernow.com/google-indexnow); [CrawlWP](https://crawlwp.com/indexnow-vs-google-indexing-api-vs-sitemaps/)

### Inferences
- Checklist: self-referencing canonical on every page (pick www or non-www and redirect the other); `<lastmod>` in sitemap that actually changes when data refreshes; unique title/meta per machine page; Organization schema on homepage (name, url, logo, sameAs to TikTok/LinkedIn); BreadcrumbList on machine pages; Product/Service with Offer price if pricing is public. Skip FAQPage expecting a rich result. Skip Dataset (only matters for Dataset Search).
- IndexNow is a 10-minute add for Bing (which some AI assistants draw on); not worth expecting Google gains.
- Static HTML on Vercel should pass CWV by default; don't spend time there beyond checking images and fonts.

### Gaps
- Could not confirm Google's current Organization / Product snippet doc wording directly.
- VideoObject rich-result status in 2026 not specifically confirmed in results found.

## 5. Keyword reality

### Takeaway
No reliable search-volume numbers were found for the exact phrases ("construction leads", "building permit leads", "tenant improvement leads", "office furniture leads", "liquor license leads"). The user needs to pull these from Google Keyword Planner (free with a Google Ads account) or Ahrefs/Semrush. SERP observations show who competes.

### Cited Findings
- No source gave volume/KD for the exact phrase "construction leads." Related third-party figures (unverified, conflicting): "construction companies near me" 33,100/mo; "commercial construction company" ~4,000 or 5,400/mo. — [BizIQ](https://biziq.com/blog/commercial-construction-keywords-mapping-high-value-search-terms-to-b2b-contracts/); [Media Search Group](https://www.mediasearchgroup.com/industries/seo-keywords-for-construction.php); [Loona](https://loona.agency/blog/seo-opportunities-for-contractors/)
- SERP observation, "commercial construction leads" + Austin/LA + building permits: results dominated by Apify Store scrapers of city open-data portals (Austin data.austintexas.gov dataset 3syk-w9eu; LA data.lacity.org pi9x-tg5x). One listing notes Austin records include contractor and permit class ("Commercial"), while LA often lacks contractor name and lags ~1 week. — [Apify](https://apify.com/flecked_coffee/us-permit-leads); [Apify](https://apify.com/make_no_mistakes/us-building-permits-scraper)
- SERP observation, tenant improvement / office furniture / liquor license / new business leads: SalesLeads (office project reports), Leadee (office furniture), Click-Vision (furniture leads), ConstructionLeadPro, Apify liquor-license and business-license actors, plus contractor sites ranking for "tenant improvement" as a service (not as a lead source). — [SalesLeads](https://salesleadsinc.com/solutions/office-project-reports); [Leadee](https://leadee.co/industries/office-furniture/); [Click-Vision](https://leadgen.click-vision.com/furniture-leads); [Apify](https://apify.com/esco.api/new-business-licenses/api)

### Inferences
- "Tenant improvement" queries are mostly people looking for a TI contractor, not for TI leads. Phrases with "leads"/"permits"/"list" in them carry the buyer intent Tailored Reach wants.
- The head terms ("construction leads") are owned by Dodge/ConstructConnect-tier brands and vendor listicles; the realistic early targets are city+trade+data phrasing ("Austin office build-out permits", "LA tenant improvement permits list", "office furniture leads Austin", "new liquor licenses [city]"), which have low volume but little competition beyond Apify listings.
- Apify listings are both competitors and a price anchor ($1–2 per 1,000 raw records); Tailored Reach's pages should state plainly what it adds over raw permit data (filtering, ranking, daily delivery, trade fit).

### Gaps
- No volume data for any target phrase; requires Keyword Planner/Ahrefs/Semrush access.
- SERPs were observed through a search API, not a live US Google results page, so ranking positions are approximate.
