import math, random
from lib_v2scenes import *
from lib_v3scenes import tag, heart
from lib_v3scenes import SCENES as _V3

CX = 960
NAMES10 = ["", "HIJACKED", "JUGGLING", "RESTLESS", "WANDERING", "GUARDED", "SINGLE", "DEEP", "FLOW", "RHYTHM", "CHOSEN"]
PURPLE = (0.7, 0.55, 1.0)
WOOD = (0.55, 0.42, 0.32)


# ------------------------------------------------------------ helpers
def fit(cr, s, size, maxw):
    font(cr, size, True)
    w = tw(cr, s)
    return size if w <= maxw else size * maxw / w


def panel(cr, x, y, w, h, col=PANEL, border=WHITE, a=1.0, r=24):
    rrect(cr, x - w / 2, y - h / 2, w, h, r); fillc(cr, col, a)
    rrect(cr, x - w / 2, y - h / 2, w, h, r); strokec(cr, border, 3, 0.35 * a)


def mini_bubble(cr, x, y, s, col=PANEL, tcol=WHITE, size=34, a=1.0, tail=None):
    font(cr, size, True); w = tw(cr, s) + 60
    bubble(cr, x, y, w, size * 2.2, col=col, border=col if col != PANEL else WHITE, tail=tail, a=a)
    text(cr, s, x, y + size * 0.35, size, tcol, a)


def desk(cr, x, y, w=520):
    rrect(cr, x - w / 2, y - 14, w, 18, 6); fillc(cr, WOOD)
    line(cr, x - w / 2 + 30, y, x - w / 2 + 30, y + 150, WOOD, 12)
    line(cr, x + w / 2 - 30, y, x + w / 2 - 30, y + 150, WOOD, 12)


def doc(cr, x, y, w, h, lines=6, filled=1, a=1.0, cursor_t=None, first=None):
    rrect(cr, x - w / 2, y - h / 2, w, h, 12); fillc(cr, WHITE, 0.95 * a)
    if first:
        text(cr, first, x - w / 2 + 30, y - h / 2 + 60, fit(cr, first, 30, w - 60), DARK, a, "l")
    for i in range(lines):
        if i >= filled: break
        yy = y - h / 2 + (110 if first else 60) + i * 40
        ww = (w - 60) * (0.6 + 0.4 * ((i * 37) % 10) / 10)
        rrect(cr, x - w / 2 + 30, yy, ww, 12, 6); fillc(cr, GREY, 0.6 * a)
    if cursor_t is not None and math.sin(cursor_t * 7) > 0:
        font(cr, 30, True)
        cx_ = x - w / 2 + 34 + (tw(cr, first) if first else 0)
        line(cr, cx_, y - h / 2 + 32, cx_, y - h / 2 + 66, DARK, 4, a)


def chair(cr, x, y, a=1.0):
    line(cr, x - 40, y - 55, x + 40, y - 55, WOOD, 12, a)
    line(cr, x - 35, y - 55, x - 35, y - 160, WOOD, 10, a)
    line(cr, x - 30, y - 55, x - 30, y, WOOD, 8, a); line(cr, x + 30, y - 55, x + 30, y, WOOD, 8, a)


def icon(cr, kind, x, y, s=1.0, a=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    if kind == "mail":
        rrect(cr, -45, -30, 90, 60, 8); fillc(cr, BLUE, a)
        cr.move_to(-45, -30); cr.line_to(0, 8); cr.line_to(45, -30); strokec(cr, WHITE, 5, a)
    elif kind == "music":
        circle(cr, -18, 22, 16); fillc(cr, PURPLE, a); circle(cr, 22, 12, 16); fillc(cr, PURPLE, a)
        line(cr, -4, 22, -4, -32, PURPLE, 7, a); line(cr, 36, 12, 36, -42, PURPLE, 7, a); line(cr, -4, -32, 36, -42, PURPLE, 10, a)
    elif kind == "chat":
        bubble(cr, 0, -6, 90, 62, col=GREEN, border=GREEN, tail=(-20, 40), a=a)
        for k in (-20, 0, 20): circle(cr, k, -6, 6); fillc(cr, DARK, a)
    elif kind == "tab":
        rrect(cr, -50, -36, 100, 72, 8); fillc(cr, PANEL, a); rrect(cr, -50, -36, 100, 72, 8); strokec(cr, TEAL, 4, a)
        rrect(cr, -50, -36, 44, 16, 4); fillc(cr, TEAL, a)
    elif kind == "heart":
        heart(cr, 0, 0, 40, RED, a)
    elif kind == "tag":
        rrect(cr, -50, -26, 100, 52, 10); fillc(cr, GOLD, a); text(cr, "SALE", 0, 10, 26, DARK, a)
    elif kind == "news":
        rrect(cr, -50, -36, 100, 72, 6); fillc(cr, RED, a); text(cr, "NEWS", 0, 10, 26, WHITE, a)
    elif kind == "play":
        rrect(cr, -50, -34, 100, 68, 14); fillc(cr, RED, a)
        cr.move_to(-12, -18); cr.line_to(20, 0); cr.line_to(-12, 18); cr.close_path(); fillc(cr, WHITE, a)
    cr.restore()


def moon(cr, x, y, r, a=1.0):
    glow(cr, x, y, r * 2.5, (0.8, 0.85, 1.0), 0.2 * a)
    circle(cr, x, y, r); fillc(cr, (0.92, 0.92, 0.82), a)
    circle(cr, x + r * 0.45, y - r * 0.25, r * 0.9); fillc(cr, (0.05, 0.07, 0.14), a)


# ------------------------------------------------------------ level card
def s_level_card(cr, t, d, A, C):
    n = A["n"]
    f = prog(t, 0.0, 0.5)
    sx = mix(-400, 2400, lin(t, 0, 0.7))
    g = cairo.LinearGradient(sx - 400, 0, sx, 0)
    g.add_color_stop_rgba(0, *GOLD, 0); g.add_color_stop_rgba(1, *GOLD, 0.35)
    cr.set_source(g); cr.rectangle(sx - 400, 430, 400, 8); cr.fill()
    text(cr, "LEVEL", mix(180, 260, f), 330, 56, GOLD, f, "l")
    with pop(cr, 360, 480, popin(t, 0.1, 0.5)):
        text(cr, f"{n}", 360, 560, 300, WHITE, 1, "c")
    name = NAMES10[n]
    size = fit(cr, name, 110, 860)
    text(cr, name, mix(180, 260, prog(t, 0.25, 0.5)), 720, size, WHITE, prog(t, 0.25, 0.5), "l")
    rrect(cr, 260, 760, 180 * prog(t, 0.4, 0.5), 10, 5); fillc(cr, GOLD)
    pos = (n - 1) + eio(lin(t, 0.3, 1.2))
    draw_stairs(cr, 1480, 900, 58, 48, n if t > 0.8 else n - 1, pos, t, face="happy" if t > 1.2 else "neutral")


# ------------------------------------------------------------ hook
def s_laptop_night(cr, t, d, A, C):
    ph = A["phase"]
    # window with moon
    rrect(cr, 1400, 170, 300, 240, 12); fillc(cr, (0.05, 0.07, 0.14))
    moon(cr, 1560, 270, 40)
    rrect(cr, 1400, 170, 300, 240, 12); strokec(cr, WHITE, 5, 0.5)
    desk(cr, 900, 720, 640)
    chair(cr, 640, 880)
    hx, hy = person(cr, 660, 830, 1.15, sit=True, face="neutral" if ph == 1 else "tired",
                    ra=-70 if ph == 1 else -150, re=-100 if ph == 1 else -175)
    laptop(cr, 960, 706, 1.6, glow_a=1.0)
    text(cr, "9:00 PM" if ph == 1 else "9:02 PM", 1550, 520, 64, GOLD if ph == 1 else RED, prog(t, 0.05))
    if ph == 1:
        f = popin(t, 0.35 * d)
        if f > 0:
            with pop(cr, 960, 360, f):
                tag(cr, 960, 360, "THE THING THAT MATTERS", GOLD, DARK, 40)
    else:
        f = prog(t, 0.05, 0.6)
        px, py = mix(900, hx + 70, f), mix(700, hy - 30, f)
        phone(cr, px, py, 0.6, scroll=t * 2, glow_a=f, rot=-10)
        k = popin(t, 0.45 * d)
        if k > 0:
            with pop(cr, 960, 300, k):
                mini_bubble(cr, 960, 300, "WHEN DID I PICK THIS UP?", PANEL, WHITE, 36)


def s_same_sentence(cr, t, d, A, C):
    doc(cr, 760, 520, 720, 560, lines=0, first="Chapter 1. The idea is", cursor_t=t)
    # clock spinning an hour
    h = 9 + lin(t, 0.1 * d, 0.8 * d) * 1.0
    clock_face(cr, 1460, 420, 140, h)
    text(cr, "+1 HOUR", 1460, 650, 60, RED, prog(t, 0.6 * d))
    k = popin(t, 0.7 * d)
    if k > 0:
        with pop(cr, 760, 900, k):
            tag(cr, 760, 880, "STILL ONE SENTENCE", RED, WHITE, 40)


# ------------------------------------------------------------ L1
def s_pull_strings(cr, t, d, A, C):
    items = [("chat", 380, 250), ("heart", 1540, 260), ("tag", 360, 720), ("news", 1560, 720)]
    labels = ["MESSAGE", "LIKE", "SALE", "HEADLINE"]
    tt = seq(t, d, 4, 0.05, 0.6)
    cur = max([i for i in range(4) if t >= tt[i]] + [0])
    ix, iy = items[cur][1], items[cur][2]
    jerk = math.exp(-5 * max(0, t - tt[cur]))
    look = -1 if ix < CX else 1
    lean = (-8 if ix < CX else 8) * (0.4 + jerk)
    hx, hy = person(cr, CX, 860, 1.5, face="shock" if jerk > 0.5 else "neutral", look=look, lean=lean)
    for i, (k, x, y) in enumerate(items):
        f = popin(t, tt[i])
        if f <= 0: continue
        with pop(cr, x, y, f):
            circle(cr, x, y, 90); fillc(cr, PANEL); circle(cr, x, y, 90); strokec(cr, WHITE, 3, 0.4)
            icon(cr, k, x, y - 8, 1.0)
            text(cr, labels[i], x, y + 140, 34, WHITE)
        act = 1.0 if i == cur else 0.25
        cr.set_dash([10, 10], -t * 60)
        line(cr, x + (60 if x < CX else -60), y, hx, hy, GOLD if i == cur else WHITE, 4 if i == cur else 2, act)
        cr.set_dash([])
    k = popin(t, 0.75 * d)
    if k > 0:
        with pop(cr, CX, 170, k):
            tag(cr, CX, 170, "\"JUST A SECOND\"", GOLD, DARK, 40)


def s_magnet(cr, t, d, A, C):
    # giant phone magnet pulling eyes; team behind it
    phone(cr, 1260, 500, 2.2, scroll=t, glow_a=1.0)
    for i in range(3):
        x = 1560 + i * 90
        person(cr, x, 880, 0.75, face="happy", ra=-120, re=-150, col=mixc(WHITE, RED, 0.45))
    text(cr, "DESIGN TEAMS", 1650, 560, 32, RED, prog(t, 0.15 * d))
    # person being pulled
    pull = 90 * eio(lin(t, 0.1 * d, 0.6 * d))
    hx, hy = person(cr, 520 + pull, 880, 1.5, face="neutral", look=1, lean=10, ra=-80, la=-60)
    for k in range(3):
        f = (t * 1.2 + k / 3) % 1
        cr.new_path(); cr.arc(1100, 500, 60 + 260 * f, math.pi * 0.75, math.pi * 1.25); strokec(cr, BLUE, 5, 0.6 * (1 - f))
    k = popin(t, 0.55 * d)
    if k > 0:
        with pop(cr, 560, 260, k):
            tag(cr, 560, 260, "YOU'RE BEING CHOSEN", RED, WHITE, 44)


def s_reach_moments(cr, t, d, A, C):
    scenes = ["RED LIGHT", "ELEVATOR", "QUIET SECOND"]
    tt = seq(t, d, 3, 0.05, 0.55)
    for i, s in enumerate(scenes):
        f = popin(t, tt[i])
        if f <= 0: continue
        x = 380 + i * 580
        with pop(cr, x, 520, f):
            panel(cr, x, 520, 480, 620)
            if i == 0:
                rrect(cr, x - 40, 260, 80, 200, 16); fillc(cr, DARK)
                circle(cr, x, 300, 26); fillc(cr, RED); glow(cr, x, 300, 60, RED, 0.5)
                circle(cr, x, 360, 26); fillc(cr, GREY, 0.3); circle(cr, x, 420, 26); fillc(cr, GREY, 0.3)
            elif i == 1:
                rrect(cr, x - 110, 250, 220, 220, 6); strokec(cr, WHITE, 4, 0.6)
                line(cr, x, 250, x, 470, WHITE, 3, 0.6)
                text(cr, "▲ 7", x, 240, 30, GOLD)
            else:
                text(cr, "...", x, 380, 90, GREY)
            reach = prog(t, tt[i] + 0.5, 0.6)
            hx, hy = person(cr, x - 40, 780, 1.0, face="neutral", ra=mix(-20, -140, reach), re=mix(-20, -170, reach))
            if reach > 0.3: phone(cr, hx + 60, hy + 10, 0.45, glow_a=reach)
            text(cr, s, x, 880, 36, GOLD)


# ------------------------------------------------------------ L2
def s_juggler(cr, t, d, A, C):
    kinds = ["mail", "music", "tab", "chat", "tab", "tab"]
    hx, hy = person(cr, CX, 880, 1.5, face="strain", ra=-115 + 25 * math.sin(t * 6), la=115 - 25 * math.sin(t * 6),
                    re=-150, le=150)
    n = len(kinds)
    for i, k in enumerate(kinds):
        f = prog(t, 0.08 * i * d / 2, 0.3)
        if f <= 0: continue
        ph = t * 2.2 + i * 2 * math.pi / n
        x = CX + math.cos(ph) * 430
        y = 400 + math.sin(ph) * 140
        icon(cr, k, x, y, 0.9 * f)
    text(cr, "FEELS PRODUCTIVE", CX, 200, 50, GOLD, prog(t, 0.5 * d))


def s_switch_flicker(cr, t, d, A, C):
    tasks = [("EMAIL", BLUE), ("REPORT", GOLD), ("CHAT", GREEN)]
    rate = 1.2 + 4 * lin(t, 0, d)
    cur = int(t * rate) % 3
    for i, (s, col) in enumerate(tasks):
        x = 460 + i * 500
        on = i == cur
        panel(cr, x, 420, 380, 260, PANEL, col if on else WHITE, 1.0)
        if on: glow(cr, x, 420, 260, col, 0.35)
        text(cr, s, x, 440, 52, col if on else GREY)
    # spotlight cone from person
    px = 460 + cur * 500
    person(cr, CX, 900, 1.2, face="strain", look=(-1 if cur == 0 else (1 if cur == 2 else 0)))
    cr.move_to(CX, 700); cr.line_to(px - 160, 560); cr.line_to(px + 160, 560); cr.close_path(); fillc(cr, GOLD, 0.12)
    k = popin(t, 0.45 * d)
    if k > 0:
        with pop(cr, CX, 170, k):
            tag(cr, CX, 170, "NOT MULTITASKING. SWITCHING.", RED, WHITE, 44)


def s_time_bar(cr, t, d, A, C):
    text(cr, "YOUR PRODUCTIVE TIME", CX, 280, 50, WHITE, prog(t, 0.05))
    x0, w, y = 360, 1200, 380
    rrect(cr, x0, y, w, 110, 26); fillc(cr, GREEN, 0.85)
    f = prog(t, 0.35 * d, 1.2)
    if f > 0:
        rrect(cr, x0 + w * (1 - 0.4 * f), y, w * 0.4 * f, 110, 26); fillc(cr, RED)
        # cracks
        for k in range(6):
            xx = x0 + w * (1 - 0.4 * f) + k * 40 * f
            line(cr, xx, y + 10, xx + 20, y + 100, DARK, 3, 0.4)
    with pop(cr, x0 + w * 0.8, 600, popin(t, 0.45 * d)):
        text(cr, "UP TO 40%", x0 + w * 0.8, 630, 80, RED)
        text(cr, "lost to switching", x0 + w * 0.8, 690, 36, GREY)
    text(cr, "— David Meyer, psychologist", x0, 790, 34, GREY, prog(t, 0.6 * d), "l")
    text(cr, "Source: APA, \"Multitasking: Switching costs\"", x0, 840, 26, GREY, 0.7 * prog(t, 0.6 * d), "l")


def s_filter_test(cr, t, d, A, C):
    text(cr, "STANFORD STUDY (2009)", 520, 190, 40, GOLD, prog(t, 0.02))
    for j, (lbl, x, heavy) in enumerate([("LIGHT MULTITASKERS", 520, False), ("HEAVY MULTITASKERS", 1400, True)]):
        panel(cr, x, 500, 720, 520)
        text(cr, lbl, x, 300, 36, WHITE)
        rnd = random.Random(3)
        for k in range(8):
            rx = x - 260 + rnd.random() * 520; ry = 360 + rnd.random() * 220
            col = RED if k < 2 else BLUE
            jig = (6 * math.sin(t * 9 + k)) if heavy and col == BLUE else 0
            cr.save(); cr.translate(rx + jig, ry); cr.rotate(rnd.random() * 3)
            cr.rectangle(-30, -12, 60, 24); fillc(cr, col, 0.9 if (col == RED or heavy) else 0.25); cr.restore()
        hx, hy = person(cr, x, 870, 0.8, face="neutral" if not heavy else "shock", look=(1 if heavy and math.sin(t * 7) > 0 else 0))
        f = popin(t, 0.4 * d + j * 0.4)
        if f > 0:
            with pop(cr, x, 700, f):
                if heavy: cross(cr, x + 120, hy - 20, 26, 1)
                else: check(cr, x + 120, hy - 20, 40, 1, GREEN)
    k = popin(t, 0.7 * d)
    if k > 0:
        with pop(cr, 1400, 180, k):
            mini_bubble(cr, 1400, 180, "\"EVERYTHING DISTRACTS THEM.\"", GOLD, DARK, 32)


# ------------------------------------------------------------ L3
def s_screen_timer(cr, t, d, A, C):
    ph = A["phase"]
    text(cr, "AVERAGE TIME ON ONE SCREEN", CX, 180, 46, WHITE)
    data = [("2004", 150, "2.5 MIN"), ("~2012", 75, "75 SEC"), ("RECENT", 47, "47 SEC")]
    show = 1 if ph == 1 else 3
    base = 800
    for i, (yr, sec, lbl) in enumerate(data):
        x = 560 + i * 400
        if i >= show:
            text(cr, "?", x, base - 60, 80, GREY, 0.3)
            text(cr, yr, x, base + 50, 36, GREY, 0.4)
            continue
        t0 = 0.1 if ph == 1 or i == 0 else (0.05 * d if i == 1 else 0.45 * d)
        if ph == 2 and i == 0: t0 = -1
        f = prog(t, t0, 0.8)
        h = 480 * sec / 150 * f
        col = GOLD if i == 0 else (mixc(GOLD, RED, 0.5) if i == 1 else RED)
        rrect(cr, x - 110, base - h, 220, h, 14); fillc(cr, col)
        text(cr, lbl, x, base - h - 24, 46, col, f)
        text(cr, yr, x, base + 50, 36, WHITE)
    text(cr, "Gloria Mark, UC Irvine (APA, 2023)", CX, 905, 26, GREY, 0.8)


def s_skip_ahead(cr, t, d, A, C):
    # left: video bar skipping; right: book with pages counted
    panel(cr, 520, 470, 720, 460)
    rrect(cr, 220, 290, 600, 330, 10); fillc(cr, (0.18, 0.24, 0.42))
    icon(cr, "play", 520, 450, 1.3)
    rrect(cr, 220, 660, 600, 12, 6); fillc(cr, WHITE, 0.2)
    pos = (0.1 + 0.25 * int(t * 1.4)) % 1.0
    rrect(cr, 220, 660, 600 * pos, 12, 6); fillc(cr, RED)
    circle(cr, 220 + 600 * pos, 666, 16); fillc(cr, RED)
    text(cr, "▶▶ +10s", 520, 230, 40, GOLD, 0.5 + 0.5 * math.sin(t * 6))
    # book
    f = prog(t, 0.45 * d)
    if f > 0:
        cr.save(); cr.translate(1400, 470)
        rrect(cr, -260, -170, 260, 340, 8); fillc(cr, WHITE, f); rrect(cr, 0, -170, 260, 340, 8); fillc(cr, (0.9, 0.9, 0.92), f)
        line(cr, 0, -170, 0, 170, GREY, 3, f)
        flip = (t * 3) % 1
        cr.restore()
        for k in range(5):
            rrect(cr, 1170, 360 + k * 40, 200, 10, 5); fillc(cr, GREY, 0.5 * f)
        with pop(cr, 1520, 260, popin(t, 0.6 * d)):
            mini_bubble(cr, 1520, 240, "HOW MANY PAGES LEFT?", PANEL, WHITE, 32)
        person(cr, 1640, 900, 0.9, face="tired", look=-1)


def s_fill_gaps(cr, t, d, A, C):
    rows = [("COOKING", "music"), ("EATING", "play"), ("WALKING", "music")]
    tt = seq(t, d, 3, 0.05, 0.55)
    text(cr, "SILENCE = UNCOMFORTABLE", CX, 170, 46, RED, prog(t, 0.02))
    for i, (s, k) in enumerate(rows):
        f = popin(t, tt[i])
        if f <= 0: continue
        x = 400 + i * 560
        with pop(cr, x, 560, f):
            panel(cr, x, 560, 460, 560)
            hx, hy = person(cr, x - 60, 780, 1.0, face="neutral", ra=-60, re=-100)
            if i == 0:
                rrect(cr, x + 20, 600, 140, 60, 10); fillc(cr, GREY); line(cr, x + 160, 615, x + 220, 600, GREY, 8)
            elif i == 1:
                circle(cr, x + 90, 640, 60); fillc(cr, WHITE, 0.8)
            # earbuds
            circle(cr, hx + 30, hy, 9); fillc(cr, WHITE)
            icon(cr, k, x + 110, 400, 0.8)
            for w_ in range(3):
                ff = (t * 1.3 + w_ / 3) % 1
                cr.new_path(); cr.arc(hx + 30, hy, 20 + 50 * ff, -0.6, 0.6); strokec(cr, GOLD, 4, 0.7 * (1 - ff))
            text(cr, s, x, 880, 38, GOLD)


def s_speed_2x(cr, t, d, A, C):
    panel(cr, CX, 470, 1100, 560)
    rrect(cr, 460, 240, 1000, 420, 12); fillc(cr, (0.18, 0.24, 0.42))
    for k in range(5):
        xx = 460 + ((t * 600 + k * 220) % 1000)
        line(cr, xx, 280, xx - 80, 620, WHITE, 3, 0.15)
    rrect(cr, 460, 690, 1000, 12, 6); fillc(cr, WHITE, 0.2)
    rrect(cr, 460, 690, 1000 * ((t * 0.15) % 1), 12, 6); fillc(cr, RED)
    with pop(cr, 1320, 320, popin(t, 0.1)):
        tag(cr, 1320, 320, "2x", GOLD, DARK, 70)
    person(cr, 360, 900, 1.2, face="angry", ra=-40, la=40)
    tap = (t * 4) % 1
    text(cr, "...COME ON", 360, 560, 40, RED, prog(t, 0.5 * d))


# ------------------------------------------------------------ L4
def s_mind_leave(cr, t, d, A, C):
    desk(cr, 760, 720, 520)
    rrect(cr, 900, 680, 120, 26, 6); fillc(cr, GREY, 0.6)  # phone face down
    text(cr, "PHONE DOWN", 960, 650, 26, GREEN, prog(t, 0.05))
    check(cr, 1060, 640, 26, prog(t, 0.1), GREEN, 6)
    hx, hy = person(cr, 560, 860, 1.25, sit=True, face="neutral", ra=-70, re=-100)
    chair(cr, 540, 880)
    rrect(cr, 640, 650, 180, 60, 6); fillc(cr, WHITE, 0.9)  # book
    # mind drifting out
    f = lin(t, 0.25 * d, d)
    bx, by = mix(hx + 60, 1450, f), mix(hy - 120, 300, f)
    thought(cr, bx, by, 380, 200, hx + 30, hy - 50, 1.0)
    items = ["DINNER?", "THAT TEXT", "TOMORROW"]
    text(cr, items[int(t * 0.8) % 3], bx, by + 14, 40, GOLD)


def s_random_ping(cr, t, d, A, C):
    text(cr, "HARVARD · 2,250 PEOPLE · RANDOM CHECK-INS", CX, 160, 36, GOLD, prog(t, 0.02))
    # phones pinging
    for i in range(6):
        x = 300 + (i % 3) * 230; y = 380 + (i // 3) * 280
        tp = (t * 0.7 + i * 0.37) % 1.4
        phone(cr, x, y, 0.8, glow_a=0.6 if tp < 0.3 else 0.1)
        if tp < 0.3: glow(cr, x, y, 120, GOLD, 0.5)
    # pie 46.9%
    cxp, cyp, r = 1400, 500, 200
    f = prog(t, 0.4 * d, 1.2)
    circle(cr, cxp, cyp, r); fillc(cr, PANEL); circle(cr, cxp, cyp, r); strokec(cr, WHITE, 3, 0.3)
    if f > 0:
        cr.move_to(cxp, cyp); cr.arc(cxp, cyp, r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * 0.469 * f); cr.close_path(); fillc(cr, PURPLE)
    text(cr, f"{46.9 * f:.1f}%", cxp, cyp + 30, 80, WHITE, prog(t, 0.4 * d))
    text(cr, "MIND ELSEWHERE", cxp, cyp + r + 70, 40, PURPLE, prog(t, 0.6 * d))
    with pop(cr, 530, 860, popin(t, 0.15 * d)):
        mini_bubble(cr, 530, 860, "\"WHERE IS YOUR MIND RIGHT NOW?\"", GOLD, DARK, 28)
    text(cr, "Killingsworth & Gilbert, Science (2010)", cxp, 230, 26, GREY, 0.8)


def s_quote_card(cr, t, d, A, C):
    panel(cr, CX, 470, 1400, 460, PANEL, PURPLE)
    text(cr, "\u201C", 340, 380, 220, PURPLE, prog(t, 0.05))
    l1 = "A human mind is a wandering mind,"
    l2 = "and a wandering mind is an unhappy mind."
    text(cr, l1, CX, 450, fit(cr, l1, 60, 1200), WHITE, prog(t, 0.15 * d))
    text(cr, l2, CX, 540, fit(cr, l2, 60, 1200), GOLD, prog(t, 0.45 * d))
    text(cr, "— Killingsworth & Gilbert, Harvard (2010)", CX, 640, 30, GREY, prog(t, 0.6 * d))
    person(cr, 1600, 900, 0.9, face="sad")
    thought(cr, 1700, 760 - 60, 120, 70, 1620, 720, prog(t, 0.6 * d))


def s_page_blank(cr, t, d, A, C):
    doc(cr, 760, 500, 560, 680, lines=12, filled=12)
    # eye-line sweeping down
    y = 250 + lin(t, 0.05 * d, 0.55 * d) * 480
    rrect(cr, 490, y, 540, 24, 8); fillc(cr, GOLD, 0.35)
    hx, hy = person(cr, 1340, 900, 1.3, face="neutral" if t < 0.6 * d else "shock")
    k = popin(t, 0.6 * d)
    if k > 0:
        with pop(cr, 1400, 380, k):
            thought(cr, 1450, 360, 360, 180, hx + 20, hy - 60)
            text(cr, "WAIT... WHAT?", 1450, 375, 44, GOLD)


# ------------------------------------------------------------ L5
def s_phone_away(cr, t, d, A, C):
    steps = ["NOTIFICATIONS OFF", "FACE DOWN", "ANOTHER ROOM"]
    tt = seq(t, d, 3, 0.05, 0.62)
    cur = max([i for i in range(3) if t >= tt[i]] + [0])
    door(cr, 1600, 860)
    for i, s in enumerate(steps):
        f = popin(t, tt[i])
        if f > 0:
            with pop(cr, 420, 300 + i * 120, f):
                rrect(cr, 180, 255 + i * 120, 480, 86, 20); fillc(cr, PANEL); rrect(cr, 180, 255 + i * 120, 480, 86, 20); strokec(cr, GREEN, 3, 0.6)
                check(cr, 230, 300 + i * 120, 30, prog(t, tt[i] + 0.2), GREEN, 6)
                text(cr, s, 270, 312 + i * 120, 34, WHITE, 1, "l")
    if cur == 0:
        phone(cr, 1000, 540, 1.4, glow_a=0.4)
        cross(cr, 1000, 380, 30, prog(t, tt[0] + 0.2))
    elif cur == 1:
        f = prog(t, tt[1], 0.5)
        rrect(cr, 900, 640 - 40 * (1 - f), 200, 36, 8); fillc(cr, GREY)
    else:
        f = eio(lin(t, tt[2], tt[2] + 1.0))
        x = mix(1000, 1620, f)
        if f < 0.95:
            rrect(cr, x - 60, 620, 120, 30, 8); fillc(cr, GREY, 1 - f)
        text(cr, "OTHER ROOM", 1600, 580, 34, GOLD, f)
    desk(cr, 900, 670, 460)
    person(cr, 760, 900, 1.1, face="happy" if cur == 2 else "neutral")


def s_attention_wallet(cr, t, d, A, C):
    desk(cr, CX, 700, 900)
    # coins labelled attention on table, hands reaching
    for k in range(5):
        coin(cr, 760 + k * 90, 670, 30)
    text(cr, "YOUR ATTENTION", CX, 470, 40, GOLD, prog(t, 0.05))
    f = eio(lin(t, 0.2 * d, 0.5 * d))
    for i, (sx, lbl) in enumerate([(-1, "APPS"), (1, "ADS")]):
        x = CX + sx * mix(700, 420, f)
        line(cr, CX + sx * 900, 560, x, 640, mixc(WHITE, RED, 0.5), 22)
        circle(cr, x, 640, 26); fillc(cr, mixc(WHITE, RED, 0.5))
        text(cr, lbl, CX + sx * 760, 520, 36, RED, prog(t, 0.2 * d))
    g = prog(t, 0.55 * d, 0.6)
    if g > 0:
        # wallet closing over coins
        rrect(cr, CX - 260, mix(300, 600, g), 520, 120, 24); fillc(cr, (0.35, 0.25, 0.18))
        rrect(cr, CX - 260, mix(300, 600, g), 520, 120, 24); strokec(cr, GOLD, 4)
        text(cr, "PROTECTED", CX, mix(300, 600, g) + 78, 44, GOLD)


def s_study_debate(cr, t, d, A, C):
    text(cr, "PHONE IN ANOTHER ROOM = BETTER MEMORY?", CX, 170, 42, WHITE, prog(t, 0.02))
    # left: original 2017
    f1 = popin(t, 0.08 * d)
    if f1 > 0:
        with pop(cr, 560, 500, f1):
            panel(cr, 560, 500, 620, 480, PANEL, GREEN)
            text(cr, "2017 STUDY", 560, 330, 40, GREEN)
            bar(cr, 330, 430, 460, 46, 0.55, RED, "PHONE ON DESK")
            bar(cr, 330, 560, 460, 46, 0.85, GREEN, "PHONE IN OTHER ROOM")
            check(cr, 560, 680, 50, prog(t, 0.2 * d), GREEN)
    f2 = popin(t, 0.4 * d)
    if f2 > 0:
        with pop(cr, 1360, 500, f2):
            panel(cr, 1360, 500, 620, 480, PANEL, RED)
            text(cr, "LATER REPLICATIONS", 1360, 330, 40, RED)
            bar(cr, 1130, 430, 460, 46, 0.7, GREY, "PHONE ON DESK")
            bar(cr, 1130, 560, 460, 46, 0.7, GREY, "PHONE IN OTHER ROOM")
            text(cr, "NO DIFFERENCE", 1360, 690, 44, RED)
    k = popin(t, 0.72 * d)
    if k > 0:
        with pop(cr, CX, 860, k):
            tag(cr, CX, 850, "STILL DEBATED", GOLD, DARK, 44)


def s_hand_reach(cr, t, d, A, C):
    desk(cr, 860, 700, 640)
    laptop(cr, 860, 686, 1.4, glow_a=0.6)
    reach = max(0, math.sin(t * 2.2)) ** 3
    hx, hy = person(cr, 520, 880, 1.25, sit=True, face="neutral", ra=-70 - 30 * reach, re=-100 - 40 * reach, la=-70, le=-100)
    chair(cr, 500, 900)
    # empty spot where phone was
    cr.set_dash([10, 8]); rrect(cr, 1050, 660, 120, 30, 8); strokec(cr, GREY, 3, 0.7); cr.set_dash([])
    text(cr, "(NOT HERE)", 1110, 640, 26, GREY, 0.8)
    # tally
    n = int(lin(t, 0.15 * d, 0.85 * d) * 7)
    text(cr, "HAND REACHED:", 1480, 330, 40, WHITE)
    for k in range(n):
        x = 1360 + (k % 5) * 50 + (40 if k >= 5 else 0)
        if k == 4:
            line(cr, 1340, 470, 1570, 400, GOLD, 8)
        else:
            line(cr, x, 390, x, 470, GOLD, 8)
    clock_face(cr, 1480, 680, 90, 1 + lin(t, 0, d))
    text(cr, "1 HOUR TEST", 1480, 820, 34, GOLD)


def s_shield_desk(cr, t, d, A, C):
    desk(cr, 760, 720, 560)
    laptop(cr, 760, 706, 1.4, glow_a=0.6)
    person(cr, 520, 880, 1.25, sit=True, face="happy", ra=-70, re=-100)
    chair(cr, 500, 900)
    # shield dome
    f = prog(t, 0.1 * d, 0.8)
    cr.new_path(); cr.arc(700, 900, 460 * f, math.pi, 2 * math.pi); strokec(cr, TEAL, 6, 0.8 * f)
    cr.new_path(); cr.arc(700, 900, 460 * f, math.pi, 2 * math.pi); fillc(cr, TEAL, 0.07 * f)
    # distractions bouncing off
    for i, k in enumerate(["chat", "heart", "news"]):
        ph = (t * 0.6 + i / 3) % 1
        x = mix(1700, 1200, min(1, ph * 2)) if ph < 0.5 else mix(1200, 1650, (ph - 0.5) * 2)
        y = 300 + i * 180
        icon(cr, k, x, y, 0.8)
        if abs(ph - 0.5) < 0.06: glow(cr, 1160, y, 80, TEAL, 0.5)
    k = popin(t, 0.5 * d)
    if k > 0:
        with pop(cr, 700, 220, k):
            tag(cr, 700, 220, "BEFORE YOU NEED IT", TEAL, DARK, 42)


# ------------------------------------------------------------ L6
def s_one_task(cr, t, d, A, C):
    tasks = ["REPORT", "EMAIL", "CALL"]
    seg = d * 0.8 / 3
    for i, s in enumerate(tasks):
        x = 460 + i * 500
        t0 = 0.08 * d + i * seg
        active = t0 <= t < t0 + seg
        done = t >= t0 + seg * 0.85
        panel(cr, x, 430, 380, 240, PANEL, GOLD if active else WHITE)
        text(cr, s, x, 400, 50, GOLD if active else (GREEN if done else GREY))
        bar(cr, x - 150, 470, 300, 26, clamp((t - t0) / (seg * 0.85)), GOLD if not done else GREEN)
        if done: check(cr, x + 150, 340, 40, prog(t, t0 + seg * 0.85), GREEN)
    i = min(2, int(max(0, t - 0.08 * d) / seg))
    px = 460 + i * 500
    person(cr, px, 880, 1.2, face="happy", **walk_pose(t * 2, 1, 10))
    text(cr, "ONE AT A TIME", CX, 180, 50, WHITE, prog(t, 0.02))


def s_residue(cr, t, d, A, C):
    # two desks; person at right desk, ghost stays at left
    desk(cr, 520, 720, 440); desk(cr, 1400, 720, 440)
    doc(cr, 520, 620, 200, 140, lines=2, filled=2)
    text(cr, "UNFINISHED", 520, 520, 34, RED)
    laptop(cr, 1400, 706, 1.2, glow_a=0.5)
    f = eio(lin(t, 0.05 * d, 0.35 * d))
    x = mix(420, 1250, f)
    person(cr, x, 880, 1.2, face="neutral" if f < 1 else "tired", **(walk_pose(t * 2, 1, 18) if 0 < f < 1 else {}))
    g = prog(t, 0.3 * d, 0.8)
    if g > 0:
        person(cr, 420, 880, 1.2, face="neutral", col=PURPLE, a=0.35 * g, look=1)
        cr.set_dash([8, 10], -t * 40)
        line(cr, 460, 640, 1210, 640, PURPLE, 3, 0.5 * g)
        cr.set_dash([])
    k = popin(t, 0.62 * d)
    if k > 0:
        with pop(cr, CX, 260, k):
            tag(cr, CX, 260, "ATTENTION RESIDUE", PURPLE, DARK, 50)
            text(cr, "Sophie Leroy (2009)", CX, 350, 32, GREY)


def s_ready_note(cr, t, d, A, C):
    # sticky note being written
    cr.save(); cr.translate(760, 500); cr.rotate(-0.04)
    rrect(cr, -300, -230, 600, 460, 10); fillc(cr, (0.98, 0.88, 0.45))
    lines = ["STOPPED AT: page 4, chart", "NEXT: fix the numbers", "THEN: send to Sam"]
    tt = seq(t, d, 3, 0.1, 0.5)
    for i, l in enumerate(lines):
        k = int(lin(t, tt[i], tt[i] + 1.0) * len(l))
        text(cr, l[:k], -260, -120 + i * 100, 38, DARK, 1, "l")
    cr.restore()
    f = prog(t, 0.65 * d, 0.6)
    hx, hy = person(cr, 1450, 880, 1.3, face="happy" if f > 0.5 else "neutral")
    if f > 0:
        # thought bubble with weight leaving
        thought(cr, 1550, 380, 300, 150, hx + 20, hy - 60, f)
        text(cr, "LET IT GO", 1550, 395, 40, GREEN, f)
    text(cr, "THE \"READY TO RESUME\" NOTE", 760, 170, 40, GOLD, prog(t, 0.02))


def s_slow_fast(cr, t, d, A, C):
    text(cr, "SAME 3 TASKS", CX, 170, 44, WHITE, prog(t, 0.02))
    rows = [("SWITCHING", RED, 0.75, 1.0), ("ONE AT A TIME", GREEN, 1.0, 0.7)]
    for i, (lbl, col, _, dur) in enumerate(rows):
        y = 380 + i * 260
        text(cr, lbl, 300, y - 30, 40, col, 1, "l")
        x0, w = 300, 1300
        if i == 0:
            n = 18
            for k in range(n):
                f = clamp(lin(t, 0.1 * d, 0.85 * d) * n - k)
                if f <= 0: break
                c = [BLUE, GOLD, GREEN][k % 3]
                cr.rectangle(x0 + k * w / n, y, w / n * f - 6, 70); fillc(cr, c, 0.85)
                if f >= 1: line(cr, x0 + (k + 1) * w / n - 3, y - 6, x0 + (k + 1) * w / n - 3, y + 76, RED, 4)
        else:
            for k in range(3):
                f = clamp(lin(t, 0.1 * d, 0.65 * d) * 3 - k)
                if f <= 0: break
                c = [BLUE, GOLD, GREEN][k]
                cr.rectangle(x0 + k * w * 0.7 / 3, y, w * 0.7 / 3 * f - 6, 70); fillc(cr, c, 0.85)
            if t > 0.65 * d:
                with pop(cr, x0 + w * 0.7 + 180, y + 35, popin(t, 0.65 * d)):
                    tag(cr, x0 + w * 0.7 + 180, y + 35, "DONE FIRST", GREEN, DARK, 36)
    k = popin(t, 0.75 * d)
    if k > 0:
        with pop(cr, CX, 860, k):
            text(cr, "RED LINES = SWITCHING COST", CX, 870, 36, RED)


def s_calm_done(cr, t, d, A, C):
    hx, hy = person(cr, 600, 880, 1.4, face="happy", ra=-30, la=30)
    # done list
    board(cr, 1300, 500, 620, 600, "TODAY")
    items = ["Report", "Workout", "Call mom", "Read 20 pages"]
    tt = seq(t, d, 4, 0.1, 0.6)
    for i, it in enumerate(items):
        y = 360 + i * 110
        checkbox(cr, 1080, y - 12, 50, prog(t, tt[i]))
        text(cr, it, 1130, y, 42, WHITE, prog(t, tt[i] - 0.2), "l")
    k = popin(t, 0.4 * d)
    if k > 0:
        with pop(cr, 520, 400, k):
            mini_bubble(cr, 520, 380, "HOW DO YOU GET SO MUCH DONE?", PANEL, WHITE, 30, tail=(560, 470))
    person(cr, 300, 880, 1.2, face="shock", look=1)


# ------------------------------------------------------------ L7
def s_deep_dive(cr, t, d, A, C):
    # layers of water; diver going down
    for k in range(5):
        y = 260 + k * 130
        cr.rectangle(0, y, W, 130); fillc(cr, BLUE, 0.05 + k * 0.05)
    text(cr, "SURFACE: NOTIFICATIONS", 300, 230, 32, GREY, 1, "l")
    labels = ["5 MIN", "20 MIN", "40 MIN", "60 MIN+"]
    for k, l in enumerate(labels):
        text(cr, l, 1700, 340 + k * 130, 34, GOLD, prog(t, 0.1 + k * 0.15 * d / 2), "r")
    f = eio(lin(t, 0.05 * d, 0.85 * d))
    y = mix(260, 820, f)
    person(cr, CX + 40 * math.sin(t * 2), y + 40, 0.9, face="happy", ra=-170, la=170, re=-175, le=175, ll=8, rl=-8)
    for b in range(5):
        by = y - 120 - ((t * 120 + b * 60) % 300)
        circle(cr, CX + 20 * math.sin(b + t * 3), by, 6 + b); strokec(cr, WHITE, 2, 0.4)
    k = popin(t, 0.6 * d)
    if k > 0:
        with pop(cr, 520, 820, k):
            tag(cr, 520, 820, "NO CHECKING", TEAL, DARK, 40)


def s_push_car(cr, t, d, A, C):
    ph = A["phase"]
    ground(cr, 880)
    if ph == 1:
        x = 1100 + 15 * eio(lin(t, 0.1, d))
        person(cr, x - 190, 880, 1.3, face="strain", lean=-35, ra=-100, la=-95, re=-95, le=-90, ll=30, rl=-20)
    else:
        x = 1100 + 15 + 500 * eio(lin(t, 0.2 * d, d)) ** 1.5
        px = min(x - 190, 1100 + 15 - 190 + 120 * lin(t, 0, 0.4 * d))
        person(cr, px, 880, 1.3, face="happy", ra=-30, la=30)
    # car
    cr.save(); cr.translate(x, 0)
    rrect(cr, -160, 690, 320, 130, 30); fillc(cr, BLUE)
    rrect(cr, -100, 620, 190, 90, 26); fillc(cr, BLUE, 0.85)
    rrect(cr, -80, 635, 70, 55, 8); fillc(cr, (0.75, 0.85, 1.0), 0.6)
    rrect(cr, 0, 635, 70, 55, 8); fillc(cr, (0.75, 0.85, 1.0), 0.6)
    text(cr, "THE WORK", 0, 780, 34, WHITE)
    for wx in (-95, 95):
        circle(cr, wx, 830, 42); fillc(cr, DARK); circle(cr, wx, 830, 18); fillc(cr, GREY)
    cr.restore()
    if ph == 1:
        battery(cr, 420, 330, 260, 110, 0.25 + 0.1 * math.sin(t * 3), 1.0, "FIRST MINUTES")
        k = popin(t, 0.55 * d)
        if k > 0:
            with pop(cr, 420, 560, k):
                tag(cr, 420, 560, "WHERE MOST GIVE UP", RED, WHITE, 36)
                phone(cr, 420, 700, 0.6, glow_a=0.8)
    else:
        for k in range(4):
            yy = 720 + k * 25
            line(cr, x - 200 - k * 40, yy, x - 330 - k * 60, yy, WHITE, 4, 0.4 * prog(t, 0.3 * d))
        k = popin(t, 0.4 * d)
        if k > 0:
            with pop(cr, 520, 300, k):
                tag(cr, 520, 300, "ROLLING ON ITS OWN", GREEN, DARK, 44)


def s_clock_jump(cr, t, d, A, C):
    desk(cr, 860, 720, 640)
    laptop(cr, 860, 706, 1.5, glow_a=0.8)
    f = prog(t, 0.45 * d, 0.3)
    hx, hy = person(cr, 520, 880, 1.25, sit=True, face="shock" if f > 0.5 else "neutral", ra=-70, re=-100, la=-75, le=-105)
    chair(cr, 500, 900)
    h = 2 + lin(t, 0, 0.45 * d) * 1.0
    clock_face(cr, 1480, 400, 150, h)
    text(cr, "2:00" if t < 0.45 * d else "3:00", 1480, 640, 64, GOLD)
    if f > 0:
        with pop(cr, 1480, 760, popin(t, 0.45 * d)):
            tag(cr, 1480, 760, "AN HOUR? ALREADY?", GOLD, DARK, 40)


# ------------------------------------------------------------ L8
def s_flow_state(cr, t, d, A, C):
    f = prog(t, 0.2 * d, 1.5)
    # world fading: background objects fade
    for i, k in enumerate(["chat", "news", "heart", "tag", "mail", "play"]):
        x = 240 + i * 290; y = 230 + 60 * math.sin(i)
        icon(cr, k, x, y, 0.9, 1 - 0.9 * f)
    glow(cr, CX, 600, 420, GOLD, 0.25 + 0.25 * f)
    person(cr, CX, 880, 1.5, face="happy", ra=-120 + 10 * math.sin(t * 3), re=-150, la=120 - 10 * math.sin(t * 3), le=150)
    # ribbons of flow
    for k in range(4):
        cr.new_path()
        for s in range(60):
            x = 300 + s * 22
            y = 520 + 60 * math.sin(s * 0.18 + t * 2 + k) + k * 30
            (cr.move_to if s == 0 else cr.line_to)(x, y)
        strokec(cr, TEAL, 4, 0.35 * f)
    text(cr, "FLOW", CX, 420, 120, GOLD, f)
    text(cr, "term made famous by Mihaly Csikszentmihalyi", CX, 480, 30, WHITE, prog(t, 0.4 * d))


def s_zone_people(cr, t, d, A, C):
    labels = ["ATHLETE", "MUSICIAN", "WRITER", "SURGEON"]
    tt = seq(t, d, 4, 0.05, 0.6)
    for i, l in enumerate(labels):
        f = popin(t, tt[i])
        if f <= 0: continue
        x = 330 + i * 420
        with pop(cr, x, 560, f):
            glow(cr, x, 560, 200, GOLD, 0.2)
            if i == 0:
                person(cr, x, 820, 1.1, face="happy", **run_pose(t, 8))
            elif i == 1:
                person(cr, x, 820, 1.1, face="happy", ra=-80, re=-120, la=-50, le=-80)
                line(cr, x + 10, 660, x + 110, 610, WOOD, 10)
                for k in range(2):
                    icon(cr, "music", x + 60 + k * 50, 480 - ((t * 60 + k * 40) % 80), 0.5)
            elif i == 2:
                rrect(cr, x - 20, 690, 150, 14, 4); fillc(cr, WOOD)
                person(cr, x - 80, 820, 1.1, sit=True, face="happy", ra=-70, re=-100)
                rrect(cr, x + 20, 660, 90, 30, 4); fillc(cr, WHITE)
            else:
                person(cr, x, 820, 1.1, face="neutral", ra=-80, re=-100, la=-60, le=-90, col=(0.75, 0.95, 0.9))
                rrect(cr, x + 20, 690, 140, 14, 4); fillc(cr, WHITE, 0.7)
            text(cr, l, x, 890, 36, GOLD)
    k = popin(t, 0.7 * d)
    if k > 0:
        with pop(cr, CX, 220, k):
            tag(cr, CX, 220, "\"IN THE ZONE\"", GOLD, DARK, 48)


def s_flow_chart(cr, t, d, A, C):
    ox, oy, Wd, Hd = 520, 860, 760, 620
    line(cr, ox, oy, ox + Wd, oy, WHITE, 4); line(cr, ox, oy, ox, oy - Hd, WHITE, 4)
    text(cr, "SKILL →", ox + Wd, oy + 50, 34, WHITE, 1, "r")
    cr.save(); cr.translate(ox - 40, oy - Hd); cr.rotate(-math.pi / 2); text(cr, "CHALLENGE →", 0, 0, 34, WHITE, 1, "r"); cr.restore()
    f = prog(t, 0.05 * d, 1.0)
    # flow channel
    cr.move_to(ox, oy - 90); cr.line_to(ox + Wd * f, oy - 90 - Hd * 0.86 * f); cr.line_to(ox + Wd * f, oy - Hd * 0.86 * f + 90 - 90)
    cr.line_to(ox + 110, oy); cr.close_path(); fillc(cr, GOLD, 0.35)
    text(cr, "FLOW", ox + Wd * 0.55, oy - Hd * 0.45, 56, GOLD, f)
    g1 = popin(t, 0.35 * d)
    if g1 > 0:
        with pop(cr, ox + 170, oy - Hd + 120, g1):
            tag(cr, ox + 190, oy - Hd + 110, "TOO HARD = ANXIOUS", RED, WHITE, 32)
    g2 = popin(t, 0.55 * d)
    if g2 > 0:
        with pop(cr, ox + Wd - 140, oy - 110, g2):
            tag(cr, ox + Wd - 170, oy - 110, "TOO EASY = BORED", BLUE, DARK, 32)
    # dot moving along channel
    p = lin(t, 0.2 * d, d)
    circle(cr, ox + 60 + Wd * 0.8 * p, oy - 60 - Hd * 0.7 * p, 18); fillc(cr, WHITE)
    person(cr, 1600, 880, 1.2, face="happy")
    text(cr, "CHALLENGE = SKILL", 1600, 560, 36, GOLD, prog(t, 0.2 * d))


def s_game_vs_homework(cr, t, d, A, C):
    # left game: feedback stars; right homework: nothing
    panel(cr, 520, 480, 700, 560, PANEL, GREEN)
    panel(cr, 1400, 480, 700, 560, PANEL, GREY)
    text(cr, "VIDEO GAME", 520, 270, 42, GREEN); text(cr, "HOMEWORK", 1400, 270, 42, GREY)
    # game: score ticking + level goal
    score = int(t * 340)
    text(cr, f"SCORE {score}", 520, 380, 52, GOLD)
    bar(cr, 300, 440, 440, 30, (t * 0.2) % 1, GREEN, "LEVEL GOAL")
    for k in range(3):
        ff = (t * 1.5 + k / 3) % 1
        star(cr, 400 + k * 120, 600 - 60 * ff, 22, GOLD, 1 - ff)
    text(cr, "+ CLEAR GOAL  + INSTANT FEEDBACK", 520, 720, 26, WHITE)
    # homework
    doc(cr, 1400, 470, 340, 300, lines=6, filled=6)
    text(cr, "FEEDBACK: NEXT WEEK", 1400, 720, 30, GREY)
    clock_face(cr, 1600, 640, 50, t)
    text(cr, "HOURS", 520, 830, 50, GREEN, prog(t, 0.5 * d)); text(cr, "10 MINUTES", 1400, 830, 50, RED, prog(t, 0.6 * d))


def s_energy_up(cr, t, d, A, C):
    battery(cr, 600, 460, 380, 160, 0.3 + 0.6 * eio(lin(t, 0.1 * d, 0.7 * d)), 1.0, "ENERGY AFTER HARD WORK")
    hx, hy = person(cr, 1300, 880, 1.5, face="happy", ra=-160, re=-170, la=160 if t > 0.6 * d else 20, le=170 if t > 0.6 * d else 20)
    k = popin(t, 0.6 * d)
    if k > 0:
        with pop(cr, 1300, 300, k):
            mini_bubble(cr, 1300, 290, "ONE MORE?", GOLD, DARK, 44)


# ------------------------------------------------------------ L9
def s_focus_tank(cr, t, d, A, C):
    lvl = 1 - 0.8 * lin(t, 0.1 * d, 0.7 * d)
    x, y, w, h = 760, 220, 300, 560
    rrect(cr, x - w / 2, y, w, h, 30); strokec(cr, WHITE, 6)
    fh = (h - 24) * lvl
    rrect(cr, x - w / 2 + 12, y + h - 12 - fh, w - 24, fh, 20); fillc(cr, mixc(RED, TEAL, lvl))
    text(cr, "FOCUS", x, y - 30, 44, WHITE)
    text(cr, f"{int(lvl * 100)}%", x, y + h / 2 + 20, 70, WHITE)
    person(cr, 1300, 880, 1.4, face="neutral" if lvl > 0.4 else "tired")
    k = popin(t, 0.7 * d)
    if k > 0:
        with pop(cr, 1300, 300, k):
            tag(cr, 1300, 300, "IT RUNS OUT. THAT'S NORMAL.", GOLD, DARK, 36)


def s_rest_cycle(cr, t, d, A, C):
    text(cr, "WORK · REST · WORK · REST", CX, 180, 44, WHITE, prog(t, 0.02))
    blocks = [("WORK", GOLD, 300), ("REST", TEAL, 120), ("WORK", GOLD, 300), ("REST", TEAL, 120), ("WORK", GOLD, 300)]
    x = 220; tt = seq(t, d, len(blocks), 0.05, 0.6)
    for i, (l, col, w) in enumerate(blocks):
        f = prog(t, tt[i], 0.5)
        if f > 0:
            rrect(cr, x, 420, (w - 12) * f, 140, 20); fillc(cr, col, 0.85)
            text(cr, l, x + (w - 12) / 2, 505, 36, DARK, f)
        x += w
    # burnout crossed
    k = popin(t, 0.6 * d)
    if k > 0:
        with pop(cr, CX, 760, k):
            text(cr, "BURNOUT", CX, 780, 80, RED, 0.6)
            line(cr, CX - 220, 750, CX + 220, 750, RED, 10)


def s_walk_vs_scroll(cr, t, d, A, C):
    split = 960
    line(cr, split, 200, split, 900, WHITE, 3, 0.2)
    # walk
    ground(cr, 880, 80, split - 80)
    tree(cr, 260, 880, 1.0, t)
    person(cr, 620, 880, 1.3, face="happy", **walk_pose(t, 5, 22))
    sun(cr, 760, 280, 50, t, 0.8)
    with pop(cr, 480, 200, popin(t, 0.1)):
        tag(cr, 480, 200, "REAL REST", GREEN, DARK, 42)
    # scroll
    hx, hy = person(cr, 1400, 880, 1.3, face="tired", ra=-120, re=-160)
    phone(cr, hx + 70, hy + 30, 0.8, scroll=t * 3, glow_a=1.0)
    for k in range(6):
        ff = (t * 1.4 + k / 6) % 1
        icon(cr, ["chat", "news", "heart", "play", "tag", "mail"][k], hx + 100 + 300 * ff, hy - 60 - 120 * math.sin(k) * ff, 0.6, 1 - ff)
    with pop(cr, 1440, 200, popin(t, 0.4 * d)):
        tag(cr, 1440, 200, "MORE INPUT", RED, WHITE, 42)


def s_sleep_moon(cr, t, d, A, C):
    moon(cr, 1500, 260, 70)
    for (sx, sy) in [(1300, 200), (1680, 380), (1250, 380), (1720, 180)]:
        star(cr, sx, sy, 8, WHITE, 0.6 + 0.4 * math.sin(t * 3 + sx))
    # bed
    rrect(cr, 300, 680, 900, 140, 30); fillc(cr, (0.18, 0.2, 0.3))
    rrect(cr, 260, 600, 60, 280, 16); fillc(cr, WOOD)
    rrect(cr, 330, 620, 180, 60, 26); fillc(cr, WHITE, 0.85)
    circle(cr, 420, 610, 40); fillc(cr, WHITE)
    line(cr, 400, 606, 412, 606, DARK, 4); line(cr, 428, 606, 440, 606, DARK, 4)
    rrect(cr, 480, 640, 700, 110, 50); fillc(cr, (0.33, 0.4, 0.62))
    for k in range(3):
        ff = (t * 0.6 + k / 3) % 1
        text(cr, "z", 480 + 60 * ff + k * 10, 540 - 120 * ff, 40 + 20 * ff, WHITE, 1 - ff)
    f = prog(t, 0.45 * d)
    battery(cr, 1450, 620, 260, 110, 0.9 * f, f, "ATTENTION")
    text(cr, "Gloria Mark (APA, 2023)", 1450, 860, 26, GREY, f)


def s_schedule(cr, t, d, A, C):
    board(cr, CX, 520, 1100, 680, "MY DAY")
    rows = [("8–10 AM", "HARDEST WORK", GOLD), ("10–11", "EMAIL + CALLS", GREY), ("12–1 PM", "WALK + LUNCH", TEAL), ("2–4 PM", "SECOND FOCUS BLOCK", GOLD), ("4–5 PM", "SMALL TASKS", GREY)]
    tt = seq(t, d, len(rows), 0.05, 0.6)
    for i, (tm, task, col) in enumerate(rows):
        f = popin(t, tt[i])
        if f <= 0: continue
        y = 340 + i * 105
        with pop(cr, CX, y, f):
            rrect(cr, 480, y - 40, 960, 84, 16); fillc(cr, col, 0.2); rrect(cr, 480, y - 40, 960, 84, 16); strokec(cr, col, 3, 0.7)
            text(cr, tm, 520, y + 14, 34, WHITE, 1, "l")
            text(cr, task, 800, y + 14, 38, col, 1, "l")
    if t > 0.7 * d:
        star(cr, 1400, 340, 26, GOLD); star(cr, 1400, 655, 26, GOLD)


# ------------------------------------------------------------ L10
def s_days_made(cr, t, d, A, C):
    text(cr, "WHAT YOU PAY ATTENTION TO", CX, 170, 44, WHITE, prog(t, 0.02))
    text(cr, "= WHAT YOUR DAYS ARE MADE OF", CX, 230, 44, GOLD, prog(t, 0.2 * d))
    cols, rows = 7, 4
    n = int(lin(t, 0.15 * d, 0.8 * d) * cols * rows)
    kinds = ["heart", "play", "mail", "music", "chat"]
    for k in range(cols * rows):
        x = 420 + (k % cols) * 180; y = 360 + (k // cols) * 140
        rrect(cr, x - 75, y - 55, 150, 110, 14); fillc(cr, PANEL); rrect(cr, x - 75, y - 55, 150, 110, 14); strokec(cr, WHITE, 2, 0.25)
        if k < n:
            icon(cr, kinds[(k * 7) % 5], x, y, 0.7)


def s_present_dinner(cr, t, d, A, C):
    table(cr, CX, 740, 700)
    hx, hy = person(cr, 640, 860, 1.25, sit=True, face="happy", look=1)
    h2 = person(cr, 1280, 860, 1.25, sit=True, face="happy", look=-1, ra=-140, re=-110)
    circle(cr, CX - 90, 716, 40); fillc(cr, WHITE, 0.8); circle(cr, CX + 90, 716, 40); fillc(cr, WHITE, 0.8)
    # laptop closed + phone in drawer
    f = prog(t, 0.1 * d, 0.6)
    rrect(cr, 200, 700, 180, 20, 6); fillc(cr, GREY)
    text(cr, "LAPTOP CLOSED", 290, 660, 26, GREEN, f)
    k = popin(t, 0.25 * d)
    if k > 0:
        with pop(cr, 1180, 420, k):
            mini_bubble(cr, 1180, 420, "...AND THEN SHE SAID...", PANEL, WHITE, 32, tail=(1260, 540))
    g = prog(t, 0.5 * d)
    if g > 0: heart(cr, CX, 520, 50 * g, RED, g)
    glow(cr, CX, 600, 380, GOLD, 0.2 * g)
    if t > 0.6 * d:
        with pop(cr, CX, 220, popin(t, 0.6 * d)):
            tag(cr, CX, 220, "FULLY THERE", GOLD, DARK, 48)



def s_itch(cr, t, d, A, C):
    phone(cr, 1450, 520, 1.6, glow_a=0.2)
    text(cr, "NO NOTIFICATION", 1450, 260, 36, GREY, prog(t, 0.05))
    cross(cr, 1450, 340, 26, prog(t, 0.1 * d))
    hx, hy = person(cr, 640, 880, 1.5, face="neutral", look=1, ra=mix(-20, -80, max(0, math.sin(t * 2.5)) ** 2))
    k = popin(t, 0.45 * d)
    if k > 0:
        with pop(cr, 720, 330, k):
            thought(cr, 760, 320, 460, 170, hx + 30, hy - 60)
            text(cr, "...ANYTHING NEW?", 760, 335, 42, GOLD)
    for i in range(4):
        a_ = i * math.pi / 2 + t * 3
        line(cr, hx + 50 + math.cos(a_) * 20, hy + 120 + math.sin(a_) * 20, hx + 50 + math.cos(a_) * 34, hy + 120 + math.sin(a_) * 34, GOLD, 4, 0.7 * prog(t, 0.3 * d))


def s_body_mind(cr, t, d, A, C):
    chair(cr, 540, 880)
    hx, hy = person(cr, 560, 860, 1.25, sit=True, face="neutral", ra=-60, re=-90)
    text(cr, "BODY: HERE", 560, 300, 40, WHITE, prog(t, 0.05))
    f = prog(t, 0.2 * d, 0.8)
    if f > 0:
        person(cr, mix(600, 1100, f), 880, 1.0, face="angry", col=PURPLE, a=0.45, ra=-110, re=-140)
        text(cr, "LAST WEEK'S ARGUMENT", 1100, 600, 34, PURPLE, f)
    g = prog(t, 0.55 * d, 0.8)
    if g > 0:
        cr.save(); cr.translate(1450, 300); cr.rotate(-0.2)
        cr.move_to(-90, 10); cr.line_to(90, -10); cr.line_to(110, 0); cr.line_to(90, 12); cr.line_to(-60, 30); cr.close_path(); fillc(cr, WHITE, g)
        cr.move_to(0, 0); cr.line_to(-40, -60); cr.line_to(30, 0); cr.close_path(); fillc(cr, WHITE, g)
        cr.restore()
        text(cr, "A TRIP YOU'LL NEVER TAKE", 1450, 420, 34, TEAL, g)
    cr.set_dash([8, 10], -t * 40); line(cr, hx + 40, hy - 40, 1040, 640, PURPLE, 3, 0.5 * f); cr.set_dash([])


def s_clean_desk(cr, t, d, A, C):
    desk(cr, CX, 720, 900)
    items = [(560, "tab"), (760, "chat"), (1180, "music"), (1380, "news")]
    f = eio(lin(t, 0.1 * d, 0.6 * d))
    for i, (x, k) in enumerate(items):
        xx = x + (x - CX) * 2.0 * f
        icon(cr, k, xx, 640, 0.9, 1 - f)
    doc(cr, CX, 560, 260, 300, lines=5, filled=5)
    glow(cr, CX, 560, 260, GOLD, 0.25 * f)
    k = popin(t, 0.65 * d)
    if k > 0:
        with pop(cr, CX, 240, k):
            tag(cr, CX, 240, "ONE THING", GOLD, DARK, 54)


def s_who_asks(cr, t, d, A, C):
    asks = [("chat", "ME FIRST!"), ("news", "LOOK!"), ("heart", "OVER HERE!"), ("play", "NEXT!")]
    tt = seq(t, d, 4, 0.05, 0.5)
    for i, (k, s) in enumerate(asks):
        f = popin(t, tt[i])
        if f <= 0: continue
        x = 300 + (i % 2) * 1320; y = 280 + (i // 2) * 360
        with pop(cr, x, y, f):
            icon(cr, k, x, y, 1.1)
            mini_bubble(cr, x, y + 120, s, RED, WHITE, 30)
    # attention coin moving to the loudest
    hx, hy = person(cr, CX, 880, 1.4, face="neutral", ra=-90, re=-90)
    cur = max([i for i in range(4) if t >= tt[i]] + [0])
    x = 300 + (cur % 2) * 1320; y = 280 + (cur // 2) * 360
    g = lin(t, tt[cur], tt[cur] + 0.6)
    coin(cr, mix(hx + 90, x, g), mix(hy + 70, y, g), 26)
    text(cr, "ATTENTION", CX, 420, 40, GOLD, prog(t, 0.1))

# ------------------------------------------------------------ quiz
def s_quiz(cr, t, d, A, C):
    tag(cr, CX, 170, "QUICK TEST", GOLD, DARK, 50, prog(t, 0.05))
    k0 = 0.03 * d
    with pop(cr, CX, 300, popin(t, k0)):
        mini_bubble(cr, CX, 300, "YOU SIT DOWN TO WORK... *BZZZ*", RED, WHITE, 34)
    rrect(cr, 360, 400, 1200, 420, 30); fillc(cr, PANEL); rrect(cr, 360, 400, 1200, 420, 30); strokec(cr, WHITE, 3, 0.3)
    tt = seq(t, d, len(A["lines"]), 0.2, 0.6)
    for i, l in enumerate(A["lines"]):
        f = popin(t, tt[i])
        if f > 0:
            with pop(cr, 500, 500 + i * 120, f):
                circle(cr, 450, 488 + i * 120, 14); fillc(cr, GOLD)
                text(cr, l, 490, 505 + i * 120, 48, WHITE, 1, "l")
    k = 0.8 * d
    if t > k:
        with pop(cr, 1640, 880, popin(t, k)): text(cr, "?", 1640, 900, 120, GOLD)


def s_quiz_answer(cr, t, d, A, C):
    rows = [("A", "CHECK IT RIGHT AWAY", "LEVEL 1", RED), ("B", "LEAVE IT, KEEP WONDERING", "LEVEL 4", GREY), ("C", "NEVER EVEN HEAR IT", "LEVEL 5+", GOLD)]
    tt = seq(t, d, 3, 0.05, 0.4)
    for i, (l, s, n, col) in enumerate(rows):
        f = popin(t, tt[i])
        if f <= 0: continue
        y = 300 + i * 160
        with pop(cr, CX, y, f):
            panel(cr, CX, y, 1200, 130, PANEL, col)
            circle(cr, 450, y, 44); fillc(cr, col); text(cr, l, 450, y + 18, 50, DARK)
            text(cr, s, 530, y + 16, fit(cr, s, 42, 700), WHITE, 1, "l")
            tag(cr, 1400, y, n, col, DARK if col != RED else WHITE, 36)
    with pop(cr, CX, 820, popin(t, 0.7 * d)):
        tag(cr, CX, 820, "BE HONEST. WHICH ONE?", TEAL, DARK, 40)


SCENES = dict(SCENES)
SCENES.update({k: v for k, v in _V3.items() if k not in SCENES})
SCENES.update({k[2:]: v for k, v in globals().items() if k.startswith("s_")})
