"""Austin elevator machine.

New commercial and multifamily buildings of 4+ stories that the City of Austin
issued a building permit for, grouped into one project per site. Each one will
need elevators installed, inspected and serviced.

Buyers: elevator contractors and elevator service companies.
Usage: python3 machine.py [--days 120]
"""
import argparse, csv, datetime as dt, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lib"))
from soql import soql

SRC = "https://datahub.austintexas.gov/resource/3syk-w9eu.json"
CLEAN = re.compile(r"\s*\*+\s*MAIN\s*\*+\s*|\s*\(MAIN\)\s*|\*+", re.I)
SITE = re.compile(r"\s+(UNIT|BLDG|BLD|STE|SUITE|FLR)\b.*$", re.I)
SKIP = re.compile(r"DUMPSTER|TRANSFORMER|SHADE STRUCTURE|CANOPY|MONUMENT SIGN|FENCE|RETAINING WALL|PAVILION", re.I)
MIN_FLOORS = 4
PUBLIC = re.compile(r"PUBLIC PROJECT|PULBLIC PROJECT|CITY OF AUSTIN|\bISD\b|ELEMENTARY|MIDDLE SCHOOL|HIGH SCHOOL|\bABIA\b|CONCOURSE|CONVENTION CENTER", re.I)


def phone(p):
    d = re.sub(r"\D", "", p or "")
    return f"({d[:3]}) {d[3:6]}-{d[6:10]}" if len(d) == 10 else (p or "")


def kind(desc):
    d = desc.upper()
    for k, pat in [("Apartments", r"MULTI-?FAMILY|APARTMENT|AFFORDABLE HOUSING|RESIDENTIAL UNITS|DWELLING UNITS|SMART HOUSING"),
                   ("Hotel", r"HOTEL"), ("Senior living", r"SENIOR|ASSISTED LIVING|MEMORY CARE"),
                   ("Medical", r"MEDICAL|HOSPITAL|CLINIC|SURGERY"), ("Parking garage", r"PARKING GARAGE"),
                   ("Office", r"OFFICE"), ("Mixed use", r"MIXED[- ]USE"), ("Dorm", r"DORM|STUDENT HOUSING")]:
        if re.search(pat, d): return k
    return "Commercial"


def run(days, out_dir):
    since = (dt.date.today() - dt.timedelta(days=days)).isoformat()
    rows = soql(SRC, f"SELECT * WHERE issue_date >= '{since}' AND permittype = 'BP' AND permit_class_mapped = 'Commercial' AND work_class in ('New','Shell') LIMIT 50000")
    dropped = {f"under {MIN_FLOORS} stories": 0, "public project": 0, "accessory structure": 0}
    sites = {}
    for r in rows:
        d = r.get("description", "")
        if SKIP.search(d): dropped["accessory structure"] += 1; continue
        if PUBLIC.search(d): dropped["public project"] += 1; continue
        addr = SITE.sub("", (r.get("original_address1") or r.get("permit_location") or "").strip()).title()
        s = sites.setdefault(addr, {"address": addr, "kind": kind(d), "floors": 0, "sqft": 0, "units": 0, "value": 0, "permits": 0,
                                    "issued": "", "gcs": {}, "permit": r.get("permit_number"),
                                    "lat": r.get("latitude"), "lon": r.get("longitude"), "scope": d[:220]})
        s["floors"] = max(s["floors"], int(float(r.get("number_of_floors") or 0)))
        s["sqft"] += int(float(r.get("total_new_add_sqft") or 0)); s["units"] += int(float(r.get("housing_units") or 0))
        s["value"] = max(s["value"], float(r.get("total_job_valuation") or 0)); s["permits"] += 1
        s["issued"] = max(s["issued"], r["issue_date"][:10])
        if s["kind"] == "Commercial": s["kind"] = kind(d)
        gc = re.sub(r"\s+", " ", CLEAN.sub(" ", r.get("contractor_company_name") or "")).strip()
        if gc:
            g = s["gcs"].setdefault(gc, {"n": 0, "contact": "", "phone": ""}); g["n"] += 1
            g["contact"] = g["contact"] or (r.get("contractor_full_name") or "").title(); g["phone"] = g["phone"] or phone(r.get("contractor_phone"))
        s["lat"] = s["lat"] or r.get("latitude"); s["lon"] = s["lon"] or r.get("longitude")
    kept = []
    for s in sites.values():
        gcs = s.pop("gcs"); best = max(gcs.items(), key=lambda kv: kv[1]["n"]) if gcs else ("", {"contact": "", "phone": ""})
        s["gc_company"], s["gc_contact"], s["gc_phone"] = best[0], best[1]["contact"], best[1]["phone"]
        if s["floors"] < MIN_FLOORS: dropped[f"under {MIN_FLOORS} stories"] += 1; continue
        s["grade"] = "A" if s["floors"] >= 6 or s["sqft"] >= 150000 else "B" if s["sqft"] >= 40000 else "C"
        kept.append(s)
    kept.sort(key=lambda s: (-s["floors"], -s["sqft"]))
    out = Path(out_dir); out.mkdir(parents=True, exist_ok=True); stamp = dt.date.today().isoformat()
    with open(out / f"austin_elevators_{stamp}.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(kept[0].keys())); w.writeheader(); w.writerows(kept)
    summ = {"date": stamp, "since": since, "read": len(rows), "sites": len(sites), "dropped": dropped, "kept": len(kept),
            "floors": sum(s["floors"] for s in kept), "units": sum(s["units"] for s in kept), "sqft": sum(s["sqft"] for s in kept),
            "value": sum(s["value"] for s in kept), "with_phone": sum(1 for s in kept if s["gc_phone"]),
            "contractors": len({s["gc_company"] for s in kept if s["gc_company"]}),
            "kinds": {k: sum(1 for s in kept if s["kind"] == k) for k in sorted({s["kind"] for s in kept})}}
    json.dump(summ, open(out / f"summary_{stamp}.json", "w"), indent=2)
    return kept, summ


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--days", type=int, default=120); ap.add_argument("--out", default=str(Path(__file__).parent / "out"))
    a = ap.parse_args(); kept, summ = run(a.days, a.out)
    print(json.dumps(summ, indent=1))
    for s in kept[:25]:
        print(f'{s["grade"]} {s["floors"]:>2}fl {s["sqft"]:>8,}sf {s["units"]:>4}u ${s["value"]/1e6:>6.1f}M {s["kind"]:<14} {s["address"][:30]:<30} {s["gc_company"][:30]:<30} {s["gc_phone"]}')
