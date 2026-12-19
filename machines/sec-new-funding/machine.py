"""New Funding Rounds: SEC Form D filings from operating companies that just raised money (nationwide).

Source: SEC EDGAR full-text search (efts.sec.gov) for new Form D filings, then each filing's primary_doc.xml
for the amount raised, industry and location. Pooled investment funds (hedge, PE and VC funds) are dropped:
we want operating companies that are about to spend.

run(days, out_dir) -> (leads, summary). Parsed filings are cached in out_dir/cache.json, so a daily run only
fetches the new ones. SEC asks for under 10 requests a second and a descriptive User-Agent.
"""
import csv, json, os, re, ssl, time, urllib.error, urllib.parse, urllib.request, datetime as dt, xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

UA = "Mozilla/5.0 (compatible; TailoredReach/1.0; +https://tailoredreach.com)"
CA = "/root/.ccr/ca-bundle.crt"
CTX = ssl.create_default_context(cafile=CA) if os.path.exists(CA) else ssl.create_default_context()


FUNDISH = re.compile(r"\bFUND\b|LIHTC|\bSPV\b|FEEDER|\bSERIES [A-Z0-9]+\b.*\b(LLC|LP)\b|CO-INVEST|\bA SERIES OF\b", re.I)


def get(url):
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Encoding": "identity"})
            with urllib.request.urlopen(req, context=CTX, timeout=20) as r:
                return r.read()
        except urllib.error.HTTPError as ex:
            if ex.code in (403, 404) or attempt == 3:
                raise
            time.sleep(2 * (attempt + 1))
        except Exception:
            if attempt == 3:
                raise
            time.sleep(2 * (attempt + 1))
        finally:
            time.sleep(0.45)  # 4 workers -> under SEC's 10 requests a second


def filings_on(day):
    out, start = [], 0
    while True:
        q = urllib.parse.urlencode({"forms": "D", "dateRange": "custom", "startdt": day, "enddt": day, "from": start})
        d = json.loads(get(f"https://efts.sec.gov/LATEST/search-index?{q}"))
        hits = d["hits"]["hits"]
        out += [h["_source"] for h in hits if h["_source"].get("form") == "D"]
        start += len(hits)
        if not hits or start >= d["hits"]["total"]["value"] or start >= 9900:
            return out


def text(node, path):
    x = node.find(path)
    return (x.text or "").strip() if x is not None and x.text else ""


def parse(src):
    cik = int(src["ciks"][0]); acc = src["adsh"].replace("-", "")
    root = ET.fromstring(get(f"https://www.sec.gov/Archives/edgar/data/{cik}/{acc}/primary_doc.xml"))
    iss = root.find("primaryIssuer"); od = root.find("offeringData")
    num = lambda s: int(float(s)) if s and s.replace(".", "", 1).isdigit() else None
    people = [" ".join(filter(None, [text(p, "relatedPersonName/firstName"), text(p, "relatedPersonName/lastName")]))
              for p in root.findall("relatedPersonsList/relatedPersonInfo")]
    return {
        "company": text(iss, "entityName"), "city": text(iss, "issuerAddress/city").title(),
        "state": text(iss, "issuerAddress/stateOrCountry"), "zip": text(iss, "issuerAddress/zipCode")[:5],
        "street": text(iss, "issuerAddress/street1"), "entity_type": text(iss, "entityType"),
        "year_incorporated": text(iss, "yearOfInc/value"),
        "industry": text(od, "industryGroup/industryGroupType"),
        "fund_type": text(od, "industryGroup/investmentFundInfo/investmentFundType"),
        "revenue_range": text(od, "issuerSize/revenueRange"),
        "first_sale": text(od, "typesOfSecuritiesOffered/../dateOfFirstSale/value") or text(od, "dateOfFirstSale/value"),
        "raised": num(text(od, "offeringSalesAmounts/totalAmountSold")),
        "offering": num(text(od, "offeringSalesAmounts/totalOfferingAmount")),
        "investors": num(text(od, "investors/totalNumberAlreadyInvested")),
        "equity": text(od, "typesOfSecuritiesOffered/isEquityType") == "true",
        "people": people,  # personal: never published
        "filed": src["file_date"], "accession": src["adsh"], "cik": cik,
    }


def run(days=30, out_dir="out"):
    out = Path(out_dir); out.mkdir(parents=True, exist_ok=True)
    cache_f = out / "cache.json"
    cache = json.loads(cache_f.read_text()) if cache_f.exists() else {}
    today = dt.date.today(); read = 0
    for i in range(days + 1):
        day = (today - dt.timedelta(days=i)).isoformat()
        todo = []
        for src in filings_on(day):
            read += 1
            if src["adsh"] not in cache:
                todo.append(src)

        def one(src):
            try:
                return src["adsh"], parse(src)
            except Exception as ex:
                return src["adsh"], {"error": str(ex)[:120], "filed": src["file_date"]}
        with ThreadPoolExecutor(4) as pool:
            for k, v in pool.map(one, todo):
                cache[k] = v
        cache_f.write_text(json.dumps(cache))
    cutoff = (today - dt.timedelta(days=days)).isoformat()
    leads = [c for c in cache.values() if not c.get("error") and c["filed"] >= cutoff
             and c["industry"] != "Pooled Investment Fund" and (c["raised"] or 0) > 0
             and not FUNDISH.search(c["company"])]
    leads.sort(key=lambda c: -(c["raised"] or 0))
    with open(out / "sec_new_funding.csv", "w", newline="") as f:
        cols = ["company", "industry", "city", "state", "zip", "street", "raised", "offering", "investors", "first_sale",
                "filed", "revenue_range", "year_incorporated", "entity_type", "accession"]
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore"); w.writeheader(); w.writerows(leads)
    return leads, {"read": read, "kept": len(leads)}


if __name__ == "__main__":
    leads, s = run(1, "out")
    print(s); [print(l["company"], l["industry"], l["city"], l["state"], l["raised"]) for l in leads[:8]]
