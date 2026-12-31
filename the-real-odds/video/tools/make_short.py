"""Cut a vertical Short from a rendered episode.
python3 tools/make_short.py SRC.mp4 OUT.mp4 "TOP LINE 1|TOP LINE 2" 0-14.08 116.33-123.24 ...
Segments are pre-cut one at a time (keeps memory low), joined, then laid out
as a 16:9 panel over a blurred copy, with a title on top and a footer."""
import os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

src, out, title, *segs = sys.argv[1:]
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts', 'ArchivoBlack-Regular.ttf')
tmp = tempfile.mkdtemp()
E = ['-c:v', 'libx264', '-preset', 'fast', '-crf', '18', '-r', '30', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000']
parts = []
for i, s in enumerate(segs):
    a, b = map(float, s.split('-'))
    p = os.path.join(tmp, f'p{i}.mp4')
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', str(a), '-i', src, '-t', str(b - a),
                    '-af', f'afade=t=in:d=0.04,afade=t=out:st={b - a - 0.08:.3f}:d=0.08'] + E + [p], check=True)
    parts.append(p)
lst = os.path.join(tmp, 'l.txt')
open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
joined = os.path.join(tmp, 'j.mp4')
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', joined], check=True)

im = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
lines = title.split('|'); y = 330
for l in lines:
    s = 70
    while True:
        f = ImageFont.truetype(F, s)
        if d.textlength(l, font=f) <= 1000: break
        s -= 2
    w = d.textlength(l, font=f); d.text(((1080 - w) / 2, y), l, font=f, fill='white', stroke_width=7, stroke_fill='black'); y += s + 18
f2 = ImageFont.truetype(F, 40); l = 'FULL VIDEO ON THE CHANNEL'; w = d.textlength(l, font=f2)
d.text(((1080 - w) / 2, 1500), l, font=f2, fill=(255, 214, 0), stroke_width=5, stroke_fill='black')
ov = os.path.join(tmp, 'ov.png'); im.save(ov)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', joined, '-i', ov, '-filter_complex',
                '[0:v]split[x][y];[x]scale=-2:1920,crop=1080:1920,boxblur=30:3,eq=brightness=-0.15[bg];[y]scale=1080:-2[fg];'
                '[bg][fg]overlay=0:(H-h)/2[m];[m][1:v]overlay=0:0[o]', '-map', '[o]', '-map', '0:a'] + E + [out], check=True)
print(out, subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', out]).decode().strip())
