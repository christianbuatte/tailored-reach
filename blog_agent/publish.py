"""Gate, render and register blog posts and the daily permit logs.

    python3 blog_agent/publish.py check  post.json      # run the quality gate only
    python3 blog_agent/publish.py save   post.json      # gate, then write the page (draft or live per config)
    python3 blog_agent/publish.py log    facts.json     # append today's entry to the machine's permit log
    python3 blog_agent/publish.py approve <slug>        # draft -> published
    python3 blog_agent/publish.py reindex               # rebuild blog index, related links, sitemap

Every number in a post must come from its facts file. See AGENT.md for the post format.
"""
import datetime as dt, html, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
SITE = REPO / "site"
STATE = HERE / "state"
REG = STATE / "posts.json"
CONFIG = json.loads((HERE / "config.json").read_text())
BASE = "https://tailoredreach.com"
e = lambda s: html.escape(str(s), quote=True)
fmt = lambda n: f"{n:,}" if isinstance(n, (int, float)) else str(n)

BANNED = ["delve", "in today's", "landscape", "game-changer", "game changer", "unlock", "navigate", "navigating",
          "leverage", "robust", "seamless", "tapestry", "testament", "elevate", "in conclusion", "whether you're",
          "it's not just", "not only", "dive into", "deep dive", "ever-evolving", "crucial", "pivotal", "harness",
          "supercharge", "look no further", "when it comes to", "—"]
MACHINE_PAGES = {"austin-office-floors": ("Austin Office Floors", "/machines/austin-office-floors"),
                 "la-office-floors": ("LA Office Floors", "/machines/la-office-floors"),
                 "tx-new-bars": ("Texas New Bars & Restaurants", "/machines/tx-new-bars"),
                 "sec-new-funding": ("New Funding Rounds", "/machines/sec-new-funding")}


# ---------- registry ----------
def registry():
    return json.loads(REG.read_text()) if REG.exists() else []


def save_registry(r):
    STATE.mkdir(parents=True, exist_ok=True)
    REG.write_text(json.dumps(sorted(r, key=lambda p: p["date"], reverse=True), indent=2))


# ---------- gate ----------
NUM = re.compile(r"(?<![\w.])\$?(\d{1,3}(?:,\d{3})+|\d+(?:\.\d+)?)\s*([KkMm%])?(?![\w])")


def allowed_numbers(facts):
    vals = set()

    def walk(x):
        if isinstance(x, bool):
            return
        if isinstance(x, (int, float)):
            vals.add(float(x)); vals.add(abs(float(x)))
            if abs(x) >= 1000:
                vals.add(float(round(x / 1000)))
                vals.add(round(x / 1e6, 1)); vals.add(round(x / 1e6, 2))
        elif isinstance(x, str):
            for m in re.finditer(r"\d+(?:\.\d+)?", x.replace(",", "")):
                vals.add(float(m.group()))
            if re.fullmatch(r"\d{4}-\d{2}-\d{2}", x):
                y, mo, d = x.split("-"); vals.update({float(y), float(int(mo)), float(int(d))})
        elif isinstance(x, dict):
            [walk(v) for v in x.values()]
        elif isinstance(x, list):
            [walk(v) for v in x]
    walk(facts)
    return vals


def numbers_in(text):
    out = []
    for m in NUM.finditer(text):
        n = float(m.group(1).replace(",", ""))
        out.append((m.group(0).strip(), n, (m.group(2) or "").upper()))
    return out


def post_text(post):
    parts = [post["title"], post.get("description", ""), post["answer"]]
    for s in post["sections"]:
        parts.append(s["heading"]); parts += s["body"]
    return "\n".join(parts)


def sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n", text) if len(s.split()) >= 6]


def shingles(s, n=4):
    w = re.findall(r"[a-z0-9]+", s.lower())
    return {" ".join(w[i:i + n]) for i in range(max(0, len(w) - n + 1))}


def gate(post):
    problems = []
    facts = json.loads((REPO / post["facts"]).read_text())
    if post["machine"] not in CONFIG["live_machines"]:
        problems.append(f"machine {post['machine']} is not live")
    if facts["machine"] != post["machine"]:
        problems.append("facts file is for a different machine")
    text = post_text(post)
    allowed = allowed_numbers(facts)
    specific = set()
    for raw, n, unit in numbers_in(text):
        cands = {n}
        if unit == "K": cands.add(n)          # 410K -> 410 (thousands) is in allowed
        if unit == "M": cands.add(round(n, 1)); cands.add(round(n, 2))
        if n <= 12 and unit != "%":           # small counts ("3 floors", "5 rows") are fine
            continue
        if not cands & allowed:
            problems.append(f"number not in facts: {raw}")
        else:
            specific.add(n)
    if len(specific) < CONFIG["min_specific_figures"]:
        problems.append(f"only {len(specific)} post-specific figures (need {CONFIG['min_specific_figures']})")
    low = text.lower()
    for b in BANNED:
        if b in low:
            problems.append(f"banned phrase: {b!r}")
    names_file = STATE / "raw" / post["machine"] / "names.json"
    if names_file.exists():
        for name in json.loads(names_file.read_text()):
            if len(name.split()) >= 2 and not re.search(r"\(|\d", name) and name.lower() in low:
                problems.append(f"names a private person: {name}")
    # near-duplicate check against earlier published or drafted posts
    old = []
    for p in registry():
        if p["slug"] == post["slug"]:
            continue
        src = STATE / "posts" / f"{p['slug']}.json"
        if src.exists():
            old += [shingles(s) for s in sentences(post_text(json.loads(src.read_text())))]
    new = sentences(text)
    if new and old:
        dup = sum(1 for s in new if any(len(shingles(s) & o) / max(1, len(shingles(s) | o)) >= 0.5 for o in old))
        if dup / len(new) > CONFIG["max_duplicate_sentence_share"]:
            problems.append(f"{dup}/{len(new)} sentences repeat earlier posts")
    if any(p["slug"] == post["slug"] and p["status"] == "published" for p in registry()):
        problems.append("slug already published")
    words = len(text.split())
    if words < CONFIG["min_words"]:
        problems.append(f"too short ({words} words)")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", post["slug"]):
        problems.append("bad slug")
    return problems, facts


# ---------- rendering ----------
HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Tailored Reach</title>
<meta name="description" content="{desc}">
{robots}<link rel="canonical" href="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://tailoredreach.com/og.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%230d0f0e'/%3E%3Ccircle cx='16' cy='16' r='6' fill='%23ff6a1f'/%3E%3C/svg%3E">
<link rel="stylesheet" href="/styles.css">
{jsonld}
</head>
<body>
<nav id="nav" class="scrolled"><div class="wrap">
  <a href="/" class="logo"><i></i>Tailored Reach</a>
  <div class="nav-links"><a href="/#machines">Machines</a><a href="/blog">Lead gen guides</a><a href="/#pricing">Pricing</a><a href="/#faq">FAQ</a></div>
  <a href="/#start" class="btn btn-p">Get a machine</a>
</div></nav>
"""
FOOT = """<footer><div class="wrap">
  <a href="/" class="logo" style="font-size:16px"><i></i>Tailored Reach</a>
  <span>Lead machines built on public records.</span>
  <a href="mailto:{email}">{email}</a>
  <span>© {year} Tailored Reach</span>
</div></footer>
</body>
</html>
"""


def ld(obj):
    return f'<script type="application/ld+json">{json.dumps(obj, separators=(",", ":"))}</script>'


def crumbs(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + u} for i, (n, u) in enumerate(items)]}


def stats_table(w, city):
    if "rows" in w:  # non-permit machines precompute their own rows in pull.py
        body = "".join(f"<tr><td>{e(a)}</td><td class='num'>{e(fmt(b))}</td></tr>" for a, b in w["rows"])
        return (f"<div class='table' style='margin:34px 0'><div class='t-head'><b>{e(city)}, {e(w['from'])} to {e(w['to'])}</b>"
                f"<span class='mono'>computed from the public file</span></div><table><tbody>{body}</tbody></table></div>")
    rows = [("Permits", fmt(w["permits"]))]
    if w["total_sqft"]:
        rows += [("Total sq ft", fmt(w["total_sqft"])), ("Median sq ft", fmt(w["median_sqft"]))]
    rows += [("Buildings", fmt(w["buildings"])), ("Buildings with several floors under way", fmt(w["multi_floor_buildings"]))]
    if "total_valuation" in w:
        rows.append(("Total permit value", "$" + fmt(w["total_valuation"])))
        rows.append(("Still in plan check", fmt(w["plan_check"])))
    if w["top_contractors"]:
        rows.append(("Most active contractors", ", ".join(f"{e(g)} ({n})" for g, n in w["top_contractors"][:3])))
    body = "".join(f"<tr><td>{a}</td><td class='num'>{b}</td></tr>" for a, b in rows)
    return (f"<div class='table' style='margin:34px 0'><div class='t-head'><b>{e(city)}, {e(w['from'])} to {e(w['to'])}</b>"
            f"<span class='mono'>computed from the city file</span></div><table><tbody>{body}</tbody></table></div>")


def samples_table(facts):
    if "sample_cols" in facts:
        head = "".join(f"<th>{e(c)}</th>" for c in facts["sample_cols"]) + "<th>Contact</th>"
        rows = "".join("<tr>" + "".join(f"<td>{e(c)}</td>" for c in s["cells"]) + "<td class='masked'>on file</td></tr>" for s in facts["samples"][:5])
        return (f"<div class='table' style='margin:34px 0'><div class='t-head'><b>{e(facts.get('samples_title', 'From the current pull'))}</b><span class='mono'>5 of {fmt(facts['pipeline']['kept'])}</span></div>"
                f"<table><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table>"
                f"<div class='t-foot'><span>Contacts masked on the public site</span><span>Full list goes to subscribers</span></div></div>")
    rows = "".join(f"<tr><td>{e(s['address'])}<span class='sub'>{'Floor ' + e(s['floor']) + ' · ' if s['floor'] else ''}{e(s['date'])}</span></td>"
                   f"<td class='num hide-sm'>{fmt(s['sqft']) if s['sqft'] else '$' + fmt(s.get('valuation', 0))}</td><td>{e(s['contractor'] or 'GC not in city file')}</td><td class='masked'>on file</td></tr>"
                   for s in facts["samples"][:5])
    return (f"<div class='table' style='margin:34px 0'><div class='t-head'><b>Largest jobs in the current pull</b><span class='mono'>5 of {fmt(facts['pipeline']['kept'])}</span></div>"
            f"<table><thead><tr><th>Address</th><th class='hide-sm'>Size</th><th>Contractor</th><th>Contact</th></tr></thead><tbody>{rows}</tbody></table>"
            f"<div class='t-foot'><span>Contacts masked on the public site</span><span>Full list goes to subscribers</span></div></div>")


def related(post, reg):
    same = [p for p in reg if p["status"] == "published" and p["slug"] != post["slug"]
            and (p["machine"] == post["machine"] or (post.get("trade") and p.get("trade") == post.get("trade")))][:3]
    if not same:
        return ""
    return "<div class='pv-cols' style='grid-template-columns:1fr'><div><span class='mono'>More lead gen guides</span><ul class='pv-list'>" + \
        "".join(f"<li><a href='/blog/{e(p['slug'])}'>{e(p['title'])}</a></li>" for p in same) + "</ul></div></div>"


def render_post(post, facts, status, reg):
    url = f"{BASE}/blog/{post['slug']}"
    mname, mpath = MACHINE_PAGES[post["machine"]]
    w = facts[post.get("table", "last_7_days")]
    published = post.get("date", facts["run_date"])
    jsonld = ld({"@context": "https://schema.org", "@type": "BlogPosting", "headline": post["title"],
                 "description": post["description"], "datePublished": published, "dateModified": dt.date.today().isoformat(),
                 "author": {"@type": "Organization", "name": "Tailored Reach", "url": BASE},
                 "publisher": {"@type": "Organization", "name": "Tailored Reach", "url": BASE},
                 "mainEntityOfPage": url, "image": f"{BASE}/og.png"}) + "\n" + \
        ld(crumbs([("Home", "/"), ("Lead gen guides", "/blog"), (post["title"], f"/blog/{post['slug']}")]))
    robots = '<meta name="robots" content="noindex">\n' if status != "published" else ""
    sections = "".join(f"<h2>{e(s['heading'])}</h2>" + "".join(f"<p>{e(p)}</p>" for p in s["body"]) for s in post["sections"])
    src_name, src_url = facts["source"]
    body = f"""
<article class="post"><div class="wrap narrow">
  <a href="/blog" class="mono back">← Lead gen guides</a>
  <div class="pv-meta"><span class="st live">{e(facts['city'])}</span><span class="mono">{e(published)}</span></div>
  <h1>{e(post['title'])}</h1>
  <p class="answer">{e(post['answer'])}</p>
  {stats_table(w, facts['city'])}
  {sections}
  {samples_table(facts) if post.get('show_samples', True) else ''}
  <div class="method"><span class="mono">Source and method</span>
    <p>Numbers come from <a href="{e(src_url)}" target="_blank" rel="noopener">{e(src_name)}</a>, pulled {e(facts['run_date'])}. The {e(mname)} machine read {fmt(facts['pipeline']['read'])} records and kept {fmt(facts['pipeline']['kept'])} {e(facts['record'])}{(': ' + e(facts['method'])) if facts.get('method') else ' after dropping roofs, signs, finished jobs and public owners.'} Contacts are masked here.</p></div>
  <div class="final-box cta-row" style="margin-top:44px"><div><h2 style="font-size:30px">{e(facts['cta'][0]) if facts.get('cta') else 'Get the full ' + e(facts['city']) + ' list'}</h2><p class="lede" style="margin-top:10px">{e(facts['cta'][1]) if facts.get('cta') else "Every job with the contractor's company, contact and phone, delivered daily."}</p></div>
    <a href="{e(mpath)}" class="btn btn-p">See the {e(mname)} machine →</a></div>
  {related(post, reg)}
</div></article>
"""
    page = HEAD.format(title=e(post["title"]), desc=e(post["description"]), robots=robots, url=url, jsonld=jsonld) + body + \
        FOOT.format(email=CONFIG["contact_email"], year=dt.date.today().year)
    d = SITE / "blog" / post["slug"]; d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(page)


def render_index(reg):
    live = [p for p in reg if p["status"] == "published"]
    items = "".join(f"<a class='m' href='/blog/{e(p['slug'])}'><div class='m-top'><span class='st live'>{e(p['city'])}</span><span class='city'>{e(p['date'])}</span></div>"
                    f"<h3>{e(p['title'])}</h3><p>{e(p['description'])}</p></a>" for p in live)
    logs = "".join(f"<li><a href='/blog/log/{e(m)}'>{e(MACHINE_PAGES[m][0])}: {e(LOG_LABELS.get(m, ('daily permit log',))[0])}</a></li>" for m in CONFIG["live_machines"]
                   if (SITE / "blog" / "log" / m / "index.html").exists())
    jsonld = ld(crumbs([("Home", "/"), ("Lead gen guides", "/blog")]))
    body = f"""<section class="pv"><div class="wrap">
  <span class="mono" style="color:var(--sig)">Lead gen guides</span>
  <h1>Lead gen guides by trade and city</h1>
  <p class="lede">Where commercial jobs show up before anyone advertises them, and who to call. Every guide is built on this month's public permit data.</p>
  {f"<ul class='pv-list' style='margin-top:24px'>{logs}</ul>" if logs else ""}
  <div class="machines" style="margin-top:44px">{items or "<p class='lede'>First reports are on the way.</p>"}</div>
</div></section>
"""
    (SITE / "blog").mkdir(parents=True, exist_ok=True)
    (SITE / "blog" / "index.html").write_text(
        HEAD.format(title="Lead gen guides", desc="Lead gen guides for commercial trades in Austin and Los Angeles, built on live public permit data.",
                    robots="", url=f"{BASE}/blog", jsonld=jsonld) + body + FOOT.format(email=CONFIG["contact_email"], year=dt.date.today().year))


LOG_LABELS = {  # title word, intro, columns
    "tx-new-bars": ("new license log", "One line a day from the TABC file: new bar, restaurant and store applications, the mix, the newest one and the rolling 30-day count.",
                    ["Date", "New applications", "Mix", "Newest", "Last 30 days"]),
    "sec-new-funding": ("new funding log", "One line a day from SEC EDGAR: operating companies that filed a new Form D, how much they raised, the biggest raise and the rolling 30-day count.",
                        ["Date", "New filings", "Raised", "Biggest raise", "Last 30 days"]),
}


def render_log(machine):
    entries = json.loads((STATE / "log" / f"{machine}.json").read_text())
    mname, mpath = MACHINE_PAGES[machine]
    word, intro, cols = LOG_LABELS.get(machine, ("daily permit log", None, None))
    rows = "".join(f"<tr><td>{e(x['date'])}</td><td class='num'>{fmt(x['new'])}</td><td class='num hide-sm'>{fmt(x['new_sqft'])}</td>"
                   f"<td>{e(x['largest'] or '—')}</td><td class='num'>{fmt(x['last_30'])}</td></tr>" for x in entries[:90])
    url = f"{BASE}/blog/log/{machine}"
    jsonld = ld(crumbs([("Home", "/"), ("Lead gen guides", "/blog"), (f"{mname} log", f"/blog/log/{machine}")]))
    body = f"""<section class="pv"><div class="wrap">
  <a href="/blog" class="mono back">← Lead gen guides</a>
  <h1>{e(mname)}: {e(word)}</h1>
  <p class="lede">{e(intro) if intro else "One line a day from the city file. New qualifying permits, their square footage, the biggest new job and the rolling 30-day count."} Updated {e(entries[0]['date'] if entries else '')}.</p>
  <div class="table" style="margin-top:34px"><table><thead><tr>{"".join(f"<th{chr(32)+'class=hide-sm' if i == 2 else ''}>{e(c)}</th>" for i, c in enumerate(cols or ["Date", "New permits", "New sq ft", "Largest new job", "Last 30 days"]))}</tr></thead><tbody>{rows}</tbody></table></div>
  <p style="margin-top:28px"><a class="btn btn-p" href="{e(mpath)}">See the {e(mname)} machine →</a></p>
</div></section>
"""
    d = SITE / "blog" / "log" / machine; d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(HEAD.format(title=f"{mname} {word}", desc=f"{mname}: {word}, updated daily from the public file.",
                                              robots="", url=url, jsonld=jsonld) + body + FOOT.format(email=CONFIG["contact_email"], year=dt.date.today().year))


def reindex():
    reg = registry()
    for p in reg:  # refresh related links on every post
        src = STATE / "posts" / f"{p['slug']}.json"
        if src.exists():
            post = json.loads(src.read_text())
            render_post(post, json.loads((REPO / post["facts"]).read_text()), p["status"], reg)
    render_index(reg)
    sys.path.insert(0, str(SITE))
    import make_sitemap
    make_sitemap.main()


# ---------- commands ----------
def cmd_check(path):
    post = json.loads(Path(path).read_text())
    problems, _ = gate(post)
    print("PASS" if not problems else "FAIL\n- " + "\n- ".join(problems))
    return 1 if problems else 0


def cmd_save(path):
    post = json.loads(Path(path).read_text())
    problems, facts = gate(post)
    if problems:
        print("FAIL\n- " + "\n- ".join(problems)); return 1
    post.setdefault("date", facts["run_date"])
    today = [p for p in registry() if p["date"] == post["date"] and p["slug"] != post["slug"]]
    if len(today) >= CONFIG.get("max_posts_per_day", 1):
        print(f"FAIL\n- daily cap of {CONFIG.get('max_posts_per_day', 1)} posts reached"); return 1
    (STATE / "posts").mkdir(parents=True, exist_ok=True)
    (STATE / "posts" / f"{post['slug']}.json").write_text(json.dumps(post, indent=2))
    reg = [p for p in registry() if p["slug"] != post["slug"]]
    status = "published" if CONFIG["mode"] == "publish" else "draft"
    reg.append({"slug": post["slug"], "title": post["title"], "description": post["description"], "date": post["date"],
                "machine": post["machine"], "city": facts["city"], "type": post["type"], "trade": post.get("trade"), "status": status})
    save_registry(reg)
    reindex()
    print(f"SAVED {status}: site/blog/{post['slug']}/index.html")
    return 0


def cmd_log(path):
    facts = json.loads(Path(path).read_text())
    m = facts["machine"]
    f = STATE / "log" / f"{m}.json"; f.parent.mkdir(parents=True, exist_ok=True)
    entries = json.loads(f.read_text()) if f.exists() else []
    y = facts["new_yesterday"]
    big = y.get("largest")
    if "log" in y:
        entry = {"date": facts["run_date"], "new": y["log"]["new"], "new_sqft": y["log"]["detail"], "largest": y["log"]["largest"],
                 "last_30": facts["last_30_days"]["count"]}
    else:
      entry = {"date": facts["run_date"], "new": y["permits"], "new_sqft": y["total_sqft"],
             "largest": (f"{big['address']} (" + (f"{fmt(big['sqft'])} sq ft" if big['sqft'] else f"${fmt(big.get('valuation', 0))}")
                + (f", {big['contractor']})" if big['contractor'] else ")")) if big and y["permits"] else "",
               "last_30": facts["last_30_days"]["permits"]}
    entries = [x for x in entries if x["date"] != entry["date"]]
    entries.insert(0, entry)
    f.write_text(json.dumps(entries, indent=2))
    render_log(m)
    reindex()
    print(f"LOGGED {m} {entry}")
    return 0


def cmd_approve(slug):
    reg = registry()
    hit = [p for p in reg if p["slug"] == slug]
    if not hit:
        print("no such post"); return 1
    hit[0]["status"] = "published"
    save_registry(reg); reindex()
    print(f"PUBLISHED {slug}")
    return 0


# ---------- cross-posting ----------
XDIR = STATE / "crosspost"


def check_social(post, text):
    """Same honesty rules as the gate, for the LinkedIn version of a post."""
    problems = []
    facts = json.loads((REPO / post["facts"]).read_text())
    allowed = allowed_numbers(facts)
    for raw, n, unit in numbers_in(text):
        if n <= 12 and unit != "%":
            continue
        if not ({n, round(n, 1), round(n, 2)} & allowed):
            problems.append(f"number not in facts: {raw}")
    low = text.lower()
    problems += [f"banned phrase: {b!r}" for b in BANNED if b in low]
    names_file = STATE / "raw" / post["machine"] / "names.json"
    if names_file.exists():
        for name in json.loads(names_file.read_text()):
            if len(name.split()) >= 2 and not re.search(r"\(|\d", name) and name.lower() in low:
                problems.append(f"names a private person: {name}")
    url = f"{BASE}/blog/{post['slug']}"
    if url not in text:
        problems.append(f"missing the post link {url}")
    if len(text) > 2800:
        problems.append(f"too long for LinkedIn ({len(text)} chars, max 2800)")
    if len(text.split("\n")[0]) > 140:
        problems.append("first line over 140 chars (LinkedIn cuts it off)")
    return problems


def render_share():
    """Unlisted, noindex page the owner (or their assistant) copies cross-posts from."""
    reg = {p["slug"]: p for p in registry()}
    rows = []
    for f in sorted(XDIR.glob("*.json"), key=lambda f: json.loads(f.read_text())["date"], reverse=True):
        x = json.loads(f.read_text()); post = reg.get(x["slug"])
        if not post or post["status"] != "published":
            continue
        url = f"{BASE}/blog/{x['slug']}"
        rows.append(f"""<div class="method" style="margin-top:28px"><span class="mono">{e(x['date'])}</span>
<h3 style="margin:6px 0 12px">{e(post['title'])}</h3>
<p><b>LinkedIn</b> (post from the Tailored Reach company page):</p>
<pre style="white-space:pre-wrap;font:inherit;background:rgba(255,255,255,.04);padding:14px;border-radius:8px">{e(x['linkedin'])}</pre>
<p><b>Medium</b>: open <a href="https://medium.com/p/import">medium.com/p/import</a>, paste <code>{e(url)}</code>, click Import, then Publish. Medium links back to the original, so Google credits tailoredreach.com.</p></div>""")
    body = f"""<section class="pv"><div class="wrap narrow">
<span class="mono" style="color:var(--sig)">Share queue</span><h1>Cross-posts ready to share</h1>
<p class="lede">Newest first. Each one is already checked against the city data.</p>
{''.join(rows) or "<p class='lede'>Nothing queued yet.</p>"}
</div></section>
"""
    d = SITE / "blog" / "share"; d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(HEAD.format(title="Share queue", desc="Cross-post queue", robots="<meta name=\"robots\" content=\"noindex,nofollow\">\n",
                                              url=f"{BASE}/blog/share", jsonld="") + body + FOOT.format(email=CONFIG["contact_email"], year=dt.date.today().year))


def cmd_crosspost(slug):
    """publish.py crosspost <slug> <linkedin.txt>"""
    hit = [p for p in registry() if p["slug"] == slug]
    if not hit:
        print("no such post"); return 1
    post = json.loads((STATE / "posts" / f"{slug}.json").read_text())
    text = Path(sys.argv[3]).read_text().strip()
    problems = check_social(post, text)
    if problems:
        print("FAIL"); [print(" -", p) for p in problems]; return 1
    XDIR.mkdir(parents=True, exist_ok=True)
    (XDIR / f"{slug}.json").write_text(json.dumps({"slug": slug, "date": post.get("date"), "linkedin": text}, indent=2))
    render_share()
    print(f"QUEUED {slug} -> {BASE}/blog/share")
    return 0


if __name__ == "__main__":
    cmd, arg = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else None)
    sys.exit({"check": cmd_check, "save": cmd_save, "log": cmd_log, "approve": cmd_approve, "crosspost": cmd_crosspost,
              "reindex": lambda _: (reindex(), 0)[1]}[cmd](arg))
