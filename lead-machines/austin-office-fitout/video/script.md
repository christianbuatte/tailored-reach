# Austin office fit-outs: voiceover script (41s)

Timed to the rendered video. Record it in your own voice; read it plain, not salesy.

| Time | Voiceover | On screen |
|---|---|---|
| 0:00 | 97 office floors in Austin are being built out right now. Here's who's building every one of them. | Hook + dots appearing |
| 0:05 | I pulled every commercial permit the city has issued since August. 909 of them. | Permits read: 909 |
| 0:09 | Threw out the roofs, signs and warehouses. 97 office floors left. 1.4 million square feet. | Funnel counts down |
| 0:15 | Like this one. 1103 West 24th. Seven floors, first-time finish-out, 113,000 square feet. OGH Development is the builder. | Zoom + card |
| 0:23 | Or floors 17 and 18 at 601 West 2nd. 66,000 square feet. Swinerton has it. | Card |
| 0:29 | Every lead comes with the contractor's name and number, straight from the city. If you sell office furniture, AV or moving in Austin, that's your call list for the quarter. | Name + number |
| 0:37 | Comment "Austin" and I'll send it over. | CTA |

**Caption:** 97 office floors being built out in Austin right now. Every one has the GC's name and number. #austin #commercialrealestate #officefurniture

**Pinned comment idea:** "People ask if vendors are already locked in by permit time. Furniture, AV and moving get picked during the build, not before the permit. That's the window."

## Rebuild the video
    python3 -c "s=open('scene.html').read().replace('DATA_JSON',open('data.json').read());open('/tmp/scene_built.html','w').write(s)"
    node render.js /tmp/scene_built.html austin_office_fitout.mp4 41 30

`data.json` comes from the machine's latest run (points, summary, top buildings).
