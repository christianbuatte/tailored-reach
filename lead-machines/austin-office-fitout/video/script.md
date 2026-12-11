# Austin office floors: voiceover script (v2, ~43s)

Kallaway structure: hook with a "but" turn, proof, rehook + villain, one real job, rehook + deliverable, a last line that loops, one CTA. Record it in your own voice, plain and fast. About 125 words.

| Time | Voiceover | On screen |
|---|---|---|
| 0:00 | Furniture dealers in Austin: 97 office floors are being built out right now. | Hook text, permit dots on the map |
| 0:03 | But the contractor's name and number for every one is sitting in a public city file. | "Public." |
| 0:06 | I built a machine that reads every permit Austin issues. 909 since August. It throws out roofs, signs and warehouses. 97 office floors left. 51 contractors to call. | Funnel: 909 → 97 floors → 71 buildings → 51 contractors |
| 0:14 | Here's the thing though. Nobody announces a floor build-out. The permit does. | City of Austin data portal, floors 1–7 highlighted |
| 0:18 | Take 1103 West 24th. Brand-new building. Seven floors, 113,000 square feet. OGH Development is building all of it. | Map zoom + card |
| 0:26 | And it runs every morning, so you hear about the next floor the day the city signs off. | The Floor List on a phone |
| 0:33 | Every office floor in Austin gets furniture. Somebody's going to sell it. | Last line (loops to the hook) |
| 0:38 | Furniture dealers in Austin, comment FLOOR and I'll send you this week's list. | Comment "FLOOR" |

**Post caption:** Furniture dealers in Austin: 97 office floors are being built out right now. #austin #officefurniture #commercialrealestate

**Pinned comment:** "Furniture, AV and moving get picked during the build-out, not before the permit. That's the window this catches."

## Sources on screen
- Counts, addresses, floors, square feet and contractors: City of Austin Issued Construction Permits (datahub.austintexas.gov), run on 2026-12-11.
- `city_permit_1103.png`: screenshot of that portal filtered to 1103 W 24th St.
- Map roads and river are a stylized approximation, not survey-accurate.

## Rebuild
    python3 -c "s=open('scene.html').read().replace('DATA_JSON',open('data.json').read());open('scene_built.html','w').write(s)"
    node render.js "$PWD/scene_built.html" austin_office_fitout.mp4 43.5 30

## Voiced version

`austin_office_fitout_vo.mp4` (52.4s): ElevenLabs voice "Chris - Charming, Down-to-Earth" (iP95p4xoKVk53GoZ742B), model eleven_v4, one clip per line in `vo/` (not committed), sped up 1.1x. `vo_sync.py` stretches each scene to its line and muxes the audio. ElevenLabs flow: "Austin Office Floors voiceover".
