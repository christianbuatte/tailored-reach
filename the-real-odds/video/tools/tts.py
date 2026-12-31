"""Generate per-beat narration with ElevenLabs (word timing included).
Usage: python3 tools/tts.py [voice_id] [model]
Reads the API key from /root/.secrets/eleven (never stored in the repo).
Writes public/audio/bNN.mp3 + public/audio/manifest.json {i: {file, dur}}.
Skips beats that already exist, so it can be re-run after a failure."""
import json, base64, sys, os, subprocess, urllib.request, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VOICE = sys.argv[1] if len(sys.argv) > 1 else 'iP95p4xoKVk53GoZ742B'  # Chris
MODEL = sys.argv[2] if len(sys.argv) > 2 else 'eleven_v4'
def _key(env, path):
    """Env var first, then the old secrets file, else a placeholder the network proxy replaces."""
    import os
    if os.environ.get(env): return os.environ[env].strip()
    if os.path.exists(path): return open(path).read().strip()
    return 'proxy-injected'
KEY = _key('ELEVENLABS_API_KEY', '/root/.secrets/eleven')
beats = json.load(open(os.path.join(ROOT, os.environ.get('BEATS', 'tools/beats.json'))))
AUD = os.environ.get('AUDIO_DIR', 'audio'); out = os.path.join(ROOT, 'public', AUD); os.makedirs(out, exist_ok=True)
mpath = os.path.join(out, 'manifest.json')
man = json.load(open(mpath)) if os.path.exists(mpath) else {}
for i, text in enumerate(beats):
    f = f'b{i:02d}.mp3'
    if str(i) in man and os.path.exists(os.path.join(out, f)): continue
    body = {'text': text, 'model_id': MODEL,
            'previous_text': beats[i - 1] if i else None, 'next_text': beats[i + 1] if i + 1 < len(beats) else None}
    req = urllib.request.Request(f'https://api.elevenlabs.io/v1/text-to-speech/{VOICE}/with-timestamps?output_format=mp3_44100_128',
                                 data=json.dumps(body).encode(), headers={'xi-api-key': KEY, 'Content-Type': 'application/json'})
    for attempt in range(4):
        try:
            d = json.load(urllib.request.urlopen(req, timeout=120)); break
        except Exception as e:
            print('retry', i, e); time.sleep(2 ** attempt)
    else:
        sys.exit(f'failed on beat {i}')
    open(os.path.join(out, f), 'wb').write(base64.b64decode(d['audio_base64']))
    dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', os.path.join(out, f)]))
    man[str(i)] = {'file': f'{AUD}/{f}', 'dur': round(dur, 3), 'chars': len(text)}
    json.dump(man, open(mpath, 'w'), indent=0)
    print(i, round(dur, 2), text[:60])
print('total', round(sum(v['dur'] for v in man.values()) / 60, 2), 'min')
