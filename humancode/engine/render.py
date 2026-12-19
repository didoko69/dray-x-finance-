import os, sys
ENG = os.path.dirname(os.path.abspath(__file__)); EP = os.path.abspath(os.environ["EP"]); WORK = os.path.join(EP, "work")
os.makedirs(WORK, exist_ok=True)
sys.path.insert(0, ENG); sys.path.insert(0, EP)
import sys, json, os, re, math, subprocess

import cairocffi as cairo
from gfx import *
import gfx
from scenes import SCENES
import scenes as _sc
from beats import BEATS

FPS = 30


def load_timing():
    if os.path.exists(os.path.join(WORK,"meta.json")) and len(json.load(open(os.path.join(WORK,"meta.json")))) == len(BEATS):
        m = json.load(open(os.path.join(WORK,"meta.json")))
        out = []
        for i, x in enumerate(m):
            nxt = m[i + 1]["start"] if i + 1 < len(m) else x["end"] + 2.0
            start = 0.0 if i == 0 else x["start"]
            out.append(dict(start=start, d=nxt - start, sp0=x["start"] - start, sp1=x["speech_end"] - start))
        return out
    out = []; t = 0
    for txt, sc, a in BEATS:
        d = len(txt.split()) / 2.6 + 0.4
        out.append(dict(start=t, d=d, sp0=0, sp1=d - 0.3)); t += d
    return out


def background():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    cr = cairo.Context(s)
    g = cairo.RadialGradient(W * 0.5, H * 0.45, 50, W * 0.5, H * 0.5, W * 0.75)
    g.add_color_stop_rgb(0, 0.09, 0.11, 0.18); g.add_color_stop_rgb(1, 0.02, 0.025, 0.045)
    cr.set_source(g); cr.paint()
    # stage floor (depth)
    cr.save(); cr.translate(W * 0.5, H * 0.86); cr.scale(1, 0.16)
    fg = cairo.RadialGradient(0, 0, 0, 0, 0, W * 0.6)
    fg.add_color_stop_rgba(0, 0.25, 0.3, 0.45, 0.35); fg.add_color_stop_rgba(1, 0.25, 0.3, 0.45, 0)
    cr.set_source(fg); cr.arc(0, 0, W * 0.6, 0, 2 * math.pi); cr.fill(); cr.restore()
    # vignette
    vg = cairo.RadialGradient(W / 2, H / 2, H * 0.45, W / 2, H / 2, W * 0.75)
    vg.add_color_stop_rgba(0, 0, 0, 0, 0); vg.add_color_stop_rgba(1, 0, 0, 0, 0.55)
    cr.set_source(vg); cr.paint()
    return s


import random as _rnd
_DUST = [(_rnd.Random(k).random(), _rnd.Random(k + 99).random(), _rnd.Random(k + 7).random()) for k in range(36)]


def dust(cr, t, dx):
    for (u, v, z) in _DUST:
        depth = 0.3 + z
        x = (u * W + t * 8 * depth - dx * depth * 1.5) % W
        y = (v * H - t * 5 * depth) % H
        r = 2 + 7 * z
        a = 0.05 + 0.10 * z * (0.6 + 0.4 * math.sin(t * 1.3 + u * 20))
        g = cairo.RadialGradient(x, y, 0, x, y, r * 2.2)
        g.add_color_stop_rgba(0, 0.95, 0.85, 0.6, a); g.add_color_stop_rgba(1, 0.95, 0.85, 0.6, 0)
        cr.set_source(g); cr.arc(x, y, r * 2.2, 0, 2 * math.pi); cr.fill()


def levels_for_beats():
    lv, out = None, []
    for txt, sc, a in BEATS:
        if sc == "round_card": lv = f"ROUND {a['n']} · {a['title']}"
        if sc == "scientist": lv = None
        out.append(lv)
    return out


def chunks(txt, n=6):
    words = txt.split(); out = []; cur = []
    for w in words:
        cur.append(w)
        if len(cur) >= n or (w[-1] in ".?!," and len(cur) >= 3):
            out.append(" ".join(cur)); cur = []
    if cur: out.append(" ".join(cur))
    return out


def draw_sub(cr, txt, t, sp0, sp1):
    if t < sp0 or t > sp1 + 0.2: return
    cs = chunks(txt); tot = sum(len(c) for c in cs); acc = sp0
    for c in cs:
        dur = (sp1 - sp0) * len(c) / tot
        if acc <= t < acc + dur or (c is cs[-1] and t >= acc):
            font(cr, 46, True, "Inter"); w = tw(cr, c)
            rrect(cr, 960 - w / 2 - 28, 960, w + 56, 76, 18); fillc(cr, (0, 0, 0), 0.55)
            text(cr, c, 960, 1013, 46, WHITE, 1, "c", "Inter")
            return
        acc += dur


def draw_frame(cr, bg, i, t, T, lv):
    txt, sc, A = BEATS[i]
    cr.set_source_surface(bg); cr.paint()
    dust(cr, T["start"] + t, (1 if i % 2 else -1) * 30 * eio(t / T["d"]))
    a = min(1.0, t / 0.22) * min(1.0, max(0.0, (T["d"] - t) / 0.15))
    cr.push_group()
    z = 1 + 0.045 * eio(t / T["d"]); dx = (1 if i % 2 else -1) * 30 * eio(t / T["d"])
    cr.translate(960 + dx, 520); cr.scale(z, z); cr.translate(-960, -520)
    SCENES[sc](cr, t, T["d"], A, None)
    cr.identity_matrix()
    cr.pop_group_to_source(); cr.paint_with_alpha(a)
    if lv and sc != "round_card":
        font(cr, 28, True); w = tw(cr, lv)
        rrect(cr, 50, 40, w + 60, 64, 32); fillc(cr, PANEL, 0.9)
        text(cr, lv, 80, 84, 28, GOLD, 1, "l")
    draw_sub(cr, txt, t, T["sp0"], T["sp1"])


def render_beat(i, timing, lvs, out):
    T = timing[i]; bg = background()
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(surf)
    nfr = int(round((T["start"] + T["d"]) * FPS)) - int(round(T["start"] * FPS))
    tmp = out + ".part.mp4"
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21",
                           "-pix_fmt", "yuv420p", "-threads", "1", tmp], stdin=subprocess.PIPE)
    gfx.EVENTS.clear()
    for f in range(nfr):
        draw_frame(cr, bg, i, f / FPS, T, lvs[i]); surf.flush()
        ff.stdin.write(bytes(surf.get_data()))
    ff.stdin.close(); ff.wait()
    json.dump(sorted(gfx.EVENTS), open(out + ".events.json", "w"))
    if ff.returncode == 0: os.replace(tmp, out)


if __name__ == "__main__":
    timing = load_timing(); lvs = levels_for_beats()
    if sys.argv[1] == "stills":
        bg = background(); surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); cr = cairo.Context(surf)
        for arg in sys.argv[2:]:
            i, frac = arg.split(":"); i = int(i); frac = float(frac)
            draw_frame(cr, bg, i, timing[i]["d"] * frac, timing[i], lvs[i])
            surf.write_to_png(f"{WORK}/st/{i:02d}_{frac}.png")
    else:
        # render beats i where i % n == k
        k, n = int(sys.argv[2]), int(sys.argv[3])
        os.makedirs(os.path.join(WORK,"beats_mp4"), exist_ok=True)
        for i in range(len(BEATS)):
            if i % n != k or os.path.exists(f"{WORK}/beats_mp4/{i:03d}.mp4"): continue
            render_beat(i, timing, lvs, f"{WORK}/beats_mp4/{i:03d}.mp4")
            print("beat", i, flush=True)
