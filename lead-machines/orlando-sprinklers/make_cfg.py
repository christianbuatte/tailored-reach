"""Write video/cfg.json and video/lines.json from the latest run."""
import csv, glob, json
rows = list(csv.DictReader(open(sorted(glob.glob("out/orlando_sprinklers_*.csv"))[-1])))
S = json.load(open(sorted(glob.glob("out/summary_*.json"))[-1]))
M = lambda x: f"${float(x)/1e6:,.1f}M"
hero = rows[0]
tot = S["total_cost"] / 1e6
drop_sprink = S["dropped"]["sprinkler permit already filed"]
cfg = {
 "top": "ORLANDO · NEW BUILDINGS · PLAN REVIEW",
 "hook": f"Sprinkler contractors in Orlando:<br><em>{S['kept']} new buildings</em> have no sprinkler permit yet.",
 "turn": f"<em>${tot:,.0f} million</em> of buildings. Still in plan review.", "turnSub": "No sprinkler permit on file. Yet.",
 "funnel": [["New-building permits read", S["read"], False], ["Sprinkler permit already filed", drop_sprink, True],
            ["Houses, sheds, small jobs", S["dropped"]["house/small structure"] + S["dropped"]["under $ size"], True],
            ["Public + closed", S["dropped"]["public project"] + S["dropped"]["closed"], True],
            ["Buildings left", S["kept"], False], ["Still in plan review", S["in_review"], False]],
 "proofLine": "Every big job files here first. <em>Fire permit: none.</em>",
 "record": {"source": "data.cityoforlando.net · Permit Applications",
            "cols": ["Project", "Est. cost", "Stage", "Fire permit"],
            "rows": [[r["project"][:22], M(r["cost"]), "In review", "none"] for r in rows[:7]], "hl": [0, 1, 2, 3, 4, 5, 6]},
 "hero": {"lat": hero["lat"], "lon": hero["lon"], "title": "Embrey Minnesota<br><span style='font-size:34px'>1955 Minnesota Ave</span>",
          "kv": [["ESTIMATED COST", M(hero["cost"])], ["SIZE", f"{int(hero['sqft']):,} sq ft"], ["STAGE", "In plan review since Nov 18"], ["SPRINKLER PERMIT", "None filed"]]},
 "list": {"title": "The Sprinkler List · Orlando", "sub": f"Mon 7:00 AM · {S['kept']} buildings · {M(S['total_cost'])}",
          "items": [[r["project"][:30], f"{M(r['cost'])} · {int(r['sqft']):,} sq ft · {r['owner'][:22]}"] for r in rows[:6]]},
 "closer": "Buildings this size need sprinklers.<div style='margin-top:40px;color:#f5a524'>Somebody's going to install them.</div>",
 "ctaWho": "Sprinkler contractors in Orlando:", "keyword": "SPRINKLER",
 "caps": [f"{S['kept']} BUILDINGS · NO SPRINKLERS YET", f"${tot:,.0f}M IN PLAN REVIEW", f"{S['read']} READ → {S['kept']} KEPT",
          "THE CITY FILE TELLS YOU FIRST", "$55.8M · NO SPRINKLER PERMIT", "THE LIST, EVERY MORNING", "SOMEBODY'S INSTALLING THEM", 'COMMENT "SPRINKLER"'],
 "points": [[r["lat"], r["lon"], r["cost"]] for r in rows if r["lat"]], "heroZoom": 5,
}
lines = [
 f"Sprinkler contractors in Orlando: {S['kept']} new buildings just filed with the city, and not one has a sprinkler permit yet.",
 f"That's {round(tot)} million dollars of buildings, all still in plan review.",
 f"I built a machine that reads every new building permit Orlando takes in. {S['read']} since June. It throws out the ones that already filed sprinklers, the houses, and the small jobs. {S['kept']} buildings left.",
 "Here's the thing. Every big job shows up in this file before it breaks ground.",
 f"Take nineteen fifty-five Minnesota Avenue. Embrey. Fifty-five point eight million dollars, three hundred twenty-five thousand square feet. In plan review since November eighteenth. No sprinkler permit.",
 "And it runs every morning, so you see the next one the day it's filed.",
 "Buildings this size need sprinklers. Somebody's going to install them.",
 "Sprinkler contractors in Orlando, comment sprinkler and I'll send you this week's list.",
]
json.dump(cfg, open("video/cfg.json", "w"), indent=1); json.dump(lines, open("video/lines.json", "w"), indent=1)
print(hero["project"], hero["lat"], hero["lon"], len(cfg["points"]))
