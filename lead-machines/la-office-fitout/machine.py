"""LA office fit-out machine.

Finds office floors in the City of Los Angeles being fitted out (tenant
improvements) from LADBS submitted permits, guesses the tenant from the
LA business register, grades each job, and writes a dated lead list.

Buyers: office furniture dealers, cabling/AV, commercial movers, signage,
cleaning, interior subs.

Usage: python3 machine.py [--days 120] [--min-value 250000] [--out out/]
"""
import argparse, csv, datetime as dt, json, re, sys, urllib.parse, urllib.request
from pathlib import Path

PERMITS = "https://data.lacity.org/resource/gwh9-jnip.json"    # submitted 2020-present
BUSINESSES = "https://data.lacity.org/resource/6rrh-rzua.json"  # active businesses

FITOUT_WORDS = re.compile(r"TENANT IMPROVEMENT|\bT\.?\s?I\b|PARTITION|CEILING|FINISHES|MILLWORK|REMODEL|BUILD[- ]?OUT|INTERIOR (ALTERATION|IMPROVEMENT|RENOVATION)|FULL FLOOR|SPEC SUITE", re.I)
EXCLUDE_WORDS = re.compile(r"SUPPLEMENTAL|REVISION TO|DEMOLITION ONLY|EARLY START|EQUIPMENT ON|HANGERS|PIPING|SOLAR|ANTENNA|CELL SITE|WIRELESS|ROOF ONLY|PARKING GARAGE|EV CHARGING", re.I)
OFFICE_USES = ("Office", "Medical Office", "Office business or professional")
NATIONAL_TENANTS = re.compile(r"DAVITA|KAISER|CEDARS|UCLA|USC|YMCA|COUNTY OF|CITY OF|STATE OF|UNITED STATES|STARBUCKS|WEWORK|REGUS", re.I)
ISSUED = {"Issued", "Permit Finaled", "CofO Issued", "CofO in Progress"}


def soql(base, query):
    url = base + "?" + urllib.parse.urlencode({"$query": query})
    with urllib.request.urlopen(url, timeout=180) as r:
        return json.load(r)


def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return 0.0


def street_key(addr):
    """'2029 S CENTURY PARK EAST 33 Flr' -> ('2029', 'CENTURY PARK')."""
    a = re.sub(r"[^A-Z0-9 ]", " ", (addr or "").upper())
    a = re.sub(r"\b(PARKS)\b", "PARK", a)
    toks = a.split()
    if not toks or not toks[0].isdigit():
        return None, None
    rest = [t for t in toks[1:] if t not in {"N", "S", "E", "W", "NORTH", "SOUTH", "EAST", "WEST"}]
    return toks[0], " ".join(rest[:2])


def floor_suite(addr, desc):
    text = f"{addr} {desc}".upper()
    floor = re.search(r"(\d{1,2})(?:ST|ND|RD|TH)?\s*(?:FLR|FLOOR|FL)\b", text) or re.search(r"\bFLOOR\s*(\d{1,2})\b", text)
    suite = re.search(r"\b(?:SUITE|STE|UNIT|#)\s*([0-9]{2,5}[A-Z]?)", text)
    sf = re.search(r"([\d,]{4,7})\s*(?:S\.?F|SQ\.?\s?FT)", text)
    return (floor.group(1) if floor else ""), (suite.group(1) if suite else ""), (int(sf.group(1).replace(",", "")) if sf else 0)


def pull_permits(days, min_value):
    since = (dt.date.today() - dt.timedelta(days=days)).isoformat()
    uses = ", ".join(f"'{u}'" for u in OFFICE_USES)
    q = (f"SELECT * WHERE submitted_date >= '{since}' AND permit_sub_type = 'Commercial' "
         f"AND permit_type in ('Bldg-Alter/Repair', 'Bldg-Addition') AND use_desc in ({uses}) "
         f"LIMIT 50000")
    return soql(PERMITS, q), since


def tenants_at(number, street, suite, floor):
    if not number or not street:
        return []
    like = f"{number} %{street.split()[0]}%"
    rows = soql(BUSINESSES, f"SELECT business_name, dba_name, street_address, primary_naics_description, location_start_date "
                            f"WHERE street_address like '{like}' ORDER BY location_start_date DESC LIMIT 200")
    hits = []
    for r in rows:
        sa = (r.get("street_address") or "").upper()
        if suite and re.search(rf"#\s*{re.escape(suite)}\b|SUITE\s*{re.escape(suite)}\b", sa):
            hits.append((r, "suite match"))
        elif floor and not suite and re.search(rf"#\s*{re.escape(floor)}\d{{2}}\b", sa):
            hits.append((r, "same floor"))
    return hits


def grade(job):
    pts = 0
    v = job["valuation"]
    pts += 4 if v >= 1_000_000 else 3 if v >= 500_000 else 2
    pts += 3 if job["stage"] == "plan check" else 1        # earlier = better for vendors
    pts += 2 if job["sqft"] >= 10_000 else 1 if job["sqft"] >= 5_000 else 0
    pts += 1 if job["floor"] else 0
    pts += 1 if job["tenant"] else 0
    pts += 1 if job["tower_jobs"] > 1 else 0               # several floors in one building
    return pts, ("A" if pts >= 9 else "B" if pts >= 6 else "C")


def run(days, min_value, out_dir, match_tenants=True):
    rows, since = pull_permits(days, min_value)
    log = {"read": len(rows), "since": since}
    kept, dropped = [], {"under value": 0, "not fit-out": 0, "excluded scope": 0, "finished": 0, "national/public": 0}
    for r in rows:
        desc = r.get("work_desc", "")
        v = num(r.get("valuation"))
        if v < min_value:
            dropped["under value"] += 1; continue
        if EXCLUDE_WORDS.search(desc):
            dropped["excluded scope"] += 1; continue
        if not FITOUT_WORDS.search(desc):
            dropped["not fit-out"] += 1; continue
        if r.get("status_desc") in {"Permit Finaled", "CofO Issued"}:
            dropped["finished"] += 1; continue
        if NATIONAL_TENANTS.search(desc):
            dropped["national/public"] += 1; continue
        floor, suite, sqft = floor_suite(r.get("primary_address"), desc)
        sqft = sqft or int(num(r.get("square_footage")))
        issued = r.get("status_desc") in ISSUED
        submitted = r.get("submitted_date", "")[:10]
        base_date = dt.date.fromisoformat((r.get("issue_date") or r.get("submitted_date"))[:10])
        move_in = base_date + dt.timedelta(days=(90 if issued else 150))  # TI build ~3 months after issue
        kept.append({
            "permit": r.get("permit_nbr"), "address": r.get("primary_address"), "floor": floor, "suite": suite,
            "neighborhood": r.get("cnc") or r.get("cpa"), "use": r.get("use_desc"), "valuation": v, "sqft": sqft,
            "status": r.get("status_desc"), "stage": "issued" if issued else "plan check",
            "submitted": submitted, "move_in_est": move_in.isoformat(), "work": desc.strip(),
            "lat": r.get("lat"), "lon": r.get("lon"), "tenant": "", "tenant_confidence": "", "tenant_industry": "",
        })
    # several jobs in one tower is a stronger signal
    towers = {}
    for j in kept:
        towers.setdefault(street_key(j["address"]), []).append(j)
    for j in kept:
        j["tower_jobs"] = len(towers[street_key(j["address"])])
    if match_tenants:
        for j in kept:
            n, s = street_key(j["address"])
            try:
                hits = tenants_at(n, s, j["suite"], j["floor"])
            except Exception as e:  # keep the run alive if the register hiccups
                hits = []
            if hits:
                r, how = hits[0]
                j["tenant"] = r.get("dba_name") or r.get("business_name")
                j["tenant_confidence"] = how
                j["tenant_industry"] = r.get("primary_naics_description", "")
    for j in kept:
        j["points"], j["grade"] = grade(j)
    kept.sort(key=lambda j: (-j["points"], -j["valuation"]))

    out = Path(out_dir); out.mkdir(parents=True, exist_ok=True)
    stamp = dt.date.today().isoformat()
    fields = ["grade", "points", "address", "floor", "suite", "neighborhood", "use", "valuation", "sqft", "stage", "status",
              "submitted", "move_in_est", "tenant", "tenant_confidence", "tenant_industry", "tower_jobs", "permit", "work", "lat", "lon"]
    with open(out / f"la_office_fitout_{stamp}.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore"); w.writeheader(); w.writerows(kept)
    total = sum(j["valuation"] for j in kept)
    grades = {g: sum(1 for j in kept if j["grade"] == g) for g in "ABC"}
    summary = {"date": stamp, **log, "dropped": dropped, "kept": len(kept), "kept_value": total,
               "plan_check": sum(1 for j in kept if j["stage"] == "plan check"), "grades": grades,
               "tenants_matched": sum(1 for j in kept if j["tenant"]),
               "multi_floor_towers": sorted({j["address"].split(" Flr")[0] for j in kept if j["tower_jobs"] > 1})}
    (out / f"summary_{stamp}.json").write_text(json.dumps(summary, indent=2))
    return kept, summary


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=120)
    ap.add_argument("--min-value", type=float, default=250_000)
    ap.add_argument("--out", default=str(Path(__file__).parent / "out"))
    ap.add_argument("--no-tenants", action="store_true")
    a = ap.parse_args()
    kept, summary = run(a.days, a.min_value, a.out, not a.no_tenants)
    print(json.dumps(summary, indent=2))
    for j in kept[:15]:
        print(f'{j["grade"]} {j["points"]:>2}  ${j["valuation"]:>12,.0f}  {j["stage"]:<10}  {j["address"]:<45}  {j["tenant"][:35]}')
