import math, random
from gfx import *

NAMES = ["", "REACTION", "INTENTION", "BURSTS", "RULES", "ROUTINE", "DELAY",
         "IDENTITY", "ENVIRONMENT", "DETACHMENT", "EFFORTLESS"]
CX, CY = 960, 520
GY = 860  # ground y for most scenes


def seq(t, d, n, start=0.05, end=0.8):
    """times at which n items appear across the beat"""
    return [d * (start + (end - start) * i / max(1, n - 1)) if n > 1 else d * start for i in range(n)]


# ------------------------------------------------------------------ stairs
def draw_stairs(cr, cx, gy, sw, sh, reached, pos, t, hl=(), hl_col=TEAL, a=1.0, fig=True, face="neutral", built=10.0):
    x0 = cx - 5 * sw
    for n in range(1, 11):
        b = clamp(built - (n - 1))
        if b <= 0: continue
        x = x0 + (n - 1) * sw; y = gy - n * sh * eo(b)
        rch = n <= reached
        if n in hl:
            pulse = 0.5 + 0.5 * math.sin(t * 5 - n)
            cr.rectangle(x + 3, y, sw - 6, gy - y); fillc(cr, hl_col, (0.25 + 0.3 * pulse) * a)
        elif rch:
            g = cairo.LinearGradient(0, y, 0, gy)
            g.add_color_stop_rgba(0, *GOLD, (0.95 if n == reached else 0.6) * a); g.add_color_stop_rgba(1, *GOLD, 0.05 * a)
            cr.set_source(g); cr.rectangle(x + 3, y, sw - 6, gy - y); cr.fill()
        else:
            cr.rectangle(x + 3, y, sw - 6, gy - y); fillc(cr, WHITE, 0.05 * a)
        line(cr, x + 3, y, x + sw - 3, y, GOLD if rch else WHITE, 4 if n == reached else 2, a * (1 if rch else 0.3))
        col = DARK if n == reached else (GOLD if rch else WHITE)
        text(cr, str(n), x + sw / 2, y + 36, 24, col, a * (0.9 if rch or n == reached else 0.35))
    if reached >= 1:
        x = x0 + (reached - 1) * sw + sw / 2; y = gy - reached * sh
        glow(cr, x, y, 170, GOLD, 0.3 * a)
    if fig:
        n0 = math.floor(pos); f = pos - n0
        def feet(n):
            if n <= 0: return x0 - 70, gy
            return x0 + (n - 1) * sw + sw / 2, gy - n * sh
        (ax, ay), (bx, by) = feet(n0), feet(n0 + 1 if f > 0 else n0)
        fx = mix(ax, bx, f); fy = mix(ay, by, f) - math.sin(math.pi * f) * 45
        pose = walk_pose(f * 6, 1, 25) if 0 < f < 1 else {}
        person(cr, fx, fy, sw / 95, face=face, a=a, **pose)
        return fx, fy
    return None


def s_stairs(cr, t, d, A, C):
    m = A["mode"]; sw, sh = 104, 58; cx, gy = 1000, 900
    x0 = cx - 5 * sw
    if m == "reveal":
        built = lin(t, 0.2, 0.55 * d) * 10
        draw_stairs(cr, cx, gy, sw, sh, 0, 0, t, built=built)
        f = prog(t, 0.6 * d, 0.5)
        if f > 0:
            n = A["mark"]; x = x0 + n * sw; y = gy - n * sh
            cr.set_dash([14, 10]); line(cr, x, y - 10, x, 160, RED, 4, f); cr.set_dash([])
            with pop(cr, x, 210, popin(t, 0.6 * d)):
                rrect(cr, x - 270, 160, 540, 90, 20); fillc(cr, RED, 0.9)
                text(cr, "MOST PEOPLE STOP HERE", x, 220, 36, WHITE)
    elif m in ("question", "bottom"):
        draw_stairs(cr, cx, gy, sw, sh, 0, 0, t)
        x = x0 + 9 * sw + sw / 2; y = gy - 10 * sh
        if m == "question":
            pulse = 1 + 0.08 * math.sin(t * 5)
            glow(cr, x, y - 90, 200, GOLD, 0.45)
            with pop(cr, x, y - 90, popin(t, 0.3) * pulse):
                text(cr, "?", x, y - 50, 150, GOLD)
            text(cr, "WHICH LEVEL ARE YOU?", 640, 260, 54, WHITE, prog(t, 0.4 * d))
        else:
            f = prog(t, 0.3)
            arrow(cr, x0 - 70, 560 - 30 * math.sin(t * 4), x0 - 70, 690 - 30 * math.sin(t * 4), GOLD, 8, f)
            text(cr, "START HERE", x0 - 70, 520, 44, GOLD, f)
    elif m == "highlight":
        draw_stairs(cr, cx, gy, sw, sh, A["at"], A["at"], t, hl=A["hl"])
        f = prog(t, 0.35 * d)
        n = 6; x = x0 + (n - 1) * sw + sw / 2
        with pop(cr, x, 200, popin(t, 0.35 * d)):
            rrect(cr, x - 330, 150, 660, 96, 22); fillc(cr, TEAL, 0.9)
            text(cr, "WHERE LIFE STARTS TO CHANGE", x, 212, 34, DARK)
    elif m == "top":
        x = x0 + 9 * sw + sw / 2; y = gy - 10 * sh
        cr.save(); cr.translate(x, y - 80)
        for i in range(16):
            an = i * math.pi / 8 + t * 0.4
            cr.move_to(0, 0); cr.arc(0, 0, 900, an, an + 0.09); cr.close_path()
            fillc(cr, GOLD, 0.07)
        cr.restore()
        draw_stairs(cr, cx, gy, sw, sh, 10, 10, t, face="happy")
    elif m == "slip":
        k1, k2 = 0.35 * d, 0.7 * d
        if t < k1: pos, face, reached = 10, "neutral", 10
        elif t < k1 + 0.6:
            f = eio((t - k1) / 0.6); pos, face, reached = 10 - f, "shock", 10
        elif t < k2: pos, face, reached = 9, "sad", 10
        else:
            f = eio(lin(t, k2, k2 + 1.0)); pos, face, reached = 9 + f, "happy" if f > 0.9 else "neutral", 10
        if 9 < pos < 10:
            fpos = pos - 9
        draw_stairs(cr, cx, gy, sw, sh, reached, pos if pos >= 10 or t >= k2 else 9 + (pos - 9), t, face=face)
        if k1 < t < k2 + 0.4:
            with pop(cr, 520, 300, popin(t, k1)):
                rrect(cr, 330, 250, 380, 90, 20); fillc(cr, RED, 0.9); text(cr, "BAD DAY", 520, 310, 44, WHITE)
        if t > k2 + 0.4:
            with pop(cr, 520, 300, popin(t, k2 + 0.4)):
                rrect(cr, 280, 250, 480, 90, 20); fillc(cr, GOLD, 0.95); text(cr, "BACK NEXT DAY", 520, 310, 40, DARK)
    elif m == "outro":
        draw_stairs(cr, cx, gy, sw, sh, 0, 0, t)
        for i, n in enumerate([1, 3, 5]):
            ti = d * (0.25 + 0.25 * i)
            f = popin(t, ti)
            x = x0 + (n - 1) * sw + sw / 2; y = gy - n * sh
            if f > 0:
                with pop(cr, x, y - 70, f):
                    circle(cr, x, y - 70, 42); fillc(cr, GOLD); text(cr, "?", x, y - 50, 56, DARK)
        text(cr, "WHICH LEVEL ARE YOU ON?", 620, 250, 54, WHITE, prog(t, 0.2))
    elif m == "next":
        k = 0.55 * d
        pos = 3 + eio(lin(t, k, k + 1.0))
        draw_stairs(cr, cx, gy, sw, sh, 3 if t < k + 0.5 else 4, pos, t, face="happy" if t > k + 1 else "neutral")
        x = x0 + 3 * sw + sw / 2; y = gy - 4 * sh
        f = prog(t, 0.3 * d)
        arrow(cr, x - 160, y - 210, x - 20, y - 120, GOLD, 7, f)
        text(cr, "JUST THE NEXT STEP", x - 200, y - 240, 46, GOLD, f)


# ------------------------------------------------------------------ level card
def s_level_card(cr, t, d, A, C):
    n = A["n"]
    f = prog(t, 0.0, 0.5)
    # streak
    sx = mix(-400, 2400, lin(t, 0, 0.7))
    g = cairo.LinearGradient(sx - 400, 0, sx, 0)
    g.add_color_stop_rgba(0, *GOLD, 0); g.add_color_stop_rgba(1, *GOLD, 0.35)
    cr.set_source(g); cr.rectangle(sx - 400, 430, 400, 8); cr.fill()
    text(cr, "LEVEL", mix(180, 260, f), 330, 56, GOLD, f, "l")
    with pop(cr, 360, 480, popin(t, 0.1, 0.5)):
        text(cr, f"{n}", 360, 560, 300, WHITE, 1, "c")
    text(cr, NAMES[n], mix(180, 260, prog(t, 0.25, 0.5)), 720, 110, WHITE, prog(t, 0.25, 0.5), "l")
    rrect(cr, 260, 760, 180 * prog(t, 0.4, 0.5), 10, 5); fillc(cr, GOLD)
    # mini stairs
    pos = (n - 1) + eio(lin(t, 0.3, 1.2))
    draw_stairs(cr, 1430, 900, 62, 52, n if t > 0.8 else n - 1, pos, t, face="happy" if t > 1.2 else "neutral")


# ------------------------------------------------------------------ big text
def s_big_text(cr, t, d, A, C):
    lines = A["lines"]; hl = A.get("hl", -1); strike = A.get("strike", -1)
    for r in range(3):
        rad = (t * 140 + r * 260) % 780
        circle(cr, CX, 480, rad); strokec(cr, GOLD, 2, 0.12 * (1 - rad / 780))
    if A.get("top"):
        text(cr, A["top"], CX, 300, 40, GREY, prog(t, 0.0))
    n = len(lines); tt = seq(t, d, n, 0.05, 0.45)
    for i, l in enumerate(lines):
        y = 470 + (i - (n - 1) / 2) * 150
        f = popin(t, tt[i], 0.5)
        col = GOLD if i == hl else WHITE
        if f > 0:
            with pop(cr, CX, y - 35, f):
                font(cr, 100, True)
                size = 100 if tw(cr, l) < 1700 else 100 * 1700 / tw(cr, l)
                w = text(cr, l, CX, y, size, col)
                if i == strike:
                    g = prog(t, tt[i] + 0.8, 0.5)
                    line(cr, CX - w / 2 - 20, y - 35, CX - w / 2 - 20 + (w + 40) * g, y - 35, RED, 12)


# ------------------------------------------------------------------ hook scenes
def s_night_scroll(cr, t, d, A, C):
    day = A.get("day"); sad = A.get("sad")
    # window
    rrect(cr, 260, 150, 300, 260, 12); fillc(cr, (0.95, 0.8, 0.5) if day else (0.05, 0.07, 0.14))
    if day: sun(cr, 410, 280, 45, t)
    else:
        circle(cr, 450, 240, 40); fillc(cr, (0.9, 0.9, 0.8)); circle(cr, 470, 228, 36); fillc(cr, (0.05, 0.07, 0.14))
        for (sx, sy) in [(320, 200), (360, 330), (500, 350), (300, 290)]:
            star(cr, sx, sy, 6, WHITE, 0.6 + 0.4 * math.sin(t * 3 + sx))
    rrect(cr, 260, 150, 300, 260, 12); strokec(cr, WHITE, 6, 0.6)
    line(cr, 410, 150, 410, 410, WHITE, 4, 0.6); line(cr, 260, 280, 560, 280, WHITE, 4, 0.6)
    # bed
    rrect(cr, 420, 640, 1080, 170, 30); fillc(cr, (0.18, 0.2, 0.3))
    rrect(cr, 380, 560, 60, 300, 16); fillc(cr, (0.3, 0.25, 0.22))
    rrect(cr, 450, 580, 200, 70, 30); fillc(cr, WHITE, 0.85)
    # person lying: head on pillow, body under blanket
    hx, hy = 560, 560
    circle(cr, hx, hy, 42); fillc(cr, WHITE)
    lid = 0.6 + 0.4 * math.sin(t * 2) if (sad or day) else 1
    for ex in (-14, 14):
        if (sad or day) and math.sin(t * 2) > 0.3:
            line(cr, hx + ex - 7, hy - 4, hx + ex + 7, hy - 4, DARK, 4)
        else:
            circle(cr, hx + ex, hy - 4, 5); fillc(cr, DARK)
    if sad:
        cr.set_line_width(4); cr.set_source_rgb(*DARK); cr.arc(hx, hy + 24, 10, 1.2 * math.pi, 1.8 * math.pi); cr.stroke()
    else:
        line(cr, hx - 9, hy + 16, hx + 9, hy + 16, DARK, 4)
    rrect(cr, 620, 600, 860, 120, 50); fillc(cr, (0.33, 0.4, 0.62))
    # arm + phone
    line(cr, 700, 620, 640, 470, WHITE, 12)
    phone(cr, 620, 400, 0.85, scroll=t * 1.6, glow_a=1.0 if not day else 0.5, rot=-12)
    glow(cr, hx, hy, 120, BLUE, 0.25)
    # thumb flick
    line(cr, 650, 430 - 30 * abs(math.sin(t * 3)), 650, 470, WHITE, 8, 0.9)
    # clock
    with pop(cr, 1450, 300, popin(t, 0.1)):
        digital_clock(cr, 1450, 300, 1, RED if not day else GOLD)
        text(cr, A["clock"], 1450, 322, 58, RED if not day else GOLD)
    if A.get("label"):
        with pop(cr, 1450, 170, popin(t, 0.3)):
            text(cr, A["label"], 1450, 190, 44, GOLD)


def s_promise(cr, t, d, A, C):
    items = A["items"]
    tt = seq(t, d, len(items), 0.08, 0.7)
    pose = dict(la=30, ra=-30)
    if t > tt[-1]:
        f = prog(t, tt[-1], 0.4); pose = dict(la=30, ra=mix(-30, -160, f), re=mix(-30, -190, f))
    person(cr, 480, 900, 1.6, face="happy", **pose)
    thought(cr, 1240, 470, 760, 540, 600, 520)
    text(cr, "TOMORROW", 1240, 270, 44, GOLD)
    for i, it in enumerate(items):
        y = 360 + i * 100
        f = popin(t, tt[i])
        if f > 0:
            with pop(cr, 1000, y, f):
                checkbox(cr, 960, y - 14, 48, prog(t, tt[i] + 0.25, 0.4))
                text(cr, it, 1010, y, 46, WHITE, 1, "l")
    if t > tt[-1] + 0.3:
        for i in range(10):
            rnd = random.Random(i)
            a = rnd.random() * 2 * math.pi; r = 200 + 260 * lin(t, tt[-1] + 0.3, tt[-1] + 1.5)
            star(cr, 1240 + math.cos(a) * r, 470 + math.sin(a) * r * 0.7, 12, GOLD, 1 - lin(t, tt[-1] + 0.8, tt[-1] + 1.6))


def s_notifications(cr, t, d, A, C):
    msgs = [("New message", BLUE), ("12 new likes", RED), ("Sale ends today!", GOLD), ("You were tagged", TEAL), ("Watch next", GREEN)]
    tt = seq(t, d, len(msgs), 0.05, 0.8)
    pos = [(1320, 260), (1560, 420), (1320, 580), (1580, 730), (1300, 860)]
    cur = max([i for i in range(len(tt)) if t >= tt[i]] + [0])
    buzz = 6 * math.sin(t * 60) * (1 - lin(t - tt[cur], 0, 0.4))
    phone(cr, 1000, 520, 1.6, scroll=t * 0.5, glow_a=0.8, buzz=buzz)
    for i, (m, col) in enumerate(msgs):
        f = popin(t, tt[i])
        if f > 0:
            x, y = pos[i]
            with pop(cr, x, y, f):
                rrect(cr, x - 200, y - 45, 400, 90, 22); fillc(cr, PANEL); rrect(cr, x - 200, y - 45, 400, 90, 22); strokec(cr, col, 3)
                circle(cr, x - 160, y, 20); fillc(cr, col)
                text(cr, m, x - 125, y + 12, 32, WHITE, 1, "l")
    # puppet person reacting
    jerk = math.exp(-6 * (t - tt[cur])) if t >= tt[cur] else 0
    person(cr, 560, 900, 1.6, ra=mix(-20, -100, min(1, jerk * 1.5 + 0.3)), la=25, face="shock" if jerk > 0.3 else "neutral", look=1, lean=-6 * jerk)
    for i in range(3):
        y = 120 + i * 0
    # strings
    for (ox, oy) in [(500, 120), (620, 120)]:
        line(cr, ox, oy, 560 + (ox - 560) * 0.3, 560, WHITE, 2, 0.35)
    rrect(cr, 420, 100, 280, 24, 10); fillc(cr, (0.55, 0.42, 0.32))
    text(cr, "REACTING", 560, 1010 - 60, 0.1, WHITE, 0)


def s_trigger_chain(cr, t, d, A, C):
    pairs = A["pairs"]; tt = seq(t, d, len(pairs), 0.03, 0.66)
    for i, (a_, b_) in enumerate(pairs):
        y = 300 + i * 200
        f = popin(t, tt[i])
        if f <= 0: continue
        with pop(cr, 560, y, f):
            rrect(cr, 380, y - 55, 360, 110, 55); fillc(cr, RED, 0.18); rrect(cr, 380, y - 55, 360, 110, 55); strokec(cr, RED, 4)
            text(cr, a_, 560, y + 18, 50, RED)
        g = prog(t, tt[i] + 0.35, 0.5)
        if g > 0: arrow(cr, 780, y, 780 + 260 * g, y, WHITE, 7, 0.9)
        h = popin(t, tt[i] + 0.7)
        if h > 0:
            with pop(cr, 1330, y, h):
                rrect(cr, 1090, y - 55, 480, 110, 22); fillc(cr, PANEL); rrect(cr, 1090, y - 55, 480, 110, 22); strokec(cr, WHITE, 3, 0.5)
                text(cr, b_, 1330, y + 16, 44, WHITE)
    text(cr, "FEELING", 560, 170, 34, GREY, prog(t, 0)); text(cr, "AUTOMATIC ACTION", 1330, 170, 34, GREY, prog(t, 0))


def s_dopamine(cr, t, d, A, C):
    bx, by = 760, 470
    glow(cr, bx, by, 300, (0.95, 0.55, 0.7), 0.25 + 0.1 * math.sin(t * 4))
    brain(cr, bx, by, 1.6)
    targets = [(1380, 250, "phone"), (1500, 520, "snack"), (1380, 790, "video")]
    tt = seq(t, d, 3, 0.05, 0.4)
    for i, (x, y, kind) in enumerate(targets):
        f = prog(t, tt[i], 0.5)
        if f <= 0: continue
        # traveling bolt
        cr.set_dash([18, 14]); cr.set_dash([18, 14], -t * 120)
        line(cr, bx + 150, by, mix(bx + 150, x - 120, f), mix(by, y, f), GOLD, 5)
        cr.set_dash([])
        h = popin(t, tt[i] + 0.4)
        if h > 0:
            with pop(cr, x, y, h * (1 + 0.05 * math.sin(t * 6 + i))):
                circle(cr, x, y, 100); fillc(cr, PANEL); circle(cr, x, y, 100); strokec(cr, GOLD, 4)
                if kind == "phone": phone(cr, x, y, 0.65, scroll=t)
                elif kind == "snack":
                    rrect(cr, x - 45, y - 60, 90, 120, 14); fillc(cr, RED); text(cr, "SNACK", x, y + 10, 22, WHITE)
                else:
                    rrect(cr, x - 60, y - 40, 120, 80, 14); fillc(cr, RED)
                    cr.move_to(x - 14, y - 22); cr.line_to(x + 22, y); cr.line_to(x - 14, y + 22); cr.close_path(); fillc(cr, WHITE)
    f = prog(t, 0.55 * d)
    if f > 0:
        with pop(cr, bx, 170, popin(t, 0.55 * d)):
            rrect(cr, bx - 300, 120, 600, 96, 24); fillc(cr, GOLD); text(cr, "FASTEST REWARD WINS", bx, 184, 40, DARK)
    lightning(cr, bx + 170, by - 160, 1.2, GOLD, 0.5 + 0.5 * math.sin(t * 8))


def s_versus(cr, t, d, A, C):
    pull = 40 * math.sin(t * 2.2) + 160 * lin(t, 0.4 * d, d)
    person(cr, 520 + pull, 880, 1.6, la=-90, ra=-80, lean=-15, face="strain")
    text(cr, "YOU", 520 + pull, 520, 50, WHITE)
    # rope
    line(cr, 620 + pull, 700, 1150 + pull * 0.2, 700, (0.75, 0.6, 0.4), 10)
    for i in range(6):
        x = 1200 + (i % 3) * 140 + pull * 0.2; y = 880 - (i // 3) * 30
        person(cr, x, y, 1.1 - 0.1 * (i // 3), la=90, ra=80, lean=12, face="happy", col=mixc(WHITE, RED, 0.5), a=0.95)
        if i < 3:
            rrect(cr, x - 22, y - 205, 44, 14, 6); fillc(cr, DARK)  # glasses
    text(cr, "TEAMS OF EXPERTS", 1340, 520, 46, RED, prog(t, 0.2))
    with pop(cr, 960, 330, popin(t, 0.1)):
        text(cr, "VS", 960, 370, 120, GOLD)


def s_notebook(cr, t, d, A, C):
    items = A["items"]; half = 0.55 * d
    # notebook
    nx, ny = 700, 520
    rrect(cr, nx - 330, ny - 360, 660, 720, 20); fillc(cr, (0.94, 0.92, 0.86))
    for i in range(12):
        circle(cr, nx - 330, ny - 320 + i * 58, 12); strokec(cr, (0.4, 0.4, 0.45), 5)
    text(cr, "MY GOALS", nx, ny - 250, 52, DARK)
    tt = seq(t, half, len(items), 0.05, 0.85)
    for i, it in enumerate(items):
        y = ny - 130 + i * 120
        f = lin(t, tt[i], tt[i] + 0.7)
        if f <= 0: continue
        rrect(cr, nx - 260, y - 30, 40, 40, 6); strokec(cr, DARK, 4, 0.7)
        cr.save(); cr.rectangle(nx - 200, y - 60, 480 * f, 90); cr.clip()
        text(cr, it, nx - 200, y, 46, (0.2, 0.25, 0.45), 1, "l", "Inter")
        cr.restore()
        if f < 1:
            # pen
            font(cr, 46, True, "Inter"); px = nx - 200 + min(tw(cr, it), 480) * f
            line(cr, px, y, px + 60, y - 90, GOLD, 12)
    # habit app
    f = popin(t, half)
    if f > 0:
        with pop(cr, 1420, 520, f):
            phone(cr, 1420, 520, 1.9, scroll=0, glow_a=0.6)
            rrect(cr, 1340, 400, 160, 160, 30); fillc(cr, GOLD); check(cr, 1420, 480, 50, 1, DARK, 12)
            p = lin(t, half + 0.4, d - 0.6)
            text(cr, "HABIT APP", 1420, 610, 30, WHITE)
            rrect(cr, 1330, 640, 180, 16, 8); fillc(cr, WHITE, 0.2)
            rrect(cr, 1330, 640, 180 * p, 16, 8); fillc(cr, GREEN)
            text(cr, "INSTALLED" if p >= 1 else f"{int(p * 100)}%", 1420, 700, 28, GREEN if p >= 1 else WHITE)


def s_calendar_nothing(cr, t, d, A, C):
    days = ["MON", "TUE", "WED", "THU"]
    k = min(len(days) - 1, int(lin(t, 0.2, d - 0.3) * len(days)))
    cx, cy = 640, 520
    rrect(cr, cx - 220, cy - 240, 440, 480, 28); fillc(cr, WHITE)
    rrect(cr, cx - 220, cy - 240, 440, 130, 28); fillc(cr, RED); cr.rectangle(cx - 220, cy - 160, 440, 50); fillc(cr, RED)
    text(cr, "THIS WEEK", cx, cy - 165, 40, WHITE)
    with pop(cr, cx, cy + 60, back(lin(t - (0.2 + k * (d - 0.5) / len(days)), 0, 0.35)) if k > 0 else 1):
        text(cr, days[k], cx, cy + 110, 140, DARK)
    # checklist stays empty
    for i in range(4):
        y = 330 + i * 110
        checkbox(cr, 1150, y, 60, 0)
        rrect(cr, 1210, y - 10, 340, 20, 10); fillc(cr, WHITE, 0.25)
    with pop(cr, 1350, 860, popin(t, 0.4 * d)):
        text(cr, "0 / 4 DONE", 1350, 880, 56, RED)


def s_gym_door(cr, t, d, A, C):
    # gym building
    rrect(cr, 1180, 330, 520, 540, 12); fillc(cr, PANEL); rrect(cr, 1180, 330, 520, 540, 12); strokec(cr, WHITE, 4, 0.5)
    rrect(cr, 1240, 360, 400, 100, 12); fillc(cr, RED); text(cr, "GYM", 1440, 432, 70, WHITE)
    dumbbell(cr, 1440, 530, 1.1)
    door(cr, 1440, 870)
    person(cr, 520, 880, 1.6, ra=-110, re=-170, la=20, face="neutral", look=-1)
    phone(cr, 440, 600, 0.45, scroll=t)
    tt = seq(t, d, 5, 0.05, 0.6)
    for i in range(5):
        f = popin(t, tt[i])
        if f > 0:
            x = 360 + i * 100; y = 400 - 20 * math.sin(t * 3 + i)
            with pop(cr, x, y, f): star(cr, x, y, 36, GOLD)
    f = prog(t, 0.65 * d, 0.6)
    if f > 0:
        cr.set_dash([16, 12]); line(cr, 640, 800, mix(640, 1280, f), 800, WHITE, 4, 0.6); cr.set_dash([])
        cross(cr, 1000, 720, 40, prog(t, 0.65 * d + 0.5, 0.5))
        text(cr, "NEVER GOES IN", 960, 680, 40, RED, prog(t, 0.65 * d + 0.5))


def s_fake_progress(cr, t, d, A, C):
    f1 = eo(lin(t, 0.15 * d, 0.55 * d)) * 0.88
    bar(cr, 520, 380, 880, 70, f1, GOLD, "HOW IT FEELS", f"{int(f1 * 100)}%")
    blink = 0.6 + 0.4 * math.sin(t * 7)
    bar(cr, 520, 640, 880, 70, 0.0, RED, "ACTUAL PROGRESS", "0%")
    if t > 0.55 * d:
        text(cr, "0%", 1400, 618, 34, RED, blink, "r")
    brain(cr, 300, 420, 0.8)
    for i in range(5):
        rnd = random.Random(i); a = rnd.random() * 6.28
        r = 90 + 40 * ((t * 1.5 + i * 0.3) % 1)
        star(cr, 300 + math.cos(a) * r, 400 + math.sin(a) * r, 10, GOLD, 1 - ((t * 1.5 + i * 0.3) % 1))
    with pop(cr, 960, 860, popin(t, 0.6 * d)):
        rrect(cr, 610, 805, 700, 100, 24); fillc(cr, RED, 0.9); text(cr, "PROGRESS WITHOUT PROGRESS", 960, 870, 38, WHITE)


def s_burst_triggers(cr, t, d, A, C):
    items = A["items"]; tt = seq(t, d, 3, 0.05, 0.4)
    for i, it in enumerate(items):
        f = popin(t, tt[i]); x = 460 + i * 500; y = 300
        if f <= 0: continue
        with pop(cr, x, y, f):
            rrect(cr, x - 190, y - 110, 380, 220, 26); fillc(cr, PANEL); rrect(cr, x - 190, y - 110, 380, 220, 26); strokec(cr, RED, 4)
            if i == 0:
                for sx in (-1, 1):
                    cr.save(); cr.translate(x + sx * 8, y - 20); cr.rotate(sx * 0.15)
                    cr.move_to(0, 40); cr.curve_to(sx * -70, -10, sx * -30, -60, 0, -25); cr.close_path(); fillc(cr, RED); cr.restore()
            elif i == 1:
                rrect(cr, x - 60, y - 60, 120, 80, 12); fillc(cr, WHITE); circle(cr, x, y - 20, 26); fillc(cr, DARK)
            else:
                text(cr, "2027", x, y + 0, 64, GOLD)
            text(cr, it, x, y + 80, 34, WHITE)
    k = 0.5 * d
    if t > k:
        tt2 = t - k
        x = mix(-100, 2100, ((tt2 * 0.35) % 1.0))
        for j in range(5):
            line(cr, x - 120 - j * 30, 740 + j * 22 - 60, x - 220 - j * 40, 740 + j * 22 - 60, GOLD, 5, 0.6)
        person(cr, x, 900, 1.5, face="happy", **run_pose(tt2))
        with pop(cr, 960, 560, popin(t, k)):
            text(cr, "UNSTOPPABLE!", 960, 590, 90, GOLD)


def s_gym_week(cr, t, d, A, C):
    days = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]
    tt = seq(t, d, 7, 0.08, 0.85)
    for i, dd in enumerate(days):
        x = 380 + i * 195; y = 260
        rrect(cr, x - 80, y - 80, 160, 160, 20); fillc(cr, PANEL)
        text(cr, dd, x, y - 30, 30, GREY)
        check(cr, x, y + 25, 50, prog(t, tt[i], 0.35), GOLD, 10)
    lift = 0.5 + 0.5 * math.sin(t * 5)
    ang = mix(118, 158, lift); sc = 1.7
    person(cr, 760, 920, sc, la=ang, ra=-ang, face="strain")
    shy = 920 - sc * 80 - sc * 75 + sc * 6
    hand_y = shy - math.cos(math.radians(180 - ang)) * 82 * sc
    hand_dx = math.sin(math.radians(180 - ang)) * 82 * sc
    line(cr, 760 - hand_dx, hand_y, 760 + hand_dx, hand_y, WHITE, 8)
    dumbbell(cr, 760, hand_y, 1.2 + 0.0 * lift)
    # spotless room sparkle
    rrect(cr, 1150, 520, 480, 340, 20); fillc(cr, PANEL); text(cr, "ROOM", 1390, 580, 34, GREY)
    rrect(cr, 1200, 700, 380, 110, 20); fillc(cr, (0.33, 0.4, 0.62))
    for i in range(4):
        tw_ = (t * 1.3 + i * 0.25) % 1
        star(cr, 1230 + i * 110, 650 + 30 * math.sin(i * 2), 16 * math.sin(tw_ * math.pi), WHITE)
    k = sum(1 for x in tt if t >= x)
    text(cr, f"DAY {max(1, k)}", 1390, 960, 50, GOLD)


def s_battery(cr, t, d, A, C):
    lvl = 1 - eio(lin(t, 0.15 * d, 0.8 * d))
    flick = 1 if lvl > 0.05 else (0.4 + 0.6 * (math.sin(t * 25) > 0))
    battery(cr, 1250, 470, 520, 240, lvl, flick, A["label"])
    text(cr, f"{int(lvl * 100)}%", 1250, 490, 64, DARK if lvl > 0.3 else WHITE)
    f = lin(t, 0.4 * d, 0.85 * d)
    if f < 0.5:
        person(cr, 560, 880, 1.7, lean=mix(0, 25, f * 2), la=mix(20, 5, f * 2), ra=mix(-20, -5, f * 2), face="tired" if f > 0.2 else "neutral")
    else:
        person(cr, 560, 880, 1.7, sit=True, lean=30, la=10, ra=-10, face="sad")
    if lvl < 0.15:
        text(cr, "...and so does everything else", 960, 220, 46, GREY, prog(t, 0.8 * d))


def s_weather_house(cr, t, d, A, C):
    k = 0.45 * d
    storm = eio(lin(t, k, k + 1.2))
    sun(cr, 1450, 230, 70, t, 1 - storm)
    bob = 12 * math.sin(t * 1.5) + storm * 25 * math.sin(t * 9)
    cloud(cr, 900, 760 + bob, 3.2, (0.85, 0.88, 0.95), 1)
    cr.save(); cr.translate(900, 660 + bob); cr.rotate(storm * 0.12 * math.sin(t * 6))
    house(cr, 0, 0, 1.6, WHITE, 1, lit=1 - storm); cr.restore()
    for i in range(3):
        x = mix(2300, 600 + i * 420, storm)
        cloud(cr, x, 220 + 30 * i, 1.6, (0.35, 0.38, 0.48), 0.95)
    if storm > 0.3:
        for i in range(40):
            rnd = random.Random(i)
            x = 450 + rnd.random() * 1100; y = (220 + ((t * 900 + rnd.random() * 800) % 700))
            line(cr, x, y, x - 10, y + 30, BLUE, 3, 0.6 * storm)
    with pop(cr, 960, 1000 - 90, popin(t, 0.15)):
        rrect(cr, 610, 845, 700, 0, 0)
    text(cr, "MOTIVATION = WEATHER", 470, 160 + 0, 48, GOLD, prog(t, 0.2), "c")


def s_fuel_gauge(cr, t, d, A, C):
    # gauge
    gx, gy, r = 620, 560, 230
    cr.new_path(); cr.set_line_width(26); cr.set_line_cap(cairo.LINE_CAP_ROUND)
    cr.new_path(); cr.set_source_rgba(*RED, 0.9); cr.arc(gx, gy, r, math.pi, math.pi * 1.3); cr.stroke()
    cr.new_path(); cr.set_source_rgba(*GOLD, 0.9); cr.arc(gx, gy, r, math.pi * 1.3, math.pi * 1.65); cr.stroke()
    cr.new_path(); cr.set_source_rgba(*GREEN, 0.9); cr.arc(gx, gy, r, math.pi * 1.65, math.pi * 2); cr.stroke()
    lvl = 1 - eio(lin(t, 0.1 * d, 0.5 * d))
    an = math.pi + lvl * math.pi + 0.05 * math.sin(t * 20) * (lvl < 0.05)
    line(cr, gx, gy, gx + math.cos(an) * r * 0.85, gy + math.sin(an) * r * 0.85, WHITE, 10)
    circle(cr, gx, gy, 22); fillc(cr, WHITE)
    text(cr, "E", gx - r, gy + 70, 50, RED); text(cr, "F", gx + r, gy + 70, 50, GREEN)
    text(cr, "MOTIVATION", gx, gy + 150, 48, WHITE)
    k = 0.55 * d
    f = popin(t, k)
    if f > 0:
        with pop(cr, 1400, 560, f):
            glow(cr, 1400, 520, 330, GOLD, 0.35)
            rrect(cr, 1260, 300, 280, 420, 30); fillc(cr, GOLD)
            rrect(cr, 1300, 350, 200, 120, 14); fillc(cr, DARK)
            text(cr, "SYSTEMS", 1400, 600, 48, DARK)
            line(cr, 1540, 400, 1620, 420, GOLD, 14); line(cr, 1620, 420, 1620, 640, GOLD, 14)
        text(cr, "THE RIGHT FUEL", 1400, 830, 52, GOLD, prog(t, k + 0.3))
    if t < k:
        text(cr, "WRONG FUEL", gx, 220, 64, RED, prog(t, 0.3 * d))


def s_rules_board(cr, t, d, A, C):
    items = A["items"]; tt = seq(t, d, len(items), 0.2, 0.75)
    board(cr, 1080, 520, 1100, 660, "MY RULES")
    for i, it in enumerate(items):
        y = 400 + i * 150
        f = popin(t, tt[i])
        if f <= 0: continue
        with pop(cr, 700, y, f):
            circle(cr, 640, y - 16, 36); fillc(cr, GOLD); text(cr, str(i + 1), 640, y, 40, DARK)
            text(cr, it, 710, y, 52, WHITE, 1, "l")
    person(cr, 300, 900, 1.6, ra=-120, re=-110, la=20, face="happy")


def s_decision_fatigue(cr, t, d, A, C):
    qs = ["What to eat?", "Gym today?", "Reply now?", "Snooze?", "Which shirt?", "One more video?"]
    tt = seq(t, d, len(qs), 0.3, 0.75)
    hit = sum(1 for x in tt if t > x + 0.6)
    shield = prog(t, 0.05, 0.5) * (1 if t < 0.3 * d else 0)
    lvl = 1 - hit / len(qs) * 0.85
    person(cr, 960, 920, 1.7, face="tired" if lvl < 0.5 else "neutral")
    battery(cr, 960, 330, 260, 110, lvl, 1)
    text(cr, "MENTAL ENERGY", 960, 230, 36, GREY)
    if t < 0.3 * d:
        with pop(cr, 960, 560, popin(t, 0.1)):
            rrect(cr, 640, 500, 640, 110, 30); fillc(cr, GOLD); text(cr, "THE RULE DECIDES", 960, 572, 46, DARK)
    for i, q in enumerate(qs):
        side = -1 if i % 2 == 0 else 1
        f = eio(lin(t, tt[i], tt[i] + 0.6))
        if f <= 0 or f >= 1: continue
        y = 450 + (i // 2) * 130
        x = mix(960 + side * 820, 960 + side * 200, f)
        rrect(cr, x - 150, y - 40, 300, 80, 24); fillc(cr, PANEL); rrect(cr, x - 150, y - 40, 300, 80, 24); strokec(cr, RED, 3)
        text(cr, q, x, y + 12, 32, WHITE)


def s_cake_break(cr, t, d, A, C):
    k1 = 0.3 * d; k2 = 0.55 * d
    fall = eio(lin(t, k2, k2 + 1.2))
    cr.save(); cr.translate(760, 480 + fall * 800); cr.rotate(fall * 0.6)
    board(cr, 0, 0, 760, 520, "MY RULES", 1 - fall * 0.5)
    for i, it in enumerate(["No phone after 10 PM", "Gym: Mon / Wed / Fri", "No sugar on weekdays"]):
        y = -60 + i * 110
        text(cr, it, -310, y, 42, WHITE, 1, "l")
    cross(cr, 300, 180, 36, prog(t, k1 + 0.3, 0.5))
    cr.restore()
    cx = mix(2100, 1500, eo(lin(t, k1 - 0.3, k1 + 0.3)))
    cake(cr, cx, 520, 1.6)
    text(cr, "TUESDAY", 1500, 360, 44, GREY, prog(t, k1))
    if t > k2:
        with pop(cr, 960, 230, popin(t, k2 + 0.3)):
            rrect(cr, 610, 170, 700, 110, 26); fillc(cr, RED); text(cr, "\"THE DAY IS RUINED\"", 960, 245, 46, WHITE)
        person(cr, 400, 920, 1.5, la=150, ra=-150, face="shock")


def s_guardrail(cr, t, d, A, C):
    # mountain
    cr.move_to(0, 1080); cr.line_to(500, 420); cr.line_to(900, 760); cr.line_to(1400, 300); cr.line_to(1920, 900); cr.line_to(1920, 1080); cr.close_path()
    fillc(cr, (0.13, 0.16, 0.24))
    # road curve
    pts = [(100, 980), (600, 860), (1000, 820), (1350, 700), (1800, 640)]
    cr.move_to(*pts[0])
    for p in pts[1:]: cr.line_to(*p)
    strokec(cr, (0.3, 0.32, 0.38), 60)
    cr.set_dash([30, 30]); cr.move_to(*pts[0])
    for p in pts[1:]: cr.line_to(*p)
    strokec(cr, GOLD, 4, 0.7); cr.set_dash([])
    # guardrail along edge
    for i in range(20):
        f = i / 19; seg = min(3, int(f * 4)); g = f * 4 - seg
        x = mix(pts[seg][0], pts[seg + 1][0], g); y = mix(pts[seg][1], pts[seg + 1][1], g) + 50
        line(cr, x, y, x, y - 40, WHITE, 6, 0.8)
    for s in range(4):
        line(cr, pts[s][0], pts[s][1] + 18, pts[s + 1][0], pts[s + 1][1] + 18, WHITE, 6, 0.8)
    # car
    f = lin(t, 0.1 * d, 0.9 * d); seg = min(3, int(f * 4)); g = f * 4 - seg
    x = mix(pts[seg][0], pts[seg + 1][0], g); y = mix(pts[seg][1], pts[seg + 1][1], g)
    wob = 0
    if 0.45 < f < 0.6:
        wob = 30 * math.sin((f - 0.45) / 0.15 * math.pi)
        for i in range(8):
            a = i * 0.8; star(cr, x + math.cos(a) * 60, y + 40 + math.sin(a) * 30, 10, GOLD, 0.9)
    cr.save(); cr.translate(x, y - 25 + wob)
    rrect(cr, -60, -30, 120, 50, 14); fillc(cr, RED); rrect(cr, -35, -55, 70, 30, 10); fillc(cr, RED)
    circle(cr, -35, 22, 16); fillc(cr, DARK); circle(cr, 35, 22, 16); fillc(cr, DARK)
    cr.restore()
    with pop(cr, 960, 200, popin(t, 0.2)):
        text(cr, "RULES = GUARDRAILS", 960, 230, 72, GOLD)


def s_routine_loop(cr, t, d, A, C):
    items = A["items"]; cx, cy, r = 960, 520, 300
    cr.set_line_width(8); cr.set_source_rgba(*WHITE, 0.2); circle(cr, cx, cy, r); cr.stroke()
    an = t * 1.6
    cr.new_path(); cr.set_source_rgba(*GOLD, 0.9); cr.arc(cx, cy, r, an - 1.2 - math.pi / 2, an - math.pi / 2); cr.stroke()
    dx, dy = cx + math.cos(an - math.pi / 2) * r, cy + math.sin(an - math.pi / 2) * r
    glow(cr, dx, dy, 60, GOLD, 0.6); circle(cr, dx, dy, 16); fillc(cr, GOLD)
    for i, it in enumerate(items):
        a = i * 2 * math.pi / len(items)
        x, y = cx + math.sin(a) * r, cy - math.cos(a) * r
        diff = ((an - a) % (2 * math.pi))
        lit = math.exp(-diff * 2)
        f = popin(t, 0.1 + i * 0.15)
        with pop(cr, x, y, f * (1 + 0.15 * lit)):
            circle(cr, x, y, 85); fillc(cr, mixc(PANEL, GOLD, lit)); circle(cr, x, y, 85); strokec(cr, GOLD, 4)
            text(cr, it, x, y + 12, 32, DARK if lit > 0.5 else WHITE)
    person(cr, cx, cy + 140, 1.1, face="happy", **walk_pose(t, 6, 20))
    text(cr, "AUTOPILOT", cx, cy + 190, 40, GOLD, prog(t, 0.4 * d))


def s_desk_auto(cr, t, d, A, C):
    ground(cr, 880)
    # bed left, desk right
    rrect(cr, 180, 760, 420, 100, 20); fillc(cr, (0.18, 0.2, 0.3)); rrect(cr, 180, 720, 120, 60, 26); fillc(cr, WHITE, 0.8)
    table(cr, 1450, 740, 420); laptop(cr, 1450, 726, 1.1, glow_a=1)
    k1 = 0.15 * d; k2 = 0.6 * d
    ring = math.sin(t * 40) * 6 if t < k1 + 0.6 else 0
    clock_face(cr, 420, 360 + ring, 90, 6.0 + t / 600)
    text(cr, "6:00 AM", 420, 510, 40, GOLD)
    if t < k2:
        f = eio(lin(t, k1, k2))
        x = mix(420, 1250, f)
        person(cr, x, 880, 1.5, face="tired" if f < 0.5 else "neutral", **walk_pose(t * (1 if 0 < f < 1 else 0), 7, 22))
    else:
        typ = math.sin(t * 18) * 6
        person(cr, 1250, 880, 1.5, sit=True, la=-60, le=-95 + typ, ra=-70, re=-100 - typ, face="neutral", look=1)
        with pop(cr, 1100, 300, popin(t, k2 + 0.3)):
            thought(cr, 1100, 300, 520, 150, 1230, 560)
            text(cr, "Wait... I'm already here?", 1100, 316, 34, WHITE)


def s_autopilot_road(cr, t, d, A, C):
    # perspective road
    cr.move_to(860, 300); cr.line_to(1060, 300); cr.line_to(1600, 1080); cr.line_to(320, 1080); cr.close_path(); fillc(cr, (0.18, 0.2, 0.26))
    for i in range(8):
        p = ((i / 8) + t * 0.6) % 1
        y = 300 + 780 * p ** 2; hh = 10 + 70 * p ** 2; w = 4 + 12 * p
        cr.rectangle(960 - w / 2, y, w, hh); fillc(cr, GOLD, 0.8)
    for side in (-1, 1):
        for i in range(6):
            p = ((i / 6) + t * 0.6) % 1
            y = 300 + 780 * p ** 2; x = 960 + side * (120 + 900 * p ** 2)
            line(cr, x, y, x, y - 30 - 120 * p, (0.3, 0.7, 0.45), 6 + 14 * p)
    # car back
    rrect(cr, 820, 720, 280, 140, 30); fillc(cr, RED)
    rrect(cr, 860, 660, 200, 80, 20); fillc(cr, (0.5, 0.2, 0.2))
    circle(cr, 850, 810, 14); fillc(cr, GOLD); circle(cr, 1070, 810, 14); fillc(cr, GOLD)
    text(cr, "HOME", 960, 230, 1, WHITE, 0)
    with pop(cr, 1450, 300, popin(t, 0.3 * d)):
        thought(cr, 1450, 300, 520, 160, 1060, 660)
        text(cr, "How did I get here?", 1450, 316, 36, WHITE)
    with pop(cr, 400, 230, popin(t, 0.1)):
        rrect(cr, 200, 180, 400, 100, 24); fillc(cr, GOLD); text(cr, "AUTOPILOT", 400, 248, 48, DARK)


def s_habit_bars(cr, t, d, A, C):
    ox, oy, w, h = 380, 820, 1200, 520
    line(cr, ox, oy, ox + w, oy, WHITE, 4, 0.6); line(cr, ox, oy, ox, oy - h, WHITE, 4, 0.6)
    text(cr, "WEEKS  →  MONTHS", ox + w / 2, oy + 70, 36, GREY)
    f = eio(lin(t, 0.15 * d, 0.85 * d))
    n = 60
    cr.move_to(ox, oy - h * 0.6)
    for i in range(int(n * f) + 1):
        x = ox + w * i / n; cr.line_to(x, oy - h * 0.6)
    strokec(cr, WHITE, 8)
    cr.move_to(ox, oy - h * 0.95)
    for i in range(int(n * f) + 1):
        u = i / n; cr.line_to(ox + w * u, oy - h * (0.15 + 0.8 * math.exp(-4 * u)))
    strokec(cr, GOLD, 8)
    text(cr, "THE WORK", ox + w + 20, oy - h * 0.6 + 12, 34, WHITE, f, "l")
    text(cr, "THE EFFORT", ox + w + 20, oy - h * 0.18 + 12, 34, GOLD, f, "l")
    if t > 0.75 * d:
        cr.save(); cr.translate(1650, 240); cr.rotate(t * 1.5)
        for i in range(8):
            cr.rotate(math.pi / 4); cr.rectangle(-16, -90, 32, 40); fillc(cr, GOLD)
        circle(cr, 0, 0, 65); fillc(cr, GOLD); circle(cr, 0, 0, 25); fillc(cr, DARK)
        cr.restore()
        text(cr, "AUTOMATIC", 1650, 400, 40, GOLD, prog(t, 0.75 * d))


def s_hundred_dots(cr, t, d, A, C):
    f = lin(t, 0.05 * d, 0.8 * d); k = int(f * 100)
    for i in range(100):
        r, c = divmod(i, 10)
        x = 560 + c * 90; y = 170 + r * 70
        on = i < k
        circle(cr, x, y, 22 if on else 18); fillc(cr, GOLD if on else WHITE, 0.95 if on else 0.12)
    text(cr, f"{k}", 1620, 520, 160, GOLD)
    text(cr, "SMALL WINS", 1620, 600, 44, WHITE)
    if k >= 100:
        glow(cr, 960, 520, 700, GOLD, 0.2 * (0.6 + 0.4 * math.sin(t * 4)))


def s_two_choices(cr, t, d, A, C):
    line(cr, 960, 140, 960, 900, WHITE, 3, 0.3)
    text(cr, "GOOD NOW", 480, 210, 60, RED); text(cr, "BETTER LATER", 1440, 210, 60, GOLD)
    k = 0.35 * d
    # party vs exam
    for i in range(4):
        a = t * 2 + i * 1.6
        star(cr, 480 + math.cos(a) * 170, 420 + math.sin(a) * 60, 18, [RED, BLUE, GOLD, TEAL][i])
    circle(cr, 480, 420, 70); fillc(cr, (0.75, 0.75, 0.85)); text(cr, "PARTY", 480, 540, 40, WHITE)
    rrect(cr, 1340, 330, 200, 240, 12); fillc(cr, WHITE)
    for i in range(4): rrect(cr, 1365, 370 + i * 40, 150, 12, 6); fillc(cr, GREY)
    with pop(cr, 1500, 540, popin(t, k)):
        text(cr, "A+", 1500, 560, 70, RED)
    # shopping vs jar
    k2 = 0.65 * d
    if t > k2 - 0.5:
        rrect(cr, 420, 640, 120, 140, 10); fillc(cr, RED, 0.85); cr.arc(480, 640, 40, math.pi, 0); strokec(cr, RED, 8)
        text(cr, "SPEND", 480, 840, 40, WHITE)
        rrect(cr, 1370, 620, 140, 170, 30); strokec(cr, WHITE, 6)
        fill = lin(t, k2, d - 0.2)
        cr.save(); rrect(cr, 1370, 620, 140, 170, 30); cr.clip()
        for i in range(int(fill * 12)):
            coin(cr, 1395 + (i % 3) * 45, 770 - (i // 3) * 30, 20)
        cr.restore(); text(cr, "SAVE", 1440, 840, 40, GOLD)
    # person chooses right
    x = mix(960, 1180, eio(lin(t, 0.15 * d, 0.5 * d)))
    person(cr, x, 960, 1.1, face="happy", look=1, **(walk_pose(t, 6, 18) if 0.15 * d < t < 0.5 * d else {}))


def s_marshmallow(cr, t, d, A, C):
    ph = A["phase"]
    table(cr, 960, 720, 520)
    person(cr, 760, 880, 1.2, sit=True, la=-60, ra=-80, face="strain" if ph == 1 else "happy", look=1)
    rrect(cr, 900, 680, 160, 30, 12); fillc(cr, WHITE, 0.8)
    rrect(cr, 945, 630, 70, 55, 18); fillc(cr, WHITE)
    # timer
    p = (t / d) if ph == 1 else 1
    cr.set_line_width(14); cr.set_source_rgba(*WHITE, 0.15); circle(cr, 1500, 300, 110); cr.stroke()
    cr.new_path(); cr.set_source_rgba(*GOLD, 1); cr.arc(1500, 300, 110, -math.pi / 2, -math.pi / 2 + 2 * math.pi * p); cr.stroke()
    text(cr, f"{int(15 * p)}:00" if ph == 1 else "15:00", 1500, 322, 56, WHITE)
    text(cr, "MINUTES", 1500, 460, 30, GREY)
    with pop(cr, 640, 300, popin(t, 0.3)):
        thought(cr, 640, 300, 460, 200, 760, 600)
        if ph == 1:
            text(cr, "1 now", 520, 315, 44, WHITE)
            text(cr, "or", 640, 315, 34, GREY)
            text(cr, "2 later?", 770, 315, 44, GOLD)
        else:
            text(cr, "Will it really come?", 640, 316, 38, WHITE)
    if ph == 2:
        k = 0.4 * d
        f = eio(lin(t, k, k + 1.0))
        pp = dict(ra=-100, la=20); pp.update(walk_pose(t, 6) if f < 1 else {})
        person(cr, mix(1900, 1250, f), 880, 1.6, face="happy", look=-1, **pp)
        if f >= 1:
            with pop(cr, 1040, 655, popin(t, k + 1.0)):
                rrect(cr, 1020, 630, 70, 55, 18); fillc(cr, WHITE)
            with pop(cr, 960, 160, popin(t, k + 1.3)):
                rrect(cr, 760, 105, 400, 100, 24); fillc(cr, GOLD); text(cr, "TRUST", 960, 175, 56, DARK)


def s_seed_tree(cr, t, d, A, C):
    ground(cr, 860, 300, 1620, 0.5)
    cr.rectangle(300, 860, 1320, 60); fillc(cr, (0.3, 0.22, 0.16), 0.8)
    g = eio(lin(t, 0.25 * d, 0.8 * d))
    if g <= 0:
        cr.save(); cr.translate(960, 850); cr.scale(1, 0.7); circle(cr, 0, 0, 18); fillc(cr, (0.75, 0.55, 0.3)); cr.restore()
    tree(cr, 960, 860, g, t, fruit=lin(t, 0.75 * d, d))
    # watering can
    if t < 0.5 * d:
        cr.save(); cr.translate(1250, 560); cr.rotate(-0.4)
        rrect(cr, -70, -50, 140, 100, 20); fillc(cr, TEAL); line(cr, -70, -20, -150, -60, TEAL, 14); cr.restore()
        for i in range(8):
            p = (t * 2 + i / 8) % 1
            circle(cr, 1110 - 60 * p, 590 + 250 * p, 6); fillc(cr, BLUE, 1 - p)
    text(cr, "EFFORT", 600, 300, 52, WHITE, prog(t, 0.1)); arrow(cr, 760, 284, 1120, 284, GOLD, 7, prog(t, 0.5 * d))
    text(cr, "PAYOFF", 1300, 300, 52, GOLD, prog(t, 0.75 * d))


def s_boredom_timer(cr, t, d, A, C):
    table(cr, 1100, 760, 460)
    vib = 5 * math.sin(t * 50) * (math.sin(t * 2) > 0.5)
    phone(cr, 1180, 700, 0.5, glow_a=0.8 if math.sin(t * 2) > 0.5 else 0.2, rot=90, buzz=vib)
    reach = max(0, math.sin(t * 1.3)) ** 3
    person(cr, 760, 900, 1.5, sit=True, ra=mix(-20, -75, reach), re=mix(-20, -85, reach), la=20, face="strain" if reach > 0.5 else "neutral", look=1)
    rem = 600 * (1 - t / d)
    text(cr, f"{int(rem // 60):02d}:{int(rem % 60):02d}", 960, 330, 160, GOLD)
    text(cr, "10 MINUTES. NO PHONE.", 960, 180, 52, WHITE, prog(t, 0.1))


def s_mirror(cr, t, d, A, C):
    k = 0.45 * d
    # mirror
    rrect(cr, 1150, 160, 520, 740, 260); fillc(cr, (0.14, 0.2, 0.3)); rrect(cr, 1150, 160, 520, 740, 260); strokec(cr, GOLD, 10)
    tall = eio(lin(t, k + 0.5, k + 1.5))
    cr.save(); rrect(cr, 1150, 160, 520, 740, 260); cr.clip()
    person(cr, 1410, 880, 1.5 + 0.35 * tall, face="happy" if tall > 0.5 else "neutral", look=-1, col=mixc(WHITE, GOLD, tall), a=0.9)
    if tall > 0.5:
        dumbbell(cr, 1410, 880 - 120, 0.8, GOLD)
    cr.restore()
    person(cr, 560, 900, 1.6, look=1, face="happy" if t > k else "neutral")
    f1 = popin(t, 0.1)
    with pop(cr, 560, 260, f1):
        bubble(cr, 560, 260, 700, 120, tail=(600, 400))
        text(cr, "\"I'm TRYING to go to the gym.\"", 560, 274, 34, GREY)
        if t > k - 0.4:
            g = prog(t, k - 0.4, 0.4); line(cr, 230, 262, 230 + 660 * g, 262, RED, 8)
    if t > k:
        with pop(cr, 640, 470, popin(t, k)):
            bubble(cr, 640, 470, 680, 120, col=GOLD, border=GOLD)
            text(cr, "\"I'm someone who TRAINS.\"", 640, 484, 38, DARK)


def s_votes(cr, t, d, A, C):
    # ballot box
    rrect(cr, 560, 500, 400, 340, 20); fillc(cr, PANEL); rrect(cr, 560, 500, 400, 340, 20); strokec(cr, WHITE, 4, 0.6)
    rrect(cr, 660, 495, 200, 16, 8); fillc(cr, DARK)
    text(cr, "VOTES", 760, 700, 50, WHITE)
    n = 8; tt = seq(t, d, n, 0.05, 0.75)
    for i in range(n):
        f = lin(t, tt[i], tt[i] + 0.7)
        if 0 < f < 1:
            y = mix(150, 500, eio(f))
            cr.save(); cr.translate(760, y); cr.rotate(0.1 * math.sin(i))
            rrect(cr, -80, -50, 160, 100, 10); fillc(cr, WHITE); check(cr, 0, 0, 40, 1, GREEN, 8); cr.restore()
    k = sum(1 for x in tt if t > x + 0.7)
    bar(cr, 1120, 480, 560, 60, k / n, GOLD, "I'M DISCIPLINED", f"{int(k / n * 100)}%")
    text(cr, "Every kept promise = 1 vote", 1400, 680, 36, GREY, prog(t, 0.2))


def s_question_swap(cr, t, d, A, C):
    k = 0.42 * d
    if t < k:
        person(cr, 960, 920, 1.6, face="sad")
        with pop(cr, 960, 330, popin(t, 0.1)):
            text(cr, "SKIPPING =", 960, 300, 70, WHITE)
            text(cr, "BETRAYING YOURSELF", 960, 400, 80, RED)
    else:
        f = popin(t, k)
        with pop(cr, 960, 330, f):
            w = text(cr, "\"Do I feel like it?\"", 960, 340, 70, GREY)
            g = prog(t, k + 0.8, 0.5); line(cr, 960 - w / 2 - 20, 315, 960 - w / 2 - 20 + (w + 40) * g, 315, RED, 10)
        with pop(cr, 960, 620, popin(t, k + 1.3)):
            rrect(cr, 260, 540, 1400, 160, 30); fillc(cr, GOLD)
            text(cr, "\"What would someone like me do?\"", 960, 640, 62, DARK)


def s_environment_room(cr, t, d, A, C):
    ground(cr, 880)
    k = seq(t, d, 3, 0.05, 0.6)
    # kitchen shelf with junk
    rrect(cr, 200, 380, 420, 20, 6); fillc(cr, (0.55, 0.42, 0.32))
    gone = prog(t, k[0] + 0.8, 0.4)
    for i, (col, lab) in enumerate([(RED, "SODA"), (GOLD, "CHIPS"), ((0.9, 0.45, 0.6), "CANDY")]):
        x = 270 + i * 140
        with pop(cr, x, 320, 1 - gone):
            rrect(cr, x - 50, 250, 100, 130, 14); fillc(cr, col); text(cr, lab, x, 330, 22, WHITE)
    if 0 < gone < 1:
        for i in range(10):
            a = i * 0.63; r = 120 * gone
            circle(cr, 410 + math.cos(a) * r * 1.6, 320 + math.sin(a) * r, 12 * (1 - gone)); fillc(cr, WHITE, 0.8)
    text(cr, "NOTHING TO RESIST", 410, 470, 32, GREEN, gone)
    # desk + phone flying away
    table(cr, 960, 740, 360); laptop(cr, 960, 726, 0.9, glow_a=0.6)
    person(cr, 830, 880, 1.3, sit=True, la=-60, ra=-70, look=1, face="happy")
    f = eio(lin(t, k[1], k[1] + 1.2))
    px = mix(1080, 1500, f); py = 700 - math.sin(f * math.pi) * 300
    rrect(cr, 1420, 560, 200, 180, 12); strokec(cr, WHITE, 4, 0.6); text(cr, "OTHER ROOM", 1520, 790, 28, GREY)
    phone(cr, px, py, 0.35, rot=f * 360)
    # bed + gym clothes
    h = popin(t, k[2])
    if h > 0:
        with pop(cr, 1650, 300, h):
            cr.move_to(1590, 230); cr.line_to(1620, 210); cr.line_to(1680, 210); cr.line_to(1710, 230); cr.line_to(1690, 260); cr.line_to(1680, 250)
            cr.line_to(1680, 340); cr.line_to(1620, 340); cr.line_to(1620, 250); cr.line_to(1610, 260); cr.close_path(); fillc(cr, TEAL)
            text(cr, "GYM CLOTHES READY", 1650, 400, 30, TEAL)


def s_temptation_compare(cr, t, d, A, C):
    line(cr, 960, 160, 960, 900, WHITE, 3, 0.3)
    shake = 5 * math.sin(t * 30)
    person(cr, 480 + shake, 880, 1.5, face="strain", la=40, ra=-40)
    for i, kind in enumerate(["phone", "donut", "tv", "bell", "game", "sofa"]):
        a = i * 1.05 + t * 0.8; x = 480 + math.cos(a) * 280; y = 600 + math.sin(a) * 200
        with pop(cr, x, y, popin(t, 0.1 + i * 0.1)):
            circle(cr, x, y, 46); fillc(cr, RED, 0.85)
            text(cr, ["PHONE", "DONUT", "TV", "PING", "GAME", "NAP"][i], x, y + 8, 20, WHITE)
    text(cr, "RESISTING ALL DAY", 480, 220, 46, RED, prog(t, 0.1))
    person(cr, 1440, 880, 1.5, face="happy")
    glow(cr, 1440, 650, 260, GOLD, 0.15)
    text(cr, "NOTHING TO RESIST", 1440, 220, 46, GOLD, prog(t, 0.45 * d))


def s_friends_group(cr, t, d, A, C):
    ground(cr, 900)
    f = eio(lin(t, 0.2 * d, 0.7 * d))
    for i in range(4):
        x = 1250 + (i % 2) * 150 - (i // 2) * 60; y = 900 - (i // 2) * 10
        person(cr, x, y, 1.2, col=GOLD, face="happy", **run_pose(t + i * 0.4, 9))
    c = mixc(GREY, GOLD, clamp((f - 0.6) / 0.4))
    x = mix(360, 1080, f)
    pose = run_pose(t, 9) if f > 0.01 else {}
    person(cr, x, 900, 1.2, col=c, face="happy" if f > 0.8 else "neutral", **pose)
    text(cr, "THEIR NORMAL", 760, 260, 60, WHITE, prog(t, 0.1))
    arrow(cr, 760, 320, 760, 400, GOLD, 6, prog(t, 0.4 * d))
    text(cr, "YOUR NORMAL", 760, 480, 60, GOLD, prog(t, 0.5 * d))


def s_no_one_watching(cr, t, d, A, C):
    table(cr, 1100, 740, 440); laptop(cr, 1100, 726, 1.0, glow_a=0.8)
    typ = math.sin(t * 18) * 6
    person(cr, 940, 880, 1.4, sit=True, la=-60, le=-95 + typ, ra=-70, re=-100 - typ, look=1)
    # empty seats
    for i in range(6):
        x = 300 + i * 130
        rrect(cr, x - 45, 960, 90, 50, 10); fillc(cr, WHITE, 0.08)
    rrect(cr, 1380, 240, 360, 220, 20); fillc(cr, PANEL)
    text(cr, "0 views", 1560, 320, 46, GREY); text(cr, "0 likes", 1560, 400, 46, GREY)
    tt = seq(t, d, 4, 0.2, 0.85)
    for i in range(4):
        f = popin(t, tt[i])
        if f > 0:
            with pop(cr, 380 + i * 150, 300, f):
                rrect(cr, 320 + i * 150, 250, 120, 100, 14); fillc(cr, GREEN, 0.9); text(cr, "DONE", 380 + i * 150, 312, 30, DARK)
    text(cr, "DAY AFTER DAY", 590, 200, 40, GREY, prog(t, 0.1))


def s_results_graph(cr, t, d, A, C):
    ph = A["phase"]
    ox, oy, w, h = 360, 840, 1250, 600
    line(cr, ox, oy, ox + w, oy, WHITE, 4, 0.6); line(cr, ox, oy, ox, oy - h, WHITE, 4, 0.6)
    text(cr, "TIME", ox + w, oy + 60, 34, GREY, 1, "r"); text(cr, "RESULTS", ox - 20, oy - h - 20, 34, GREY, 1, "l")
    lim = eio(lin(t, 0.1 * d, 0.8 * d)) * 0.45 if ph == 1 else 0.45 + eio(lin(t, 0.05 * d, 0.7 * d)) * 0.55
    n = 80
    cr.move_to(ox, oy)
    for i in range(int(n * lim) + 1):
        u = i / n; cr.line_to(ox + w * u, oy - h * 0.6 * u)
    strokec(cr, WHITE, 6, 0.6)
    cr.move_to(ox, oy)
    for i in range(int(n * lim) + 1):
        u = i / n; r = (math.exp(6 * u) - 1) / (math.exp(6) - 1)
        cr.line_to(ox + w * u, oy - h * r)
    strokec(cr, GOLD, 9)
    text(cr, "EFFORT", ox + w * 0.47, oy - h * 0.28 - 30, 30, WHITE, 0.8, "l")
    if ph == 1:
        x = ox + w * 0.42
        cr.set_dash([12, 10]); line(cr, x, oy, x, oy - h + 40, RED, 4, prog(t, 0.6 * d)); cr.set_dash([])
        with pop(cr, x, oy - h + 20, popin(t, 0.7 * d)):
            rrect(cr, x - 170, oy - h - 30, 340, 90, 20); fillc(cr, RED); text(cr, "MOST QUIT HERE", x, oy - h + 30, 34, WHITE)
    else:
        if t > 0.6 * d:
            ux = ox + w; uy = oy - h
            glow(cr, ux, uy, 220, GOLD, 0.5)
            with pop(cr, 1250, 260, popin(t, 0.6 * d)):
                text(cr, "ALL AT ONCE", 1150, 280, 80, GOLD)


def s_roots(cr, t, d, A, C):
    gy = 380
    cr.rectangle(0, gy, W, H - gy); fillc(cr, (0.2, 0.15, 0.12), 0.9)
    line(cr, 0, gy, W, gy, (0.4, 0.3, 0.2), 6)
    g = eio(lin(t, 0.05 * d, 0.85 * d))
    rnd = random.Random(3)
    def root(x, y, ang, ln, depth, gg):
        if depth > 5 or gg <= 0: return
        f = clamp(gg)
        x2 = x + math.sin(ang) * ln * f; y2 = y + math.cos(ang) * ln * f
        line(cr, x, y, x2, y2, (0.9, 0.8, 0.6), max(2, 12 - depth * 2))
        if f >= 1:
            root(x2, y2, ang + rnd.uniform(0.2, 0.6), ln * 0.75, depth + 1, (gg - 1) * 1.0)
            root(x2, y2, ang - rnd.uniform(0.2, 0.6), ln * 0.75, depth + 1, (gg - 1) * 1.0)
    root(960, gy, 0, 160, 0, g * 6)
    day = int(1 + 29 * lin(t, 0.05 * d, 0.85 * d))
    text(cr, f"DAY {day}", 960, 200, 70, WHITE)
    text(cr, "ABOVE GROUND: NOTHING", 960, 290, 36, GREY)
    if t > 0.85 * d:
        f = popin(t, 0.85 * d)
        with pop(cr, 960, gy, f):
            line(cr, 960, gy, 960, gy - 80, (0.3, 0.7, 0.45), 10)
            cr.save(); cr.translate(960, gy - 70); cr.scale(1, 0.5); circle(cr, -30, 0, 30); fillc(cr, (0.3, 0.7, 0.45)); circle(cr, 30, 0, 30); fillc(cr, (0.3, 0.7, 0.45)); cr.restore()


def s_calm_shield(cr, t, d, A, C):
    cx, cy = 960, 600
    pulse = 1 + 0.03 * math.sin(t * 3)
    circle(cr, cx, cy - 120, 300 * pulse); fillc(cr, TEAL, 0.08); circle(cr, cx, cy - 120, 300 * pulse); strokec(cr, TEAL, 5, 0.6)
    person(cr, cx, 860, 1.5, face="happy", **walk_pose(t, 4, 14))
    words = [("Boring!", RED, -1), ("Who cares?", RED, 1), ("You'll fail", RED, -1), ("Genius!", GOLD, 1), ("Amazing!", GOLD, -1), ("Legend!", GOLD, 1)]
    tt = seq(t, d, len(words), 0.05, 0.8)
    for i, (w_, col, side) in enumerate(words):
        f = lin(t, tt[i], tt[i] + 1.3)
        if f <= 0 or f >= 1: continue
        if f < 0.5:
            x = mix(cx + side * 1000, cx + side * 330, eio(f * 2)); y = 350 + (i % 3) * 140
        else:
            g = (f - 0.5) * 2
            x = cx + side * (330 + 700 * g); y = 350 + (i % 3) * 140 - 300 * g
        rrect(cr, x - 130, y - 38, 260, 76, 22); fillc(cr, col, 0.9); text(cr, w_, x, y + 12, 32, DARK)


def s_aligned_arrows(cr, t, d, A, C):
    labels = ["HABITS", "IDENTITY", "ENVIRONMENT"]
    start = [140, -120, 60]
    f = eio(lin(t, 0.15 * d, 0.55 * d))
    for i, lab in enumerate(labels):
        y = 330 + i * 190
        ang = math.radians(mix(start[i], 0, f) + (1 - f) * 15 * math.sin(t * 3 + i))
        x = 760
        cr.save(); cr.translate(x, y); cr.rotate(ang)
        arrow(cr, -200, 0, 200, 0, GOLD if f > 0.95 else WHITE, 14, 1, 40)
        cr.restore()
        text(cr, lab, 380, y + 14, 44, WHITE, 1, "r")
    if t > 0.6 * d:
        g = prog(t, 0.6 * d, 0.6)
        arrow(cr, 1050, 520, mix(1050, 1700, g), 520, GOLD, 30, 1, 70)
        text(cr, "NO WAR INSIDE", 1380, 690, 54, GOLD, prog(t, 0.7 * d))


def s_flow(cr, t, d, A, C):
    for r in range(5):
        rad = (t * 120 + r * 150) % 750
        circle(cr, 960, 560, rad); strokec(cr, TEAL, 4, 0.3 * (1 - rad / 750))
    table(cr, 960, 760, 460); laptop(cr, 960, 746, 1.1, glow_a=1)
    typ = math.sin(t * 18) * 6
    person(cr, 800, 900, 1.4, sit=True, la=-60, le=-95 + typ, ra=-70, re=-100 - typ, look=1, face="happy")
    clock_face(cr, 1500, 300, 120, t * 3.0)
    text(cr, "TIME DISAPPEARS", 1500, 490, 40, TEAL)
    with pop(cr, 480, 260, popin(t, 0.2)):
        text(cr, "FLOW", 480, 300, 140, TEAL)


def s_subscribe(cr, t, d, A, C):
    # comment box
    rrect(cr, 360, 220, 1200, 200, 24); fillc(cr, PANEL); rrect(cr, 360, 220, 1200, 200, 24); strokec(cr, WHITE, 3, 0.4)
    circle(cr, 460, 320, 50); fillc(cr, GOLD)
    msg = A.get("msg", "I'm on level ___")
    k = int(lin(t, 0.1 * d, 0.4 * d) * len(msg))
    text(cr, msg[:k] + ("|" if math.sin(t * 8) > 0 else ""), 540, 340, 56, WHITE, 1, "l")
    # subscribe
    k2 = 0.55 * d
    pressed = t > k2 + 0.9
    with pop(cr, 960, 680, popin(t, k2) * (0.92 if k2 + 0.8 < t < k2 + 1.0 else 1)):
        rrect(cr, 700, 610, 520, 140, 70); fillc(cr, GREY if pressed else RED)
        text(cr, "SUBSCRIBED" if pressed else "SUBSCRIBE", 960, 700, 54, WHITE)
    if t > k2:
        f = eio(lin(t, k2 + 0.2, k2 + 0.85))
        mx, my = mix(1500, 1000, f), mix(950, 700, f)
        cr.move_to(mx, my); cr.line_to(mx, my + 60); cr.line_to(mx + 16, my + 46); cr.line_to(mx + 40, my + 46); cr.close_path(); fillc(cr, WHITE)
    if pressed:
        sw = 0.3 * math.sin(t * 14) * math.exp(-2 * (t - k2 - 0.9))
        cr.save(); cr.translate(1330, 680); cr.rotate(sw)
        cr.move_to(-35, 20); cr.curve_to(-35, -50, 35, -50, 35, 20); cr.close_path(); fillc(cr, GOLD); circle(cr, 0, 30, 10); fillc(cr, GOLD)
        cr.restore()


SCENES = {k[2:]: v for k, v in globals().items() if k.startswith("s_")}


def s_endscreen(cr, t, d, A, C):
    text(cr, "WATCH NEXT", 960, 200, 64, GOLD, prog(t, 0.1))
    for i, x in enumerate([560, 1360]):
        f = popin(t, 0.2 + i * 0.15)
        with pop(cr, x, 560, f):
            rrect(cr, x - 330, 380, 660, 372, 24); fillc(cr, PANEL); rrect(cr, x - 330, 380, 660, 372, 24); strokec(cr, GOLD, 4, 0.5)
    text(cr, "New psychology video every day", 960, 900, 40, GREY, prog(t, 0.6))


SCENES["endscreen"] = s_endscreen
