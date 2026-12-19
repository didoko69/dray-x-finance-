import os, sys
ENG = os.path.dirname(os.path.abspath(__file__)); EP = os.path.abspath(os.environ["EP"]); WORK = os.path.join(EP, "work")
os.makedirs(WORK, exist_ok=True)
sys.path.insert(0, ENG); sys.path.insert(0, EP)
import json, soundfile as sf, numpy as np, sys, os, hashlib

from beats import BEATS
from kokoro_onnx import Kokoro
k = None; out = []; meta = []; t = 0.0; sr = 24000
for i, (txt, sc, a_) in enumerate(BEATS):
    h = hashlib.md5(txt.encode()).hexdigest()[:10]; p = os.path.join(WORK, 'vo', f'{h}.wav'); os.makedirs(os.path.join(WORK,'vo'), exist_ok=True)
    if not os.path.exists(p):
        if k is None: k = Kokoro(os.environ.get("KOKORO_MODEL","/home/claude/tts/kokoro-v1.0.int8.onnx"), os.environ.get("KOKORO_VOICES","/home/claude/tts/voices-v1.0.bin"))
        a, sr = k.create(txt, voice="am_fenrir", speed=0.93, lang="en-us"); sf.write(p, a, sr); print("new", i, flush=True)
    a, sr = sf.read(p, dtype='float32')
    pre = 0.5 if sc in ("round_card", "level_card") else 0.0
    gap = 0.6 if sc in ("round_card", "level_card", "quiz", "quiz_lvl") else 0.3
    if sc in ("quiz", "quiz_lvl"): gap = 1.5
    if pre: out.append(np.zeros(int(sr * pre), dtype='float32')); t += pre
    out.append(a); out.append(np.zeros(int(sr * gap), dtype='float32'))
    meta.append({"i": i, "start": t, "speech_end": t + len(a) / sr, "end": t + len(a) / sr + gap}); t += len(a) / sr + gap
sf.write(os.path.join(WORK,"voice.wav"), np.concatenate(out), sr)
json.dump(meta, open(os.path.join(WORK,"meta.json"), "w"), indent=1)
print("DONE", t)
