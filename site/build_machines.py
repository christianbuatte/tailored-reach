"""Build the site's machine pages from lead-machines/catalog.json.

    python3 site/build_machines.py [path/to/lead-machines]

For each machine in catalog.json it copies the video and poster into
site/machines/<slug>/ and writes site/machines/<slug>/index.html. It also
rewrites the machine cards on the homepage between the MACHINES markers.
Run it after lead-machines/build_catalog.py. Nothing is hard-coded per machine.
"""
import html, json, os, re, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

SITE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(SITE, "..", "lead-machines")
ROOT = os.path.dirname(SRC)  # catalog paths start with "lead-machines/"
e = lambda s: html.escape(str(s), quote=True)
fmt = lambda n: f"{n:,}"

LIVE = {"running", "live"}


def is_live(m):
    return str(m.get("status", "")).lower() in LIVE


def tidy_addr(a):
    a = re.sub(r"\s+(BLDG|UNIT|STE|SUITE|FLR)\b.*$", "", a, flags=re.I).strip()
    a = re.sub(r"\b(\d+)(ST|ND|RD|TH)\b", lambda x: x.group(1) + x.group(2).lower(), a.title(), flags=re.I)
    return a.replace(" Sb", "")


def copy_asset(rel, slug):
    if not rel:
        return None
    src = os.path.join(ROOT, rel)
    if not os.path.exists(src):
        print("  missing", rel)
        return None
    dst_dir = os.path.join(SITE, "machines", slug)
    os.makedirs(dst_dir, exist_ok=True)
    name = os.path.basename(src)
    shutil.copy2(src, os.path.join(dst_dir, name))
    return name


def stats(m):
    r = m.get("last_run") or {}
    if r.get("stats"):
        return [tuple(x) for x in r["stats"]]
    out = []
    if r.get("permits_read"): out.append((fmt(r["permits_read"]), "permits read"))
    if r.get("floors_kept"): out.append((fmt(r["floors_kept"]), "floors kept"))
    if r.get("total_sqft"): out.append((f"{r['total_sqft']/1e6:.2f}M", "sq ft in play"))
    if r.get("contractors"): out.append((fmt(r["contractors"]), "contractors to call"))
    return out


def card(m):
    live = is_live(m)
    st = '<span class="st live">Live</span>' if live else '<span class="st bench">Built · video soon</span>'
    who = ", ".join(s.lower() for s in m.get("sells_to", [])[:4])
    return f'''      <a href="/machines/{e(m["slug"])}/" class="m reveal">
        <div class="m-top">{st}<span class="city">{e(m["city"])}</span></div>
        <h3>{e(m["name"])} →</h3>
        <p>{e(m["headline"])}.</p>
        <div class="who"><span>For:</span> {e(who)}</div>
      </a>
'''


def page(m, video, poster):
    slug, live = m["slug"], is_live(m)
    st = '<span class="st live">Live</span>' if live else '<span class="st bench">Built · video soon</span>'
    run = m.get("last_run") or {}
    if video:
        media = f'''<div class="pv-video"><video src="{e(video)}" {f'poster="{e(poster)}"' if poster else ""} controls playsinline preload="metadata"></video></div>'''
    else:
        media = f'''<div class="pv-video pv-empty"><div><span class="mono">Demo video</span><p>Coming soon. The machine is built and running; ask for a sample pull.</p></div></div>'''
    stat_html = "".join(f'<div><b>{a}</b><span>{e(b)}</span></div>' for a, b in stats(m))
    leads = m.get("sample_leads") or []
    cols = m.get("sample_cols")
    head = "".join(f"<th>{e(c)}</th>" for c in cols) + "<th>Contact</th>" if cols else \
        '<th>Address</th><th class="hide-sm">Sq ft</th><th>Contractor</th><th>Contact</th>'
    rows = "".join("<tr>" + "".join(f"<td>{e(c)}</td>" for c in l["cells"]) + '<td class="masked">on file</td></tr>' for l in leads) if cols else "".join(
        f'<tr><td>{e(tidy_addr(l["address"]))}<span class="sub">Floor {e(l.get("floor","?"))} · issued {e(l.get("issued",""))}</span></td>'
        f'<td class="num hide-sm">{fmt(l["sqft"]) if l.get("sqft") else ""}</td>'
        f'<td>{e(l.get("gc_company",""))}<span class="grade" style="margin:4px 0 0">{e(l.get("grade",""))}</span></td>'
        f'<td class="masked">{e(l.get("contact","on file"))}</td></tr>' for l in leads)
    table = f'''
      <div class="table reveal" style="margin-top:56px">
        <div class="t-head"><b>Sample from the last run</b><span class="mono">{e(run.get("date",""))}</span></div>
        <table><thead><tr>{head}</tr></thead>
        <tbody>{rows}</tbody></table>
        <div class="t-foot"><span>Contacts masked on the public site</span><span>Source: {e(m["source"]["name"])}</span></div>
      </div>''' if leads else ""
    li = lambda xs: "".join(f"<li>{e(x)}</li>" for x in xs)
    kw = m.get("keyword") or ""
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(m["name"])} | Tailored Reach</title>
<meta name="description" content="{e(m["headline"])}. {e(m["trigger"])}">
<meta property="og:title" content="{e(m["name"])} | Tailored Reach">
<meta property="og:description" content="{e(m["headline"])}.">
{f'<meta property="og:image" content="https://tailoredreach.com/machines/{e(slug)}/{e(poster)}">' if poster else '<meta property="og:image" content="https://tailoredreach.com/og.png">'}
<link rel="canonical" href="https://tailoredreach.com/machines/{e(slug)}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%230d0f0e'/%3E%3Ccircle cx='16' cy='16' r='6' fill='%23ff6a1f'/%3E%3C/svg%3E">
<link rel="stylesheet" href="/styles.css">
</head>
<body>
<nav id="nav"><div class="wrap">
  <a href="/" class="logo"><i></i>Tailored Reach</a>
  <div class="nav-links"><a href="/#how">How it works</a><a href="/#machines">Machines</a><a href="/#pricing">Pricing</a><a href="/#faq">FAQ</a></div>
  <a href="/?k={e(kw)}#start" class="btn btn-p">Get this machine</a>
</div></nav>

<section class="pv">
  <div class="wrap">
    <a href="/#machines" class="mono back">← All machines</a>
    <div class="pv-grid">
      <div>
        <div class="pv-meta">{st}<span class="mono">{e(m["city"])}</span></div>
        <h1>{e(m["name"])}</h1>
        <p class="lede" style="font-size:21px;color:var(--text)">{e(m["headline"])}.</p>
        <p class="lede" style="margin-top:14px">{e(m["trigger"])}</p>
        {f'<div class="pv-stats">{stat_html}</div>' if stat_html else ""}
        <div class="cta" style="display:flex;gap:12px;flex-wrap:wrap;margin-top:30px">
          <a href="/?k={e(kw)}#start" class="btn btn-p">Get the {e(m["city"].split(",")[0])} list →</a>
          {f'<span class="kw">Saw the video? Keyword <b>{e(kw)}</b></span>' if kw and video else ""}
        </div>
      </div>
      {media}
    </div>
    {table}
    <div class="pv-cols">
      <div class="reveal"><span class="mono">Who it's for</span><ul class="pv-list">{li(m.get("sells_to", []))}</ul></div>
      <div class="reveal"><span class="mono">What every lead has</span><ul class="pv-list">{li(m.get("what_you_get", []))}</ul></div>
      <div class="reveal"><span class="mono">Source</span>
        <p class="pv-src"><a href="{e(m["source"]["url"])}" target="_blank" rel="noopener">{e(m["source"]["name"])} ↗</a><br><span>Refreshed {e(m["source"].get("refresh",""))}</span></p>
        <span class="mono" style="display:block;margin-top:26px">Fine print</span><ul class="pv-list dim">{li(m.get("limits", []))}</ul>
      </div>
    </div>
  </div>
</section>

<section class="final" id="start" style="padding-top:0">
  <div class="wrap"><div class="final-box cta-row reveal">
    <div><h2>Want this for your trade?</h2><p class="lede" style="margin-top:14px">Tell us what you sell and we'll send a sample pull from this machine. Different city? We'll build it.</p></div>
    <a href="/?k={e(kw)}#start" class="btn btn-p">Run my sample pull →</a>
  </div></div>
</section>

<footer><div class="wrap">
  <a href="/" class="logo" style="font-size:16px"><i></i>Tailored Reach</a>
  <span>Lead machines built on public records.</span>
  <a href="mailto:christian@tailoredreach.com">christian@tailoredreach.com</a>
  <span>© 2026 Tailored Reach</span>
</div></footer>
<script>
const nav=document.getElementById("nav");addEventListener("scroll",()=>nav.classList.toggle("scrolled",scrollY>10),{{passive:true}});
const io=new IntersectionObserver(es=>es.forEach(x=>{{if(x.isIntersecting){{x.target.classList.add("in");io.unobserve(x.target)}}}}),{{threshold:.12}});
document.querySelectorAll(".reveal").forEach(x=>io.observe(x));
</script>
</body>
</html>
'''


def main():
    # Only machines the owner has cleared for the site (published_machines.json), plus this repo's own machines/.
    allowed = set(json.load(open(os.path.join(SITE, "published_machines.json"))))
    cat = [m for m in json.load(open(os.path.join(SRC, "catalog.json")))["machines"] if m["slug"] in allowed]
    local = os.path.join(SITE, "..", "machines", "catalog.json")
    if os.path.exists(local):
        cat += [m for m in json.load(open(local))["machines"] if m["slug"] in allowed and m.get("headline")]
    out_dir = os.path.join(SITE, "machines")
    if os.path.isdir(out_dir):
        shutil.rmtree(out_dir)
    os.makedirs(out_dir)
    for m in cat:
        video = copy_asset(m.get("video"), m["slug"])
        poster = copy_asset(m.get("poster"), m["slug"])
        os.makedirs(os.path.join(out_dir, m["slug"]), exist_ok=True)
        open(os.path.join(out_dir, m["slug"], "index.html"), "w").write(page(m, video, poster))
        print("  built", m["slug"], "(video)" if video else "(no video)")
    idx = os.path.join(SITE, "index.html")
    s = open(idx).read()
    cards = "".join(card(m) for m in sorted(cat, key=lambda m: not is_live(m)))
    s = re.sub(r"(<!-- MACHINES:START -->\n).*?(\s*<!-- MACHINES:END -->)", lambda x: x.group(1) + cards + x.group(2).lstrip("\n").rjust(0), s, flags=re.S)
    open(idx, "w").write(s)
    import make_sitemap
    make_sitemap.main()
    print(len(cat), "machines")


if __name__ == "__main__":
    main()
