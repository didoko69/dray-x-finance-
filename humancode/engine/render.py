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
    try:
        from lib_v2scenes import NAMES as _N
    except Exception:
        _N = [""] * 11
    lv, out = None, []
    for txt, sc, a in BEATS:
        if sc == "round_card": lv = f"ROUND {a['n']} · {a['title']}"
        if sc == "level_card": lv = f"LEVEL {a['n']} · {a.get('name') or _N[a['n']]}"
        if sc in ("scientist", "quiz", "quiz_lvl", "flynn", "subscribe") or txt.startswith("So, which level"): lv = None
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


CARD_SCENES = ("level_card", "round_card")


def camera(i, sc, t, d):
    """Returns zoom, dx, dy, rot(rad) for beat i at local time t. A different move per beat."""
    u = eio(t / d)
    if sc in CARD_SCENES:  # energetic slam-in
        f = eo(min(1.0, t / 0.6))
        return 1.35 - 0.33 * f + 0.02 * u, 0, 0, math.radians(-6 * (1 - f))
    m = (i * 7 + 3) % 7
    if m == 0:   # slow push-in
        return 1.0 + 0.09 * u, 0, 0, 0
    if m == 1:   # pull-out reveal
        return 1.12 - 0.10 * u, 0, 0, 0
    if m == 2:   # pan left -> right
        return 1.08, mix(-55, 55, u), 0, 0
    if m == 3:   # dutch tilt drift
        return 1.07 + 0.03 * u, 0, 0, math.radians(mix(-1.8, 1.8, u))
    if m == 4:   # punch-in cut at the middle of the line
        return (1.0 + 0.03 * u) if t < d * 0.5 else (1.13 + 0.03 * u), 0, (0 if t < d * 0.5 else -18), 0
    if m == 5:   # crane up
        return 1.06 + 0.04 * u, 0, mix(40, -40, u), 0
    return 1.08, mix(55, -55, u), 0, 0   # pan right -> left


def transition(i, sc, t):
    """entry move for the first 0.35 s: whip / zoom-through / spin. Returns (dx, zoom, rot, ghosts)."""
    if t >= 0.35 or i == 0: return 0, 1, 0, 0
    f = 1 - eo(t / 0.35)
    k = i % 3
    if k == 0: return (1 if i % 2 else -1) * 420 * f, 1, 0, 3      # whip pan with motion blur
    if k == 1: return 0, 1 + 0.45 * f, 0, 2                         # zoom-through
    return 0, 1 + 0.15 * f, math.radians(9 * f * (1 if i % 2 else -1)), 1  # spin


def shake(sc, t):
    if sc in CARD_SCENES or sc in ("big_text",):
        a = 9 * math.exp(-t * 7) if t > 0.25 else 0
        return a * math.sin(t * 61), a * math.cos(t * 47)
    return 0, 0


def draw_frame(cr, bg, i, t, T, lv):
    txt, sc, A = BEATS[i]
    d = T["d"]
    z, cdx, cdy, rot = camera(i, sc, t, d)
    tdx, tz, trot, ghosts = transition(i, sc, t)
    sx_, sy_ = shake(sc, t)
    cr.set_source_surface(bg); cr.paint()
    dust(cr, T["start"] + t, cdx + tdx)
    a = min(1.0, t / 0.12) * min(1.0, max(0.0, (d - t) / 0.12))
    cr.push_group()
    SCENES[sc](cr, t, d, A, None)
    scene = cr.pop_group()
    def place(extra_dx, alpha):
        cr.save()
        cr.translate(960 + cdx + tdx + extra_dx + sx_, 520 + cdy + sy_)
        cr.rotate(rot + trot); cr.scale(z * tz, z * tz); cr.translate(-960, -520)
        cr.set_source(scene); cr.paint_with_alpha(alpha)
        cr.restore()
    if ghosts:
        f = 1 - eo(t / 0.35)
        for g in range(ghosts, 0, -1):
            place(-(1 if i % 2 else -1) * 60 * g * f, 0.18 * a)
    place(0, a)
    if lv and sc not in CARD_SCENES:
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
