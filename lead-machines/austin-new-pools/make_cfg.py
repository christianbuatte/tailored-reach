import csv, glob, json, re, statistics
P = list(csv.DictReader(open(sorted(glob.glob("out/austin_new_pools_*.csv"))[-1])))
S = json.load(open(sorted(glob.glob("out/summary_*.json"))[-1]))
street = lambda a: re.sub(r"^\d+[A-Z]?\s+", "", re.sub(r"\s+(Bldg|Unit)\b.*$", "", a, flags=re.I))
z, zn = S["top_zips"][0]
zp = [p for p in P if p["zip"] == z and p["lat"]]
lat = statistics.median(float(p["lat"]) for p in zp); lon = statistics.median(float(p["lon"]) for p in zp)
recent = P[:7]
cfg = {
 "top": "AUSTIN · NEW POOLS · CITY PERMITS",
 "hook": f"Pool service companies in Austin:<br><em>{S['pools']} new backyard pools</em> just got permits.",
 "turn": f"<em>{S['last_30_days']} in the last 30 days.</em>", "turnSub": "Every one needs a pool guy.",
 "funnel": [["Pool permits read", S["read"], False], ["Repairs and remodels", S["dropped"]["repair or remodel"], True],
            ["Duplicates", S["dropped"]["duplicate address"], True], ["New pools", S["pools"], False],
            ["With a spa", S["with_spa"], False], ["ZIP codes", S["zips"], False]],
 "proofLine": "The permit says new pool. <em>And the street.</em>",
 "record": {"source": "datahub.austintexas.gov · Issued Construction Permits", "cols": ["Street", "ZIP", "Issued"],
            "rows": [[street(p["address"])[:22], p["zip"], p["issued"][5:]] for p in recent], "hl": [0, 1, 2]},
 "hero": {"lat": lat, "lon": lon, "title": f"ZIP {z}",
          "kv": [["NEW POOLS SINCE AUGUST", zn], ["WITH A SPA", sum(1 for p in P if p["zip"] == z and p["spa"] == "True")],
                 ["NEIGHBORHOOD", "South Austin"], ["ROUTE", "One truck, one ZIP"]]},
 "list": {"title": "The Pool List · Austin", "sub": f"Mon 7:00 AM · {S['pools']} pools · {S['zips']} ZIPs",
          "items": [[f"ZIP {zz}", f"{n} new pools"] for zz, n in S["top_zips"][:6]]},
 "closer": "Every pool needs a weekly service.<div style='margin-top:40px;color:#f5a524'>Somebody's going to get the route.</div>",
 "ctaWho": "Pool service companies in Austin:", "keyword": "POOL",
 "caps": [f"{S['pools']} NEW POOLS", f"{S['last_30_days']} IN 30 DAYS", f"{S['read']} READ → {S['pools']} KEPT", "NEW POOL + STREET",
          f"{zn} POOLS · ONE ZIP", "THE LIST, EVERY MORNING", "SOMEBODY GETS THE ROUTE", 'COMMENT "POOL"'],
 "points": [[float(p["lat"]), float(p["lon"]), 1] for p in P if p["lat"]], "heroZoom": 5,
}
lines = [
 f"Pool service companies in Austin: {S['pools']} new backyard pools just got building permits.",
 f"{S['last_30_days']} of them in the last thirty days. And every one of them is going to need a pool guy.",
 f"I built a machine that reads every pool permit Austin issues. {S['read']} since August. It throws out the repairs, the remodels and the duplicates. {S['pools']} brand new pools left, across {S['zips']} ZIP codes.",
 "Here's the thing. The permit says new pool, and it gives you the street.",
 f"Take ZIP code {' '.join(z)}. {zn} new pools since August, in one part of South Austin. That's a whole service route, before anyone else knocks.",
 "And it runs every morning, so you see the next pool the day the city signs off.",
 "Every pool needs a weekly service. Somebody's going to get the route.",
 "Pool service companies in Austin, comment pool and I'll send you this week's list.",
]
json.dump(cfg, open("video/cfg.json", "w"), indent=1); json.dump(lines, open("video/lines.json", "w"), indent=1)
print(z, zn, lat, lon, len(cfg["points"])); print("\n".join(lines))
