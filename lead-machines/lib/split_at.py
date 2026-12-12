"""Split video/vo/full.mp3 into l01..l08 at given cut times (seconds), from ElevenLabs word timings.
usage: python3 lib/split_at.py <machine_dir> t1 t2 t3 t4 t5 t6 t7"""
import sys, subprocess
d = sys.argv[1]; cuts = [0.0] + [float(x) for x in sys.argv[2:]] + [None]
src = f"{d}/video/vo/full.mp3"
for i in range(len(cuts) - 1):
    a, b = cuts[i], cuts[i + 1]
    cmd = ["ffmpeg", "-loglevel", "error", "-y", "-i", src, "-ss", f"{a}"] + (["-to", f"{b}"] if b else []) + \
          ["-af", "areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse", f"{d}/video/vo/l{i+1:02d}.mp3"]
    subprocess.run(cmd, check=True)
print("split", len(cuts) - 1)
