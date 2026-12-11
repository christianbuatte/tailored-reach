"""Voice the Austin video with ElevenLabs and mux it into the MP4.

Key, in order: $ELEVENLABS_API_KEY, then /root/.secrets/eleven. If neither
exists, a placeholder is sent, which works when the key is saved as a
network secret for api.elevenlabs.io (the proxy injects the real one).

Usage: python3 voiceover.py [voice_id] [model]
Default voice is Chris, the same voice as The Real Odds channel.
"""
import base64, json, os, subprocess, sys, time, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
VOICE = sys.argv[1] if len(sys.argv) > 1 else "iP95p4xoKVk53GoZ742B"  # Chris
MODEL = sys.argv[2] if len(sys.argv) > 2 else "eleven_v4"
KEY = os.environ.get("ELEVENLABS_API_KEY") or (open("/root/.secrets/eleven").read().strip() if os.path.exists("/root/.secrets/eleven") else "placeholder")

# (start seconds, slot end, line) matching scene.html
LINES = [
    (0.0, 3.0, "Furniture dealers in Austin: ninety-seven office floors are being built out right now."),
    (3.0, 6.2, "But the contractor's name and number for every one is sitting in a public city file."),
    (6.2, 14.0, "I built a machine that reads every permit Austin issues. Nine hundred nine since August. It throws out roofs, signs and warehouses. Ninety-seven office floors left. Fifty-one contractors to call."),
    (14.0, 18.0, "Here's the thing though. Nobody announces a floor build-out. The permit does."),
    (18.0, 26.0, "Take eleven-oh-three West twenty-fourth. Brand-new building. Seven floors, a hundred thirteen thousand square feet. O G H Development is building all of it."),
    (26.0, 33.0, "And it runs every morning, so you hear about the next floor the day the city signs off."),
    (33.0, 38.0, "Every office floor in Austin gets furniture. Somebody's going to sell it."),
    (38.0, 43.5, "Furniture dealers in Austin, comment floor and I'll send you this week's list."),
]
out = os.path.join(HERE, "vo"); os.makedirs(out, exist_ok=True)
texts = [l[2] for l in LINES]
parts = []
for i, (start, end, text) in enumerate(LINES):
    f = os.path.join(out, f"l{i:02d}.mp3")
    if not os.path.exists(f):
        body = {"text": text, "model_id": MODEL,
                "previous_text": texts[i - 1] if i else None, "next_text": texts[i + 1] if i + 1 < len(texts) else None}
        req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}?output_format=mp3_44100_128",
                                     data=json.dumps(body).encode(), headers={"xi-api-key": KEY, "Content-Type": "application/json"})
        for attempt in range(4):
            try:
                open(f, "wb").write(urllib.request.urlopen(req, timeout=120).read()); break
            except Exception as e:
                print("retry", i, e); time.sleep(2 ** attempt)
        else:
            sys.exit(f"failed on line {i}")
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))
    over = dur - (end - start)
    print(f"{i} {start:>5.1f}s  {dur:4.2f}s / slot {end-start:4.1f}s {'  OVER by %.2fs' % over if over > 0 else ''}")
    parts.append((start, f))

video = os.path.join(HERE, "austin_office_fitout.mp4")
final = os.path.join(HERE, "austin_office_fitout_vo.mp4")
inputs, filt = ["-i", video], []
for k, (start, f) in enumerate(parts, 1):
    inputs += ["-i", f]
    filt.append(f"[{k}:a]adelay={int(start*1000)}|{int(start*1000)}[a{k}]")
mix = "".join(f"[a{k}]" for k in range(1, len(parts) + 1)) + f"amix=inputs={len(parts)}:normalize=0[vo]"
subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", ";".join(filt + [mix]),
                       "-map", "0:v", "-map", "[vo]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", final])
print("wrote", final)
