"""Post queued LinkedIn cross-posts to the Tailored Reach company page through Blotato.

  python3 blog_agent/blotato.py accounts              # list connected accounts
  python3 blog_agent/blotato.py pages <accountId>     # list LinkedIn company pages
  python3 blog_agent/blotato.py post <slug>           # post one queued cross-post
  python3 blog_agent/blotato.py pending               # post every queued, unposted one

The API key is injected by the network proxy; the header value here is a placeholder.
Account and page ids live in config.json -> "blotato": {"account_id": ..., "page_id": ...}.
"""
import json, os, ssl, sys, time, urllib.request, urllib.error
from pathlib import Path

HERE = Path(__file__).resolve().parent
XDIR = HERE / "state" / "crosspost"
CONFIG = json.loads((HERE / "config.json").read_text())
API = "https://backend.blotato.com/v2"
CA = "/root/.ccr/ca-bundle.crt"
CTX = ssl.create_default_context(cafile=CA) if os.path.exists(CA) else ssl.create_default_context()


def call(method, path, body=None):
    req = urllib.request.Request(API + path, method=method,
                                 data=json.dumps(body).encode() if body is not None else None,
                                 headers={"blotato-api-key": "proxyinjected", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, context=CTX, timeout=60) as r:
            return json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e:
        raise SystemExit(f"Blotato {method} {path}: HTTP {e.code} {e.read()[:400]!r}")


def items(resp):
    return resp.get("items") or resp.get("data") or resp.get("accounts") or (resp if isinstance(resp, list) else [])


def post_one(slug):
    cfg = CONFIG.get("blotato") or {}
    if not cfg.get("account_id"):
        raise SystemExit("config.json has no blotato.account_id yet")
    f = XDIR / f"{slug}.json"
    x = json.loads(f.read_text())
    if x.get("linkedin_posted"):
        print(f"already posted {slug}: {x['linkedin_posted']}"); return
    target = {"targetType": "linkedin"}
    if cfg.get("page_id"):
        target["pageId"] = str(cfg["page_id"])
    resp = call("POST", "/posts", {"post": {"accountId": str(cfg["account_id"]),
                                            "content": {"text": x["linkedin"], "mediaUrls": [], "platform": "linkedin"},
                                            "target": target}})
    sid = resp.get("postSubmissionId") or resp.get("id")
    status, info = "submitted", resp
    for _ in range(24):  # up to ~2 minutes
        time.sleep(5)
        info = call("GET", f"/posts/{sid}")
        status = str(info.get("status", "")).lower()
        if status in ("published", "failed", "error"):
            break
    if status != "published":
        raise SystemExit(f"LinkedIn post for {slug} ended as {status!r}: {json.dumps(info)[:400]}")
    x["linkedin_posted"] = info.get("publicUrl") or info.get("url") or time.strftime("%Y-%m-%d")
    f.write_text(json.dumps(x, indent=2))
    print(f"POSTED {slug} -> {x['linkedin_posted']}")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "accounts":
        for a in items(call("GET", "/users/me/accounts")):
            print(a.get("id"), a.get("platform"), a.get("fullname") or a.get("username") or a.get("name"))
    elif cmd == "pages":
        for p in items(call("GET", f"/users/me/accounts/{sys.argv[2]}/subaccounts")):
            print(p.get("id"), p.get("name") or p.get("displayName"))
    elif cmd == "post":
        post_one(sys.argv[2])
    elif cmd == "pending":
        for f in sorted(XDIR.glob("*.json")):
            if not json.loads(f.read_text()).get("linkedin_posted"):
                post_one(f.stem)
