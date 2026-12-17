"""NYC water-damage citations -> restoration leads (fire vacates added below).
Reads HPD housing violations for leaks and water damage issued in the last N days,
keeps open ones, rolls them up by building, and attaches the registered managing agent / owner
from HPD's Multiple Dwelling Registration contacts. Every number comes from data.cityofnewyork.us."""
import sys, os, csv, json, datetime as dt, collections, re
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "lib"))
from soql import soql
def query(url, q, dicts=True): return soql(url, q)

DAYS = int(os.environ.get("DAYS", 30))
V = "https://data.cityofnewyork.us/resource/wvxf-dwi5.json"
RC = "https://data.cityofnewyork.us/resource/feu5-w2e2.json"
since = (dt.date.today() - dt.timedelta(days=DAYS)).isoformat()
PEST = {"LEAK": "leak", "WATER DAMAGE": "water damage"}
where = " OR ".join(f"upper(novdescription) like '%{k}%'" for k in PEST)

rows = query(V, f"SELECT violationid, buildingid, registrationid, boro, housenumber, streetname, zip, apartment, "
                f"class, inspectiondate, originalcorrectbydate, novdescription, violationstatus, latitude, longitude "
                f"WHERE inspectiondate >= '{since}' AND ({where}) LIMIT 50000", dicts=True)
read = len(rows)
open_rows = [r for r in rows if (r.get("violationstatus") or "").lower() == "open"]

B = {}
for r in open_rows:
    b = B.setdefault(r["buildingid"], dict(buildingid=r["buildingid"], registrationid=r.get("registrationid"),
        address=f'{r.get("housenumber","")} {r.get("streetname","")}'.strip().title(), boro=(r.get("boro") or "").title(),
        zip=r.get("zip"), lat=r.get("latitude"), lon=r.get("longitude"), violations=0, classC=0, apts=set(),
        pests=collections.Counter(), first_due=None, last_inspected=""))
    b["violations"] += 1; b["classC"] += r.get("class") == "C"
    if r.get("apartment"): b["apts"].add(r["apartment"])
    d = r["novdescription"].upper()
    for k, v in PEST.items():
        if k in d: b["pests"][v] += 1
    due = (r.get("originalcorrectbydate") or "")[:10]
    if due and (not b["first_due"] or due < b["first_due"]): b["first_due"] = due
    b["last_inspected"] = max(b["last_inspected"], r["inspectiondate"][:10])

# managing agent / owner from registration contacts
regs = sorted({b["registrationid"] for b in B.values() if b["registrationid"] and b["registrationid"] != "0"})
contacts = collections.defaultdict(list)
for i in range(0, len(regs), 150):
    ids = ",".join(f"'{x}'" for x in regs[i:i+150])
    for c in query(RC, f"SELECT registrationid, type, corporationname, firstname, lastname, businesscity, businessstate "
                       f"WHERE registrationid in ({ids}) LIMIT 50000", dicts=True):
        contacts[c["registrationid"]].append(c)
RANK = ["Agent", "CorporateOwner", "HeadOfficer", "IndividualOwner", "JointOwner", "SiteManager"]
def pick(rid):
    cs = sorted(contacts.get(rid, []), key=lambda c: RANK.index(c["type"]) if c["type"] in RANK else 99)
    agent = next((c for c in cs if c["type"] == "Agent"), None)
    corp = next((c.get("corporationname") for c in cs if c.get("corporationname")), "")
    who = agent or (cs[0] if cs else None)
    person = f'{(who or {}).get("firstname","").title()} {(who or {}).get("lastname","").title()}'.strip() if who else ""
    return corp.title() if corp else "", (who or {}).get("type", ""), person

out = []
for b in B.values():
    corp, role, person = pick(b["registrationid"])
    out.append(dict(address=b["address"], boro=b["boro"], zip=b["zip"], violations=b["violations"], class_c=b["classC"],
        apartments=len(b["apts"]), pests=", ".join(f"{k} ({v})" for k, v in b["pests"].most_common()),
        fix_by=b["first_due"], last_inspected=b["last_inspected"], management_company=corp, contact_role=role,
        contact_name=person, lat=b["lat"], lon=b["lon"], buildingid=b["buildingid"]))
out.sort(key=lambda x: (-x["violations"], x["fix_by"] or "9"))

today = dt.date.today().isoformat()
with open(f"out/nyc_water_citations_{today}.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
mgr = collections.Counter(o["management_company"] for o in out if o["management_company"])
S = dict(since=since, violations_read=read, open_violations=len(open_rows), closed_dropped=read - len(open_rows),
         buildings=len(out), with_company=sum(1 for o in out if o["management_company"]),
         apartments=sum(o["apartments"] for o in out), class_c=sum(o["class_c"] for o in out),
         by_boro=collections.Counter(o["boro"] for o in out).most_common(), top_managers=mgr.most_common(10),
         pests=collections.Counter(p.split(" (")[0] for o in out for p in o["pests"].split(", ")).most_common())
S_WATER = S
json.dump(S, open(f"out/summary_water_{today}.json", "w"), indent=1)
print(json.dumps(S, indent=1))
for o in out[:12]: print(o["violations"], o["apartments"], o["fix_by"], o["address"], o["boro"], "|", o["management_company"][:35], "|", o["pests"])

# ---- fire: HPD vacate orders for fire damage (people moved out) ----
VAC = "https://data.cityofnewyork.us/resource/tb8q-a3ar.json"
fires = query(VAC, f"SELECT vacate_order_number, building_id, registration_id, boro_short_name, house_number, street_name, actual_rescind_date, "
                   f"vacate_type, vacate_effective_date, number_of_vacated_units, postoce, latitude, longitude, nta "
                   f"WHERE primary_vacate_reason='Fire Damage' AND vacate_effective_date >= '{since}' "
                   f"AND vacate_effective_date <= '{today}' ORDER BY vacate_effective_date DESC LIMIT 5000", dicts=True)
regs = sorted({f["registration_id"] for f in fires if f.get("registration_id") and f["registration_id"] != "0"} - set(contacts))
for i in range(0, len(regs), 150):
    ids = ",".join(f"'{x}'" for x in regs[i:i+150])
    for c in query(RC, f"SELECT registrationid, type, corporationname, firstname, lastname WHERE registrationid in ({ids}) LIMIT 50000", dicts=True):
        contacts[c["registrationid"]].append(c)
F = []
for f in fires:
    corp, role, person = pick(f.get("registration_id"))
    F.append(dict(address=f'{f.get("house_number","")} {f.get("street_name","")}'.title(), boro=f.get("boro_short_name"), zip=f.get("postoce"), rescinded=(f.get("actual_rescind_date") or "")[:10],
                  neighborhood=f.get("nta"), vacate=f.get("vacate_type"), date=f["vacate_effective_date"][:10],
                  units=int(float(f.get("number_of_vacated_units") or 0)), management_company=corp, contact_role=role,
                  contact_name=person, lat=f.get("latitude"), lon=f.get("longitude")))
with open(f"out/nyc_fire_vacates_{today}.csv", "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(F[0])); w.writeheader(); w.writerows(F)
SF = dict(fires=len(F), units=sum(x["units"] for x in F), entire=sum(x["vacate"] == "Entire Building" for x in F),
          with_company=sum(1 for x in F if x["management_company"]), by_boro=collections.Counter(x["boro"] for x in F).most_common())
json.dump(SF, open(f"out/summary_fire_{today}.json", "w"), indent=1)
print("FIRE", json.dumps(SF))
for x in sorted(F, key=lambda x: -x["units"])[:10]: print(x["date"], x["units"], x["vacate"], x["address"], x["boro"], x["neighborhood"], "|", x["management_company"])
