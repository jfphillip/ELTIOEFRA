#!/usr/bin/env python3
"""Automated QA for a finished short video (control de calidad objetivo).

Measures only what can be measured; it does NOT judge creativity (that is /critique).

usage:
  qa.py VIDEO.mp4 [--index public/index.html] [--voz cut.mp4] [--cortes] [--out DIR]

Checks
  - container: resolution, fps, duration, A/V duration gap
  - loudness: integrated LUFS (target -14 +-1), true peak (<= -1 dBTP), LRA
  - black frames (blackdetect) and frozen video (freezedetect, outside the last 4 s closing card)
  - voice pauses: silences > 0.35 s in the VOICE track (--voz cut.mp4, before music), the client's rule "no pauses"
  - captions in a HyperFrames index.html: zero/negative durations and overlapping caption groups
  - optional --cortes: hard cuts + longest shot via `hyperframes measure cuts`
Writes QA.json and QA.md (+ contact sheet qa-sheet.png) to --out (default: the video's folder).
Exit code 1 when any FAIL.
"""
import argparse, json, os, re, subprocess, sys

LUFS_TARGET, LUFS_TOL, TP_MAX = -14.0, 1.0, -1.0
PAUSE_MAX = 0.35


def run(cmd, timeout=900):
    p = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    return p.stdout + p.stderr


def probe(path):
    out = run(["ffprobe", "-v", "error", "-show_entries",
               "stream=codec_type,width,height,r_frame_rate,duration:format=duration", "-of", "json", path])
    d = json.loads(out[out.index("{"):])
    v = next(s for s in d["streams"] if s["codec_type"] == "video")
    a = next((s for s in d["streams"] if s["codec_type"] == "audio"), None)
    num, den = v["r_frame_rate"].split("/")
    return dict(width=v["width"], height=v["height"], fps=round(int(num) / int(den), 3),
                duration=float(d["format"]["duration"]),
                v_dur=float(v.get("duration", d["format"]["duration"])),
                a_dur=float(a["duration"]) if a and "duration" in a else None, has_audio=a is not None)


def loudness(path):
    out = run(["ffmpeg", "-nostats", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"])
    tail = out[out.rfind("Summary:"):]
    g = lambda k: float(re.search(k + r":\s+(-?[\d.]+|-inf)", tail).group(1).replace("-inf", "-99"))
    return dict(lufs=g("I"), lra=g("LRA"), true_peak=g("Peak"))


def blacks(path):
    out = run(["ffmpeg", "-i", path, "-vf", "scale=192:-2,blackdetect=d=0.1:pix_th=0.08", "-an", "-f", "null", "-"])
    return [(float(a), float(b)) for a, b in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", out)]


def freezes(path, dur):
    out = run(["ffmpeg", "-i", path, "-vf", "scale=192:-2,freezedetect=n=0.002:d=1.5", "-an", "-f", "null", "-"])
    starts = [float(x) for x in re.findall(r"freeze_start: ([\d.]+)", out)]
    ends = [float(x) for x in re.findall(r"freeze_end: ([\d.]+)", out)] + [dur]
    return [(s, e) for s, e in zip(starts, ends) if s < dur - 4.0]  # the closing card may hold a frame


def pauses(path, thr="-35dB"):
    out = run(["ffmpeg", "-i", path, "-af", f"silencedetect=n={thr}:d={PAUSE_MAX}", "-f", "null", "-"])
    s = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", out)]
    e = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out)]
    return [(max(a, 0.0), b) for a, b in zip(s, e)]


def captions(index_html):
    s = open(index_html, encoding="utf-8").read()
    caps = [(m.group(1), float(m.group(2)), float(m.group(3))) for m in re.finditer(
        r'id="(cap\d+)"[^>]*?data-start="([-\d.]+)"\s+data-duration="([-\d.]+)"', s)]
    zero = [c[0] for c in caps if c[2] <= 0.05]
    caps.sort(key=lambda c: c[1])
    over = [(a[0], b[0]) for a, b in zip(caps, caps[1:]) if b[1] < a[1] + a[2] - 0.001]
    return dict(count=len(caps), zero=zero, overlaps=over)


def cuts(path):
    out = run(["hyperframes", "measure", "cuts", path, "--json"])
    try:
        d = json.loads(out[out.index("{"):])
    except ValueError:
        return None
    t = [(c.get("t", c.get("time")) if isinstance(c, dict) else c) for c in d.get("cuts", [])]
    end = d.get("end") or 0
    pts = [0.0] + t + [end]
    gaps = [(round(b - a, 2), round(a, 2)) for a, b in zip(pts, pts[1:])]
    longest = max(gaps) if gaps else (0, 0)
    return dict(count=len(t), times=[round(x, 2) for x in t], longest_shot=longest[0], longest_at=longest[1],
                cuts_per_10s=round(10 * len(t) / end, 2) if end else None)


def sheet(path, out_png, dur, n=12):
    ts = [dur * (i + 0.5) / n for i in range(n)]
    sel = "+".join(f"gte(t\\,{t:.2f})*lt(t\\,{t + 0.034:.3f})" for t in ts)
    run(["ffmpeg", "-y", "-v", "error", "-i", path, "-vf", f"select='{sel}',scale=180:-2,tile={n}x1",
         "-vsync", "0", "-frames:v", "1", out_png])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video"); ap.add_argument("--index"); ap.add_argument("--voz")
    ap.add_argument("--cortes", action="store_true"); ap.add_argument("--out")
    a = ap.parse_args()
    out = a.out or os.path.dirname(os.path.abspath(a.video)); os.makedirs(out, exist_ok=True)
    R, checks = {"video": os.path.basename(a.video)}, []
    def chk(name, ok, detail, warn=False):
        checks.append(dict(check=name, status="OK" if ok else ("WARN" if warn else "FAIL"), detail=detail))

    p = probe(a.video); R["probe"] = p
    chk("formato 9:16", (p["width"], p["height"]) in ((1080, 1920), (720, 1280)), f'{p["width"]}x{p["height"]}', warn=True)
    chk("fps", abs(p["fps"] - 30) < 0.1, f'{p["fps"]} fps', warn=True)
    chk("audio presente", p["has_audio"], "pista de audio")
    if p["a_dur"]:
        gap = abs(p["a_dur"] - p["v_dur"])
        chk("A/V misma duración", gap < 0.12, f"diferencia {gap:.3f} s")
    L = loudness(a.video); R["loudness"] = L
    chk("loudness -14 LUFS", abs(L["lufs"] - LUFS_TARGET) <= LUFS_TOL, f'{L["lufs"]} LUFS')
    chk("true peak <= -1 dBTP", L["true_peak"] <= TP_MAX, f'{L["true_peak"]} dBTP', warn=L["true_peak"] <= 0)
    B = blacks(a.video); R["black"] = B
    chk("sin negros", not B, f"{len(B)} tramos negros {B[:3]}")
    F = freezes(a.video, p["duration"]); R["freeze"] = F
    chk("sin congelados (>1.5 s)", not F, f"{len(F)} tramos {[(round(x, 2), round(y, 2)) for x, y in F[:3]]}", warn=True)
    if a.voz:
        P = pauses(a.voz); R["voice_pauses"] = P
        chk(f"voz sin pausas > {PAUSE_MAX}s", not P, f"{len(P)} pausas {[(round(x, 2), round(y - x, 2)) for x, y in P[:5]]}", warn=True)
    if a.index:
        C = captions(a.index); R["captions"] = C
        chk("subtítulos sin duración cero", not C["zero"], f'{C["count"]} grupos, cero: {C["zero"][:5]}')
        chk("subtítulos sin solaparse", not C["overlaps"], f'solapes: {C["overlaps"][:5]}')
    if a.cortes:
        K = cuts(a.video); R["cuts"] = K
        if K:
            chk("plano más largo <= 8 s", K["longest_shot"] <= 8.0,
                f'{K["count"]} cortes, {K["cuts_per_10s"]}/10 s, plano más largo {K["longest_shot"]} s desde {K["longest_at"]} s', warn=True)
    sheet(a.video, os.path.join(out, "qa-sheet.png"), p["duration"])
    R["checks"] = checks
    json.dump(R, open(os.path.join(out, "QA.json"), "w"), indent=1, ensure_ascii=False)
    md = [f"# QA — {R['video']}", "", "| Check | Estado | Detalle |", "|---|---|---|"]
    md += [f"| {c['check']} | {c['status']} | {c['detail']} |" for c in checks]
    open(os.path.join(out, "QA.md"), "w").write("\n".join(md) + "\n")
    print("\n".join(md))
    sys.exit(1 if any(c["status"] == "FAIL" for c in checks) else 0)


if __name__ == "__main__":
    main()
