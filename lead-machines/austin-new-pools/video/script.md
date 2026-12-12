# Austin New Pools: voiceover script

Same 8-beat structure as the Austin office video. Voice: ElevenLabs "Chris - Charming, Down-to-Earth" (iP95p4xoKVk53GoZ742B), eleven_v4, sped up 1.1x.

| Beat | Voiceover |
|---|---|
| 1 | Pool service companies in Austin: 240 new backyard pools just got building permits. |
| 2 | 53 of them in the last thirty days. And every one of them is going to need a pool guy. |
| 3 | I built a machine that reads every pool permit Austin issues. 295 since August. It throws out the repairs, the remodels and the duplicates. 240 brand new pools left, across 34 ZIP codes. |
| 4 | Here's the thing. The permit says new pool, and it gives you the street. |
| 5 | Take ZIP code 7 8 7 0 4. 41 new pools since August, in one part of South Austin. That's a whole service route, before anyone else knocks. |
| 6 | And it runs every morning, so you see the next pool the day the city signs off. |
| 7 | Every pool needs a weekly service. Somebody's going to get the route. |
| 8 | Pool service companies in Austin, comment pool and I'll send you this week's list. |

**Post caption:** Pool service companies in Austin: 240 new backyard pools just got building permits. #austin #poolservice #pools

**Pinned comment:** "Address and street only, no homeowner names. Door hangers and mailers by ZIP work best."

**Comment keyword:** POOL

## Sources on screen
- City of Austin Issued Construction Permits (https://datahub.austintexas.gov/d/3syk-w9eu), run on 2026-12-12.
- Phones, contact names and house numbers are not shown in the video.

## Rebuild
    python3 machine.py && python3 make_cfg.py
    cd .. && python3 lib/make_video.py austin-new-pools preview
    python3 lib/make_video.py austin-new-pools voiced
