import os, sys
ENG = os.path.dirname(os.path.abspath(__file__)); EP = os.path.abspath(os.environ["EP"]); WORK = os.path.join(EP, "work")
os.makedirs(WORK, exist_ok=True)
sys.path.insert(0, ENG); sys.path.insert(0, EP)
import numpy as np, soundfile as sf, json, sys, os

from beats import BEATS
from render import load_timing

sr = 44100
rng = np.random.default_rng(1)


def env(n, a=0.005, r=0.3):
    t = np.arange(n) / sr
    return np.minimum(1, t / a) * np.exp(-t / r)


def whoosh(dur=0.5):
    n = int(dur * sr); noise = rng.standard_normal(n)
    out = np.zeros(n); y1 = 0.0
    t = np.arange(n) / sr
    fc = 300 + 3000 * np.sin(np.pi * t / dur) ** 2
    a = np.exp(-2 * np.pi * fc / sr)
    for i in range(n):
        y1 = (1 - a[i]) * noise[i] + a[i] * y1; out[i] = y1
    out *= np.sin(np.pi * t / dur) ** 2
    return out / np.max(np.abs(out))


def pop():
    n = int(0.09 * sr); t = np.arange(n) / sr
    f = 900 * np.exp(-t * 25) + 300
    return np.sin(2 * np.pi * np.cumsum(f) / sr) * env(n, 0.002, 0.025)


def impact():
    n = int(0.9 * sr); t = np.arange(n) / sr
    f = 90 * np.exp(-t * 3) + 45
    s = np.sin(2 * np.pi * np.cumsum(f) / sr) * env(n, 0.003, 0.25)
    s += 0.25 * rng.standard_normal(n) * env(n, 0.001, 0.02)
    return s / np.max(np.abs(s))


def ding():
    n = int(1.2 * sr); t = np.arange(n) / sr
    return (np.sin(2 * np.pi * 1320 * t) + 0.4 * np.sin(2 * np.pi * 2640 * t)) * env(n, 0.002, 0.35) * 0.6


W_, P_, I_, D_ = whoosh(), pop(), impact(), ding()
timing = load_timing()
total = timing[-1]["start"] + timing[-1]["d"] + 21
track = np.zeros(int(total * sr))


def add(sig, at, vol):
    s = int(at * sr); e = min(len(track), s + len(sig))
    if s < 0 or s >= len(track): return
    track[s:e] += sig[:e - s] * vol


for i, (txt, sc, A) in enumerate(BEATS):
    T = timing[i]; st = T["start"]
    if i > 0: add(W_, st - 0.15, 0.22)
    if sc == "round_card": add(I_, st + 0.05, 0.45)
    if sc in ("scoreboard",): add(D_, st + 0.3, 0.35)
    evf = f"{WORK}/beats_mp4/{i:03d}.mp4.events.json"
    if os.path.exists(evf):
        ev = [e for e in json.load(open(evf)) if 0.05 < e < T["d"] - 0.2]
        last = -9; cnt = 0
        for e in ev:
            if e - last < 0.18 or cnt >= 6: continue
            add(P_, st + e, 0.16); last = e; cnt += 1
# end screen whoosh
add(W_, timing[-1]["start"] + timing[-1]["d"] - 0.15, 0.22)
track = np.clip(track, -1, 1)
sf.write(os.path.join(WORK,"sfx.wav"), np.stack([track, track], 1).astype(np.float32), sr)
print("sfx ok", total)
