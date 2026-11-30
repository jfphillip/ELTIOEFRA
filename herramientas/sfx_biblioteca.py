#!/usr/bin/env python3
"""SFX track from the HyperFrames media-use library (Pixabay Content License, commercial use OK, see CREDITS.md
in the library folder) placed on the cues of cues.json. Alternative to the synthesized SFX of audio_synth.py (experiment E4).

usage: sfx_biblioteca.py DIR cues.json      -> DIR/sfx.wav (stereo 48 kHz, same length as the video)

Each sound is trimmed to its useful part, its leading silence removed (so the transient lands on the cue),
peak-normalised to -3 dBFS and given a per-kind gain. Gains calibrated 2026-11-30 so that, at --sfx-db -8 in
mezcla.py, impacts land ~0 dB vs the voice and light sounds -6..-10 dB (measured per cue against the voice).
"""
import json, os, subprocess, sys, tempfile
import numpy as np

LIB = "/opt/video-tools/hyperframes/skills/media-use/audio/assets/sfx"
SR = 48000
# kind: (file, start_s, dur_s, gain)   — riser uses the last 1.2 s (the build), buzz a short glitch
MAP = {
    "whoosh": ("whoosh.mp3", 0.0, 0.57, 0.55),
    "swipe": ("whoosh-short.mp3", 0.0, 0.45, 0.5),
    "hit": ("impact-bass-1.mp3", 0.0, 1.6, 0.45),
    "thump": ("impact-bass-2.mp3", 0.0, 0.6, 0.18),
    "pop": ("pop.mp3", 0.0, 0.5, 0.3),
    "riser": ("riser.mp3", 8.8, 1.2, 0.5),
    "buzz": ("glitch-1.mp3", 0.0, 0.35, 0.85),
}


def load(fname, start, dur):
    with tempfile.NamedTemporaryFile(suffix=".raw") as tmp:
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(start), "-t", str(dur), "-i", os.path.join(LIB, fname),
                        "-af", "silenceremove=start_periods=1:start_threshold=-40dB", "-f", "f32le", "-ac", "2", "-ar", str(SR), tmp.name], check=True)
        x = np.fromfile(tmp.name, dtype=np.float32).reshape(-1, 2)
    if len(x) == 0: return x
    fade = min(len(x), int(0.02 * SR)); x[-fade:] *= np.linspace(1, 0, fade)[:, None]
    return x / (np.abs(x).max() + 1e-9) * 10 ** (-3 / 20)


def main():
    W, cues = sys.argv[1], json.load(open(sys.argv[2]))
    N = int(cues["D"] * SR); out = np.zeros((N, 2), np.float32); placed = 0
    for kind, (f, s, d, g) in MAP.items():
        if kind not in cues: continue
        snd = load(f, s, d) * g
        for t in cues[kind]:
            i = max(0, int(t * SR)); j = min(N, i + len(snd))
            if j > i: out[i:j] += snd[:j - i]; placed += 1
    peak = np.abs(out).max()
    if peak > 0.95: out *= 0.95 / peak
    pcm = (np.clip(out, -1, 1) * 32767).astype("<i2")
    with tempfile.NamedTemporaryFile(suffix=".raw") as tmp:
        pcm.tofile(tmp.name)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "s16le", "-ac", "2", "-ar", str(SR), "-i", tmp.name, f"{W}/sfx.wav"], check=True)
    print(f"sfx.wav: {placed} sonidos de la biblioteca")


if __name__ == "__main__":
    main()
