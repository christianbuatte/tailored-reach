"""Generate one image with Gemini. Usage:
python3 tools/gemini_img.py OUT.png "prompt" [ref1.png ref2.png ...] [--ratio 16:9] [--model gemini-3-pro-image]
Key read from /root/.secrets/gemini (never stored in the repo)."""
import sys, json, base64, urllib.request, mimetypes, time
args = sys.argv[1:]
ratio = '16:9'; model = 'gemini-3.1-flash-image'
if '--ratio' in args: i = args.index('--ratio'); ratio = args[i + 1]; del args[i:i + 2]
if '--model' in args: i = args.index('--model'); model = args[i + 1]; del args[i:i + 2]
out, prompt, refs = args[0], args[1], args[2:]
def _key(env, path):
    """Env var first, then the old secrets file, else a placeholder the network proxy replaces."""
    import os
    if os.environ.get(env): return os.environ[env].strip()
    if os.path.exists(path): return open(path).read().strip()
    return 'proxy-injected'
KEY = _key('GEMINI_API_KEY', '/root/.secrets/gemini')
parts = [{'text': prompt}]
for r in refs:
    parts.append({'inline_data': {'mime_type': mimetypes.guess_type(r)[0] or 'image/png', 'data': base64.b64encode(open(r, 'rb').read()).decode()}})
body = {'contents': [{'parts': parts}], 'generationConfig': {'responseModalities': ['IMAGE'], 'imageConfig': {'aspectRatio': ratio}}}
req = urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent',
                             data=json.dumps(body).encode(), headers={'x-goog-api-key': KEY, 'Content-Type': 'application/json'})
d = None
for attempt in range(4):
    try:
        d = json.load(urllib.request.urlopen(req, timeout=180)); break
    except urllib.error.HTTPError as e:
        msg = e.read().decode()[:400]; print('HTTP', e.code, msg)
        if e.code in (429, 500, 503): time.sleep(5 * (attempt + 1)); continue
        sys.exit(1)
if d is None: sys.exit('gave up after retries')
import os
u = d.get('usageMetadata', {})
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'image_usage.jsonl'), 'a') as fh:
    fh.write(json.dumps({'t': time.time(), 'model': model, 'out': out, 'usage': u}) + '\n')
for c in d.get('candidates', []):
    for p in c.get('content', {}).get('parts', []):
        if 'inlineData' in p:
            open(out, 'wb').write(base64.b64decode(p['inlineData']['data'])); print('saved', out); sys.exit(0)
print('no image returned:', json.dumps(d)[:600]); sys.exit(1)
