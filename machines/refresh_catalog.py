"""Refresh machines/catalog.json (headline, stats, sample rows) from each machine's latest facts file.

    python3 machines/refresh_catalog.py && python3 site/build_machines.py <lead-machines dir>
"""
import glob, json
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
p = REPO / "machines" / "catalog.json"
cat = json.loads(p.read_text())
for m in cat["machines"]:
    fs = sorted(glob.glob(str(REPO / "blog_agent" / "state" / "facts" / f"{m['slug']}-*.json")))
    if not fs:
        continue
    f = json.loads(Path(fs[-1]).read_text()); w = f["last_30_days"]
    if f["kind"] == "tabc":
        extra = [[str(w["restaurants"]), "restaurants"], [str(w["bars"]), "bars and cafes"]]
        m["headline"] = f"{w['count']} new Texas bars, restaurants and stores applying for liquor licenses in the last 30 days"
    else:
        extra = [[f"${w['total_raised'] / 1e9:.2f}B", "raised"], [str(w["over_10m"]), "raised $10M or more"]]
        m["headline"] = f"{w['count']:,} US companies reported raising money in the last 30 days"
    m["last_run"] = {"date": f["run_date"], "stats": [[f"{f['pipeline']['read']:,}", "records read"], [f"{w['count']:,}", "kept, last 30 days"]] + extra}
    m["sample_leads"] = f["samples"]
p.write_text(json.dumps(cat, indent=2))
print("catalog refreshed")
