import csv, glob, json, re
homes = list(csv.DictReader(open(sorted(glob.glob("out/austin_new_homes_*.csv"))[-1])))
bl = list(csv.DictReader(open(sorted(glob.glob("out/austin_builders_*.csv"))[-1])))
S = json.load(open(sorted(glob.glob("out/summary_*.json"))[-1]))
top = bl[0]; mine = [h for h in homes if h["builder"] == top["builder"] and h["lat"]]
lat = lon = None  # builder sites lack coordinates; card shows without a pin
def scope(s):
    m = re.search(r"(\d)\s*(?:-|\s)?(?:BED|BR|BEDROOM)", s, re.I); b = re.search(r"(\d(?:\.5)?)\s*(?:-|\s)?(?:BATH|BA\b)", s, re.I)
    return f"{m.group(1)} bed / {b.group(1)} bath" if m and b else "new house"
recs = [h for h in homes if scope(h["scope"]) != "new house"][:7]
first = lambda s: s.split(",")[0].replace(" Residential SFR", "").replace(" LLC", "")
cfg = {
 "top": "AUSTIN · NEW HOMES · CITY PERMITS",
 "hook": f"Cabinet shops in Austin:<br><em>{S['homes']} new homes</em> just got permits.",
 "turn": f"That's {S['homes']} kitchens and <em>{S['baths']:,} bathrooms.</em>", "turnSub": "Every builder's name and number is in the permit.",
 "funnel": [["Home permits read", S["read"], False], ["Pools, sheds, garages", S["dropped"]["pools, sheds, garages"], True],
            ["No builder listed", S["dropped"]["no builder"] + S["dropped"]["not a house"], True],
            ["New homes", S["homes"], False], ["Bathrooms", S["baths"], False], ["Builders to call", S["builders"], False]],
 "proofLine": "The scope is in the permit. <em>Beds, baths, builder.</em>",
 "record": {"source": "datahub.austintexas.gov · Issued Construction Permits", "cols": ["Address", "Scope", "Builder"],
            "rows": [[h["address"][:20].title(), scope(h["scope"]), first(h["builder"])[:18]] for h in recs], "hl": list(range(len(recs)))},
 "hero": {"lat": lat, "lon": lon, "title": first(top["builder"]),
          "kv": [["NEW HOMES PERMITTED", f"{top['homes']} since August"], ["SQUARE FEET", f"{int(top['sqft']):,}"], ["CONTACT ON THE PERMIT", f"{top['contact'].split()[0]} · phone on file"], ["LATEST PERMIT", __import__("datetime").date.fromisoformat(top["latest"]).strftime("%b %-d, %Y")]]},
 "list": {"title": "The Kitchen List · Austin", "sub": f"Mon 7:00 AM · {S['homes']} homes · {S['builders']} builders",
          "items": [[first(g["builder"])[:28], f"{g['homes']} homes · {int(float(g['baths']))} baths · phone on file"] for g in bl[:6]]},
 "closer": "Every one of those kitchens gets cabinets.<div style='margin-top:40px;color:#f5a524'>Somebody's going to build them.</div>",
 "ctaWho": "Cabinet and countertop shops in Austin:", "keyword": "KITCHEN",
 "caps": [f"{S['homes']} NEW HOMES", f"{S['baths']:,} BATHROOMS", f"{S['builders']} BUILDERS TO CALL", "BEDS, BATHS, BUILDER",
          f"{top['homes']} HOMES · ONE BUILDER", "THE LIST, EVERY MORNING", "SOMEBODY'S BUILDING THEM", 'COMMENT "KITCHEN"'],
 "points": [[h["lat"], h["lon"], h["sqft"] or 1] for h in homes if h["lat"]], "heroZoom": 4,
}
lines = [
 f"Cabinet shops in Austin: {S['homes']} new homes just got building permits.",
 f"That's {S['homes']} kitchens and {S['baths']:,} bathrooms. And the builder's name and number is sitting in the permit.",
 f"I built a machine that reads every home permit Austin issues. {S['read']:,} since August. It throws out the pools, the sheds and the garages. {S['homes']} new homes left, from {S['builders']} builders.",
 "Here's the thing. The permit even says how many baths.",
 f"Take {first(top['builder'])}. {top['homes']} new homes permitted since August. Over two hundred thousand square feet. The contact's name and phone are right there on the permit.",
 "And it runs every morning, so you hear about the next house the day the city signs off.",
 "Every one of those kitchens gets cabinets. Somebody's going to build them.",
 "Cabinet and countertop shops in Austin, comment kitchen and I'll send you this week's list.",
]
json.dump(cfg, open("video/cfg.json", "w"), indent=1); json.dump(lines, open("video/lines.json", "w"), indent=1)
print(top["builder"], lat, lon, len(cfg["points"]))
