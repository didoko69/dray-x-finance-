import math, random
from lib_v2scenes import *
from lib_v3scenes import tag, heart
from lib_v3scenes import SCENES as _V3

CX = 960
ROUNDS = ["THE TUNNEL", "THE BANDWIDTH TAX", "THE BORROW", "THE WAIT", "THE BELIEF", "THE FINISH LINE", "THE JACKPOT", "THE GIVE"]
POOR = RED
RICH = GOLD
PURPLE = (0.7, 0.55, 1.0)
WOOD = (0.55, 0.42, 0.32)
CANE = (0.45, 0.75, 0.35)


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


def poor_fig(cr, x, y, s=1.0, face="strain", a=1.0, label=True, **pose):
    """the scarcity mind: storm cloud over the head"""
    hx, hy = person(cr, x, y, s, face=face, a=a, **pose)
    cloud(cr, hx, hy - 95 * s, 0.55 * s, (0.45, 0.48, 0.58), a)
    for k in range(3):
        line(cr, hx - 30 * s + k * 30 * s, hy - 70 * s, hx - 38 * s + k * 30 * s, hy - 50 * s, BLUE, 4, 0.7 * a)
    if label: tag(cr, x, y + 70 * s, "POOR MINDSET", POOR, WHITE, 30 * min(1.2, s), a)
    return hx, hy


def rich_fig(cr, x, y, s=1.0, face="happy", a=1.0, label=True, **pose):
    """the long-game mind: small gold sun/halo of space"""
    hx, hy = person(cr, x, y, s, face=face, a=a, **pose)
    glow(cr, hx, hy, 110 * s, GOLD, 0.25 * a)
    for k in range(8):
        an = k * math.pi / 4
        line(cr, hx + math.cos(an) * 62 * s, hy + math.sin(an) * 62 * s, hx + math.cos(an) * 76 * s, hy + math.sin(an) * 76 * s, GOLD, 4, 0.8 * a)
    if label: tag(cr, x, y + 70 * s, "RICH MINDSET", RICH, DARK, 30 * min(1.2, s), a)
    return hx, hy


def bill(cr, x, y, s=1.0, col=GREEN, a=1.0, rot=0.0):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    rrect(cr, -70, -36, 140, 72, 8); fillc(cr, col, a)
    rrect(cr, -60, -26, 120, 52, 6); strokec(cr, DARK, 3, 0.4 * a)
    circle(cr, 0, 0, 18); strokec(cr, DARK, 4, 0.5 * a)
    text(cr, "$", 0, 11, 30, DARK, 0.6 * a)
    cr.restore()


def big_phone(cr, x, y, w, h, a=1.0, glow_a=0.0):
    if glow_a: glow(cr, x, y, max(w, h) * 0.9, BLUE, 0.25 * glow_a)
    rrect(cr, x - w / 2, y - h / 2, w, h, 40); fillc(cr, (0.12, 0.13, 0.18), a)
    rrect(cr, x - w / 2, y - h / 2, w, h, 40); strokec(cr, WHITE, 5, 0.8 * a)
    rrect(cr, x - w / 2 + 16, y - h / 2 + 40, w - 32, h - 80, 14); fillc(cr, (0.16, 0.2, 0.34), a)


def calendar(cr, x, y, s, day, hl=(), a=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    rrect(cr, -160, -150, 320, 300, 18); fillc(cr, WHITE, a)
    rrect(cr, -160, -150, 320, 70, 18); fillc(cr, RED, a); cr.rectangle(-160, -100, 320, 20); fillc(cr, RED, a)
    text(cr, "THIS MONTH", 0, -100, 30, WHITE, a)
    for i in range(35):
        r, c = divmod(i, 7); n = i + 1
        if n > 31: continue
        xx = -135 + c * 45; yy = -40 + r * 42
        if n in hl:
            circle(cr, xx, yy - 8, 19); fillc(cr, GOLD, a)
        if n == day:
            circle(cr, xx, yy - 8, 20); strokec(cr, RED, 4, a)
        text(cr, str(n), xx, yy, 20, DARK, a * (1 if n >= day else 0.35))
    cr.restore()


def fridge(cr, x, y, open_f=0.0, a=1.0):
    rrect(cr, x - 150, y - 420, 300, 420, 20); fillc(cr, (0.85, 0.87, 0.9), a)
    rrect(cr, x - 135, y - 400, 270, 380, 14); fillc(cr, (0.95, 0.97, 1.0), a)
    glow(cr, x, y - 220, 200, (0.9, 0.95, 1.0), 0.25 * open_f * a)
    for k in range(3): line(cr, x - 130, y - 300 + k * 110, x + 130, y - 300 + k * 110, GREY, 4, a)
    # sparse contents
    circle(cr, x - 70, y - 325, 22); fillc(cr, RED, a)
    rrect(cr, x + 40, y - 250, 40, 60, 8); fillc(cr, WHITE, a); rrect(cr, x + 40, y - 250, 40, 60, 8); strokec(cr, GREY, 3, a)
    # door swung open
    w = 300 * (1 - open_f)
    cr.move_to(x + 150, y - 420); cr.line_to(x + 150 + 160 * open_f, y - 440); cr.line_to(x + 150 + 160 * open_f, y + 20); cr.line_to(x + 150, y); cr.close_path()
    fillc(cr, (0.78, 0.8, 0.84), a)


def car(cr, x, y, s=1.0, col=BLUE, a=1.0, smoke=0.0, t=0.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    rrect(cr, -180, -90, 360, 80, 24); fillc(cr, col, a)
    cr.move_to(-100, -90); cr.line_to(-60, -150); cr.line_to(70, -150); cr.line_to(110, -90); cr.close_path(); fillc(cr, col, a)
    cr.move_to(-80, -95); cr.line_to(-52, -140); cr.line_to(5, -140); cr.line_to(5, -95); cr.close_path(); fillc(cr, (0.75, 0.85, 1.0), a)
    cr.move_to(15, -95); cr.line_to(15, -140); cr.line_to(64, -140); cr.line_to(92, -95); cr.close_path(); fillc(cr, (0.75, 0.85, 1.0), a)
    for wx in (-110, 110):
        circle(cr, wx, -10, 36); fillc(cr, DARK, a); circle(cr, wx, -10, 16); fillc(cr, GREY, a)
    for k in range(5):
        if smoke <= 0: break
        p = (t * 0.6 + k / 5) % 1
        circle(cr, 150 + 20 * math.sin(k + t), -110 - p * 180, 18 + 30 * p); fillc(cr, GREY, 0.45 * (1 - p) * smoke * a)
    cr.restore()


def envelope(cr, x, y, s=1.0, col=WHITE, a=1.0, lab=None):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    rrect(cr, -110, -70, 220, 140, 10); fillc(cr, col, a)
    cr.move_to(-110, -70); cr.line_to(0, 10); cr.line_to(110, -70); strokec(cr, GREY, 4, a)
    if lab: text(cr, lab, 0, 55, 34, DARK, a)
    cr.restore()


def gift(cr, x, y, s=1.0, col=RED, a=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    rrect(cr, -50, -50, 100, 90, 8); fillc(cr, col, a)
    cr.rectangle(-8, -50, 16, 90); fillc(cr, GOLD, a)
    rrect(cr, -58, -66, 116, 24, 6); fillc(cr, col, a); cr.rectangle(-8, -66, 16, 24); fillc(cr, GOLD, a)
    circle(cr, -14, -74, 12); strokec(cr, GOLD, 6, a); circle(cr, 14, -74, 12); strokec(cr, GOLD, 6, a)
    cr.restore()


def marshmallow(cr, x, y, s=1.0, a=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    rrect(cr, -30, -60, 60, 60, 22); fillc(cr, (1, 0.97, 0.95), a); rrect(cr, -30, -60, 60, 60, 22); strokec(cr, OUTLINE, 3, 0.5 * a)
    cr.restore()


def mini_chart_axes(cr, x0, y0, w, h, a=1.0):
    line(cr, x0, y0, x0 + w, y0, WHITE, 4, 0.6 * a)
    line(cr, x0, y0, x0, y0 - h, WHITE, 4, 0.6 * a)


# ------------------------------------------------------------ round card
def s_round_card(cr, t, d, A, C):
    sx = mix(-400, 2400, lin(t, 0, 0.7))
    g = cairo.LinearGradient(sx - 400, 0, sx, 0); g.add_color_stop_rgba(0, *GOLD, 0); g.add_color_stop_rgba(1, *GOLD, 0.4)
    cr.set_source(g); cr.rectangle(sx - 400, 600, 400, 8); cr.fill()
    with pop(cr, CX, 360, popin(t, 0.05, 0.5)):
        text(cr, f"ROUND {A['n']}", CX, 400, 150, WHITE)
    with pop(cr, CX, 520, popin(t, 0.35, 0.5)):
        tag(cr, CX, 530, A["title"], GOLD, DARK, fit(cr, A["title"], 54, 800))
    poor_fig(cr, mix(-200, 330, prog(t, 0.2, 0.6)), 800, 1.05, face="strain")
    rich_fig(cr, mix(2120, 1590, prog(t, 0.2, 0.6)), 800, 1.05, face="happy")
    # round pips
    for i in range(8):
        x = CX - 7 * 30 + i * 60
        circle(cr, x, 700, 12); fillc(cr, GOLD if i < A["n"] else WHITE, 1 if i < A["n"] else 0.2)


# ------------------------------------------------------------ rounds board
def s_rounds_board(cr, t, d, A, C):
    m = A["mode"]
    def card(i, x, y, f, col=GOLD, dim=False, q=False):
        with pop(cr, x, y, f):
            rrect(cr, x - 185, y - 80, 370, 160, 22); fillc(cr, PANEL, 0.6 if dim else 1)
            rrect(cr, x - 185, y - 80, 370, 160, 22); strokec(cr, col, 4, 0.3 if dim else 0.8)
            text(cr, f"ROUND {i + 1}", x, y - 18, 28, col, 0.4 if dim else 1)
            s = "?" if q else ROUNDS[i]
            text(cr, s, x, y + 38, fit(cr, s, 34, 330), WHITE, 0.4 if dim else 1)
    pos = [(360 + (i % 4) * 400, 380 + (i // 4) * 220) for i in range(8)]
    if m == "reveal":
        text(cr, "POOR MINDSET  VS  RICH MINDSET", CX, 200, 56, WHITE, prog(t, 0.05))
        tt = seq(t, d, 8, 0.15, 0.8)
        for i in range(8):
            card(i, *pos[i], popin(t, tt[i]))
        tag(cr, CX, 850, "BACKED BY REAL RESEARCH", TEAL, DARK, 36, prog(t, 0.75 * d))
    elif m == "question":
        text(cr, "EIGHT ROUNDS", CX, 200, 56, WHITE)
        for i in range(7):
            card(i, *pos[i], 1, dim=True)
        x, y = pos[7]
        pulse = 1 + 0.06 * math.sin(t * 5)
        glow(cr, x, y, 260, GOLD, 0.45 * prog(t, 0.2))
        card(7, x, y, popin(t, 0.2) * pulse, q=True)
        with pop(cr, x - 80, 860, popin(t, 0.45 * d)):
            tag(cr, x - 80, 860, "NOTHING TO DO WITH MONEY", RED, WHITE, 32)
    elif m == "highlight":
        text(cr, "THE NEXT ROUNDS GET STRANGER", CX, 200, 54, WHITE, prog(t, 0.05))
        for i in range(8):
            done = i < 3
            f = popin(t, 0.1 + 0.08 * i)
            card(i, *pos[i], f, col=GREY if done else TEAL, dim=done)
            if done: check(cr, pos[i][0] + 160, pos[i][1] - 60, 40, prog(t, 0.2 + 0.1 * i), GREEN)
        with pop(cr, CX, 850, popin(t, 0.45 * d)):
            tag(cr, CX, 850, "\"RICH PEOPLE ARE JUST SMARTER\"?", PANEL, WHITE, 36)
            cross(cr, CX + 430, 850, 26, prog(t, 0.6 * d))
    else:  # outro
        text(cr, "WHICH MIND IS RUNNING YOU?", CX, 200, 56, WHITE, prog(t, 0.05))
        for i in range(8):
            hl = i in (0, 2, 5)
            card(i, *pos[i], 1, col=GOLD if hl else GREY, dim=not hl)
        for j, i in enumerate((0, 2, 5)):
            f = popin(t, d * (0.2 + 0.2 * j))
            x, y = pos[i]
            if f > 0:
                with pop(cr, x + 170, y - 70, f):
                    circle(cr, x + 170, y - 70, 32); fillc(cr, GOLD); text(cr, "?", x + 170, y - 55, 44, DARK)


# ------------------------------------------------------------ hook
def s_bank_app(cr, t, d, A, C):
    calendar(cr, 420, 470, 1.15, 28, hl=(1,), a=prog(t, 0.05))
    tag(cr, 420, 820, "PAYDAY IN 4 DAYS", GOLD, DARK, 34, prog(t, 0.25 * d))
    big_phone(cr, 1300, 500, 380, 700, 1, 1)
    text(cr, "BALANCE", 1300, 330, 34, GREY)
    bal = 11
    with pop(cr, 1300, 470, popin(t, 0.45 * d)):
        text(cr, f"${bal}.00", 1300, 500, 96, RED)
    for k in range(3):
        rrect(cr, 1150, 580 + k * 70, 300, 44, 10); fillc(cr, WHITE, 0.08)
        text(cr, ["Rent", "Data", "Bus"][k], 1170, 612 + k * 70, 26, GREY, 1, "l")
        text(cr, "-", 1430, 612 + k * 70, 26, RED, 1, "r")
    person(cr, 1700, 880, 0.9, face="shock" if t > 0.5 * d else "neutral", look=-1)


def s_fridge_math(cr, t, d, A, C):
    fridge(cr, 450, 880, prog(t, 0.05, 0.6))
    hx, hy = person(cr, 760, 880, 1.2, face="strain", ra=-60, re=-100, look=-1)
    items = [("BUS FARE", "$"), ("PHONE DATA", "$"), ("ONE MORE MEAL", "$"), ("CAN IT WAIT?", "?")]
    tt = seq(t, d, 4, 0.15, 0.75)
    for i, (s, v) in enumerate(items):
        f = popin(t, tt[i])
        if f > 0:
            y = 260 + i * 140
            with pop(cr, 1380, y, f):
                panel(cr, 1380, y, 620, 110, PANEL, RED if i == 3 else WHITE)
                text(cr, s, 1120, y + 14, 40, WHITE, 1, "l")
                text(cr, v, 1640, y + 16, 50, GOLD if i < 3 else RED)
    # math scribbles floating
    for k, s in enumerate(["+", "-", "=", "÷"]):
        yy = hy - 120 - ((t * 40 + k * 30) % 120)
        text(cr, s, hx - 60 + k * 40, yy, 40, GOLD, 0.6)


def s_blank_plan(cr, t, d, A, C):
    person(cr, 480, 880, 1.2, face="happy", ra=-70, re=-110)
    with pop(cr, 560, 330, popin(t, 0.05 * d)):
        mini_bubble(cr, 560, 330, "WHAT'S YOUR 5-YEAR PLAN?", PANEL, WHITE, 38, tail=(500, 560))
    hx, hy = person(cr, 1320, 880, 1.2, face="shock" if t > 0.45 * d else "neutral", look=-1)
    f = prog(t, 0.45 * d, 0.6)
    if f > 0:
        thought(cr, 1450, 330, 440, 260, hx + 30, hy - 60, f)
        # static noise = blank
        rnd = random.Random(int(t * 12))
        for k in range(60):
            x = 1260 + rnd.random() * 380; y = 230 + rnd.random() * 200
            cr.rectangle(x, y, 8, 4); fillc(cr, WHITE, 0.25 * f)
        text(cr, "...", 1450, 350, 80, WHITE, f)


# ------------------------------------------------------------ R1 tunnel
def s_tunnel(cr, t, d, A, C):
    f = eio(lin(t, 0.15 * d, 0.8 * d))
    # darkness closing in from edges
    r = mix(1100, 380, f)
    g = cairo.RadialGradient(CX, 500, r * 0.6, CX, 500, r)
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(1, 0, 0, 0, 0.92)
    cr.set_source(g); cr.paint()
    items = [("RENT", CX - 170, 330), ("FEES", CX + 170, 330), ("TONIGHT'S DINNER", CX, 450)]
    for i, (s, x, y) in enumerate(items):
        with pop(cr, x, y, popin(t, 0.1 * d + i * 0.3)):
            tag(cr, x, y, s, RED, WHITE, 36)
    fades = [("NEXT YEAR", 260, 260), ("SAVINGS", 1660, 300), ("HEALTH", 250, 700), ("GOALS", 1680, 720)]
    for s, x, y in fades:
        text(cr, s, x, y, 40, GREY, 1 - f)
    poor_fig(cr, CX, 860, 1.05, face="strain", label=False)


def s_shots_game(cr, t, d, A, C):
    ph = A["phase"]
    tag(cr, CX, 160, "SCARCITY GAME STUDY, 2012", PANEL, WHITE, 34, prog(t, 0.02))
    for i, (x, n, col, lab) in enumerate([(520, 15, GOLD, "15 SHOTS"), (1400, 3, RED, "3 SHOTS")]):
        f = popin(t, 0.05 * d + i * 0.3)
        if f <= 0: continue
        with pop(cr, x, 500, f):
            panel(cr, x, 500, 680, 520, PANEL, col)
            text(cr, lab, x, 310, 50, col)
            for k in range(n):
                cx_ = x - 260 + (k % 8) * 74 if n > 3 else x - 110 + k * 110
                cy_ = 400 + (k // 8) * 70 if n > 3 else 410
                circle(cr, cx_, cy_, 24 if n > 3 else 36); fillc(cr, col)
            # target tower
            for k in range(3):
                rrect(cr, x + 150, 640 - k * 60, 90, 54, 6); fillc(cr, WOOD)
            # sling + figure
            person(cr, x - 180, 740, 0.7, face="neutral" if n > 3 else ("strain" if ph == 2 else "neutral"),
                   ra=-100, re=-100)
            if ph == 2 and n == 3:
                cr.set_dash([10, 10]); line(cr, x - 130, 620, x + 140, 600, RED, 3, 0.8); cr.set_dash([])
                glow(cr, x + 190, 580, 80, RED, 0.4)
    if ph == 2:
        with pop(cr, 1400, 860, popin(t, 0.35 * d)):
            tag(cr, 1400, 860, "AIMED LONGER. FOCUSED HARDER.", RED, WHITE, 32)
        with pop(cr, 520, 860, popin(t, 0.6 * d)):
            tag(cr, 520, 860, "SCARCITY = SHARPER?", GOLD, DARK, 32)


def s_alert_drop(cr, t, d, A, C):
    tag(cr, CX, 170, "TRIVIA VERSION", PANEL, WHITE, 36, prog(t, 0.02))
    for i, (x, secs, col) in enumerate([(560, "50 SEC", GOLD), (1360, "15 SEC", RED)]):
        with pop(cr, x, 380, popin(t, 0.05 * d + 0.25 * i)):
            circle(cr, x, 380, 110); strokec(cr, col, 10)
            a = -math.pi / 2 + 2 * math.pi * ((t * (0.15 if i == 0 else 0.5)) % 1)
            line(cr, x, 380, x + math.cos(a) * 80, 380 + math.sin(a) * 80, col, 8)
            text(cr, secs, x, 550, 44, col)
    k = 0.4 * d
    if t > k:
        text(cr, "ALERTNESS, LATER", CX, 650, 40, GREY, prog(t, k))
        battery(cr, 560, 780, 300, 110, mix(1, 0.85, prog(t, k, 1.0)), prog(t, k))
        battery(cr, 1360, 780, 300, 110, mix(1, 0.3, prog(t, k, 1.5)), prog(t, k))


def s_compare(cr, t, d, A, C):
    line(cr, CX, 160, CX, 900, WHITE, 3, 0.2)
    poor_fig(cr, 420, 780, 1.15, face="strain")
    rich_fig(cr, 1500, 780, 1.15, face="happy")
    for i, (x, s, col, tc) in enumerate([(480, A["poor"], POOR, WHITE), (1440, A["rich"], RICH, DARK)]):
        f = popin(t, d * (0.1 + 0.4 * i))
        if f > 0:
            with pop(cr, x, 290, f):
                size = fit(cr, s, 46, 700)
                tag(cr, x, 290, s, col, tc, size)
    with pop(cr, CX, 480, popin(t, 0.02)):
        circle(cr, CX, 480, 60); fillc(cr, GOLD); text(cr, "VS", CX, 500, 50, DARK)


# ------------------------------------------------------------ R2 bandwidth
def s_mall_survey(cr, t, d, A, C):
    # storefronts
    for i in range(4):
        x = 330 + i * 420
        rrect(cr, x - 180, 180, 360, 330, 14); fillc(cr, PANEL); rrect(cr, x - 180, 180, 360, 330, 14); strokec(cr, WHITE, 3, 0.25)
        rrect(cr, x - 150, 200, 300, 60, 10); fillc(cr, [TEAL, GOLD, PURPLE, BLUE][i], 0.6)
    tag(cr, 560, 590, "NEW JERSEY MALL", GOLD, DARK, 38, prog(t, 0.05))
    # researcher with clipboard + shoppers
    person(cr, 520, 900, 1.0, face="happy", ra=-70, re=-100)
    rrect(cr, 580, 700, 70, 90, 8); fillc(cr, WHITE)
    n = int(lin(t, 0.2 * d, 0.7 * d) * 6)
    for k in range(6):
        if k < n:
            person(cr, 860 + k * 160, 900, 0.75, face="neutral", **walk_pose(t + k, 4, 10))
    with pop(cr, 1360, 590, popin(t, 0.6 * d)):
        tag(cr, 1360, 590, "ABOUT 400 SHOPPERS", TEAL, DARK, 36)


def s_repair_bills(cr, t, d, A, C):
    for i, (x, amt, lab, col) in enumerate([(540, "$150", "EASY", GREEN), (1380, "$1,500", "HARD", RED)]):
        f = popin(t, 0.05 * d + i * 0.45 * d)
        if f <= 0: continue
        with pop(cr, x, 500, f):
            car(cr, x, 560, 1.0, BLUE if i == 0 else GREY, 1, smoke=0.3 if i == 0 else 1.0, t=t)
            tag(cr, x, 300, lab, col, DARK if i == 0 else WHITE, 40)
            rrect(cr, x - 170, 640, 340, 130, 16); fillc(cr, WHITE)
            text(cr, "REPAIR BILL", x, 690, 28, GREY)
            text(cr, amt, x, 750, 56, DARK)


def s_test_bars(cr, t, d, A, C):
    tag(cr, CX, 165, "THINKING TEST SCORES", PANEL, WHITE, 36, prog(t, 0.02))
    groups = [("EASY BILL", 580, [(0.8, GOLD, "RICHER"), (0.8, RED, "POORER")]),
              ("HARD BILL", 1340, [(0.8, GOLD, "RICHER"), (0.52, RED, "POORER")])]
    base = 820
    for gi, (lab, gx, bars) in enumerate(groups):
        k = d * (0.1 + 0.4 * gi)
        a = prog(t, k)
        text(cr, lab, gx, base + 60, 40, WHITE, a)
        for bi, (v, col, who) in enumerate(bars):
            x = gx - 130 + bi * 160
            h = 480 * v * eo(lin(t, k, k + 1.0))
            rrect(cr, x, base - h, 110, h, 10); fillc(cr, col, a)
            text(cr, who, x + 55, base - h - 20, 26, col, a)
    line(cr, 300, base, 1620, base, WHITE, 3, 0.4)
    if t > 0.8 * d:
        with pop(cr, 1500, 400, popin(t, 0.8 * d)):
            tag(cr, 1500, 400, "BIG DROP", RED, WHITE, 34)


def s_iq_sleep(cr, t, d, A, C):
    with pop(cr, 560, 450, popin(t, 0.05 * d)):
        brain(cr, 560, 420, 1.6)
        n = int(lin(t, 0.15 * d, 0.5 * d) * 13)
        text(cr, f"-{n} IQ POINTS", 560, 700, 64, RED)
    text(cr, "OR", CX, 470, 60, GREY, prog(t, 0.45 * d))
    f = popin(t, 0.55 * d)
    if f > 0:
        with pop(cr, 1380, 450, f):
            # bed + moon: lost sleep
            rrect(cr, 1200, 480, 360, 80, 14); fillc(cr, WOOD); rrect(cr, 1210, 440, 120, 50, 20); fillc(cr, WHITE)
            circle(cr, 1460, 300, 50); fillc(cr, (0.92, 0.92, 0.82)); circle(cr, 1482, 288, 45); fillc(cr, (0.08, 0.1, 0.17))
            text(cr, "A NIGHT'S SLEEP", 1380, 700, 56, RED)
            cross(cr, 1380, 500, 110, prog(t, 0.7 * d))
    tag(cr, CX, 850, "JUST FROM THINKING ABOUT A BILL", GOLD, DARK, 34, prog(t, 0.8 * d))


def s_farmers(cr, t, d, A, C):
    tag(cr, CX, 165, "464 SUGARCANE FARMERS, INDIA", PANEL, WHITE, 36, prog(t, 0.02))
    k = 0.5 * d
    after = t > k
    # cane field
    for i in range(16):
        x = 140 + i * 110
        h = (260 if not after else 60) + 20 * math.sin(i)
        sway = 6 * math.sin(t * 2 + i)
        line(cr, x, 760, x + sway, 760 - h, CANE, 10)
        if not after: line(cr, x + sway, 760 - h, x + sway + 30, 760 - h - 30, CANE, 6)
    for i, (x, lab, col) in enumerate([(560, "BEFORE HARVEST", RED), (1360, "AFTER HARVEST", GREEN)]):
        f = popin(t, 0.15 * d if i == 0 else k)
        if f > 0:
            with pop(cr, x, 330, f):
                tag(cr, x, 300, lab, col, DARK if i else WHITE, 36)
                text(cr, "TEST SCORE", x, 400, 30, GREY)
                bar(cr, x - 200, 430, 400, 36, 0.45 if i == 0 else 0.75 * eo(lin(t, k, k + 1)), col)
    person(cr, 960, 900, 1.0, face="happy" if after else "strain")
    if after:
        for j in range(4):
            bill(cr, 1080 + j * 40, 760 - j * 30, 0.6, GREEN, prog(t, k + 0.2 * j), rot=0.2 * j)


def s_quote_card(cr, t, d, A, C):
    glow(cr, CX, 450, 500, GOLD, 0.12)
    text(cr, "\u201C", 300, 360, 260, GOLD, prog(t, 0.02))
    tt = seq(t, d, len(A["q"]), 0.05, 0.35)
    for i, l in enumerate(A["q"]):
        f = popin(t, tt[i])
        if f > 0:
            with pop(cr, CX, 400 + i * 130, f):
                text(cr, l, CX, 420 + i * 130, fit(cr, l, 70, 1500), WHITE if i == 0 else GOLD)
    text(cr, "\u2014 " + A["who"], CX, 760, 40, GREY, prog(t, 0.5 * d))


def s_worry_follow(cr, t, d, A, C):
    scenes_ = [("WORK", 380), ("DINNER", CX), ("SLEEP", 1540)]
    for i, (lab, x) in enumerate(scenes_):
        f = popin(t, d * (0.08 + 0.25 * i))
        if f <= 0: continue
        with pop(cr, x, 560, f):
            panel(cr, x, 560, 460, 600, PANEL, WHITE)
            tag(cr, x, 310, lab, TEAL, DARK, 34)
            if i == 0: laptop(cr, x, 790, 1.0)
            if i == 1: table(cr, x, 770, 300)
            if i == 2:
                rrect(cr, x - 150, 760, 300, 50, 10); fillc(cr, WOOD)
            person(cr, x - (60 if i < 2 else 0), 840, 0.8, face="strain", sit=(i < 2))
            # the worry cloud following
            cloud(cr, x + 20, 470 + 10 * math.sin(t * 3 + i), 0.55, (0.45, 0.48, 0.58))
            text(cr, "$", x + 20, 485 + 10 * math.sin(t * 3 + i), 46, RED)


# ------------------------------------------------------------ R3 borrow
def s_borrow_trade(cr, t, d, A, C):
    tag(cr, CX, 165, "BORROW FROM YOUR FUTURE", PANEL, WHITE, 36, prog(t, 0.02))
    panel(cr, 520, 480, 560, 420, PANEL, GOLD)
    panel(cr, 1400, 480, 560, 420, PANEL, RED)
    text(cr, "NOW", 520, 330, 48, GOLD); text(cr, "LATER", 1400, 330, 48, RED)
    k = 0.3 * d
    f = eio(lin(t, k, k + 1.2))
    for j in range(3):
        circle(cr, 420 + j * 100, 480, 32); fillc(cr, GOLD)
    # one shot flies from later to now
    x = mix(1400, 720, f); y = 480 - math.sin(math.pi * f) * 160
    circle(cr, x, y, 32); fillc(cr, GOLD if f > 0.98 else TEAL)
    text(cr, "+1", 620, 600, 50, GREEN, prog(t, k + 1.2))
    for j in range(4):
        gone = j < 2 and t > k + 1.5
        circle(cr, 1250 + j * 100, 480, 32); fillc(cr, RED, 0.2 if gone else 1)
        if gone: cross(cr, 1250 + j * 100, 480, 26, prog(t, k + 1.5))
    text(cr, "-2", 1400, 600, 50, RED, prog(t, k + 1.5))
    poor_fig(cr, CX, 880, 0.9, face="neutral", label=False)


def s_borrow_scores(cr, t, d, A, C):
    tag(cr, CX, 165, "EFFECT OF BORROWING ON SCORE", PANEL, WHITE, 36, prog(t, 0.02))
    base = 760
    rows = [("PLENTY", GOLD, 0.78, 0.76, 0.05), ("LITTLE", RED, 0.6, 0.42, 0.4)]
    for i, (lab, col, v0, v1, k) in enumerate(rows):
        gx = 560 + i * 800
        a = prog(t, k * d)
        text(cr, lab, gx, base + 70, 44, col, a)
        for j, (v, s) in enumerate([(v0, "NO BORROWING"), (v1, "CAN BORROW")]):
            x = gx - 180 + j * 200
            h = 420 * (v0 if j == 0 else mix(v0, v1, eo(lin(t, (k + 0.15) * d, (k + 0.35) * d)))) * a
            rrect(cr, x, base - h, 150, h, 10); fillc(cr, col if j == 0 else mixc(col, GREY, 0.4), a)
            text(cr, s, x + 75, base - h - 20, 20, WHITE, a)
    line(cr, 300, base, 1620, base, WHITE, 3, 0.4)
    with pop(cr, 1360, 260, popin(t, 0.75 * d)):
        tag(cr, 1360, 260, "WORST WHEN PAYING BACK DOUBLE", RED, WHITE, 30)


def s_pay_later(cr, t, d, A, C):
    big_phone(cr, 560, 500, 380, 700, 1, 1)
    with pop(cr, 560, 420, popin(t, 0.1 * d)):
        text(cr, "CASH NOW", 560, 380, 50, GREEN)
        rrect(cr, 430, 430, 260, 80, 40); fillc(cr, GREEN); text(cr, "GET IT", 560, 484, 38, DARK)
    text(cr, "PAY LATER*", 560, 620, 40, GREY, prog(t, 0.3 * d))
    # month arrow: next month already eaten
    k = 0.45 * d
    calendar(cr, 1350, 470, 0.95, 1, a=prog(t, k))
    if t > k:
        f = prog(t, k + 0.4, 1.0)
        cr.rectangle(1350 - 152, 470 - 95, 304 * f, 230); fillc(cr, RED, 0.45)
        with pop(cr, 1350, 800, popin(t, k + 0.6)):
            tag(cr, 1350, 800, "NEXT MONTH: ALREADY SPENT", RED, WHITE, 32)
    person(cr, 880, 900, 0.9, face="strain", look=-1)


def s_contested(cr, t, d, A, C):
    # lab game screen vs real life street
    with pop(cr, 560, 470, popin(t, 0.05 * d)):
        panel(cr, 560, 470, 560, 420, PANEL, TEAL)
        text(cr, "LAB GAME", 560, 330, 44, TEAL)
        for k in range(3): circle(cr, 450 + k * 110, 470, 34); fillc(cr, GOLD)
        person(cr, 560, 660, 0.55, face="neutral", head_only=False)
    text(cr, "\u2260", CX, 500, 140, RED, prog(t, 0.3 * d))
    with pop(cr, 1360, 470, popin(t, 0.35 * d)):
        panel(cr, 1360, 470, 560, 420, PANEL, RED)
        text(cr, "REAL POVERTY", 1360, 330, 44, RED)
        house(cr, 1360, 620, 1.1, GREY)
    with pop(cr, CX, 830, popin(t, 0.65 * d)):
        tag(cr, CX, 830, "BUT THE PATTERN IS HARD TO IGNORE", GOLD, DARK, 36)


# ------------------------------------------------------------ R4 wait
def s_marsh_plate(cr, t, d, A, C):
    table(cr, CX + 60, 720, 600)
    cr.save(); cr.translate(CX, 705); cr.scale(1, 0.25); circle(cr, 0, 0, 160); cr.restore(); fillc(cr, WHITE, 0.9)
    marshmallow(cr, CX - 40, 715, 1.0)
    if t > 0.4 * d:
        marshmallow(cr, CX + 50, 715, prog(t, 0.4 * d))
        with pop(cr, CX + 50, 560, popin(t, 0.4 * d)):
            tag(cr, CX + 50, 560, "WAIT = 2 TREATS", GOLD, DARK, 34)
    person(cr, 600, 880, 0.85, face="strain", sit=True)
    tag(cr, 1450, 330, "THE MARSHMALLOW TEST", PANEL, WHITE, 40, prog(t, 0.05))
    with pop(cr, 1450, 450, popin(t, 0.7 * d)):
        text(cr, "\"MORE SUCCESSFUL LATER\"?", 1450, 460, 40, GREY)


def s_kids_grid(cr, t, d, A, C):
    tag(cr, CX, 165, "2018: A NEW TEST", PANEL, WHITE, 38, prog(t, 0.02))
    n = int(lin(t, 0.1 * d, 0.7 * d) * 90)
    for i in range(90):
        r, c = divmod(i, 15)
        x = 330 + c * 90; y = 280 + r * 85
        if i < n:
            person(cr, x, y + 40, 0.35, face="happy" if i % 3 else "neutral", head_only=True)
    with pop(cr, CX, 870, popin(t, 0.7 * d)):
        tag(cr, CX, 870, "900+ CHILDREN", GOLD, DARK, 44)


def s_link_vanish(cr, t, d, A, C):
    # two nodes: WAITED LONGER -> SCHOOL SKILLS; then family background explains it
    k = 0.5 * d
    with pop(cr, 460, 330, popin(t, 0.05 * d)):
        tag(cr, 460, 330, "WAITED LONGER", TEAL, DARK, 40)
    with pop(cr, 1460, 330, popin(t, 0.15 * d)):
        tag(cr, 1460, 330, "TEEN SCHOOL SKILLS", TEAL, DARK, 40)
    a = 1 - prog(t, k + 0.6, 0.8)
    line(cr, 700, 330, 1200, 330, GOLD, 8, 0.9 * a)
    text(cr, "SMALL LINK", CX, 300, 30, GOLD, a * prog(t, 0.2 * d))
    if t > k:
        with pop(cr, CX, 640, popin(t, k)):
            panel(cr, CX, 640, 760, 240, PANEL, GOLD)
            house(cr, CX - 270, 720, 0.8, WHITE, 1, 0.8)
            text(cr, "FAMILY BACKGROUND", CX + 90, 620, 36, GOLD)
            text(cr, "+ EARLY HOME LIFE", CX + 90, 690, 36, GOLD)
        arrow(cr, CX - 150, 530, 560, 380, GOLD, 5, prog(t, k + 0.3))
        arrow(cr, CX + 150, 530, 1360, 380, GOLD, 5, prog(t, k + 0.3))
        with pop(cr, CX, 870, popin(t, k + 0.9)):
            tag(cr, CX, 870, "LINK DISAPPEARED", RED, WHITE, 38)


def s_child_home(cr, t, d, A, C):
    for i, (x, lab, col, lit, face) in enumerate([(540, "ALWAYS MORE", GOLD, 1.0, "happy"), (1380, "NEVER SURE", RED, 0.2, "strain")]):
        f = popin(t, 0.05 * d + 0.35 * d * i)
        if f <= 0: continue
        with pop(cr, x, 560, f):
            house(cr, x, 700, 2.0, WHITE, 1, lit)
            person(cr, x + 200, 880, 0.7, face=face)
            tag(cr, x, 280, lab, col, DARK if i == 0 else WHITE, 38)
            for j in range(3 if i == 0 else 1):
                marshmallow(cr, x - 30 + j * 50, 850, 0.8)
    with pop(cr, CX, 180, popin(t, 0.75 * d)):
        tag(cr, CX, 180, "NOT A MAGIC TRAIT", PANEL, WHITE, 38)


# ------------------------------------------------------------ R5 belief
def s_chile_students(cr, t, d, A, C):
    tag(cr, CX, 165, "CHILE, 10TH GRADERS", PANEL, WHITE, 38, prog(t, 0.02))
    # long thin country shape
    cr.move_to(430, 220); cr.curve_to(470, 380, 400, 560, 450, 880); cr.line_to(420, 880); cr.curve_to(370, 560, 440, 380, 400, 220)
    cr.close_path(); fillc(cr, TEAL, 0.7 * prog(t, 0.05))
    n = int(lin(t, 0.15 * d, 0.7 * d) * 120)
    rnd = random.Random(3)
    for i in range(120):
        x = 640 + (i % 15) * 70; y = 300 + (i // 15) * 62
        if i < n:
            circle(cr, x, y, 18); fillc(cr, WHITE, 0.85)
    with pop(cr, 1130, 880, popin(t, 0.65 * d)):
        tag(cr, 1130, 880, "168,000+ STUDENTS", GOLD, DARK, 42)


def s_fixed_twice(cr, t, d, A, C):
    tag(cr, CX, 165, "\"YOU'RE BORN SMART, OR YOU'RE NOT\"", PANEL, WHITE, 36, prog(t, 0.02))
    base = 760
    for i, (lab, v, col) in enumerate([("HIGHEST INCOME", 0.3, GOLD), ("LOWEST INCOME", 0.6, RED)]):
        x = 620 + i * 560
        h = 460 * v * eo(lin(t, 0.15 * d + i * 0.3, 0.55 * d + i * 0.3))
        rrect(cr, x - 100, base - h, 200, h, 12); fillc(cr, col)
        text(cr, lab, x, base + 60, 36, col)
    line(cr, 400, base, 1520, base, WHITE, 3, 0.4)
    text(cr, "FIXED MINDSET", 300, 400, 30, GREY, 1, "l")
    with pop(cr, 1180, 330, popin(t, 0.65 * d)):
        tag(cr, 1180, 330, "2x AS LIKELY", RED, WHITE, 44)


def s_growth_match(cr, t, d, A, C):
    tag(cr, CX, 165, "SAME TEST SCORES", PANEL, WHITE, 38, prog(t, 0.02))
    for i, (x, lab, sub, col, face) in enumerate([(540, "POOREST 10%", "GROWTH MINDSET", TEAL, "happy"),
                                                   (1380, "FAMILY EARNS ~13x MORE", "FIXED MINDSET", GREY, "neutral")]):
        f = popin(t, 0.08 * d + 0.3 * d * i)
        if f <= 0: continue
        with pop(cr, x, 560, f):
            person(cr, x, 800, 1.1, face=face)
            tag(cr, x, 330, lab, col, DARK, fit(cr, lab, 36, 560))
            text(cr, sub, x, 430, 32, col)
    k = 0.65 * d
    if t > k:
        line(cr, 700, 600, 1220, 600, GOLD, 6, prog(t, k))
        with pop(cr, CX, 600, popin(t, k)):
            circle(cr, CX, 600, 50); fillc(cr, GOLD); text(cr, "=", CX, 622, 64, DARK)


def s_debate_scale(cr, t, d, A, C):
    tilt = 0.12 * math.sin(t * 1.5)
    cr.save(); cr.translate(CX, 420); cr.rotate(tilt)
    line(cr, -420, 0, 420, 0, WHITE, 10)
    for sx, lab, col in ((-1, "IT MATTERS", TEAL), (1, "SMALL EFFECT", RED)):
        line(cr, sx * 400, 0, sx * 400, 140, WHITE, 3, 0.6)
        rrect(cr, sx * 400 - 160, 140, 320, 90, 16); fillc(cr, col)
        text(cr, lab, sx * 400, 200, 34, DARK)
    cr.restore()
    line(cr, CX, 420, CX, 860, WHITE, 10); cr.move_to(CX - 120, 880); cr.line_to(CX + 120, 880); cr.line_to(CX, 840); cr.close_path(); fillc(cr, WHITE)
    tag(cr, CX, 190, "LARGE REVIEWS: STILL DEBATED", PANEL, WHITE, 38, prog(t, 0.1))
    person(cr, 300, 880, 0.9, face="neutral", ra=-130, re=-160)
    person(cr, 1620, 880, 0.9, face="neutral", la=130, le=160)


# ------------------------------------------------------------ R6 finish line
def s_finish_line(cr, t, d, A, C):
    ground(cr, 860)
    # finish banner
    fx = 1500
    line(cr, fx - 160, 860, fx - 160, 380, WHITE, 8); line(cr, fx + 160, 860, fx + 160, 380, WHITE, 8)
    rrect(cr, fx - 180, 360, 360, 90, 12); fillc(cr, GOLD)
    text(cr, "$ ???", fx, 420, 50, DARK)
    for k in range(8):
        cr.rectangle(fx - 160 + k * 40, 700, 40, 20); fillc(cr, WHITE if k % 2 else DARK)
    x = mix(300, 1100, eio(lin(t, 0.1 * d, 0.9 * d)))
    rich = False
    person(cr, x, 860, 1.0, face="happy", **walk_pose(t, 7, 22))
    with pop(cr, 560, 300, popin(t, 0.3 * d)):
        mini_bubble(cr, 560, 300, "I'LL BE HAPPY AT...", PANEL, WHITE, 40)


def s_income_chart(cr, t, d, A, C):
    ph = A["phase"]
    x0, y0, w, h = 360, 820, 1200, 560
    mini_chart_axes(cr, x0, y0, w, h)
    text(cr, "INCOME", x0 + w, y0 + 50, 30, GREY, 1, "r")
    text(cr, "HAPPINESS", x0 - 20, y0 - h - 20, 30, GREY, 1, "l")
    def X(v): return x0 + w * v / 200000
    for v in (75000, 100000):
        line(cr, X(v), y0, X(v), y0 + 14, WHITE, 3, 0.6)
        text(cr, f"${v // 1000}K", X(v), y0 + 50, 28, WHITE, 0.8)
    def curve(fn, col, upto, lw=8, a=1.0):
        cr.new_path()
        for k in range(101):
            v = 200000 * k / 100
            if k / 100 > upto: break
            y = y0 - h * fn(v)
            (cr.move_to if k == 0 else cr.line_to)(X(v), y)
        strokec(cr, col, lw, a)
    plateau = lambda v: 0.15 + 0.55 * min(1, math.log(1 + v / 15000) / math.log(1 + 75000 / 15000))
    climb = lambda v: 0.15 + 0.7 * math.log(1 + v / 15000) / math.log(1 + 200000 / 15000)
    unhappy = lambda v: 0.08 + 0.35 * min(1, math.log(1 + v / 15000) / math.log(1 + 100000 / 15000))
    if ph == 1:
        curve(plateau, GREY, lin(t, 0.1 * d, 0.8 * d))
        with pop(cr, X(75000) + 160, 380, popin(t, 0.6 * d)):
            tag(cr, X(75000) + 160, 380, "2010: LEVELS OFF AT $75K", GREY, DARK, 32)
    elif ph == 2:
        curve(plateau, GREY, 1, 5, 0.35)
        curve(climb, TEAL, lin(t, 0.1 * d, 0.8 * d))
        with pop(cr, X(150000), 300, popin(t, 0.5 * d)):
            tag(cr, X(150000), 300, "2021: KEEPS CLIMBING", TEAL, DARK, 32)
    else:
        curve(climb, TEAL, lin(t, 0.05 * d, 0.5 * d))
        curve(unhappy, RED, lin(t, 0.45 * d, 0.9 * d))
        with pop(cr, X(60000), 320, popin(t, 0.2 * d)):
            tag(cr, X(60000), 320, "2023: MOST PEOPLE", TEAL, DARK, 30)
        with pop(cr, X(150000), 660, popin(t, 0.75 * d)):
            tag(cr, X(150000), 660, "UNHAPPIEST: FLAT AFTER ~$100K", RED, WHITE, 28)


def s_moving_line(cr, t, d, A, C):
    ground(cr, 860)
    targets = ["$1,000", "$5,000", "$20,000", "$100,000"]
    stage = min(3, int(t / (d / 4)))
    loc = (t % (d / 4)) / (d / 4)
    fx = mix(1250, 1550, eio(clamp(loc * 3 - 1.5)))
    line(cr, fx - 120, 860, fx - 120, 440, WHITE, 8); line(cr, fx + 120, 860, fx + 120, 440, WHITE, 8)
    s = targets[min(3, stage + (1 if loc > 0.6 else 0))]
    rrect(cr, fx - 160, 400, 320, 90, 12); fillc(cr, GOLD); text(cr, s, fx, 462, fit(cr, s, 48, 290), DARK)
    x = mix(300, 1050, eio(clamp(loc * 1.6)))
    poor_fig(cr, x, 860, 1.0, face="strain" if loc > 0.6 else "neutral", label=False, **walk_pose(t, 7, 22))
    text(cr, "THE LINE KEEPS MOVING", 560, 280, 46, WHITE, prog(t, 0.05))


# ------------------------------------------------------------ R7 jackpot
def s_lottery_myth(cr, t, d, A, C):
    with pop(cr, 560, 450, popin(t, 0.05 * d)):
        rrect(cr, 360, 300, 400, 260, 16); fillc(cr, GOLD)
        text(cr, "JACKPOT", 560, 400, 56, DARK)
        for k in range(5):
            circle(cr, 410 + k * 75, 480, 26); fillc(cr, WHITE); text(cr, str([7, 12, 3, 21, 9][k]), 410 + k * 75, 490, 24, DARK)
    k = 0.45 * d
    with pop(cr, 1380, 380, popin(t, k)):
        rrect(cr, 1100, 240, 560, 280, 16); fillc(cr, WHITE)
        text(cr, "HEADLINE", 1380, 290, 26, GREY)
        text(cr, "WINNER ENDS UP", 1380, 370, 40, DARK)
        text(cr, "BROKE & MISERABLE", 1380, 430, 40, RED)
    person(cr, 960, 880, 1.0, face="shock" if t > k else "happy")
    with pop(cr, 1380, 650, popin(t, 0.75 * d)):
        tag(cr, 1380, 650, "THE STORY EVERYONE KNOWS", PANEL, WHITE, 32)


def s_sweden_years(cr, t, d, A, C):
    tag(cr, CX, 165, "SWEDISH LOTTERY STUDY", PANEL, WHITE, 38, prog(t, 0.02))
    x0, y0 = 300, 760
    line(cr, x0, y0, 1620, y0, WHITE, 3, 0.5)
    n = int(lin(t, 0.15 * d, 0.85 * d) * 11)
    for yr in range(11):
        x = x0 + 60 + yr * 118
        if yr < n:
            hgt = 300
            rrect(cr, x, y0 - hgt, 70, hgt, 8); fillc(cr, GOLD, 0.85)
            rrect(cr, x, y0 - 180, 70, 180, 8); fillc(cr, GREY, 0.5)
        text(cr, f"{yr + 1}", x + 35, y0 + 40, 24, GREY, 1 if yr < n else 0.3)
    text(cr, "YEARS AFTER THE WIN", CX, y0 + 100, 30, GREY)
    rrect(cr, 340, 300, 30, 30, 6); fillc(cr, GOLD); text(cr, "BIG WINNERS", 385, 326, 28, WHITE, 1, "l")
    rrect(cr, 640, 300, 30, 30, 6); fillc(cr, GREY, 0.5); text(cr, "SIMILAR NON-WINNERS", 685, 326, 28, WHITE, 1, "l")
    with pop(cr, 1400, 320, popin(t, 0.7 * d)):
        tag(cr, 1400, 320, "MORE SATISFIED, 10+ YEARS", GOLD, DARK, 32)


def s_two_meters(cr, t, d, A, C):
    for i, (x, lab, v, col) in enumerate([(560, "LIFE SATISFACTION", 0.85, GOLD), (1360, "EVERYDAY HAPPINESS", 0.35, TEAL)]):
        f = popin(t, 0.05 * d + i * 0.3 * d)
        if f <= 0: continue
        with pop(cr, x, 480, f):
            cr.new_path(); cr.arc(x, 560, 230, math.pi, 2 * math.pi); strokec(cr, WHITE, 26, 0.12)
            vv = v * eo(lin(t, 0.15 * d + i * 0.3 * d, 0.6 * d + i * 0.3 * d))
            cr.new_path(); cr.arc(x, 560, 230, math.pi, math.pi + math.pi * vv); strokec(cr, col, 26)
            an = math.pi + math.pi * vv
            line(cr, x, 560, x + math.cos(an) * 190, 560 + math.sin(an) * 190, WHITE, 8)
            circle(cr, x, 560, 18); fillc(cr, WHITE)
            text(cr, lab, x, 660, 38, col)
            text(cr, "BIG BOOST" if i == 0 else "SMALLER", x, 720, 32, WHITE)
    with pop(cr, CX, 860, popin(t, 0.7 * d)):
        tag(cr, CX, 860, "HOW YOU JUDGE LIFE  ≠  HOW EACH DAY FEELS", PANEL, WHITE, 32)


# ------------------------------------------------------------ R8 give
def s_envelopes(cr, t, d, A, C):
    for i, (x, amt) in enumerate([(700, "$5"), (1220, "$20")]):
        with pop(cr, x, 300, popin(t, 0.05 * d + 0.15 * i)):
            envelope(cr, x, 300, 1.0, WHITE, 1, amt)
    k = 0.4 * d
    for i, (x, lab, col, face) in enumerate([(480, "ON YOURSELF", GREY, "neutral"), (1440, "ON SOMEONE ELSE", GOLD, "happy")]):
        f = popin(t, k + i * 0.35 * d)
        if f <= 0: continue
        with pop(cr, x, 650, f):
            person(cr, x, 880, 1.0, face=face, ra=-80, re=-110)
            tag(cr, x, 560, lab, col, DARK, 34)
            if i == 0:
                rrect(cr, x + 60, 740, 80, 60, 10); fillc(cr, GREY)
            else:
                gift(cr, x + 110, 800, 0.8)
                person(cr, x + 240, 880, 0.8, face="happy")


def s_give_bars(cr, t, d, A, C):
    tag(cr, CX, 165, "HAPPINESS BOOST THAT EVENING", PANEL, WHITE, 36, prog(t, 0.02))
    base = 780
    for i, (lab, v, col) in enumerate([("SPENT ON SELF", 0.2, GREY), ("SPENT ON OTHERS", 0.7, GOLD)]):
        x = 660 + i * 600
        h = 480 * v * eo(lin(t, 0.1 * d + 0.2 * d * i, 0.5 * d + 0.2 * d * i))
        rrect(cr, x - 110, base - h, 220, h, 12); fillc(cr, col)
        text(cr, lab, x, base + 60, 36, col)
    line(cr, 380, base, 1540, base, WHITE, 3, 0.4)
    with pop(cr, 1500, 330, popin(t, 0.6 * d)):
        tag(cr, 1500, 330, "$5 OR $20: DIDN'T MATTER", TEAL, DARK, 32)
    if t > 0.5 * d:
        heart(cr, 1260, 390, 40, RED, prog(t, 0.5 * d))


def s_friend_lunch(cr, t, d, A, C):
    table(cr, CX, 740, 560)
    cr.save(); cr.translate(CX - 120, 726); cr.scale(1, 0.3); circle(cr, 0, 0, 70); cr.restore(); fillc(cr, WHITE, 0.9)
    cr.save(); cr.translate(CX + 120, 726); cr.scale(1, 0.3); circle(cr, 0, 0, 70); cr.restore(); fillc(cr, WHITE, 0.9)
    rich_fig(cr, 560, 880, 1.1, face="happy", label=False, sit=True, ra=-90, re=-90)
    person(cr, 1360, 880, 1.1, face="happy", sit=True, la=90, le=90)
    with pop(cr, 560, 330, popin(t, 0.3 * d)):
        mini_bubble(cr, 560, 330, "LUNCH IS ON ME", GOLD, DARK, 40, tail=(560, 520))
    with pop(cr, 1360, 330, popin(t, 0.55 * d)):
        mini_bubble(cr, 1360, 330, "THANK YOU!", PANEL, WHITE, 40, tail=(1360, 520))
    for k in range(3):
        f = prog(t, 0.6 * d + k * 0.2)
        heart(cr, 900 + k * 60, 520 - 40 * f, 20, RED, f * (1 - 0.3 * k))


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
            text(cr, "WHICH ROUND?", CX, 850, 60, GOLD)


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


# ------------------------------------------------------------ outro
def s_tips(cr, t, d, A, C):
    tag(cr, CX, 170, "IT'S WHAT SCARCITY DOES TO ANY BRAIN", PANEL, WHITE, 38, prog(t, 0.02))
    items = [("PROTECT YOUR BANDWIDTH", TEAL), ("DECIDE WHEN CALM", BLUE), ("BUILD A TINY BUFFER", GOLD), ("GIVE A LITTLE", RED)]
    tt = seq(t, d, 4, 0.3, 0.8)
    for i, (s, col) in enumerate(items):
        f = popin(t, tt[i])
        if f > 0:
            y = 310 + i * 140
            with pop(cr, 1150, y, f):
                panel(cr, 1150, y, 860, 110, PANEL, col)
                circle(cr, 780, y, 30); fillc(cr, col); text(cr, str(i + 1), 780, y + 14, 36, DARK)
                text(cr, s, 840, y + 15, 42, WHITE, 1, "l")
    a = prog(t, 0.1 * d, 1.5)
    if a < 1: poor_fig(cr, 380, 860, 1.2, face="strain", a=1 - a, label=False)
    if a > 0: rich_fig(cr, 380, 860, 1.2, face="happy", a=a, label=False)


SCENES = dict(SCENES)
SCENES.update({k: v for k, v in _V3.items() if k not in SCENES})
SCENES.update({k[2:]: v for k, v in globals().items() if k.startswith("s_")})
