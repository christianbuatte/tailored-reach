"""Austin new-homes machine (cabinets and countertops).

New houses, duplexes and ADUs the City of Austin issued building permits for,
grouped by builder, with the builder's phone from the permit and kitchens and
bathrooms parsed from the scope.

Buyers: cabinet and countertop shops, appliance dealers, flooring, window coverings.
Usage: python3 machine.py [--days 120]
"""
import argparse, csv, datetime as dt, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lib"))
from soql import soql

SRC = "https://datahub.austintexas.gov/resource/3syk-w9eu.json"
HOME = re.compile(r"SINGLE[- ]FAMILY|\bSFR?\b|\bSF RES|DWELLING|DUPLEX|TOWNHOME|\bADU\b|ACCESSORY DWELLING|RESIDENCE|NEW CONSTRUCTION OF.*\d ?(BED|BR)|\bHOME\b", re.I)
NOT_HOME = re.compile(r"\bPOOL\b|\bSPA\b|SHED|CARPORT|PERGOLA|PATIO COVER|DECK\b|FENCE|RETAINING|DETACHED GARAGE|GARAGE ONLY|CABANA|SOLAR|DEMOLI", re.I)
CLEAN = re.compile(r"\s*\*+\s*MAIN\s*\*+\s*|\s*\(MAIN\)\s*|\*+", re.I)


def phone(p):
    d = re.sub(r"\D", "", p or "")
    return f"({d[:3]}) {d[3:6]}-{d[6:10]}" if len(d) == 10 else (p or "")


def baths(desc):
    m = re.search(r"(\d(?:\.5)?)\s*(?:-|\s)?(?:BATH|BA\b)", desc, re.I)
    return float(m.group(1)) if m else 0


def run(days, out_dir):
    since = (dt.date.today() - dt.timedelta(days=days)).isoformat()
    rows = soql(SRC, f"SELECT * WHERE issue_date >= '{since}' AND permittype = 'BP' AND permit_class_mapped = 'Residential' AND work_class = 'New' LIMIT 50000")
    dropped = {"pools, sheds, garages": 0, "not a house": 0, "no builder": 0}
    homes = []
    for r in rows:
        d = r.get("description", "")
        if NOT_HOME.search(d) and not HOME.search(d.split(".")[0]):
            dropped["pools, sheds, garages"] += 1; continue
        if not HOME.search(d) and int(float(r.get("housing_units") or 0)) < 1:
            dropped["not a house"] += 1; continue
        b = CLEAN.sub(" ", r.get("contractor_company_name") or "").strip()
        if not b:
            dropped["no builder"] += 1; continue
        units = max(1, int(float(r.get("housing_units") or 1)))
        homes.append({"builder": b, "contact": (r.get("contractor_full_name") or "").title(), "phone": phone(r.get("contractor_phone")),
                      "address": r.get("permit_location", ""), "issued": r["issue_date"][:10], "units": units,
                      "sqft": int(float(r.get("total_new_add_sqft") or 0)), "baths": baths(d) * units, "permit": r.get("permit_number"),
                      "lat": r.get("latitude"), "lon": r.get("longitude"), "scope": d[:200]})
    builders = {}
    for h in homes:
        g = builders.setdefault(h["builder"], {"builder": h["builder"], "contact": h["contact"], "phone": h["phone"], "homes": 0, "sqft": 0, "baths": 0, "latest": "", "sample": h["address"]})
        g["homes"] += h["units"]; g["sqft"] += h["sqft"]; g["baths"] += h["baths"]; g["latest"] = max(g["latest"], h["issued"])
        g["phone"] = g["phone"] or h["phone"]
    bl = sorted(builders.values(), key=lambda g: -g["homes"])
    out = Path(out_dir); out.mkdir(parents=True, exist_ok=True); stamp = dt.date.today().isoformat()
    with open(out / f"austin_new_homes_{stamp}.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(homes[0].keys())); w.writeheader(); w.writerows(homes)
    with open(out / f"austin_builders_{stamp}.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(bl[0].keys())); w.writeheader(); w.writerows(bl)
    S = {"date": stamp, "since": since, "read": len(rows), "dropped": dropped, "homes": sum(h["units"] for h in homes), "permits": len(homes),
         "builders": len(bl), "builders_with_phone": sum(1 for g in bl if g["phone"]), "baths": int(sum(h["baths"] for h in homes)),
         "sqft": sum(h["sqft"] for h in homes), "top": bl[:8]}
    (out / f"summary_{stamp}.json").write_text(json.dumps(S, indent=2)); return homes, bl, S


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--days", type=int, default=120); ap.add_argument("--out", default=str(Path(__file__).parent / "out"))
    a = ap.parse_args(); homes, bl, S = run(a.days, a.out)
    print(json.dumps({k: v for k, v in S.items() if k != "top"}, indent=2))
    for g in bl[:12]: print(f'{g["homes"]:>4} homes {g["sqft"]:>9,} sf {g["builder"][:40]:<40} {g["contact"][:20]:<20} {g["phone"]}')
