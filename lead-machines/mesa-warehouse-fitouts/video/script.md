# Mesa Warehouse Fit-Outs: voiceover script

Same 8-beat structure. Voice: ElevenLabs "Chris - Charming, Down-to-Earth", eleven_v4, sped up 1.1x.

| Beat | Voiceover |
|---|---|
| 1 | Forklift and racking dealers in Mesa: 48 warehouses are being fitted out right now. |
| 2 | That's almost six million square feet. And a new tenant usually means new racking, dock doors and forklifts. |
| 3 | I built a machine that reads every commercial permit Mesa issues. 1,446 in the last year. It throws out everything that isn't a warehouse, the small jobs, and anything already finished. 48 warehouses left, from 35 contractors. |
| 4 | Here's the thing. The permit says warehouse, and it says how big. |
| 5 | Take 9560 E Pecos Rd. A build-out of nine hundred fifty-nine thousand square feet, still under construction. FCL Builders is the contractor, and their number is on the permit. |
| 6 | And it runs every morning, so you see the next one the day it's issued. |
| 7 | A new tenant means new racking. Somebody's going to sell it. |
| 8 | Forklift and racking dealers in Mesa, comment rack and I'll send you this week's list. |

**Post caption:** Forklift and racking dealers in Mesa: 48 warehouses are being fitted out right now. #mesa #warehouse #forklift

**Pinned comment:** "The permit names the GC, not the tenant. Call the GC to find out who's moving in."

**Comment keyword:** RACK

## Sources on screen
- City of Mesa Building Permits (https://citydata.mesaaz.gov/d/dzpk-hxfb), run on 2026-12-12.
- Phones are not shown in the video.

## Rebuild
    python3 machine.py && python3 make_cfg.py
    cd .. && python3 lib/make_video.py mesa-warehouse-fitouts voiced
