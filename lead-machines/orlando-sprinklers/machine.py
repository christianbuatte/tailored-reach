"""Orlando sprinkler machine.

New buildings filed with the City of Orlando (most still in plan review) that
have no fire sprinkler permit filed yet: the sprinkler sub is not picked.
Grouped by project, with the general contractor from the record.

Buyers: fire sprinkler contractors, fire alarm contractors, fire protection suppliers.
Usage: python3 machine.py [--days 180] [--min-cost 1000000]
"""
import argparse, csv, datetime as dt, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lib"))
from soql import soql

SRC = "https://data.cityoforlando.net/resource/ryhf-m453.json"
SKIP = re.compile(r"RESIDENCE|\bINV\b|\bHOMES?\b|\bSFR\b|SINGLE FAMILY|TOWNHOME|POOL|SIGN\b|FENCE|CARPORT|SHED|CANOPY|DUMPSTER|WALL\b|TEMP|TRAILER|ANTENNA|TOWER\b.*CELL|PARKING (LOT|DECK)? ?ONLY", re.I)


NOT_GC = re.compile(r"ENGINEER|PROFESSIONAL SOLUTIONS|INSPECT|\bECS\b|TESTING|CONSULT|PRIVATE PROVIDER|CODE (SERVICES|COMPLIANCE)", re.I)


def phone(p):
    d = re.sub(r"\D", "", p or "")
    return f"({d[:3]}) {d[3:6]}-{d[6:10]}" if len(d) == 10 else (p or "")


def gc_split(c):
    m = re.match(r"\s*(.*?)\s*\((.*)\)\s*$", c or "")
    if m: return m.group(2).strip(), m.group(1).title()
    m = re.match(r"\s*(.*?)\s*\(GEN\)\s*(.*)$", c or "", re.I)
    return ((m.group(2).strip(), m.group(1).title()) if m else ((c or "").strip(), ""))


def clean_name(n):
    return re.sub(r"^(PP|SPC)\s*[-:]\s*", "", (n or "").strip(), flags=re.I).title()


def run(days, min_cost, out_dir):
    since = (dt.date.today() - dt.timedelta(days=days)).isoformat()
    rows = soql(SRC, f"SELECT * WHERE application_type = 'Building Permit' AND worktype = 'New' AND processed_date >= '{since}' LIMIT 50000")
    fire = soql(SRC, f"SELECT parcel_number, permit_address WHERE application_type = 'Fire Permit' AND worktype in ('FireSupp','Fire Sprinkler','Sprinkler') AND processed_date >= '{(dt.date.today()-dt.timedelta(days=days+365)).isoformat()}' LIMIT 50000")
    fire_parcels = {p.strip() for f in fire for p in (f.get("parcel_number") or "").split("*") if p.strip()}
    fire_addr = {(f.get("permit_address") or "").upper().strip() for f in fire}
    dropped = {"public project": 0, "house/small structure": 0, "under $ size": 0, "closed": 0, "sprinkler permit already filed": 0}
    projects = {}
    for r in rows:
        name = r.get("project_name", "")
        if SKIP.search(name) or SKIP.search(r.get("permit_address", "")):
            dropped["house/small structure"] += 1; continue
        if r.get("application_status") not in ("Open", "Hold"):
            dropped["closed"] += 1; continue
        parcels = {p.strip() for p in (r.get("parcel_number") or "").split("*") if p.strip()}
        addr = (r.get("permit_address") or "").upper().strip()
        if parcels & fire_parcels or addr in fire_addr:
            dropped["sprinkler permit already filed"] += 1; continue
        key = (clean_name(name) or addr, addr)
        p = projects.setdefault(key, {"project": key[0], "address": addr.title(), "cost": 0.0, "sqft": 0, "permits": 0,
                                       "filed": r.get("processed_date", "")[:10], "issued": "", "gc_company": "", "gc_contact": "", "gc_phone": "",
                                       "owner": (r.get("property_owner_name") or r.get("parcel_owner_name") or "").title(), "permit": r.get("permit_number"),
                                       "lat": "", "lon": ""})
        p["cost"] += float(r.get("estimated_cost") or 0); p["sqft"] = max(p["sqft"], int(float(r.get("square_footage") or 0))); p["permits"] += 1
        p["filed"] = min(p["filed"], r.get("processed_date", "")[:10])
        if r.get("issue_permit_date"): p["issued"] = r["issue_permit_date"][:10]
        if r.get("contractor") and not p["gc_company"] and not NOT_GC.search(f'{r.get("contractor") or ""} {r.get("contractor_name") or ""}'):
            p["gc_company"], p["gc_contact"] = gc_split(r.get("contractor_name") or r["contractor"]) if r.get("contractor_name") else gc_split(r["contractor"])
            p["gc_phone"] = phone(r.get("contractor_phone_number"))
        gc = r.get("geocoded_column") or {}
        if not p["lat"] and isinstance(gc, dict) and gc.get("coordinates"):
            p["lon"], p["lat"] = gc["coordinates"]
    kept = []
    for p in projects.values():
        if re.search(r"CITY OF ORLANDO|SCHOOL BOARD|COUNTY|STATE OF", p["owner"], re.I) or re.search(r"PLAYGROUND|PARK RENOV|MEMORIAL", p["project"], re.I):
            dropped.setdefault("public project", 0); dropped["public project"] += p["permits"]; continue
        if re.match(r"^\d+\s", p["project"]) and p["sqft"] < 10000:
            dropped["house/small structure"] += p["permits"]; continue
        if p["sqft"] < 5000:
            dropped["house/small structure"] += p["permits"]; continue
        if p["cost"] < min_cost:
            dropped["under $ size"] += p["permits"]; continue
        p["stage"] = "Permit issued" if p["issued"] else "In plan review"
        p["grade"] = "A" if (not p["issued"] and p["cost"] >= 5e6) else "B" if p["cost"] >= 3e6 or not p["issued"] else "C"
        kept.append(p)
    kept.sort(key=lambda p: ("ABC".index(p["grade"]), -p["cost"]))
    out = Path(out_dir); out.mkdir(parents=True, exist_ok=True); stamp = dt.date.today().isoformat()
    fields = ["grade", "project", "address", "stage", "cost", "sqft", "permits", "filed", "issued", "gc_company", "gc_contact", "gc_phone", "owner", "permit", "lat", "lon"]
    with open(out / f"orlando_sprinklers_{stamp}.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore"); w.writeheader(); w.writerows(kept)
    summary = {"date": stamp, "since": since, "read": len(rows), "fire_permits_checked": len(fire), "dropped": dropped, "kept": len(kept),
               "total_cost": round(sum(p["cost"] for p in kept)), "total_sqft": sum(p["sqft"] for p in kept),
               "in_review": sum(1 for p in kept if not p["issued"]), "with_gc": sum(1 for p in kept if p["gc_company"]),
               "with_gc_phone": sum(1 for p in kept if p["gc_phone"]), "grades": {g: sum(1 for p in kept if p["grade"] == g) for g in "ABC"}}
    (out / f"summary_{stamp}.json").write_text(json.dumps(summary, indent=2))
    return kept, summary


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--days", type=int, default=180); ap.add_argument("--min-cost", type=float, default=1e6)
    ap.add_argument("--out", default=str(Path(__file__).parent / "out")); a = ap.parse_args()
    kept, s = run(a.days, a.min_cost, a.out); print(json.dumps(s, indent=2))
    for p in kept[:25]:
        print(f'{p["grade"]} ${p["cost"]/1e6:6.1f}M {p["sqft"]:>8,}sf {p["stage"]:<14} {p["project"][:40]:<40} {(p["gc_company"] or "-")[:26]:<26} {p["gc_phone"]:<15} {p["owner"][:30]}')
