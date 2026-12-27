import math, random
from lib_v2scenes import *
from lib_v3scenes import tag, heart, mask_shape
from lib_v3scenes import SCENES as _V3

CX = 960
NAMES10 = ["", "HIDING", "FAKING", "BORROWED", "LOUD", "DOUBT", "PROOF", "NERVOUS ANYWAY", "NO SPOTLIGHT", "SECURE", "QUIET"]
PURPLE = (0.7, 0.55, 1.0)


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


def chair(cr, x, y, a=1.0, flip=1):
    line(cr, x - 40, y - 55, x + 40, y - 55, (0.5, 0.4, 0.32), 12, a)
    line(cr, x - 35 * flip, y - 55, x - 35 * flip, y - 160, (0.5, 0.4, 0.32), 10, a)
    line(cr, x - 30, y - 55, x - 30, y, (0.5, 0.4, 0.32), 8, a); line(cr, x + 30, y - 55, x + 30, y, (0.5, 0.4, 0.32), 8, a)


def bulb(cr, x, y, s=1.0, a=1.0, on=1.0):
    if on > 0: glow(cr, x, y, 120 * s, GOLD, 0.45 * on * a)
    circle(cr, x, y, 34 * s); fillc(cr, mixc(GREY, GOLD, on), a)
    rrect(cr, x - 16 * s, y + 28 * s, 32 * s, 22 * s, 4); fillc(cr, WHITE, 0.8 * a)


def receipt(cr, x, y, s, lines, a=1.0, rot=0.0):
    cr.save(); cr.translate(x, y); cr.rotate(rot); cr.scale(s, s)
    cr.move_to(-110, -140)
    for k in range(12): cr.line_to(-110 + k * 20, -140 + (8 if k % 2 else 0))
    cr.line_to(110, 140)
    for k in range(12): cr.line_to(110 - k * 20, 140 - (8 if k % 2 else 0))
    cr.close_path(); fillc(cr, WHITE, a)
    text(cr, "RECEIPT", 0, -88, 26, DARK, a)
    for i, l in enumerate(lines):
        text(cr, l, 0, -30 + i * 46, fit(cr, l, 26, 190), DARK, a)
    check(cr, 0, 100, 40, 1, GREEN, 9)
    cr.restore()


def mega(cr, x, y, s=1.0, a=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.move_to(0, -18); cr.line_to(70, -50); cr.line_to(70, 50); cr.line_to(0, 18); cr.close_path(); fillc(cr, RED, a)
    rrect(cr, -20, -18, 22, 36, 4); fillc(cr, WHITE, a)
    cr.restore()


def shirt(cr, x, y, s=1.0, col=(0.95, 0.85, 0.3), a=1.0, label="MANILOW"):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.move_to(-40, -60); cr.line_to(-80, -40); cr.line_to(-65, -5); cr.line_to(-45, -15); cr.line_to(-45, 70)
    cr.line_to(45, 70); cr.line_to(45, -15); cr.line_to(65, -5); cr.line_to(80, -40); cr.line_to(40, -60)
    cr.curve_to(20, -40, -20, -40, -40, -60); cr.close_path(); fillc(cr, col, a)
    if label: text(cr, label, 0, 20, 17, DARK, a)
    cr.restore()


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
    name = A["name"]
    font(cr, 100, True); size = 100 if tw(cr, name) < 900 else 100 * 900 / tw(cr, name)
    text(cr, name, mix(180, 260, prog(t, 0.25, 0.5)), 720, size, WHITE, prog(t, 0.25, 0.5), "l")
    rrect(cr, 260, 760, 180 * prog(t, 0.4, 0.5), 10, 5); fillc(cr, GOLD)
    pos = (n - 1) + eio(lin(t, 0.3, 1.2))
    draw_stairs(cr, 1480, 900, 58, 48, n if t > 0.8 else n - 1, pos, t, face="happy" if t > 1.2 else "neutral")



# ------------------------------------------------------------ hook
def s_meeting_silent(cr, t, d, A, C):
    ph = A["phase"]
    table(cr, CX, 720, 1100)
    xs = [560, 820, 1100, 1360]
    for i, x in enumerate(xs):
        chair(cr, x, 860, 0.6)
    # whiteboard
    board(cr, CX, 300, 640, 220, "Q4 PLAN?")
    # YOU (seat 1)
    you_x = xs[0]
    hx, hy = person(cr, you_x, 790, 1.05, sit=True, face="sad" if ph == 2 and t > 0.4 * d else "neutral", ra=-60, re=-110)
    tag(cr, you_x, 930 - 20, "YOU", GOLD, DARK, 30, prog(t, 0.05))
    if ph == 1:
        f = prog(t, 0.2 * d)
        thought(cr, you_x + 40, hy - 190, 300, 120, hx + 10, hy - 50, f)
        bulb(cr, you_x + 40, hy - 196, 0.9, f, 0.6 + 0.4 * math.sin(t * 4))
        # clock ticking
        clock_face(cr, 1560, 280, 70, 9 + lin(t, 0, d) * 0.1)
        text(cr, "5 MINUTES...", 1560, 400, 30, GREY, prog(t, 0.4 * d))
        lip = prog(t, 0.6 * d)
        if lip > 0:
            line(cr, hx - 14, hy + 11, hx + 14, hy + 11, RED, 6, lip)
    else:
        heads = []
        for i, x in enumerate(xs[1:]):
            spk = i == 1
            k = 0.45 * d
            fc = "happy" if (t > k or spk) else "neutral"
            px, py = person(cr, x, 790, 1.05, sit=True, face=fc, ra=-140 if spk else -60, re=-165 if spk else -110)
            heads.append((px, py))
            if t > k and not spk:
                check(cr, px + 55, py - 45, 30, prog(t, k + i * 0.15), GREEN, 7)
        sx, sy = heads[1]
        f = popin(t, 0.1 * d)
        if f > 0:
            with pop(cr, xs[2] + 40, sy - 160, f):
                mini_bubble(cr, xs[2] + 40, sy - 160, "WHAT IF WE...", GOLD, DARK, 34, tail=(sx, sy - 50))
        bulb(cr, xs[2] + 230, sy - 175, 0.7, prog(t, 0.15 * d), 1)
        with pop(cr, CX, 520, popin(t, 0.6 * d)):
            tag(cr, CX, 520, "YOUR IDEA. THEIR CREDIT.", RED, WHITE, 40)


def s_loud_vs_quiet(cr, t, d, A, C):
    # loud guy on a stage with megaphone, quiet calm person on top of stairs
    ground(cr, 880, 0, W, 0.2)
    hx, hy = person(cr, 520, 880, 1.25, face="happy", ra=-110, re=-100, la=40)
    mega(cr, hx + 70, hy + 10, 1.0)
    for i in range(3):
        f = (t * 1.6 + i / 3) % 1
        cr.new_path(); cr.arc(hx + 140, hy + 10, 40 + 160 * f, -0.6, 0.6); strokec(cr, RED, 6, 0.7 * (1 - f))
    tag(cr, 520, 300, "LOUDEST", RED, WHITE, 40, prog(t, 0.1 * d))
    # mini stairs on right
    sw, sh = 60, 52
    k = 0.45 * d
    f = prog(t, k, 0.6)
    for n in range(1, 11):
        x = 1120 + (n - 1) * sw; y = 900 - n * sh
        cr.rectangle(x + 2, y, sw - 4, 900 - y); fillc(cr, GOLD if n == 10 else WHITE, (0.9 if n == 10 else 0.07) * f)
    tx, ty = 1120 + 9 * sw + sw / 2, 900 - 10 * sh
    glow(cr, tx, ty - 60, 160, GOLD, 0.35 * f)
    person(cr, tx, ty, 0.62, face="happy", a=f, la=10, ra=-10)
    tag(cr, 1400, 280, "LEVEL 10: QUIETER", GOLD, DARK, 36, prog(t, k + 0.4))
    cross(cr, 520, 420, 50, prog(t, 0.7 * d, 0.5), RED)


# ------------------------------------------------------------ L1 hiding
def s_restaurant(cr, t, d, A, C):
    table(cr, 760, 760, 420)
    hx, hy = person(cr, 640, 880, 1.1, sit=True, face="strain" if t < 0.55 * d else "shock", ra=-70, re=-120)
    # rehearsal bubble
    tt = seq(t, d, 3, 0.05, 0.3)
    for i in range(3):
        f = popin(t, tt[i])
        if f > 0 and t < 0.55 * d:
            with pop(cr, 560, 250 + i * 95, f):
                mini_bubble(cr, 560, 250 + i * 95, f"\"ONE BURGER, PLEASE\" ({i + 1})", PANEL, WHITE, 28)
    # waiter
    k = 0.45 * d
    u = eio(lin(t, 0.3 * d, k))
    wx = mix(1700, 1180, u)
    wxh, wyh = person(cr, wx, 880, 1.15, face="happy", **(walk_pose(t, 7, 18) if 0 < u < 1 else {"ra": -100, "re": -160}))
    rrect(cr, wx + 40, wyh + 40, 90, 12, 6); fillc(cr, WHITE)  # tray
    if t > k:
        with pop(cr, wx, wyh - 130, popin(t, k)):
            mini_bubble(cr, wx, wyh - 130, "ENJOY YOUR MEAL!", GOLD, DARK, 32, tail=(wxh - 10, wyh - 50))
    k2 = 0.62 * d
    if t > k2:
        with pop(cr, hx + 40, hy - 160, popin(t, k2)):
            mini_bubble(cr, hx + 40, hy - 160, "YOU TOO!", RED, WHITE, 40, tail=(hx + 10, hy - 50))
        for i in range(3):
            line(cr, hx - 60 + i * 20, hy - 70, hx - 66 + i * 20, hy - 90, RED, 4, prog(t, k2 + 0.3))


def s_avoid_list(cr, t, d, A, C):
    hx, hy = person(cr, 1500, 880, 1.3, face="sad", la=-20, ra=20, lean=6)
    # hiding behind a wall
    rrect(cr, 1380, 640, 240, 260, 10); fillc(cr, (0.22, 0.24, 0.32))
    for r in range(4):
        for c in range(3):
            rrect(cr, 1385 + c * 80 + (40 if r % 2 else 0) - (40 if r % 2 and c == 2 else 0), 645 + r * 64, 74, 58, 4); strokec(cr, WHITE, 2, 0.15)
    board(cr, 720, 500, 900, 560, "THINGS YOU DON'T DO")
    tt = seq(t, d, len(A["items"]), 0.12, 0.6)
    for i, it in enumerate(A["items"]):
        f = popin(t, tt[i])
        if f <= 0: continue
        y = 380 + i * 130
        with pop(cr, 720, y, f):
            rrect(cr, 330, y - 50, 780, 100, 18); fillc(cr, (0.16, 0.18, 0.27))
            text(cr, it, 400, y + 14, 44, WHITE, 1, "l")
            cross(cr, 1040, y, 26, prog(t, tt[i] + 0.3), RED, 9)
    tag(cr, 720, 850, "SO NOBODY CAN JUDGE YOU", TEAL, DARK, 36, prog(t, 0.72 * d))


def s_avoid_loop(cr, t, d, A, C):
    cx, cy, R = 760, 520, 250
    steps = [("AVOID", GREY), ("RELIEF", GREEN), ("FEAR GROWS", RED)]
    tt = seq(t, d, 3, 0.12, 0.5)
    rot = t * 0.5
    cr.new_path(); cr.arc(cx, cy, R, 0, 2 * math.pi); strokec(cr, WHITE, 4, 0.15)
    # moving dot on loop
    an = rot * 2
    circle(cr, cx + math.cos(an) * R, cy + math.sin(an) * R, 14); fillc(cr, GOLD, prog(t, 0.6 * d))
    for i, (s, col) in enumerate(steps):
        a = -math.pi / 2 + i * 2 * math.pi / 3
        x, y = cx + math.cos(a) * R, cy + math.sin(a) * R
        f = popin(t, tt[i])
        if f > 0:
            with pop(cr, x, y, f): tag(cr, x, y, s, col, DARK if col != RED else WHITE, 40)
        a2 = a + 2 * math.pi / 3 * 0.55
        g = prog(t, tt[i] + 0.3)
        if g > 0 and i < 3:
            ax, ay = cx + math.cos(a2) * R, cy + math.sin(a2) * R
            circle(cr, ax, ay, 10); fillc(cr, WHITE, 0.5 * g)
    # fear monster growing
    k = 0.55 * d
    gr = 0.6 + 0.8 * eio(lin(t, k, d))
    cr.save(); cr.translate(1500, 560); cr.scale(gr, gr)
    circle(cr, 0, 0, 110); fillc(cr, RED, 0.85 * prog(t, k))
    circle(cr, -36, -20, 16); fillc(cr, DARK, prog(t, k)); circle(cr, 36, -20, 16); fillc(cr, DARK, prog(t, k))
    cr.move_to(-50, 40)
    for j in range(6): cr.line_to(-50 + j * 20, 40 + (16 if j % 2 else 0))
    strokec(cr, DARK, 6, prog(t, k))
    cr.restore()
    text(cr, "NEXT TIME", 1500, 860, 40, RED, prog(t, k + 0.3))


def s_voicemail(cr, t, d, A, C):
    text(cr, "YOU'RE HERE IF...", CX, 200, 40, GREY, prog(t, 0))
    buzz = 6 * math.sin(t * 50) if t < 0.6 * d else 0
    phone(cr, 760, 540, 1.9, buzz=buzz, glow_a=0.5 if t < 0.6 * d else 0)
    # incoming call overlay
    rrect(cr, 760 - 95 + buzz, 400, 190, 90, 14); fillc(cr, GREEN if t < 0.6 * d else GREY)
    text(cr, "CALLING" if t < 0.6 * d else "MISSED", 760 + buzz, 458, 30, DARK)
    hx, hy = person(cr, 1350, 880, 1.3, face="strain", la=-10, ra=40, re=60)
    k = 0.6 * d
    if t > k:
        with pop(cr, 760, 760, popin(t, k)):
            tag(cr, 760, 790, "VOICEMAIL", RED, WHITE, 40)
        tag(cr, 1350, 330, "PHEW.", GREY, DARK, 36, prog(t, k + 0.4))


# ------------------------------------------------------------ L2 faking
def s_fake_mask(cr, t, d, A, C):
    tag(cr, CX, 190, "FAKE IT TILL YOU MAKE IT", GOLD, DARK, 44, prog(t, 0.05))
    hx, hy = person(cr, CX, 880, 1.6, face="sad", la=60, ra=-60, le=110, re=-110)
    # big grin mask over face
    f = prog(t, 0.25 * d)
    mask_shape(cr, hx, hy, 1.1 * f + 0.0001, WHITE, f)
    tt = seq(t, d, 3, 0.35, 0.75)
    words = [("STAND TALL", 520), ("TALK LOUD", 1400), ("HA HA HA!", 960)]
    for i, (w, x) in enumerate(words):
        g = popin(t, tt[i])
        if g > 0:
            y = 420 if i < 2 else 300
            with pop(cr, x, y, g): tag(cr, x, y, w, PANEL if i < 2 else RED, WHITE, 38)
    # sweat drops
    for i in range(2):
        u = (t * 0.9 + i * 0.5) % 1
        circle(cr, hx + 52 + i * 12, hy - 20 + u * 60, 7); fillc(cr, BLUE, 0.8 * (1 - u) * prog(t, 0.5 * d))


def s_power_pose(cr, t, d, A, C):
    ph = A["phase"]
    hx, hy = person(cr, 520, 880, 1.6, face="happy", la=45, ra=-45, le=-50, re=50, ll=22, rl=-22)
    # cape
    cr.move_to(hx - 30, hy + 50); cr.line_to(hx - 90 - 10 * math.sin(t * 3), hy + 220); cr.line_to(hx + 90, hy + 220); cr.line_to(hx + 30, hy + 50); cr.close_path()
    fillc(cr, RED, 0.5)
    tag(cr, 520, 230, "2 MINUTES", GOLD, DARK, 40, prog(t, 0.05))
    if ph == 1:
        f = popin(t, 0.35 * d)
        with pop(cr, 1320, 450, f):
            panel(cr, 1320, 450, 700, 380)
            text(cr, "EARLY CLAIM (2010)", 1320, 330, 36, GOLD)
            text(cr, "HORMONES", 1150, 450, 40, WHITE); arrow(cr, 1330, 470, 1330, 400, GREEN, 8)
            text(cr, "CHANGE?", 1150, 520, 40, WHITE)
            text(cr, "?", 1480, 500, 120, GOLD)
    else:
        panel(cr, 1320, 450, 760, 520)
        text(cr, "LARGER STUDY (2015)", 1320, 260, 36, GOLD)
        rows = [("HORMONES", False), ("BEHAVIOR", False), ("FEEL POWERFUL", True)]
        tt = seq(t, d, 3, 0.1, 0.5)
        for i, (r, ok) in enumerate(rows):
            g = prog(t, tt[i])
            y = 360 + i * 110
            text(cr, r, 1000, y + 14, 40, WHITE, g, "l")
            if ok:
                check(cr, 1580, y, 34, prog(t, tt[i] + 0.2), GREEN, 9)
                text(cr, "A BIT", 1500, y + 60, 26, GREEN, g)
            else:
                cross(cr, 1580, y, 26, prog(t, tt[i] + 0.2), RED, 9)
        tag(cr, 1320, 800, "NO NEW SKILLS", RED, WHITE, 34, prog(t, 0.75 * d))


def s_costume(cr, t, d, A, C):
    hx, hy = person(cr, 760, 880, 1.6, face="happy" if t < 0.5 * d else "shock", la=30, ra=-30)
    # suit costume with zipper
    rrect(cr, hx - 52, hy + 40, 104, 150, 16); fillc(cr, (0.25, 0.3, 0.5), 0.9)
    line(cr, hx, hy + 44, hx, hy + 186, GOLD, 4)
    tag(cr, hx, hy - 150, "EXPERT", GOLD, DARK, 34, prog(t, 0.1))
    px, py = person(cr, 1380, 880, 1.3, face="neutral", ra=-130, re=-160)
    k = 0.45 * d
    f = popin(t, k)
    if f > 0:
        with pop(cr, 1380, 330, f):
            mini_bubble(cr, 1380, 330, "WAIT... HOW EXACTLY?", PANEL, WHITE, 36, tail=(px, py - 50))
    if t > 0.65 * d:
        g = prog(t, 0.65 * d, 0.5)
        # zipper opens / costume falls
        cr.save(); cr.translate(0, 120 * g)
        rrect(cr, hx - 120, hy + 160, 240, 40, 10); fillc(cr, (0.25, 0.3, 0.5), 1 - g * 0.3)
        cr.restore()
        for i in range(3):
            line(cr, hx - 70 + i * 30, hy - 70, hx - 78 + i * 30, hy - 96, RED, 5, g)


def s_drained(cr, t, d, A, C):
    text(cr, "YOU'RE HERE IF...", CX, 190, 40, GREY, prog(t, 0))
    k = 0.45 * d
    # party left: performing; home right: collapse
    if t < k:
        for i in range(5):
            c = [GOLD, TEAL, RED, BLUE, GREEN][i]
            circle(cr, 300 + i * 260, 300 + 30 * math.sin(t * 3 + i), 18); fillc(cr, c, 0.7)
        person(cr, 700, 880, 1.2, face="happy", **run_pose(t, 6)); person(cr, 1050, 880, 1.1, face="happy", ra=-150)
        person(cr, 1300, 880, 1.1, face="happy", la=150)
        tag(cr, 700, 400, "PERFORMING", RED, WHITE, 36, prog(t, 0.15 * d))
        lvl = mix(0.9, 0.35, lin(t, 0, k))
    else:
        house(cr, 520, 880, 1.6, lit=1)
        hx, hy = person(cr, 1050, 880, 1.2, sit=True, face="tired", la=-40, ra=40, lean=-18)
        rrect(cr, 900, 820, 320, 60, 20); fillc(cr, (0.35, 0.3, 0.45))  # couch
        lvl = mix(0.35, 0.04, lin(t, k, k + 1.2))
        tag(cr, 1050, 420, "EXHAUSTED", GREY, DARK, 38, prog(t, k))
    battery(cr, 1600, 300, 220, 100, lvl)
    text(cr, "SOCIAL BATTERY", 1600, 400, 28, WHITE)


# ------------------------------------------------------------ L3 borrowed
def s_likes_meter(cr, t, d, A, C):
    hx, hy = person(cr, 420, 880, 1.4, face="happy" if t > 0.5 * d else "neutral", ra=-70, re=-130)
    phone(cr, hx + 90, hy + 70, 0.8)
    items = [("NICE WORK!", GOLD), ("A+", GREEN), ("50 LIKES", RED)]
    tt = seq(t, d, 3, 0.2, 0.62)
    for i, (s, col) in enumerate(items):
        f = popin(t, tt[i])
        if f > 0:
            x, y = 900 + i * 260, 300 + (i % 2) * 70
            with pop(cr, x, y, f): tag(cr, x, y, s, col, DARK, 40)
    lvl = 0.1 + 0.85 * eio(lin(t, 0.2 * d, 0.75 * d))
    # confidence meter
    rrect(cr, 900, 560, 700, 60, 30); fillc(cr, WHITE, 0.08)
    rrect(cr, 900, 560, 700 * lvl, 60, 30); fillc(cr, GOLD)
    text(cr, "CONFIDENCE", 900, 530, 34, WHITE, 1, "l")
    arrow(cr, 1250, 760, 1250, 650, GREY, 6, prog(t, 0.7 * d))
    text(cr, "GIVEN BY OTHERS", 1250, 820, 36, GREY, prog(t, 0.7 * d))


def s_praise_plug(cr, t, d, A, C):
    k = 0.55 * d
    plugged = t < k
    lvl = 0.85 if plugged else mix(0.85, 0.03, eio(lin(t, k, k + 1.1)))
    with pop(cr, 900, 440, popin(t, 0.05)):
        battery(cr, 900, 440, 560, 230, lvl)
        text(cr, f"{int(lvl * 100)}%", 900, 465, 80, WHITE if lvl > 0.25 else RED)
    text(cr, "YOUR CONFIDENCE", 900, 650, 40, WHITE)
    # cable + plug labelled PRAISE
    off = 0 if plugged else 260 * eo(lin(t, k, k + 0.5))
    px = 1240 + off
    cr.new_path(); cr.move_to(px + 60, 440); cr.curve_to(px + 200, 440, px + 260, 700, 1700, 820); strokec(cr, WHITE, 8, 0.6)
    rrect(cr, px, 410, 70, 60, 8); fillc(cr, GOLD)
    tag(cr, 1600, 300, "PRAISE", GOLD, DARK, 40)
    if plugged:
        lightning(cr, 900, 300, 1.4, GOLD, 0.6 + 0.4 * math.sin(t * 6))
    else:
        text(cr, "PRAISE STOPS", 900, 820, 44, RED, prog(t, k))


def s_fuel_only(cr, t, d, A, C):
    # car with one fuel tank labelled PRAISE
    tag(cr, CX, 190, "PRAISE FEELS GOOD TO EVERYONE", GREEN, DARK, 38, prog(t, 0.05))
    k = 0.45 * d
    cars = [("PRAISE", GOLD)] if t < k else [("PRAISE", GOLD)]
    # gauge
    gx, gy = 640, 600
    cr.new_path(); cr.arc(gx, gy, 200, math.pi, 2 * math.pi); strokec(cr, WHITE, 10, 0.4)
    lvl = 1 - 0.95 * eio(lin(t, k, d * 0.9))
    an = math.pi + lvl * math.pi
    line(cr, gx, gy, gx + math.cos(an) * 170, gy + math.sin(an) * 170, RED if lvl < 0.3 else GOLD, 10)
    circle(cr, gx, gy, 18); fillc(cr, WHITE)
    text(cr, "E", gx - 200, gy + 50, 40, RED); text(cr, "F", gx + 200, gy + 50, 40, GREEN)
    text(cr, "ONLY FUEL: PRAISE", gx, gy + 140, 40, GOLD, prog(t, 0.2 * d))
    # stalled figure
    hx, hy = person(cr, 1400, 880, 1.3, face="sad" if lvl < 0.4 else "neutral", la=-20, ra=20)
    if t > k:
        with pop(cr, 1400, 380, popin(t, k + 0.5)):
            tag(cr, 1400, 380, "THE PROBLEM", RED, WHITE, 40)


def s_one_bad_comment(cr, t, d, A, C):
    # grid of 100 green hearts, one red X comment
    tt = lin(t, 0.05 * d, 0.45 * d)
    n = int(tt * 100)
    for i in range(100):
        if i >= n: break
        x = 300 + (i % 20) * 50; y = 260 + (i // 20) * 56
        heart(cr, x, y, 16, GREEN, 0.85)
    text(cr, "100 KIND COMMENTS", 775, 590, 40, GREEN, prog(t, 0.3 * d))
    k = 0.5 * d
    f = popin(t, k)
    if f > 0:
        with pop(cr, 1520, 380, f):
            panel(cr, 1520, 380, 420, 160, (0.25, 0.08, 0.1), RED)
            text(cr, "1 BAD COMMENT", 1520, 360, 34, RED); text(cr, "\"meh.\"", 1520, 420, 36, WHITE)
    hx, hy = person(cr, 1520, 900, 1.1, face="sad", la=-10, ra=10, lean=10)
    cloud(cr, hx, hy - 120, 0.7, GREY, 0.8 * prog(t, k + 0.4))
    for i in range(4):
        u = (t * 1.5 + i * 0.25) % 1
        line(cr, hx - 40 + i * 25, hy - 90 + u * 50, hx - 44 + i * 25, hy - 74 + u * 50, BLUE, 4, prog(t, k + 0.4) * (1 - u))
    tag(cr, 775, 790, "WHOLE DAY RUINED", RED, WHITE, 38, prog(t, 0.75 * d))


def s_story_views(cr, t, d, A, C):
    text(cr, "YOU'RE HERE IF...", CX, 190, 40, GREY, prog(t, 0))
    hx, hy = person(cr, 520, 880, 1.4, face="neutral", ra=-70, re=-140)
    phone(cr, hx + 100, hy + 40, 1.0, glow_a=0.6)
    with pop(cr, 1200, 470, popin(t, 0.15 * d)):
        panel(cr, 1200, 470, 620, 360)
        text(cr, "VIEWED BY", 1200, 340, 36, GOLD)
        for i in range(5):
            circle(cr, 990 + i * 105, 450, 38); fillc(cr, [GOLD, TEAL, RED, BLUE, GREEN][i], 0.8)
        text(cr, "238 VIEWS", 1200, 590, 40, WHITE)
    k = 0.6 * d
    f = popin(t, k)
    if f > 0:
        with pop(cr, 1200, 790, f):
            tag(cr, 1200, 790, "HOW DO I FEEL?  (LATER...)", PANEL, GREY, 34)


# ------------------------------------------------------------ L4 loud
def s_too_sure(cr, t, d, A, C):
    lvl = eio(lin(t, 0.1 * d, 0.7 * d)) * 1.25
    hx, hy = person(cr, 560, 880, 1.6, face="happy", la=45, ra=-45, le=-50, re=50)
    # meter that overflows
    x0, y0 = 1100, 300
    rrect(cr, x0, y0, 120, 500, 20); strokec(cr, WHITE, 6, 0.6)
    h = min(1.0, lvl) * 480
    rrect(cr, x0 + 10, y0 + 490 - h, 100, h, 14); fillc(cr, GOLD if lvl <= 1 else RED)
    text(cr, "SURE", x0 + 60, y0 + 560, 36, WHITE)
    if lvl > 1:
        g = (lvl - 1) / 0.25
        for i in range(5):
            u = (t * 1.3 + i * 0.2) % 1
            circle(cr, x0 + 20 + i * 20, y0 - 20 - u * 80, 10); fillc(cr, RED, g * (1 - u))
        with pop(cr, 1500, 420, popin(t, 0.75 * d)):
            tag(cr, 1500, 420, "A LITTLE TOO SURE", RED, WHITE, 40)


def s_dinner_expert(cr, t, d, A, C):
    k = 0.3 * d
    if t < k:
        hx, hy = person(cr, CX, 880, 1.5, sit=True, face="happy", ra=-60, re=-120)
        laptop(cr, CX + 120, 760, 1.2, glow_a=1)
        tag(cr, CX, 300, "1 VIDEO: \"INVESTING 101\"", PANEL, WHITE, 40, prog(t, 0.05))
        return
    table(cr, CX, 760, 1100)
    # food
    for i, x in enumerate([600, 800, 1120, 1320]):
        cr.save(); cr.translate(x, 735); cr.scale(1, 0.3); circle(cr, 0, 0, 60); fillc(cr, WHITE); cr.restore()
    fam = [(560, "neutral"), (760, "tired"), (1160, "neutral"), (1360, "tired")]
    for x, fc in fam:
        person(cr, x, 880, 0.95, sit=True, face=fc, look=1 if x < CX else -1)
    hx, hy = person(cr, CX, 880, 1.2, face="happy", ra=-150, re=-110, la=60)
    # chart he's drawing in air
    f = prog(t, k + 0.3)
    cr.new_path(); pts = [(1180, 400), (1260, 340), (1330, 380), (1420, 250), (1500, 300), (1580, 180)]
    for j, p in enumerate(pts):
        if j / 5 <= f: (cr.move_to if j == 0 else cr.line_to)(*p)
    strokec(cr, GREEN, 8)
    with pop(cr, 700, 260, popin(t, k + 0.2)):
        mini_bubble(cr, 700, 260, "LET ME EXPLAIN THE MARKET...", GOLD, DARK, 34, tail=(hx - 30, hy - 50))


def s_dk_chart(cr, t, d, A, C):
    tag(cr, CX, 180, "KRUGER & DUNNING, 1999", GOLD, DARK, 40, prog(t, 0.05))
    x0, y0, w, h = 520, 820, 900, 520
    line(cr, x0, y0, x0 + w, y0, WHITE, 4, 0.6); line(cr, x0, y0, x0, y0 - h, WHITE, 4, 0.6)
    text(cr, "PERCENTILE", x0 - 30, y0 - h - 20, 28, GREY, 1, "l")
    for v in (0, 50, 100):
        y = y0 - h * v / 100
        line(cr, x0, y, x0 + w, y, WHITE, 1, 0.12); text(cr, str(v), x0 - 20, y + 10, 26, GREY, 1, "r")
    bars = [(12, "ACTUAL SCORE", RED, 0.25 * d), (62, "THEIR GUESS", GOLD, 0.55 * d)]
    for i, (v, lab, col, t0) in enumerate(bars):
        f = eio(lin(t, t0, t0 + 0.8))
        bx = x0 + 180 + i * 360
        hh = h * v / 100 * f
        rrect(cr, bx - 90, y0 - hh, 180, hh, 10); fillc(cr, col)
        if f > 0:
            text(cr, f"{int(v * f)}th" if v == 12 else f"{int(v * f)}nd", bx, y0 - hh - 20, 52, col)
        text(cr, lab, bx, y0 + 50, 32, WHITE, prog(t, t0))
    text(cr, "LOWEST SCORERS", 1500, 330, 30, GREY, prog(t, 0.15 * d))
    text(cr, "logic · grammar", 1500, 380, 28, GREY, prog(t, 0.15 * d))
    if t > 0.8 * d:
        arrow(cr, x0 + 280, y0 - 160, x0 + 450, y0 - 300, GOLD, 7, prog(t, 0.8 * d))


def s_mirror_loud(cr, t, d, A, C):
    tag(cr, CX, 190, "RESEARCHERS STILL DEBATE THE SIZE", PANEL, GREY, 34, prog(t, 0.05))
    # loud person left, mirror right showing YOU
    hx, hy = person(cr, 560, 880, 1.4, face="happy", ra=-110, re=-100)
    mega(cr, hx + 60, hy + 10, 0.9)
    rrect(cr, 1150, 300, 420, 600, 200); fillc(cr, (0.2, 0.28, 0.4), 0.6); rrect(cr, 1150, 300, 420, 600, 200); strokec(cr, GOLD, 8)
    f = prog(t, 0.55 * d, 0.6)
    person(cr, 1360, 860, 1.2, face="happy", la=110, le=100, a=0.5 + 0.5 * f)
    mega(cr, 1300, 640, 0.8, 0.5 * f)
    with pop(cr, 1360, 260, popin(t, 0.6 * d)):
        tag(cr, 1360, 260, "...ALSO YOU?", GOLD, DARK, 40)


# ------------------------------------------------------------ L5 doubt
def s_confidence_dip(cr, t, d, A, C):
    x0, y0, w, h = 380, 820, 1160, 520
    line(cr, x0, y0, x0 + w, y0, WHITE, 4, 0.6); line(cr, x0, y0, x0, y0 - h, WHITE, 4, 0.6)
    text(cr, "KNOWLEDGE →", x0 + w, y0 + 50, 32, GREY, 1, "r")
    text(cr, "↑ CONFIDENCE", x0 + w, y0 - h - 20, 32, GREY, 1, "r")
    f = eio(lin(t, 0.1 * d, 0.75 * d))
    cr.new_path()
    pts = []
    for k in range(101):
        u = k / 100
        y = 0.85 * math.exp(-((u - 0.15) / 0.09) ** 2) + 0.1 + 0.7 * clamp((u - 0.35) / 0.65) ** 1.2 - 0.05 * math.exp(-((u - 0.38) / 0.08) ** 2)
        pts.append((x0 + u * w, y0 - y * h))
    for j, p in enumerate(pts):
        if j / 100 <= f: (cr.move_to if j == 0 else cr.line_to)(*p)
    strokec(cr, GOLD, 8)
    labs = [(0.15, "LEVEL 4: LOUD", RED, -60), (0.38, "LEVEL 5: DOUBT", TEAL, 90)]
    for u, s, col, dy in labs:
        if f > u:
            i = int(u * 100); x, y = pts[i]
            circle(cr, x, y, 14); fillc(cr, col)
            tag(cr, x + 40, y + dy, s, col, DARK if col == TEAL else WHITE, 30, prog(t, d * (0.1 + 0.65 * u) + 0.2))
    if f > 0.4:
        i = int(min(f, 1) * 100); x, y = pts[i]
        hx, hy = person(cr, x, y, 0.5, face="sad" if f < 0.7 else "neutral", **walk_pose(t, 6, 18))


def s_impostor_desk(cr, t, d, A, C):
    tag(cr, 400, 200, "NEW JOB", GREEN, DARK, 40, prog(t, 0.05))
    hx, hy = person(cr, 900, 880, 1.4, sit=True, face="strain", ra=-60, re=-120)
    laptop(cr, 1060, 760, 1.2)
    rrect(cr, 760, 760, 480, 18, 6); fillc(cr, (0.55, 0.42, 0.32))
    # name badge
    rrect(cr, hx - 30, hy + 60, 60, 40, 6); fillc(cr, WHITE)
    # coworkers peeking
    for i, x in enumerate([1450, 1650]):
        person(cr, x, 880, 1.0, face="neutral", look=-1)
    f = prog(t, 0.3 * d)
    thought(cr, 760, 320, 720, 170, hx - 20, hy - 50, f)
    text(cr, "THEY'LL FIND OUT", 760, 310, 40, WHITE, f)
    text(cr, "I DON'T BELONG HERE", 760, 365, 40, RED, f)
    k = 0.6 * d
    for i, dd in enumerate(["MON", "TUE", "WED"]):
        g = popin(t, k + i * 0.35)
        if g > 0:
            with pop(cr, 1450 + i * 150, 300, g): tag(cr, 1450 + i * 150, 300, dd, PANEL, WHITE, 30)


def s_impostor_stat(cr, t, d, A, C):
    with pop(cr, CX, 260, popin(t, 0.05)):
        panel(cr, CX, 260, 1100, 190)
        text(cr, "THE IMPOSTOR PHENOMENON", CX, 240, 48, GOLD)
        text(cr, "Clance & Imes · 1978", CX, 300, 34, WHITE)
    k = 0.45 * d
    v = 82 * eio(lin(t, k, k + 1.2))
    # 10x10 people icons
    for i in range(100):
        x = 380 + (i % 20) * 42; y = 480 + (i // 20) * 72
        on = i < int(v)
        circle(cr, x, y, 12); fillc(cr, TEAL if on else WHITE, 0.9 if on else 0.15)
        rrect(cr, x - 12, y + 14, 24, 30, 8); fillc(cr, TEAL if on else WHITE, 0.9 if on else 0.15)
    text(cr, f"UP TO {int(v)}%", 1560, 640, 70, TEAL, prog(t, k))
    text(cr, "DEPENDING ON THE STUDY", 1560, 700, 26, GREY, prog(t, k + 0.4))


def s_feels_vs_is(cr, t, d, A, C):
    # two columns: level 4 feels great, level 5 feels bad; but 5 is higher on the stairs
    sw, sh = 110, 60
    x0, gy = 560, 880
    for n in range(1, 8):
        x = x0 + (n - 1) * sw; y = gy - n * sh
        cr.rectangle(x + 3, y, sw - 6, gy - y); fillc(cr, GOLD if n in (4, 5) else WHITE, 0.55 if n in (4, 5) else 0.06)
        text(cr, str(n), x + sw / 2, y + 36, 26, DARK if n in (4, 5) else WHITE, 0.9)
    x4 = x0 + 3 * sw + sw / 2; x5 = x0 + 4 * sw + sw / 2
    person(cr, x4, gy - 4 * sh, 0.75, face="happy", la=150, ra=-150)
    person(cr, x5, gy - 5 * sh, 0.75, face="sad")
    f1 = popin(t, 0.15 * d)
    if f1 > 0:
        with pop(cr, 520, 330, f1): tag(cr, 520, 330, "FEELS GREAT", GREEN, DARK, 36)
        line(cr, 600, 370, x4 - 20, gy - 4 * sh - 160, GREEN, 4, 0.6)
    f2 = popin(t, 0.35 * d)
    if f2 > 0:
        with pop(cr, 1440, 330, f2): tag(cr, 1440, 330, "FEELS WORSE", RED, WHITE, 36)
        line(cr, 1360, 370, x5 + 30, gy - 5 * sh - 160, RED, 4, 0.6)
    k = 0.6 * d
    g = popin(t, k)
    if g > 0:
        with pop(cr, 1440, 470, g): tag(cr, 1440, 470, "BUT IT'S HIGHER", GOLD, DARK, 40)
        arrow(cr, 1300, 700, 1300, 560, GOLD, 8, prog(t, k))


# ------------------------------------------------------------ L6 proof
def s_evidence_jar(cr, t, d, A, C):
    hx, hy = person(cr, 520, 880, 1.4, face="happy", ra=-120, re=-150)
    # jar
    jx, jy = 1250, 520
    rrect(cr, jx - 190, jy - 230, 380, 470, 50); fillc(cr, (0.6, 0.8, 1.0), 0.12); rrect(cr, jx - 190, jy - 230, 380, 470, 50); strokec(cr, WHITE, 5, 0.6)
    rrect(cr, jx - 150, jy - 270, 300, 50, 12); fillc(cr, GOLD)
    text(cr, "EVIDENCE", jx, jy + 320, 44, GOLD)
    n = int(lin(t, 0.2 * d, 0.85 * d) * 14)
    for i in range(n):
        x = jx - 130 + (i % 4) * 85 + (20 if (i // 4) % 2 else 0)
        y = jy + 190 - (i // 4) * 80
        star(cr, x, y, 34, GOLD)
    # falling star
    u = (t * 1.2) % 1
    if 0.2 * d < t < 0.85 * d:
        star(cr, mix(hx + 60, jx, u), mix(hy - 100, jy - 260, u) - 120 * math.sin(math.pi * u), 30, GOLD)
    cross(cr, 520, 300, 0, 0)
    tag(cr, 520, 300, "WAITING TO FEEL IT", PANEL, GREY, 30, prog(t, 0.05))
    line(cr, 340, 300, mix(340, 700, prog(t, 0.2 * d, 0.5)), 300, RED, 6)


def s_bandura(cr, t, d, A, C):
    with pop(cr, CX, 230, popin(t, 0.05)):
        panel(cr, CX, 230, 1000, 170)
        text(cr, "SELF-EFFICACY", CX, 220, 56, GOLD)
        text(cr, "Albert Bandura · \"I can do this\"", CX, 280, 32, WHITE)
    srcs = [("DOING IT", 1.0), ("WATCHING OTHERS", 0.55), ("ENCOURAGEMENT", 0.45), ("HOW YOUR BODY FEELS", 0.4)]
    tt = seq(t, d, 4, 0.3, 0.6)
    for i, (s, v) in enumerate(srcs):
        f = prog(t, tt[i], 0.7)
        y = 420 + i * 110
        bar(cr, 760, y, 760 * f * v / 1.0 + 0.001, 50, 1, GOLD if i == 0 else GREY)
        text(cr, s, 730, y + 38, 34, GOLD if i == 0 else WHITE, f, "r")
    k = 0.75 * d
    if t > k:
        with pop(cr, 1640, 445, popin(t, k)):
            star(cr, 1640, 445, 50, GOLD)
        tag(cr, 1350, 880, "MOST POWERFUL: DOING IT", GOLD, DARK, 34, prog(t, k))


def s_small_wins(cr, t, d, A, C):
    items = [("WATCHING", "helps", GREY), ("ENCOURAGEMENT", "helps", GREY), ("YOUR OWN WINS", "convince", GOLD)]
    tt = seq(t, d, 3, 0.05, 0.55)
    for i, (a, b, col) in enumerate(items):
        f = popin(t, tt[i])
        if f <= 0: continue
        x = 420 + i * 540
        with pop(cr, x, 420, f):
            panel(cr, x, 420, 460, 300, PANEL, col)
            text(cr, a, x, 380, fit(cr, a, 42, 420), col)
            text(cr, b, x, 440, 40, WHITE)
            if i == 0:
                person(cr, x - 60, 550, 0.4, face="happy"); person(cr, x + 60, 550, 0.4, face="happy", ra=-140, re=-165)
            elif i == 1:
                tag(cr, x, 525, "YOU GOT THIS!", TEAL, DARK, 26)
            else:
                for j in range(5):
                    star(cr, x - 120 + j * 60, 530, 22, GOLD)
    k = 0.65 * d
    sw = 140
    for n in range(4):
        cr.rectangle(560 + n * sw, 900 - (n + 1) * 40, sw - 6, (n + 1) * 40); fillc(cr, GOLD, 0.35 * prog(t, k))
    pos = eio(lin(t, k, d)) * 3
    person(cr, 560 + pos * sw + sw / 2, 900 - (math.floor(pos) + 1) * 40, 0.55, face="happy", a=prog(t, k))


def s_receipts(cr, t, d, A, C):
    rs = [["1 PUSH-UP", "DONE"], ["1 HARD TALK", "DONE"], ["1 MESSAGE", "SENT"]]
    tt = seq(t, d, 3, 0.05, 0.45)
    for i, l in enumerate(rs):
        f = popin(t, tt[i])
        if f > 0:
            x = 520 + i * 440
            with pop(cr, x, 470, f): receipt(cr, x, 470, 1.25, l, 1, (-0.06 + 0.06 * i))
    k = 0.6 * d
    if t > k:
        brain(cr, 1600, 820, 0.7, a=prog(t, k))
        with pop(cr, 900, 840, popin(t, k)):
            tag(cr, 900, 840, "YOUR BRAIN CAN'T ARGUE", GOLD, DARK, 38)


# ------------------------------------------------------------ L7 nervous anyway
def s_heart_pound(cr, t, d, A, C):
    # stage with curtain, person waiting in wings
    for i in range(6):
        cr.rectangle(100 + i * 50, 120, 46, 780); fillc(cr, (0.55, 0.12, 0.15), 0.7)
    hx, hy = person(cr, 640, 880, 1.4, face="strain", la=-10, ra=10)
    beat = 1 + 0.25 * max(0, math.sin(t * 9)) ** 8
    heart(cr, hx, hy + 80, 32 * beat, RED, 0.95)
    # shaking hands
    for sx in (-1, 1):
        for i in range(3):
            line(cr, hx + sx * 70 + sx * i * 8, hy + 140, hx + sx * 82 + sx * i * 8, hy + 160, WHITE, 3, 0.5 * prog(t, 0.3 * d))
    # microphone + spotlight on stage
    cr.move_to(1300, 120); cr.line_to(1100, 880); cr.line_to(1500, 880); cr.close_path(); fillc(cr, GOLD, 0.08)
    line(cr, 1300, 880, 1300, 700, GREY, 6); circle(cr, 1300, 690, 18); fillc(cr, GREY)
    tags = [("HEART POUNDING", 0.2), ("HANDS SHAKING", 0.4)]
    for i, (s, k) in enumerate(tags):
        with pop(cr, 1500, 300 + i * 100, popin(t, k * d)): tag(cr, 1500, 300 + i * 100, s, RED, WHITE, 34)
    tag(cr, 1300, 560, "CONFIDENT PEOPLE TOO", GOLD, DARK, 34, prog(t, 0.65 * d))


def s_excited_study(cr, t, d, A, C):
    tag(cr, CX, 180, "HARVARD STUDY", GOLD, DARK, 40, prog(t, 0.05))
    icons = ["SINGING", "SPEECH", "MATH"]
    tt = seq(t, d, 3, 0.1, 0.35)
    for i, s in enumerate(icons):
        f = popin(t, tt[i])
        if f > 0:
            x = 560 + i * 400
            with pop(cr, x, 300, f): tag(cr, x, 300, s, PANEL, WHITE, 34)
    k = 0.4 * d
    # two people with bubbles and score bars
    for j, (lab, col, sc, x) in enumerate([("\"I AM CALM\"", GREY, 0.55, 640), ("\"I AM EXCITED\"", GOLD, 0.85, 1280)]):
        g = prog(t, k + j * 0.4)
        hx, hy = person(cr, x - 160, 880, 1.0, face="happy" if j else "neutral", a=g, ra=-150 if j else -20, re=-160 if j else -20)
        if g > 0:
            with pop(cr, x, 450, popin(t, k + j * 0.4)): mini_bubble(cr, x, 450, lab, col, DARK, 34, tail=(hx + 20, hy - 40))
        h = 260 * sc * eio(lin(t, 0.65 * d, 0.65 * d + 0.9))
        rrect(cr, x + 40, 880 - h, 140, h, 10); fillc(cr, col)
    if t > 0.85 * d:
        star(cr, 1390, 880 - 260 * 0.85 - 50, 34, GOLD)
    text(cr, "PERFORMANCE", 1520, 930 - 20, 26, GREY, prog(t, 0.65 * d))


def s_same_body(cr, t, d, A, C):
    # two identical bodies, labels differ
    for i, (x, lab, col) in enumerate([(640, "NERVOUS", RED), (1280, "EXCITED", GOLD)]):
        hx, hy = person(cr, x, 860, 1.4, face="shock" if i == 0 else "happy")
        beat = 1 + 0.25 * max(0, math.sin(t * 9 + i)) ** 8
        heart(cr, hx, hy + 80, 28 * beat, RED, 0.9)
        with pop(cr, x, 300, popin(t, 0.15 * d + i * 0.5)): tag(cr, x, 300, lab, col, DARK if i else WHITE, 46)
    text(cr, "=", CX, 600, 140, WHITE, prog(t, 0.4 * d))
    text(cr, "SAME HEARTBEAT", CX, 440, 34, GREY, prog(t, 0.4 * d))
    k = 0.65 * d
    if t > k:
        with pop(cr, 1280, 180, popin(t, k)): tag(cr, 1280, 180, "PICK THIS NAME", GOLD, DARK, 34)
        arrow(cr, 1280, 220, 1280, 250, GOLD, 6)


def s_raise_hand(cr, t, d, A, C):
    text(cr, "YOU'RE HERE IF...", CX, 190, 40, GREY, prog(t, 0))
    k = 0.4 * d
    up = eio(lin(t, k, k + 0.6))
    shake = 6 * math.sin(t * 40) * (1 - 0.3 * up)
    for i, x in enumerate([500, 1420]):
        person(cr, x, 880, 1.0, sit=True, face="neutral")
    hx, hy = person(cr, CX, 880, 1.4, sit=True, face="strain" if up < 1 else "happy", ra=mix(-20, -125, up), re=mix(-20, -160, up) + shake)
    tag(cr, 640, 380, "HANDS SHAKING", RED, WHITE, 34, prog(t, 0.1 * d))
    if up > 0.9:
        with pop(cr, 1300, 380, popin(t, k + 0.6)): tag(cr, 1300, 380, "...RAISED ANYWAY", GOLD, DARK, 38)


# ------------------------------------------------------------ L8 no spotlight
def s_spotlight(cr, t, d, A, C):
    k = 0.45 * d
    f = 1 - prog(t, k, 0.8)
    # spotlight cone that fades
    cr.move_to(CX - 60, 120); cr.line_to(CX - 280, 880); cr.line_to(CX + 280, 880); cr.line_to(CX + 60, 120); cr.close_path(); fillc(cr, GOLD, 0.25 * f + 0.03)
    hx, hy = person(cr, CX, 880, 1.5, face="strain" if f > 0.5 else "happy")
    eyes = [(330, 300), (520, 220), (1400, 220), (1600, 320), (300, 600), (1620, 620)]
    for i, (x, y) in enumerate(eyes):
        cr.save(); cr.translate(x, y); cr.scale(1, 0.55); circle(cr, 0, 0, 50); fillc(cr, WHITE, 0.9 * f); cr.restore()
        circle(cr, x + (CX - x) * 0.02, y, 18); fillc(cr, DARK, f)
    if t > k:
        with pop(cr, CX, 250, popin(t, k + 0.4)): tag(cr, CX, 250, "NOBODY'S WATCHING THAT CLOSELY", TEAL, DARK, 38)


def s_tshirt_study(cr, t, d, A, C):
    tag(cr, CX, 180, "THE T-SHIRT STUDY", GOLD, DARK, 40, prog(t, 0.05))
    u = eio(lin(t, 0.05 * d, 0.3 * d))
    hx, hy = person(cr, mix(200, 480, u), 880, 1.4, face="strain", **(walk_pose(t, 6, 18) if u < 1 else {}))
    shirt(cr, hx, hy + 110, 0.9)
    # room of people
    room = []
    for i in range(10):
        x = 900 + (i % 5) * 180; y = 600 + (i // 5) * 280
        room.append((x, y))
    k1, k2 = 0.4 * d, 0.68 * d
    for i, (x, y) in enumerate(room):
        noticed_guess = i < 5
        noticed_real = i < 2
        fc = "neutral"
        if t > k2 and noticed_real: fc = "shock"
        person(cr, x, y, 0.62, face=fc, look=-1 if (t > k2 and noticed_real) else 0)
        if t > k2 and noticed_real:
            circle(cr, x, y - 170, 22); fillc(cr, GREEN, 0.9)
            text(cr, "!", x, y - 158, 32, DARK)
        if k1 < t < k2 and noticed_guess:
            circle(cr, x, y - 170, 22); fillc(cr, RED, 0.8)
            text(cr, "!", x, y - 158, 32, WHITE)
    if k1 < t < k2:
        with pop(cr, 1260, 270, popin(t, k1)): tag(cr, 1260, 270, "THEIR GUESS: ABOUT HALF", RED, WHITE, 34)
    if t > k2:
        with pop(cr, 1260, 270, popin(t, k2)): tag(cr, 1260, 270, "REALITY: FAR FEWER", GREEN, DARK, 36)


def s_busy_heads(cr, t, d, A, C):
    tops = ["MY HAIR...", "MY SHOES...", "DID I SAY THAT WRONG?", "MY SHIRT..."]
    xs = [330, 750, 1170, 1590]
    for i, (x, s) in enumerate(zip(xs, tops)):
        hx, hy = person(cr, x, 880, 1.1, face="strain")
        f = prog(t, 0.1 * d + i * 0.35)
        thought(cr, x, hy - 210, 360, 110, hx, hy - 50, f)
        text(cr, s, x, hy - 198, fit(cr, s, 32, 320), WHITE, f)
    tag(cr, CX, 250, "EVERYONE'S IN THEIR OWN HEAD", GOLD, DARK, 38, prog(t, 0.6 * d))


def s_free_dance(cr, t, d, A, C):
    items = [("DANCE AT THE WEDDING", 0.05), ("ASK THE DUMB QUESTION", 0.3), ("TRIP. LAUGH. FORGET.", 0.55)]
    for i, (s, k) in enumerate(items):
        f = popin(t, k * d)
        if f > 0:
            with pop(cr, 500, 330 + i * 120, f): tag(cr, 500, 330 + i * 120, s, [GOLD, TEAL, GREEN][i], DARK, 36)
    p = run_pose(t, 5)
    hx, hy = person(cr, 1350, 880, 1.6, face="happy", la=140 + 30 * math.sin(t * 5), ra=-140 - 30 * math.sin(t * 5), ll=p["ll"] * 0.5, rl=p["rl"] * 0.5)
    for i in range(6):
        c = [GOLD, TEAL, RED, BLUE, GREEN, PURPLE][i]
        an = t * 1.5 + i
        circle(cr, 1350 + math.cos(an) * 300, 450 + math.sin(an * 1.3) * 160, 14); fillc(cr, c, 0.8)
    star(cr, 1100, 300 + 20 * math.sin(t * 3), 30, GOLD); star(cr, 1600, 260 + 20 * math.sin(t * 3 + 1), 26, GOLD)


# ------------------------------------------------------------ L9 secure
def s_three_words(cr, t, d, A, C):
    hx, hy = person(cr, 520, 880, 1.5, face="neutral", ra=-40, la=40)
    words = ["I", "WAS", "WRONG."]
    tt = seq(t, d, 3, 0.4, 0.7)
    x = 820
    for i, w in enumerate(words):
        f = popin(t, tt[i], 0.5)
        if f > 0:
            with pop(cr, x, 470, f):
                ww = text(cr, w, x, 500, 100, GOLD if i == 2 else WHITE, 1, "l")
        font(cr, 100, True); x += tw(cr, w + " ")
    tag(cr, 1300, 270, "3 WORDS MOST PEOPLE CAN'T SAY", PANEL, GREY, 30, prog(t, 0.1 * d))


def s_fix_not_defend(cr, t, d, A, C):
    # left: defending for 3 days (calendar), right: fixing with wrench
    split = 960
    line(cr, split, 180, split, 900, WHITE, 3, 0.15)
    tag(cr, 480, 200, "DEFEND IT", RED, WHITE, 40, prog(t, 0.05))
    tag(cr, 1440, 200, "FIX IT", GREEN, DARK, 40, prog(t, 0.45 * d))
    hx, hy = person(cr, 330, 880, 1.2, face="angry", ra=-150, re=-110)
    for i, dd in enumerate(["DAY 1", "DAY 2", "DAY 3"]):
        f = popin(t, 0.1 * d + i * 0.4)
        if f > 0:
            with pop(cr, 680, 360 + i * 140, f):
                panel(cr, 680, 360 + i * 140, 260, 110, PANEL, RED)
                text(cr, dd, 680, 372 + i * 140, 36, RED)
    k = 0.45 * d
    g = prog(t, k)
    px, py = person(cr, 1300, 880, 1.2, face="happy", ra=-80, re=-120, a=g)
    # broken box being mended
    bx, by = 1560, 760
    rrect(cr, bx - 90, by - 70, 180, 140, 14); fillc(cr, (0.5, 0.4, 0.3), g)
    fixed = prog(t, k + 0.8, 0.6)
    line(cr, bx - 60, by - 40, bx + 40, by + 50, DARK, 6, g * (1 - fixed))
    check(cr, bx, by - 140, 50, fixed, GREEN, 12)


def s_ask_teach(cr, t, d, A, C):
    hx, hy = person(cr, 640, 880, 1.3, face="happy", ra=-140, re=-170)
    px, py = person(cr, 1280, 880, 1.3, face="happy", la=60, le=120)
    board(cr, 1500, 420, 420, 300)
    f = prog(t, 0.55 * d, 1.0)
    cr.new_path(); cr.move_to(1340, 500)
    for k in range(30):
        if k / 30 < f: cr.line_to(1340 + k * 11, 500 - 60 * math.sin(k * 0.3) - k * 3)
    strokec(cr, GOLD, 6)
    with pop(cr, 640, 360, popin(t, 0.15 * d)):
        mini_bubble(cr, 640, 360, "CAN YOU TEACH ME?", GOLD, DARK, 38, tail=(hx + 10, hy - 50))
    tag(cr, 640, 220, "NO NEED TO WIN", PANEL, GREY, 32, prog(t, 0.05))


def s_foundation(cr, t, d, A, C):
    # house on "BEING RIGHT" cracks; house on "I'LL BE OKAY" stands
    k = 0.45 * d
    sh = 8 * math.sin(t * 30) * prog(t, k, 0.3)
    house(cr, 560 + sh, 650, 1.6, lit=0.3)
    rrect(cr, 330, 650, 460, 80, 10); fillc(cr, RED, 0.7)
    text(cr, "BEING RIGHT", 560, 702, 36, WHITE)
    if t > k:
        cr.move_to(480 + sh, 560); cr.line_to(510 + sh, 600); cr.line_to(490 + sh, 640); strokec(cr, RED, 6)
        cross(cr, 560, 300, 40, prog(t, k + 0.2), RED)
    house(cr, 1360, 650, 1.6, lit=1)
    rrect(cr, 1080, 650, 560, 80, 10); fillc(cr, GOLD, prog(t, 0.6 * d))
    text(cr, "\"I'LL BE OKAY\"", 1360, 702, 36, DARK, prog(t, 0.6 * d))
    check(cr, 1360, 300, 50, prog(t, 0.7 * d, 0.5), GREEN, 12)


def s_sting_shield(cr, t, d, A, C):
    text(cr, "YOU'RE HERE IF...", CX, 190, 40, GREY, prog(t, 0))
    hx, hy = person(cr, 1400, 880, 1.5, face="strain" if t < 0.6 * d else "neutral")
    # arrows of criticism
    for i in range(3):
        k = 0.15 * d + i * 0.5
        u = eo(lin(t, k, k + 0.5))
        y = 400 + i * 120
        if u > 0:
            ex = mix(300, 1120, u)
            arrow(cr, ex - 200, y, ex, y, RED, 7)
            if u >= 1:
                for j in range(3):
                    line(cr, 1120, y, 1080 - j * 10, y - 20 + j * 20, RED, 3, 0.6)
    # shield
    f = prog(t, 0.1 * d)
    cr.new_path(); cr.move_to(1130, 340); cr.line_to(1130, 620); cr.curve_to(1130, 700, 1160, 740, 1180, 760)
    cr.curve_to(1200, 740, 1230, 700, 1230, 620); cr.line_to(1230, 340); cr.close_path()
    fillc(cr, TEAL, 0.55 * f)
    tag(cr, 640, 780, "STINGS", RED, WHITE, 36, prog(t, 0.4 * d))
    tag(cr, 1000, 780, "DOESN'T BREAK", GOLD, DARK, 36, prog(t, 0.65 * d))


# ------------------------------------------------------------ L10 quiet
def s_one_vs_ten(cr, t, d, A, C):
    ph = A["phase"]
    for i, (x, n) in enumerate([(640, 1), (1280, 10)]):
        hx, hy = person(cr, x, 860, 1.5, face="neutral" if ph == 1 else ("sad" if n == 1 else "happy"))
        tag(cr, x, 230, f"LEVEL {n}", GOLD if n == 10 else GREY, DARK, 44, prog(t, 0.05 + i * 0.2))
        if ph == 1:
            text(cr, "CALM", x, 340, 40, WHITE, prog(t, 0.4 * d)); text(cr, "QUIET", x, 400, 40, WHITE, prog(t, 0.5 * d))
        else:
            s = "AFRAID" if n == 1 else "NOTHING TO PROVE"
            col = RED if n == 1 else GOLD
            with pop(cr, x, 370, popin(t, 0.2 * d + i * 0.35 * d)): tag(cr, x, 370, s, col, WHITE if n == 1 else DARK, 40)
            if n == 1:
                glow(cr, hx, hy, 140, RED, 0.25)
                for j in range(3):
                    line(cr, hx - 70 + j * 10, hy - 50, hx - 80 + j * 10, hy - 70, RED, 3, 0.6)
            else:
                glow(cr, hx, hy, 180, GOLD, 0.3)
    if ph == 1:
        text(cr, "=", CX, 620, 140, WHITE, prog(t, 0.6 * d))
        text(cr, "FROM THE OUTSIDE", CX, 500, 32, GREY, prog(t, 0.6 * d))
    else:
        text(cr, "≠", CX, 620, 140, GOLD, prog(t, 0.1 * d))


def s_clap_for_you(cr, t, d, A, C):
    items = [("INTERRUPT", 0.05), ("BRAG", 0.2)]
    for i, (s, k) in enumerate(items):
        f = popin(t, k * d)
        if f > 0:
            with pop(cr, 400, 300 + i * 120, f):
                tag(cr, 400, 300 + i * 120, s, PANEL, GREY, 36)
            line(cr, 270, 300 + i * 120 - 10, mix(270, 530, prog(t, k * d + 0.3)), 300 + i * 120 - 10, RED, 6)
    # trophy winner + clapper
    k = 0.45 * d
    wx, wy = person(cr, 1450, 880, 1.3, face="happy", ra=-135, re=-160, a=prog(t, k))
    if t > k:
        cx_, cy_ = wx + 60, wy - 120
        cr.move_to(cx_ - 40, cy_ - 50); cr.line_to(cx_ + 40, cy_ - 50); cr.line_to(cx_ + 25, cy_); cr.line_to(cx_ - 25, cy_); cr.close_path(); fillc(cr, GOLD)
        rrect(cr, cx_ - 10, cy_, 20, 30, 4); fillc(cr, GOLD); rrect(cr, cx_ - 30, cy_ + 28, 60, 14, 4); fillc(cr, GOLD)
        tag(cr, 1450, 940 - 30, "YOU", TEAL, DARK, 30)
    clap = abs(math.sin(t * 10))
    hx, hy = person(cr, 1000, 880, 1.4, face="happy", la=mix(70, 40, clap), ra=mix(-70, -40, clap), le=mix(150, 100, clap), re=mix(-150, -100, clap), a=prog(t, k))
    if t > k:
        text(cr, "CLAP", 1000, hy - 100 - 10 * clap, 34, GOLD, prog(t, k + 0.2))
        with pop(cr, 1200, 280, popin(t, 0.7 * d)):
            tag(cr, 1200, 280, "YOUR WIN ≠ THEIR LOSS", GOLD, DARK, 38)


def s_silence_calm(cr, t, d, A, C):
    # left: silence at table (calm), right: lost game but smiling
    table(cr, 520, 760, 440)
    person(cr, 370, 880, 1.0, sit=True, face="happy"); person(cr, 670, 880, 1.0, sit=True, face="happy")
    text(cr, "...", 520, 560, 80, GREY, prog(t, 0.1 * d))
    tag(cr, 520, 300, "COMFORTABLE SILENCE", TEAL, DARK, 34, prog(t, 0.15 * d))
    k = 0.5 * d
    g = prog(t, k)
    # game board
    rrect(cr, 1260, 420, 340, 120, 14); fillc(cr, PANEL, g); rrect(cr, 1260, 420, 340, 120, 14); strokec(cr, WHITE, 3, 0.4 * g)
    text(cr, "SCORE 2 - 5", 1430, 500, 44, WHITE, g)
    person(cr, 1300, 880, 1.0, face="happy", a=g, ra=-110, re=-150)
    person(cr, 1580, 880, 1.0, face="happy", a=g, la=150)
    with pop(cr, 1430, 300, popin(t, k + 0.3)): tag(cr, 1430, 300, "LOST. STILL FUN.", GOLD, DARK, 34)


def s_replay_2am(cr, t, d, A, C):
    k = 0.4 * d
    if t < k:
        # waiter walking away, forgetting
        u = eio(lin(t, 0, k))
        hx, hy = person(cr, mix(700, 1500, u), 880, 1.3, face="happy", **walk_pose(t, 7, 18))
        door(cr, 1650, 880)
        thought(cr, hx, hy - 200, 260, 100, hx, hy - 50, prog(t, 0.05))
        text(cr, "...", hx, hy - 190, 50, GREY, prog(t, 0.05))
        tag(cr, 600, 300, "FORGOTTEN", GREY, DARK, 40, prog(t, 0.2 * k))
        return
    # bed at night, eyes open, replay bubble
    rrect(cr, 520, 700, 880, 90, 20); fillc(cr, (0.35, 0.3, 0.45))
    rrect(cr, 520, 640, 200, 70, 30); fillc(cr, WHITE, 0.85)
    person(cr, 640, 690, 1.0, head_only=True, face="shock")
    rrect(cr, 700, 650, 700, 70, 30); fillc(cr, (0.25, 0.35, 0.6))
    rrect(cr, 1500, 230, 260, 100, 16); fillc(cr, (0.04, 0.04, 0.06)); text(cr, "2:00 AM", 1630, 300, 52, RED)
    f = prog(t, k + 0.2)
    thought(cr, 900, 330, 600, 150, 660, 600, f)
    rep = int((t - k) * 1.5) % 3 + 1
    text(cr, f"\"YOU TOO!\"  (REPLAY #{rep})", 900, 345, 40, WHITE, f)


def s_impostor_women(cr, t, d, A, C):
    tag(cr, CX, 190, "FIRST: HIGH-ACHIEVING WOMEN", GOLD, DARK, 40, prog(t, 0.05))
    k = 0.4 * d
    labs = [("STUDENT", BLUE), ("DOCTOR", TEAL), ("OFFICE", GREEN), ("ARTIST", PURPLE), ("CHEF", RED)]
    hx, hy = person(cr, CX if t < k else 300, 860, 1.3, face="strain", col=(0.98, 0.9, 0.95))
    if t < k:
        star(cr, CX + 110, 520, 30, GOLD); star(cr, CX - 110, 540, 24, GOLD)
        return
    tt = seq(t, d - k, 5, 0.05, 0.6)
    for i, (l, col) in enumerate(labs):
        f = popin(t, k + tt[i])
        if f <= 0: continue
        x = 600 + i * 260
        with pop(cr, x, 700, f):
            person(cr, x, 860, 0.9, face="strain")
            tag(cr, x, 440, l, col, DARK, 30)
            text(cr, "?!", x, 520, 46, RED)
    tag(cr, 1100, 300, "ALL KINDS OF PEOPLE", TEAL, DARK, 38, prog(t, 0.75 * d))


def s_remember_trip(cr, t, d, A, C):
    k = 0.45 * d
    # memory card with someone tripping, fades away
    f = 1 - prog(t, k + 0.6, 1.0)
    with pop(cr, 760, 500, popin(t, 0.05)):
        panel(cr, 760, 500, 760, 520, PANEL, WHITE, f)
        ground(cr, 690, 420, 1100, 0.3 * f)
        person(cr, 760, 690, 1.2, face="shock", lean=-35, la=120, ra=-60, ll=40, rl=-30, a=f)
        rrect(cr, 900, 670, 60, 22, 8); fillc(cr, GREY, f)
        text(cr, "LAST MONTH", 760, 300, 36, GREY, f)
    hx, hy = person(cr, 1480, 880, 1.4, face="neutral", ra=-130, re=-170, a=1)
    if t > k:
        with pop(cr, 1480, 330, popin(t, k)): tag(cr, 1480, 330, "REMEMBER IT?", GOLD, DARK, 40)
    if t > 0.75 * d:
        with pop(cr, 760, 500, popin(t, 0.75 * d)): tag(cr, 760, 500, "NEITHER DO THEY.", TEAL, DARK, 48)


# ------------------------------------------------------------ quiz
def s_quiz(cr, t, d, A, C):
    tag(cr, CX, 170, "QUICK TEST", GOLD, DARK, 50, prog(t, 0.05))
    k0 = 0.03 * d
    with pop(cr, CX, 300, popin(t, k0)):
        mini_bubble(cr, CX, 300, "\"YOUR IDEA IS WRONG.\"  (in front of everyone)", RED, WHITE, 34)
    rrect(cr, 360, 400, 1200, 420, 30); fillc(cr, PANEL); rrect(cr, 360, 400, 1200, 420, 30); strokec(cr, WHITE, 3, 0.3)
    tt = seq(t, d, len(A["lines"]), 0.3, 0.68)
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
    rows = [("A", "GO SILENT", 1, GREY), ("B", "ARGUE TO WIN", 4, RED), ("C", "ASK WHAT THEY MEAN", 9, GOLD)]
    tt = seq(t, d, 3, 0.05, 0.4)
    for i, (l, s, n, col) in enumerate(rows):
        f = popin(t, tt[i])
        if f <= 0: continue
        y = 300 + i * 160
        with pop(cr, CX, y, f):
            panel(cr, CX, y, 1100, 130, PANEL, col)
            circle(cr, 500, y, 44); fillc(cr, col); text(cr, l, 500, y + 18, 50, DARK)
            text(cr, s, 580, y + 16, 44, WHITE, 1, "l")
            tag(cr, 1340, y, f"LEVEL {n}", col, DARK if col != RED else WHITE, 36)
    with pop(cr, CX, 820, popin(t, 0.7 * d)):
        tag(cr, CX, 820, "BE HONEST. WHICH ONE?", TEAL, DARK, 40)


SCENES = dict(SCENES)
SCENES.update({k: v for k, v in _V3.items() if k not in SCENES})
SCENES.update({k[2:]: v for k, v in globals().items() if k.startswith("s_")})
