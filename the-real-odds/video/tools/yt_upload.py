"""YouTube uploader (official Data API v3). Credentials never live in the repo.

One-time setup:
  1. Save the Google OAuth client JSON (Desktop app) to /root/.secrets/yt_client.json
  2. python3 tools/yt_upload.py auth          -> prints a sign-in link
     Open it, approve, then copy the address bar URL (it fails to load; that's expected)
  3. python3 tools/yt_upload.py code 'PASTED_URL'   -> saves /root/.secrets/yt_token.json

Upload:
  python3 tools/yt_upload.py upload VIDEO.mp4 meta.json
  meta.json: {"title", "description", "tags": [], "privacy": "public|private|unlisted",
              "publishAt": "2026-12-18T19:00:00Z" (optional, needs privacy private),
              "thumbnail": "thumb.jpg" (optional), "madeForKids": false}
Check:
  python3 tools/yt_upload.py whoami
"""
import json, os, sys, urllib.parse, urllib.request

SEC = '/root/.secrets'
CLIENT = f'{SEC}/yt_client.json'
TOKEN = f'{SEC}/yt_token.json'
SCOPES = 'https://www.googleapis.com/auth/youtube.upload https://www.googleapis.com/auth/youtube https://www.googleapis.com/auth/yt-analytics.readonly'
REDIRECT = 'http://localhost'


def client():
    if os.environ.get('YT_CLIENT_ID'):
        return {'client_id': os.environ['YT_CLIENT_ID'], 'client_secret': os.environ['YT_CLIENT_SECRET']}
    c = json.load(open(CLIENT))
    return c.get('installed') or c.get('web')


def refresh_token():
    if os.environ.get('YT_REFRESH_TOKEN'): return os.environ['YT_REFRESH_TOKEN'].strip()
    return json.load(open(TOKEN))['refresh_token']


def post_form(url, data):
    req = urllib.request.Request(url, data=urllib.parse.urlencode(data).encode())
    try:
        return json.load(urllib.request.urlopen(req, timeout=60))
    except urllib.error.HTTPError as e:
        sys.exit(f'HTTP {e.code}: {e.read().decode()[:500]}')


def access_token():
    c = client()
    r = post_form('https://oauth2.googleapis.com/token', {
        'client_id': c['client_id'], 'client_secret': c['client_secret'],
        'refresh_token': refresh_token(), 'grant_type': 'refresh_token'})
    return r['access_token']


def api(method, url, body=None, headers=None, raw=None):
    h = {'Authorization': 'Bearer ' + access_token()}
    h.update(headers or {})
    data = raw if raw is not None else (json.dumps(body).encode() if body is not None else None)
    if body is not None:
        h['Content-Type'] = 'application/json'
    req = urllib.request.Request(url, data=data, headers=h, method=method)
    try:
        resp = urllib.request.urlopen(req, timeout=600)
        return resp, resp.read()
    except urllib.error.HTTPError as e:
        sys.exit(f'HTTP {e.code}: {e.read().decode()[:800]}')


def cmd_auth():
    c = client()
    q = urllib.parse.urlencode({'client_id': c['client_id'], 'redirect_uri': REDIRECT, 'response_type': 'code',
                                'scope': SCOPES, 'access_type': 'offline', 'prompt': 'consent'})
    print('https://accounts.google.com/o/oauth2/v2/auth?' + q)


def cmd_code(pasted):
    code = urllib.parse.parse_qs(urllib.parse.urlparse(pasted).query).get('code', [pasted])[0]
    c = client()
    r = post_form('https://oauth2.googleapis.com/token', {
        'client_id': c['client_id'], 'client_secret': c['client_secret'], 'code': code,
        'redirect_uri': REDIRECT, 'grant_type': 'authorization_code'})
    if 'refresh_token' not in r:
        sys.exit('No refresh token returned. Run auth again.')
    os.makedirs(SEC, exist_ok=True)
    fd = os.open(TOKEN, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    os.write(fd, json.dumps({'refresh_token': r['refresh_token']}).encode())
    os.close(fd)
    print('saved token')


def cmd_whoami():
    _, b = api('GET', 'https://www.googleapis.com/youtube/v3/channels?part=snippet,statistics&mine=true')
    for ch in json.loads(b).get('items', []):
        print(ch['snippet']['title'], ch['statistics'])


def cmd_upload(video, meta_path):
    m = json.load(open(meta_path))
    status = {'privacyStatus': m.get('privacy', 'private'), 'selfDeclaredMadeForKids': m.get('madeForKids', False)}
    if m.get('publishAt'):
        status['privacyStatus'] = 'private'
        status['publishAt'] = m['publishAt']
    body = {'snippet': {'title': m['title'], 'description': m.get('description', ''),
                        'tags': m.get('tags', []), 'categoryId': m.get('categoryId', '27')},
            'status': status}
    size = os.path.getsize(video)
    resp, _ = api('POST', 'https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status',
                  body=body, headers={'X-Upload-Content-Type': 'video/mp4', 'X-Upload-Content-Length': str(size)})
    loc = resp.headers['Location']
    _, b = api('PUT', loc, raw=open(video, 'rb').read(), headers={'Content-Type': 'video/mp4'})
    v = json.loads(b)
    print('uploaded', v['id'], v['status'])
    if m.get('thumbnail'):
        th = os.path.join(os.path.dirname(os.path.abspath(meta_path)), m['thumbnail']) if not os.path.isabs(m['thumbnail']) else m['thumbnail']
        api('POST', f'https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={v["id"]}',
            raw=open(th, 'rb').read(), headers={'Content-Type': 'image/jpeg'})
        print('thumbnail set')
    print('https://youtu.be/' + v['id'])


if __name__ == '__main__':
    a = sys.argv[1:]
    {'auth': cmd_auth, 'code': cmd_code, 'whoami': cmd_whoami, 'upload': cmd_upload}[a[0]](*a[1:])
