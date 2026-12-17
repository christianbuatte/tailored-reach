# Agent playbook: how we make videos that get views

Read this before working on The Real Odds or the business story channel. It sums up what the owner shared, what our own research found, and what has worked on our channel so far. The thumbnail rules are in [thumbnail_playbook.md](thumbnail_playbook.md).

## 1. Pick topics from what's already working (the outlier method)

- Before every video, run an outlier scan. Use the YouTube Data API (tools/yt_upload.py has the auth) to search 10–20 niche queries for videos from the last ~6 months. Score each one as **views ÷ that channel's average views per video**. Anything 5x or more is a signal.
- Look for patterns that repeat across several outliers, not one-off flukes. From the Dec 11 scan:
  - odds about *you* personally ("1 in 3 trillion chance you're watching this")
  - "How likely are you to…" lists
  - myth-busting with data ("Are serial killers actually smart?")
  - "How dangerous is X *actually*"
  - scams
- Copy the **shape**, not the video. Keep the topic pattern and the promise, then make it ours: real government or academic data, our art style, our angle. Never copy a specific video's script, characters or art.
- Gate: if we can't name a real primary source for the core numbers, we don't make it.

## 2. The first 10 seconds decide everything

- Open with the whole promise and a contrast. Ep3: "Sharks killed one person. Dogs killed 127. Stairs killed almost 3,000."
- No intro, no channel name, no "in this video."
- Hold back the payoff. Promise a #1 or a twist ("number one isn't on anybody's list of fears") and save it for the end.
- Ask a question viewers can answer in the comments ("guess #1"). That boosts comments and keeps people watching to check their guess.

## 3. No slow parts

The owner's rule: *anything slow makes people leave.*
- Something on screen changes at least every ~10 seconds: a new number, chart, image, card or counter.
- Every 60–90 seconds, add a new twist, a reveal, or something that gets worse.
- Teach by doing, not lecturing. No explanation runs longer than two sentences.
- Cut dead stretches entirely. Don't pad to hit a length. Add real material instead (a study, a quiz, a story).
- Narration pace: the owner wants it faster. Run ElevenLabs output through `atempo≈1.12`, which works out to roughly 165–170 words per minute.

## 4. Structure that works

- **Ranked countdowns** with a through-line rule, for example "witness or relationship = solved" or "the more dramatic, the less likely." Restate the rule two or three times, so the list feels like it's proving something.
- **A fictional person, real numbers** ("Meet Ray. Ray is made up. Every number is real."). This gives viewers someone to follow through the stats.
- **Useful takeaway near the end:** something the viewer can actually do, like a family code word, smoke alarms, writing down serial numbers, or learning CPR.
- **End by pointing to another video** on the channel, not with an outro.

## 5. Long-form first, Shorts as trailers (the Beanie Survives lesson)

Owner-supplied analysis, which I couldn't verify myself:
- Beanie Survives grew from one breakout standalone long-form episode (S1E1 ~3M).
- Later episodes decayed: 1.1M, then 922K, down to tens of thousands by Season 2.
- His Shorts did far worse than the episodes.

So:
- Every long-form episode has to work with **zero context**, as if it's the only one anyone sees.
- Comment voting needs an existing audience. Don't build a new channel's first episode around a vote.

Our own data, which complicates this for a brand-new channel:
- With 0 subscribers, long-form got about 0 impressions for days (Ep1: 2 views after 3 days).
- The first Short got **314 views in 2.5 hours**.
- Shorts are how strangers find a new channel. Post a Short every day, cut from the episodes, while the long-form builds.

How to cut Shorts:
- Use tools/make_short.py.
- Pick 20–45 second moments that open on a contrast or shocking number.
- Use a 2-line title on top, in plain words.
- Put the full video link in the description.

### Shorts-only rules
1. **The first second is the whole game.** Studio's "viewed vs. swiped away" number is the Short's real score. Open on the contrast or the number itself, never on setup ("Sharks killed 1. Stairs killed 2,965.").
2. **One idea per Short.** One stat, one twist, one payoff. If you need "and also," it's two Shorts.
3. **20–45 seconds.** Shorter is safer until we have data saying otherwise. Our first hit was 34 seconds.
4. **Text on screen does the hook too.** A 2-line plain-English claim on top, readable with the sound off.
5. **End on the punchline, not a goodbye.** Cut right after the payoff so it loops cleanly. Replays count as views.
6. **A new visual every 2–3 seconds.** Faster than long-form.
7. **Narrator fast.** Speed the voice up 1.25x (atempo=1.25); the user asked for faster than 1.12.
8. **Titles are the claim**, not a label: "Your Ladder Is Deadlier Than a Plane", not "Ladder Statistics".
9. **One a day at a fixed time** (noon ET). The full video goes in the description.
10. **Judge after 48 hours, by swipe-away rate and views.** Make more of what wins, and drop topics that lose twice.

## 6. Titles and thumbnails

- Title formula: the situation or claim, then the stakes or number.
  - Examples: "Why Almost Every Burglar Gets Caught Anyway", "What's Actually Most Likely to Kill You (Ranked by Real Odds)".
  - For story series: "Blackmailed: $100,000 In 30 Days Or Prison | S1E1".
- Thumbnail: one subject, a clean background, 1–3 words or one big number, and never the same words as the title. Make 3 versions and run YouTube Test & Compare on every long-form video.

## 7. Story format (business channel, on hold)

From the owner's examples (Beanie Survives, Grok's "Zombie Outbreak" format map):
- calm, flat, second-person narration
- procedural survival logic with exact numbers (count the cash, the burn, the runway)
- a scoreboard on screen at all times, plus a threat counter that keeps climbing
- a dry running gag
- three mysteries planted early and paid off in the last 20 seconds
- one problem, one fix and one real fact per featured day

The owner also wants it entertaining *and* genuinely useful: real tactics (cold email setup, ads) shown inside the story. Script: business-survives/s1e1_longform.md.

## 8. Facts and safety

- Every number needs a source in the description. Flag anything secondhand in the upload doc.
- Keep it ad-friendly: threats over violence, no gore, nothing that gets the video marked for kids.
- Never put API keys or tokens in the repo, notes or commits. They live in /root/.secrets.

## 9. Production pipeline (where things are)

- Script: `src/epNN/timeline.js` (beats).
- Voice: `tools/tts.py`, then speed it up.
- Images: `tools/gen_art.sh` with an `artNN.json` prompt file, at ~4.5¢ each. Stay under the $20/month image budget.
- Render: Remotion, then a loudnorm pass to -14 LUFS.
- Upload and schedule: `tools/yt_upload.py`. The sign-in expires every 7 days because the app is in Testing mode.
- Cadence: 1 long-form a week (Fri 2 PM ET) and 1 Short a day at noon ET.

## 10. Not yet used

The owner shared an Instagram post on research method (instagram.com/p/DgSbcrbkV_D). Instagram is blocked from this environment, so its contents have never been read. Ask the owner for screenshots, and fold the method in here.
