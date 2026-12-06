"""Synthesise a dramatic music bed and the SFX track for the video (no samples, no licences)."""
import sys, numpy as np, wave
from scipy.signal import butter, sosfilt

SR = 48000
import json
OUT = sys.argv[1]
CUES = json.load(open(sys.argv[2])) if len(sys.argv) > 2 else None
D = CUES["D"] if CUES else 35.86
BUILD = CUES["build_t"] if CUES else 16.0
N = int(D * SR)
t = np.arange(N) / SR
rng = np.random.default_rng(7)

def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def bp(x, a, b, o=2): return sosfilt(butter(o, [a, b], 'band', fs=SR, output='sos'), x)
def saw(f, tt): return 2 * ((tt * f) % 1.0) - 1
def hz(m): return 440 * 2 ** ((m - 69) / 12)
def add(buf, x, at):
    i = int(at * SR); j = min(len(buf), i + len(x))
    if j > i: buf[i:j] += x[:j - i]
def env(n, a, r):
    e = np.ones(n); ai = min(n, max(1, int(a * SR))); ri = min(n, max(1, int(r * SR)))   # short segments (2026-12-06)
    e[:ai] = np.linspace(0, 1, ai); e[-ri:] *= np.linspace(1, 0, ri); return e

# ---------------- music: D minor (or D major with cues["modo"]="mayor"), 80 bpm ----------------
beat = 0.75; bar = 4 * beat
L = np.zeros(N); R = np.zeros(N)
chords = [[50, 53, 57], [46, 50, 53], [43, 46, 50], [45, 49, 52]]  # Dm Bb Gm A (dramatic, default)
if CUES and CUES.get("modo") == "mayor":   # uplifting/epic for positive messages (2026-12-06)
    chords = [[50, 54, 57], [45, 49, 52], [47, 50, 54], [43, 47, 50]]  # D A Bm G
end_t = CUES["end_t"] if CUES else 32.3
# string pad, one chord per bar, detuned saws
for bi in range(int(np.ceil(end_t / bar))):
    st = bi * bar; dur = min(bar + 0.4, end_t + 0.3 - st)
    if dur <= 0: break
    n = int(dur * SR); tt = np.arange(n) / SR
    ch = chords[bi % 4]; x = np.zeros(n)
    for m in ch + [ch[0] - 12]:
        for dt in (-0.12, -0.04, 0.05, 0.11):
            x += saw(hz(m) * (1 + dt / 100 * 3), tt + rng.random())
    x = lp(x, 1400 if st < BUILD else 2200) * env(n, 0.6, 0.5) * 0.035
    add(L, x, st); add(R, np.roll(x, 240), st)
# sub drone
drone = (np.sin(2 * np.pi * hz(38) * t) * 0.5 + lp(saw(hz(26), t), 200) * 0.6) * 0.18
drone *= np.clip(t / 2.0, 0, 1) * np.where(t < end_t, 1, np.exp(-(t - end_t) * 1.5))
L += drone; R += drone
# spiccato ostinato (8ths) from bar 2, octave doubled after 16 s
for k in range(int(end_t / (beat / 2))):
    st = k * beat / 2
    if st < 3.0: continue
    ch = chords[int(st // bar) % 4]
    notes = [ch[0] + 12, ch[2] + 12, ch[1] + 12, ch[2] + 12]
    m = notes[k % 4]; n = int(0.2 * SR); tt = np.arange(n) / SR
    x = sum(saw(hz(m) * (1 + d), tt) for d in (-0.003, 0.003))
    if st >= BUILD: x = x + 0.6 * saw(hz(m + 12), tt)
    x = lp(x, 2500) * np.exp(-tt * 18) * (0.05 if st < BUILD else 0.07)
    pan = 0.3 if k % 2 else -0.3
    add(L, x * (1 - pan), st); add(R, x * (1 + pan), st)
# taiko / boom on every bar, plus beat 3 after 16 s
def boom(amp):
    n = int(0.9 * SR); tt = np.arange(n) / SR
    f = 42 + 60 * np.exp(-tt * 14)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 4.5)
    x += lp(rng.standard_normal(n), 300) * np.exp(-tt * 30) * 0.4
    return x * amp
for bi in range(int(end_t / bar) + 1):
    st = bi * bar
    if st >= end_t: break
    b = boom(0.45); add(L, b, st); add(R, b, st)
    if st >= BUILD - 1:
        b = boom(0.3); add(L, b, st + 2 * beat); add(R, b, st + 2 * beat)
# final chord hit + tail on the end card
n = int(3.5 * SR); tt = np.arange(n) / SR
x = sum(saw(hz(m) * (1 + d), tt) for m in (38, 50, 53, 57, 62) for d in (-0.002, 0.002))
x = lp(x, 1800) * np.exp(-tt * 1.1) * 0.06
add(L, x, end_t); add(R, x, end_t)
b = boom(0.7); add(L, b, end_t); add(R, b, end_t)
mus = np.stack([L, R], 1); mus /= np.abs(mus).max(); mus *= 0.7

# ---------------- SFX ----------------
S = np.zeros(N)
def whoosh(d=0.45):
    n = int(d * SR); tt = np.arange(n) / SR
    x = rng.standard_normal(n)
    lo = bp(x, 400, 1200); hi = bp(x, 1500, 6000)
    mix = lo * (1 - tt / d) + hi * (tt / d)
    return mix * np.sin(np.pi * tt / d) ** 2 * 0.5
def riser(d=1.0):
    n = int(d * SR); tt = np.arange(n) / SR
    f = 200 + 1800 * (tt / d) ** 2
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.25 + hp(rng.standard_normal(n), 2000) * 0.15
    return x * (tt / d) ** 2
def hit():
    n = int(1.2 * SR); tt = np.arange(n) / SR
    f = 38 + 90 * np.exp(-tt * 20)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 3.5)
    x += lp(rng.standard_normal(n), 2500) * np.exp(-tt * 14) * 0.5
    return x * 0.9
def pop():
    n = int(0.12 * SR); tt = np.arange(n) / SR
    f = 900 * np.exp(-tt * 25) + 300
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 40) * 0.5
def swipe():
    n = int(0.22 * SR); tt = np.arange(n) / SR
    return bp(rng.standard_normal(n), 2500, 8000) * np.sin(np.pi * tt / 0.22) ** 3 * 0.4
def thump():
    n = int(0.35 * SR); tt = np.arange(n) / SR
    f = 50 + 70 * np.exp(-tt * 30)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 9) * 0.55

def buzz():
    n = int(0.3 * SR); tt = np.arange(n) / SR
    return lp(np.sign(np.sin(2 * np.pi * 110 * tt)), 1800) * env(n, 0.005, 0.08) * 0.35
fns = dict(whoosh=whoosh, riser=riser, hit=hit, pop=pop, swipe=swipe, thump=thump, buzz=buzz)
if CUES:
    cues = {fns[k]: v for k, v in CUES.items() if k in fns}
else:
    cues = {whoosh: [0.68, 3.53, 5.13, 17.23, 22.23, 27.9], riser: [16.3, 31.3], hit: [0.03, 8.7, 18.05, 32.3],
            pop: [0.85, 12.15, 14.25, 17.7, 32.88], swipe: [3.7, 5.2, 5.3, 6.35, 18.55, 19.0, 32.4, 32.64],
            thump: [12.3, 13.36, 23.8, 25.3, 27.08, 30.88]}
for fn, ts in cues.items():
    for c in ts:
        x = fn()
        add(S, x, c)
S /= np.abs(S).max(); S *= 0.8

def wav(name, x):
    x = np.clip(x, -1, 1); x = (x * 32767).astype(np.int16)
    with wave.open(name, 'w') as w:
        w.setnchannels(x.shape[1] if x.ndim > 1 else 1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(x.tobytes())
wav(f"{OUT}/music.wav", mus)
wav(f"{OUT}/sfx.wav", np.stack([S, S], 1))
print("ok", D)
