# Competitors in construction-permit and public-records lead generation: how they get found in search and AI answers (observed 2026-12-17)

Method note: all observations were made on 2026-12-17 through the WebSearch tool, a US web search API. That is not the same as a logged-out Google SERP, so treat result order as indicative, not as a Google ranking. Direct page fetches (WebFetch) were blocked by this session's network allowlist for agenticsolution.io, shovels.ai, constructionmonitor.com and mercator-seo-pages.vercel.app, so sitemaps and page counts could not be read. No third-party traffic estimates (Semrush, Similarweb, Ahrefs) were found or used.

## Q1. Page types and content approach per competitor

### Takeaway
The incumbents rank on two kinds of pages. Some publish large programmatic page sets built from their own data (Levelset project and permit pages per city and contractor, BuildZoom contractor profiles built from city permit records, ConstructConnect project, company and state market-report pages). The data/API players (Shovels, ATTOM) run solution, data and "compare" pages plus blog guides. A newer group of small, single-purpose sites (liquor-license feeds, permits.llc, Mercator SEO pages, weizgood) put the city or license type in the domain and title. That last pattern matches what Tailored Reach would build.

### Cited Findings
**Shovels (shovels.ai)**: data/API player. Observed page types include a blog guide "construction leads from permit data" (/blog/construction-leads-permit-data/), solution pages (/solutions/permit-database, /permit-database), a data page (/data/permits), a vertical page (/building-materials) and competitor comparison pages (/compare/construction-monitor). — [Shovels blog](https://www.shovels.ai/blog/construction-leads-permit-data/); [Shovels permit database](https://www.shovels.ai/solutions/permit-database); [Shovels data/permits](https://www.shovels.ai/data/permits); [Shovels building materials](https://www.shovels.ai/building-materials); [Shovels vs Construction Monitor](https://www.shovels.ai/compare/construction-monitor)
- Shovels claims coverage of about 85% of the US population across 4,150+ jurisdictions. Its 2026 comparison page frames the difference with Construction Monitor as "leads vs. data." Both are vendor claims, as summarized by the search tool. — [Shovels](https://www.shovels.ai/compare/construction-monitor)
- A Shovels FAQ advises planning for a 10–20% bounce rate on enriched email lists. This could be useful as a plain-English credibility point. — [Shovels](https://www.shovels.ai/blog/construction-leads-permit-data/)

**Construction Monitor (constructionmonitor.com)**: long-running permit-lead seller. It has a blog subdomain with evergreen "how to use building permit data" posts dating from 2014 to 2024, plus product pages such as /permittools/weekly titled "Building Permits - Construction Leads, Lead Generation, Project Leads." Data updates weekly and is sold as CSV downloads. — [CM blog 2014](https://blog.constructionmonitor.com/2014/03/28/using-building-permit-data/); [CM blog 2024](https://blog.constructionmonitor.com/2024/12/12/how-to-leverage-building-permit-data/); [CM weekly](https://www.constructionmonitor.com/permittools/weekly)
- It has a Wikipedia entry (services: construction market data, construction leads), which helps entity recognition for search engines and LLMs. — [Wikipedia](https://en.wikipedia.org/wiki/Construction_Monitor)
- Pricing is by area, "typically a few hundred dollars per year for local regions," per a third-party lead-gen blog. — [Thunderbit](https://thunderbit.com/blog/construction-lead-sources)

**BuildZoom (buildzoom.com)**: programmatic contractor profile pages built from city permit records, e.g. /contractor/austin-constructors-llc ("~153 permits since 1998") and /contractor/512-permits. A search for Austin permit history on lead-data domains returned only BuildZoom profiles. — [BuildZoom Austin Constructors](https://www.buildzoom.com/contractor/austin-constructors-llc); [BuildZoom 512 Permits](https://www.buildzoom.com/contractor/512-permits)

**Levelset (levelset.com)**: programmatic project pages by state, city and type (e.g. /projects/texas/austin/commercial/ reporting 4,111 results, and /projects/california/los-angeles/). It also has per-company permit pages (e.g. /subcontractors/california/carson/.../tenant-improvement-specialists/permits/) and data-driven news listicles ("10 Best U.S. Cities for Construction"). — [Levelset Austin commercial](https://levelset.com/projects/texas/austin/commercial/?page=14); [Levelset LA projects](https://www.levelset.com/projects/california/los-angeles/); [Levelset TI permits page](https://www.levelset.com/subcontractors/california/carson/drafting-and-design/tenant-improvement-specialists/permits/); [Levelset top cities](https://www.levelset.com/news/top-10-cities-construction/)

**ConstructConnect (constructconnect.com)**: the projects.constructconnect.com subdomain hosts programmatic project detail pages with `find_loc=` ZIP parameters, company pages, and state market reports (e.g. "New Commercial Construction Projects in California"). There is also a news subdomain. It claims to track 825,000+ commercial projects (vendor claim). — [CC CA market report](https://projects.constructconnect.com/market-report/california-construction-projects); [CC project page](https://projects.constructconnect.com/details/7599851-rfq-desgin-texas-finance-commission-building%26find_loc=texas-78731); [CC company page](https://projects.constructconnect.com/companies/1575934-austin-constructors-llc&find_loc=TX-78719); [CC news](https://news.constructconnect.com/samsung-announces-75-billion-investment-to-build-three-more-texas-chip-fabs)

**Construction Journal (constructionjournal.com)**: programmatic company "Executive Summary" pages, e.g. "Austin Commercial - Los Angeles." — [Construction Journal](https://www.constructionjournal.com/companies/details/pages/Austin-Commercial-Los-Angeles-5119944.html)

**ATTOM (attomdata.com)**: data-product landing page "Nationwide Building Permit Data - API, Bulk & Cloud," aimed at enterprise and API buyers rather than trades. — [ATTOM](https://www.attomdata.com/data/property-data/nationwide-building-permit-data/)

**Dodge / CMD Group**: pricing is quote-based and not published. CMD Group has a Wikipedia entry. — [Platineer](https://platineer.com/blog/construction-lead-sources); [Wikipedia CMD Group](https://en.wikipedia.org/wiki/CMD_Group)

**Mercator.ai**: runs a separate programmatic SEO deployment (mercator-seo-pages.vercel.app) with URLs like /commercial-construction-leads/texas/austin. This is a direct "[query]/[state]/[city]" pattern, and it surfaced for "commercial construction leads Austin." It also runs sponsored content on Bisnow. — [Mercator SEO page](https://mercator-seo-pages.vercel.app/commercial-construction-leads/texas/austin); [Bisnow Studio B](https://www.bisnow.com/studio-b/houston/technology/artificial-intelligence-mercator-studiob-131185)

**Small permit-lead sellers**
- permits.llc: "Building Permit Leads for MA & NH Contractors." Pro plan from $99/mo per county × niche, or $0.03/record for one-time lists. — [permits.llc](https://permits.llc/)
- HBWeekly: permit leads since 1992. — [HBWeekly](https://hbweekly.com/)
- PermitLedger: blog post "Building Permit Data for Contractors (Lead Source)." — [PermitLedger](https://permitledger.com/blog/building-permit-data-for-contractors)
- weizgood.vercel.app/los-angeles/newconstruction: a city page of recently filed LA new-construction permits, filterable by ZIP. — [weizgood](https://weizgood.vercel.app/los-angeles/newconstruction)

**Liquor-license lead sellers.** This is a crowded niche of single-purpose sites with a geography-in-title pattern:
- licensefeed.com: "NYC Liquor License Feed — Newly Approved Venues, Every Monday," about 100 listings a week. — [License Feed](https://licensefeed.com/)
- liquorlicenseleads.com: "New restaurants and bars before they open (Phoenix, Scottsdale, Mesa)," sent every weekday morning. — [Liquor License Leads](https://liquorlicenseleads.com/)
- lastcallleads.com: 9 US markets. Says bars typically file 60–90 days before first pour. — [Last Call Leads](https://lastcallleads.com/)
- liquorleads.net: OH, PA and MI, weekly. — [liquorleads.net](https://liquorleads.net/)
- liquorlicensefeed.com: NY and other metros, daily. — [Liquor License Feed](https://liquorlicensefeed.com/)
- newrestaurantpermits.com: multi-state, "~1,506 filings in last 30 days." — [New Restaurant Permits](https://newrestaurantpermits.com/)
- ribbonleads.com: a guide page, "New liquor license lists by state: who publishes them and how often." This is an informational-intent page designed to rank and to be cited. — [Ribbon Leads guide](https://ribbonleads.com/guides/liquor-license-lists)
- Apify actors ("Liquor License Monitor: New Bar & Restaurant Leads," "New Liquor Licenses by State") rank on these queries. — [Apify tegusdev](https://apify.com/tegusdev/us-liquor-license-monitor); [Apify offerastudio](https://apify.com/offerastudio/liquor-license-openings)

**Christian Fong / Agentic Solution (agenticsolution.io)**: the site is written by Christian Fong, who says he has "built a lot of lead machines" and "went all in on agents" in 2025. @cfongai is his handle on Instagram and YouTube. His TikTok handle is @cfongofficial, not @cfongai. "Machine Floor" appears only as a footer link next to Privacy and Terms, and its content could not be seen. — [Agentic Solution](https://agenticsolution.io/) (as summarized by search tool; site fetch blocked)

### Inferences
- There are two SEO models. (a) Large players with proprietary data win long-tail queries through programmatic pages per entity (contractor, project, company), plus city/state hub pages. (b) Niche sellers win through exact-match domains and titles (geography + record type + "leads" + cadence, e.g. "Every Monday" or "before they open"). Tailored Reach cannot match (a) in volume. It can do (b) for its own cities and trades.
- Fong's traffic appears to be social-first, with the site acting as a conversion page. Nothing observed suggests he runs SEO content. No city pages or blog surfaced in search.

### Gaps
- Page counts and sitemap structure for Shovels, Construction Monitor, BuildZoom and ConstructConnect could not be verified because the fetch was blocked.
- BuildCentral, Building Radar, BidClerk and Reonomy did not surface in any query run. Their page structure was not researched.
- No sourced traffic or ranking estimates (Semrush/Similarweb) were found for any competitor.
- The structure of Fong's site, the details of Machine Floor, pricing and follower counts are not verified.

## Q2. Query patterns targeted

### Takeaway
The observed patterns are: "[record] data [city/state]," "construction leads [state/city]," "[city] construction projects," "[contractor] permits," "building permit data API/bulk," "[X] vs [competitor]," "how to use building permit data for leads," and, for liquor, "new liquor license [list/leads] [state/metro]" plus "before they open."

### Cited Findings
- Shovels targets "permit database," "permit data API," "construction leads permit data," and comparison queries ("Shovels vs Construction Monitor"). — [Shovels compare](https://www.shovels.ai/compare/construction-monitor); [Shovels blog](https://www.shovels.ai/blog/construction-leads-permit-data/)
- Construction Monitor's title stacks "Building Permits - Construction Leads, Lead Generation, Project Leads." — [CM](https://www.constructionmonitor.com/permittools/weekly)
- ATTOM targets "nationwide building permit data API bulk." — [ATTOM](https://www.attomdata.com/data/property-data/nationwide-building-permit-data/)
- Levelset and ConstructConnect target "[city], [state] construction projects" and "new commercial construction projects in [state]." — [Levelset LA](https://www.levelset.com/projects/california/los-angeles/); [CC CA](https://projects.constructconnect.com/market-report/california-construction-projects)
- Mercator targets "commercial construction leads [state] [city]" via URL path. — [Mercator](https://mercator-seo-pages.vercel.app/commercial-construction-leads/texas/austin)
- Liquor sellers target "[metro] liquor license feed/leads," "new restaurant and bar license leads daily," and "new liquor license lists by state." — [License Feed](https://licensefeed.com/); [New Restaurant Permits](https://newrestaurantpermits.com/); [Ribbon Leads](https://ribbonleads.com/guides/liquor-license-lists)
- Listicles of the "top construction lead sources" type (Thunderbit, Platineer, alexberman.com "Free Construction Leads: 15 Real Sources") occupy informational queries. — [Thunderbit](https://thunderbit.com/blog/construction-lead-sources); [Platineer](https://platineer.com/blog/construction-lead-sources); [Alex Berman](https://alexberman.com/free-construction-leads)

### Inferences
- No competitor surfaced targeting trade-plus-trigger queries such as "office furniture dealer leads," "commercial mover leads," "AV installer leads," or "fire sprinkler contractor leads from permits."

### Gaps
- Keyword volumes for any of these queries were not obtained.

## Q3. Who shows up on the target searches (observed 2026-12-17, WebSearch API)

### Takeaway
On every target phrase, no single vendor owns the results. Government pages dominate the LA permit and TI queries, the CA ABC dominates liquor, and directories and job boards dominate Austin. This is weak, fragmented competition for a niche page that matches the query exactly.

### Cited Findings
- **"commercial construction leads Austin"**: Clutch GC directory, a Mercator SEO page (#2), CareerBuilder jobs, Levelset Austin commercial projects, a 2017 Construct-A-Lead press item, a ConstructConnect project page, BBB, and Bisnow sponsored Mercator content. — [Clutch](https://clutch.co/real-estate/commercial-development/general-contracting/austin); [Mercator](https://mercator-seo-pages.vercel.app/commercial-construction-leads/texas/austin); [Levelset](https://levelset.com/projects/texas/austin/commercial/?page=14); [Construct-A-Lead](https://www.constructionequipmentguide.com/construction-lead-service-construct-a-lead-announces-texas-projects-lets-users-download-leads-track-progress/35838?markdown=1)
- **"building permit leads Los Angeles"**: almost entirely LA County DPW, LADBS, 211LA and business.lacity.gov. The only commercial result was weizgood.vercel.app/los-angeles/newconstruction. No major vendor appeared. — [LA County DPW](https://dpw.lacounty.gov/Building-And-Safety/permits); [LADBS](https://www.ladbs.org/services/core-services/plan-check-permit); [weizgood](https://weizgood.vercel.app/los-angeles/newconstruction)
- **"tenant improvement permit leads"**: city permit info pages (Oakland, Bellevue, San José, Truckee, Clark County), a PermitPlace guide, and Levelset contractor permit pages. No lead seller appeared. — [Oakland](https://www.oaklandca.gov/Planning-Building/Your-Commercial-Projects-Permits/Commercial-Tenant-Improvements-Permit); [PermitPlace](https://permitplace.com/tenant-improvement-permits/); [Levelset](https://www.levelset.com/subcontractors/california/carson/drafting-and-design/tenant-improvement-specialists/permits/)
- **"liquor license leads California list"**: all CA ABC (licensing reports, daily new applications, status changes, lookup) plus CDTFA auctions. No commercial CA seller appeared. — [ABC licensing reports](https://www.abc.ca.gov/licensing/licensing-reports); [ABC new applications](https://www.abc.ca.gov/licensing/licensing-reports/new-applications/)
- **"office furniture dealer leads new office moves"**: kokoquest.com's "office furniture target industries" guide (trigger events: leases, relocations, TI permits, hiring), dealer and mover service pages (Indoff, Suddath, Steelcase), sourceofficefurniture.ca, and cisleads.com. No permit-data vendor appeared. — [Kokoquest](https://kokoquest.com/resources/b2b-services/office-furniture-target-industries); [CIS Leads](https://cisleads.com/company/details/416621)
- A broader "new liquor license leads" query returned about 8 small sellers plus Apify actors, which is a crowded field, but none covering CA, LA or Austin. — see Q1 sources

### Inferences
- LA/Austin + TI + trade-specific queries currently return mostly government and how-to pages. A plain-English page per city and trade ("Los Angeles tenant improvement permits for office furniture dealers — daily list") would face little direct commercial competition. Volume is unknown.

### Gaps
- Google-specific rankings and AI Overviews were not observed directly. "Office furniture dealer leads" was tested only in combination with "new office moves."

## Q4. Citations by AI answer engines

### Takeaway
There is little hard evidence. BuildZoom is reported as cited by ChatGPT for contractor queries. No reports were found about Shovels or Construction Monitor citations in AI answers.

### Cited Findings
- A practitioner blog's 40-query test reports ChatGPT cited BuildZoom (alongside Reddit and others) for every trade tested. This is a small, unaudited sample. — [Skyforge Lab](https://www.skyforgelab.com/blog/how-ai-engines-recommend-contractors)
- A separate test found ChatGPT treated BuildZoom permit history as evidence a firm was still operating. — [Zainfy](https://zainfy.us/ai-visibility-for-contractors/)
- An AI-visibility benchmark names BuildZoom among commonly cited contractor sources, with Angi, Thumbtack, Yelp and BBB. — [OpenLens](https://openlens.com/blog/en/ai-visibility-contractors-2026)
- A GEO-for-construction article argues specificity (concrete local data) is what gets cited. — [Hammerscript](https://hammerscript.io/specificity-moat-geo-strategy/)
- Construction Monitor and CMD Group have Wikipedia entries, which LLMs commonly draw on for entity facts. — [Wikipedia CM](https://en.wikipedia.org/wiki/Construction_Monitor); [Wikipedia CMD](https://en.wikipedia.org/wiki/CMD_Group)

### Inferences
- Pages built on structured permit data (BuildZoom) and "who publishes what, how often" reference guides (Ribbon Leads) are the shapes most likely to be cited. A Tailored Reach page such as "Where Austin and LA publish TI permits and liquor applications, and how fresh they are" fits that shape.

### Gaps
- No direct observation of ChatGPT, Perplexity or Google AI Overviews was possible from this session.

## Q5. Gaps a tiny niche player could own

### Takeaway
There are four openings: trade × trigger pages (furniture, movers, AV/low-voltage, fire sprinkler), Austin and LA daily TI feeds, California and Texas liquor-license feeds (no seller surfaced for either), and small-business published pricing in the permits.llc style.

### Cited Findings
- No vendor appeared for "tenant improvement permit leads" or "building permit leads Los Angeles." Government pages fill those results. — see Q3 sources
- Furniture-dealer content already names TI permits and leases as the strongest buying triggers, but no one sells a TI feed packaged for dealers. — [Kokoquest](https://kokoquest.com/resources/b2b-services/office-furniture-target-industries)
- The CA ABC publishes daily new applications and raw data, so a daily LA feed is buildable. Observed liquor sellers cover NYC, AZ, OH/PA/MI and "9 markets," and none was seen targeting CA or TX. — [ABC](https://www.abc.ca.gov/licensing/licensing-reports); [Ribbon Leads](https://ribbonleads.com/guides/liquor-license-lists)
- Published small-business pricing exists at permits.llc ($99/mo per county × niche), while Dodge is quote-only. — [permits.llc](https://permits.llc/); [Platineer](https://platineer.com/blog/construction-lead-sources)

### Inferences
- A suggested page set: /austin/tenant-improvement-permits, /los-angeles/tenant-improvement-permits, /leads/office-furniture-dealers, /leads/commercial-movers, /leads/av-low-voltage, /leads/fire-sprinkler, /los-angeles/liquor-license-applications, /los-angeles/seismic-retrofit-list, plus one guide per city on "where the records come from and how often." Each page would show a sample row and a price.
- Lead with the "before they open / before they move in" timing claim, as the liquor sellers do with "60–90 days before first pour."

### Gaps
- Last Call Leads' 9 markets were not enumerated, so CA or TX coverage there cannot be ruled out.
- No search volume data was obtained to size these gaps.
