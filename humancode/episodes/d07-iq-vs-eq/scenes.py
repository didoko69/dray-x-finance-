import math, random
from lib_v2scenes import *
from lib_v3scenes import tag, heart
from lib_v3scenes import SCENES as _V3

CX = 960
IQC = (0.45, 0.68, 1.0)      # IQ colour (blue)
EQC = (1.0, 0.52, 0.72)      # EQ colour (pink)
NAMES8 = ["", "THE FIGHTERS", "THE CLASSROOM", "THE PRESSURE", "THE OFFICE", "THE ARGUMENT", "THE MIRROR", "THE TEST", "WHO WINS?"]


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


def iqp(cr, x, y, s=1.0, face="neutral", a=1.0, label=False, **pose):
    hx, hy = person(cr, x, y, s, face=face, a=a, col=(0.88, 0.93, 1.0), **pose)
    # glasses
    cr.save(); cr.translate(hx, hy); cr.scale(s, s)
    for sx in (-1, 1):
        circle(cr, sx * 11, -4, 11); strokec(cr, DARK, 3.5, a)
    line(cr, -1, -5, 1, -5, DARK, 3, a)
    cr.restore()
    if label: text(cr, "IQ", x, y + 60 * s, 44 * min(1.2, s), IQC, a)
    return hx, hy


def eqp(cr, x, y, s=1.0, face="happy", a=1.0, label=False, **pose):
    hx, hy = person(cr, x, y, s, face=face, a=a, col=(1.0, 0.92, 0.95), **pose)
    lean = math.radians(pose.get("lean", 0))
    heart(cr, hx - math.sin(lean) * 40 * s, hy + 78 * s, 13 * s, EQC, a)
    if label: text(cr, "EQ", x, y + 60 * s, 44 * min(1.2, s), EQC, a)
    return hx, hy


def split_bg(cr, a=1.0):
    g = cairo.LinearGradient(0, 0, W, 0)
    g.add_color_stop_rgba(0, *IQC, 0.07 * a); g.add_color_stop_rgba(0.5, 0, 0, 0, 0); g.add_color_stop_rgba(1, *EQC, 0.07 * a)
    cr.set_source(g); cr.paint()
    line(cr, CX, 160, CX, 900, WHITE, 3, 0.18 * a)


def desk(cr, x, y, w=300):
    rrect(cr, x - w / 2, y - 14, w, 18, 6); fillc(cr, (0.55, 0.42, 0.32))
    line(cr, x - w / 2 + 24, y, x - w / 2 + 24, y + 110, (0.55, 0.42, 0.32), 10)
    line(cr, x + w / 2 - 24, y, x + w / 2 - 24, y + 110, (0.55, 0.42, 0.32), 10)


def paper(cr, x, y, s=1.0, mark=None, col=GREEN, a=1.0, rot=0.0):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    rrect(cr, -60, -80, 120, 160, 8); fillc(cr, WHITE, a)
    for i in range(5):
        line(cr, -40, -50 + i * 22, 40 - (i % 2) * 20, -50 + i * 22, GREY, 4, 0.6 * a)
    if mark: text(cr, mark, 18, 70, 40, col, a)
    cr.restore()


def gauge(cr, x, y, r, v, lab, col=RED, a=1.0):
    cr.new_path(); cr.arc(x, y, r, math.pi, 2 * math.pi); strokec(cr, WHITE, 10, 0.3 * a)
    cr.new_path(); cr.arc(x, y, r, math.pi, math.pi + math.pi * v); strokec(cr, col, 10, a)
    an = math.pi + v * math.pi
    line(cr, x, y, x + math.cos(an) * (r - 20), y + math.sin(an) * (r - 20), WHITE, 7, a)
    circle(cr, x, y, 12); fillc(cr, WHITE, a)
    text(cr, lab, x, y + 60, fit(cr, lab, 30, 2.4 * r), WHITE, a)


def snowflake(cr, x, y, r, a=1.0):
    for k in range(3):
        an = k * math.pi / 3
        line(cr, x - math.cos(an) * r, y - math.sin(an) * r, x + math.cos(an) * r, y + math.sin(an) * r, (0.8, 0.9, 1.0), 3, a)


def chain_nodes(cr, t, d, labels, y, hl=-1, show=1.0):
    n = len(labels)
    xs = [300 + i * (1320 / (n - 1)) for i in range(n)]
    tt = seq(t, d, n, 0.1, 0.6) if show < 1 else [0] * n
    for i, (x, l) in enumerate(zip(xs, labels)):
        f = popin(t, tt[i]) if show < 1 else 1
        if f <= 0: continue
        col = GOLD if i == hl else (TEAL if i < n - 1 else GREEN)
        with pop(cr, x, y, f):
            panel(cr, x, y, 290, 130, PANEL, col)
            text(cr, l, x, y + 14, fit(cr, l, 36, 250), col)
        if i < n - 1:
            g = prog(t, tt[i] + 0.3) if show < 1 else 1
            arrow(cr, x + 150, y, x + 150 + (xs[1] - xs[0] - 300) * g + 0.01, y, WHITE, 6, 0.7 * g, 18)
    return xs


# ------------------------------------------------------------ round card / board / score
def s_round_card(cr, t, d, A, C):
    n = A["n"]
    split_bg(cr, 0.8)
    sx = mix(-400, 2400, lin(t, 0, 0.7))
    g = cairo.LinearGradient(sx - 400, 0, sx, 0); g.add_color_stop_rgba(0, *GOLD, 0); g.add_color_stop_rgba(1, *GOLD, 0.4)
    cr.set_source(g); cr.rectangle(sx - 400, 600, 400, 8); cr.fill()
    with pop(cr, CX, 360, popin(t, 0.05, 0.5)):
        text(cr, f"ROUND {n}", CX, 400, 150, WHITE)
    with pop(cr, CX, 520, popin(t, 0.35, 0.5)):
        tag(cr, CX, 530, A["title"], RED if n == 8 else GOLD, WHITE if n == 8 else DARK, fit(cr, A["title"], 54, 1000))
    iqp(cr, mix(-200, 300, prog(t, 0.2, 0.6)), 900, 1.1, face="neutral")
    eqp(cr, mix(2120, 1620, prog(t, 0.2, 0.6)), 900, 1.1, face="happy")
    for i in range(8):
        x = CX - 210 + i * 60
        circle(cr, x, 760, 14); fillc(cr, GOLD if i < n else WHITE, 1 if i < n else 0.2)


def s_rounds_board(cr, t, d, A, C):
    m = A["mode"]
    text(cr, "HEAD TO HEAD", CX, 190, 56, WHITE, prog(t, 0.05))
    tt = seq(t, d, 8, 0.1, 0.6) if m == "reveal" else [0] * 8
    for i in range(8):
        f = popin(t, tt[i]) if m == "reveal" else 1
        if f <= 0: continue
        x = 330 + (i % 4) * 420; y = 380 + (i // 4) * 250
        hl = (m == "highlight" and i >= A.get("at", 4)) or (m == "question" and i == 7)
        done = m == "highlight" and i < A.get("at", 4)
        with pop(cr, x, y, f):
            rrect(cr, x - 190, y - 95, 380, 190, 24); fillc(cr, PANEL)
            rrect(cr, x - 190, y - 95, 380, 190, 24); strokec(cr, RED if hl else GOLD, 4, 0.9 if hl else 0.45)
            text(cr, f"ROUND {i + 1}", x, y - 22, 32, RED if hl else GOLD, 0.45 if done else 1)
            nm = NAMES8[i + 1] if not (m in ("reveal", "question") and i == 7) else "???"
            text(cr, nm, x, y + 42, fit(cr, nm, 34, 340), WHITE, 0.45 if done else 1)
            if done: check(cr, x + 150, y - 60, 22, 1, GREEN, 7)
    if m == "question":
        x, y = 330 + 3 * 420, 630
        pulse = 1 + 0.06 * math.sin(t * 5)
        glow(cr, x, y, 260, RED, 0.35 * prog(t, 0.2))
        with pop(cr, CX, 860, popin(t, 0.3 * d) * pulse):
            tag(cr, CX, 860, "THE VIRAL QUOTES GET IT WRONG", RED, WHITE, 36)
        iqp(cr, 300, 910, 0.55, a=prog(t, 0.2)); eqp(cr, 1620, 910, 0.55, a=prog(t, 0.2))
    if m == "highlight":
        with pop(cr, CX, 860, popin(t, 0.3 * d)):
            tag(cr, CX, 860, "2 - 2  ·  NOW IT GETS PERSONAL", RED, WHITE, 36)


def s_round_win(cr, t, d, A, C):
    w = A["winner"]; sc = A["score"]
    split_bg(cr)
    text(cr, "SCOREBOARD", CX, 190, 48, GREY, prog(t, 0.05))
    iq_win = w in ("IQ", "SPLIT"); eq_win = w in ("EQ", "SPLIT")
    for side, (x, lab, col, win, val) in enumerate([(560, "IQ", IQC, iq_win, sc[0]), (1360, "EQ", EQC, eq_win, sc[1])]):
        if win: glow(cr, x, 470, 260, col, 0.3 * prog(t, 0.3))
        panel(cr, x, 420, 360, 300, PANEL, col)
        text(cr, lab, x, 340, 56, col)
        k = 0.35 * d
        shown = val if t > k or not win else val - 1
        with pop(cr, x, 470, popin(t, k) if win else 1):
            text(cr, str(shown), x, 520, 140, WHITE)
        fc = "happy" if (win and t > k) else "neutral"
        pose = {"la": 150, "ra": -150} if (win and t > k) else {}
        if side == 0: iqp(cr, x, 900, 1.0, face=fc, **pose)
        else: eqp(cr, x, 900, 1.0, face=fc if win else "neutral", **pose)
    text(cr, "-", CX, 500, 120, WHITE)
    lab = "SPLIT DECISION" if w == "SPLIT" else f"ROUND TO {w}"
    with pop(cr, CX, 700, popin(t, 0.5 * d)):
        tag(cr, CX, 700, lab, GOLD, DARK, 40)


# ------------------------------------------------------------ hook
def s_two_kids(cr, t, d, A, C):
    board(cr, CX, 250, 700, 170, None)
    text(cr, "CLASSROOM", CX, 270, 56, WHITE, 0.6)
    # kid 1: math
    desk(cr, 560, 770, 300)
    hx, hy = iqp(cr, 560, 880, 0.95, sit=True, face="happy", ra=-60, re=-120)
    f = popin(t, 0.15 * d)
    with pop(cr, 640, 700, f):
        paper(cr, 640, 680, 0.8, "100%", GREEN)
    tag(cr, 560, 430, "EVERY MATH ANSWER", IQC, DARK, 34, prog(t, 0.2 * d))
    # kid 2: people
    k = 0.45 * d
    desk(cr, 1360, 770, 300)
    ex, ey = eqp(cr, 1360, 880, 0.95, sit=True, face="happy", la=60, ra=-60)
    for i, x in enumerate([1160, 1560]):
        g = prog(t, k + i * 0.3)
        person(cr, x, 880, 0.9, face="happy", a=g, look=1 if x < 1360 else -1)
        heart(cr, x, 600 - 10 * math.sin(t * 3 + i), 22, EQC, g)
    tag(cr, 1360, 430, "EVERY PERSON'S FRIEND", EQC, DARK, 34, prog(t, k))


def s_bet_years(cr, t, d, A, C):
    tag(cr, CX, 180, "20 YEARS LATER", GOLD, DARK, 44, prog(t, 0.05))
    iqp(cr, 480, 880, 1.3, face="neutral")
    eqp(cr, 1440, 880, 1.3, face="neutral")
    # chips stacking under the first
    k = 0.3 * d
    n = int(lin(t, k, k + 1.2) * 6)
    for i in range(n):
        cr.save(); cr.translate(760, 820 - i * 22); cr.scale(1, 0.35); circle(cr, 0, 0, 50); fillc(cr, GOLD); cr.restore()
    tag(cr, 760, 560, "MOST PEOPLE", PANEL, WHITE, 32, prog(t, k))
    m = int(lin(t, k + 0.6, k + 1.4) * 3)
    for i in range(m):
        cr.save(); cr.translate(1160, 820 - i * 22); cr.scale(1, 0.35); circle(cr, 0, 0, 50); fillc(cr, GOLD); cr.restore()
    tag(cr, 1160, 640, "SOME", PANEL, WHITE, 32, prog(t, k + 0.6))
    k2 = 0.7 * d
    if t > k2:
        with pop(cr, CX, 360, popin(t, k2)):
            tag(cr, CX, 360, "BOTH ONLY HALF RIGHT", RED, WHITE, 44)


# ------------------------------------------------------------ R1 fighters
def s_iq_profile(cr, t, d, A, C):
    glow(cr, 440, 560, 300, IQC, 0.2)
    iqp(cr, 440, 880, 1.6, face="neutral", label=False, ra=-120, re=-150)
    text(cr, "IQ", 440, 300, 90, IQC, prog(t, 0.05))
    items = [("REASON", GOLD), ("SOLVE PROBLEMS", TEAL), ("SPOT PATTERNS", IQC), ("LEARN FAST", GREEN)]
    tt = seq(t, d, 4, 0.1, 0.55)
    for i, (s, col) in enumerate(items):
        f = popin(t, tt[i])
        if f > 0:
            y = 300 + i * 110
            with pop(cr, 1000, y, f): tag(cr, 1000, y, s, col, DARK, 38)
    # pattern puzzle
    k = 0.65 * d
    g = prog(t, k)
    seqv = ["2", "4", "8", "16" if t > k + 1.0 else "?"]
    for i, v in enumerate(seqv):
        x = 1350 + i * 130
        panel(cr, x, 520, 110, 110, PANEL, IQC, g)
        text(cr, v, x, 540, 50, GOLD if i == 3 else WHITE, g)
    tag(cr, 1545, 700, "INTELLIGENCE TEST", PANEL, GREY, 30, g)


def s_salovey_mayer(cr, t, d, A, C):
    with pop(cr, CX, 230, popin(t, 0.05)):
        panel(cr, CX, 230, 900, 170)
        text(cr, "1990", CX, 215, 60, GOLD)
        text(cr, "Peter Salovey & John Mayer", CX, 278, 34, WHITE)
    board(cr, CX, 520, 640, 200, None)
    text(cr, "EMOTIONAL", CX, 505, 54, EQC, prog(t, 0.2 * d)); text(cr, "INTELLIGENCE", CX, 565, 54, EQC, prog(t, 0.25 * d))
    person(cr, 450, 880, 1.2, face="happy", ra=-130, re=-160)
    person(cr, 1470, 880, 1.2, face="happy", la=130, le=160)
    k = 0.55 * d
    f = popin(t, k)
    if f > 0:
        with pop(cr, 760, 760, f): tag(cr, 760, 760, "A REAL ABILITY", GREEN, DARK, 36)
        check(cr, 760, 680, 36, prog(t, k + 0.2), GREEN, 9)
    g = popin(t, k + 0.4)
    if g > 0:
        with pop(cr, 1160, 760, g): tag(cr, 1160, 760, "JUST \"NICE\"", PANEL, GREY, 36)
        cross(cr, 1160, 680, 26, prog(t, k + 0.6), RED, 8)


def s_four_branches(cr, t, d, A, C):
    text(cr, "EMOTIONAL INTELLIGENCE = 4 SKILLS", CX, 190, 44, EQC, prog(t, 0.05))
    labs = ["NOTICE", "USE", "UNDERSTAND", "MANAGE"]
    subs = ["emotions", "to help you think", "what they mean", "calm them down"]
    tt = seq(t, d, 4, 0.1, 0.65)
    for i in range(4):
        f = popin(t, tt[i])
        if f <= 0: continue
        x = 300 + i * 440; y = 540
        with pop(cr, x, y, f):
            panel(cr, x, y, 390, 470, PANEL, EQC)
            text(cr, str(i + 1), x, 390, 50, GOLD)
            cy = 520
            if i == 0:   # eye
                cr.save(); cr.translate(x, cy); cr.scale(1, 0.55); circle(cr, 0, 0, 70); fillc(cr, WHITE); cr.restore()
                circle(cr, x + 10 * math.sin(t * 2), cy, 28); fillc(cr, EQC); circle(cr, x + 10 * math.sin(t * 2), cy, 12); fillc(cr, DARK)
            elif i == 1:  # brain + heart
                brain(cr, x - 30, cy + 50, 0.45); heart(cr, x + 70, cy - 20, 26, EQC)
            elif i == 2:  # ? -> !
                text(cr, "?", x - 60, cy + 40, 110, GREY); arrow(cr, x - 20, cy, x + 30, cy, WHITE, 6); text(cr, "!", x + 70, cy + 40, 110, GOLD)
            else:  # dial
                gauge(cr, x, cy + 30, 80, mix(0.9, 0.3, prog(t, tt[i] + 0.3, 1.0)), "", TEAL)
            text(cr, labs[i], x, 680, fit(cr, labs[i], 46, 350), WHITE)
            text(cr, subs[i], x, 730, fit(cr, subs[i], 30, 350), GREY)


def s_goleman_book(cr, t, d, A, C):
    # book
    f = popin(t, 0.05)
    with pop(cr, 560, 520, f):
        rrect(cr, 400, 290, 320, 440, 14); fillc(cr, (0.55, 0.15, 0.35))
        rrect(cr, 400, 290, 30, 440, 6); fillc(cr, (0.35, 0.08, 0.22))
        text(cr, "EMOTIONAL", 575, 430, 36, WHITE); text(cr, "INTELLIGENCE", 575, 480, 32, WHITE)
        heart(cr, 575, 580, 40, EQC)
        text(cr, "1995", 575, 680, 34, GOLD)
    tag(cr, 560, 820, "DANIEL GOLEMAN", PANEL, WHITE, 34, prog(t, 0.2 * d))
    star(cr, 360, 300, 26, GOLD, prog(t, 0.2 * d)); star(cr, 770, 260, 20, GOLD, prog(t, 0.3 * d))
    tag(cr, 1350, 220, "BESTSELLER", GOLD, DARK, 40, prog(t, 0.3 * d))
    k = 0.45 * d
    for i in range(6):
        x = 1080 + (i % 3) * 230; y = 560 + (i // 3) * 320
        g = prog(t, k + i * 0.15)
        hx, hy = person(cr, x, y, 0.8, face="happy", a=g)
        if g > 0:
            with pop(cr, hx, hy - 90, popin(t, k + i * 0.15 + 0.2)):
                mini_bubble(cr, hx, hy - 90, "EQ!", EQC, DARK, 26)


def s_lean_test(cr, t, d, A, C):
    split_bg(cr)
    text(cr, "YOU'LL KNOW IF...", CX, 180, 40, GREY, prog(t, 0))
    tag(cr, 480, 270, "LEAN IQ: FIX THE PROBLEM", IQC, DARK, 34, prog(t, 0.05))
    iqp(cr, 360, 880, 1.2, face="neutral", ra=-80, re=-110)
    bx, by = 640, 780
    rrect(cr, bx - 90, by - 70, 180, 140, 14); fillc(cr, (0.5, 0.4, 0.3))
    fixed = prog(t, 0.3 * d, 0.6)
    line(cr, bx - 60, by - 40, bx + 40, by + 50, DARK, 6, 1 - fixed)
    check(cr, bx, by - 130, 44, fixed, GREEN, 11)
    # wrench
    cr.save(); cr.translate(500, 760); cr.rotate(-0.6 + 0.3 * math.sin(t * 6) * (1 - fixed))
    rrect(cr, -8, -70, 16, 100, 6); fillc(cr, GREY); circle(cr, 0, -76, 20); fillc(cr, GREY); cr.restore()
    k = 0.5 * d
    tag(cr, 1440, 270, "LEAN EQ: NOTICE THE FEELING", EQC, DARK, 34, prog(t, k))
    ex, ey = eqp(cr, 1240, 880, 1.2, face="neutral", ra=-90, re=-60, a=prog(t, k))
    fx, fy = person(cr, 1620, 880, 1.2, face="sad", lean=8, a=prog(t, k))
    cloud(cr, fx, fy - 110, 0.6, GREY, 0.7 * prog(t, k + 0.3))
    if t > k + 0.5:
        with pop(cr, 1240, 560, popin(t, k + 0.5)):
            mini_bubble(cr, 1240, 560, "HEY... YOU OKAY?", EQC, DARK, 32, tail=(ex + 10, ey - 50))


# ------------------------------------------------------------ R2 classroom
def s_deary_kids(cr, t, d, A, C):
    tag(cr, CX, 180, "ENGLAND · 70,000+ CHILDREN", GOLD, DARK, 40, prog(t, 0.05))
    n = int(lin(t, 0.05 * d, 0.4 * d) * 60)
    for i in range(n):
        x = 250 + (i % 15) * 34; y = 330 + (i // 15) * 90
        circle(cr, x, y, 11); fillc(cr, WHITE, 0.8)
        rrect(cr, x - 10, y + 14, 20, 30, 7); fillc(cr, WHITE, 0.8)
    text(cr, "×1,000+", 500, 740, 40, GREY, prog(t, 0.35 * d))
    k1 = 0.4 * d
    f = popin(t, k1)
    if f > 0:
        with pop(cr, 1040, 520, f):
            panel(cr, 1040, 520, 300, 380, PANEL, IQC)
            text(cr, "AGE 11", 1040, 400, 44, IQC)
            paper(cr, 1040, 560, 1.0, "IQ", IQC)
    k2 = 0.62 * d
    arrow(cr, 1200, 520, 1200 + 140 * prog(t, k2 - 0.2), 520, WHITE, 7, prog(t, k2 - 0.2))
    g = popin(t, k2)
    if g > 0:
        with pop(cr, 1560, 520, g):
            panel(cr, 1560, 520, 340, 380, PANEL, GOLD)
            text(cr, "AGE 16", 1560, 400, 44, GOLD)
            for j in range(3):
                paper(cr, 1500 + j * 60, 580, 0.7, ["A", "B", "A"][j], GREEN, 1, -0.15 + 0.15 * j)
            text(cr, "NATIONAL EXAMS", 1560, 760, 26, GREY)


def s_deary_bars(cr, t, d, A, C):
    text(cr, "HOW MUCH INTELLIGENCE EXPLAINED", CX, 190, 44, WHITE, prog(t, 0.05))
    text(cr, "(differences in exam results · Deary et al. 2007)", CX, 240, 28, GREY, prog(t, 0.05))
    rows = [("MATH", 58.6, IQC), ("ENGLISH", 48.0, TEAL), ("ART & DESIGN", 18.1, GREY)]
    tt = seq(t, d, 3, 0.15, 0.6)
    for i, (lab, v, col) in enumerate(rows):
        f = eio(lin(t, tt[i], tt[i] + 0.9))
        y = 360 + i * 170
        text(cr, lab, 620, y + 52, fit(cr, lab, 44, 360), WHITE, prog(t, tt[i]), "r")
        bar(cr, 660, y, 1000, 70, f * v / 100, col)
        if f > 0: text(cr, f"{v * f:.1f}%", 680 + 1000 * f * v / 100, y + 52, 44, col, 1, "l")
    k = 0.8 * d
    with pop(cr, CX, 860, popin(t, k)):
        tag(cr, CX, 860, "MORE THAN HALF IN MATH", IQC, DARK, 36)


def s_grade_factors(cr, t, d, A, C):
    gx, gy = 1340, 520
    with pop(cr, gx, gy, popin(t, 0.05)):
        panel(cr, gx, gy, 340, 400, WHITE, WHITE, 0.95)
        text(cr, "A", gx, gy + 70, 220, GREEN)
    items = [("IQ", IQC, 1.0), ("EFFORT", GOLD, 0.6), ("SLEEP", TEAL, 0.5), ("GOOD TEACHERS", GREEN, 0.5)]
    tt = seq(t, d, 4, 0.1, 0.55)
    for i, (s, col, w) in enumerate(items):
        f = popin(t, tt[i])
        if f <= 0: continue
        y = 300 + i * 140
        with pop(cr, 520, y, f): tag(cr, 520, y, s, col, DARK, 44 if i == 0 else 36)
        arrow(cr, 760, y, 760 + 350 * prog(t, tt[i] + 0.2), mix(y, gy, prog(t, tt[i] + 0.2)), col, 4 + 8 * w, 0.8)
    k = 0.72 * d
    with pop(cr, gx, 830, popin(t, k)):
        tag(cr, gx, 830, "NOT DESTINY", RED, WHITE, 34)


# ------------------------------------------------------------ R3 pressure
def s_exam_panic(cr, t, d, A, C):
    # window with moon
    rrect(cr, 1380, 200, 320, 260, 12); fillc(cr, (0.05, 0.07, 0.15)); rrect(cr, 1380, 200, 320, 260, 12); strokec(cr, WHITE, 4, 0.4)
    circle(cr, 1600, 280, 36); fillc(cr, (0.95, 0.92, 0.75)); circle(cr, 1585, 270, 32); fillc(cr, (0.05, 0.07, 0.15))
    tag(cr, 1540, 520, "NIGHT BEFORE THE EXAM", PANEL, GREY, 30, prog(t, 0.05))
    desk(cr, 760, 760, 520)
    hx, hy = person(cr, 760, 880, 1.25, sit=True, face="strain" if t < 0.4 * d else "shock", la=150, ra=-150, le=170, re=-170)
    for i in range(4):
        u = (t * 0.8 + i * 0.25) % 1
        paper(cr, 600 + i * 110 + 40 * math.sin(t + i), 700 - u * 380, 0.45, None, GREEN, 0.9 * (1 - u), u * 3 + i)
    beat = 1 + 0.3 * max(0, math.sin(t * 10)) ** 8
    heart(cr, hx, hy + 90, 26 * beat, RED, 0.95)
    k = 0.4 * d
    f = prog(t, k)
    thought(cr, 520, 260, 520, 130, hx - 30, hy - 50, f)
    text(cr, "WHAT IF I FAIL?", 520, 275, 44, RED, f)
    tag(cr, 1540, 660, "PANIC", RED, WHITE, 44, prog(t, k + 0.3))


def s_maccann_globe(cr, t, d, A, C):
    gx, gy, R = 560, 540, 260
    circle(cr, gx, gy, R); fillc(cr, (0.12, 0.2, 0.35)); circle(cr, gx, gy, R); strokec(cr, TEAL, 4, 0.6)
    for k in range(-2, 3):
        cr.save(); cr.translate(gx, gy); cr.scale(abs(math.cos((k * 0.35 + t * 0.2))) + 0.05, 1); circle(cr, 0, 0, R); cr.restore(); strokec(cr, TEAL, 2, 0.25)
        line(cr, gx - R * math.cos(k * 0.5), gy + k * 90, gx + R * math.cos(k * 0.5), gy + k * 90, TEAL, 2, 0.25)
    rnd = random.Random(7)
    pins = [(gx + rnd.uniform(-0.75, 0.75) * R, gy + rnd.uniform(-0.75, 0.75) * R) for _ in range(27)]
    n = int(lin(t, 0.1 * d, 0.6 * d) * 27)
    for (x, y) in pins[:n]:
        circle(cr, x, y, 9); fillc(cr, GOLD)
    stats = [("160+", "STUDIES"), ("42,000+", "STUDENTS"), ("27", "COUNTRIES")]
    tt = seq(t, d, 3, 0.15, 0.6)
    for i, (v, l) in enumerate(stats):
        f = popin(t, tt[i])
        if f <= 0: continue
        y = 310 + i * 210
        with pop(cr, 1300, y, f):
            panel(cr, 1300, y, 620, 170, PANEL, GOLD)
            text(cr, v, 1300, y + 10, 70, GOLD)
            text(cr, l, 1300, y + 62, 32, WHITE)
    tag(cr, 560, 870, "MacCANN ET AL. · 2019", PANEL, GREY, 28, prog(t, 0.1 * d))


def s_maccann_result(cr, t, d, A, C):
    tag(cr, CX, 180, "HIGHER EQ → BETTER GRADES", GOLD, DARK, 44, prog(t, 0.05))
    for i, (x, eqv, grade, col) in enumerate([(560, 0.35, "C+", GREY), (1360, 0.85, "A-", GREEN)]):
        g = prog(t, 0.1 * d + i * 0.3)
        person(cr, x - 180, 880, 1.0, face="happy" if i else "neutral", a=g)
        bar(cr, x - 60, 480, 300, 46, 0.65 * g, IQC, "IQ", None, g)
        bar(cr, x - 60, 590, 300, 46, eqv * eio(lin(t, 0.3 * d, 0.6 * d)), EQC, "EQ", None, g)
        f = popin(t, 0.5 * d + i * 0.2)
        if f > 0:
            with pop(cr, x + 90, 740, f): paper(cr, x + 90, 740, 1.0, grade, col)
    text(cr, "SAME IQ", CX, 515, 30, GREY, prog(t, 0.2 * d))
    k = 0.72 * d
    with pop(cr, CX, 300, popin(t, k)):
        tag(cr, CX, 300, "EVEN AFTER ACCOUNTING FOR IQ & PERSONALITY", TEAL, DARK, 32)


def s_emotion_meters(cr, t, d, A, C):
    labs = [("ANXIETY", RED), ("BOREDOM", GREY), ("DISAPPOINTMENT", BLUE)]
    tt = seq(t, d, 3, 0.1, 0.5)
    for i, (l, col) in enumerate(labs):
        f = prog(t, tt[i])
        v = mix(0.9, 0.3, eio(lin(t, 0.55 * d, 0.85 * d)))
        gauge(cr, 380 + i * 400, 500, 150, v * f + 0.001, l, col, f)
    eqp(cr, 1650, 880, 1.2, face="happy" if t > 0.6 * d else "strain", la=40, ra=-40)
    with pop(cr, CX, 780, popin(t, 0.6 * d)):
        tag(cr, CX, 780, "BETTER AT HANDLING THEM", EQC, DARK, 38)


def s_no_label(cr, t, d, A, C):
    hx, hy = person(cr, 460, 880, 1.2, face="sad")
    k = 0.35 * d
    f = prog(t, 0.05)
    rrect(cr, hx - 110, hy + 50, 220, 70, 10); fillc(cr, WHITE, f)
    text(cr, "LOW EQ", hx, hy + 100, 36, RED, f)
    cross(cr, hx, hy + 85, 60, prog(t, k), RED, 10)
    text(cr, "DON'T LABEL KIDS", 460, 330, 40, RED, prog(t, k))
    g = prog(t, 0.5 * d)
    # school building
    sx, sy = 1340, 640
    rrect(cr, sx - 320, sy - 200, 640, 260, 10); fillc(cr, PANEL, g); rrect(cr, sx - 320, sy - 200, 640, 260, 10); strokec(cr, GOLD, 4, 0.6 * g)
    cr.move_to(sx - 360, sy - 200); cr.line_to(sx, sy - 330); cr.line_to(sx + 360, sy - 200); cr.close_path(); fillc(cr, GOLD, 0.8 * g)
    text(cr, "SCHOOL", sx, sy - 220, 34, DARK, g)
    for i in range(5):
        person(cr, sx - 260 + i * 130, 880, 0.75, face="happy", a=prog(t, 0.55 * d + i * 0.1))
    tag(cr, sx, sy - 100, "TEACH EVERYONE", GREEN, DARK, 38, prog(t, 0.65 * d))


def s_frozen_brain(cr, t, d, A, C):
    bx, by = 760, 560
    k = 0.3 * d
    ice = prog(t, k, 0.8)
    brain(cr, bx, by + 130, 1.3)
    rrect(cr, bx - 230, by - 200, 460, 400, 30); fillc(cr, (0.7, 0.85, 1.0), 0.35 * ice)
    rrect(cr, bx - 230, by - 200, 460, 400, 30); strokec(cr, (0.85, 0.95, 1.0), 5, 0.7 * ice)
    for i in range(4):
        line(cr, bx - 200 + i * 110, by - 170, bx - 170 + i * 110, by - 110, WHITE, 4, 0.6 * ice)
    tag(cr, bx, 260, "GREAT BRAIN", IQC, DARK, 38, prog(t, 0.05))
    # fear cloud
    cl = prog(t, 0.15 * d)
    cloud(cr, 1420, 400, 1.2, (0.35, 0.1, 0.12), 0.9 * cl)
    text(cr, "FEAR", 1420, 420, 56, RED, cl)
    for i in range(3):
        u = (t * 1.2 + i / 3) % 1
        arrow(cr, mix(1300, 1010, u), 460 + i * 60, mix(1300, 1010, u) - 60, 460 + i * 60, (0.85, 0.95, 1.0), 5, cl * (1 - u))
    with pop(cr, bx, 830, popin(t, 0.6 * d)):
        tag(cr, bx, 830, "LOCKED UP", RED, WHITE, 40)


# ------------------------------------------------------------ R4 office
def s_jn_review(cr, t, d, A, C):
    with pop(cr, CX, 230, popin(t, 0.05)):
        panel(cr, CX, 230, 940, 170, PANEL, GOLD)
        text(cr, "2010 REVIEW", CX, 220, 56, GOLD)
        text(cr, "Joseph & Newman · Journal of Applied Psychology", CX, 278, 28, WHITE)
    desk(cr, 700, 760, 420)
    hx, hy = person(cr, 640, 880, 1.25, sit=True, face="neutral", ra=-60, re=-120)
    laptop(cr, 800, 745, 1.1, glow_a=1)
    k = 0.4 * d
    f = popin(t, k)
    if f > 0:
        with pop(cr, 1380, 520, f):
            panel(cr, 1380, 520, 700, 260, PANEL, EQC)
            text(cr, "DOES EQ PREDICT", 1380, 490, 44, WHITE)
            text(cr, "JOB PERFORMANCE?", 1380, 555, 44, EQC)
    with pop(cr, 1380, 760, popin(t, 0.7 * d)):
        text(cr, "?", 1380, 820, 110, GOLD)


def s_labor_jobs(cr, t, d, A, C):
    if A["mode"] == "high":
        tag(cr, CX, 180, "LOTS OF EMOTIONAL LABOR", EQC, DARK, 44, prog(t, 0.05))
        jobs = [("NURSING", TEAL), ("SALES", GOLD), ("CUSTOMER SERVICE", BLUE)]
        tt = seq(t, d, 3, 0.15, 0.55)
        for i, (j, col) in enumerate(jobs):
            f = popin(t, tt[i])
            if f <= 0: continue
            x = 400 + i * 560
            with pop(cr, x, 560, f):
                panel(cr, x, 560, 460, 520, PANEL, col)
                hx, hy = person(cr, x - 70, 760, 0.95, face="happy", ra=-120, re=-150)
                px, py = person(cr, x + 100, 760, 0.85, face="sad" if t < tt[i] + 0.8 else "happy", look=-1)
                heart(cr, x + 15, 430, 22, EQC)
                text(cr, j, x, 370, fit(cr, j, 38, 420), col)
        k = 0.75 * d
        with pop(cr, CX, 880, popin(t, k)):
            tag(cr, CX, 880, "HIGHER EQ  →  BETTER PERFORMANCE", GREEN, DARK, 36)
    else:
        tag(cr, CX, 180, "LITTLE EMOTIONAL LABOR", GREY, DARK, 44, prog(t, 0.05))
        desk(cr, 640, 760, 460)
        person(cr, 580, 880, 1.25, sit=True, face="neutral", ra=-60, re=-120)
        laptop(cr, 740, 745, 1.1, glow_a=0.6)
        text(cr, "FEW FEELINGS TO MANAGE", 640, 400, 36, GREY, prog(t, 0.15 * d))
        # chart line going down
        x0, y0 = 1120, 760
        line(cr, x0, y0, x0 + 600, y0, WHITE, 3, 0.5); line(cr, x0, y0, x0, y0 - 380, WHITE, 3, 0.5)
        text(cr, "EQ →", x0 + 600, y0 + 46, 28, GREY, 1, "r")
        f = eio(lin(t, 0.3 * d, 0.7 * d))
        line(cr, x0 + 40, y0 - 300, x0 + 40 + 520 * f, y0 - 300 + 200 * f, RED, 9)
        with pop(cr, 1420, 300, popin(t, 0.7 * d)):
            tag(cr, 1420, 300, "THE LINK FLIPS", RED, WHITE, 40)


def s_toolbox(cr, t, d, A, C):
    # toolbox
    rrect(cr, 260, 600, 520, 240, 20); fillc(cr, (0.75, 0.25, 0.25)); rrect(cr, 300, 560, 440, 50, 12); fillc(cr, (0.6, 0.2, 0.2))
    text(cr, "YOUR TOOLS", 520, 740, 40, WHITE)
    f = popin(t, 0.1 * d)
    with pop(cr, 520, 420, f):
        tag(cr, 400, 420, "IQ", IQC, DARK, 46); tag(cr, 640, 420, "EQ", EQC, DARK, 46)
    k = 0.4 * d
    g = popin(t, k)
    if g > 0:
        with pop(cr, 1360, 380, g):
            panel(cr, 1360, 380, 660, 160, PANEL, GREEN)
            text(cr, "PEOPLE-HEAVY JOB", 1200, 395, 36, WHITE, 1, "l")
            tag(cr, 1060, 380, "EQ", EQC, DARK, 34)
            check(cr, 1620, 380, 34, prog(t, k + 0.3), GREEN, 9)
    k2 = 0.6 * d
    h = popin(t, k2)
    if h > 0:
        with pop(cr, 1360, 640, h):
            panel(cr, 1360, 640, 660, 160, PANEL, GREY)
            text(cr, "OTHER JOBS", 1200, 655, 36, WHITE, 1, "l")
            tag(cr, 1060, 640, "EQ", EQC, DARK, 34)
            text(cr, "NOT THE MAIN TOOL", 1360, 700, 26, GREY)
    tag(cr, CX, 880, "A TOOL, NOT MAGIC", GOLD, DARK, 38, prog(t, 0.8 * d))


# ------------------------------------------------------------ R5 argument
def s_logic_case(cr, t, d, A, C):
    board(cr, 1240, 480, 760, 560, "THE PERFECT CASE")
    pts = ["1. FACT", "2. LOGIC", "3. EVIDENCE", "= I'M RIGHT"]
    tt = seq(t, d, 4, 0.15, 0.7)
    for i, p in enumerate(pts):
        f = prog(t, tt[i])
        text(cr, p, 940, 420 + i * 95, 46, GOLD if i == 3 else WHITE, f, "l")
    iqp(cr, 760, 880, 1.25, face="neutral", ra=-140, re=-150)
    person(cr, 330, 880, 1.25, face="sad", look=1)
    tag(cr, 330, 400, "SOMEONE YOU LOVE", EQC, DARK, 30, prog(t, 0.05))


def s_cold_room(cr, t, d, A, C):
    k = 0.35 * d
    hx, hy = iqp(cr, 560, 880, 1.3, face="happy" if t < k else "neutral", ra=-140, re=-160)
    # trophy
    cx_, cy_ = hx + 70, hy - 130
    cr.move_to(cx_ - 40, cy_ - 50); cr.line_to(cx_ + 40, cy_ - 50); cr.line_to(cx_ + 25, cy_); cr.line_to(cx_ - 25, cy_); cr.close_path(); fillc(cr, GOLD)
    rrect(cr, cx_ - 10, cy_, 20, 30, 4); fillc(cr, GOLD); rrect(cr, cx_ - 30, cy_ + 28, 60, 14, 4); fillc(cr, GOLD)
    tag(cr, 560, 280, "YOU WIN", GOLD, DARK, 40, prog(t, 0.05))
    px, py = person(cr, 1200, 880, 1.3, face="sad", lean=-10, look=1)
    text(cr, "...", 1200, py - 90, 70, GREY, prog(t, k))
    # snow + thermometer
    c = prog(t, k, 1.0)
    rnd = random.Random(3)
    for i in range(18):
        x = rnd.uniform(200, 1750); sp = rnd.uniform(40, 90)
        y = (rnd.uniform(0, 800) + t * sp) % 760 + 140
        snowflake(cr, x, y, 12, 0.7 * c)
    tx, ty = 1620, 300
    rrect(cr, tx - 22, ty, 44, 380, 22); strokec(cr, WHITE, 5, 0.7)
    lvl = mix(0.85, 0.15, eio(lin(t, k, k + 1.5)))
    rrect(cr, tx - 12, ty + 370 - 360 * lvl, 24, 360 * lvl, 12); fillc(cr, mixc(BLUE, RED, lvl))
    circle(cr, tx, ty + 400, 36); fillc(cr, mixc(BLUE, RED, lvl))
    tag(cr, 1200, 300, "THE ROOM GETS COLD", BLUE, DARK, 36, prog(t, k + 0.4))


def s_dishes_ignored(cr, t, d, A, C):
    # iceberg: tip = DISHES, underwater = FEELING IGNORED
    wy = 470
    cr.rectangle(-300, wy, W + 600, 1400 - wy); fillc(cr, (0.1, 0.25, 0.45), 0.5)
    line(cr, -300, wy, W + 300, wy, (0.6, 0.8, 1.0), 4, 0.6)
    cr.move_to(820, wy); cr.line_to(900, 300); cr.line_to(980, 280); cr.line_to(1060, wy); cr.close_path(); fillc(cr, WHITE, 0.95)
    # dish stack on tip
    for i in range(3):
        cr.save(); cr.translate(940, 260 - i * 18); cr.scale(1, 0.3); circle(cr, 0, 0, 60); fillc(cr, (0.85, 0.85, 0.9)); circle(cr, 0, 0, 60); strokec(cr, GREY, 3); cr.restore()
    tag(cr, 1300, 280, "THE DISHES", PANEL, WHITE, 38, prog(t, 0.05))
    k = 0.4 * d
    g = prog(t, k, 0.8)
    cr.move_to(820, wy); cr.line_to(620, 760); cr.line_to(760, 900); cr.line_to(1180, 900); cr.line_to(1300, 740); cr.line_to(1060, wy); cr.close_path(); fillc(cr, (0.8, 0.9, 1.0), 0.55 * g)
    heart(cr, 960, 680, 46, EQC, g, broken=0.5)
    with pop(cr, 960, 820, popin(t, k + 0.4)):
        tag(cr, 960, 820, "FEELING IGNORED", EQC, DARK, 42)
    eqp(cr, 1650, 880, 1.0, face="neutral", ra=-130, re=-100, a=prog(t, 0.25 * d))
    text(cr, "EQ SEES IT", 1650, 560, 30, EQC, prog(t, 0.3 * d))


def s_just_facts(cr, t, d, A, C):
    text(cr, "YOU'LL KNOW IF...", CX, 180, 40, GREY, prog(t, 0))
    hx, hy = iqp(cr, 620, 880, 1.4, face="neutral", la=40, ra=-40, le=80, re=-80)
    with pop(cr, 620, 380, popin(t, 0.1 * d)):
        mini_bubble(cr, 620, 380, "I'M JUST STATING FACTS.", IQC, DARK, 38, tail=(hx + 10, hy - 50))
    k = 0.45 * d
    px, py = person(cr, 1320, 880, 1.4, face="angry" if t > k else "neutral", la=30, ra=-30)
    f = prog(t, k)
    for i in range(5):
        u = (t * 1.4 + i * 0.2) % 1
        x = 1150 + i * 85
        cr.move_to(x - 28, 880); cr.curve_to(x - 34, 880 - 120 * f * (1 - u * 0.4), x + 10, 880 - 170 * f, x, 880 - 220 * f * (1 - u * 0.3))
        cr.curve_to(x + 20, 880 - 120 * f, x + 34, 880 - 70 * f, x + 28, 880); cr.close_path(); fillc(cr, mixc(RED, GOLD, u), 0.55 * f)
    with pop(cr, 1320, 360, popin(t, k + 0.4)):
        tag(cr, 1320, 360, "...EVERYTHING WORSE", RED, WHITE, 38)


# ------------------------------------------------------------ R6 mirror
def s_snap_friend(cr, t, d, A, C):
    k = 0.4 * d
    hx, hy = iqp(cr, 620, 880, 1.35, face="angry" if t < k else "sad", la=30, ra=-120, re=-100)
    fx, fy = person(cr, 1080, 880, 1.25, face="shock", look=-1, lean=-8)
    if t < k + 0.6:
        with pop(cr, 640, 400, popin(t, 0.05)):
            mini_bubble(cr, 640, 400, "WHAT?!", RED, WHITE, 50, tail=(hx + 10, hy - 50))
    else:
        tag(cr, 640, 400, "...LATER", PANEL, GREY, 36)
    tags = [("HUNGRY", GOLD), ("TIRED", BLUE), ("STRESSED", RED)]
    f = prog(t, k + 0.3)
    thought(cr, 1450, 300, 500, 120, hx + 40, hy - 60, f)
    text(cr, "WASN'T ANGRY AT HIM...", 1450, 315, 32, WHITE, f)
    for i, (s, col) in enumerate(tags):
        g = popin(t, k + 0.6 + i * 0.3)
        if g > 0:
            y = 480 + i * 115
            with pop(cr, 1500, y, g): tag(cr, 1500, y, s, col, DARK if col != RED else WHITE, 40)


def s_mirror_feelings(cr, t, d, A, C):
    tag(cr, CX, 180, "SKILL #1: NOTICE EMOTIONS", EQC, DARK, 42, prog(t, 0.05))
    text(cr, "including your own", CX, 250, 32, GREY, prog(t, 0.1))
    hx, hy = person(cr, 560, 880, 1.4, face="neutral", look=1)
    mx, my = 1240, 580
    rrect(cr, mx - 210, my - 280, 420, 600, 200); fillc(cr, (0.2, 0.28, 0.4), 0.6); rrect(cr, mx - 210, my - 280, 420, 600, 200); strokec(cr, GOLD, 8)
    person(cr, mx, 860, 1.15, face="sad", look=-1, a=0.6)
    tt = seq(t, d, 3, 0.3, 0.75)
    for i, (s, col) in enumerate([("SAD?", BLUE), ("ANNOYED?", RED), ("WORRIED?", GOLD)]):
        g = popin(t, tt[i])
        if g > 0:
            x = [1600, 1660, 1580][i]; y = 380 + i * 150
            with pop(cr, x, y, g): tag(cr, x, y, s, col, DARK if col != RED else WHITE, 34)


def s_plan_vs_day(cr, t, d, A, C):
    split_bg(cr)
    # left: plan with bug
    board(cr, 480, 480, 640, 400, "THE PLAN")
    for i in range(4):
        line(cr, 220, 560 + i * 0 - 100 + i * 60, 680, 560 - 100 + i * 60, WHITE, 5, 0.4)
    f = prog(t, 0.2 * d, 0.6)
    cr.new_path(); cr.arc(560, 520, 48, 0, 2 * math.pi * f); strokec(cr, RED, 7)
    tag(cr, 480, 780, "WHAT'S WRONG WITH THE PLAN", IQC, DARK, 30, prog(t, 0.25 * d))
    # right: weather inside
    k = 0.5 * d
    g = prog(t, k)
    hx, hy = eqp(cr, 1440, 880, 1.2, face="neutral", a=g)
    cloud(cr, hx, hy - 160, 0.8, GREY, 0.85 * g)
    for i in range(4):
        u = (t * 1.5 + i * 0.25) % 1
        line(cr, hx - 45 + i * 30, hy - 120 + u * 60, hx - 50 + i * 30, hy - 100 + u * 60, BLUE, 4, g * (1 - u))
    tag(cr, 1440, 300, "WHAT'S WRONG WITH YOUR DAY", EQC, DARK, 30, prog(t, k + 0.3))


def s_name_it(cr, t, d, A, C):
    hx, hy = person(cr, 520, 880, 1.5, face="strain" if t < 0.55 * d else "neutral")
    k = 0.55 * d
    fog = 1 - prog(t, k, 1.0)
    for i in range(5):
        cloud(cr, hx - 120 + i * 60, hy - 30 + 20 * math.sin(t * 2 + i), 0.6, GREY, 0.45 * fog)
    with pop(cr, 1200, 300, popin(t, 0.15 * d)):
        mini_bubble(cr, 1200, 300, "WHAT AM I ACTUALLY FEELING?", PANEL, WHITE, 38)
    g = popin(t, k)
    if g > 0:
        with pop(cr, 1200, 470, g): tag(cr, 1200, 470, "\"FRUSTRATED.\"", GOLD, DARK, 54)
    labs = ["NOTICE", "USE", "UNDERSTAND", "MANAGE"]
    for i, l in enumerate(labs):
        x = 900 + i * 230; y = 720
        on = i == 0 and t > k + 0.4
        a2 = prog(t, k + 0.3 + i * 0.12)
        panel(cr, x, y, 210, 90, PANEL, GOLD if on else WHITE, a2)
        text(cr, l, x, y + 12, fit(cr, l, 30, 180), GOLD if on else GREY, a2)
        if i < 3: arrow(cr, x + 108, y, x + 122, y, WHITE, 4, 0.5 * a2, 12)
    tag(cr, 1245, 850, "IT STARTS HERE", GOLD, DARK, 30, prog(t, k + 0.8))


# ------------------------------------------------------------ R7 test
def s_self_rate(cr, t, d, A, C):
    phone(cr, 560, 540, 2.2, glow_a=0.4)
    panel(cr, 560, 470, 250, 200, WHITE, WHITE, 0.95)
    text(cr, "EQ QUIZ", 560, 400, 28, DARK)
    text(cr, "Good listener?", 560, 450, 24, DARK)
    n = int(lin(t, 0.2 * d, 0.45 * d) * 5)
    for i in range(5):
        star(cr, 470 + i * 45, 510, 18, GOLD if i < n else GREY)
    k = 0.45 * d
    hx, hy = person(cr, 900, 880, 1.2, face="happy", ra=-140, re=-170)
    with pop(cr, 900, 330, popin(t, 0.25 * d)):
        mini_bubble(cr, 900, 330, "OF COURSE I AM.", GOLD, DARK, 32, tail=(hx + 10, hy - 50))
    for i in range(6):
        x = 1200 + (i % 3) * 200; y = 600 + (i // 3) * 280
        g = prog(t, k + i * 0.12)
        px, py = person(cr, x, y, 0.75, face="happy", a=g)
        if g > 0: tag(cr, px, py - 80, "5/5", GOLD, DARK, 24, g)
    tag(cr, 1400, 230, "EVERYBODY THINKS SO", RED, WHITE, 34, prog(t, 0.7 * d))


def s_face_test(cr, t, d, A, C):
    with pop(cr, CX, 210, popin(t, 0.05)):
        panel(cr, CX, 210, 900, 150, PANEL, GOLD)
        text(cr, "MSCEIT", CX, 205, 56, GOLD)
        text(cr, "an ability test of emotional intelligence", CX, 255, 28, WHITE)
    faces = [("happy", "HAPPY"), ("sad", "SAD"), ("angry", "ANGRY")]
    tt = seq(t, d, 3, 0.2, 0.6)
    for i, (fc, lab) in enumerate(faces):
        f = popin(t, tt[i])
        if f <= 0: continue
        x = 480 + i * 480
        with pop(cr, x, 540, f):
            panel(cr, x, 540, 380, 400, PANEL, EQC)
            person(cr, x, 640, 2.0, head_only=True, face=fc)
            opts = ["?", lab] if t < tt[i] + 0.9 else [lab]
            tag(cr, x, 800, opts[-1] if t > tt[i] + 0.9 else "WHICH FEELING?", GREEN if t > tt[i] + 0.9 else PANEL, DARK if t > tt[i] + 0.9 else WHITE, 30)
            if t > tt[i] + 0.9: check(cr, x + 150, 380, 30, prog(t, tt[i] + 0.9), GREEN, 8)
    tag(cr, CX, 900, "PROVE IT, DON'T RATE IT", GOLD, DARK, 32, prog(t, 0.8 * d))


def s_overlap(cr, t, d, A, C):
    tag(cr, CX, 180, "RESEARCHERS STILL DEBATE", PANEL, GREY, 38, prog(t, 0.05))
    f = prog(t, 0.1 * d, 0.8)
    cs = [(CX, 470, EQC, "EQ"), (CX - 230, 650, GOLD, "PERSONALITY"), (CX + 230, 650, IQC, "INTELLIGENCE")]
    for i, (x, y, col, lab) in enumerate(cs):
        g = prog(t, 0.1 * d + i * 0.4, 0.6)
        circle(cr, x, y, 230 * eo(g) + 0.1); fillc(cr, col, 0.22)
        circle(cr, x, y, 230 * eo(g) + 0.1); strokec(cr, col, 5, 0.8 * g)
        ty = y - 110 if i == 0 else y + 110
        tx = x if i == 0 else x + (-90 if i == 1 else 90)
        text(cr, lab, tx, ty, fit(cr, lab, 38, 300), col, g)
    k = 0.65 * d
    with pop(cr, CX, 600, popin(t, k) * (1 + 0.05 * math.sin(t * 5))):
        text(cr, "?", CX, 640, 120, WHITE)
    text(cr, "HOW MUCH IS NEW?", 1600, 470, 34, WHITE, prog(t, k + 0.3))


def s_century_vs_young(cr, t, d, A, C):
    x0, x1, y = 260, 1660, 520
    line(cr, x0, y + 160, x1, y + 160, WHITE, 4, 0.5)
    for yr, lab in [(1905, "EARLY 1900s"), (1990, "1990"), (2026, "TODAY")]:
        x = mix(x0, x1, (yr - 1900) / 126)
        line(cr, x, y + 145, x, y + 175, WHITE, 4, 0.6); text(cr, lab, x, y + 220, 30, GREY)
    f = eio(lin(t, 0.1 * d, 0.5 * d))
    xs = mix(x0, x1, 5 / 126)
    rrect(cr, xs, y - 140, (x1 - xs) * f, 80, 40); fillc(cr, IQC)
    text(cr, "IQ TESTING", xs + 30, y - 85, 40, DARK, prog(t, 0.2 * d), "l")
    g = eio(lin(t, 0.5 * d, 0.75 * d))
    xe = mix(x0, x1, 90 / 126)
    rrect(cr, xe, y, (x1 - xe) * g, 80, 40); fillc(cr, EQC)
    text(cr, "EQ", xe + 30, y + 55, 40, DARK, prog(t, 0.55 * d), "l")
    tag(cr, 640, 260, "MORE THAN A CENTURY", IQC, DARK, 36, prog(t, 0.3 * d))
    tag(cr, 1440, 330, "STILL SETTLING ITS RULES", EQC, DARK, 32, prog(t, 0.75 * d))


# ------------------------------------------------------------ R8 winner
def s_poster_myth(cr, t, d, A, C):
    # wall poster
    cr.save(); cr.translate(700, 520); cr.rotate(-0.04)
    rrect(cr, -320, -300, 640, 600, 16); fillc(cr, (0.95, 0.9, 0.8))
    text(cr, "EQ > IQ", 0, -60, 130, EQC)
    text(cr, "#mindset #success", 0, 40, 36, GREY)
    heart(cr, -180, 180, 30, EQC); heart(cr, 0, 200, 30, EQC); heart(cr, 180, 180, 30, EQC)
    cr.restore()
    text(cr, "EQ 4 - 3 IQ", 1450, 330, 60, WHITE, prog(t, 0.05))
    tag(cr, 1450, 440, "CASE CLOSED?", PANEL, GREY, 36, prog(t, 0.2 * d))
    k = 0.55 * d
    f = popin(t, k)
    if f > 0:
        with pop(cr, 700, 520, f):
            cr.save(); cr.translate(700, 560); cr.rotate(-0.25)
            font(cr, 80, True); w = tw(cr, "TOO SIMPLE")
            rrect(cr, -w / 2 - 30, -70, w + 60, 120, 12); strokec(cr, RED, 10)
            text(cr, "TOO SIMPLE", 0, 28, 80, RED); cr.restore()
    tag(cr, 1450, 620, "IT MISSES SOMETHING BIG", RED, WHITE, 34, prog(t, k + 0.3))


def s_cascade(cr, t, d, A, C):
    text(cr, "THE CHAIN", CX, 220, 56, GOLD, prog(t, 0.05))
    text(cr, "(Joseph & Newman, 2010)", CX, 275, 28, GREY, prog(t, 0.05))
    xs = chain_nodes(cr, t, d, ["NOTICE", "UNDERSTAND", "MANAGE", "PERFORMANCE"], 520, -1, 0.0)
    k = 0.75 * d
    if t > k:
        u = ((t - k) * 0.6) % 1
        circle(cr, mix(xs[0], xs[-1], u), 640, 16); fillc(cr, GOLD)
    eqp(cr, 300, 900, 0.9, face="happy", a=prog(t, 0.1 * d))


def s_cascade_twist(cr, t, d, A, C):
    text(cr, "THE TWIST", CX, 220, 56, RED, prog(t, 0.05))
    xs = chain_nodes(cr, t, d, ["NOTICE", "UNDERSTAND", "MANAGE", "PERFORMANCE"], 460, 1, 1.0)
    k = 0.3 * d
    g = prog(t, k)
    glow(cr, xs[1], 460, 220, GOLD, 0.3 * g)
    arrow(cr, xs[1], 760, xs[1], 545 + 60 * (1 - g), IQC, 8, g)
    hx, hy = iqp(cr, xs[1] - 160, 920, 0.9, face="happy", ra=-140, re=-160, a=g)
    with pop(cr, xs[1] + 260, 800, popin(t, k + 0.3)):
        tag(cr, xs[1] + 260, 800, "LEANS ON IQ", IQC, DARK, 40)
    tag(cr, CX, 300, "IQ HELPS YOU MAKE SENSE OF FEELINGS", PANEL, WHITE, 30, prog(t, 0.7 * d))


def s_teammates(cr, t, d, A, C):
    final = A.get("final")
    glow(cr, CX, 520, 420, GOLD, 0.15)
    hx, hy = iqp(cr, 760, 880, 1.4, face="happy", ra=-150, re=-140)
    ex, ey = eqp(cr, 1160, 880, 1.4, face="happy", la=150, le=140)
    star(cr, CX, hy - 170 + 8 * math.sin(t * 4), 30, GOLD, prog(t, 0.2 * d))
    if not final:
        tag(cr, CX, 190, "NOT RIVALS. TEAMMATES.", GOLD, DARK, 46, prog(t, 0.05))
        f = popin(t, 0.4 * d)
        if f > 0:
            with pop(cr, 420, 420, f): tag(cr, 420, 420, "SOLVE THE PROBLEM", IQC, DARK, 34)
        g = popin(t, 0.65 * d)
        if g > 0:
            with pop(cr, 1500, 420, g): tag(cr, 1500, 420, "...WITH PEOPLE", EQC, DARK, 34)
    else:
        tag(cr, CX, 190, "YOU DON'T HAVE TO PICK A SIDE", GOLD, DARK, 42, prog(t, 0.05))
        items = [("SHARP BRAIN", IQC), ("NOTICE", EQC), ("NAME", EQC), ("CALM", EQC)]
        tt = seq(t, d, 4, 0.25, 0.7)
        for i, (s, col) in enumerate(items):
            g = popin(t, tt[i])
            if g > 0:
                x = [380, 1460, 1560, 1500][i]; y = [420, 330, 450, 570][i]
                with pop(cr, x, y, g): tag(cr, x, y, s, col, DARK, 36)


# ------------------------------------------------------------ quiz
def s_quiz(cr, t, d, A, C):
    tag(cr, CX, 170, "QUICK TEST", GOLD, DARK, 50, prog(t, 0.05))
    with pop(cr, CX, 290, popin(t, 0.03 * d)):
        mini_bubble(cr, CX, 290, "\"THIS WORK IS WRONG.\"  (in front of the team)", RED, WHITE, 32)
    panel(cr, CX, 560, 1200, 400, PANEL, WHITE, 1, 30)
    tt = seq(t, d, len(A["lines"]), 0.25, 0.65)
    for i, l in enumerate(A["lines"]):
        f = popin(t, tt[i])
        if f > 0:
            with pop(cr, 500, 450 + i * 110, f):
                circle(cr, 470, 438 + i * 110, 14); fillc(cr, GOLD)
                text(cr, l, 510, 455 + i * 110, fit(cr, l, 48, 1000), WHITE, 1, "l")
    k = 0.75 * d
    if t > k:
        iqp(cr, 220, 900, 0.75, a=prog(t, k)); eqp(cr, 1700, 900, 0.75, a=prog(t, k))
        with pop(cr, CX, 850, popin(t, k)): text(cr, "A, B OR C?", CX, 870, 50, GOLD)


def s_quiz_answer(cr, t, d, A, C):
    rows = [("A", "PROVE YOU WERE RIGHT", "IQ WITHOUT EQ", IQC), ("C", "SAY NOTHING, STEW", "NEITHER", GREY), ("B", "STAY CALM, ASK, FIX IT", "BOTH TOGETHER", GOLD)]
    tt = seq(t, d, 3, 0.05, 0.4)
    for i, (l, s, res, col) in enumerate(rows):
        f = popin(t, tt[i])
        if f <= 0: continue
        y = 290 + i * 170
        with pop(cr, CX, y, f):
            panel(cr, CX, y, 1300, 140, PANEL, col)
            circle(cr, 400, y, 46); fillc(cr, col); text(cr, l, 400, y + 18, 50, DARK)
            text(cr, s, 480, y + 15, fit(cr, s, 40, 640), WHITE, 1, "l")
            tag(cr, 1380, y, res, col, DARK, fit(cr, res, 32, 300))
    with pop(cr, CX, 830, popin(t, 0.7 * d)):
        tag(cr, CX, 830, "BE HONEST. WHICH ONE?", TEAL, DARK, 40)


SCENES = dict(SCENES)
SCENES.update({k: v for k, v in _V3.items() if k not in SCENES})
SCENES.update({k[2:]: v for k, v in globals().items() if k.startswith("s_")})
