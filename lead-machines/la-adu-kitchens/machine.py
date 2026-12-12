"""LA ADU machine (kitchens, appliances, solar).

Accessory dwelling units (backyard homes, garage conversions) filed with
LA Building and Safety. Each ADU is a full home with its own kitchen and bath.
Most are still in plan check when they show up here, before the owner has
bought cabinets, appliances or solar.

Buyers: cabinet and countertop shops, appliance dealers, solar installers, ADU furniture.
Usage: python3 machine.py [--days 120]
"""
import argparse, collections, csv, datetime as dt, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lib"))
from soql import soql

SRC = "https://data.lacity.org/resource/gwh9-jnip.json"
REBUILD = re.compile(r"WILDFIRE|FIRE REBUILD|REBUILD", re.I)
CONVERT = re.compile(r"CONVER", re.I)
DONE = {"Permit Finaled", "CofO Issued", "CofO in Progress", "Permit Expired", "Permit Closed", "No Progress"}


def stage(s):
    if s in ("Issued", "Ready to Issue"): return "Issued"
    if s in DONE: return "Done"
    return "In plan check"


def run(days, out_dir):
    since = (dt.date.today() - dt.timedelta(days=days)).isoformat()
    rows = soql(SRC, f"SELECT * WHERE submitted_date >= '{since}' AND adu_changed::number > 0 LIMIT 50000")
    dropped = {"fire rebuild": 0, "already finished": 0, "duplicate": 0}
    seen, adus = set(), []
    for r in rows:
        d = r.get("work_desc", "")
        if REBUILD.search(d): dropped["fire rebuild"] += 1; continue
        st = stage(r.get("status_desc", ""))
        if st == "Done": dropped["already finished"] += 1; continue
        a = r.get("primary_address", "").strip()
        if a in seen: dropped["duplicate"] += 1; continue
        seen.add(a)
        adus.append({"address": a.title(), "zip": r.get("zip_code", ""), "stage": st, "status": r.get("status_desc"),
                     "submitted": r["submitted_date"][:10], "issued": (r.get("issue_date") or "")[:10],
                     "kind": "Garage conversion" if CONVERT.search(d) else "New ADU", "adus": int(float(r.get("adu_changed") or 1)),
                     "sqft": int(float(r.get("square_footage") or 0)), "valuation": float(r.get("valuation") or 0),
                     "permit": r.get("permit_nbr"), "lat": r.get("lat"), "lon": r.get("lon"), "scope": d[:200]})
    adus.sort(key=lambda x: x["submitted"], reverse=True)
    out = Path(out_dir); out.mkdir(parents=True, exist_ok=True); stamp = dt.date.today().isoformat()
    with open(out / f"la_adus_{stamp}.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(adus[0].keys())); w.writeheader(); w.writerows(adus)
    summ = {"date": stamp, "since": since, "read": len(rows), "dropped": dropped, "kept": len(adus),
            "units": sum(a["adus"] for a in adus), "in_plan_check": sum(1 for a in adus if a["stage"] == "In plan check"),
            "issued": sum(1 for a in adus if a["stage"] == "Issued"), "conversions": sum(1 for a in adus if a["kind"] == "Garage conversion"),
            "value": sum(a["valuation"] for a in adus), "zips": len({a["zip"] for a in adus}),
            "top_zips": collections.Counter(a["zip"] for a in adus if a["zip"]).most_common(8)}
    json.dump(summ, open(out / f"summary_{stamp}.json", "w"), indent=2)
    return adus, summ


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--days", type=int, default=120); ap.add_argument("--out", default=str(Path(__file__).parent / "out"))
    a = ap.parse_args(); adus, summ = run(a.days, a.out); print(json.dumps(summ))
    for x in adus[:6]: print(x["submitted"], x["stage"], x["kind"], x["zip"], x["sqft"], x["valuation"], x["lat"] is not None)
