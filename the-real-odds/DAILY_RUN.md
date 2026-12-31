# Daily run: keep one Short a day on The Real Odds

A scheduled session runs this every day, with nobody watching. Goal: there is always a
Short scheduled for each of the next 3 days. Work in `the-real-odds/video`.
Read `AGENT_PLAYBOOK.md` (Shorts-only rules) first.

## 0. Check the keys (stop if missing)
- `python3 tools/yt_upload.py whoami` must print the channel. If it fails with
  `invalid_grant` or a missing token, stop: the owner has to sign in again. Say so in the
  run's final message, with a fresh link from `python3 tools/yt_upload.py auth`.
- ElevenLabs and Gemini keys come from env vars `ELEVENLABS_API_KEY` / `GEMINI_API_KEY`
  or from the environment's network secrets. Never print or commit a key.

## 1. See what's queued and how things did
- List the uploads playlist (see `yt_upload.py` `api()`): count Shorts with `publishAt`
  in the next 3 days. If 3 are already queued, only do step 2 and stop.
- Pull Analytics (views, averageViewPercentage, subscribersGained by video, last 28 days).
  Note what's winning in `shorts/LOG.md` (one line per run).

## 2. Research (cheap, every run)
- YouTube Data API `search` (`type=video`, `videoDuration=short`, `order=viewCount`,
  `publishedAfter` = 7 days ago) on a few queries in and next to our lane: true crime,
  heists, scams, weird history, odd facts, "in real life".
- Score = views ÷ the channel's average views per video. 5x or more = an outlier.
- Copy the topic and the promise, never the script or the art. Avoid topics already in
  `shorts/LOG.md`.

## 3. Pick what to make
What has worked for us so far (Dec 2026): one true story or one surprising number, plus a
twist, with the title stating the twist. "Pensioners Robbed a London Vault" (heavy replays),
"Only 2 in 100 Burglars Go to Prison. But…" (1.3K), "GTA 6 Bank Heist in Real Life"
(77% watched), "Sharks Killed 1, Stairs Killed 2,965". Flops: series titles with no
surprise ("GTA 1-Star Wanted Level in Real Life", ~10 views).
Lane (owner's call, Dec 31): **mini true stories with a twist**, on this same channel.
Any topic: heists and scams, odd history, weird science, strange coincidences, business
flops. The test is the twist, not the topic: one sentence that makes someone say "wait, what?"
Keep crime as roughly a third while the numbers are still coming in; lean toward whatever wins.
Open ideas: "The 10 Days That Never Happened" (1582, Oct 4 then Oct 15); the Cezanne taken
from Oxford's Ashmolean during the millennium fireworks (verify).

## 4. Write it (facts first)
- Verify every number and claim with a web search before writing. If you can't confirm
  it, cut it. Name the source in the description.
- 5-6 beats, 420-550 characters total, so ~25-35 s at 1.25x. Hook in the first line,
  payoff in the last line, no "follow for more".
- Never a how-to for committing or getting away with a crime. "Why it doesn't work" is fine.
- No real logos, game art or characters in image prompts.

## 5. Build and schedule
Copy `shorts/calendar/` as the pattern (`beats.json`, `art.json`, `spec.json`), in a new
folder `shorts/<slug>/`:
```
BEATS=shorts/<slug>/beats.json AUDIO_DIR=audio_<slug> python3 tools/tts.py
PROMPTS=shorts/<slug>/art.json bash tools/gen_art.sh     # re-run once if any image is missing
python3 tools/build_short.py shorts/<slug>/spec.json /tmp/<slug>.mp4
```
- Grab 3 frames with ffmpeg and look at them before uploading (text overlapping art,
  wrong-looking images: fix and rebuild).
- Upload with `python3 tools/yt_upload.py upload /tmp/<slug>.mp4 meta.json`, meta like
  `shorts/calendar` in git history: title ending ` #shorts`, `privacy: private`,
  `publishAt` = the next free day at 17:00:00Z, `madeForKids: false`, `categoryId: "27"`.
- Commit the new `shorts/<slug>/` folder and images, append to `shorts/LOG.md`
  (date, video id, title, topic), push to the current branch.

## Budget
- Images ~4.5 cents each, 5-6 per Short. Stay under $20/month (`tools/image_usage.jsonl`).
- ElevenLabs Starter: ~40K characters/month, enough for ~70 Shorts. Check the remaining
  count before voicing; if under 600, stop and say so.
