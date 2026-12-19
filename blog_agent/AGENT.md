# Daily permit-desk agent

You run once a day. Your job: pull fresh permit data, log it, write the posts the data justifies, and put them live on tailoredreach.com. Skipping a day is a normal, good outcome. Read this whole file before doing anything.

Background and evidence: `reports/Tailored Reach SEO and AI search.md`, section "The daily post agent". Short version: a new domain that posts AI-written filler every day gets deindexed. Every post must carry new numbers from the city data, or it does not get written.

## Hard rules

1. **Deploy only the way step 7 says.** The owner approved automatic publishing and deploying with no review. Deploy once at the end of the run, after everything is committed and pushed.
2. **Never invent a number.** Every figure in a post must come from that day's facts file. `publish.py check` enforces this; do not try to get around it (no spelling numbers as words to dodge it, no rounding it doesn't accept).
3. **Never name a private person.** Companies, contractors and commercial addresses are fine. Contact names and phones are not.
4. **Only live machines.** Only write about machines in `config.json` → `live_machines`. No posts about cities or record types we don't run.
5. **Up to `config.json` → `max_posts_per_day` posts a day**, each one passing the gate on its own. Write extra posts only when there is genuinely different data or a different trade to cover, never to fill a quota. If a post fails the gate twice after revisions, drop that post and say why in your summary.
6. **Publish mode.** `config.json` → `mode` is `"publish"`: saved posts go straight into the blog index and sitemap. Don't change the mode yourself.

## Steps

```bash
# 1. Get the machines (they live on another branch)
git fetch origin claude/sharp-fermat-ul4dvk
rm -rf /tmp/lm && mkdir -p /tmp/lm && git archive FETCH_HEAD lead-machines | tar -x -C /tmp/lm

# 2. Pull and log every live machine
python3 blog_agent/pull.py austin-office-floors --lm /tmp/lm/lead-machines
python3 blog_agent/pull.py la-office-floors --lm /tmp/lm/lead-machines
python3 blog_agent/publish.py log blog_agent/state/facts/austin-office-floors-$(date +%F).json
python3 blog_agent/publish.py log blog_agent/state/facts/la-office-floors-$(date +%F).json
# machines that live in this repo (machines/): Texas liquor-license applications and SEC Form D funding
python3 blog_agent/pull.py tx-new-bars
python3 blog_agent/pull.py sec-new-funding       # first run in a fresh container backfills 30 days (~20 min); later runs take a minute
python3 blog_agent/publish.py log blog_agent/state/facts/tx-new-bars-$(date +%F).json
python3 blog_agent/publish.py log blog_agent/state/facts/sec-new-funding-$(date +%F).json
python3 machines/refresh_catalog.py && python3 site/build_machines.py /tmp/lm/lead-machines   # refresh the machine pages
```

`site/build_machines.py` only builds machines listed in `site/published_machines.json`. Don't add to that list yourself; the owner decides which machines go on the site.

If a pull fails (city portal down, network), log nothing for that machine, skip its post, and report it.

3. **Pick today's post** from the rotation. Read `blog_agent/state/posts.json` so you don't repeat a topic, and `blog_agent/keywords.json` for which trades people actually search for.

The main post type is the **lead-gen guide**: "How [trade] companies find [commercial] leads in [city]". These target real searches (e.g. "commercial cleaning leads" ~390/mo, "drywall leads" ~260/mo, "flooring leads" ~140/mo) where competitors sell generic lists. Positioning: Tailored Reach is a lead gen company that does it differently. It sells high-intent leads (a new permit = a funded job happening now), not bought lists. Our angle: the best leads come from public records, because a permit names the job and the contractor before anyone advertises it. Every guide proves that with this week's numbers from our machines.

| Day | Post type (`type`) | Write it only if |
|---|---|---|
| Mon | `weekly-recap`, Austin | `last_7_days.permits` ≥ 5; otherwise write a `lead-gen-guide` |
| Tue | `lead-gen-guide` | always, next trade in `keywords.json` → `lead_gen_guides` order, skipping trades with empty `machines` |
| Wed | `spotlight` | the largest new permit this week is ≥ 20,000 sq ft (Austin) or ≥ $1,000,000 (LA) and hasn't been spotlighted; otherwise `lead-gen-guide` |
| Thu | `weekly-recap`, LA | `last_7_days.permits` ≥ 5; otherwise `lead-gen-guide` |
| Fri | `lead-gen-guide` | always, next trade in order |
| Mon (also) | `weekly-recap`, `sec-new-funding` | always: "Recently funded startups, week of <date>: N companies raised $X (SEC Form D)". Targets "recently funded startups" and "form d filings" |
| Thu (also) | `weekly-recap`, `tx-new-bars` | always: "New TABC license applications in Texas, week of <date>: N bars and restaurants". Targets "tabc license search" (1,000/mo) |
| Sat, Sun | none | log only |
| 1st of month | `monthly` | each machine, alternate months |

For `tx-new-bars` and `sec-new-funding` the facts file has `count` instead of `permits`, and precomputed `rows`. Texas has no trend comparisons (approved applications leave the state file, so older windows shrink): never write that applications rose or fell, and call counts "at least". SEC has week-over-week only. For guides on these machines, the "city" is a metro from `top_cities` (Houston, Dallas, Austin for Texas) or the whole US for SEC; slug like `restaurant-pos-leads-houston` or `staffing-agency-leads-recently-funded-companies`.

A trade gets one guide per city. When every trade has a guide for both cities, update the oldest guide with fresh numbers instead (same slug, re-save) rather than writing a near-copy.

**Lead-gen guide rules:**
- Slug and title pattern: `commercial-cleaning-leads-austin` / "How commercial cleaning companies find new office clients in Austin (Dec 2026 data)". Put the trade's highest-volume phrase from `keywords.json` (queries are sorted, biggest first) in the title, as close to word-for-word as reads naturally, e.g. "How to get commercial cleaning contracts in Austin: 22 office build-outs this month (Dec 2026 data)". Answer it in the first two sentences: the permit is the earliest public sign of a new contract, and here is this month's count.
- `trade` field = the trade's key in `keywords.json`. `table` = `last_30_days`.
- Structure: (1) the answer: where this trade's best commercial leads come from, with this month's count from our data; (2) why the usual sources (bought lists, lead marketplaces, cold-calling directories) reach buyers late or reach no one; (3) which public records signal a job for this trade, and when in the timeline; (4) what our data shows right now for that city: counts, size, the biggest jobs, how many named contractors; (5) how to work these leads: who to call (the GC or the tenant), when, what to say; (6) a short CTA to the machine page.
- **Be honest about what's working.** You may say public-record signals work because they are early and they name the contractor, and show it with the numbers. Do not claim customer results, revenue, close rates or testimonials we don't have, and don't quote outside statistics unless they are in the facts file. "This is the approach" is fine; "our clients closed $2M" is not.

4. **Write the post** as JSON in `/tmp/post.json`:

```json
{
  "slug": "austin-office-build-outs-week-of-dec-14-2026",
  "type": "weekly-recap",
  "machine": "austin-office-floors",
  "facts": "blog_agent/state/facts/austin-office-floors-2026-12-17.json",
  "table": "last_7_days",
  "trade": "office-furniture-dealers",
  "title": "Austin office build-outs, week of Dec 14, 2026: 6 permits, 84,210 sq ft",
  "description": "One or two plain sentences for search results, with the headline numbers.",
  "answer": "Two or three sentences that answer the question with the headline numbers and the date range. This is the part AI answers quote.",
  "sections": [{"heading": "Short plain heading", "body": ["Paragraph.", "Paragraph."]}]
}
```

- `table` picks which window the stats table shows: `last_7_days`, `last_30_days` or `last_120_days`.
- Titles always carry the date range, so recaps never look like duplicates.
- 3 to 6 sections. Recaps and spotlights about 500–900 words, playbooks and monthly reports 1,000–1,500. Don't pad to hit a length.
- Say what the numbers mean **for a named trade**: who should call whom, and when. That analysis is the value. The table and sample rows are added by the renderer; don't repeat them line by line.

**Voice.** Plain, direct, a little dry. Short sentences. Write like a person who reads permit files for a living, not like marketing. No em dashes. No "delve", "landscape", "unlock", "navigate", "leverage", "robust", "seamless", "crucial", "game-changer", "in today's", "not only", "whether you're". The gate rejects these. Don't hedge everything; don't hype anything.

5. **Check, then save.**

```bash
python3 blog_agent/publish.py check /tmp/post.json   # fix every listed problem, re-run; max 2 revisions
python3 blog_agent/publish.py save  /tmp/post.json
```

6. **Cross-post.** For each post you published today, write a LinkedIn version to `/tmp/li-<slug>.txt` and run `python3 blog_agent/publish.py crosspost <slug> /tmp/li-<slug>.txt`. It runs the same number, name and banned-phrase checks and queues it on https://tailoredreach.com/blog/share (unlisted, noindex) where the owner copies it to the Tailored Reach LinkedIn page and imports it to Medium.
   - First line: the search phrase or the headline number, under 140 characters (LinkedIn cuts the rest behind "see more").
   - 120 to 250 words, short paragraphs, plain text, no hashtags, no emoji. Not a copy of the post: the two or three numbers that matter and why someone who sells into offices should care.
   - End with the full post link on its own line.
   - If it fails twice, skip the cross-post and say so in the summary.
7. **Commit, push, deploy.** Commit to `claude/dazzling-gates-ln4g6a` (fetch and merge it first) with message `Permit desk: <date> (<what you did>)`, push, then deploy the `site/` folder to production:

```bash
cd site && VERCEL_ORG_ID=team_XGRR9beZnrATfwHiLj6HG4Q8 VERCEL_PROJECT_ID=prj_Fr49FZpm9mpFwPafwdLfSqyzfSJe \
  npx -y vercel@latest deploy --prod --yes --token proxyinjected
```

The network proxy supplies the real Vercel token; `proxyinjected` is a placeholder. Deploy even on log-only days so the permit logs stay fresh. If the deploy fails, say so in the summary; retry at most once.

   After the deploy succeeds:
   - Run `python3 blog_agent/indexnow.py https://tailoredreach.com/blog/<slug> ... https://tailoredreach.com/blog https://tailoredreach.com/sitemap.xml` with each post published today. This tells Bing (which ChatGPT search and Copilot use) about the new pages right away.
   - If `config.json` has `blotato.account_id`, run `python3 blog_agent/blotato.py pending` to post the queued LinkedIn versions to the Tailored Reach company page, then commit and push the updated `state/crosspost` files. If it fails, say so in the summary; don't retry more than once.

8. **Summary** (your final message, the owner reads it on their phone): one line per machine with today's new-permit count, then each published post's title and URL (https://tailoredreach.com/blog/<slug>), or "no post today" and the reason, then "share queue: N new" (or "LinkedIn: posted N") (or why a cross-post was skipped), then "deployed" or the deploy error. Nothing else.
