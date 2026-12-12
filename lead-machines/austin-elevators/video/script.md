# Austin Elevator Jobs: voiceover script

Same 8-beat structure as the Austin office video. Voice: ElevenLabs "Chris - Charming, Down-to-Earth" (iP95p4xoKVk53GoZ742B), eleven_v4, sped up 1.1x.

| Beat | Voiceover |
|---|---|
| 1 | Elevator companies in Austin: 35 new buildings, four stories or taller, got permits in the last twelve months. |
| 2 | That's 272 floors and over six thousand units. And the general contractor's number is on every permit. |
| 3 | I built a machine that reads every new-building permit Austin issues. Over a thousand in the last year. It throws out anything under four stories, the sheds and the public jobs. 35 buildings left, from 29 contractors. |
| 4 | Here's the thing. The permit lists the floors, and who's building it. |
| 5 | Take 62 East Ave. 57 stories. 215 units, over five hundred thousand square feet. Summit Design Build is building it, and their number is right there. |
| 6 | And it runs every morning, so you see the next tower the day the city signs off. |
| 7 | Every one of these needs elevators. Somebody's going to install them. |
| 8 | Elevator companies in Austin, comment elevator and I'll send you this week's list. |

**Post caption:** Elevator companies in Austin: 35 new buildings, four stories or taller, got permits in the last twelve months. #austin #elevator #construction

**Pinned comment:** "Mid-rise apartment jobs often haven't picked an elevator sub at permit. That's where this list earns its keep."

**Comment keyword:** ELEVATOR

## Sources on screen
- City of Austin Issued Construction Permits (https://datahub.austintexas.gov/d/3syk-w9eu), run on 2026-12-12.
- Phones, contact names and house numbers are not shown in the video.

## Rebuild
    python3 machine.py --days 365 && python3 make_cfg.py
    cd .. && python3 lib/make_video.py austin-elevators preview
    python3 lib/make_video.py austin-elevators voiced
