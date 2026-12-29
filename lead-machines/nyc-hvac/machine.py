"""NYC new HVAC jobs -> HVAC service, controls and equipment leads.
Reads DOB NOW approved permits (Mechanical Systems), keeps first-time permits on privately owned
buildings, rolls them up by building, and tags the equipment named in the job description.
The permit names the owner and the installing contractor; nobody has the service contract yet."""
import sys, os, csv, json, re, datetime as dt, collections
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "lib"))
from soql import soql

DAYS = int(os.environ.get("DAYS", 90))
P = "https://data.cityofnewyork.us/resource/rbx6-tga4.json"
since = (dt.date.today() - dt.timedelta(days=DAYS)).isoformat()
rows = soql(P, f"SELECT job_filing_number, filing_reason, bin, house_no, street_name, borough, zip_code, estimated_job_costs, "
               f"owner_business_name, applicant_business_name, permittee_s_license_type, issued_date, job_description, latitude, longitude "
               f"WHERE work_type='Mechanical Systems' AND issued_date >= '{since}' LIMIT 50000")
read = len(rows)
PUBLIC = re.compile(r"\b(NYC|N\.Y\.C|SCA|CUNY|DASNY|DCAS|NYCHA|HOUSING AUTHORITY|DEPARTMENT|DEPT|CITY OF|STATE OF|MTA|TRANSIT|PORT AUTHORITY|"
                    r"BOARD OF ED|SCHOOL CONSTRUCTION|HEALTH \+ HOSP|H\+H|PARKS|DEP|DOE|FDNY|NYPD|CON EDISON|CONSOLIDATED EDISON|EDISON|US GOV|FEDERAL|GSA)\b", re.I)
EQUIP = {"split system": r"SPLIT", "VRF": r"\bVRF\b|VRV", "heat pump": r"HEAT PUMP", "rooftop unit": r"ROOF ?TOP|\bRTU", "air handler": r"AIR HANDL|\bAHU",
         "chiller": r"CHILLER", "boiler": r"BOILER", "exhaust": r"EXHAUST", "ductwork": r"DUCT", "cooling tower": r"COOLING TOWER", "fan coil": r"FAN COIL|\bFCU"}
cnt = collections.Counter(); B = {}
for r in rows:
    if r.get("filing_reason") != "Initial Permit": cnt["renewal"] += 1; continue
    owner = (r.get("owner_business_name") or "").strip()
    if PUBLIC.search(owner) or owner.upper() in {"PR", "HPD", "DOT"}: cnt["public owner"] += 1; continue
    cost = float(r.get("estimated_job_costs") or 0)
    if cost < 1: cnt["no cost"] += 1; continue
    key = r.get("bin") or f'{r.get("house_no")} {r.get("street_name")}'
    b = B.setdefault(key, dict(address=f'{r.get("house_no","").strip()} {" ".join((r.get("street_name") or "").split())}'.title(),
        borough=r.get("borough"), zip=r.get("zip_code"), cost=0, jobs=set(), equipment=set(), owner=owner.title(),
        contractor=(r.get("applicant_business_name") or "").title(), issued=r["issued_date"][:10], lat=r.get("latitude"), lon=r.get("longitude"),
        desc=(r.get("job_description") or "")[:160]))
    if r["job_filing_number"] not in b["jobs"]:
        b["jobs"].add(r["job_filing_number"]); b["cost"] += cost
    d = (r.get("job_description") or "").upper()
    for k, pat in EQUIP.items():
        if re.search(pat, d): b["equipment"].add(k)
    b["issued"] = max(b["issued"], r["issued_date"][:10])
out = sorted(({**b, "jobs": len(b["jobs"]), "equipment": ", ".join(sorted(b["equipment"]))} for b in B.values()), key=lambda x: -x["cost"])
today = dt.date.today().isoformat()
with open(f"out/nyc_hvac_{today}.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
eq = collections.Counter(e for o in out for e in o["equipment"].split(", ") if e)
S = dict(since=since, permits_read=read, dropped=dict(cnt), buildings=len(out), total_cost=round(sum(o["cost"] for o in out)),
         with_equipment=sum(1 for o in out if o["equipment"]), over_1m=sum(1 for o in out if o["cost"] >= 1e6),
         over_250k=sum(1 for o in out if o["cost"] >= 2.5e5), by_boro=collections.Counter(o["borough"] for o in out).most_common(),
         equipment=eq.most_common(), top_contractors=collections.Counter(o["contractor"] for o in out).most_common(8))
json.dump(S, open(f"out/summary_{today}.json", "w"), indent=1)
print(json.dumps(S, indent=1))
for o in out[:15]: print(round(o["cost"]), o["address"], o["borough"], "|", o["owner"][:30], "|", o["contractor"][:28], "|", o["equipment"])
