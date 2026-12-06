"""Tight cut: pick source ranges, collapse every pause inside them, render one 1080x1920 base.
usage: cutplan.py WORKDIR  (expects, per source letter X used in plan.json: X.mp4, X_clean.wav, X_clean_db.npy)
plan.json: {"thr": {"a": -36, "b": -34}, "segments": [["a", s, e, "label"], ...], "speed": 1.08}
"""
import json, sys, subprocess, numpy as np
W = sys.argv[1]
plan = json.load(open(f"{W}/plan.json"))
PAD = 0.05; MINPAUSE = 0.12
pieces = []  # (src, s, e, label)
for src, s, e, label in plan["segments"]:
    db = np.load(f"{W}/{src}_clean_db.npy"); q = db < plan["thr"][src]
    i, i1 = int(s * 100), int(e * 100); cur = s
    while i < i1:
        if q[i]:
            j = i
            while j < i1 and q[j]: j += 1
            if (j - i) / 100 >= MINPAUSE:
                cut_s, cut_e = i / 100 + PAD, j / 100 - PAD
                if cut_s - cur > 0.06: pieces.append((src, round(cur, 3), round(cut_s, 3), label))
                cur = cut_e
            i = j
        else: i += 1
    if e - cur > 0.06: pieces.append((src, round(cur, 3), round(e, 3), label))
json.dump(pieces, open(f"{W}/pieces.json", "w"))
tot = sum(p[2] - p[1] for p in pieces)
print(len(pieces), "pieces", round(tot, 2), "s ->", round(tot / plan["speed"], 2), "s after speed-up")

def is_portrait(path):
    """As displayed: phone clips often store 1024x576 + a 90/270 rotation flag (2026-12-06)."""
    o = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                   "stream=width,height:stream_side_data=rotation", "-of", "json", path],
                                  capture_output=True, text=True).stdout)["streams"][0]
    w, h = o["width"], o["height"]
    rot = next((abs(int(sd.get("rotation", 0))) for sd in o.get("side_data_list", []) if "rotation" in sd), 0)
    if rot % 180 == 90: w, h = h, w
    return h >= w

# any number of sources: "a", "b", "c"... each needs SRC.mp4 + SRC_clean.wav (+ SRC_clean_db.npy for the cut)
srcs = sorted({p[0] for p in pieces})
count = {x: sum(1 for p in pieces if p[0] == x) for x in srcs}
inputs, fc = [], []
for k, x in enumerate(srcs):
    inputs += ["-i", f"{W}/{x}.mp4"]
for k, x in enumerate(srcs):
    inputs += ["-i", f"{W}/{x}_clean.wav"]
for k, x in enumerate(srcs):
    n = count[x]; outs = "".join(f"[v{x}{j}]" for j in range(n))
    if is_portrait(f"{W}/{x}.mp4"):   # selfie: full frame, cleaned and sharpened
        fc.append(f"[{k}:v]fps=30,hqdn3d=2:2:5:5,scale=1080:1920:flags=lanczos,eq=contrast=1.06:saturation=1.08:gamma=1.02,cas=0.5,format=yuv420p,split={n}{outs};")
    else:                              # landscape news clip: card over its own blurred background
        fc.append(f"[{k}:v]fps=30,split=2[bb{x}][bf{x}];[bb{x}]scale=-2:1920,crop=1080:1920,boxblur=24:2,eq=brightness=-0.18:saturation=0.7[bbg{x}];"
                  f"[bf{x}]scale=1040:-2:flags=lanczos,cas=0.4[bfg{x}];[bbg{x}][bfg{x}]overlay=(W-w)/2:470,format=yuv420p,split={n}{outs};")
    fc.append(f"[{len(srcs) + k}:a]asplit={n}" + "".join(f"[a{x}{j}]" for j in range(n)) + ";")
cat = ""; used = {x: 0 for x in srcs}
for i, (src, s, e, _) in enumerate(pieces):
    d = e - s; f = min(0.012, d / 4); j = used[src]; used[src] += 1
    fc.append(f"[v{src}{j}]trim={s}:{e},setpts=PTS-STARTPTS[v{i}];[a{src}{j}]atrim={s}:{e},asetpts=PTS-STARTPTS,afade=t=in:d={f},afade=t=out:st={d - f}:d={f}[x{i}];")
    cat += f"[v{i}][x{i}]"
sp = plan["speed"]
fc.append(f"{cat}concat=n={len(pieces)}:v=1:a=1[vc][ac];[vc]setpts=PTS/{sp},fps=30[v];[ac]atempo={sp},aformat=channel_layouts=stereo[a]")
cmd = ["ffmpeg", "-y", "-v", "error"] + inputs + [
       "-filter_complex", "".join(fc), "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "16", "-preset", "fast",
       "-g", "30", "-keyint_min", "30", "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709",
       "-colorspace", "bt709", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", f"{W}/cut.mp4"]
subprocess.run(cmd, check=True)
# where each labelled section lands in the output timeline
t = 0; marks = {}
for src, s, e, label in pieces:
    marks.setdefault(label, [round(t / sp, 3), 0]); t += e - s; marks[label][1] = round(t / sp, 3)
json.dump(marks, open(f"{W}/sections.json", "w")); print(marks)
