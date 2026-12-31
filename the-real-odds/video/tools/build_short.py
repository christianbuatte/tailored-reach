"""Build an original vertical Short from beats (one image + one line each).
python3 tools/build_short.py spec.json OUT.mp4
spec: {"title": "LINE 1|LINE 2", "audio_dir": "public/audio_x", "speed": 1.12,
       "beats": [{"img": "public/art/g1.png", "call": "TEXT ON PANEL"}, ...]}
Audio files come from tools/tts.py (bNN.mp3, one per beat, same order)."""
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont, ImageFilter

spec, out = json.load(open(sys.argv[1])), sys.argv[2]
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts', 'ArchivoBlack-Regular.ttf'); tmp = tempfile.mkdtemp(); speed = spec.get('speed', 1.25)


def fit(d, text, size, maxw):
    while True:
        f = ImageFont.truetype(F, size)
        if d.textlength(text, font=f) <= maxw: return f, size
        size -= 2


def frame_overlay(call):
    im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im); y = 300
    for line in spec['title'].split('|'):
        f, s = fit(d, line, 70, 1000); w = d.textlength(line, font=f)
        d.text(((1080 - w) / 2, y), line, font=f, fill='white', stroke_width=7, stroke_fill='black'); y += s + 16
    if call:
        f, s = fit(d, call, 64, 1000); w = d.textlength(call, font=f)
        d.text(((1080 - w) / 2, 560), call, font=f, fill=(255, 214, 0), stroke_width=7, stroke_fill='black')
    f, s = fit(d, 'THE REAL ODDS', 38, 1000); w = d.textlength('THE REAL ODDS', font=f)
    d.text(((1080 - w) / 2, 1480), 'THE REAL ODDS', font=f, fill='white', stroke_width=4, stroke_fill='black')
    return im


segs = []
for i, b in enumerate(spec['beats']):
    a = os.path.join(spec['audio_dir'], f'b{i:02d}.mp3'); fa = os.path.join(tmp, f'a{i}.wav')
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', a, '-af', f'atempo={speed},apad=pad_dur=0.12', '-ar', '48000', fa], check=True)
    dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', fa]))
    src = Image.open(b['img']).convert('RGB')
    bg = src.resize((int(1920 * src.width / src.height), 1920)).crop((0, 0, 1080, 1920)) if False else None
    w0 = int(1920 * src.width / src.height); bg = src.resize((w0, 1920)); x0 = (w0 - 1080) // 2
    bg = bg.crop((x0, 0, x0 + 1080, 1920)).filter(ImageFilter.GaussianBlur(40)).point(lambda p: int(p * 0.8))
    bgp = os.path.join(tmp, f'bg{i}.png'); bg.save(bgp)
    pan = os.path.join(tmp, f'p{i}.png'); src.resize((1080, 608)).save(pan)
    ov = os.path.join(tmp, f'o{i}.png'); frame_overlay(b.get('call')).save(ov)
    n = int(dur * 30) + 1; seg = os.path.join(tmp, f's{i}.mp4')
    zoom = f"scale=1188:-2,zoompan=z='1+0.06*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s=1080x608:fps=30"
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-loop', '1', '-i', bgp, '-loop', '1', '-i', pan, '-i', ov, '-i', fa,
                    '-filter_complex', f'[1:v]{zoom}[z];[0:v][z]overlay=0:656[m];[m][2:v]overlay=0:0,format=yuv420p[v]',
                    '-map', '[v]', '-map', '3:a', '-t', f'{dur:.3f}', '-r', '30', '-c:v', 'libx264', '-preset', 'fast', '-crf', '19',
                    '-c:a', 'aac', '-b:a', '192k', seg], check=True)
    segs.append(seg)
lst = os.path.join(tmp, 'l.txt'); open(lst, 'w').write(''.join(f"file '{s}'\n" for s in segs))
joined = os.path.join(tmp, 'j.mp4')
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', joined], check=True)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', joined, '-c:v', 'copy', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000',
                '-c:a', 'aac', '-b:a', '192k', out], check=True)
print(out, subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', out]).decode().strip())
