import csv, glob, json, datetime as dt
K = list(csv.DictReader(open(sorted(glob.glob("out/austin_elevators_*.csv"))[-1])))
S = json.load(open(sorted(glob.glob("out/summary_*.json"))[-1]))
h = K[0]; since = dt.date.fromisoformat(S["since"]).strftime("%B %Y")
import re
first = lambda s: re.sub(r"\s+(General Contract\w*|Construction Co\w*|INC\.?|Inc\.?|LLC)$", "", s.split(",")[0].strip(), flags=re.I)
dropped = sum(S["dropped"].values())
pts = [[float(k["lat"]), float(k["lon"]), int(k["sqft"]) or 1] for k in K if k["lat"]]
cfg = {
 "top": "AUSTIN · NEW BUILDINGS · 4+ STORIES",
 "hook": f"Elevator companies in Austin:<br><em>{S['kept']} new buildings</em>, four stories or taller.",
 "turn": f"<em>{S['floors']} floors.</em> {S['units']:,} units.", "turnSub": "Every general contractor's number is on the permit.",
 "funnel": [["New-building permits read", S["read"], False], ["Under 4 stories", S["dropped"]["under 4 stories"], True],
            ["Sheds, pads, public jobs", S["dropped"]["accessory structure"] + S["dropped"]["public project"], True],
            ["Buildings 4+ stories", S["kept"], False], ["Floors", S["floors"], False], ["Contractors to call", S["contractors"], False]],
 "proofLine": "The permit lists the floors. <em>And who's building it.</em>",
 "record": {"source": "datahub.austintexas.gov · Issued Construction Permits", "cols": ["Address", "Floors", "Contractor"],
            "rows": [[k["address"][:22], k["floors"], first(k["gc_company"])[:20]] for k in K[:7]], "hl": [0, 1, 2]},
 "hero": {"lat": float(h["lat"]) if h["lat"] else None, "lon": float(h["lon"]) if h["lon"] else None, "title": h["address"],
          "kv": [["STORIES", h["floors"]], ["UNITS", h["units"]], ["SQUARE FEET", f"{int(h['sqft']):,}"], ["GENERAL CONTRACTOR", f"{first(h['gc_company'])} · phone on file"]]},
 "list": {"title": "The Elevator List · Austin", "sub": f"Mon 7:00 AM · {S['kept']} buildings · {S['floors']} floors",
          "items": [[k["address"][:28], f"{k['floors']} stories · {first(k['gc_company'])[:22]}"] for k in K[:6]]},
 "closer": "Every one of these needs elevators.<div style='margin-top:40px;color:#f5a524'>Somebody's going to install them.</div>",
 "ctaWho": "Elevator companies in Austin:", "keyword": "ELEVATOR",
 "caps": [f"{S['kept']} BUILDINGS · 4+ STORIES", f"{S['floors']} FLOORS", f"{S['read']} READ → {S['kept']} KEPT", "FLOORS + CONTRACTOR",
          f"{h['floors']} STORIES · ONE TOWER", "THE LIST, EVERY MORNING", "SOMEBODY'S INSTALLING THEM", 'COMMENT "ELEVATOR"'],
 "points": pts, "heroZoom": 5,
}
lines = [
 f"Elevator companies in Austin: {S['kept']} new buildings, four stories or taller, got permits in the last twelve months.",
 f"That's {S['floors']} floors and over six thousand units. And the general contractor's number is on every permit.",
 f"I built a machine that reads every new-building permit Austin issues. Over a thousand in the last year. It throws out anything under four stories, the sheds and the public jobs. {S['kept']} buildings left, from {S['contractors']} contractors.",
 "Here's the thing. The permit lists the floors, and who's building it.",
 f"Take {h['address']}. {h['floors']} stories. {h['units']} units, over five hundred thousand square feet. {first(h['gc_company'])} is building it, and their number is right there.",
 "And it runs every morning, so you see the next tower the day the city signs off.",
 "Every one of these needs elevators. Somebody's going to install them.",
 "Elevator companies in Austin, comment elevator and I'll send you this week's list.",
]
json.dump(cfg, open("video/cfg.json", "w"), indent=1); json.dump(lines, open("video/lines.json", "w"), indent=1)
print(h["address"], h["lat"], h["lon"], len(pts), since); print("\n".join(lines))
