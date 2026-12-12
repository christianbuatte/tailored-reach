"""Split video/vo/full.mp3 into l01..l08.mp3 at the paragraph pauses.
Picks the 7 cut points among detected silences that best match each line's share of characters."""
import json, os, re, subprocess, sys

def main(mdir):
    v = os.path.join(mdir, "video"); full = os.path.join(v, "vo", "full.mp3")
    lines = json.load(open(os.path.join(v, "lines.json"))); n = len(lines)
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", full]))
    log = subprocess.run(["ffmpeg", "-i", full, "-af", "silencedetect=noise=-38dB:d=0.22", "-f", "null", "-"], capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", log)]; en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
    sil = [(a, b) for a, b in zip(st, en) if a > 0.3 and b < dur - 0.3]
    w = [len(l) for l in lines]; tot = sum(w); exp, acc = [], 0
    for x in w[:-1]: acc += x; exp.append(acc / tot * dur)
    # DP: choose n-1 silences in order minimizing (time error) - bonus for long pauses
    m = len(sil); INF = 1e9
    cost = lambda j, k: abs((sil[j][0] + sil[j][1]) / 2 - exp[k]) - 2.0 * (sil[j][1] - sil[j][0])
    best = [[INF] * m for _ in range(n - 1)]; prev = [[-1] * m for _ in range(n - 1)]
    for j in range(m): best[0][j] = cost(j, 0)
    for k in range(1, n - 1):
        for j in range(m):
            for i in range(j):
                c = best[k - 1][i] + cost(j, k)
                if c < best[k][j]: best[k][j], prev[k][j] = c, i
    j = min(range(m), key=lambda j: best[n - 2][j]); cuts = []
    for k in range(n - 2, -1, -1): cuts.append(sil[j]); j = prev[k][j]
    cuts.reverse()
    bounds = [0.0] + [round((a + b) / 2, 3) for a, b in cuts] + [dur]
    for i in range(n):
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", full, "-ss", str(bounds[i]), "-to", str(bounds[i + 1]),
                        "-af", "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse",
                        os.path.join(v, "vo", f"l{i+1:02d}.mp3")], check=True)
    print("cuts", bounds[1:-1], "expected", [round(e, 2) for e in exp])

if __name__ == "__main__":
    main(sys.argv[1])
