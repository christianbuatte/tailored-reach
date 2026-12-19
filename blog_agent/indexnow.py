"""Tell Bing (which feeds ChatGPT search and Copilot), Yandex and other IndexNow engines about new or changed pages.

  python3 blog_agent/indexnow.py <url> [<url> ...]
  python3 blog_agent/indexnow.py --sitemap        # submit every URL in site/sitemap.xml

Run it after the deploy, so the pages are live when the engines fetch them.
"""
import json, os, re, ssl, sys, urllib.request, urllib.error
from pathlib import Path

KEY = "1263ef38458f67d977142272191ce3c9"
HOST = "tailoredreach.com"
SITE = Path(__file__).resolve().parent.parent / "site"
CA = "/root/.ccr/ca-bundle.crt"
CTX = ssl.create_default_context(cafile=CA) if os.path.exists(CA) else ssl.create_default_context()

urls = sys.argv[1:]
if urls == ["--sitemap"]:
    urls = re.findall(r"<loc>([^<]+)</loc>", (SITE / "sitemap.xml").read_text())
urls = [u.replace("://www.", "://") for u in urls]
body = {"host": HOST, "key": KEY, "keyLocation": f"https://{HOST}/{KEY}.txt", "urlList": urls}
req = urllib.request.Request("https://api.indexnow.org/indexnow", data=json.dumps(body).encode(),
                             headers={"Content-Type": "application/json; charset=utf-8"}, method="POST")
try:
    with urllib.request.urlopen(req, context=CTX, timeout=30) as r:
        print(f"IndexNow: HTTP {r.status} for {len(urls)} URL(s)")
except urllib.error.HTTPError as e:
    print(f"IndexNow: HTTP {e.code} {e.read()[:200]!r}"); sys.exit(1)
