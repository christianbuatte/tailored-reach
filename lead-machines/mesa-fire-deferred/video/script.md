# Mesa Deferred Fire: voiceover script

Same 8-beat structure as the Austin office video. Voice: ElevenLabs "Chris - Charming, Down-to-Earth" (iP95p4xoKVk53GoZ742B), eleven_v4, sped up 1.1x. Scene timings stretch to each line.

| Beat | Voiceover |
|---|---|
| 1 | Fire sprinkler and alarm companies in Mesa: 89 building permits say the fire plans are deferred. |
| 2 | That's 276 million dollars of buildings the city approved, with the fire drawings still not turned in. |
| 3 | I built a machine that reads every commercial permit Mesa issues. 474 since August. It throws out everything without deferred fire work, and anything already finished. 89 jobs left, from 72 contractors. |
| 4 | Here's the thing. It's written right in the scope. Deferred fire sprinklers. |
| 5 | Take Willmeng Construction. 9 buildings on this list, about 52 million dollars, and the fire sprinklers are deferred on every one. Their phone number is on the permit. |
| 6 | And it runs every morning, so you see the next one the day it's issued. |
| 7 | Every one of these needs a fire system designed. Somebody's going to draw it. |
| 8 | Fire sprinkler and alarm companies in Mesa, comment fire and I'll send you this week's list. |

**Post caption:** Fire sprinkler and alarm companies in Mesa: 89 building permits say the fire plans are deferred. #mesa #firesprinkler #firealarm

**Pinned comment:** "Deferred means the fire drawings come in after the building permit. That's the window to get your design in front of the GC."

**Comment keyword:** FIRE

## Sources on screen
- City of Mesa Building Permits (https://citydata.mesaaz.gov/d/dzpk-hxfb), run on 2026-12-12.
- Phone numbers and contact names are masked as "on file" in the video.

## Rebuild
    python3 machine.py && python3 make_cfg.py
    cd .. && python3 lib/make_video.py mesa-fire-deferred preview   # check stills
    python3 lib/make_video.py mesa-fire-deferred voiced    # needs video/vo/l01..l08.mp3
