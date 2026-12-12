import csv, glob, json, re, statistics
A = list(csv.DictReader(open(sorted(glob.glob("out/la_adus_*.csv"))[-1])))
S = json.load(open(sorted(glob.glob("out/summary_*.json"))[-1]))
HOOD = {"91335": "Reseda", "91331": "Pacoima", "91344": "Granada Hills", "91306": "Winnetka", "91342": "Sylmar",
        "91406": "Van Nuys", "91343": "North Hills", "90034": "Palms"}
street = lambda a: re.sub(r"^[\d\-/ ½]+\s*[NSEW]?\s+", "", a)
z, zn = S["top_zips"][0]
zp = [a for a in A if a["zip"] == z and a["lat"]]
lat = statistics.median(float(a["lat"]) for a in zp); lon = statistics.median(float(a["lon"]) for a in zp)
zpc = sum(1 for a in A if a["zip"] == z and a["stage"] == "In plan check")
drop = sum(S["dropped"].values())
cfg = {
 "top": "LOS ANGELES · ADUS · BUILDING AND SAFETY",
 "hook": f"Cabinet shops in LA:<br><em>{S['units']:,} backyard homes</em> just filed with the city.",
 "turn": f"<em>{S['in_plan_check']} still in plan check.</em>", "turnSub": "Every one needs a kitchen.",
 "funnel": [["ADU filings read", S["read"], False], ["Rebuilds, finished, duplicates", drop, True],
            ["Properties", S["kept"], False], ["ADUs", S["units"], False], ["Still in plan check", S["in_plan_check"], False], ["ZIP codes", S["zips"], False]],
 "proofLine": "The filing says ADU. <em>And where it's going.</em>",
 "record": {"source": "data.lacity.org · Building Permits Submitted", "cols": ["Street", "ZIP", "Status"],
            "rows": [[street(a["address"])[:20], a["zip"], a["status"][:18]] for a in A[:7]], "hl": [0, 1, 2]},
 "hero": {"lat": lat, "lon": lon, "title": f"{HOOD.get(z, 'ZIP')} · {z}",
          "kv": [["ADU FILINGS SINCE AUGUST", zn], ["STILL IN PLAN CHECK", zpc], ["GARAGE CONVERSIONS", sum(1 for a in A if a['zip'] == z and a['kind'] == 'Garage conversion')], ["KITCHENS TO SELL", zn]]},
 "list": {"title": "The ADU List · Los Angeles", "sub": f"Mon 7:00 AM · {S['units']:,} ADUs · {S['zips']} ZIPs",
          "items": [[f"{HOOD.get(zz, 'ZIP')} · {zz}", f"{n} ADU filings"] for zz, n in S["top_zips"][:6]]},
 "closer": "Every ADU has a kitchen.<div style='margin-top:40px;color:#f5a524'>Somebody's going to build it.</div>",
 "ctaWho": "Cabinet and countertop shops in LA:", "keyword": "ADU",
 "caps": [f"{S['units']:,} BACKYARD HOMES", f"{S['in_plan_check']} IN PLAN CHECK", f"{S['read']:,} READ → {S['kept']:,} KEPT", "ADU + ADDRESS",
          f"{zn} ADUS · ONE ZIP", "THE LIST, EVERY MORNING", "SOMEBODY'S BUILDING IT", 'COMMENT "ADU"'],
 "points": [[float(a["lat"]), float(a["lon"]), 1] for a in A if a["lat"]], "heroZoom": 5,
}
lines = [
 f"Cabinet shops in LA: {S['units']:,} backyard homes just filed with the city.",
 f"{S['in_plan_check']} of them are still in plan check. And every one of them needs a kitchen.",
 f"I built a machine that reads every A-D-U filing Los Angeles takes in. {S['read']:,} since August. It throws out the finished jobs, the duplicates and the rebuilds. {S['kept']:,} properties left, across {S['zips']} ZIP codes.",
 "Here's the thing. The filing says A-D-U, and it tells you exactly where.",
 f"Take {HOOD.get(z)}. {zn} A-D-U filings since August, in one ZIP code. {zpc} of them still waiting on the city.",
 "And it runs every morning, so you see the next one the day it's filed.",
 "Every A-D-U has a kitchen. Somebody's going to build it.",
 "Cabinet and countertop shops in LA, comment A-D-U and I'll send you this week's list.",
]
json.dump(cfg, open("video/cfg.json", "w"), indent=1); json.dump(lines, open("video/lines.json", "w"), indent=1)
print(z, zn, zpc, len(cfg["points"])); print("\n".join(lines))
