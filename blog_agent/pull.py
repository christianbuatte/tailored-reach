"""Pull a machine's latest permits and compute every number a post may use.

    python3 blog_agent/pull.py austin-office-floors [--lm path/to/lead-machines]

Writes blog_agent/state/facts/<machine>-<date>.json. The writer may only quote
numbers from this file; publish.py rejects any other figure. Personal fields
(contact names, phones) never leave this script.
"""
import argparse, datetime as dt, importlib.util, json, statistics, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
MACHINES = {
    # slug: (folder, city, record label, how to call run())
    "austin-office-floors": ("austin-office-fitout", "Austin", "office fit-out permits",
                             lambda m, out: m.run(120, 3000, out)),
    "la-office-floors": ("la-office-fitout", "Los Angeles", "office tenant-improvement permits",
                         lambda m, out: m.run(120, 250_000, out, match_tenants=False)),
}
PERSONAL = {"gc_contact", "gc_phone", "applicant", "applicant_phone", "tenant"}


def load_machine(lm, folder):
    spec = importlib.util.spec_from_file_location("machine", lm / folder / "machine.py")
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def day(j):
    return dt.date.fromisoformat((j.get("issued") or j.get("submitted") or "")[:10])


def tidy(addr):
    import re
    a = re.sub(r"\s+(BLDG|UNIT|STE|SUITE|FLR)\b.*$", "", (addr or "").upper()).strip()
    a = re.sub(r"\b(\d+)(ST|ND|RD|TH)\b", lambda x: x.group(1) + x.group(2).lower(), a.title(), flags=re.I)
    return re.sub(r"\s+(Nb|Sb|Eb|Wb|Svrd)$", "", a)


def window(jobs, since, until):
    w = [j for j in jobs if since <= day(j) <= until]
    sq = [j["sqft"] for j in w if j.get("sqft")]
    by_gc, by_area = {}, {}
    for j in w:
        g = (j.get("gc_company") or "").strip()
        if g:
            by_gc[g] = by_gc.get(g, 0) + 1
        a = str(j.get("zip") or j.get("neighborhood") or "").strip()
        if a:
            by_area[a] = by_area.get(a, 0) + 1
    size = lambda j: (j.get("sqft") or 0, j.get("valuation") or 0)
    big = max(w, key=size, default=None)
    out = {
        "from": since.isoformat(), "to": until.isoformat(), "permits": len(w),
        "total_sqft": sum(sq), "median_sqft": int(statistics.median(sq)) if sq else 0,
        "buildings": len({tidy(j["address"]) for j in w}),
        "multi_floor_buildings": len({tidy(j["address"]) for j in w if int(j.get("tower_jobs") or 1) > 1}),
        "grade_a": sum(1 for j in w if j.get("grade") == "A"),
        "top_contractors": sorted(by_gc.items(), key=lambda x: -x[1])[:5],
        "top_areas": sorted(by_area.items(), key=lambda x: -x[1])[:5],
    }
    if "valuation" in (w[0] if w else {}):
        out["total_valuation"] = int(sum(j.get("valuation") or 0 for j in w))
        out["plan_check"] = sum(1 for j in w if j.get("stage") == "plan check")
    if big:
        out["largest"] = {"address": tidy(big["address"]), "floor": big.get("floor", ""), "sqft": big.get("sqft", 0),
                          "contractor": big.get("gc_company", ""), "date": day(big).isoformat(), "valuation": int(big.get("valuation") or 0),
                          "status": big.get("status", ""), "permit": big.get("permit", "")}
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("machine", choices=MACHINES)
    ap.add_argument("--lm", default=str(REPO / "lead-machines"))
    a = ap.parse_args()
    folder, city, label, call = MACHINES[a.machine]
    m = load_machine(Path(a.lm), folder)
    jobs, summary = call(m, str(HERE / "state" / "raw" / a.machine))
    today = dt.date.today()
    names = sorted({str(j.get(k)).strip() for j in jobs for k in PERSONAL if j.get(k)})
    samples = [{"address": tidy(j["address"]), "floor": j.get("floor", ""), "sqft": j.get("sqft", 0),
                "contractor": j.get("gc_company", ""), "date": day(j).isoformat(), "grade": j.get("grade", ""),
                "valuation": int(j.get("valuation") or 0), "stage": j.get("stage", "")}
               for j in sorted(jobs, key=lambda j: (-(j.get("sqft") or 0), -(j.get("valuation") or 0)))[:5]]
    facts = {
        "machine": a.machine, "city": city, "record": label, "run_date": today.isoformat(),
        "source": {"austin-office-floors": ("City of Austin Issued Construction Permits", "https://datahub.austintexas.gov/d/3syk-w9eu"),
                   "la-office-floors": ("LADBS Building Permits Submitted", "https://data.lacity.org/d/gwh9-jnip")}[a.machine],
        "pipeline": {"read": summary.get("read"), "kept": len(jobs)},
        "last_7_days": window(jobs, today - dt.timedelta(days=7), today),
        "prior_7_days": window(jobs, today - dt.timedelta(days=14), today - dt.timedelta(days=8)),
        "last_30_days": window(jobs, today - dt.timedelta(days=30), today),
        "prior_30_days": window(jobs, today - dt.timedelta(days=60), today - dt.timedelta(days=31)),
        "last_120_days": window(jobs, today - dt.timedelta(days=120), today),
        "new_yesterday": window(jobs, today - dt.timedelta(days=1), today),
        "samples": samples,
    }
    def pct(a, b):
        return round((a - b) / b * 100) if b else None
    facts["changes"] = {
        "permits_week_over_week_pct": pct(facts["last_7_days"]["permits"], facts["prior_7_days"]["permits"]),
        "permits_month_over_month_pct": pct(facts["last_30_days"]["permits"], facts["prior_30_days"]["permits"]),
        "sqft_month_over_month_pct": pct(facts["last_30_days"]["total_sqft"], facts["prior_30_days"]["total_sqft"]),
    }
    out = HERE / "state" / "facts"; out.mkdir(parents=True, exist_ok=True)
    p = out / f"{a.machine}-{today.isoformat()}.json"
    p.write_text(json.dumps(facts, indent=2))
    # names stay local so the gate can block them; this file is gitignored
    (HERE / "state" / "raw" / a.machine / "names.json").write_text(json.dumps(names))
    print(p)


if __name__ == "__main__":
    sys.exit(main())
