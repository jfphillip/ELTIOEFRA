#!/usr/bin/env python3
"""Final mix: voice (from the HyperFrames render) + music ducked under the voice + SFX, -14 LUFS, true peak <= -1 dBTP.

usage: mezcla.py RENDER.mp4 music.wav sfx.wav OUT.mp4 [--music-db -1] [--sfx-db -8] [--calma T0,T1]

Why a script: the hand-written mix of the first 4 deliveries measured -0.4/-0.5 dBTP (QA, 2026-11-29) because the
sample limiter at 0.89 does not catch inter-sample peaks that AAC encoding creates. Here loudnorm targets TP -2 and
the limiter sits at -2 dBFS; then the result is measured and, if it still exceeds -1 dBTP, re-mixed 1 dB lower.
"""
import argparse, re, subprocess, sys


def measure(path):
    out = subprocess.run(["ffmpeg", "-nostats", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    tail = out[out.rfind("Summary:"):]
    return (float(re.search(r"I:\s+(-?[\d.]+)", tail).group(1)), float(re.search(r"Peak:\s+(-?[\d.]+)", tail).group(1)))


def mix(render, music, sfx, out, music_db, sfx_db, target, calma=None):
    dip = f",volume=enable='between(t,{calma[0]},{calma[1]})':volume=0.25" if calma else ""
    fc = ("[0:a]aformat=sample_rates=48000:channel_layouts=stereo,asplit=2[voice][sc];"
          f"[1:a]volume={music_db}dB{dip}[m];[m][sc]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=400[duck];"
          f"[2:a]volume={sfx_db}dB[fx];[voice][duck][fx]amix=inputs=3:duration=first:normalize=0,"
          f"loudnorm=I={target}:TP=-2:LRA=11,aresample=48000,alimiter=limit=0.79:level=disabled[a]")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", render, "-i", music, "-i", sfx, "-filter_complex", fc,
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k",
                    "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
                    "-movflags", "+faststart", out], check=True)
    return measure(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("render"); ap.add_argument("music"); ap.add_argument("sfx"); ap.add_argument("out")
    ap.add_argument("--music-db", type=float, default=-1); ap.add_argument("--sfx-db", type=float, default=-8)
    ap.add_argument("--calma", help="T0,T1: music drops ~12 dB in this window (respectful moments)")
    a = ap.parse_args()
    target = -14.0
    for attempt in range(3):
        calma = [float(x) for x in a.calma.split(",")] if a.calma else None
        lufs, tp = mix(a.render, a.music, a.sfx, a.out, a.music_db, a.sfx_db, target, calma)
        print(f"intento {attempt + 1}: {lufs} LUFS, true peak {tp} dBTP")
        if tp <= -1.0 and abs(lufs + 14) <= 1.0:
            return 0
        target -= 0.5
    print("AVISO: no se logró true peak <= -1 dBTP con loudness en -14 +-1", file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
