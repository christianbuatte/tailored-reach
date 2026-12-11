"""Austin office fit-out machine.

Office floors in the City of Austin being fitted out, from the city's Issued
Construction Permits file, with the general contractor's company, person and
phone straight from the record. Ranked by square feet (Austin records remodel
valuations as placeholders, so dollars are not used).

Buyers: office furniture dealers, cabling/AV, commercial movers, signage,
cleaning, interior subs.

Usage: python3 machine.py [--days 120] [--min-sqft 3000] [--out out/]
"""
import argparse, csv, datetime as dt, json, re, urllib.parse, urllib.request
from pathlib import Path

PERMITS = "https://datahub.austintexas.gov/resource/3syk-w9eu.json"

OFFICE = re.compile(r"\bOFFICE|FINISH[- ]?OUT|TENANT IMPROVEMENT|\bSHELL\b", re.I)
FITOUT = re.compile(r"INTERIOR|FINISH[- ]?OUT|TENANT IMPROVEMENT|PARTITION|BUILD[- ]?OUT|SUITE|FLOOR", re.I)
EXCLUDE = re.compile(r"RE-?ROOF|ROOF\b|DEMO(LITION)? ONLY|SIGN\b|SOLAR|ANTENNA|TELECOM|PARKING|GREASE TRAP|TRELLIS|SITE WORK|FENCE|CHANGE OF USE FROM OFFICE|RESTROOM ONLY|IT ROOM|STORAGE ROOM", re.I)
NON_OFFICE = re.compile(r"MANUFACTUR|WAREHOUSE|FACTORY|RESTAURANT|RETAIL|BAR\b|SALON|GYM|FITNESS|CLINIC|DENTAL|SCHOOL|CHURCH|DATA CENTER|LAB\b", re.I)
PUBLIC = re.compile(r"CITY OF AUSTIN|AUSTIN WATER|TRAVIS COUNTY|STATE OF TEXAS|\bAISD\b|UNIVERSITY OF TEXAS|\bUT AUSTIN\b|AIRPORT|AUS AIR|KAUS", re.I)
GC_CLEAN = re.compile(r"\s*\*+\s*MAIN\s*\*+\s*", re.I)


def soql(query):
    url = PERMITS + "?" + urllib.parse.urlencode({"$query": query})
    with urllib.request.urlopen(url, timeout=180) as r:
        return json.load(r)


def num(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return 0.0


def phone(p):
    d = re.sub(r"\D", "", p or "")
    return f"({d[:3]}) {d[3:6]}-{d[6:10]}" if len(d) == 10 else (p or "")


def floor_of(addr, desc):
    t = f"{addr} {desc}".upper()
    m = re.search(r"\b(\d{1,2})(?:ST|ND|RD|TH)\s*FL(?:OO)?R", t) or re.search(r"\bFLR\s*(\d{1,2})", t) or re.search(r"\bLEVEL\s*(\d{1,2})", t)
    if m:
        return m.group(1)
    u = re.search(r"UNIT\s*(\d)(\d{2})\b", t)          # unit 300 -> floor 3
    return u.group(1) if u else ""


def building_key(addr):
    return re.sub(r"\s+(UNIT|BLDG|STE|SUITE)\b.*$", "", (addr or "").upper()).strip()


def grade(j):
    pts = 4 if j["sqft"] >= 20000 else 3 if j["sqft"] >= 10000 else 2 if j["sqft"] >= 5000 else 1
    pts += 2 if j["status"] == "Active" else 0          # work under way, not finaled
    pts += 2 if j["days_since_issue"] <= 45 else 1      # fresher = vendors not picked yet
    pts += 1 if j["floor"] else 0
    pts += 1 if j["tower_jobs"] > 1 else 0
    pts += 1 if j["gc_phone"] else 0
    return pts, ("A" if pts >= 10 and j["sqft"] >= 10000 else "B" if pts >= 7 else "C")


def run(days, min_sqft, out_dir):
    since = (dt.date.today() - dt.timedelta(days=days)).isoformat()
    rows = soql(f"SELECT * WHERE issue_date >= '{since}' AND permittype = 'BP' AND permit_class_mapped = 'Commercial' "
                f"AND work_class in ('Remodel', 'Addition and Remodel') LIMIT 50000")
    dropped = {"not office": 0, "excluded scope": 0, "under size": 0, "finished": 0, "public": 0, "duplicate": 0}
    kept, seen = [], set()
    today = dt.date.today()
    for r in rows:
        desc, addr = r.get("description", ""), r.get("permit_location", "")
        if not OFFICE.search(desc) or (NON_OFFICE.search(desc) and not re.search(r"\bOFFICE", desc, re.I)):
            dropped["not office"] += 1; continue
        if EXCLUDE.search(desc) or not FITOUT.search(desc):
            dropped["excluded scope"] += 1; continue
        if PUBLIC.search(f"{desc} {r.get('contractor_company_name','')}"):
            dropped["public"] += 1; continue
        sqft = int(num(r.get("remodel_repair_sqft")))
        if sqft < min_sqft:
            dropped["under size"] += 1; continue
        status = r.get("status_current", "")
        if status in {"Final", "Expired", "Void", "Withdrawn"}:
            dropped["finished"] += 1; continue
        key = (r.get("permit_number"),)
        if key in seen:
            dropped["duplicate"] += 1; continue
        seen.add(key)
        issued = dt.date.fromisoformat(r["issue_date"][:10])
        link = r.get("link")
        kept.append({
            "address": addr, "floor": floor_of(addr, desc), "sqft": sqft, "building_floors": r.get("number_of_floors", ""),
            "zip": r.get("original_zip", ""), "council_district": r.get("council_district", ""),
            "issued": issued.isoformat(), "days_since_issue": (today - issued).days, "status": status,
            "move_in_est": (issued + dt.timedelta(days=90)).isoformat(),
            "gc_company": GC_CLEAN.sub("", r.get("contractor_company_name", "")).strip(),
            "gc_contact": (r.get("contractor_full_name") or "").title(), "gc_phone": phone(r.get("contractor_phone")),
            "applicant_org": GC_CLEAN.sub("", r.get("applicant_org", "")).strip(), "applicant": (r.get("applicant_full_name") or "").title(),
            "applicant_phone": phone(r.get("applicant_phone")),
            "permit": r.get("permit_number"), "link": link.get("url") if isinstance(link, dict) else (link or ""),
            "work": re.sub(r"^ePlan:\s*Commercial Expedited Review\s*-\s*", "", desc.strip(), flags=re.I),
            "lat": r.get("latitude"), "lon": r.get("longitude"),
        })
    towers = {}
    for j in kept:
        towers.setdefault(building_key(j["address"]), []).append(j)
    for j in kept:
        j["tower_jobs"] = len(towers[building_key(j["address"])])
        j["points"], j["grade"] = grade(j)
    kept.sort(key=lambda j: (-j["points"], -j["sqft"]))

    out = Path(out_dir); out.mkdir(parents=True, exist_ok=True)
    stamp = today.isoformat()
    fields = ["grade", "points", "address", "floor", "sqft", "building_floors", "status", "issued", "days_since_issue", "move_in_est",
              "gc_company", "gc_contact", "gc_phone", "applicant_org", "applicant", "applicant_phone", "tower_jobs", "zip",
              "permit", "link", "work", "lat", "lon"]
    with open(out / f"austin_office_fitout_{stamp}.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore"); w.writeheader(); w.writerows(kept)
    gcs = {}
    for j in kept:
        gcs[j["gc_company"]] = gcs.get(j["gc_company"], 0) + 1
    summary = {"date": stamp, "since": since, "read": len(rows), "dropped": dropped, "kept": len(kept),
               "total_sqft": sum(j["sqft"] for j in kept), "with_gc_phone": sum(1 for j in kept if j["gc_phone"]),
               "grades": {g: sum(1 for j in kept if j["grade"] == g) for g in "ABC"},
               "top_gcs": sorted(gcs.items(), key=lambda x: -x[1])[:8],
               "multi_floor_buildings": sorted({building_key(j["address"]) for j in kept if j["tower_jobs"] > 1})}
    (out / f"summary_{stamp}.json").write_text(json.dumps(summary, indent=2))
    return kept, summary


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--days", type=int, default=120)
    ap.add_argument("--min-sqft", type=int, default=3000)
    ap.add_argument("--out", default=str(Path(__file__).parent / "out"))
    a = ap.parse_args()
    kept, summary = run(a.days, a.min_sqft, a.out)
    print(json.dumps(summary, indent=2))
    for j in kept[:20]:
        print(f'{j["grade"]} {j["points"]:>2} {j["sqft"]:>7,} sf  fl{j["floor"] or "-":<3} {j["address"][:42]:<42} {j["gc_company"][:28]:<28} {j["gc_contact"][:18]:<18} {j["gc_phone"]}')
