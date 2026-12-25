import math, random
from lib_v2scenes import *
from lib_v3scenes import tag, heart
from lib_v3scenes import SCENES as _V3

CX = 960
PURP = (0.62, 0.45, 1.0)
HOT = (1.0, 0.45, 0.3)
COLD = (0.45, 0.75, 1.0)
GNAMES = ["", "THE FREE GIFT", "THE SMALL YES", "THE BIG NO", "THE LOW BALL", "THE COUNTDOWN",
          "THE UNIFORM", "THE LOVE BOMB", "HOT AND COLD", "THE ISLAND", "THE GASLIGHT"]


# ------------------------------------------------------------ helpers
def fit(cr, s, size, maxw):
    font(cr, size, True)
    w = tw(cr, s)
    return size if w <= maxw else size * maxw / w


def speech(cr, x, y, s, size=34, col=PANEL, tcol=WHITE, tail=None, a=1.0):
    font(cr, size, True); w = tw(cr, s) + 60
    bubble(cr, x, y, w, size * 2.2, col=col, border=col if col != PANEL else WHITE, tail=tail, a=a)
    text(cr, s, x, y + size * 0.35, size, tcol, a)


def panel(cr, x, y, w, h, col=PANEL, border=WHITE, a=1.0, r=24):
    rrect(cr, x - w / 2, y - h / 2, w, h, r); fillc(cr, col, a)
    rrect(cr, x - w / 2, y - h / 2, w, h, r); strokec(cr, border, 3, 0.35 * a)


def gift(cr, x, y, s=1.0, col=RED, a=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    rrect(cr, -60, -50, 120, 100, 10); fillc(cr, col, a)
    rrect(cr, -70, -72, 140, 30, 8); fillc(cr, col, a)
    cr.rectangle(-10, -72, 20, 122); fillc(cr, GOLD, a)
    for sx in (-1, 1):
        cr.save(); cr.translate(sx * 22, -84); cr.scale(1.4, 0.8); circle(cr, 0, 0, 16); strokec(cr, GOLD, 8, a); cr.restore()
    cr.restore()


def yard_sign_shape(cr, x, y, w, h, txt, a=1.0, col=WHITE, tcol=DARK, size=40):
    line(cr, x - w * 0.3, y, x - w * 0.3, y - h - 40, (0.55, 0.42, 0.32), 10, a)
    line(cr, x + w * 0.3, y, x + w * 0.3, y - h - 40, (0.55, 0.42, 0.32), 10, a)
    rrect(cr, x - w / 2, y - h - 80, w, h, 10); fillc(cr, col, a)
    text(cr, txt, x, y - h / 2 - 80 + size * 0.35, fit(cr, txt, size, w - 30), tcol, a)


def cart(cr, x, y, s=1.0, a=1.0, items=0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cols = [GOLD, RED, BLUE, GREEN, PURP, TEAL]
    for i in range(items):
        rrect(cr, -95 + (i % 3) * 62, -150 - (i // 3) * 55, 56, 50, 8); fillc(cr, cols[i % 6], a)
    cr.move_to(-150, -170); cr.line_to(-110, -170); cr.line_to(-80, -40); cr.line_to(110, -40); cr.line_to(130, -150); cr.line_to(-100, -150)
    strokec(cr, WHITE, 8, a)
    circle(cr, -60, -10, 16); fillc(cr, WHITE, a); circle(cr, 90, -10, 16); fillc(cr, WHITE, a)
    cr.restore()


def big_phone(cr, x, y, w, h, a=1.0):
    rrect(cr, x - w / 2, y - h / 2, w, h, 40); fillc(cr, (0.12, 0.13, 0.18), a)
    rrect(cr, x - w / 2, y - h / 2, w, h, 40); strokec(cr, WHITE, 5, 0.8 * a)
    rrect(cr, x - w / 2 + 18, y - h / 2 + 40, w - 36, h - 80, 16); fillc(cr, (0.16, 0.2, 0.34), a)


def bars2(cr, x, y, h, vals, labs, cols, t, t0, maxv=100, bw=150, gap=120, a=1.0):
    """vertical bars with % labels, base at y"""
    for i, (v, l, c) in enumerate(zip(vals, labs, cols)):
        k = t0 + i * 0.6
        f = prog(t, k, 0.9)
        bx = x + i * (bw + gap)
        hh = h * v / maxv * f
        rrect(cr, bx, y - hh, bw, max(1, hh), 14); fillc(cr, c, a * (1 if f > 0 else 0))
        if f > 0:
            text(cr, f"{int(round(v * f))}%", bx + bw / 2, y - hh - 24, 54, c, a)
        text(cr, l, bx + bw / 2, y + 50, 28, WHITE, a * prog(t, k))


def labcoat_man(cr, x, y, s=1.0, a=1.0, face="cold", **pose):
    hx, hy = person(cr, x, y, s, face=face, a=a, col=(0.82, 0.84, 0.88), **pose)
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.move_to(-34, -152); cr.line_to(34, -152); cr.line_to(42, -40); cr.line_to(-42, -40); cr.close_path()
    fillc(cr, (0.62, 0.64, 0.68), a)
    line(cr, 0, -150, 0, -40, (0.4, 0.42, 0.45), 3, a)
    line(cr, -14, -152, 0, -120, (0.4, 0.42, 0.45), 3, a); line(cr, 14, -152, 0, -120, (0.4, 0.42, 0.45), 3, a)
    rrect(cr, 12, -110, 18, 22, 3); fillc(cr, BLUE, a)
    cr.restore()
    return hx, hy


def chat_bubble(cr, x, y, w, s, col, tcol=DARK, size=26, a=1.0, right=False):
    rrect(cr, x - w / 2, y - 32, w, 64, 22); fillc(cr, col, a)
    text(cr, s, x, y + 10, fit(cr, s, size, w - 30), tcol, a)


def scanlines(cr, t, a=0.06):
    y0 = (t * 120) % 12
    for i in range(int(H / 12) + 1):
        cr.rectangle(0, y0 + i * 12, W, 2)
    fillc(cr, WHITE, a)


def string_puppet(cr, x, y0, x2, y2, f, a=1.0):
    cr.set_dash([10, 8]); line(cr, x, y0, mix(x, x2, f), mix(y0, y2, f), GREY, 2, a); cr.set_dash([])


# ------------------------------------------------------------ level card
def s_level_card(cr, t, d, A, C):
    n = A["n"]
    danger = n >= 7
    acc = RED if danger else GOLD
    f = prog(t, 0.0, 0.5)
    sx = mix(-400, 2400, lin(t, 0, 0.7))
    g = cairo.LinearGradient(sx - 400, 0, sx, 0)
    g.add_color_stop_rgba(0, *acc, 0); g.add_color_stop_rgba(1, *acc, 0.35)
    cr.set_source(g); cr.rectangle(sx - 400, 430, 400, 8); cr.fill()
    text(cr, "TACTIC", mix(180, 260, f), 330, 56, acc, f, "l")
    with pop(cr, 360, 480, popin(t, 0.1, 0.5)):
        text(cr, f"{n}", 360, 560, 300, WHITE)
    name = A.get("name") or GNAMES[n]
    size = fit(cr, name, 100, 960)
    x0 = mix(180, 260, prog(t, 0.25, 0.5))
    text(cr, name, x0, 720, size, WHITE, prog(t, 0.25, 0.5), "l")
    rrect(cr, 260, 760, 180 * prog(t, 0.4, 0.5), 10, 5); fillc(cr, acc)
    # puppet strings over the mini stairs
    pos = (n - 1) + eio(lin(t, 0.3, 1.2))
    r = draw_stairs(cr, 1480, 900, 58, 48, n if t > 0.8 else n - 1, pos, t, hl_col=RED if danger else TEAL,
                    face="shock" if t > 1.2 and danger else ("neutral" if t < 1.2 else "happy"))
    if r:
        fx, fy = r
        for dx in (-22, 22):
            string_puppet(cr, fx + dx, 140, fx + dx * 1.4, fy - 70, prog(t, 0.6, 0.6), 0.8)
        rrect(cr, fx - 80, 130, 160, 16, 6); fillc(cr, (0.55, 0.42, 0.32), prog(t, 0.6))
    if danger:
        tag(cr, 400, 860, "DANGER ZONE", RED, WHITE, 32, prog(t, 0.5))


# ------------------------------------------------------------ ladder
def s_tactic_ladder(cr, t, d, A, C):
    m = A["mode"]; sw, sh = 104, 58; cx, gy = 1000, 900
    x0 = cx - 5 * sw
    if m == "reveal":
        built = lin(t, 0.2, 0.55 * d) * 10
        draw_stairs(cr, cx, gy, sw, sh, 0, 0, t, built=built)
        f1 = prog(t, 0.3 * d)
        rrect(cr, x0, gy + 0, 4 * sw, 10, 5); fillc(cr, GOLD, f1)
        text(cr, "STORE TRICKS", x0 + 2 * sw, 420, 34, GOLD, f1)
        arrow(cr, x0 + 2 * sw, 450, x0 + 2 * sw, gy - 3 * sh - 30, GOLD, 4, f1)
        f = prog(t, 0.6 * d)
        if f > 0:
            x = x0 + 8 * sw; y = gy - 10 * sh
            tag(cr, x, y - 120, "RELATIONSHIPS", RED, WHITE, 36, f)
            for i in range(3):
                gx = x0 + (7 + i) * sw + sw / 2
                heart(cr, gx, gy - (8 + i) * sh - 40, 22, RED, f, broken=0.5 + 0.5 * math.sin(t * 3 + i) * 0.5)
    elif m == "question":
        draw_stairs(cr, cx, gy, sw, sh, 0, 0, t, hl=(1, 2, 3), hl_col=TEAL)
        n = 3; x = x0 + n * sw; y = gy - n * sh
        cr.set_dash([14, 10]); line(cr, x, y - 10, x, 260, RED, 4, prog(t, 0.2)); cr.set_dash([])
        with pop(cr, x, 210, popin(t, 0.2)):
            rrect(cr, x - 300, 160, 600, 90, 20); fillc(cr, RED, 0.9)
            text(cr, "MOST PEOPLE SPOT THESE", x, 220, 34, WHITE)
        k = 0.5 * d
        x = x0 + 9 * sw + sw / 2; y = gy - 10 * sh
        pulse = 1 + 0.08 * math.sin(t * 5)
        glow(cr, x, y - 90, 200, RED, 0.45 * prog(t, k))
        with pop(cr, x, y - 90, popin(t, k) * pulse):
            text(cr, "?", x, y - 50, 150, GOLD)
        text(cr, "\"THE PROBLEM IS YOU\"", x - 160, y - 210, 34, GOLD, prog(t, k + 0.3))
    elif m == "highlight":
        draw_stairs(cr, cx, gy, sw, sh, A["at"], A["at"], t, hl=(5, 6, 7, 8, 9, 10), hl_col=RED)
        with pop(cr, 1100, 200, popin(t, 0.15 * d)):
            rrect(cr, 760, 150, 680, 96, 22); fillc(cr, GOLD, 0.95)
            text(cr, "NOT YOUR MONEY...", 1100, 212, 40, DARK)
        k = 0.6 * d
        if t > k:
            with pop(cr, 1300, 330, popin(t, k)):
                tag(cr, 1100, 330, "OBEDIENCE", RED, WHITE, 36)
                tag(cr, 1420, 330, "TRUST", RED, WHITE, 36)
    elif m == "outro":
        draw_stairs(cr, cx, gy, sw, sh, 0, 0, t)
        for i, (n, lab) in enumerate([(2, "SMALL YES"), (5, "COUNTDOWN"), (8, "HOT & COLD")]):
            ti = d * (0.15 + 0.22 * i)
            f = popin(t, ti)
            x = x0 + (n - 1) * sw + sw / 2; y = gy - n * sh
            if f > 0:
                with pop(cr, x, y - 70, f):
                    circle(cr, x, y - 70, 42); fillc(cr, GOLD); text(cr, "?", x, y - 50, 56, DARK)
                text(cr, lab, x, y - 140, 28, GOLD, prog(t, ti))
        text(cr, "WHICH ONE HAVE YOU SEEN?", 700, 250, 54, WHITE, prog(t, 0.05))


# ------------------------------------------------------------ hook
def s_cart_night(cr, t, d, A, C):
    rrect(cr, 160, 200, 300, 240, 14); fillc(cr, (0.05, 0.07, 0.14)); rrect(cr, 160, 200, 300, 240, 14); strokec(cr, WHITE, 4, 0.35)
    circle(cr, 390, 260, 30); fillc(cr, (0.95, 0.92, 0.8), 0.85)
    digital_clock(cr, 310, 560, 1)
    k = 0.5 * d
    text(cr, "11:00 PM" if t < k else "11:20 PM", 310, 582, 56, RED)
    person(cr, 640, 880, 1.4, face="neutral" if t < k else "shock", ra=-150, re=-170)
    big_phone(cr, 1260, 540, 520, 760)
    n = 1 + int(lin(t, 0.2 * d, 0.8 * d) * 5)
    text(cr, "YOUR CART", 1260, 260, 34, GOLD)
    cart(cr, 1260, 640, 1.6, items=n)
    with pop(cr, 1450, 330, popin(t, 0.2 * d)):
        circle(cr, 1450, 330, 44); fillc(cr, RED); text(cr, str(n), 1450, 348, 48, WHITE)
    text(cr, "\"just one thing\"", 640, 520, 36, GREY, 1 - prog(t, k))
    if t > k: tag(cr, 640, 520, "SIX THINGS?!", RED, WHITE, 38, prog(t, k))


def s_timer_banner(cr, t, d, A, C):
    big_phone(cr, 700, 540, 560, 760)
    secs = max(0, 600 - int(t * 7))
    with pop(cr, 700, 330, popin(t, 0.05)):
        rrect(cr, 470, 270, 460, 120, 18); fillc(cr, RED)
        text(cr, f"ENDS IN {secs // 60:02d}:{secs % 60:02d}", 700, 345, 46, WHITE)
    k = 0.3 * d
    with pop(cr, 700, 500, popin(t, k)):
        rrect(cr, 470, 450, 460, 100, 18); fillc(cr, GOLD)
        text(cr, "ONLY 2 LEFT!", 700, 515, 46, DARK)
    rrect(cr, 490, 620, 420, 110, 55); fillc(cr, GREEN, 0.9 + 0.1 * math.sin(t * 6))
    text(cr, "BUY NOW", 700, 690, 48, DARK)
    k2 = 0.6 * d
    hx, hy = person(cr, 1450, 880, 1.4, face="strain")
    if t > k2:
        thought(cr, 1460, 380, 520, 160, hx - 20, hy - 50, prog(t, k2))
        text(cr, "BUY IT NOW...", 1460, 395, 46, GOLD, prog(t, k2))


def s_meeting_room(cr, t, d, A, C):
    # board with "user flow" plan, three designers pointing; then a puppet string to the viewer
    board(cr, 760, 450, 900, 480, "MEETING · 3 WEEKS AGO")
    steps = ["TIMER", "\"ONLY 2 LEFT\"", "BIG BUTTON"]
    tt = seq(t, d, 3, 0.1, 0.45)
    for i, s in enumerate(steps):
        f = popin(t, tt[i])
        if f <= 0: continue
        x = 470 + i * 290
        with pop(cr, x, 470, f):
            rrect(cr, x - 125, 420, 250, 100, 16); fillc(cr, [RED, GOLD, GREEN][i])
            text(cr, s, x, 482, fit(cr, s, 34, 220), DARK)
        if i < 2: arrow(cr, x + 130, 470, x + 160, 470, WHITE, 5, f)
    for i, x in enumerate([380, 620, 860]):
        person(cr, x, 900, 0.85, face="happy", ra=-150 if i == 1 else -20)
    k = 0.6 * d
    f = prog(t, k)
    hx, hy = person(cr, 1560, 880, 1.3, face="neutral")
    if f > 0:
        string_puppet(cr, 1520, 140, 1520, hy - 40, f); string_puppet(cr, 1600, 140, 1600, hy - 40, f)
        rrect(cr, 1460, 130, 200, 18, 6); fillc(cr, (0.55, 0.42, 0.32), f)
        tag(cr, 1560, 260, "PLANNED FOR YOU", GOLD, DARK, 34, f)


# ------------------------------------------------------------ L1 free gift
def s_free_sample(cr, t, d, A, C):
    # mall kiosk, seller offers sample tray, you take one, then a "tug" rope to the counter
    sx, sy = person(cr, 1260, 720, 1.1, face="happy", ra=-100)
    rrect(cr, 980, 560, 560, 300, 20); fillc(cr, PANEL); rrect(cr, 980, 560, 560, 300, 20); strokec(cr, GOLD, 3, 0.5)
    text(cr, "FREE SAMPLES", 1260, 620, 40, GOLD)
    for i in range(4):
        circle(cr, 1110 + i * 100, 700, 26); fillc(cr, (0.85, 0.6, 0.35))
    u = eio(lin(t, 0.1 * d, 0.35 * d))
    pose = dict(walk_pose(t, 7, 20)) if 0 < u < 1 else {}
    pose["ra"] = -70
    hx, hy = person(cr, mix(300, 700, u), 880, 1.4, face="happy" if t < 0.6 * d else "strain", **pose)
    if t > 0.35 * d:
        circle(cr, hx + 70, hy + 90, 22); fillc(cr, (0.85, 0.6, 0.35))
        tag(cr, hx, hy - 120, "YUM, THANKS!", GREEN, DARK, 30, prog(t, 0.35 * d))
    k = 0.6 * d
    if t > k:
        f = prog(t, k, 0.6)
        wob = 6 * math.sin(t * 9)
        cr.set_dash([16, 10]); line(cr, hx + 40, hy + 40, mix(hx + 40, 1000, f), mix(hy + 40, 640 + wob, f), RED, 5); cr.set_dash([])
        text(cr, "A SMALL PULL...", 860, 300, 44, RED, f)


def s_owe_scale(cr, t, d, A, C):
    # they give (gift) -> you owe (debt meter rising)
    hx1, hy1 = person(cr, 420, 880, 1.3, face="happy", ra=-80)
    hx2, hy2 = person(cr, 1500, 880, 1.3, face="neutral" if t < 0.5 * d else "strain")
    u = eio(lin(t, 0.1 * d, 0.35 * d))
    gift(cr, mix(560, 1360, u), 640 - 120 * math.sin(math.pi * u), 0.9)
    text(cr, "THEY GIVE", 420, 520, 34, GREEN, prog(t, 0.05))
    k = 0.4 * d
    f = prog(t, k, 1.0)
    rrect(cr, 1700, 300, 60, 420, 30); strokec(cr, WHITE, 4, 0.5)
    rrect(cr, 1706, 714 - 408 * f, 48, max(1, 408 * f), 24); fillc(cr, RED)
    text(cr, "YOU OWE", 1730, 270, 32, RED, prog(t, k))
    with pop(cr, CX, 240, popin(t, 0.6 * d)):
        tag(cr, CX, 240, "RECIPROCITY", GOLD, DARK, 56)


def s_mail_survey(cr, t, d, A, C):
    tag(cr, CX, 180, "SURVEY BY MAIL", PANEL, GREY, 34, prog(t, 0.05))
    for j, (x, lab, gifted) in enumerate([(560, "NO GIFT", False), (1360, "SMALL GIFT INSIDE", True)]):
        rrect(cr, x - 220, 300, 440, 260, 14); fillc(cr, WHITE)
        cr.move_to(x - 220, 300); cr.line_to(x, 450); cr.line_to(x + 220, 300); strokec(cr, GREY, 4)
        text(cr, lab, x, 610, 34, GOLD if gifted else GREY)
        if gifted:
            with pop(cr, x + 170, 300, popin(t, 0.2 * d)):
                gift(cr, x + 170, 300, 0.7, GOLD)
        # returns piling as small envelopes
        n = int(lin(t, 0.35 * d, 0.85 * d) * (9 if gifted else 5))
        for i in range(n):
            rrect(cr, x - 200 + (i % 5) * 82, 700 + (i // 5) * 70, 70, 50, 6); fillc(cr, GREEN if gifted else WHITE, 0.9)
    k = 0.8 * d
    if t > k:
        with pop(cr, 1360, 260, popin(t, k)):
            tag(cr, 1360, 250, "UP TO ~20 POINTS MORE", GREEN, DARK, 34)


def s_gift_hook(cr, t, d, A, C):
    # left: two friends exchanging gifts (good); right: gift on fishing hook
    person(cr, 300, 860, 1.0, face="happy", ra=-80); person(cr, 620, 860, 1.0, face="happy", la=80)
    heart(cr, 460, 560, 36, RED, prog(t, 0.1))
    text(cr, "HOLDS FRIENDSHIPS", 460, 420, 36, GREEN, prog(t, 0.15 * d))
    k = 0.5 * d
    f = prog(t, k)
    if f > 0:
        sway = 20 * math.sin(t * 2)
        line(cr, 1380, 130, 1380 + sway, 520, GREY, 3, f)
        cr.new_path(); cr.arc(1380 + sway, 545, 26, 0, math.pi); strokec(cr, GREY, 6, f)
        gift(cr, 1380 + sway, 640, 0.9, RED, f)
        text(cr, "WHEN THE GIFT IS BAIT", 1380, 860, 42, RED, f)
        person(cr, 1680, 880, 1.0, face="happy", ra=-110, a=f)


# ------------------------------------------------------------ L2 foot in the door
def s_door_to_door(cr, t, d, A, C):
    ground(cr, 860, 0, W, 0.3)
    for i, x in enumerate([1000, 1400, 1800]):
        house(cr, x, 860, 1.4)
    u = eio(lin(t, 0.05, 0.7 * d))
    x = mix(60, 720, u)
    person(cr, x, 860, 1.1, face="happy", **(walk_pose(t, 7, 22) if 0 < u < 1 else {}))
    rrect(cr, x + 30, 860 - 150, 60, 80, 6); fillc(cr, WHITE)
    person(cr, x + 120, 860, 1.1, face="neutral", **(walk_pose(t + 0.4, 7, 22) if 0 < u < 1 else {}))
    tag(cr, 560, 250, "1966 · CALIFORNIA", GOLD, DARK, 40, prog(t, 0.1))
    text(cr, "FREEDMAN & FRASER", 560, 340, 36, WHITE, prog(t, 0.3 * d))


def s_yard_sign(cr, t, d, A, C):
    ph = A["phase"]
    ground(cr, 880, 0, W, 0.3)
    house(cr, 400, 880, 1.6)
    f = prog(t, 0.1, 0.7)
    yard_sign_shape(cr, 860, 880, 520 * f + 1, 300 * f + 1, "DRIVE CAREFULLY", f, WHITE, RED, 48)
    if ph == 1:
        person(cr, 1180, 880, 1.2, face="angry", la=40, ra=-40)
        k = 0.45 * d
        if t > k:
            with pop(cr, 1180, 520, popin(t, k)):
                speech(cr, 1180, 520, "NO WAY.", 40, RED, WHITE)
            bars2(cr, 1420, 800, 380, [17], ["ASKED COLD"], [RED], t, k + 0.4)
    else:
        person(cr, 1180, 880, 1.2, face="happy", ra=-140)
        k = 0.2 * d
        bars2(cr, 1380, 800, 380, [17, 76], ["COLD", "SMALL YES FIRST"], [RED, GREEN], t, k, bw=140, gap=110)
        if t > 0.7 * d:
            tag(cr, 1580, 190, "4X MORE", GOLD, DARK, 44, prog(t, 0.7 * d))


def s_small_sign(cr, t, d, A, C):
    ground(cr, 880, 0, W, 0.3)
    house(cr, 600, 880, 1.6)
    with pop(cr, 1100, 760, popin(t, 0.15 * d)):
        rrect(cr, 1010, 700, 180, 90, 8); fillc(cr, WHITE)
        text(cr, "BE A SAFE", 1100, 740, 22, DARK); text(cr, "DRIVER", 1100, 770, 22, DARK)
        line(cr, 1100, 790, 1100, 880, (0.55, 0.42, 0.32), 6)
    tag(cr, 1100, 620, "TINY", GOLD, DARK, 30, prog(t, 0.2 * d))
    person(cr, 1400, 880, 1.2, face="happy", ra=-150)
    k = 0.6 * d
    for i in range(5):
        x = 300 + i * 330
        with pop(cr, x, 230, popin(t, k + i * 0.12)):
            check(cr, x, 230, 34, prog(t, k + i * 0.12 + 0.1), GREEN, 10)
    text(cr, "ALMOST ALL SAID YES", CX, 340, 44, GREEN, prog(t, k + 0.5))


def s_self_image(cr, t, d, A, C):
    # mirror: plain person -> person with badge "I SUPPORT THIS"
    rrect(cr, 1080, 200, 520, 680, 220); fillc(cr, (0.6, 0.75, 0.9), 0.18); rrect(cr, 1080, 200, 520, 680, 220); strokec(cr, WHITE, 6, 0.6)
    person(cr, 560, 880, 1.5, face="neutral" if t < 0.4 * d else "happy")
    person(cr, 1340, 840, 1.3, face="happy", a=0.7)
    k = 0.3 * d
    if t > k:
        with pop(cr, 1340, 420, popin(t, k)):
            speech(cr, 1340, 400, "I'M THE KIND OF PERSON", 30, GOLD, DARK)
            text(cr, "WHO SUPPORTS THIS", 1340, 480, 30, GOLD)
    k2 = 0.7 * d
    with pop(cr, 560, 260, popin(t, k2)):
        tag(cr, 560, 260, "FOOT IN THE DOOR", TEAL, DARK, 48)
    # foot in door icon
    if t > k2:
        door(cr, 860, 880, prog(t, k2))


def s_escalating_asks(cr, t, d, A, C):
    tag(cr, CX, 180, "YOU'LL KNOW THIS ONE IF...", PANEL, GREY, 34, prog(t, 0.05))
    person(cr, 260, 880, 1.3, face="happy", ra=-120)
    asks = [("$10", 1.0), ("$50", 1.4), ("YOUR CAR?", 2.0)]
    tt = seq(t, d, 3, 0.15, 0.7)
    for i, (s, sc) in enumerate(asks):
        f = popin(t, tt[i])
        if f <= 0: continue
        x = 640 + i * 420; y = 640 - i * 90
        with pop(cr, x, y, f):
            size = 40 * sc
            rrect(cr, x - 170, y - size, 340, size * 1.8, 24); fillc(cr, [GREEN, GOLD, RED][i])
            text(cr, s, x, y + size * 0.35, fit(cr, s, size, 300), DARK)
        if i > 0: arrow(cr, x - 380, y + 120, x - 190, y + 60, WHITE, 5, f)
    person(cr, 1720, 880, 1.2, face="shock" if t > tt[2] else "neutral")


# ------------------------------------------------------------ L3 door in the face
def s_huge_ask(cr, t, d, A, C):
    person(cr, 1500, 880, 1.3, face="neutral" if t < 0.5 * d else "angry")
    f = prog(t, 0.1, 0.8)
    with pop(cr, 700, 520, f):
        rrect(cr, 300, 300, 800, 440, 30); fillc(cr, RED)
        text(cr, "A HUGE", 700, 470, 90, WHITE); text(cr, "REQUEST", 700, 590, 90, WHITE)
    k = 0.55 * d
    if t > k:
        with pop(cr, 1500, 470, popin(t, k)):
            cross(cr, 1500, 470, 60, prog(t, k), RED, 14)
        tag(cr, 1500, 330, "NO!", RED, WHITE, 44, prog(t, k + 0.2))


def s_campus_ask(cr, t, d, A, C):
    ph = A["phase"]
    tag(cr, CX, 170, "1975 · ROBERT CIALDINI'S TEAM", GOLD, DARK, 34, prog(t, 0.05))
    hx, hy = person(cr, 480, 880, 1.3, face="happy", ra=-70)
    rrect(cr, 520, 700, 70, 90, 6); fillc(cr, WHITE)
    if ph == 1:
        sx, sy = person(cr, 1440, 880, 1.3, face="shock")
        with pop(cr, 900, 420, popin(t, 0.2 * d)):
            panel(cr, 900, 420, 620, 250)
            text(cr, "2 HOURS A WEEK", 900, 390, 44, WHITE)
            text(cr, "FOR 2 YEARS", 900, 460, 56, RED)
        if t > 0.75 * d:
            cross(cr, 1440, 560, 44, prog(t, 0.75 * d), RED, 12)
    else:
        sx, sy = person(cr, 1440, 880, 1.3, face="happy" if t > 0.6 * d else "neutral")
        rrect(cr, 650, 280, 500, 220, 24); fillc(cr, RED, 0.25)
        text(cr, "2 YEARS", 900, 410, 70, RED, 0.5); line(cr, 700, 390, 1100, 390, RED, 8, 0.8)
        k = 0.35 * d
        with pop(cr, 900, 620, popin(t, k)):
            panel(cr, 900, 620, 560, 200, GOLD, GOLD)
            text(cr, "ZOO TRIP", 900, 600, 52, DARK)
            text(cr, "ONCE · 2 HOURS", 900, 670, 36, DARK)
        if t > 0.7 * d:
            check(cr, 1440, 560, 44, prog(t, 0.7 * d), GREEN, 12)


def s_zoo_bars(cr, t, d, A, C):
    tag(cr, CX, 180, "AGREED TO THE ZOO TRIP", PANEL, WHITE, 38, prog(t, 0.05))
    bars2(cr, 620, 820, 480, [17, 50], ["ASKED ALONE", "AFTER THE BIG NO"], [RED, GREEN], t, 0.15 * d, bw=200, gap=280)
    if t > 0.75 * d:
        with pop(cr, 1500, 420, popin(t, 0.75 * d)):
            tag(cr, 1500, 420, "~3X", GOLD, DARK, 70)


def s_seesaw(cr, t, d, A, C):
    tilt = 0.22 * math.sin(min(1, t / (0.6 * d)) * math.pi * 1.0)
    px, py = CX, 700
    cr.move_to(px - 60, 860); cr.line_to(px, py); cr.line_to(px + 60, 860); cr.close_path(); fillc(cr, GREY)
    cr.save(); cr.translate(px, py); cr.rotate(tilt)
    rrect(cr, -560, -14, 1120, 28, 14); fillc(cr, GOLD)
    cr.restore()
    lx, ly = px - 480 * math.cos(tilt), py - 480 * math.sin(tilt)
    rx, ry = px + 480 * math.cos(tilt), py + 480 * math.sin(tilt)
    person(cr, lx, ly - 14, 1.0, face="happy", sit=True)
    person(cr, rx, ry - 14, 1.0, face="neutral", sit=True)
    text(cr, "THEY BACK DOWN", lx, 360, 34, GREEN, prog(t, 0.15 * d))
    text(cr, "YOU BACK DOWN TOO", rx, 360, 34, GOLD, prog(t, 0.4 * d))
    with pop(cr, CX, 220, popin(t, 0.65 * d)):
        tag(cr, CX, 220, "THE DOOR IN THE FACE", TEAL, DARK, 48)


def s_price_ladder(cr, t, d, A, C):
    tag(cr, CX, 180, "YOU'LL KNOW THIS ONE IF...", PANEL, GREY, 34, prog(t, 0.05))
    items = [("PRO MAX", "$2,000", RED), ("PLUS", "$900", GOLD), ("BASIC", "$400", GREY)]
    tt = seq(t, d, 3, 0.1, 0.4)
    for i, (n, p, c) in enumerate(items):
        f = popin(t, tt[i])
        if f <= 0: continue
        x = 480 + i * 480
        with pop(cr, x, 520, f):
            panel(cr, x, 520, 380, 420, PANEL, c)
            text(cr, n, x, 400, 40, c)
            text(cr, p, x, 540, 80, WHITE)
    k = 0.6 * d
    if t > k:
        with pop(cr, 960, 800, popin(t, k)):
            tag(cr, 960, 800, "SUDDENLY REASONABLE", GREEN, DARK, 40)
        rrect(cr, 770, 300, 380, 420, 24); strokec(cr, GREEN, 8, prog(t, k))


# ------------------------------------------------------------ L4 low ball
def s_deal_worse(cr, t, d, A, C):
    person(cr, 380, 880, 1.3, face="happy" if t < 0.5 * d else "shock", ra=-80)
    person(cr, 1540, 880, 1.3, face="happy", la=80)
    k = 0.5 * d
    with pop(cr, CX, 450, popin(t, 0.1)):
        panel(cr, CX, 450, 640, 360, WHITE, WHITE)
        text(cr, "DEAL", CX, 340, 40, DARK)
        if t < k:
            text(cr, "$99", CX, 480, 110, GREEN)
        else:
            text(cr, "$99", CX, 430, 60, GREY); line(cr, CX - 70, 410, CX + 70, 410, RED, 8)
            text(cr, "$149", CX, 560, 110, RED, prog(t, k))
    check(cr, 380, 560, 40, prog(t, 0.25 * d), GREEN, 10)
    text(cr, "YOU SAID YES", 380, 480, 30, GREEN, prog(t, 0.25 * d))
    if t > k: text(cr, "THEN...", 1540, 480, 40, RED, prog(t, k))


def s_alarm_7am(cr, t, d, A, C):
    person(cr, 420, 880, 1.3, face="happy" if t < 0.5 * d else "shock", ra=-140)
    check(cr, 420, 470, 40, prog(t, 0.1 * d), GREEN, 10)
    text(cr, "SURE, I'LL DO IT", 420, 400, 32, GREEN, prog(t, 0.1 * d))
    k = 0.5 * d
    if t > k:
        rattle = 6 * math.sin(t * 40)
        with pop(cr, 1250, 500, popin(t, k)):
            circle(cr, 1250 + rattle, 520, 200); fillc(cr, PANEL); circle(cr, 1250 + rattle, 520, 200); strokec(cr, RED, 10)
            for sx in (-1, 1):
                circle(cr, 1250 + rattle + sx * 140, 340, 50); fillc(cr, RED)
            line(cr, 1250 + rattle, 520, 1250 + rattle, 380, WHITE, 10)
            line(cr, 1250 + rattle, 520, 1250 + rattle + 0.1, 400 + 0.1, GOLD, 6)
            line(cr, 1250 + rattle, 520, 1250 + rattle, 640, WHITE, 10)
        tag(cr, 1250, 820, "STARTS AT 7 AM", RED, WHITE, 44, prog(t, k + 0.3))


def s_showed_up(cr, t, d, A, C):
    tag(cr, CX, 180, "OF THOSE WHO SAID YES...", PANEL, WHITE, 36, prog(t, 0.05))
    n = 20
    on = int(lin(t, 0.15 * d, 0.6 * d) * 19)
    for i in range(n):
        x = 260 + (i % 10) * 140; y = 560 + (i // 10) * 260
        here = i < on
        person(cr, x, y, 0.7, face="tired" if here else "neutral", a=1.0 if here else 0.25)
    if t > 0.6 * d:
        with pop(cr, 1500, 320, popin(t, 0.6 * d)):
            tag(cr, 1500, 320, "95% SHOWED UP", GREEN, DARK, 46)
        text(cr, "at 7 in the morning", 700, 320, 36, GREY, prog(t, 0.65 * d))


def s_handshake_crack(cr, t, d, A, C):
    hx1, hy1 = person(cr, 700, 880, 1.5, face="strain", ra=-80)
    hx2, hy2 = person(cr, 1220, 880, 1.5, face="happy", la=80)
    circle(cr, CX, 680, 30); fillc(cr, WHITE)
    k = 0.3 * d
    f = prog(t, k, 0.8)
    if f > 0:
        pts = [(CX, 620), (CX - 14, 650), (CX + 10, 680), (CX - 8, 720)]
        cr.move_to(*pts[0])
        for p in pts[1:]: cr.line_to(*p)
        strokec(cr, RED, 5, f)
    with pop(cr, CX, 300, popin(t, 0.1)):
        speech(cr, CX, 300, "BUT YOU PROMISED...", 40, PANEL, WHITE)
    text(cr, "THEY CHANGED THE DEAL", 1220, 460, 32, RED, prog(t, 0.6 * d))


def s_fees_stack(cr, t, d, A, C):
    tag(cr, CX, 170, "YOU'LL KNOW THIS ONE IF...", PANEL, GREY, 34, prog(t, 0.05))
    panel(cr, 520, 520, 520, 520)
    text(cr, "FLIGHT", 520, 330, 40, GOLD)
    text(cr, "$59", 520, 440, 90, GREEN)
    fees = ["SEAT", "BAG", "CARRY-ON", "SERVICE FEE"]
    tt = seq(t, d, 4, 0.2, 0.7)
    for i, s in enumerate(fees):
        f = popin(t, tt[i])
        if f <= 0: continue
        y = 520 + i * 80
        with pop(cr, 520, y, f):
            text(cr, f"+ {s}", 520, y + 12, 34, RED)
    total = 59 + int(lin(t, 0.2 * d, 0.8 * d) * 130)
    with pop(cr, 1350, 520, popin(t, 0.2 * d)):
        circle(cr, 1350, 520, 230); fillc(cr, RED, 0.2); circle(cr, 1350, 520, 230); strokec(cr, RED, 6)
        text(cr, "TOTAL", 1350, 450, 40, WHITE)
        text(cr, f"${total}", 1350, 580, 110, RED)


# ------------------------------------------------------------ L5 countdown
def s_urgency_banners(cr, t, d, A, C):
    items = [("ONLY 2 LEFT", GOLD, 520, 330), ("SALE ENDS AT MIDNIGHT", RED, 1250, 470), ("12 PEOPLE LOOKING NOW", PURP, 700, 650)]
    tt = seq(t, d, 3, 0.05, 0.6)
    for i, (s, c, x, y) in enumerate(items):
        f = popin(t, tt[i])
        if f <= 0: continue
        sh = 4 * math.sin(t * 30 + i) if t < tt[i] + 0.5 else 0
        with pop(cr, x, y, f):
            tag(cr, x + sh, y, s, c, DARK if c != RED else WHITE, 56)
    person(cr, 1560, 880, 1.3, face="strain")
    for i in range(3):
        circle(cr, 1500 + i * 40, 600, 6); fillc(cr, WHITE, 0.4 + 0.6 * (int(t * 4) % 3 == i))


def s_rare_gem(cr, t, d, A, C):
    # many grey stones vs one glowing gem; brain + FOMO
    rnd = random.Random(5)
    for i in range(24):
        x = 160 + rnd.random() * 760; y = 380 + rnd.random() * 420
        circle(cr, x, y, 26 + rnd.random() * 10); fillc(cr, GREY, 0.35)
    text(cr, "COMMON = MEH", 540, 300, 40, GREY, prog(t, 0.1))
    glow(cr, 1360, 560, 260, PURP, 0.5 * prog(t, 0.25 * d))
    with pop(cr, 1360, 560, popin(t, 0.25 * d)):
        cr.move_to(1360, 420); cr.line_to(1460, 520); cr.line_to(1360, 700); cr.line_to(1260, 520); cr.close_path(); fillc(cr, PURP)
        cr.move_to(1260, 520); cr.line_to(1460, 520); strokec(cr, WHITE, 3, 0.6)
    text(cr, "RARE = VALUABLE", 1360, 300, 40, GOLD, prog(t, 0.3 * d))
    k = 0.6 * d
    if t > k:
        with pop(cr, CX, 820, popin(t, k)):
            tag(cr, CX, 820, "DON'T MISS OUT!", RED, WHITE, 44)


def s_fast_slow(cr, t, d, A, C):
    # left: running person under timer, blurred; right: calm person thinking with magnifier spotting the trick
    secs = max(0, 59 - int(t * 5))
    tag(cr, 480, 200, f"00:{secs:02d}", RED, WHITE, 56, prog(t, 0.05))
    x = 480 + 10 * math.sin(t * 12)
    person(cr, x, 860, 1.2, face="strain", **run_pose(t))
    text(cr, "FAST", 480, 340, 60, RED, prog(t, 0.1))
    text(cr, "no time to think", 480, 410, 30, GREY, prog(t, 0.2))
    k = 0.5 * d
    f = prog(t, k)
    line(cr, CX, 200, CX, 880, WHITE, 3, 0.2)
    hx, hy = person(cr, 1440, 860, 1.2, face="happy", ra=-140, a=f)
    if f > 0:
        circle(cr, 1560, 520, 70); strokec(cr, GOLD, 10, f); line(cr, 1510, 570, 1470, 640, GOLD, 12, f)
        text(cr, "SLOW", 1440, 340, 60, GREEN, f)
        text(cr, "you notice the trick", 1440, 410, 30, GREY, f)


def s_regret_bag(cr, t, d, A, C):
    tag(cr, CX, 180, "YOU'LL KNOW THIS ONE IF...", PANEL, GREY, 34, prog(t, 0.05))
    hx, hy = person(cr, 760, 880, 1.5, face="happy" if t < 0.4 * d else "strain", ra=-40)
    cr.save(); cr.translate(880, 760)
    rrect(cr, -60, -80, 120, 140, 10); fillc(cr, GOLD)
    cr.new_path(); cr.arc(0, -80, 34, math.pi, 2 * math.pi); strokec(cr, GOLD, 6)
    cr.restore()
    k = 0.4 * d
    if t > k:
        thought(cr, 1280, 420, 620, 180, hx + 30, hy - 50, prog(t, k))
        text(cr, "WAIT... DID I NEED THAT?", 1280, 435, 40, GOLD, prog(t, k))


# ------------------------------------------------------------ L6 uniform
def s_milgram(cr, t, d, A, C):
    ph = A["phase"]
    # wall dividing rooms; shock box with switches
    rrect(cr, 1180, 220, 20, 660, 6); fillc(cr, WHITE, 0.3)
    tag(cr, 560, 190, "EARLY 1960s · YALE", GOLD, DARK, 36, prog(t, 0.05))
    # shock generator
    panel(cr, 560, 540, 600, 160, (0.2, 0.22, 0.28), WHITE)
    lit = int(lin(t, 0.2 * d, 0.8 * d) * 10)
    for i in range(10):
        x = 300 + i * 58
        rrect(cr, x, 500, 36, 50, 6); fillc(cr, RED if i < lit else GREY, 1 if i < lit else 0.5)
    text(cr, "15V", 318, 590, 20, WHITE, 0.7); text(cr, "450V", 818, 590, 20, RED, 0.9)
    person(cr, 560, 880, 1.1, face="strain", ra=-150, re=-160, la=150, le=160)
    text(cr, "THE VOLUNTEER", 560, 420, 30, WHITE, prog(t, 0.1 * d))
    if ph == 1:
        lx, ly = person(cr, 1500, 880, 1.1, face="neutral", sit=True)
        cross(cr, 1580, 460, 30, prog(t, 0.5 * d), RED, 9)
        text(cr, "WRONG ANSWER = SHOCK", 1500, 380, 32, RED, prog(t, 0.5 * d))
        if t > 0.5 * d: lightning(cr, 1300, 560, 1.0, GOLD, 0.5 + 0.5 * math.sin(t * 20))
    else:
        lx, ly = person(cr, 1500, 880, 1.1, face="happy", sit=True)
        k = 0.15 * d
        with pop(cr, 1500, 380, popin(t, k)):
            tag(cr, 1500, 380, "AN ACTOR", GOLD, DARK, 40)
        k2 = 0.45 * d
        with pop(cr, 1500, 260, popin(t, k2)):
            tag(cr, 1500, 260, "SHOCKS: FAKE", GREEN, DARK, 36)
        if t > 0.7 * d:
            thought(cr, 900, 300, 380, 100, 600, 680, prog(t, 0.7 * d))
            text(cr, "it's real...", 900, 312, 34, RED, prog(t, 0.7 * d))


def s_lab_coat(cr, t, d, A, C):
    rrect(cr, 1180, 220, 20, 660, 6); fillc(cr, WHITE, 0.3)
    person(cr, 520, 880, 1.2, face="strain", ra=-150, re=-160)
    hx, hy = labcoat_man(cr, 860, 880, 1.3, face="cold")
    v = 75 + int(lin(t, 0.05, 0.6 * d) * 300)
    tag(cr, 520, 400, f"{v} VOLTS", RED, WHITE, 40, prog(t, 0.05))
    shake = 8 * math.sin(t * 30) if t < 0.55 * d else 0
    with pop(cr, 1520, 420, popin(t, 0.15 * d)):
        speech(cr, 1520 + shake, 420, "OW! STOP!", 44, RED, WHITE)
    person(cr, 1520, 880, 1.1, face="sad", sit=True)
    k = 0.55 * d
    if t > k:
        with pop(cr, 860, 300, popin(t, k)):
            speech(cr, 860, 280, "PLEASE CONTINUE.", 36, WHITE, DARK)
        k2 = 0.75 * d
        if t > k2:
            text(cr, "\"The experiment requires that you continue.\"", CX, 180, 30, GREY, prog(t, k2))


def s_predict_vs_real(cr, t, d, A, C):
    tag(cr, CX, 170, "HOW MANY WENT ALL THE WAY TO 450V?", PANEL, WHITE, 34, prog(t, 0.05))
    # predicted
    f1 = prog(t, 0.1 * d, 0.6)
    rrect(cr, 540, 800 - 6 * f1, 200, max(1, 6 * f1), 4); fillc(cr, GREY)
    text(cr, "~1%", 640, 760, 60, GREY, f1)
    text(cr, "PREDICTED", 640, 860, 30, WHITE, f1)
    k = 0.45 * d
    f2 = prog(t, k, 1.2)
    hh = 520 * 0.65 * f2
    if f2 > 0:
        rrect(cr, 1180, 800 - hh, 200, max(1, hh), 14); fillc(cr, RED)
        text(cr, f"{int(65 * f2)}%", 1280, 800 - hh - 30, 80, RED)
    text(cr, "ACTUALLY DID", 1280, 860, 30, WHITE, prog(t, k))
    if t > 0.85 * d:
        lightning(cr, 1480, 420, 1.4, GOLD, prog(t, 0.85 * d))


def s_title_coat_voice(cr, t, d, A, C):
    items = [("A TITLE", "DR."), ("A COAT", None), ("A CALM VOICE", "...")]
    tt = seq(t, d, 3, 0.15, 0.6)
    for i, (lab, ico) in enumerate(items):
        f = popin(t, tt[i])
        if f <= 0: continue
        x = 420 + i * 540
        with pop(cr, x, 500, f):
            panel(cr, x, 500, 400, 440)
            if i == 0:
                rrect(cr, x - 130, 380, 260, 120, 12); fillc(cr, WHITE); text(cr, "DR.", x, 465, 80, DARK)
            elif i == 1:
                labcoat_man(cr, x, 580, 0.9)
            else:
                for j in range(4):
                    cr.new_path(); cr.arc(x - 80, 450, 40 + j * 30, -0.5, 0.5); strokec(cr, TEAL, 6, 1 - j * 0.2)
                person(cr, x - 110, 560, 0.6, head_only=True, face="cold")
            text(cr, lab, x, 670, 38, GOLD)
    k = 0.75 * d
    with pop(cr, CX, 830, popin(t, k)):
        tag(cr, CX, 830, "NOT MONSTERS. OBEDIENT.", RED, WHITE, 40)


# ------------------------------------------------------------ L7 love bomb
def s_love_bomb_phone(cr, t, d, A, C):
    big_phone(cr, 760, 540, 520, 780)
    msgs = ["You're my soulmate", "I've never felt this", "Good morning beautiful", "Can't stop thinking of you", "Let's move in together"]
    n = int(lin(t, 0.05, 0.6 * d) * 5)
    for i in range(min(n, 5)):
        chat_bubble(cr, 760, 280 + i * 120, 420, msgs[i], (1.0, 0.55, 0.7), DARK, 28)
    cnt = 1 + int(lin(t, 0.05, 0.8 * d) * 300)
    with pop(cr, 1000, 190, popin(t, 0.1)):
        circle(cr, 1000, 190, 52); fillc(cr, RED); text(cr, str(cnt), 1000, 205, 36, WHITE)
    tag(cr, 1440, 230, "DAY 14", GOLD, DARK, 44, prog(t, 0.1))
    k = 0.6 * d
    if t > k:
        for i in range(3):
            with pop(cr, 1330 + i * 150, 640, popin(t, k + i * 0.15)):
                gift(cr, 1330 + i * 150, 640, 0.75, [RED, GOLD, PURP][i])
    person(cr, 1560, 900, 0.9, face="happy")
    rnd = random.Random(2)
    for i in range(int(lin(t, 0.2, d) * 14)):
        heart(cr, 1150 + rnd.random() * 650, 300 + rnd.random() * 220, 14 + rnd.random() * 10, RED, 0.7)


def s_fast_bond(cr, t, d, A, C):
    items = ["EARLY INTIMACY", "SHARING TOO MUCH TOO SOON", "A STRONG BOND, FAR TOO FAST"]
    tt = seq(t, d, 3, 0.1, 0.55)
    for i, s in enumerate(items):
        f = popin(t, tt[i])
        if f <= 0: continue
        y = 330 + i * 150
        with pop(cr, 760, y, f):
            panel(cr, 760, y, 1000, 110, PANEL, RED)
            text(cr, s, 760, y + 14, fit(cr, s, 44, 920), WHITE)
    # speedometer
    cx, cy, r = 1560, 620, 200
    cr.new_path(); cr.arc(cx, cy, r, math.pi, 2 * math.pi); strokec(cr, WHITE, 10, 0.4)
    cr.new_path(); cr.arc(cx, cy, r, 1.75 * math.pi, 2 * math.pi); strokec(cr, RED, 14)
    an = math.pi + math.pi * min(0.97, lin(t, 0.1, 0.7 * d) * 0.97 + 0.02 * math.sin(t * 20))
    line(cr, cx, cy, cx + math.cos(an) * r * 0.85, cy + math.sin(an) * r * 0.85, GOLD, 10)
    circle(cr, cx, cy, 18); fillc(cr, GOLD)
    text(cr, "BOND SPEED", cx, cy + 80, 32, GOLD)
    text(cr, "LOVE BOMBING", 760, 200, 52, RED, prog(t, 0.7 * d))


def s_study_dots(cr, t, d, A, C):
    tag(cr, CX, 170, "2023 STUDY · 65 PEOPLE", GOLD, DARK, 40, prog(t, 0.05))
    k = 0.45 * d
    for i in range(65):
        x = 380 + (i % 13) * 90; y = 330 + (i // 13) * 95
        f = popin(t, 0.1 + i * 0.012)
        if f <= 0: continue
        circle(cr, x, y, 28 * f); fillc(cr, WHITE, 0.25)
    if t > k:
        f = prog(t, k, 1.0)
        for i in range(65):
            if (i * 37) % 65 < 65 * 0.62 * f:
                x = 380 + (i % 13) * 90; y = 330 + (i // 13) * 95
                heart(cr, x, y, 26, RED)
        text(cr, "MOST: \"IT STARTED WITH LOVE BOMBING\"", CX, 860, 40, RED, prog(t, k + 0.5))


def s_grow_vs_built(cr, t, d, A, C):
    # left: plant growing slowly with heart; right: huge instant heart dropped in, with crack
    ground(cr, 820, 0, W, 0.3)
    g = lin(t, 0.05, 0.9 * d)
    tree(cr, 520, 820, g, t)
    text(cr, "REAL LOVE GROWS", 520, 220, 44, GREEN, prog(t, 0.05))
    k = 0.3 * d
    if t > k:
        fy = mix(-200, 560, eo(lin(t, k, k + 0.5)))
        heart(cr, 1400, fy, 170, RED, 1.0, broken=0.25 * prog(t, 0.7 * d))
        text(cr, "A LOVE BOMB ARRIVES BUILT", 1400, 220, 40, RED, prog(t, k))
    if t > 0.75 * d:
        text(cr, "\"like a movie\"", 1400, 860, 36, GOLD, prog(t, 0.75 * d))


# ------------------------------------------------------------ L8 hot and cold
def s_hot_cold(cr, t, d, A, C):
    k = 0.45 * d
    cold = t > k
    bg = COLD if cold else HOT
    glow(cr, 640, 520, 520, bg, 0.25)
    hx, hy = person(cr, 640, 880, 1.4, face="happy" if not cold else "cold", la=(80 if not cold else 20), col=WHITE)
    if not cold:
        for i in range(5): heart(cr, 640 + 120 * math.sin(t * 2 + i), 400 + 50 * math.cos(t * 3 + i), 22, RED, 0.8)
        tag(cr, 640, 220, "DAY 1: ADORES YOU", HOT, DARK, 40)
    else:
        tag(cr, 640, 220, "DAY 2: DISTANT", COLD, DARK, 40)
        for i in range(8):
            x = 380 + (i * 73) % 520; y = 300 + ((t * 80 + i * 60) % 500)
            star(cr, x, y, 8, WHITE, 0.5)
    person(cr, 1300, 880, 1.4, face="happy" if not cold else "sad", ra=-30 if not cold else -60)
    # thermometer
    tx = 1680
    rrect(cr, tx - 26, 260, 52, 480, 26); strokec(cr, WHITE, 4, 0.6)
    lvl = 0.9 if not cold else 0.15
    lvl = mix(0.9, 0.15, eio(lin(t, k - 0.3, k + 0.3)))
    rrect(cr, tx - 18, 740 - 460 * lvl, 36, 460 * lvl, 18); fillc(cr, mixc(COLD, HOT, lvl))
    circle(cr, tx, 760, 46); fillc(cr, mixc(COLD, HOT, lvl))
    if cold:
        thought(cr, 1300, 420, 300, 110, 1300, 650, prog(t, k + 0.3))
        text(cr, "WHAT DID I DO?", 1300, 432, 30, GOLD, prog(t, k + 0.3))


def s_silent_phone(cr, t, d, A, C):
    big_phone(cr, 700, 540, 480, 740)
    text(cr, "No new messages", 700, 540, 34, GREY, prog(t, 0.05))
    text(cr, "Seen 9:02 PM", 700, 760, 26, GREY, prog(t, 0.2))
    for i, s in enumerate(["hey?", "are you ok?", "did I do something?"]):
        f = popin(t, 0.2 * d + i * 0.15 * d)
        if f > 0:
            chat_bubble(cr, 760, 270 + i * 80, 300, s, BLUE, DARK, 24, f)
    hx, hy = person(cr, 1300, 880, 1.3, face="sad", ra=-140, re=-170)
    k = 0.6 * d
    if t > k:
        with pop(cr, 1500, 330, popin(t, k)):
            tag(cr, 1500, 330, "THE COLD SHOULDER", COLD, DARK, 40)
        text(cr, "a power play", 1500, 420, 34, GREY, prog(t, k + 0.3))


def s_chase_sun(cr, t, d, A, C):
    # person on treadmill running towards a warm sun that keeps backing away
    k = 0.15 * d
    sunx = 1450 + 60 * math.sin(t * 0.8)
    glow(cr, sunx, 380, 300, HOT, 0.4)
    circle(cr, sunx, 380, 110); fillc(cr, HOT)
    heart(cr, sunx, 380, 50, WHITE, 0.9)
    text(cr, "THE WARMTH", sunx, 560, 34, HOT, prog(t, 0.05))
    rrect(cr, 300, 820, 700, 40, 20); fillc(cr, GREY, 0.5)
    for i in range(8):
        x = 300 + ((i * 90 - t * 300) % 700)
        line(cr, x, 822, x, 858, DARK, 4, 0.6)
    person(cr, 650, 820, 1.3, face="strain", **run_pose(t, 12 + 6 * lin(t, 0, d)))
    eff = lin(t, 0.2 * d, 0.9 * d)
    bar(cr, 300, 260, 600, 46, eff, RED, "EFFORT TO EARN IT BACK", None)
    if t > 0.7 * d:
        tag(cr, 650, 420, "HARDER AND HARDER", RED, WHITE, 36, prog(t, 0.7 * d))


def s_mood_meter(cr, t, d, A, C):
    tag(cr, CX, 170, "YOU'LL KNOW THIS ONE IF...", PANEL, GREY, 34, prog(t, 0.05))
    # pie: time spent managing their mood vs your own life
    cx, cy, r = 700, 560, 260
    f = lin(t, 0.15 * d, 0.6 * d)
    cr.move_to(cx, cy); cr.arc(cx, cy, r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * 0.8 * f); cr.close_path(); fillc(cr, COLD, 0.9)
    cr.move_to(cx, cy); cr.arc(cx, cy, r, -math.pi / 2 + 2 * math.pi * 0.8 * f, 1.5 * math.pi); cr.close_path(); fillc(cr, GOLD, 0.9)
    text(cr, "THEIR MOOD", 1300, 440, 50, COLD, prog(t, 0.2 * d))
    text(cr, "YOUR LIFE", 1300, 620, 50, GOLD, prog(t, 0.4 * d))
    rrect(cr, 1080, 400, 40, 40, 8); fillc(cr, COLD, prog(t, 0.2 * d))
    rrect(cr, 1080, 580, 40, 40, 8); fillc(cr, GOLD, prog(t, 0.4 * d))


# ------------------------------------------------------------ L9 island
def s_badmouth(cr, t, d, A, C):
    hx, hy = person(cr, 520, 880, 1.4, face="cold", la=40)
    yx, yy = person(cr, 900, 880, 1.4, face="sad")
    lines = ["Your best friend is jealous.", "Your family doesn't get you.", "Only I really understand you."]
    tt = seq(t, d, 3, 0.1, 0.7)
    for i, s in enumerate(lines):
        f = popin(t, tt[i])
        if f <= 0: continue
        y = 300 + i * 140
        with pop(cr, 1360, y, f):
            speech(cr, 1360, y, s, 34, RED if i == 2 else PANEL, WHITE)
    for i, x in enumerate([1250, 1500, 1750]):
        person(cr, x, 900, 0.8, face="neutral", a=0.8 - 0.5 * lin(t, 0.3 * d, d))


def s_friends_fade(cr, t, d, A, C):
    tag(cr, CX, 150, "FROM THE SAME STUDY", GOLD, DARK, 36, prog(t, 0.05))
    hx, hy = person(cr, CX, 860, 1.3, face="sad")
    labs = ["BEST FRIEND", "MOM", "SISTER", "COWORKER", "OLD FRIEND", "DAD"]
    for i, l in enumerate(labs):
        ang = math.pi * (0.1 + 0.8 * i / 5)
        r = mix(380, 620, lin(t, 0.3 * d, 0.9 * d))
        x = CX + math.cos(ang) * r; y = 740 - math.sin(ang) * r * 0.55
        a = 1 - 0.75 * lin(t, 0.3 * d, 0.9 * d)
        person(cr, x, y + 120, 0.75, face="neutral", a=a)
        text(cr, l, x, y - 80, 24, WHITE, a)
    text(cr, "BAD-MOUTHED, OVER AND OVER", CX, 235, 40, RED, prog(t, 0.2 * d))


def s_island(cr, t, d, A, C):
    # water with an island shrinking; you alone + the manipulator
    for i in range(6):
        y = 640 + i * 40
        cr.move_to(0, y)
        for x in range(0, W + 40, 40): cr.line_to(x, y + 8 * math.sin(x / 80 + t * 2 + i))
        strokec(cr, BLUE, 3, 0.25)
    r = mix(700, 320, lin(t, 0.05, 0.8 * d))
    cr.save(); cr.translate(CX, 760); cr.scale(1, 0.22); circle(cr, 0, 0, r); fillc(cr, (0.75, 0.65, 0.45)); cr.restore()
    person(cr, CX - 70, 760, 1.2, face="sad")
    person(cr, CX + 90, 760, 1.2, face="cold")
    # friends leaving in boats
    for i, x in enumerate([260, 1660]):
        fx = x + (-1 if i == 0 else 1) * 160 * lin(t, 0.2 * d, d)
        cr.move_to(fx - 70, 700); cr.line_to(fx + 70, 700); cr.line_to(fx + 50, 740); cr.line_to(fx - 50, 740); cr.close_path(); fillc(cr, GREY, 0.7)
        person(cr, fx, 700, 0.6, face="neutral", a=0.6)
    k = 0.45 * d
    if t > k:
        with pop(cr, CX, 300, popin(t, k)):
            speech(cr, CX, 300, "\"HEY, THIS ISN'T NORMAL.\"", 38, PANEL, WHITE)
        text(cr, "one less person to say it", CX, 420, 32, GREY, prog(t, k + 0.4))
        cross(cr, CX + 380, 300, 30, prog(t, k + 0.6), RED, 9)


# ------------------------------------------------------------ L10 gaslight
def s_gas_lamp(cr, t, d, A, C):
    flick = 0.55 + 0.45 * abs(math.sin(t * 2.3) * math.sin(t * 5.1))
    lx, ly = 420, 360
    glow(cr, lx, ly, 360, GOLD, 0.45 * flick)
    line(cr, lx, 120, lx, 280, GREY, 6)
    cr.move_to(lx - 60, 280); cr.line_to(lx + 60, 280); cr.line_to(lx + 40, 440); cr.line_to(lx - 40, 440); cr.close_path(); fillc(cr, (0.95, 0.85, 0.5), 0.35 + 0.5 * flick)
    cr.move_to(lx - 60, 280); cr.line_to(lx + 60, 280); cr.line_to(lx + 40, 440); cr.line_to(lx - 40, 440); cr.close_path(); strokec(cr, GOLD, 5)
    tag(cr, 1300, 230, "GASLIGHT", GOLD, DARK, 60, prog(t, 0.05))
    text(cr, "AN OLD PLAY & FILM", 1300, 330, 32, GREY, prog(t, 0.1))
    person(cr, 900, 880, 1.3, face="cold", ra=-40)
    k = 0.45 * d
    wx, wy = person(cr, 1400, 880, 1.3, face="shock" if t > k else "neutral")
    if t > k:
        thought(cr, 1460, 520, 420, 120, wx, wy - 60, prog(t, k))
        text(cr, "AM I LOSING MY MIND?", 1460, 532, 30, RED, prog(t, k))


def s_denial_bubbles(cr, t, d, A, C):
    lines = ["THAT NEVER HAPPENED.", "YOU'RE TOO SENSITIVE.", "YOU'RE CRAZY.", "YOU ALWAYS REMEMBER WRONG."]
    tt = seq(t, d, 4, 0.05, 0.7)
    person(cr, 300, 880, 1.3, face="cold")
    sz = 1.3 - 0.45 * lin(t, 0.1, d)
    person(cr, 1680, 880, sz, face="sad")
    for i, s in enumerate(lines):
        f = popin(t, tt[i])
        if f <= 0: continue
        y = 260 + i * 150; x = 900 + (i % 2) * 120
        with pop(cr, x, y, f):
            speech(cr, x, y, s, 40, RED if i % 2 == 0 else PANEL, WHITE)
    text(cr, "YOU, SHRINKING", 1620, 560, 26, GREY, prog(t, 0.6 * d))


def s_story_flip(cr, t, d, A, C):
    tag(cr, CX, 170, "DOUBT YOUR OWN REALITY", PURP, DARK, 40, prog(t, 0.05))
    k = 0.5 * d
    u = eio(lin(t, k, k + 0.8))
    # card that flips: "YOU WERE HURT" -> "YOU'RE HURTING ME"
    sc = abs(math.cos(u * math.pi))
    cr.save(); cr.translate(CX, 520); cr.scale(max(0.02, sc), 1)
    rrect(cr, -420, -150, 840, 300, 30); fillc(cr, GREEN if u < 0.5 else RED)
    s = "THEY HURT YOU" if u < 0.5 else "YOU'RE HURTING THEM?!"
    text(cr, s, 0, 25, fit(cr, s, 70, 760), DARK if u < 0.5 else WHITE)
    cr.restore()
    person(cr, 300, 880, 1.2, face="sad" if u < 0.5 else "shock")
    person(cr, 1620, 880, 1.2, face="cold" if u < 0.5 else "sad")
    if t < k:
        speech(cr, 360, 360, "That hurt me.", 30, PANEL, WHITE, a=prog(t, 0.2 * d))


def s_darvo(cr, t, d, A, C):
    with pop(cr, CX, 260, popin(t, 0.05)):
        text(cr, "DARVO", CX, 310, 150, RED)
    items = [("D", "DENY"), ("A", "ATTACK"), ("RVO", "REVERSE VICTIM & OFFENDER")]
    tt = seq(t, d, 3, 0.3, 0.75)
    for i, (l, s) in enumerate(items):
        f = popin(t, tt[i])
        if f <= 0: continue
        y = 470 + i * 140
        with pop(cr, CX, y, f):
            panel(cr, CX, y, 1200, 110, PANEL, RED)
            text(cr, l, 470, y + 20, 56, GOLD, 1, "l")
            text(cr, s, 700, y + 16, fit(cr, s, 44, 800), WHITE, 1, "l")


def s_help_card(cr, t, d, A, C):
    glow(cr, CX, 520, 500, TEAL, 0.15)
    tag(cr, CX, 180, "IF THIS SOUNDS FAMILIAR", TEAL, DARK, 44, prog(t, 0.05))
    items = [("TALK", "to someone you trust, or a professional"), ("WRITE IT DOWN", "what happened, with dates"), ("TRUST", "your memory deserves a witness")]
    tt = seq(t, d, 3, 0.15, 0.7)
    for i, (h, s) in enumerate(items):
        f = popin(t, tt[i])
        if f <= 0: continue
        y = 350 + i * 180
        with pop(cr, CX, y, f):
            panel(cr, CX, y, 1260, 140, PANEL, TEAL)
            check(cr, 410, y, 34, prog(t, tt[i] + 0.3), GREEN, 10)
            text(cr, h, 480, y + 18, 46, TEAL, 1, "l")
            text(cr, s, 900, y + 14, fit(cr, s, 34, 680), WHITE, 1, "l")


# ------------------------------------------------------------ quiz
def s_quiz(cr, t, d, A, C):
    tag(cr, CX, 170, "QUICK TEST", GOLD, DARK, 50, prog(t, 0.05))
    panel(cr, CX, 500, 1200, 480, PANEL, WHITE, 1, 30)
    tt = seq(t, d, len(A["lines"]), 0.1, 0.55)
    for i, l in enumerate(A["lines"]):
        f = popin(t, tt[i])
        if f > 0:
            with pop(cr, 500, 360 + i * 120, f):
                circle(cr, 470, 348 + i * 120, 14); fillc(cr, GOLD)
                text(cr, l, 510, 365 + i * 120, fit(cr, l, 50, 1000), WHITE, 1, "l")
    k = 0.7 * d
    if t > k:
        with pop(cr, CX, 830, popin(t, k)):
            text(cr, "WHICH TACTIC?", CX, 850, 60, GOLD)


def s_quiz_answer(cr, t, d, A, C):
    glow(cr, CX, 560, 420, TEAL, 0.2)
    with pop(cr, CX, 520, popin(t, 0.05, 0.5)):
        cr.save(); cr.translate(CX, 520); cr.rotate(-0.04)
        size = fit(cr, A["ans"], 120, 1500)
        font(cr, size, True); w = tw(cr, A["ans"])
        rrect(cr, -w / 2 - 40, -size * 0.85, w + 80, size * 1.4, 14); strokec(cr, GOLD, 9)
        text(cr, A["ans"], 0, size * 0.33, size, GOLD)
        cr.restore()
    tag(cr, CX, 760, A["why"], PANEL, WHITE, 40, prog(t, 0.5))


SCENES = dict(SCENES)
SCENES.update({k[2:]: v for k, v in globals().items() if k.startswith("s_")})
