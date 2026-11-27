"""Tight cut: pick source ranges, collapse every pause inside them, render one 1080x1920 base.
usage: cutplan.py WORKDIR  (expects a.mp4 b.mp4 a_clean.wav b_clean.wav *_db.npy plan.json)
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

na = sum(1 for p in pieces if p[0] == "a"); nb = len(pieces) - na
fc = [
    f"[0:v]hqdn3d=2:2:5:5,scale=1080:1920:flags=lanczos,eq=contrast=1.06:saturation=1.08:gamma=1.02,cas=0.5,format=yuv420p,split={max(na,1)}" + "".join(f"[va{k}]" for k in range(na)) + ";",
    f"[1:v]fps=30,split=2[bb][bf];[bb]scale=-2:1920,crop=1080:1920,boxblur=24:2,eq=brightness=-0.18:saturation=0.7[bbg];"
    f"[bf]scale=1040:-2:flags=lanczos,cas=0.4[bfg];[bbg][bfg]overlay=(W-w)/2:470,format=yuv420p,split={max(nb,1)}" + "".join(f"[vb{k}]" for k in range(nb)) + ";",
    f"[2:a]asplit={max(na,1)}" + "".join(f"[aa{k}]" for k in range(na)) + ";",
    f"[3:a]asplit={max(nb,1)}" + "".join(f"[ab{k}]" for k in range(nb)) + ";",
]
cat = ""; ka = kb = 0
for i, (src, s, e, _) in enumerate(pieces):
    d = e - s; f = min(0.012, d / 4)
    if src == "a": v, a = f"va{ka}", f"aa{ka}"; ka += 1
    else: v, a = f"vb{kb}", f"ab{kb}"; kb += 1
    fc.append(f"[{v}]trim={s}:{e},setpts=PTS-STARTPTS[v{i}];[{a}]atrim={s}:{e},asetpts=PTS-STARTPTS,afade=t=in:d={f},afade=t=out:st={d - f}:d={f}[x{i}];")
    cat += f"[v{i}][x{i}]"
sp = plan["speed"]
fc.append(f"{cat}concat=n={len(pieces)}:v=1:a=1[vc][ac];[vc]setpts=PTS/{sp},fps=30[v];[ac]atempo={sp},aformat=channel_layouts=stereo[a]")
cmd = ["ffmpeg", "-y", "-v", "error", "-i", f"{W}/a.mp4", "-i", f"{W}/b.mp4", "-i", f"{W}/a_clean.wav", "-i", f"{W}/b_clean.wav",
       "-filter_complex", "".join(fc), "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "16", "-preset", "fast",
       "-g", "30", "-keyint_min", "30", "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709",
       "-colorspace", "bt709", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", f"{W}/cut.mp4"]
subprocess.run(cmd, check=True)
# where each labelled section lands in the output timeline
t = 0; marks = {}
for src, s, e, label in pieces:
    marks.setdefault(label, [round(t / sp, 3), 0]); t += e - s; marks[label][1] = round(t / sp, 3)
json.dump(marks, open(f"{W}/sections.json", "w")); print(marks)
