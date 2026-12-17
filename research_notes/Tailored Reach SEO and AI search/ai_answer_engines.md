# AI answer engines (AEO / GEO / LLMO): what gets a site cited, as of Dec 2026

Research date: 2026-12-17. Note on method: the official doc pages at platform.openai.com, developers.openai.com, developers.google.com and ahrefs.com could not be fetched directly from this session (network allowlist), so their content below comes from search-result excerpts of those pages and from secondary coverage (SEJ, Search Engine Land, SERoundtable). Vendor-authored studies are flagged [VENDOR] — these companies sell AEO/SEO tools and have an interest in the topic seeming important and measurable.

## 1. How each engine picks sources, and which crawlers to allow

### Takeaway
Each engine has separate crawlers for (a) model training, (b) building a search index, and (c) live fetches when a user asks a question. For visibility, the bots that matter are the search/index and user-fetch bots (OAI-SearchBot, ChatGPT-User, Claude-SearchBot, Claude-User, PerplexityBot, Perplexity-User, Bingbot, Googlebot). The training bots (GPTBot, ClaudeBot, Google-Extended) can be blocked without affecting search citations. Google AI Overviews/AI Mode draw only on the normal Google index, so ordinary Google eligibility is the whole requirement.

### Cited Findings
**OpenAI / ChatGPT search**
- OpenAI's crawler doc: "Please use OAI-SearchBot in robots.txt for managing Search opt outs and automatic crawl." Sites that opt out of OAI-SearchBot are not shown in ChatGPT search answers but can still appear as navigational links. robots.txt changes take about 24 hours to apply. — [OpenAI, Overview of OpenAI Crawlers](https://developers.openai.com/api/docs/bots) (via search excerpt); [SERoundtable](https://www.seroundtable.com/openai-chatgpt-crawler-oai-searchbot-update-40558.html)
- GPTBot is the training crawler. Blocking it states a training preference and does not affect search eligibility. Allowing OAI-SearchBot while disallowing GPTBot is a documented pattern. — [OpenAI bots doc](https://developers.openai.com/api/docs/bots); [TechWyse](https://www.techwyse.com/news/search-seo/openai-robots-txt-chatgpt-user-fetches)
- ChatGPT-User fetches pages when a user asks a question. OpenAI says that because these actions are user-initiated, robots.txt rules may not apply, and that ChatGPT-User "is not used to determine whether content may appear in Search." In Dec 2025 OpenAI removed language saying this agent complies with robots.txt. — [Search Engine Journal](https://www.searchenginejournal.com/openai-says-robots-txt-may-not-apply-to-chatgpts-fetch-bot/); [Playwire](https://www.playwire.com/blog/chatgpts-fetch-bot-ignores-robotstxt-now-what)
- OpenAI also runs a separate ad crawler, OAI-AdsBot, for ad landing pages. — [DEV Community](https://dev.to/searchless_ai/oai-adsbot-openais-dedicated-ad-crawler-and-what-it-means-for-your-landing-pages-9fk)
- Bing's role is disputed. A widely cited Seer Interactive study (500+ citations, 100 questions) found 87% of ChatGPT citations matched Bing results, mostly Bing's top 10–20, versus 56% overlap with Google. — [Quillly summary](https://quillly.com/blogs/bing-seo-chatgpt-citations); [You.com post](https://for.you.com/posts/chatgpt-search-citations-lean-on-bing-not-a-live-google-b89131ed). A more recent Resoneo test compared URLs from ChatGPT's own index ("Labrador") with Bing's top 20 and found 1.5% overlap, arguing that ChatGPT now runs its own index with Microsoft as one supplier. — [Farbentour](https://www.farbentour.de/en/advice/chatgpt-labrador-index/). **Conflicting; the methods differ.**

**Anthropic / Claude**
- Three bots: **ClaudeBot** (training; blocking it excludes future content from training), **Claude-User** (fetches when a user asks; blocking it "may reduce visibility for user-directed web search"), and **Claude-SearchBot** (indexes for Claude's search results; blocking it may reduce visibility and accuracy in Claude answers). Each honors robots.txt independently. IP blocking is discouraged because it can stop the bots from reading robots.txt. — [Anthropic support: Does Anthropic crawl the web](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web); [Search Engine Journal](https://www.searchenginejournal.com/anthropic-claude-bots-robots-txt-ai-decisions/568253/); [SERoundtable](https://www.seroundtable.com/anthropic-updates-its-crawler-docs-40978.html)

**Perplexity**
- Two tiers: **PerplexityBot** indexes, and **Perplexity-User** handles user-initiated retrieval. Perplexity generally does not apply robots.txt to Perplexity-User. — [Search Engine Journal coverage](https://www.searchenginejournal.com/anthropic-claude-bots-robots-txt-ai-decisions/568253/)
- Perplexity cites far more sources per answer than other engines. Kevin Indig/Gauge data (1.2M responses): Perplexity 21.87 citations per response, ChatGPT 7.92, Claude 5.67. Babel42 found a different spread (Perplexity 8.6 sites per answer, ChatGPT 1.8). — [Lumengeo summary](https://lumengeo.co/blog/ai-search-statistics-2026); [Babel42](https://babel42.io/research/ai-assistants-citations-2026)

**Google AI Overviews / AI Mode / Gemini**
- Search Central: to be eligible as a supporting link, a page only needs to be indexed and eligible to show a snippet in Google Search. Google says no additional requirements or special optimization are needed, and that structured data is not required. — [Google Search Central: AI features and your website](https://developers.google.com/search/docs/appearance/ai-features) (via search excerpt; [cached copy](https://developers.google.cn/search/docs/appearance/ai-features))
- Query fan-out: both features "may issue multiple related searches across subtopics and data sources" to build a response. — [Google Search Central](https://developers.google.cn/search/docs/appearance/ai-features); [Google blog, May 2025](https://blog.google/products/search/google-search-ai-mode-update/)
- Traffic from AI features is counted in Search Console's overall Search performance data, not broken out separately. — [Google Search Central](https://developers.google.cn/search/docs/appearance/ai-features)
- June 3, 2026: Google began testing a Search Console toggle that lets a subset of UK sites opt out of generative AI features. Opted-out sites get no traffic or impressions from those features. — [Google blog](https://blog.google/products-and-platforms/products/search/new-controls-website-owners/)
- Only about 12% of URLs cited by AI rank in Google's top 10 for the original prompt (Ahrefs figure, cited in an arXiv paper). This fits the fan-out model, where pages are pulled from sub-queries rather than the head term. — [arXiv 2611.19655](https://arxiv.org/pdf/2611.19655)

**Microsoft Copilot / Bing**
- Bing's AI Performance report (public preview, Feb 2026) shows citations in Microsoft Copilot, Bing AI summaries and "select partner integrations." Bing says it respects robots.txt. — [Bing Webmaster Blog, Feb 2026](https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview). Adobe says the report covers only Copilot and Bing AI summaries, and does not include ChatGPT. — [Adobe Experience League](https://experienceleague.adobe.com/en/docs/brand-visibility-learn/tutorials/measurement/bing-webmaster-tools-ai-performance-report)

**Which sources dominate overall**
- Reddit is the top-cited domain across ChatGPT, Google AI Mode, Gemini, Perplexity and AI Overviews in a Peec AI analysis of 30M sources [VENDOR]. — [Contently](https://contently.com/2026/04/29/top-sources-llms-cite/). Another index puts Reddit, Wikipedia, YouTube, LinkedIn and Forbes at about 68% of citation share [VENDOR/PR]. — [Everything-PR](https://everything-pr.com/ai-platform-citation-source-index-2026)
- Platform differences: YouTube appeared in 76% of Google AI Overview answers but 0% of ChatGPT answers. Perplexity's top source was Forbes (42%). — [Babel42, 257 questions](https://babel42.io/research/ai-assistants-citations-2026)
- A July 2026 arXiv paper found that the source lists shown in ChatGPT's interface mostly do not overlap with the URLs it actually credits, so the displayed citations are not a full trace of what it retrieved. — [arXiv 2611.36697](https://arxiv.org/pdf/2611.36697)

### Inferences
- Recommended robots.txt for tailoredreach.com: allow Googlebot, Bingbot, OAI-SearchBot, ChatGPT-User, Claude-SearchBot, Claude-User, PerplexityBot and Perplexity-User. GPTBot, ClaudeBot and Google-Extended are training-only, so blocking or allowing them is a values choice. For a brand-new site that wants to be known, allowing them is reasonable, since getting into model training is the only route to being "known" without a live search.
- Being indexed in both Google and Bing is the baseline for every engine on the list. Google covers AIO, AI Mode and Gemini. Bing covers Copilot and, to a disputed degree, ChatGPT.
- Fan-out means niche sub-pages ("Austin commercial building permits data", "how to find liquor license applications in Texas") can win citations even if the site never ranks for a broad head term.

### Gaps
- Could not fetch the OpenAI, Google or Perplexity primary doc pages directly. Perplexity's own crawler doc was not reviewed.
- Google-Extended: as far as I know, Google's crawler docs say Google-Extended controls Gemini training and grounding but does not affect inclusion in Google Search, including AI Overviews. This was not verified from a fetched source this session.
- No confirmed public source in this session on which search backend Claude's web search uses.
- Whether ChatGPT still relies mainly on Bing in late 2026 is unresolved: Seer's 87% overlap conflicts with Resoneo's 1.5%.

## 2. What correlates with being cited (studies with numbers)

### Takeaway
The strongest documented correlate is off-site brand mentions: being talked about on other sites (Reddit, YouTube, LinkedIn, listicles, press), not on-page tweaks. On-page, the only controlled experiment is the Princeton GEO paper, which found that adding statistics, quotations and citations lifted visibility up to about 40% on a benchmark and up to 37% on live Perplexity. Organic ranking still explains a large share of citations. "Best X" listicles are heavily cited for recommendation queries.

### Cited Findings
- **GEO paper (Aggarwal et al., Princeton / Georgia Tech / AI2 / IIT Delhi; KDD '24):** GEO methods can boost visibility "by up to 40%" in generative engine responses. Adding citations, quotations from relevant sources and statistics were the top methods, and up to 37% improvement was measured on live Perplexity.ai. The test engine was a constructed setup: Google's top 5 results fed to GPT-3.5-turbo. The 40% figure is an aggregate across methods, not quotation addition alone. — [arXiv 2311.09735](https://arxiv.org/abs/2311.09735v3); [Search Engine Land summary](https://searchengineland.com/generative-engine-optimization-framework-introduced-research-paper-435855). One third-party overview reports a baseline of 19.3 vs 27.2/24.7 for Quotation Addition (unverified against the paper). — [alphaxiv](https://alphaxiv.org/overview/2311.09735v3)
- **Ahrefs, 75K brands (May 2025) [VENDOR]:** branded web mentions had the strongest correlation with AI Overview brand visibility (Spearman 0.664), ahead of brand anchors (0.527) and branded search volume (0.392). Backlinks were weak (0.218). About 26% of brands had zero AI Overview mentions. A Dec 2025 update extended this to ChatGPT and AI Mode, with correlations around 0.66–0.71. Correlation only. — [Ahrefs](https://ahrefs.com/blog/ai-overview-brand-correlation/); [Search Institute](https://searchinstitute.co/research/are-brand-mentions-becoming-as-important-as-backlinks); [LSEO](https://lseo.com/mention-engine/resources/articles/what-ahrefs-75000-brand-study-says-about-web-mentions-and-ai-visibility/)
- **Listicles [VENDOR]:** Ahrefs found 43.8% of pages cited in its sample were "best X" lists, though the sample covered software, products and agencies, not local services. — [Ryan Doser summary](https://ryandoser.com/research/does-chatgpt-recommend-local-businesses/); [SeeGeo](https://see-geo.com/blog/local-business-ai-recommendations-guide)
- **Organic rank:** Fischman (SSRN, Feb 2026, 730 citations from ChatGPT/Gemini) concluded that traditional organic rank remains the primary lever. Another source reports organic ranking alone explains about 34% of citation variance. — [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6284518); [AuthorityTech](https://authoritytech.io/blog/schema-markup-structured-data-ai-search-citations-impact-2026)
- **Citation pays in Google:** Seer Interactive's 3rd edition (Apr 24, 2026; 53 brands, 5.47M queries, 2.43B impressions, Jan 2025–Feb 2026): organic CTR on AI Overview queries hit a low of 1.3% (Dec 2025) and recovered to 2.4% (Feb 2026). Pages cited in the AIO got about 2.1% CTR vs about 0.9% for uncited pages. Queries with no AIO averaged about 3.3%. — [Search Engine Land](https://searchengineland.com/google-ai-overviews-ctr-recovery-study-475566)
- **Low cross-engine agreement:** Indig reports only 2.37% agreement across ChatGPT, Perplexity and AIO for the same prompt (secondhand figure). — [Gupta roundup](https://guptadeepak.com/geo-compass/guides/what-seo-specialists-say-about-aeo-geo/)
- **Freshness, answer-first formatting, FAQ sections:** widely recommended in vendor playbooks (e.g. [Jarred Smith playbook](https://www.jarredsmith.com/blog/aeo-practitioners-playbook-2026); [Radiant Elephant evidence review](https://www.radiantelephant.com/geo-tactics-what-works-evidence-based-research-review/)), but no controlled study with numbers was found this session. **Treat as plausible, unproven.**

### Inferences
- For a new one-person site with no brand mentions, the highest-leverage actions are (1) original data, e.g. "Austin issued N commercial permits over $X last month", which is citable and matches the GEO paper's "statistics addition", and (2) getting mentioned off-site: Reddit threads in r/Construction or r/sales, LinkedIn posts, trade association sites, and inclusion in "best construction lead services" listicles.
- Publishing monthly permit or license stats per city creates the fan-out sub-pages AI engines retrieve, and gives journalists and bloggers something to cite.

### Gaps
- No rigorous study found on freshness or date effects, or on FAQ sections specifically.
- Profound and BrightEdge primary studies were not retrieved this session. Profound's platform-citation post exists ([Profound](https://www.tryprofound.com/blog/ai-platform-citation-patterns)) but was not read.

## 3. Is llms.txt used by any major engine?

### Takeaway
No meaningful evidence that any major answer engine uses llms.txt for search or citations. Server logs show almost no fetches, and an approximately 300K-domain analysis found no citation correlation. Google says Search ignores it. It costs little to add, but should not be counted on.

### Cited Findings
- Ahrefs, 137,210 domains: 97% of llms.txt files received zero requests in May 2026 [VENDOR]. — [LLM Search Console write-up](https://articles.llmsearchconsole.com/p/llmstxt-in-2026-what-137000-sites); [aivisibilitynerd 24-study comparison](https://aivisibilitynerd.com/guides/llms-txt-adoption-studies/)
- OtterlyAI: 84 of 62,100+ AI bot visits (about 0.1%) hit /llms.txt [VENDOR]. EZY, 83 sites: OpenAI crawlers fetched llms.txt 7 times vs about 4,000 robots.txt fetches. — [agentexperience.tech](https://agentexperience.tech/insights/state-of-llms-txt/); [llmstxt.studio](https://llmstxt.studio/does-llmstxt-work)
- SE Ranking, about 300K domains: no significant correlation between having llms.txt and LLM citation frequency [VENDOR]. Google has said Search ignores the file. OpenAI and Anthropic point site owners to robots.txt. — [aivisibilitynerd](https://aivisibilitynerd.com/guides/llms-txt-adoption-studies/); [hybridranking](https://hybridranking.com/blog/llms-txt-one-year-later)
- The exception is coding agents (e.g. Claude Code), which do fetch llms.txt. Meta is reportedly the only lab reading it at any scale. — [agentexperience.tech](https://agentexperience.tech/insights/state-of-llms-txt/)
- Adoption: 11.23% of the Tranco top 10K (AnswerIndex, Nov 2026); other samples report about 28%. — [AnswerIndex](https://answerindex.org/reports/2026-11-ai-crawler-index/)

### Inferences
- An optional 10-minute task for tailoredreach.com. It is not an AEO lever.

### Gaps
- Most sources are industry blogs with small or opaque samples.

## 4. Does schema markup measurably affect AI citations?

### Takeaway
The best available test found no measurable lift. Google says schema is not required for AI features. Keep basic Organization, LocalBusiness/Service and FAQ schema for regular rich results and entity clarity, but don't expect citation gains from it.

### Cited Findings
- Ahrefs tracked 1,885 pages that added JSON-LD, against about 4,000 controls: ChatGPT citation change +2.2%, statistically indistinguishable from zero. AI Overviews showed a small decline that could not be attributed to schema [VENDOR]. — [Ahrefs](https://ahrefs.com/blog/schema-ai-citations/) (via search excerpt)
- Fischman (SSRN, Feb 2026, 730 citations): initially found a significant negative association between schema and citation, which a secondary source calls a methodological artifact (unverified). His conclusion was that organic rank matters more. — [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6284518)
- Matched tests found no lift from schema alone. — [info.link](https://info.link/research/does-schema-markup-help-ai-citations-matched-tests-find-no-lift)
- Contrary vendor claim: attribute-rich schema (pricing, ratings, specs) outperforms generic schema by 20 percentage points. No published methodology, weak evidence. — [machinelike.ai](https://machinelike.ai/field-notes/your-generic-schema-is-useless)
- Google: structured data isn't required, and no special schema is needed for AI Overviews or AI Mode. — [Google Search Central](https://developers.google.com/search/docs/appearance/ai-features)

### Inferences
- Schema is housekeeping, not strategy.

### Gaps
- No test isolates schema for local or B2B service pages.

## 5. Bing indexing, Bing Webmaster Tools, IndexNow

### Takeaway
Bing is the direct source for Copilot, and at least a historically important source for ChatGPT search. Bing Webmaster Tools is free and is now the only first-party report of AI citations, covering Copilot and Bing AI summaries. Verifying the site there and submitting URLs via IndexNow is cheap and should be done.

### Cited Findings
- Bing's AI Performance report (public preview, Feb 2026) shows total citations, average cited pages, grounding queries, page-level citation activity and trends. It has about 3 months of history and shows citations (impressions) but not clicks. — [Bing Webmaster Blog](https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview); [Search Engine Land](https://searchengineland.com/bing-webmaster-tools-ai-performance-report-468751); [SERoundtable](https://www.seroundtable.com/bing-webmaster-tools-ai-performance-report-40829.html)
- June 2026 update: added Intents, Topics, Citation Share (your share of AI citations for a grounding query) and Compare. — [Bing blog, June 2026](https://blogs.bing.com/search/June-2026/New-AI-Visibility-Insights-in-Bing-Webmaster-Tools-Intents-Topics-Citation-Share-Compare)
- ChatGPT and Bing overlap: 87% (Seer) vs 1.5% (Resoneo, Labrador index) — see section 1. — [Quillly](https://quillly.com/blogs/bing-seo-chatgpt-citations); [Farbentour](https://www.farbentour.de/en/advice/chatgpt-labrador-index/)
- One blog claims 22% of Bing clicks come from IndexNow-submitted URLs and that Bing's index feeds Copilot (unverified against Microsoft docs). — [Miguel Maio](https://miguelmaio.com/en/articles/bing-copilot-indexnow/)

### Inferences
- If the site is on Cloudflare, IndexNow can be switched on with one toggle. Otherwise submit the sitemap in Bing Webmaster Tools. It also lets you import from Google Search Console.

### Gaps
- No primary Microsoft statement found on IndexNow's effect on Copilot citation speed.

## 6. Measuring AI visibility on a budget

### Takeaway
Use three free signals: (1) GA4 referral segment for chatgpt.com, perplexity.ai, gemini, copilot and claude.ai; (2) Bing Webmaster Tools AI Performance; (3) a manual prompt log, run repeatedly, tracking how often you are mentioned rather than your position. Fishkin's data shows AI answers vary so much that rank-style tracking from paid tools is misleading at the single-query level.

### Cited Findings
- GA4 regex for an AI-referral segment (Ahrefs): `.*chatgpt.com.*|.*perplexity.*|.*gemini.google.com.*|.*copilot.microsoft.com.*|.*openai.com.*|.*claude.ai.*|.*deepseek.com.*|.*huggingface.co.*`. AI Overview and AI Mode clicks show up as Google organic, and one guide says GA4 added an "AI Assistant" channel grouping in May 2026 (unverified against Google). — [Ahrefs: AI chatbot traffic](https://ahrefs.com/blog/ai-chatbot-traffic/) (via excerpt); [DEV/Searchless](https://dev.to/searchless_ai/ai-referral-traffic-in-2026-the-full-data-picture-on-who-clicks-who-converts-and-why-it-matters-3gg1)
- SparkToro / Gumshoe (Fishkin and O'Donnell, early 2026): 600 volunteers ran 12 prompts on ChatGPT, Claude and Google AI 2,961 times. The chance of getting the same brand list twice was under 1 in 100, and the same list in the same order under 1 in 1,000. Some brands still appeared more often than others, so mention frequency is a meaningful metric while position is not. — [Search Engine Land](https://searchengineland.com/ai-recommendation-lists-rarely-repeat-study-468076); [Search Engine Journal](https://www.searchenginejournal.com/ai-recommendations-change-with-nearly-every-query-sparktoro/566242)
- Volume is small: AI referrals are about 1% of total traffic for most brands, and Google organic drove 27x more conversions than all LLMs combined across 55 sites. — [Search Engine Land](https://searchengineland.com/chatgpt-vs-non-branded-organic-search-conversions-470321); [DEV/Searchless](https://dev.to/searchless_ai/ai-referral-traffic-benchmark-2026-where-the-clicks-actually-land-297o)
- Conversion: in B2B (Orbit Media, 97 sites, 29M visits), chatgpt.com referrals converted to contact leads at 4.55% vs 0.71% for Google. Other studies: 13.8% vs 3.02% (SEL, 55 sites), 3.49% vs 2.86% (Digital Applied). The results vary widely by method. — [Orbit Media](https://www.orbitmedia.com/blog/conversion-rates-ai-search/); [Search Engine Land](https://searchengineland.com/chatgpt-vs-non-branded-organic-search-conversions-470321)
- ChatGPT's share of AI referral traffic: 92.4% (Previsible, 6.77M sessions), about 76% (SE Ranking 2026), 64.5% with Gemini at 21.5% (Digital Bloom, Feb 2026). — [seo-day.de](https://www.seo-day.de/news/article/chatgpt-commands-92-of-ai-referral-traffic-heres-what-677?lang=en); [DEV/Searchless](https://dev.to/searchless_ai/ai-referral-traffic-in-2026-the-full-data-picture-on-who-clicks-who-converts-and-why-it-matters-3gg1)

### Inferences
- Manual protocol: build 15–25 prompts ("how do I find commercial construction leads in Austin", "best building permit lead services", "how do office furniture dealers find new tenants moving in", etc.). Run each 5x per engine per month in logged-out or incognito sessions, and record % of runs mentioning tailoredreach.com and which URLs are cited. Those cited URLs are your outreach and listicle target list.
- Paid trackers ([VENDOR] Profound, Peec, etc.) aren't worth it at this stage given Fishkin's variance findings and the site's size.

### Gaps
- Whether GA4's "AI Assistant" channel exists as described was not confirmed from Google.

## 7. Tactics for local / niche B2B services

### Takeaway
For "best X in [city]" queries, AI engines mostly return lists of businesses drawn from directories, listicles and local publications. A data-product B2B site like Tailored Reach is less a "local business" than a niche tool, so the relevant levers are: be on the third-party "best construction lead sources / permit data services" lists that AI cites, publish original city-level permit and license data, and seed real discussion on Reddit and LinkedIn. Evidence here is thin and mostly from agencies.

### Cited Findings
- 95.1% of ChatGPT answers to "best [service] in [city]" across 79 US cities showed business cards, averaging 11.8 businesses. — [Suff Digital](https://www.suffdigital.com/resources/data-studies/chatgpt-local-business-cards)
- 97.6% of 250 local recommendations from ChatGPT, Claude, Gemini and Perplexity were real businesses serving the metro (2-city test). — [Ryan Doser](https://ryandoser.com/research/does-chatgpt-recommend-local-businesses/)
- Suggested tactics: run the target prompt 5–6 times and record every list cited; pursue inclusion in lists you don't control (local publications, associations, chambers) rather than self-published "top 10" lists ranking yourself #1; keep directory listings accurate, since Yelp reportedly licenses data to OpenAI for local answers [agency advice]. — [Ryan Doser](https://ryandoser.com/research/does-chatgpt-recommend-local-businesses/); [SeeGeo](https://see-geo.com/blog/local-business-ai-recommendations-guide)
- Skeptic framing: Lily Ray says AEO/GEO "is not an overhaul or abandonment of SEO" and warns about "GEO grifters." Fishkin frames most GEO advice as long-standing SEO under a new label. — [Gupta roundup](https://guptadeepak.com/geo-compass/guides/what-seo-specialists-say-about-aeo-geo/); [geooptimised.com](https://geooptimised.com/is-geo-a-scam/)
- An Oct 2026 Indig memo reported a 0.72 brand correlation. A critic found that 3 of 19 fake control pairings matched or beat it, suggesting noise (single-blog critique). — [aeosherpa](https://aeosherpa.com/news/ai-brand-lift-debate-overlooks-visibility-noise)

### Inferences
- Content map for tailoredreach.com: one page per city × record type ("Austin commercial building permits: daily lead list"), each with a dated stats block (count, top permit types, median valuation), a plain answer-first explanation of how to get the data yourself from the city portal, and then the paid shortcut. This targets fan-out sub-queries and the GEO paper's statistics/citation tactics. It is also honest content that ranks in normal search.
- Get listed off-site: comparison and listicle pages for "construction lead services" (e.g. pages comparing Dodge, ConstructConnect, BuildZoom and permit-data vendors), relevant subreddits, LinkedIn posts with the monthly city stats, and trade association resource pages for AV, fire sprinkler and moving industries.
- Since the user's plan is to drive traffic via TikTok first, TikTok/YouTube content may also feed brand mentions. YouTube is heavily cited in Google AI Overviews (76% of answers in Babel42's sample) but not in ChatGPT.

### Gaps
- No study specific to B2B lead-generation or data-product vendors appearing in AI answers.
- No evidence on whether TikTok content is cited by AI engines; YouTube data exists, TikTok data was not found.
