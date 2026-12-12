"""Mesa deferred-fire machine.

Commercial permits the City of Mesa issued whose scope says the fire sprinkler
and/or fire alarm submittal is deferred: the building is permitted, the fire
protection design is still to come. Contractor phone and email from the record.

Buyers: fire sprinkler contractors, fire alarm contractors, fire protection engineers.
Usage: python3 machine.py [--days 120]
"""
import argparse, csv, datetime as dt, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lib"))
from soql import soql

SRC = "https://citydata.mesaaz.gov/resource/dzpk-hxfb.json"
DEFER = re.compile(r"DEFERRED[^.]{0,80}(SPRINKLER|FIRE ALARM)|(SPRINKLER|FIRE ALARM)[^.]{0,40}DEFERRED", re.I)


def phone(p):
    d = re.sub(r"\D", "", p or "")[-10:]
    return f"({d[:3]}) {d[3:6]}-{d[6:10]}" if len(d) == 10 else ""


def what(desc):
    s = "sprinklers" if re.search(r"DEFERRED[^.]{0,80}SPRINKLER|SPRINKLER[^.]{0,40}DEFERRED", desc, re.I) else ""
    a = "alarm" if re.search(r"DEFERRED[^.]{0,80}FIRE ALARM|FIRE ALARM[^.]{0,40}DEFERRED", desc, re.I) else ""
    return " + ".join(x for x in (s, a) if x)


def use(desc):
    for k, v in [(r"FITNESS|GYM|HEALTH CLUB", "Fitness club"), (r"APARTMENT|MULTI-?FAMILY|DWELLING UNITS|R-2", "Apartments"), (r"RESTAURANT|A-2", "Restaurant"),
                 (r"HOSPITAL|MEDICAL|CLINIC|I-2", "Medical"), (r"SCHOOL|E OCC|DAYCARE", "School"), (r"DATA CENTER", "Data center"), (r"HOTEL|R-1", "Hotel"),
                 (r"WAREHOUSE|S-1|DISTRIBUTION", "Warehouse"), (r"MANUFACTUR|F-1", "Manufacturing"), (r"RETAIL|MERCANTILE|M OCC", "Retail"), (r"OFFICE|B OCC", "Office")]:
        if re.search(k, desc, re.I): return v
    return "Commercial"


def run(days, out_dir):
    since = (dt.date.today() - dt.timedelta(days=days)).isoformat()
    rows = soql(SRC, f"SELECT * WHERE issued_date >= '{since}' AND permit_type = 'COM' LIMIT 50000")
    dropped = {"no deferred fire": 0, "already finished (C of O)": 0, "duplicate": 0}
    kept, seen = [], set()
    for r in rows:
        d = r.get("description_of_work", "")
        if not DEFER.search(d): dropped["no deferred fire"] += 1; continue
        if (r.get("status") or "") != "Issued": dropped["already finished (C of O)"] += 1; continue
        k = r.get("property_address")
        if k in seen: dropped["duplicate"] += 1; continue
        seen.add(k)
        m = re.search(r"([\d,]{4,})\s*(?:SF|SQ)", d, re.I)
        kept.append({"address": (r.get("property_address") or "").title(), "use": use(d), "deferred": what(d), "kind": r.get("type_of_work"),
                     "value": float(r.get("total_valuation") or 0), "sqft": int(float(r.get("total_square_feet") or 0)) or (int(m.group(1).replace(",", "")) if m else 0),
                     "issued": r["issued_date"][:10], "contractor": (r.get("contractor_name") or "").strip(), "phone": phone(r.get("contractor_phone")),
                     "email": (r.get("contractor_email") or "").lower(), "applicant": (r.get("applicant") or "").strip(), "permit": r.get("permit_number"),
                     "scope": d[:300]})
    kept.sort(key=lambda j: -j["value"])
    out = Path(out_dir); out.mkdir(parents=True, exist_ok=True); stamp = dt.date.today().isoformat()
    with open(out / f"mesa_fire_deferred_{stamp}.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(kept[0].keys())); w.writeheader(); w.writerows(kept)
    S = {"date": stamp, "since": since, "read": len(rows), "dropped": dropped, "kept": len(kept), "value": round(sum(j["value"] for j in kept)),
         "sqft": sum(j["sqft"] for j in kept), "with_phone": sum(1 for j in kept if j["phone"]), "with_email": sum(1 for j in kept if j["email"]),
         "contractors": len({j["contractor"] for j in kept if j["contractor"]}),
         "uses": {u: sum(1 for j in kept if j["use"] == u) for u in sorted({j["use"] for j in kept})}}
    (out / f"summary_{stamp}.json").write_text(json.dumps(S, indent=2)); return kept, S


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--days", type=int, default=120); ap.add_argument("--out", default=str(Path(__file__).parent / "out"))
    a = ap.parse_args(); kept, S = run(a.days, a.out); print(json.dumps(S, indent=2))
    for j in kept[:14]: print(f'${j["value"]/1e6:6.1f}M {j["sqft"]:>8,} {j["use"]:<13} {j["deferred"]:<20} {j["address"][:26]:<26} {j["contractor"][:30]:<30} {j["phone"]}')
