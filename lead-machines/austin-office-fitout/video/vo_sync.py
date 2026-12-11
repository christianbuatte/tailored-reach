"""Sync the scene to the ElevenLabs voice: speed voice 1.1x, give each scene
slot exactly its line's length, warp the scene clock to match, render, mux."""
import json, subprocess, sys
SLOTS = [0, 3.0, 6.2, 14.0, 18.0, 26.0, 33.0, 38.0, 43.5]   # original scene slots
TEMPO, GAP, TAIL, LEAD = 1.1, 0.30, 1.8, 0.15
dur = lambda f: float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]))
lines = [f"vo/l{i:02d}.mp3" for i in range(1, 9)]
d = [dur(f) / TEMPO for f in lines]
new = [0.0]; starts = []
for i, x in enumerate(d):
    starts.append(new[-1] + LEAD)
    new.append(new[-1] + LEAD + x + (TAIL if i == 7 else GAP))
total = round(new[-1], 2)
print("new slots", [round(x, 2) for x in new], "total", total)
import os
html = open("scene.html").read().replace("DATA_JSON", open("data.json").read())
warp = f"""<script>
(function(){{const O={json.dumps(SLOTS)},N={json.dumps([round(x,3) for x in new])};const R=window.render;
window.render=function(t){{let i=0;while(i<N.length-2&&t>N[i+1])i++;const f=Math.min(1,(t-N[i])/(N[i+1]-N[i]));return R(O[i]+f*(O[i+1]-O[i]));}};}})();
</script></body>"""
open("scene_vo.html", "w").write(html.replace("</body>", warp, 1))
subprocess.run(["node", "render.js", os.path.abspath("scene_vo.html"), "silent_vo.mp4", str(total), "30"], check=True)
ins, filt = [], []
for i, (f, s) in enumerate(zip(lines, starts)):
    ins += ["-i", f]; filt.append(f"[{i+1}]atempo={TEMPO},adelay={int(s*1000)}|{int(s*1000)}[a{i}]")
filt.append("".join(f"[a{i}]" for i in range(8)) + "amix=inputs=8:normalize=0,loudnorm=I=-14:TP=-1.5,apad[a]")
subprocess.run(["ffmpeg","-loglevel","error","-y","-i","silent_vo.mp4",*ins,"-filter_complex",";".join(filt),
                "-map","0:v","-map","[a]","-c:v","copy","-c:a","aac","-b:a","192k","-t",str(total),"austin_office_fitout_vo.mp4"], check=True)
print("wrote austin_office_fitout_vo.mp4", dur("austin_office_fitout_vo.mp4"))
