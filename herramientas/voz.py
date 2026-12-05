#!/usr/bin/env python3
"""Clean the client's phone voice -> X_clean.wav (48 kHz mono, -16 LUFS) + X_clean_db.npy (energy per 10 ms for cutplan.py).

usage: voz.py VIDEO.mp4 OUT_PREFIX [--radio]
   e.g. voz.py a.mp4 a        -> a_clean.wav, a_clean_db.npy
        voz.py b.mp4 b --radio  (news/radio clip: light touch only)

EQ history (client feedback is the source of truth):
- 2026-11-23..12-01: +3 dB at 3.2 kHz, -3 dB at 250 Hz -> measured +4.6 dB of treble (4-16 kHz) over the raw voice;
  the client said "su voz suena con mucho brillo" (2026-12-02).
- 2026-12-02 (current): no presence boost, high shelf -4 dB from 6 kHz, +1.5 dB warmth at 220 Hz, de-esser 0.4.
  Measured: treble back to the raw level (4-8 kHz -22.2 vs raw -22.9 dB), 2-4 kHz -1.1 dB vs raw, lows +1.7 dB.
"""
import subprocess, sys, wave
import numpy as np

VOZ = ("highpass=f=80,lowpass=f=11000,afftdn=nf=-25:tn=1,equalizer=f=220:t=q:w=1:g=1.5,highshelf=f=6000:g=-4,"
       "deesser=i=0.4,acompressor=threshold=-20dB:ratio=3:attack=5:release=90:makeup=2,loudnorm=I=-16:TP=-1.5:LRA=9")
RADIO = "highpass=f=80,acompressor=threshold=-18dB:ratio=2.5:attack=5:release=90,loudnorm=I=-16:TP=-1.5:LRA=9"


def main():
    if len(sys.argv) < 3:
        print(__doc__); sys.exit(2)
    src, pre = sys.argv[1], sys.argv[2]
    chain = RADIO if "--radio" in sys.argv else VOZ
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", src, "-vn", "-af", chain, "-ar", "48000", "-ac", "1", f"{pre}_clean.wav"], check=True)
    w = wave.open(f"{pre}_clean.wav"); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)
    hop = 480; n = len(a) // hop
    r = np.sqrt((a[:n * hop].reshape(n, hop) ** 2).mean(1)) + 1e-9
    db = 20 * np.log10(r / 32768); np.save(f"{pre}_clean_db.npy", db)
    p = np.percentile(db, [10, 50])
    thr = -34 if "--radio" in sys.argv else -36   # thresholds used in every delivery so far (cutplan "thr")
    if p[0] > -42:
        # Noisy room/car (2026-12-05: p10 -29 dB, voice only ~10 dB above the noise -> no pause detected at -36).
        # The cut uses a detection-only envelope: voice band + aggressive denoise; the output audio is unchanged.
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", src, "-vn", "-af",
                        "highpass=f=200,lowpass=f=3500,afftdn=nf=-20:nr=40:tn=1,afftdn=nf=-20:nr=30",
                        "-ar", "48000", "-ac", "1", f"{pre}_det.wav"], check=True)
        w = wave.open(f"{pre}_det.wav"); d = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)
        n = len(d) // hop
        db = 20 * np.log10(np.sqrt((d[:n * hop].reshape(n, hop) ** 2).mean(1)) + 1e-9) - 20 * np.log10(32768)
        np.save(f"{pre}_clean_db.npy", db)
        thr = round(float(np.percentile(db, 10)) + 7)
        print(f"{pre}: grabación RUIDOSA (p10 {p[0]:.1f} dB) -> envolvente de detección guardada en {pre}_clean_db.npy")
    print(f"{pre}_clean.wav listo | piso de ruido p10 {p[0]:.1f} dB, mediana {p[1]:.1f} dB | umbral para plan.json: {thr}")


if __name__ == "__main__":
    main()
