"""Mesa warehouse fit-out machine (racking, forklifts, dock equipment).

City of Mesa commercial permits for new warehouses and warehouse tenant
build-outs that are issued and still under construction. A new building or a
new tenant means new racking, dock doors and levelers, forklifts and security.

Buyers: pallet racking and material handling dealers, forklift dealers,
dock door and leveler installers, industrial security and fencing.
Usage: python3 machine.py [--days 365]
"""
import argparse, csv, datetime as dt, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lib"))
from soql import soql

SRC = "https://citydata.mesaaz.gov/resource/dzpk-hxfb.json"
WH = re.compile(r"WAREHOUSE|DISTRIBUTION|\bS-?1\b|INDUSTRIAL|LOGISTIC|FULFILLMENT", re.I)
WORK = re.compile(r"\bNEW\b|TENANT IMPROVEMENT|\bTI\b|BUILD ?OUT|FIT ?OUT|SHELL", re.I)
SKIP = re.compile(r"SELF[- ]STORAGE|MINI[- ]STORAGE|STORAGE UNITS|CANOPY|SOLAR|SIGN\b|DEMO ONLY|FENCE", re.I)
SQFT = re.compile(r"([\d,]{4,})\s*(?:SF|SQ)", re.I)


def phone(p):
    d = re.sub(r"\D", "", p or "")
    return f"({d[:3]}) {d[3:6]}-{d[6:10]}" if len(d) == 10 else ""


def kind(d):
    if re.search(r"NEW\s+[\d,]*\s*S?F?\s*SHELL|NEW .*WAREHOUSE (BUILDING|CONSTRUCTION)|NEW CONSTRUCTION", d, re.I): return "New building"
    return "Tenant build-out"


def run(days, out_dir):
    since = (dt.date.today() - dt.timedelta(days=days)).isoformat()
    rows = soql(SRC, f"SELECT * WHERE issued_date >= '{since}' AND permit_type = 'COM' LIMIT 50000")
    dropped = {"not a warehouse job": 0, "storage, signs, solar": 0, "already finished": 0, "under 10,000 sq ft": 0, "duplicate": 0}
    seen, kept = set(), []
    for r in rows:
        d = r.get("description_of_work", "") or ""
        if not (WH.search(d) and WORK.search(d)): dropped["not a warehouse job"] += 1; continue
        if SKIP.search(d): dropped["storage, signs, solar"] += 1; continue
        if (r.get("status") or "") != "Issued": dropped["already finished"] += 1; continue
        m = SQFT.search(d); sq = int(float(r.get("total_square_feet") or 0)) or (int(m.group(1).replace(",", "")) if m else 0)
        if sq < 10000: dropped["under 10,000 sq ft"] += 1; continue
        a = (r.get("property_address") or "").strip()
        if not a or a in seen: dropped["duplicate"] += 1; continue
        seen.add(a)
        kept.append({"address": a.title(), "kind": kind(d), "sqft": sq, "value": float(r.get("total_valuation") or 0),
                     "issued": r["issued_date"][:10], "contractor": (r.get("contractor_name") or "").strip().title(),
                     "phone": phone(r.get("contractor_phone")), "email": (r.get("contractor_email") or "").lower(),
                     "permit": r.get("permit_number"), "scope": d[:220]})
    kept.sort(key=lambda k: -k["sqft"])
    for k in kept: k["grade"] = "A" if k["sqft"] >= 100000 else "B" if k["sqft"] >= 40000 else "C"
    out = Path(out_dir); out.mkdir(parents=True, exist_ok=True); stamp = dt.date.today().isoformat()
    with open(out / f"mesa_warehouses_{stamp}.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(kept[0].keys())); w.writeheader(); w.writerows(kept)
    summ = {"date": stamp, "since": since, "read": len(rows), "dropped": dropped, "kept": len(kept),
            "sqft": sum(k["sqft"] for k in kept), "value": sum(k["value"] for k in kept),
            "new_buildings": sum(1 for k in kept if k["kind"] == "New building"), "buildouts": sum(1 for k in kept if k["kind"] != "New building"),
            "contractors": len({k["contractor"] for k in kept if k["contractor"]}), "with_phone": sum(1 for k in kept if k["phone"]),
            "with_email": sum(1 for k in kept if k["email"])}
    json.dump(summ, open(out / f"summary_{stamp}.json", "w"), indent=2)
    return kept, summ


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--days", type=int, default=365); ap.add_argument("--out", default=str(Path(__file__).parent / "out"))
    a = ap.parse_args(); kept, summ = run(a.days, a.out); print(json.dumps(summ))
    for k in kept[:15]: print(k["grade"], f'{k["sqft"]:>8,}', f'${k["value"]/1e6:6.1f}M', k["kind"][:12], k["address"][:28], k["contractor"][:28], k["phone"], k["issued"])
