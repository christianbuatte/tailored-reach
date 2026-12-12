import csv, glob, json, collections
rows = list(csv.DictReader(open(sorted(glob.glob("out/mesa_fire_deferred_*.csv"))[-1])))
S = json.load(open(sorted(glob.glob("out/summary_*.json"))[-1]))
M = lambda x: f"${float(x)/1e6:,.1f}M"
by = collections.Counter(r["contractor"] for r in rows if r["contractor"])
hc, hn = by.most_common(1)[0]; hj = [r for r in rows if r["contractor"] == hc]
hval = sum(float(r["value"]) for r in hj); hsf = sum(int(r["sqft"]) for r in hj)
nice = lambda c: c.title().replace(", Inc", "").replace(" Inc", "").replace(", Llc", "").replace(" Llc", "").replace(",", "")
tot = S["value"] / 1e6
cfg = {
 "top": "MESA, AZ · COMMERCIAL PERMITS · FIRE",
 "hook": f"Fire sprinkler and alarm companies in Mesa:<br><em>{S['kept']} permits</em> say the fire plans are deferred.",
 "turn": f"<em>${tot:,.0f} million</em> of buildings.", "turnSub": "Approved by the city. Fire drawings not in yet.",
 "funnel": [["Commercial permits read", S["read"], False], ["No deferred fire work", S["dropped"]["no deferred fire"], True],
            ["Already finished", S["dropped"]["already finished (C of O)"] + S["dropped"]["duplicate"], True],
            ["Jobs left", S["kept"], False], ["Contractors", S["contractors"], False], ["With a phone", S["with_phone"], False]],
 "proofLine": "It's written right in the scope. <em>\"Deferred fire sprinklers.\"</em>",
 "record": {"source": "citydata.mesaaz.gov · Building Permits", "cols": ["Address", "Use", "Value", "Deferred"],
            "rows": [[r["address"][:20], r["use"], M(r["value"]), r["deferred"]] for r in rows[:7]], "hl": list(range(7))},
 "hero": {"lat": None, "lon": None, "title": nice(hc),
          "kv": [["JOBS ON THIS LIST", f"{hn} buildings"], ["COMBINED VALUE", M(hval)], ["SQUARE FEET", f"{hsf:,}"], ["FIRE SPRINKLERS", "Deferred on every one"]]},
 "list": {"title": "The Fire List · Mesa", "sub": f"Mon 7:00 AM · {S['kept']} jobs · {M(S['value'])}",
          "items": [[f"{r['address'][:24]} · {r['use']}", f"{M(r['value'])} · {nice(r['contractor'])[:20]} · phone on file"] for r in rows if r["phone"]][:6]},
 "closer": "Every one of these needs a fire system designed.<div style='margin-top:40px;color:#f5a524'>Somebody's going to draw it.</div>",
 "ctaWho": "Fire sprinkler and alarm companies in Mesa:", "keyword": "FIRE",
 "caps": [f"{S['kept']} PERMITS · FIRE DEFERRED", f"${tot:,.0f}M OF BUILDINGS", f"{S['read']} READ → {S['kept']} KEPT", '"DEFERRED FIRE SPRINKLERS"',
          f"{hn} BUILDINGS · ONE CONTRACTOR", "THE LIST, EVERY MORNING", "SOMEBODY'S DRAWING IT", 'COMMENT "FIRE"'],
 "points": [], "heroZoom": 5,
}
lines = [
 f"Fire sprinkler and alarm companies in Mesa: {S['kept']} building permits say the fire plans are deferred.",
 f"That's {round(tot)} million dollars of buildings the city approved, with the fire drawings still not turned in.",
 f"I built a machine that reads every commercial permit Mesa issues. {S['read']} since August. It throws out everything without deferred fire work, and anything already finished. {S['kept']} jobs left, from {S['contractors']} contractors.",
 "Here's the thing. It's written right in the scope. Deferred fire sprinklers.",
 f"Take {nice(hc)}. {hn} buildings on this list, about {round(hval/1e6)} million dollars, and the fire sprinklers are deferred on every one. Their phone number is on the permit.",
 "And it runs every morning, so you see the next one the day it's issued.",
 "Every one of these needs a fire system designed. Somebody's going to draw it.",
 "Fire sprinkler and alarm companies in Mesa, comment fire and I'll send you this week's list.",
]
json.dump(cfg, open("video/cfg.json", "w"), indent=1); json.dump(lines, open("video/lines.json", "w"), indent=1)
print(hc, hn, hval, [r["deferred"] for r in hj])
