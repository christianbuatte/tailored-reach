import csv, glob, json, re
K = list(csv.DictReader(open(sorted(glob.glob("out/mesa_warehouses_*.csv"))[-1])))
S = json.load(open(sorted(glob.glob("out/summary_*.json"))[-1]))
h = K[0]
co = lambda s: re.sub(r"\s+(Llc|Inc\.?|Lp|L\.L\.C\.)$", "", s.split(",")[0].strip(), flags=re.I).replace("Fcl ", "FCL ").replace("Lge ", "LGE ")
msq = round(S["sqft"] / 1e6, 1)
cfg = {
 "top": "MESA, AZ · WAREHOUSES · CITY PERMITS",
 "hook": f"Forklift and racking dealers in Mesa:<br><em>{S['kept']} warehouses</em> are being fitted out right now.",
 "turn": "<em>Almost 6 million square feet.</em>", "turnSub": "New tenants need racking, dock doors, forklifts.",
 "funnel": [["Commercial permits read", S["read"], False], ["Not a warehouse job", S["dropped"]["not a warehouse job"], True],
            ["Finished, small, duplicates", S["dropped"]["already finished"] + S["dropped"]["under 10,000 sq ft"] + S["dropped"]["duplicate"] + S["dropped"]["storage, signs, solar"], True],
            ["Warehouses under construction", S["kept"], False], ["Contractors to call", S["contractors"], False], ["With a phone", S["with_phone"], False]],
 "proofLine": "The permit says warehouse. <em>And how big.</em>",
 "record": {"source": "citydata.mesaaz.gov · Building Permits", "cols": ["Address", "Sq ft", "Contractor"],
            "rows": [[k["address"][:20], f"{int(k['sqft']):,}", co(k["contractor"])[:18]] for k in K[:7]], "hl": [0, 1, 2]},
 "hero": {"lat": None, "lon": None, "title": h["address"],
          "kv": [["SQUARE FEET", f"{int(h['sqft']):,}"], ["WORK", "Tenant build-out, under construction"], ["ISSUED", "Apr 2026"], ["CONTRACTOR", f"{co(h['contractor'])} · phone on file"]]},
 "list": {"title": "The Warehouse List · Mesa", "sub": f"Mon 7:00 AM · {S['kept']} jobs · {msq}M sq ft",
          "items": [[k["address"][:28], f"{int(k['sqft']):,} sq ft · {co(k['contractor'])[:20]}"] for k in K[:6]]},
 "closer": "A new tenant means new racking.<div style='margin-top:40px;color:#f5a524'>Somebody's going to sell it.</div>",
 "ctaWho": "Forklift and racking dealers in Mesa:", "keyword": "RACK",
 "caps": [f"{S['kept']} WAREHOUSES", "ALMOST 6M SQ FT", f"{S['read']:,} READ → {S['kept']} KEPT", "WAREHOUSE + SIZE",
          "959,266 SQ FT · ONE JOB", "THE LIST, EVERY MORNING", "SOMEBODY'S SELLING IT", 'COMMENT "RACK"'],
 "points": [],
}
lines = [
 f"Forklift and racking dealers in Mesa: {S['kept']} warehouses are being fitted out right now.",
 "That's almost six million square feet. And a new tenant usually means new racking, dock doors and forklifts.",
 f"I built a machine that reads every commercial permit Mesa issues. {S['read']:,} in the last year. It throws out everything that isn't a warehouse, the small jobs, and anything already finished. {S['kept']} warehouses left, from {S['contractors']} contractors.",
 "Here's the thing. The permit says warehouse, and it says how big.",
 f"Take {h['address']}. A build-out of nine hundred fifty-nine thousand square feet, still under construction. FCL Builders is the contractor, and their number is on the permit.",
 "And it runs every morning, so you see the next one the day it's issued.",
 "A new tenant means new racking. Somebody's going to sell it.",
 "Forklift and racking dealers in Mesa, comment rack and I'll send you this week's list.",
]
json.dump(cfg, open("video/cfg.json", "w"), indent=1); json.dump(lines, open("video/lines.json", "w"), indent=1)
print("\n".join(lines))
