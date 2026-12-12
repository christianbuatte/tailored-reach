# LA ADU Kitchens: voiceover script

Same 8-beat structure. Voice: ElevenLabs "Chris - Charming, Down-to-Earth", eleven_v4, sped up 1.1x. The voice reads ADU as A.D.U.

| Beat | Voiceover |
|---|---|
| 1 | Cabinet shops in LA: 1,914 backyard homes just filed with the city. |
| 2 | 961 of them are still in plan check. And every one of them needs a kitchen. |
| 3 | I built a machine that reads every A-D-U filing Los Angeles takes in. 1,436 since August. It throws out the finished jobs, the duplicates and the rebuilds. 1,297 properties left, across 102 ZIP codes. |
| 4 | Here's the thing. The filing says A-D-U, and it tells you exactly where. |
| 5 | Take Reseda. 62 A-D-U filings since August, in one ZIP code. 36 of them still waiting on the city. |
| 6 | And it runs every morning, so you see the next one the day it's filed. |
| 7 | Every A-D-U has a kitchen. Somebody's going to build it. |
| 8 | Cabinet and countertop shops in LA, comment A-D-U and I'll send you this week's list. |

**Post caption:** Cabinet shops in LA: 1,914 backyard homes just filed with the city. #losangeles #adu #cabinets

**Pinned comment:** "These are filings, mostly still in plan check, so the kitchen hasn't been bought. Address and ZIP only, no owner names."

**Comment keyword:** ADU

## Sources on screen
- LA Building and Safety, Building Permits Submitted (https://data.lacity.org/d/gwh9-jnip), run on 2026-12-12.
- House numbers are not shown in the video.

## Rebuild
    python3 machine.py && python3 make_cfg.py
    cd .. && python3 lib/make_video.py la-adu-kitchens voiced
