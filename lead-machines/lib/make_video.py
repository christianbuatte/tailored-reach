"""Build a machine video from <machine>/video/cfg.json.

  python3 make_video.py <machine_dir> preview      -> stills contact sheet (no voice)
  python3 make_video.py <machine_dir> voiced       -> uses video/vo/l01..l08.mp3, syncs scenes, muxes
Output: <machine_dir>/video/<slug>.mp4 (voiced) and poster.jpg
"""
import json, os, subprocess, sys
LIB = os.path.dirname(os.path.abspath(__file__))
SLOTS = [0, 3.0, 6.2, 14.0, 18.0, 26.0, 33.0, 38.0, 43.5]
TEMPO, GAP, TAIL, LEAD = 1.12, 0.22, 1.6, 0.1


def dur(f):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))


def build(mdir, warp=None):
    v = os.path.join(mdir, "video"); cfg = json.load(open(os.path.join(v, "cfg.json")))
    html = open(os.path.join(LIB, "scene.html")).read().replace("CFG_JSON", json.dumps(cfg))
    if warp:
        html = html.replace("</body>", f"""<script>(function(){{const O={json.dumps(SLOTS)},N={json.dumps(warp)};const R=window.render;
window.render=function(t){{let i=0;while(i<N.length-2&&t>N[i+1])i++;const f=Math.min(1,(t-N[i])/(N[i+1]-N[i]));return R(O[i]+f*(O[i+1]-O[i]));}};}})();</script></body>""", 1)
    out = os.path.join(v, "scene_vo.html"); open(out, "w").write(html); return cfg, out


def main(mdir, mode):
    mdir = os.path.abspath(mdir); v = os.path.join(mdir, "video"); slug = os.path.basename(mdir).replace("-", "_")
    if mode == "preview":
        cfg, html = build(mdir)
        stills = "1.5,5,12,16.5,23,30,35.5,41"
        subprocess.run(["node", os.path.join(LIB, "render.js"), html, os.path.join(v, "prev"), "1", "1", stills], check=True)
        ins = sum([["-i", os.path.join(v, f"prev_{s}.png")] for s in stills.split(",")], [])
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *ins, "-filter_complex", "hstack=8,scale=2400:-1", os.path.join(v, "preview.png")], check=True)
        for s in stills.split(","): os.remove(os.path.join(v, f"prev_{s}.png"))
        print("wrote", os.path.join(v, "preview.png")); return
    lines = [os.path.join(v, "vo", f"l{i:02d}.mp3") for i in range(1, 9)]
    d = [dur(f) / TEMPO for f in lines]; new = [0.0]; starts = []
    for i, x in enumerate(d):
        starts.append(new[-1] + LEAD); new.append(new[-1] + LEAD + x + (TAIL if i == 7 else GAP))
    total = round(new[-1], 2); cfg, html = build(mdir, [round(x, 3) for x in new])
    silent = os.path.join(v, "silent.mp4")
    subprocess.run(["node", os.path.join(LIB, "render.js"), html, silent, str(total), "30"], check=True)
    ins, filt = [], []
    for i, (f, s) in enumerate(zip(lines, starts)):
        ins += ["-i", f]; filt.append(f"[{i+1}]atempo={TEMPO},adelay={int(s*1000)}|{int(s*1000)}[a{i}]")
    filt.append("".join(f"[a{i}]" for i in range(8)) + "amix=inputs=8:normalize=0,loudnorm=I=-14:TP=-1.5,apad[a]")
    out = os.path.join(v, f"{slug}.mp4")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", silent, *ins, "-filter_complex", ";".join(filt), "-map", "0:v", "-map", "[a]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", str(total), out], check=True)
    os.remove(silent)
    poster_t = (new[4] + new[5]) / 2 + 1
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(poster_t), "-i", out, "-frames:v", "1", "-vf", "scale=540:-1", os.path.join(v, "poster.jpg")], check=True)
    print("wrote", out, total)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
