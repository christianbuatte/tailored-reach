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
# Machines that live in this repo (machines/<folder>/machine.py) rather than on the lead-machines branch.
LOCAL = {
    "tx-new-bars": ("tx-new-bars", "Texas", "new liquor-license applications", lambda m, out: m.run(120, out)),
    "sec-new-funding": ("sec-new-funding", "United States", "Form D filings from operating companies", lambda m, out: m.run(30, out)),
}
SOURCES = {
    "austin-office-floors": ("City of Austin Issued Construction Permits", "https://datahub.austintexas.gov/d/3syk-w9eu"),
    "la-office-floors": ("LADBS Building Permits Submitted", "https://data.lacity.org/d/gwh9-jnip"),
    "tx-new-bars": ("TABC Pending Original License Applications", "https://data.texas.gov/d/mxm5-tdpj"),
    "sec-new-funding": ("SEC EDGAR Form D filings", "https://efts.sec.gov/LATEST/search-index?forms=D"),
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
    ap.add_argument("machine", choices=list(MACHINES) + list(LOCAL))
    ap.add_argument("--lm", default=str(REPO / "lead-machines"))
    a = ap.parse_args()
    if a.machine in LOCAL:
        return local_main(a.machine)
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
        "source": SOURCES[a.machine],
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



# ---------- local machines (non-permit records) ----------
def top(items, n=5):
    c = {}
    for i in items:
        if i:
            c[i] = c.get(i, 0) + 1
    return sorted(c.items(), key=lambda x: -x[1])[:n]


def tabc_window(leads, since, until):
    w = [x for x in leads if since.isoformat() <= x["submitted"] <= until.isoformat()]
    kinds = top([x["kind"] for x in w], 10)
    k = dict(kinds)
    out = {"from": since.isoformat(), "to": until.isoformat(), "count": len(w), "permits": len(w),
           "restaurants": k.get("restaurant", 0), "bars": k.get("bar", 0) + k.get("bar or cafe", 0),
           "stores": k.get("convenience or grocery store", 0) + k.get("liquor store", 0),
           "late_hours": sum(1 for x in w if "LH" in x["licenses"]),
           "top_cities": top([x["city"] for x in w]), "top_counties": top([x["county"] for x in w]), "by_kind": kinds}
    out["rows"] = [["New locations applying (still under review)", out["count"]], ["Restaurants", out["restaurants"]], ["Bars and cafes", out["bars"]],
                   ["Stores (beer, wine or liquor to go)", out["stores"]], ["Asking for late hours", out["late_hours"]],
                   ["Top cities", ", ".join(f"{c} ({n})" for c, n in out["top_cities"][:3])]]
    newest = max(w, key=lambda x: x["submitted"], default=None)
    out["log"] = {"new": len(w), "detail": f"{out['restaurants']} restaurant{'s' * (out['restaurants'] != 1)}, {out['bars']} bar{'s' * (out['bars'] != 1)}",
                  "largest": f"{newest['name']} ({newest['city']})" if newest else ""}
    return out


def formd_window(leads, since, until):
    w = [x for x in leads if since.isoformat() <= x["filed"] <= until.isoformat()]
    amts = sorted(x["raised"] for x in w if x.get("raised"))
    big = max(w, key=lambda x: x.get("raised") or 0, default=None)
    out = {"from": since.isoformat(), "to": until.isoformat(), "count": len(w), "permits": len(w),
           "total_raised": sum(amts), "median_raised": int(statistics.median(amts)) if amts else 0,
           "over_1m": sum(1 for a in amts if a >= 1_000_000), "over_10m": sum(1 for a in amts if a >= 10_000_000),
           "top_states": top([x["state"] for x in w]), "top_cities": top([f"{x['city']}, {x['state']}" for x in w]),
           "top_industries": top([x["industry"] for x in w])}
    if big:
        out["largest"] = {"company": big["company"], "raised": big["raised"], "city": big["city"], "state": big["state"],
                          "industry": big["industry"], "date": big["filed"]}
    out["rows"] = [["Companies that raised money", out["count"]], ["Total raised", "$" + f"{out['total_raised']:,}"],
                   ["Median raise", "$" + f"{out['median_raised']:,}"], ["Raised $1M or more", out["over_1m"]],
                   ["Raised $10M or more", out["over_10m"]], ["Top states", ", ".join(f"{c} ({n})" for c, n in out["top_states"][:3])],
                   ["Top industries", ", ".join(f"{c} ({n})" for c, n in out["top_industries"][:3])]]
    out["log"] = {"new": len(w), "detail": "$" + f"{out['total_raised']:,}" + " raised",
                  "largest": f"{big['company']} (${big['raised']:,}, {big['city']}, {big['state']})" if big else ""}
    return out


def local_main(slug):
    folder, region, label, call = LOCAL[slug]
    m = load_machine(REPO / "machines", folder)
    raw_dir = HERE / "state" / "raw" / slug; raw_dir.mkdir(parents=True, exist_ok=True)
    leads, summary = call(m, str(raw_dir))
    today = dt.date.today()
    if slug == "tx-new-bars":
        win, names = tabc_window, sorted({x["owner_person"] for x in leads if x.get("owner_person")})
        samples = [{"cells": [x["name"], x["kind"], f"{x['city']} {x['zip']}".strip(), x["submitted"], x["owner_company"] or "owner on file"]}
                   for x in leads if x["kind"] in ("restaurant", "bar")][:5]
        extra = {"kind": "tabc", "sample_cols": ["Business", "Type", "City", "Filed", "Owner company"],
                 "samples_title": "Newest bar and restaurant applications",
                 "method": "applications for new licenses at a location that does not have one yet. Renewals, temporary event permits and transfers are left out, and the several license types one place files are rolled into one location. The state file only keeps applications still under review, so approved ones drop out and every count here is a minimum.",
                 "cta": ["Get the full Texas list", "Every new application with business name, address, license types and the owner's contact, delivered daily."]}
    else:
        win, names = formd_window, sorted({p for x in leads for p in x.get("people", []) if p})
        samples = [{"cells": [x["company"], x["industry"], f"{x['city']}, {x['state']}", "$" + f"{x['raised']:,}", x["filed"]]} for x in leads[:5]]
        extra = {"kind": "formd", "sample_cols": ["Company", "Industry", "City", "Raised", "Filed"],
                 "samples_title": "Largest raises in the current pull",
                 "method": "new Form D notices (not amendments) from operating companies that reported money raised. Hedge, private equity, venture and real estate funds are left out.",
                 "cta": ["Get the full funding list", "Every company that just raised, with industry, location, amount and the people named on the filing, delivered daily."]}
    facts = {"machine": slug, "city": region, "record": label, "run_date": today.isoformat(), "source": SOURCES[slug],
             "pipeline": {"read": summary.get("read"), "kept": len(leads)}, **extra,
             "last_7_days": win(leads, today - dt.timedelta(days=7), today),
             "prior_7_days": win(leads, today - dt.timedelta(days=14), today - dt.timedelta(days=8)),
             "last_30_days": win(leads, today - dt.timedelta(days=30), today),
             "prior_30_days": win(leads, today - dt.timedelta(days=60), today - dt.timedelta(days=31)),
             "new_yesterday": win(leads, today - dt.timedelta(days=1), today),
             "samples": samples}
    pct = lambda a, b: round((a - b) / b * 100) if b else None
    if slug == "tx-new-bars":  # pending-only file: older windows shrink as applications get approved, so no trends
        for k in ("prior_7_days", "prior_30_days"):
            facts.pop(k)
        facts["changes"] = {"note": "no trend comparisons: approved applications leave the state file"}
    elif slug == "sec-new-funding":  # we keep 30 days of filings, so only week-over-week
        facts.pop("prior_30_days")
        facts["changes"] = {"week_over_week_pct": pct(facts["last_7_days"]["count"], facts["prior_7_days"]["count"])}
    else:
      facts["changes"] = {"week_over_week_pct": pct(facts["last_7_days"]["count"], facts["prior_7_days"]["count"]),
                          "month_over_month_pct": pct(facts["last_30_days"]["count"], facts["prior_30_days"]["count"])}
    out = HERE / "state" / "facts"; out.mkdir(parents=True, exist_ok=True)
    p = out / f"{slug}-{today.isoformat()}.json"
    p.write_text(json.dumps(facts, indent=2))
    (raw_dir / "names.json").write_text(json.dumps(names))
    print(p)


if __name__ == "__main__":
    sys.exit(main())
