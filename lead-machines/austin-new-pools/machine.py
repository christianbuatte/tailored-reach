"""Austin new-pools machine.

New residential swimming pools the City of Austin issued a building permit for.
Every new pool needs weekly service, a fence or safety cover, and usually
landscaping and lighting around it.

Buyers: pool service and maintenance companies, fence, landscaping, outdoor lighting.
Usage: python3 machine.py [--days 120]
"""
import argparse, collections, csv, datetime as dt, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "lib"))
from soql import soql

SRC = "https://datahub.austintexas.gov/resource/3syk-w9eu.json"
POOL = re.compile(r"\bPOOL\b|\bSWIMMING\b", re.I)
NOT_NEW = re.compile(r"REMODEL|REPAIR|REPLAST|RESURFAC|DEMO|FILL IN|FILL-IN|REMOVE|RENOVAT|REPLACE|ABANDON", re.I)
CLEAN = re.compile(r"\s+MAIN\s*$|\s*\*+\s*MAIN\s*\*+\s*|\s*\(MAIN\)\s*|\*+", re.I)


def run(days, out_dir):
    since = (dt.date.today() - dt.timedelta(days=days)).isoformat()
    rows = soql(SRC, f"SELECT * WHERE issue_date >= '{since}' AND permittype = 'BP' AND permit_class_mapped = 'Residential' AND upper(description) like '%POOL%' LIMIT 50000")
    dropped = {"repair or remodel": 0, "not a pool": 0, "duplicate address": 0}
    seen, pools = set(), []
    for r in rows:
        d = r.get("description", "")
        if not POOL.search(d): dropped["not a pool"] += 1; continue
        if NOT_NEW.search(d) or r.get("work_class") not in ("New", "Addition"): dropped["repair or remodel"] += 1; continue
        a = (r.get("permit_location") or r.get("original_address1") or "").strip()
        if a in seen: dropped["duplicate address"] += 1; continue
        seen.add(a)
        pools.append({"address": a.title(), "zip": r.get("original_zip", ""), "issued": r["issue_date"][:10],
                      "spa": bool(re.search(r"\bSPA\b|HOT TUB", d, re.I)),
                      "builder": re.sub(r"\s+", " ", CLEAN.sub(" ", r.get("contractor_company_name") or "")).strip(),
                      "permit": r.get("permit_number"), "lat": r.get("latitude"), "lon": r.get("longitude"), "scope": d[:200]})
    pools.sort(key=lambda p: p["issued"], reverse=True)
    out = Path(out_dir); out.mkdir(parents=True, exist_ok=True); stamp = dt.date.today().isoformat()
    with open(out / f"austin_new_pools_{stamp}.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(pools[0].keys())); w.writeheader(); w.writerows(pools)
    zips = collections.Counter(p["zip"] for p in pools if p["zip"]).most_common(8)
    bl = collections.Counter(p["builder"] for p in pools if p["builder"]).most_common(8)
    summ = {"date": stamp, "since": since, "read": len(rows), "dropped": dropped, "pools": len(pools),
            "with_spa": sum(p["spa"] for p in pools), "zips": len({p["zip"] for p in pools if p["zip"]}), "top_zips": zips,
            "builders": len({p["builder"] for p in pools if p["builder"]}), "top_builders": bl,
            "last_30_days": sum(1 for p in pools if p["issued"] >= (dt.date.today() - dt.timedelta(days=30)).isoformat())}
    json.dump(summ, open(out / f"summary_{stamp}.json", "w"), indent=2)
    return pools, summ


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--days", type=int, default=120); ap.add_argument("--out", default=str(Path(__file__).parent / "out"))
    a = ap.parse_args(); pools, summ = run(a.days, a.out); print(json.dumps(summ, indent=1))
    for p in pools[:8]: print(p["issued"], p["address"], p["zip"], p["builder"], "spa" if p["spa"] else "", p["lat"] is not None)
