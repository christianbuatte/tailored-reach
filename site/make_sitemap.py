"""Rebuild site/sitemap.xml from every index.html under site/, skipping noindex pages.

lastmod is the newest date found in the page's JSON-LD dateModified, else the file's commit-free mtime date.
"""
import datetime as dt, re
from pathlib import Path

SITE = Path(__file__).resolve().parent
BASE = "https://tailoredreach.com"


def main():
    urls = []
    for f in sorted(SITE.rglob("index.html")):
        html = f.read_text()
        if 'name="robots" content="noindex"' in html:
            continue
        rel = f.parent.relative_to(SITE).as_posix()
        path = "/" if rel == "." else f"/{rel}"
        m = re.search(r'"dateModified":"(\d{4}-\d{2}-\d{2})"', html)
        mod = m.group(1) if m else dt.date.fromtimestamp(f.stat().st_mtime).isoformat()
        urls.append((path, mod))
    (SITE / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{BASE}{p}</loc><lastmod>{d}</lastmod></url>\n" for p, d in urls) + "</urlset>\n")
    return len(urls)


if __name__ == "__main__":
    print(main(), "urls")
