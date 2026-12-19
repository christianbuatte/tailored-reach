"""Texas New Bars & Restaurants: new liquor-license applications filed with TABC, before the place opens.

Source: TABC "Pending Original (New) Primary and Subordinate License Application(s)", data.texas.gov/d/mxm5-tdpj,
refreshed daily (transactions as of midnight the day before).

run(days, out_dir) -> (leads, summary). One lead per location: its license types are rolled up so a
restaurant filing MB + FB + LH counts once.
"""
import csv, json, os, re, ssl, urllib.parse, urllib.request, datetime as dt
from pathlib import Path

API = "https://data.texas.gov/resource/mxm5-tdpj.json"
CA = "/root/.ccr/ca-bundle.crt"
CTX = ssl.create_default_context(cafile=CA) if os.path.exists(CA) else ssl.create_default_context()

ON_PREMISE = {"MB": "mixed beverage", "BG": "wine and beer, on premise", "BE": "beer, on premise", "N": "private club"}
OFF_PREMISE = {"BQ": "wine and beer, to go", "Q": "wine to go", "P": "package store"}
FLAGS = {"FB": "food and beverage certificate", "LH": "late hours"}
DROP = {"NT"}  # temporary nonprofit event permits
BUSINESS = re.compile(r"\b(LLC|L\.L\.C|INC|CORP|CORPORATION|CO|COMPANY|LP|L\.P|LTD|LLP|PC|PLLC|PLC|GROUP|HOLDINGS|"
                      r"ENTERPRISES?|VENTURES?|PARTNERS|TRUST|ASSOCIATION|CLUB|FOUNDATION|SOCIETY|LEAGUE|CHURCH|"
                      r"RESTAURANTS?|HOSPITALITY|BREWING|BREWERY|WINERY|MANAGEMENT|INVESTMENTS?|PROPERTIES|DBA|INTERNATIONAL|CENTER|CITY OF|COUNTY)\b", re.I)


def fetch(since):
    rows, offset = [], 0
    while True:
        q = urllib.parse.urlencode({"$where": f"submission_date >= '{since}'", "$limit": 5000, "$offset": offset,
                                    "$order": "submission_date DESC"})
        with urllib.request.urlopen(f"{API}?{q}", context=CTX, timeout=60) as r:
            page = json.loads(r.read())
        rows += page
        if len(page) < 5000:
            return rows
        offset += 5000


FOOD = re.compile(r"RESTAURANT|GRILL|KITCHEN|CAFE|PIZZ|TAQUER|TACO|BBQ|BARBECUE|SUSHI|RAMEN|BISTRO|DINER|CANTINA|STEAK|BURGER|"
                  r"WINGS|DUMPLING|NOODLE|THAI|PHO|MEXICAN|ITALIAN|CHINESE|INDIAN|SEAFOOD|CRAWFISH|EATERY|TRATTORIA|BULGOGI", re.I)


def kind(types, name=""):
    if types & set(ON_PREMISE):
        if "FB" in types or FOOD.search(name):
            return "restaurant"
        return "bar" if ("LH" in types or "MB" in types) else "bar or cafe"
    if types & set(OFF_PREMISE):
        return "liquor store" if "P" in types else "convenience or grocery store"
    return ""


def run(days=120, out_dir="out"):
    since = (dt.date.today() - dt.timedelta(days=days)).isoformat()
    raw = fetch(since)
    places = {}
    for r in raw:
        t = r.get("license_type", "")
        if t in DROP:
            continue
        addr = (r.get("proposed_loc_line_1") or r.get("address") or "").strip()
        city = (r.get("proposed_city") or r.get("city") or "").strip().title()
        name = (r.get("trade_name") or r.get("owner") or "").strip()
        key = (re.sub(r"\W+", "", addr.upper()), city.upper(), re.sub(r"\W+", "", name.upper())[:20])
        p = places.setdefault(key, {"name": name, "owner": (r.get("owner") or "").strip(), "address": addr, "city": city,
                                    "zip": (r.get("proposed_zip") or r.get("zip") or "")[:5], "county": (r.get("proposed_county") or r.get("county") or "").title(),
                                    "types": set(), "submitted": r.get("submission_date", "")[:10], "status": r.get("applicationstatus", ""),
                                    "phone": r.get("phone", ""), "application": r.get("application_id", "")})
        p["types"].add(t)
        p["submitted"] = min(p["submitted"], r.get("submission_date", "")[:10]) or p["submitted"]
    leads = []
    for p in places.values():
        k = kind(p["types"], p["name"])
        if not k:
            continue
        owner_is_business = bool(BUSINESS.search(p["owner"]))
        leads.append({
            "name": p["name"], "kind": k, "address": p["address"], "city": p["city"], "zip": p["zip"], "county": p["county"],
            "licenses": sorted(p["types"]), "submitted": p["submitted"], "status": p["status"],
            "owner_company": p["owner"] if owner_is_business else "",
            "owner_person": "" if owner_is_business else p["owner"],  # personal: never published
            "phone": p["phone"],                                        # personal: never published
            "application": p["application"],
        })
    leads.sort(key=lambda x: x["submitted"], reverse=True)
    out = Path(out_dir); out.mkdir(parents=True, exist_ok=True)
    with open(out / "tx_new_bars.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(leads[0].keys()) if leads else ["name"])
        w.writeheader(); [w.writerow({**x, "licenses": " ".join(x["licenses"])}) for x in leads]
    return leads, {"read": len(raw), "kept": len(leads)}


if __name__ == "__main__":
    leads, s = run(30, "out")
    print(s, sum(1 for x in leads if x["kind"] == "restaurant"), "restaurants")
