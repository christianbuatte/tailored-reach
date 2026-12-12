# Orlando Sprinkler Jobs: voiceover script

Same 8-beat structure as the Austin office video. Voice: ElevenLabs "Chris - Charming, Down-to-Earth" (iP95p4xoKVk53GoZ742B), eleven_v4, sped up 1.1x. Scene timings stretch to each line.

| Beat | Voiceover |
|---|---|
| 1 | Sprinkler contractors in Orlando: 14 new buildings just filed with the city, and not one has a sprinkler permit yet. |
| 2 | That's 323 million dollars of buildings, all still in plan review. |
| 3 | I built a machine that reads every new building permit Orlando takes in. 736 since June. It throws out the ones that already filed sprinklers, the houses, and the small jobs. 14 buildings left. |
| 4 | Here's the thing. Every big job shows up in this file before it breaks ground. |
| 5 | Take nineteen fifty-five Minnesota Avenue. Embrey. Fifty-five point eight million dollars, three hundred twenty-five thousand square feet. In plan review since November eighteenth. No sprinkler permit. |
| 6 | And it runs every morning, so you see the next one the day it's filed. |
| 7 | Buildings this size need sprinklers. Somebody's going to install them. |
| 8 | Sprinkler contractors in Orlando, comment sprinkler and I'll send you this week's list. |

**Post caption:** Sprinkler contractors in Orlando: 14 new buildings just filed with the city, and not one has a sprinkler permit yet. #orlando #firesprinkler #construction

**Pinned comment:** "Sprinkler subs get picked during plan review. This file shows you the job before the fire permit is filed."

**Comment keyword:** SPRINKLER

## Sources on screen
- City of Orlando Permit Applications (https://data.cityoforlando.net/d/ryhf-m453), run on 2026-12-12.
- Phone numbers and contact names are masked as "on file" in the video.

## Rebuild
    python3 machine.py && python3 make_cfg.py
    cd .. && python3 lib/make_video.py orlando-sprinklers preview   # check stills
    python3 lib/make_video.py orlando-sprinklers voiced    # needs video/vo/l01..l08.mp3
