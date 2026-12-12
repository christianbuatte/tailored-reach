# Austin New-Home Kitchens: voiceover script

Same 8-beat structure as the Austin office video. Voice: ElevenLabs "Chris - Charming, Down-to-Earth" (iP95p4xoKVk53GoZ742B), eleven_v4, sped up 1.1x. Scene timings stretch to each line.

| Beat | Voiceover |
|---|---|
| 1 | Cabinet shops in Austin: 689 new homes just got building permits. |
| 2 | That's 689 kitchens and 1,852 bathrooms. And the builder's name and number is sitting in the permit. |
| 3 | I built a machine that reads every home permit Austin issues. 1,061 since August. It throws out the pools, the sheds and the garages. 689 new homes left, from 176 builders. |
| 4 | Here's the thing. The permit even says how many baths. |
| 5 | Take Mill Creek. 90 new homes permitted since August. Over two hundred thousand square feet. The contact's name and phone are right there on the permit. |
| 6 | And it runs every morning, so you hear about the next house the day the city signs off. |
| 7 | Every one of those kitchens gets cabinets. Somebody's going to build them. |
| 8 | Cabinet and countertop shops in Austin, comment kitchen and I'll send you this week's list. |

**Post caption:** Cabinet shops in Austin: 689 new homes just got building permits. #austin #cabinets #newconstruction

**Pinned comment:** "Custom builders are the best fit here; the big production builders usually have a cabinet vendor already."

**Comment keyword:** KITCHEN

## Sources on screen
- City of Austin Issued Construction Permits (https://datahub.austintexas.gov/d/3syk-w9eu), run on 2026-12-12.
- Phone numbers and contact names are masked as "on file" in the video.

## Rebuild
    python3 machine.py && python3 make_cfg.py
    cd .. && python3 lib/make_video.py austin-new-homes preview   # check stills
    python3 lib/make_video.py austin-new-homes voiced    # needs video/vo/l01..l08.mp3
