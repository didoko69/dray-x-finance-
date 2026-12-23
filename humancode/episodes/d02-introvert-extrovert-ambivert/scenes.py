import math, random
from lib_v2scenes import *
from lib_v3scenes import tag, heart, SCENES as _V3

CX = 960
IC = (0.45, 0.68, 1.0)    # introvert colour (blue)
EC = (0.97, 0.62, 0.30)   # extrovert colour (orange)
AC = (0.31, 0.82, 0.77)   # ambivert colour (teal)
COLS = {"I": IC, "E": EC, "A": AC}
NAMES3 = {"I": "INTROVERT", "E": "EXTROVERT", "A": "AMBIVERT"}


# ------------------------------------------------------------ characters
def hp(cr, hx, hy, s, a=1.0):
    """headphones on the introvert"""
    cr.save(); cr.translate(hx, hy); cr.scale(s, s)
    cr.new_path(); cr.arc(0, 0, 46, math.pi * 1.1, math.pi * 1.9); strokec(cr, IC, 9, a)
    for sx in (-1, 1):
        rrect(cr, sx * 44 - 11, -14, 22, 36, 9); fillc(cr, IC, a)
    cr.restore()


def ehat(cr, hx, hy, s, a=1.0):
    """little party hat on the extrovert"""
    cr.save(); cr.translate(hx, hy); cr.scale(s, s); cr.rotate(0.25)
    cr.move_to(-22, -30); cr.line_to(22, -30); cr.line_to(0, -92); cr.close_path(); fillc(cr, EC, a)
    circle(cr, 0, -94, 8); fillc(cr, GOLD, a)
    cr.restore()


def acap(cr, hx, hy, s, a=1.0):
    """half-and-half band on the ambivert"""
    cr.save(); cr.translate(hx, hy); cr.scale(s, s)
    cr.new_path(); cr.arc(0, 0, 40, math.pi * 1.15, math.pi * 1.5); strokec(cr, IC, 9, a)
    cr.new_path(); cr.arc(0, 0, 40, math.pi * 1.5, math.pi * 1.85); strokec(cr, EC, 9, a)
    cr.restore()


def who(cr, k, x, y, s=1.0, face="neutral", a=1.0, label=False, **pose):
    hx, hy = person(cr, x, y, s, face=face, a=a, **pose)
    if k == "I": hp(cr, hx, hy, s, a)
    elif k == "E": ehat(cr, hx, hy, s, a)
    else: acap(cr, hx, hy, s, a)
    if label: text(cr, NAMES3[k], x, y + 60 * min(1.2, s), 38 * min(1.1, s), COLS[k], a)
    return hx, hy


def tri_bg(cr, a=1.0):
    g = cairo.LinearGradient(0, 0, W, 0)
    g.add_color_stop_rgba(0, *IC, 0.08 * a); g.add_color_stop_rgba(0.5, *AC, 0.04 * a); g.add_color_stop_rgba(1, *EC, 0.08 * a)
    cr.set_source(g); cr.paint()


def fit(cr, s, size, maxw):
    font(cr, size, True)
    w = tw(cr, s)
    return size if w <= maxw else size * maxw / w


def speech(cr, x, y, s, size=34, col=PANEL, tcol=WHITE, tail=None, a=1.0):
    font(cr, size, True); w = tw(cr, s) + 60
    bubble(cr, x, y, w, size * 2.2, col=col, border=col if col != PANEL else WHITE, tail=tail, a=a)
    text(cr, s, x, y + size * 0.35, size, tcol, a)


def music_notes(cr, x, y, t, a=1.0, col=GOLD, n=5):
    for i in range(n):
        p = (t * 0.6 + i / n) % 1
        nx = x + (i - n / 2) * 60 + 30 * math.sin(p * 6 + i)
        ny = y - p * 220
        al = a * math.sin(p * math.pi)
        circle(cr, nx, ny, 12); fillc(cr, col, al)
        line(cr, nx + 11, ny, nx + 11, ny - 42, col, 4, al)


# ------------------------------------------------------------ hook
def s_phone_invite(cr, t, d, A, C):
    # room window at night
    rrect(cr, 260, 200, 380, 300, 14); fillc(cr, (0.05, 0.07, 0.14)); rrect(cr, 260, 200, 380, 300, 14); strokec(cr, WHITE, 4, 0.4)
    circle(cr, 560, 270, 36); fillc(cr, (0.95, 0.92, 0.8), 0.85)
    for i in range(6): circle(cr, 300 + i * 55, 330 + (i % 3) * 40, 3); fillc(cr, WHITE, 0.6)
    text(cr, "FRIDAY", 450, 560, 46, GREY, prog(t, 0.1))
    k = 0.25 * d
    buzz = 6 * math.sin(t * 60) if k < t < k + 0.6 else 0
    phone(cr, 1180, 540, 2.6, glow_a=prog(t, k), buzz=buzz)
    if t > k:
        with pop(cr, 1180, 470, popin(t, k)):
            rrect(cr, 1040, 400, 280, 150, 18); fillc(cr, WHITE)
            text(cr, "PARTY @ 8", 1180, 460, 38, DARK); text(cr, "everyone's going!", 1180, 510, 26, (0.3, 0.3, 0.4))
    k2 = 0.6 * d
    if t > k2:
        for i in range(3):
            with pop(cr, 1520, 330 + i * 120, popin(t, k2 + i * 0.25)):
                tag(cr, 1520, 330 + i * 120, ["I'M IN!", "YESSS", "SEE U THERE"][i], EC, DARK, 30)


def s_split_mind(cr, t, d, A, C):
    tri_bg(cr, 0.8)
    line(cr, CX, 150, CX, 900, WHITE, 3, 0.2)
    # left: party side
    who(cr, "E", 560, 880, 1.6, face="happy", ra=-150, la=150)
    music_notes(cr, 560, 420, t, prog(t, 0.1), EC)
    tag(cr, 560, 200, "LET'S GO!", EC, DARK, 44, prog(t, 0.1))
    # right: pajamas + couch
    k = 0.4 * d
    a = prog(t, k)
    rrect(cr, 1170, 700, 520, 130, 40); fillc(cr, (0.3, 0.33, 0.48), a)
    rrect(cr, 1150, 640, 90, 190, 30); fillc(cr, (0.3, 0.33, 0.48), a); rrect(cr, 1620, 640, 90, 190, 30); fillc(cr, (0.3, 0.33, 0.48), a)
    if a > 0:
        who(cr, "I", 1400, 840, 1.3, face="happy", sit=True, la=40, ra=-40, a=a)
        rrect(cr, 1330, 700, 140, 80, 12); fillc(cr, (0.5, 0.6, 0.9), a)   # blanket
    tag(cr, 1400, 200, "PLEASE CANCEL...", IC, DARK, 44, prog(t, k + 0.3))


def s_weekend_battery(cr, t, d, A, C):
    # Saturday: party, Sunday: drained
    k = 0.45 * d
    f = prog(t, 0.05)
    rrect(cr, 200, 200, 700, 620, 30); fillc(cr, PANEL, f)
    tag(cr, 550, 260, "SATURDAY", GOLD, DARK, 38, f)
    for i, x in enumerate([380, 550, 720]):
        who(cr, "E" if i != 1 else "A", x, 780, 0.95, face="happy", ra=-150 + 20 * math.sin(t * 6 + i), la=120, a=f)
    music_notes(cr, 550, 470, t, f, GOLD, 4)
    g = prog(t, k)
    if g > 0:
        rrect(cr, 1020, 200, 700, 620, 30); fillc(cr, PANEL, g)
        tag(cr, 1370, 260, "SUNDAY", IC, DARK, 38, g)
        battery(cr, 1370, 380, 260, 100, 0.08 * (0.6 + 0.4 * math.sin(t * 4)), g)
        who(cr, "A", 1370, 790, 0.95, face="tired", la=8, ra=-8, a=g)
        speech(cr, 1370, 490, "NO HUMANS.", 30, RED, WHITE, a=prog(t, k + 0.5))


def s_three_intro(cr, t, d, A, C):
    tri_bg(cr)
    for i, k in enumerate(["I", "A", "E"]):
        x = 460 + i * 500
        f = popin(t, 0.1 + [0, 0.5, 0.25][i] * d)
        if f <= 0: continue
        with pop(cr, x, 700, f):
            glow(cr, x, 560, 260, COLS[k], 0.22)
            who(cr, k, x, 820, 1.7, face="happy" if k != "I" else "neutral")
            tag(cr, x, 260, NAMES3[k], COLS[k], DARK, 44)
    if t > 0.5 * d:
        text(cr, "THE ONE MOST PEOPLE FORGET", 960, 360, 28, AC, prog(t, 0.5 * d + 0.3))


def s_rounds_preview(cr, t, d, A, C):
    names = ["ENERGY", "THE BRAIN", "THE SHY MYTH", "FRIENDSHIP", "WORK", "THE ACT", "THE TWIST"]
    tt = seq(t, d, 7, 0.1, 0.6)
    for i, n in enumerate(names):
        x = 330 + (i % 4) * 420 if i < 4 else 540 + (i - 4) * 420
        y = 340 if i < 4 else 620
        f = popin(t, tt[i])
        if f <= 0: continue
        last = i == 6
        with pop(cr, x, y, f):
            rrect(cr, x - 185, y - 100, 370, 200, 26); fillc(cr, GOLD if last else PANEL)
            rrect(cr, x - 185, y - 100, 370, 200, 26); strokec(cr, GOLD, 3, 0.6)
            text(cr, f"ROUND {i + 1}", x, y - 20, 32, DARK if last else GOLD)
            text(cr, n if not last else "???", x, y + 45, fit(cr, n, 38, 320), DARK if last else WHITE)
    text(cr, "7 ROUNDS · HEAD TO HEAD", CX, 190, 54, WHITE, prog(t, 0.05))
    if t > 0.75 * d:
        tag(cr, 1380, 820, "CHANGES EVERYTHING", RED, WHITE, 34, prog(t, 0.75 * d))


def s_jung_book(cr, t, d, A, C):
    with pop(cr, 620, 520, popin(t, 0.1, 0.6)):
        cr.save(); cr.translate(620, 520); cr.rotate(-0.05 + 0.02 * math.sin(t))
        rrect(cr, -210, -290, 420, 580, 12); fillc(cr, (0.36, 0.22, 0.16)); rrect(cr, -210, -290, 420, 580, 12); strokec(cr, GOLD, 4)
        text(cr, "PSYCHOLOGICAL", 0, -150, 40, GOLD); text(cr, "TYPES", 0, -90, 58, WHITE)
        line(cr, -120, -50, 120, -50, GOLD, 3)
        circle(cr, -55, 90, 60); strokec(cr, IC, 8); circle(cr, 55, 90, 60); strokec(cr, EC, 8)
        cr.restore()
    k = 0.45 * d
    if t > k:
        person(cr, 1340, 880, 1.6, face="neutral", ra=-120, re=-160, a=prog(t, k))
        hx, hy = 1340, 880 - 1.6 * 191
        circle(cr, hx - 18, hy - 4, 14); strokec(cr, DARK, 4, prog(t, k)); circle(cr, hx + 18, hy - 4, 14); strokec(cr, DARK, 4, prog(t, k))
        tag(cr, 1340, 300, "CARL JUNG", GOLD, DARK, 46, prog(t, k + 0.2))
        text(cr, "Swiss psychiatrist", 1340, 390, 32, GREY, prog(t, k + 0.4))
    text(cr, "100+ YEARS AGO", 620, 160, 40, GREY, prog(t, 0.2))


def dial(cr, x, y, r, val, t, a=1.0):
    """semicircle dial from introvert (left) to extrovert (right); val 0..1"""
    n = 60
    for i in range(n):
        u0 = i / n; u1 = (i + 1) / n
        cr.new_path(); cr.arc(x, y, r, math.pi + u0 * math.pi, math.pi + u1 * math.pi + 0.01)
        col = mixc(IC, AC, u0 * 2) if u0 < 0.5 else mixc(AC, EC, (u0 - 0.5) * 2)
        strokec(cr, col, 44, a)
    ang = math.pi + val * math.pi
    line(cr, x, y, x + math.cos(ang) * (r - 40), y + math.sin(ang) * (r - 40), WHITE, 12, a)
    circle(cr, x, y, 26); fillc(cr, GOLD, a)
    text(cr, "INTROVERT", x - r, y + 70, 34, IC, a); text(cr, "EXTROVERT", x + r, y + 70, 34, EC, a)
    text(cr, "AMBIVERT", x, y - r - 50, 34, AC, a)


def s_dial_scale(cr, t, d, A, C):
    if A["mode"] == "middle":
        # two "teams" fade into one scale
        k = 0.4 * d
        f = 1 - prog(t, k, 0.6)
        if f > 0:
            for sx, kk, lab in [(-1, "I", "INWARD"), (1, "E", "OUTWARD")]:
                x = CX + sx * 420
                who(cr, kk, x, 820, 1.4, face="neutral", a=f)
                tag(cr, x, 300, "TURNED " + lab, COLS[kk], DARK, 40, f * prog(t, 0.1 + (sx > 0) * 0.25 * d))
                arrow(cr, x + sx * 40, 450, x - sx * 90 if sx < 0 else x + 140, 450, COLS[kk], 8, f)
            vs = f * prog(t, 0.2)
            text(cr, "2 TEAMS?", CX, 560, 60, WHITE, vs)
        g = prog(t, k + 0.3, 0.6)
        if g > 0:
            val = 0.5 + 0.06 * math.sin(t * 1.5)
            dial(cr, CX, 700, 400, val, t, g)
            # crowd dots in middle
            rnd = random.Random(4)
            for i in range(40):
                u = min(0.98, max(0.02, rnd.gauss(0.5, 0.17)))
                ang = math.pi + u * math.pi
                rr = 300 - rnd.random() * 120
                circle(cr, CX + math.cos(ang) * rr * 0.95, 700 + math.sin(ang) * rr * 0.95, 9); fillc(cr, WHITE, 0.6 * prog(t, k + 0.8 + i * 0.02))
            tag(cr, CX, 880, "MOST PEOPLE: SOMEWHERE IN THE MIDDLE", GOLD, DARK, 32, prog(t, 0.75 * d))
    else:
        val = 0.5 + 0.38 * math.sin(t * 1.3)
        dial(cr, CX, 780, 440, val, t)
        tag(cr, CX, 860, "YOU MOVE", GOLD, DARK, 40, prog(t, 0.4 * d))


def s_round_card(cr, t, d, A, C):
    tri_bg(cr, 0.8)
    sx = mix(-400, 2400, lin(t, 0, 0.7))
    g = cairo.LinearGradient(sx - 400, 0, sx, 0); g.add_color_stop_rgba(0, *GOLD, 0); g.add_color_stop_rgba(1, *GOLD, 0.4)
    cr.set_source(g); cr.rectangle(sx - 400, 600, 400, 8); cr.fill()
    with pop(cr, CX, 360, popin(t, 0.05, 0.5)):
        text(cr, f"ROUND {A['n']}", CX, 400, 150, WHITE)
    with pop(cr, CX, 520, popin(t, 0.35, 0.5)):
        tag(cr, CX, 530, A["title"], GOLD, DARK, 54)
    who(cr, "I", mix(-200, 300, prog(t, 0.2, 0.6)), 900, 1.0, face="neutral")
    who(cr, "A", CX, mix(1300, 900, prog(t, 0.35, 0.6)), 0.8, face="happy")
    who(cr, "E", mix(2120, 1620, prog(t, 0.2, 0.6)), 900, 1.0, face="happy")


# ------------------------------------------------------------ round 1
def s_battery_people(cr, t, d, A, C):
    k = A["who"]; col = COLS[k]
    glow(cr, 560, 560, 320, col, 0.15)
    tag(cr, 560, 200, NAMES3[k], col, DARK, 44, prog(t, 0.05))
    who(cr, k, 560, 880, 1.6, face="happy" if k == "E" else ("tired" if k == "I" and t > 0.5 * d else "neutral"))
    # crowd around for E and I
    if k in "EI":
        for i, x in enumerate([1020, 1180, 1340, 1500, 1660]):
            person(cr, x, 880, 0.8, face="happy", la=30 + 20 * math.sin(t * 5 + i), ra=-150 if i % 2 else -30, a=0.55 * prog(t, 0.15 + i * 0.05))
        if k == "E":
            lvl = 0.2 + 0.75 * eio(lin(t, 0.2 * d, 0.85 * d))
            for i in range(4):
                p = (t * 0.8 + i / 4) % 1
                lightning(cr, mix(1200, 620, p), 420 - 60 * math.sin(p * math.pi), 0.8, GOLD, math.sin(p * math.pi))
            label = "PEOPLE = CHARGER"
        else:
            lvl = 0.95 - 0.8 * eio(lin(t, 0.15 * d, 0.6 * d))
            if t > 0.65 * d:
                lvl = 0.15 + 0.8 * eio(lin(t, 0.7 * d, d))
                # alone in quiet: fade crowd, add lamp
                glow(cr, 1300, 500, 220, GOLD, 0.25 * prog(t, 0.65 * d))
                tag(cr, 1340, 600, "QUIET TIME ALONE", IC, DARK, 34, prog(t, 0.65 * d))
            label = "PEOPLE = DRAIN"
        battery(cr, 560, 400, 260, 110, lvl)
        tag(cr, 1340, 260, label, col, DARK, 38, prog(t, 0.3 * d))
    else:
        lvl = 0.5 + 0.4 * math.sin(t * 1.6)
        battery(cr, 560, 400, 260, 110, lvl)
        for i, (lab, c) in enumerate([("SOME NIGHTS: CHARGES", GREEN), ("OTHER NIGHTS: DRAINS", RED)]):
            with pop(cr, 1340, 380 + i * 200, popin(t, 0.25 * d + i * 0.25 * d)):
                rrect(cr, 1040, 310 + i * 200, 600, 140, 24); fillc(cr, PANEL); rrect(cr, 1040, 310 + i * 200, 600, 140, 24); strokec(cr, c, 4)
                text(cr, lab, 1340, 395 + i * 200, 36, c)
        text(cr, "IT DEPENDS ON THE DAY", 1340, 790, 34, GREY, prog(t, 0.65 * d))


def s_car_pause(cr, t, d, A, C):
    # house + car, figure sitting inside
    house(cr, 1420, 820, 2.0, WHITE, 1, lit=0.8)
    ground(cr, 820, 160, 1760, 0.4)
    cx_ = 680
    rrect(cr, cx_ - 300, 640, 600, 150, 40); fillc(cr, (0.35, 0.42, 0.62))
    cr.move_to(cx_ - 180, 640); cr.line_to(cx_ - 120, 540); cr.line_to(cx_ + 140, 540); cr.line_to(cx_ + 200, 640); cr.close_path(); fillc(cr, (0.35, 0.42, 0.62))
    cr.move_to(cx_ - 150, 635); cr.line_to(cx_ - 105, 560); cr.line_to(cx_ + 125, 560); cr.line_to(cx_ + 170, 635); cr.close_path(); fillc(cr, (0.6, 0.75, 0.95), 0.35)
    for wx in (cx_ - 180, cx_ + 180):
        circle(cr, wx, 800, 48); fillc(cr, (0.1, 0.1, 0.12)); circle(cr, wx, 800, 20); fillc(cr, GREY)
    hx, hy = person(cr, cx_ - 20, 690, 0.75, face="tired", head_only=True)
    hp(cr, cx_ - 20, 690, 0.75)
    mins = int(lin(t, 0.2 * d, 0.9 * d) * 5)
    rrect(cr, 380, 220, 600, 150, 26); fillc(cr, PANEL, prog(t, 0.1))
    text(cr, f"+{mins} MIN", 680, 320, 80, GOLD, prog(t, 0.1))
    tag(cr, 1420, 300, "JUST... ONE MORE MINUTE", IC, DARK, 32, prog(t, 0.45 * d))


def s_restless(cr, t, d, A, C):
    clock_face(cr, 520, 470, 160, 12 + lin(t, 0, d) * 4)
    text(cr, "SATURDAY", 520, 700, 44, GREY)
    text(cr, "ALONE ALL WEEKEND", 520, 250, 36, GREY, prog(t, 0.05))
    # pacing extrovert
    x = 1300 + 260 * math.sin(t * 1.6)
    who(cr, "E", x, 880, 1.4, face="strain", **walk_pose(t, 7, 22))
    for i in range(3):
        with pop(cr, 1300, 300 + i * 0, popin(t, 0.4 * d)):
            pass
    tag(cr, 1300, 300, "SO... BORED...", EC, DARK, 44, prog(t, 0.4 * d))
    phone(cr, 1650, 520, 1.0, buzz=0, glow_a=0.5 * prog(t, 0.6 * d))
    if t > 0.6 * d:
        tag(cr, 1650, 380, "\"anyone free??\"", PANEL, WHITE, 28, prog(t, 0.6 * d))


# ------------------------------------------------------------ round 2
def s_brain_arousal(cr, t, d, A, C):
    brain(cr, CX, 470, 2.4, (0.85, 0.55, 0.7))
    for i in range(8):
        an = i * math.pi / 4 + t * 0.6
        r = 260 + 20 * math.sin(t * 4 + i)
        lightning(cr, CX + math.cos(an) * r, 470 + math.sin(an) * r * 0.7, 0.7, GOLD, 0.6 * prog(t, 0.3 * d))
    tag(cr, CX, 180, "HANS EYSENCK'S THEORY", PANEL, WHITE, 38, prog(t, 0.05))
    with pop(cr, CX, 830, popin(t, 0.5 * d)):
        tag(cr, CX, 830, "HOW SWITCHED ON IS YOUR BRAIN?", GOLD, DARK, 40)


def s_volume_knob(cr, t, d, A, C):
    k = A["who"]; col = COLS[k]
    # meter
    x0, y0 = 1080, 260
    rrect(cr, x0, y0, 620, 520, 30); fillc(cr, PANEL); rrect(cr, x0, y0, 620, 520, 30); strokec(cr, WHITE, 3, 0.3)
    text(cr, "BRAIN ACTIVITY", x0 + 310, y0 + 70, 34, GREY)
    if k == "I":
        base = 0.62; add = 0.36 * eio(lin(t, 0.45 * d, 0.75 * d))
    else:
        base = 0.22; add = 0.4 * eio(lin(t, 0.45 * d, 0.8 * d))
    lvl = min(1, base + add)
    nb = 10
    for i in range(nb):
        u = (i + 1) / nb
        on = u <= lvl + 0.001
        c = GREEN if u <= 0.7 else (GOLD if u <= 0.85 else RED)
        rrect(cr, x0 + 70 + i * 50, y0 + 420 - i * 28, 36, 60 + i * 28, 6); fillc(cr, c if on else WHITE, 1 if on else 0.08)
    # comfort zone band
    cr.set_dash([10, 8]); rrect(cr, x0 + 60 + 6 * 50 - 6, y0 + 110, 160, 400, 12); strokec(cr, WHITE, 3, 0.4); cr.set_dash([])
    text(cr, "JUST RIGHT", x0 + 60 + 6 * 50 + 74, y0 + 150, 24, WHITE, 0.7)
    who(cr, k, 520, 880, 1.6, face=("strain" if (k == "I" and lvl > 0.9) else ("happy" if (k == "E" and lvl > 0.55) or (k == "I" and lvl < 0.8) else "neutral")))
    tag(cr, 520, 200, NAMES3[k], col, DARK, 44, prog(t, 0.05))
    if k == "I":
        lab = "LOUD ROOM = TOO MUCH" if t > 0.5 * d else "QUIET ROOM = JUST RIGHT"
        tag(cr, 520, 300, lab, RED if t > 0.5 * d else IC, WHITE if t > 0.5 * d else DARK, 30)
    else:
        if t > 0.4 * d:
            for i, it in enumerate(["NOISE", "PEOPLE", "ACTION"]):
                with pop(cr, 860, 330 + i * 110, popin(t, 0.4 * d + i * 0.3)):
                    tag(cr, 860, 330 + i * 110, it, EC, DARK, 30)
        tag(cr, 520, 300, "STARTS LOW", PANEL, WHITE, 30)


def lemon_draw(cr, x, y, s, a=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.save(); cr.scale(1.35, 1); circle(cr, 0, 0, 60); cr.restore(); fillc(cr, (0.98, 0.88, 0.25), a)
    circle(cr, -84, 0, 12); fillc(cr, (0.98, 0.88, 0.25), a); circle(cr, 84, 0, 12); fillc(cr, (0.98, 0.88, 0.25), a)
    circle(cr, -20, -22, 14); fillc(cr, WHITE, 0.4 * a)
    cr.restore()


def s_lemon(cr, t, d, A, C):
    if A["phase"] == 1:
        text(cr, "1960s", 420, 260, 60, GREY, prog(t, 0.05))
        lemon_draw(cr, 760, 360 + 10 * math.sin(t * 2), 1.3)
        # drops
        for i in range(4):
            p = (t * 1.2 + i / 4) % 1
            circle(cr, 820, 440 + p * 220, 10); fillc(cr, (0.98, 0.9, 0.4), 1 - p)
        hx, hy = person(cr, 900, 900, 1.6, face="shock", look=-1)
        k = 0.55 * d
        if t > k:
            with pop(cr, 1450, 500, popin(t, k)):
                rrect(cr, 1240, 330, 420, 340, 26); fillc(cr, PANEL); rrect(cr, 1240, 330, 420, 340, 26); strokec(cr, GOLD, 3, 0.6)
                text(cr, "MEASURE", 1450, 410, 40, GOLD); text(cr, "THE SALIVA", 1450, 470, 40, WHITE)
                # scale
                rrect(cr, 1340, 540, 220, 70, 10); fillc(cr, GREY); text(cr, f"{lin(t, k, d) * 1.2:.1f} g", 1450, 590, 34, DARK)
    else:
        ox, oy = 560, 800
        line(cr, 360, oy, 1560, oy, WHITE, 3, 0.5)
        f = eio(lin(t, 0.1 * d, 0.5 * d))
        hE = 260 * f; hI = 390 * f
        rrect(cr, 520, oy - hE, 220, hE, 10); fillc(cr, EC)
        rrect(cr, 1180, oy - hI, 220, hI, 10); fillc(cr, IC)
        text(cr, "EXTROVERTS", 630, oy + 55, 36, EC); text(cr, "INTROVERTS", 1290, oy + 55, 36, IC)
        g = prog(t, 0.5 * d)
        if g > 0:
            tag(cr, 1290, oy - hI - 70, "≈ 50% MORE SALIVA", GOLD, DARK, 38, g)
        lemon_draw(cr, 960, 260, 0.8)
        text(cr, "illustration of the old findings", 960, 910, 24, GREY, 0.7)


# ------------------------------------------------------------ round 3
def s_fear_vs_pref(cr, t, d, A, C):
    tri_bg(cr, 0.4)
    line(cr, CX, 150, CX, 900, WHITE, 3, 0.2)
    # left: shyness = fear
    tag(cr, 500, 190, "SHYNESS = FEAR", RED, WHITE, 42, prog(t, 0.05))
    shake = 4 * math.sin(t * 30)
    person(cr, 500 + shake, 880, 1.3, face="shock", la=-20, ra=20)
    for i, x in enumerate([260, 740]):
        cr.save(); circle(cr, x, 470, 60); fillc(cr, PANEL); circle(cr, x - 18, 465, 9); fillc(cr, RED); circle(cr, x + 18, 465, 9); fillc(cr, RED); cr.restore()
    text(cr, "\"they'll judge me\"", 500, 360, 32, GREY, prog(t, 0.15 * d))
    # right: introversion = preference
    k = 0.45 * d
    g = prog(t, k)
    tag(cr, 1420, 190, "INTROVERSION = PREFERENCE", IC, DARK, 36, g)
    if g > 0:
        # armchair + book + lamp
        rrect(cr, 1250, 720, 320, 110, 30); fillc(cr, (0.45, 0.3, 0.3), g)
        rrect(cr, 1240, 600, 70, 230, 30); fillc(cr, (0.45, 0.3, 0.3), g)
        who(cr, "I", 1420, 830, 1.2, face="happy", sit=True, la=-100, ra=-100, le=-140, re=-140, a=g)
        rrect(cr, 1450, 600, 90, 60, 6); fillc(cr, WHITE, g)
        line(cr, 1690, 830, 1690, 520, WHITE, 6, g); cr.move_to(1640, 520); cr.line_to(1740, 520); cr.line_to(1710, 460); cr.line_to(1670, 460); cr.close_path(); fillc(cr, GOLD, g)
        glow(cr, 1690, 540, 200, GOLD, 0.3 * g)
        text(cr, "\"I like it here\"", 1420, 360, 32, GREY, prog(t, k + 0.4))


def s_speech_home(cr, t, d, A, C):
    k = 0.5 * d
    if t < k:
        # stage, podium, applause
        rrect(cr, 300, 760, 1320, 60, 10); fillc(cr, (0.4, 0.3, 0.25))
        rrect(cr, 880, 580, 160, 180, 12); fillc(cr, PANEL); rrect(cr, 880, 580, 160, 180, 12); strokec(cr, GOLD, 3, 0.6)
        who(cr, "I", 960, 760, 1.4, face="happy", ra=-150, la=40)
        for i in range(10):
            person(cr, 260 + i * 160, 960, 0.5, face="happy", la=150 if (int(t * 6) + i) % 2 else 120, ra=-150, a=0.6, head_only=False)
        tag(cr, 960, 220, "GREAT SPEECH", GOLD, DARK, 46, prog(t, 0.1))
    else:
        g = prog(t, k)
        house(cr, 1350, 820, 1.6, WHITE, g, lit=0.3)
        who(cr, "I", 700, 840, 1.5, face="tired", a=g, sit=False, la=8, ra=-8)
        battery(cr, 700, 300, 240, 100, 0.06, g, None)
        text(cr, "SOCIAL BATTERY", 700, 430, 32, GREY, g)
        tag(cr, 1350, 330, "TALKS TO NOBODY", IC, DARK, 40, prog(t, k + 0.3))


def s_shy_extro(cr, t, d, A, C):
    # group laughing on right, shy extrovert on left
    for i, x in enumerate([1180, 1360, 1540]):
        person(cr, x, 870, 1.1, face="happy", la=30 + 20 * math.sin(t * 5 + i), ra=-140 if i == 1 else -30)
    music_notes(cr, 1360, 500, t, 0.6, GOLD, 4)
    who(cr, "E", 460 + 25 * math.sin(t * 2), 880, 1.3, face="strain", la=10, ra=-10)
    with pop(cr, 460, 360, popin(t, 0.2 * d)):
        thought(cr, 460, 360, 480, 140, 470, 560); text(cr, "I wish I was there...", 460, 372, 32, WHITE)
    # dashed path that never gets walked
    cr.set_dash([16, 14]); line(cr, 620, 870, 1060, 870, EC, 5, prog(t, 0.45 * d)); cr.set_dash([])
    cross(cr, 840, 760, 40, prog(t, 0.65 * d, 0.4))
    tag(cr, 840, 200, "SHY EXTROVERT", EC, DARK, 44, prog(t, 0.05))


def s_leave_early(cr, t, d, A, C):
    # party room left, door right
    for i, x in enumerate([300, 470, 640]):
        person(cr, x, 860, 1.0, face="happy", la=40, ra=-150 if i % 2 else -40)
    music_notes(cr, 470, 520, t, 0.6, GOLD, 3)
    door(cr, 1600, 860)
    f = eio(lin(t, 0.35 * d, 0.85 * d))
    x = mix(900, 1560, f)
    who(cr, "I", x, 860, 1.2, face="happy", **(walk_pose(t, 7, 20) if 0 < f < 1 else {}))
    clock_face(cr, 1100, 330, 110, 9.5)
    tag(cr, 1100, 500, "9:30 PM", PANEL, WHITE, 34)
    tag(cr, 640, 200, "RELAXED · STILL LEAVING EARLY", IC, DARK, 36, prog(t, 0.1))


def s_scoreboard3(cr, t, d, A, C):
    rrect(cr, 360, 240, 1200, 520, 30); fillc(cr, PANEL); rrect(cr, 360, 240, 1200, 520, 30); strokec(cr, GOLD, 4, 0.6)
    text(cr, "SCOREBOARD", CX, 320, 44, GOLD)
    for i, k in enumerate(["I", "A", "E"]):
        x = 600 + i * 360
        text(cr, NAMES3[k], x, 420, 36, COLS[k])
        who(cr, k, x, 700, 0.8, face="happy" if k == "A" and t > 0.6 * d else "neutral")
    if t > 0.6 * d:
        glow(cr, 960, 560, 200, AC, 0.35 * (0.6 + 0.4 * math.sin(t * 4)))
        arrow(cr, 960, 860, 960, 790, AC, 8, prog(t, 0.6 * d))
        tag(cr, 960, 880, "QUIETLY WINNING", AC, DARK, 34, prog(t, 0.6 * d))


# ------------------------------------------------------------ round 4
def s_coffee_line(cr, t, d, A, C):
    # coffee counter
    rrect(cr, 1400, 520, 360, 340, 16); fillc(cr, (0.4, 0.28, 0.2))
    text(cr, "COFFEE", 1580, 600, 40, GOLD)
    k = 0.5 * d
    person(cr, 1200, 880, 1.2, face="happy" if t > 0.3 * d else "neutral", look=-1)
    who(cr, "E", 880, 880, 1.3, face="happy", ra=-120, re=-150)
    with pop(cr, 760, 420, popin(t, 0.15 * d)):
        speech(cr, 760, 420, "Love your jacket!", 32, EC, DARK, tail=(860, 560))
    if t > k:
        phone(cr, 420, 540, 2.0, glow_a=prog(t, k))
        with pop(cr, 420, 470, popin(t, k + 0.2)):
            rrect(cr, 315, 400, 210, 150, 14); fillc(cr, WHITE)
            text(cr, "GROUP CHAT", 420, 450, 24, DARK); text(cr, "+1 NEW", 420, 510, 34, GREEN)
        tag(cr, 420, 220, "BY FRIDAY", GOLD, DARK, 40, prog(t, k))


def s_friend_circles(cr, t, d, A, C):
    tri_bg(cr, 0.4)
    # left: 3 deep friends
    who(cr, "I", 440, 840, 1.0, face="happy")
    for i, x in enumerate([240, 640, 800]):
        person(cr, x, 840, 0.9, face="happy", look=(1 if x < 440 else -1), a=prog(t, 0.2 + i * 0.15))
        heart(cr, x, 500, 24, IC, prog(t, 0.55 + i * 0.15))
    tag(cr, 520, 230, "3 DEEP FRIENDS", IC, DARK, 40, prog(t, 0.1))
    # right: 30 "hey...name?"
    k = 0.45 * d
    rnd = random.Random(7)
    for i in range(30):
        x = 1120 + (i % 6) * 110 + rnd.random() * 20; y = 420 + (i // 6) * 100
        circle(cr, x, y, 26); fillc(cr, WHITE, 0.35 * prog(t, k + i * 0.02))
    tag(cr, 1400, 230, "30 WHO KNOW YOUR NAME", GREY, DARK, 34, prog(t, k))
    if t > 0.8 * d:
        cross(cr, 1400, 650, 70, prog(t, 0.8 * d, 0.4))


def s_group_vs_one(cr, t, d, A, C):
    line(cr, CX, 150, CX, 900, WHITE, 3, 0.2)
    # group call grid
    tag(cr, 500, 190, "GROUP CALL · 10 PEOPLE", EC, DARK, 34, prog(t, 0.05))
    for i in range(10):
        x = 240 + (i % 5) * 130; y = 330 + (i // 5) * 170
        rrect(cr, x - 58, y - 70, 116, 140, 12); fillc(cr, PANEL)
        f = popin(t, 0.05 + i * 0.06)
        with pop(cr, x, y, f):
            person(cr, x, y + 10, 0.45, face="happy", head_only=True)
        if i == 3: rrect(cr, x - 58, y - 70, 116, 140, 12); strokec(cr, GREEN, 4)
    who(cr, "E", 500, 900, 0.9, face="happy", ra=-150, a=1)
    # one-on-one at 2 am
    k = 0.45 * d
    g = prog(t, k)
    tag(cr, 1420, 190, "1 PERSON · 2 AM", IC, DARK, 34, g)
    if g > 0:
        circle(cr, 1640, 330, 45); fillc(cr, (0.95, 0.92, 0.8), 0.8 * g)
        who(cr, "I", 1300, 860, 1.2, face="happy", sit=True, a=g)
        person(cr, 1560, 860, 1.2, face="happy", sit=True, look=-1, a=g)
        speech(cr, 1430, 470, "...and that's when I realized", 26, PANEL, WHITE, tail=(1330, 600), a=prog(t, k + 0.4))
        digital_clock(cr, 1430, 740, 1, a=g); text(cr, "2:00", 1430, 762, 54, RED, g)


def s_ambi_both(cr, t, d, A, C):
    k = 0.5 * d
    f = prog(t, 0.05)
    rrect(cr, 200, 200, 700, 620, 30); fillc(cr, PANEL, f)
    tag(cr, 550, 260, "WORKS THE ROOM", GOLD, DARK, 36, f)
    for i, x in enumerate([340, 760]):
        person(cr, x, 780, 0.9, face="happy", look=(1 if i == 0 else -1), a=f)
    who(cr, "A", 550, 780, 1.1, face="happy", ra=-150, la=40, a=f)
    for i in range(5):
        star(cr, 300 + i * 120, 360 + 20 * math.sin(t * 3 + i), 14, GOLD, 0.6 * f)
    g = prog(t, k)
    if g > 0:
        rrect(cr, 1020, 200, 700, 620, 30); fillc(cr, PANEL, g)
        tag(cr, 1370, 260, "THE ONE YOU CALL", AC, DARK, 36, g)
        who(cr, "A", 1250, 780, 1.1, face="neutral", ra=-160, re=-175, a=g)
        phone(cr, 1290, 560, 0.5, glow_a=0.5 * g)
        person(cr, 1540, 780, 1.0, face="sad", look=-1, a=g)
        heart(cr, 1400, 420, 34, AC, g * (0.7 + 0.3 * math.sin(t * 4)))


def s_friends_argue(cr, t, d, A, C):
    who(cr, "A", CX, 880, 1.5, face="strain" if t > 0.6 * d else "neutral")
    for i, (x, msg, col) in enumerate([(430, "SO QUIET!", IC), (1490, "SO LOUD!", EC)]):
        person(cr, x, 880, 1.2, face="angry", look=(1 if i == 0 else -1), ra=-110 if i == 0 else -20, la=20 if i == 0 else 110)
        with pop(cr, x, 400, popin(t, 0.15 * d + i * 0.25 * d)):
            speech(cr, x, 400, msg, 44, col, DARK, tail=(x, 560))
    tag(cr, CX, 200, "THEY CAN'T AGREE", AC, DARK, 44, prog(t, 0.6 * d))


# ------------------------------------------------------------ round 5
def s_sales_assume(cr, t, d, A, C):
    who(cr, "E", 560, 880, 1.6, face="happy", ra=-150, re=-170, la=60)
    for i in range(3):
        star(cr, 380 + i * 180, 300 + 15 * math.sin(t * 3 + i), 24, GOLD, prog(t, 0.1 + i * 0.1))
    tag(cr, 560, 200, "\"BORN SALESMAN\"?", EC, DARK, 44, prog(t, 0.05))
    k = 0.5 * d
    if t > k:
        with pop(cr, 1380, 500, popin(t, k)):
            rrect(cr, 1110, 300, 540, 400, 30); fillc(cr, PANEL); rrect(cr, 1110, 300, 540, 400, 30); strokec(cr, GOLD, 4, 0.6)
            text(cr, "ADAM GRANT", 1380, 400, 50, GOLD)
            text(cr, "psychologist", 1380, 460, 32, GREY)
            tag(cr, 1380, 590, "TESTED IT · 2013", WHITE, DARK, 34)


def s_sales_chart(cr, t, d, A, C):
    ox, oy = 360, 780
    line(cr, ox, oy, 1560, oy, WHITE, 3, 0.5)
    tag(cr, 640, 190, "300+ SALESPEOPLE · 3 MONTHS", PANEL, WHITE, 34, prog(t, 0.05))
    vals = {"I": 1.0, "A": 1.24, "E": 0.94}   # relative revenue: A ~24% > I, ~32% > E
    if A["phase"] == 1:
        g = 0.55 * eio(lin(t, 0.15 * d, 0.7 * d))
    else:
        g = 0.55 + 0.45 * eio(lin(t, 0.05, 0.4 * d))
    for i, k in enumerate(["I", "A", "E"]):
        x = 520 + i * 400
        h = 360 * vals[k] / 1.24 * g
        rrect(cr, x - 90, oy - h, 180, h, 12); fillc(cr, COLS[k])
        text(cr, NAMES3[k], x, oy + 55, 34, COLS[k])
        who(cr, k, x, oy - h - 10, 0.55, face="happy" if k == "A" and A["phase"] == 2 else "neutral")
    if A["phase"] == 1 and t > 0.7 * d:
        cross(cr, 1450, 290, 40, prog(t, 0.7 * d, 0.4))
        tag(cr, 1450, 190, "NOT THE EXTROVERTS", RED, WHITE, 32, prog(t, 0.7 * d))
    if A["phase"] == 2:
        with pop(cr, 1450, 190, popin(t, 0.35 * d)):
            tag(cr, 1450, 190, "+24% vs INTROVERTS", GOLD, DARK, 32)
        with pop(cr, 1450, 275, popin(t, 0.6 * d)):
            tag(cr, 1450, 275, "+32% vs EXTROVERTS", GOLD, DARK, 32)
        text(cr, "revenue · Grant (2013)", 1500, 880, 24, GREY, 0.7)


def s_talk_listen(cr, t, d, A, C):
    tt = [0.05 * d, 0.3 * d, 0.6 * d]
    for i, k in enumerate(["E", "I", "A"]):
        x = 420 + i * 540
        f = popin(t, tt[i])
        if f <= 0: continue
        with pop(cr, x, 560, f):
            rrect(cr, x - 240, 220, 480, 680, 30); fillc(cr, PANEL); rrect(cr, x - 240, 220, 480, 680, 30); strokec(cr, COLS[k], 4, 0.7)
            text(cr, NAMES3[k], x, 290, 36, COLS[k])
            who(cr, k, x, 870, 1.1, face={"E": "happy", "I": "strain", "A": "happy"}[k], ra=-150 if k == "E" else -20)
            lab = {"E": "TALKS TOO MUCH", "I": "DOESN'T ASK", "A": "TALKS + LISTENS"}[k]
            tag(cr, x, 370, lab, RED if k != "A" else GREEN, WHITE if k != "A" else DARK, 28)
            if k == "A": check(cr, x, 460, 40, prog(t, tt[2] + 0.4, 0.4), GREEN, 10)
            else: cross(cr, x, 460, 34, prog(t, tt[i] + 0.4, 0.4))


# ------------------------------------------------------------ round 6
def s_mask_switch(cr, t, d, A, C):
    p = 0.5 + 0.5 * math.sin(t * 2.2)
    k = "I" if p < 0.5 else "E"
    who(cr, k, CX, 880, 1.7, face="neutral" if k == "I" else "happy", ra=-20 if k == "I" else -150)
    # flip arrows
    cr.new_path(); cr.arc(CX, 520, 330, math.pi * 1.1, math.pi * 1.6); strokec(cr, GOLD, 6, 0.7)
    cr.new_path(); cr.arc(CX, 520, 330, math.pi * 1.9, math.pi * 2.4); strokec(cr, GOLD, 6, 0.7)
    text(cr, "INTROVERT", 460, 300, 44, IC, 1 - p * 0.6); text(cr, "EXTROVERT", 1460, 300, 44, EC, 0.4 + p * 0.6)
    with pop(cr, CX, 180, popin(t, 0.2)):
        tag(cr, CX, 180, "CAN YOU JUST SWITCH?", GOLD, DARK, 44)


def s_lab_act(cr, t, d, A, C):
    # lab instructions card
    board(cr, 560, 480, 640, 520, "LAB INSTRUCTIONS")
    for i, it in enumerate(["Act BOLD", "Act TALKATIVE", "Act OUTGOING"]):
        f = prog(t, 0.1 * d + i * 0.4)
        checkbox(cr, 340, 380 + i * 110, 44, prog(t, 0.1 * d + i * 0.4 + 0.3, 0.3), f)
        text(cr, it, 390, 395 + i * 110, 42, WHITE, f, "l")
    text(cr, "Carleton University", 560, 820, 30, GREY, prog(t, 0.05))
    k = 0.5 * d
    for i, k3 in enumerate(["I", "A", "E"]):
        x = 1160 + i * 220
        who(cr, k3, x, 860, 0.95, face="happy" if t > k else "neutral", ra=-150 if t > k else -20)
    if t > k:
        with pop(cr, 1380, 360, popin(t, k)):
            tag(cr, 1380, 360, "ALMOST EVERYONE ENJOYED IT", GREEN, DARK, 30)
        tag(cr, 1160, 470, "EVEN INTROVERTS", IC, DARK, 26, prog(t, k + 0.5))


def s_week_tired(cr, t, d, A, C):
    days = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]
    tt = seq(t, d, 7, 0.05, 0.55)
    for i, dd in enumerate(days):
        x = 330 + i * 210; y = 330
        f = popin(t, tt[i])
        if f <= 0: continue
        with pop(cr, x, y, f):
            rrect(cr, x - 90, y - 110, 180, 220, 20); fillc(cr, PANEL)
            text(cr, dd, x, y - 60, 30, GREY)
            battery(cr, x - 10, y + 20, 110, 50, max(0.05, 0.9 - i * 0.13))
    tag(cr, CX, 170, "ONE WEEK · ACTING EXTROVERTED", EC, DARK, 36, prog(t, 0.05))
    k = 0.6 * d
    who(cr, "I", 700, 890, 1.2, face="tired" if t > k else "happy", ra=-20 if t > k else -150)
    if t > k:
        for i, it in enumerate(["MORE TIRED", "LESS LIKE MYSELF"]):
            with pop(cr, 1250, 600 + i * 110, popin(t, k + i * 0.35)):
                tag(cr, 1250, 600 + i * 110, it, RED, WHITE, 36)
        text(cr, "looking back", 1250, 850, 28, GREY, prog(t, k + 0.6))


def s_party_recover(cr, t, d, A, C):
    k = 0.45 * d
    f = prog(t, 0.05)
    rrect(cr, 200, 200, 700, 620, 30); fillc(cr, PANEL, f)
    tag(cr, 550, 260, "3 HOURS", EC, DARK, 40, f)
    who(cr, "A", 550, 780, 1.2, face="happy", ra=-150 + 25 * math.sin(t * 7), la=150, a=f)
    music_notes(cr, 550, 520, t, f, EC, 4)
    for i in range(6):
        star(cr, 280 + i * 110, 380 + 20 * math.sin(t * 4 + i), 12, GOLD, 0.6 * f)
    g = prog(t, k)
    if g > 0:
        rrect(cr, 1020, 200, 700, 620, 30); fillc(cr, PANEL, g)
        tag(cr, 1370, 260, "3 DAYS", IC, DARK, 40, g)
        rrect(cr, 1110, 640, 520, 110, 20); fillc(cr, (0.3, 0.33, 0.48), g)
        person(cr, 1370, 640, 1.0, face="tired", head_only=True, a=g)
        rrect(cr, 1150, 620, 440, 70, 20); fillc(cr, (0.5, 0.6, 0.9), g)
        text(cr, "z z z", 1500, 520 - 20 * math.sin(t * 2), 46, WHITE, 0.7 * g)


# ------------------------------------------------------------ round 7
def s_day_dial(cr, t, d, A, C):
    cards = [("BEST FRIEND", 0.85, EC), ("BOSS", 0.3, IC), ("MONDAY 8 AM", 0.15, IC), ("FRIDAY 9 PM", 0.8, EC)]
    tt = seq(t, d, 4, 0.05, 0.6)
    for i, (lab, v, col) in enumerate(cards):
        x = 330 + i * 420; y = 520
        f = popin(t, tt[i])
        if f <= 0: continue
        with pop(cr, x, y, f):
            rrect(cr, x - 190, y - 270, 380, 540, 26); fillc(cr, PANEL); rrect(cr, x - 190, y - 270, 380, 540, 26); strokec(cr, col, 3, 0.6)
            text(cr, lab, x, y - 200, fit(cr, lab, 34, 340), WHITE)
            vv = v + 0.04 * math.sin(t * 2 + i)
            for j in range(30):
                u0 = j / 30
                cr.new_path(); cr.arc(x, y + 40, 130, math.pi + u0 * math.pi, math.pi + (u0 + 1 / 30) * math.pi + 0.01)
                strokec(cr, mixc(IC, AC, u0 * 2) if u0 < 0.5 else mixc(AC, EC, (u0 - 0.5) * 2), 22)
            ang = math.pi + vv * math.pi
            line(cr, x, y + 40, x + math.cos(ang) * 105, y + 40 + math.sin(ang) * 105, WHITE, 8)
            circle(cr, x, y + 40, 14); fillc(cr, GOLD)
            text(cr, "LOUDER" if v > 0.5 else "QUIETER", x, y + 170, 36, col)


def s_test_results(cr, t, d, A, C):
    for i, (res, col) in enumerate([("INTROVERT", IC), ("EXTROVERT", EC)]):
        x = 470 + i * 980
        f = popin(t, 0.05 * d + i * 0.3 * d)
        if f <= 0: continue
        with pop(cr, x, 450, f):
            rrect(cr, x - 260, 200, 520, 500, 24); fillc(cr, WHITE)
            text(cr, f"ONLINE TEST #{i + 1}", x, 270, 30, (0.4, 0.4, 0.5))
            for j in range(3):
                rrect(cr, x - 200, 320 + j * 60, 400, 22, 11); fillc(cr, (0.85, 0.86, 0.9))
            text(cr, "YOU ARE:", x, 560, 30, (0.4, 0.4, 0.5))
            text(cr, res, x, 630, 56, col)
    k = 0.65 * d
    who(cr, "A", CX, 900, 1.1, face="shock" if t < k else "happy")
    if t > k:
        with pop(cr, CX, 460, popin(t, k)):
            tag(cr, CX, 460, "NEAR THE MIDDLE", AC, DARK, 40)


def s_plan_life(cr, t, d, A, C):
    line(cr, CX, 150, CX, 900, WHITE, 3, 0.2)
    who(cr, "I", 500, 880, 1.4, face="happy")
    with pop(cr, 500, 330, popin(t, 0.1 * d)):
        rrect(cr, 270, 220, 460, 220, 24); fillc(cr, PANEL); rrect(cr, 270, 220, 460, 220, 24); strokec(cr, IC, 4)
        text(cr, "PARTY 8 PM", 500, 300, 40, WHITE); tag(cr, 500, 380, "EXIT: 10:30", IC, DARK, 36)
    k = 0.5 * d
    g = prog(t, k)
    if g > 0:
        who(cr, "E", 1300, 880, 1.4, face="happy", ra=-160, re=-175, a=g)
        phone(cr, 1345, 640, 0.45, glow_a=0.4 * g)
        with pop(cr, 1420, 330, popin(t, k)):
            rrect(cr, 1170, 220, 500, 220, 24); fillc(cr, PANEL); rrect(cr, 1170, 220, 500, 220, 24); strokec(cr, EC, 4)
            text(cr, "10 HRS ALONE?", 1420, 300, 40, WHITE); tag(cr, 1420, 380, "CALL A FRIEND", EC, DARK, 36)


# ------------------------------------------------------------ quiz / outro
def s_quiz(cr, t, d, A, C):
    tag(cr, CX, 170, "QUICK TEST", GOLD, DARK, 50, prog(t, 0.05))
    rrect(cr, 360, 250, 1200, 420, 30); fillc(cr, PANEL); rrect(cr, 360, 250, 1200, 420, 30); strokec(cr, WHITE, 3, 0.3)
    tt = seq(t, d, len(A["lines"]), 0.1, 0.5)
    for i, l in enumerate(A["lines"]):
        f = popin(t, tt[i])
        if f > 0:
            with pop(cr, 500, 350 + i * 115, f):
                circle(cr, 470, 338 + i * 115, 14); fillc(cr, GOLD)
                text(cr, l, 510, 355 + i * 115, fit(cr, l, 50, 1000), WHITE, 1, "l")
    k = 0.65 * d
    if t > k:
        for i, k3 in enumerate(["I", "A", "E"]):
            who(cr, k3, 640 + i * 320, 900, 0.7, face="neutral", a=prog(t, k + i * 0.15))
        text(cr, "?", 800, 790, 70, GOLD, prog(t, k)); text(cr, "?", 1120, 790, 70, GOLD, prog(t, k + 0.2))


def s_quiz_answer(cr, t, d, A, C):
    k = {"AMBIVERT": "A", "INTROVERT": "I", "EXTROVERT": "E"}[A["ans"]]; col = COLS[k]
    glow(cr, CX, 600, 420, col, 0.25)
    who(cr, k, CX, 900, 1.6, face="happy")
    with pop(cr, CX, 220, popin(t, 0.05, 0.5)):
        cr.save(); cr.translate(CX, 220); cr.rotate(-0.05)
        font(cr, 90, True); w = tw(cr, A["ans"])
        rrect(cr, -w / 2 - 30, -70, w + 60, 120, 12); strokec(cr, col, 9)
        text(cr, A["ans"], 0, 30, 90, col); cr.restore()
    tag(cr, CX, 360, A["why"], PANEL, WHITE, 32, prog(t, 0.5))


def s_three_final(cr, t, d, A, C):
    tri_bg(cr)
    tt = [0.05 * d, 0.3 * d, 0.55 * d]
    labs = {"I": "CHARGES IN THE QUIET", "E": "CHARGES IN THE CROWD", "A": "SWITCHES SIDES"}
    for i, k in enumerate(["I", "E", "A"]):
        x = [430, 1490, 960][i]
        f = popin(t, tt[i])
        if f <= 0: continue
        with pop(cr, x, 600, f):
            glow(cr, x, 600, 240, COLS[k], 0.25)
            who(cr, k, x, 880, 1.3, face="happy")
            tag(cr, x, 300, NAMES3[k], COLS[k], DARK, 40)
            text(cr, labs[k], x, 380, 28, WHITE)
    if t > 0.8 * d:
        text(cr, "WHICH ONE ARE YOU?", CX, 180, 56, GOLD, prog(t, 0.8 * d))


SCENES = dict(_V3)
SCENES.update({k[2:]: v for k, v in globals().items() if k.startswith("s_")})


# ------------------------------------------------------------ added beats
def s_concert_morning(cr, t, d, A, C):
    f = prog(t, 0.05)
    rrect(cr, 200, 200, 700, 620, 30); fillc(cr, PANEL, f)
    tag(cr, 550, 260, "CONCERT", EC, DARK, 38, f)
    for i in range(5):
        an = -0.5 + i * 0.25 + 0.15 * math.sin(t * 2 + i)
        cr.move_to(550, 320); cr.line_to(550 + math.sin(an) * 420, 760); cr.line_to(550 + math.sin(an + 0.08) * 420, 760); cr.close_path()
        fillc(cr, [GOLD, EC, IC, AC, GOLD][i], 0.12 * f)
    who(cr, "I", 550, 780, 1.1, face="happy", ra=-150 + 20 * math.sin(t * 6), a=f)
    music_notes(cr, 550, 500, t, f, GOLD, 4)
    k = 0.45 * d
    g = prog(t, k)
    if g > 0:
        rrect(cr, 1020, 200, 700, 620, 30); fillc(cr, PANEL, g)
        tag(cr, 1370, 260, "NEXT MORNING", IC, DARK, 38, g)
        sun(cr, 1600, 380, 50, t, g)
        table(cr, 1370, 700, 300)
        who(cr, "I", 1250, 780, 1.0, face="tired", sit=True, a=g)
        rrect(cr, 1400, 650, 50, 50, 8); fillc(cr, WHITE, g)
        text(cr, "shh...", 1450, 500, 40, GREY, g)
    if t > 0.75 * d:
        tag(cr, CX, 880, "THE BRAIN RAN HOT", RED, WHITE, 36, prog(t, 0.75 * d))


def s_circles_compare(cr, t, d, A, C):
    line(cr, CX, 150, CX, 900, WHITE, 3, 0.2)
    tag(cr, 500, 200, "WIDE CIRCLE", EC, DARK, 40, prog(t, 0.05))
    who(cr, "E", 500, 640, 0.8, face="happy")
    rnd = random.Random(3)
    for i in range(14):
        an = i / 14 * 2 * math.pi
        x = 500 + math.cos(an) * 300; y = 540 + math.sin(an) * 230
        circle(cr, x, y, 18); fillc(cr, WHITE, 0.4 * prog(t, 0.1 + i * 0.03))
    tag(cr, 500, 860, "OPENS DOORS", EC, DARK, 32, prog(t, 0.3 * d))
    k = 0.5 * d
    g = prog(t, k)
    tag(cr, 1420, 200, "SMALL CIRCLE", IC, DARK, 40, g)
    if g > 0:
        lift = 30 * eio(lin(t, k + 0.4, k + 1.4))
        who(cr, "I", 1420, 640 - lift, 1.0, face="happy", a=g)
        for i, x in enumerate([1260, 1580]):
            person(cr, x, 820, 1.0, face="happy", look=(1 if i == 0 else -1), ra=-150 if i == 0 else -20, la=20 if i == 0 else 150, a=g)
        person(cr, 1420, 900, 0.8, face="happy", la=165, ra=-165, a=g)
        tag(cr, 1420, 330, "HOLDS YOU UP", IC, DARK, 32, prog(t, k + 0.6))


def s_one_move(cr, t, d, A, C):
    # meeting table
    rrect(cr, 360, 770, 1200, 36, 14); fillc(cr, (0.55, 0.42, 0.32), 0.95)
    for i, x in enumerate([520, 760, 1160, 1400]):
        person(cr, x, 860, 1.0, face="neutral", sit=True, a=0.8)
    k = 0.45 * d
    up = t > k
    who(cr, "I", 960, 860, 1.1, face="happy" if up else "neutral", sit=True, ra=-170 if up else -20, re=-175 if up else -20)
    text(cr, "MEETING", CX, 210, 40, GREY, prog(t, 0.05))
    if up:
        with pop(cr, 1220, 360, popin(t, k)):
            speech(cr, 1220, 360, "Can I ask something?", 34, IC, DARK, tail=(1040, 480))
        tag(cr, 560, 360, "ONE SMALL MOVE", GOLD, DARK, 38, prog(t, k + 0.4))


def s_other_hand(cr, t, d, A, C):
    for i, (lab, col, shaky) in enumerate([("USUAL HAND", GREEN, 0), ("OTHER HAND", EC, 1)]):
        x0 = 260 + i * 760
        rrect(cr, x0, 220, 640, 440, 24); fillc(cr, WHITE)
        text(cr, lab, x0 + 320, 290, 36, DARK)
        f = lin(t, 0.15 * d + i * 0.25 * d, 0.55 * d + i * 0.25 * d)
        rnd = random.Random(9)
        cr.move_to(x0 + 60, 470)
        n = int(60 * f)
        for j in range(1, n + 1):
            x = x0 + 60 + j * 8.6
            y = 470 + 40 * math.sin(j * 0.45) + (rnd.random() - 0.5) * 34 * shaky
            cr.line_to(x, y)
        if n: strokec(cr, (0.15, 0.2, 0.4), 6)
        if i == 1 and n:
            text(cr, "...possible", x0 + 320, 610, 30, (0.4, 0.4, 0.5))
    k = 0.65 * d
    battery(cr, 1600, 830, 180, 70, max(0.1, 0.8 - 0.7 * lin(t, k, d)))
    who(cr, "I", 580, 920, 0.75, face="tired" if t > k else "strain")
    tag(cr, 1220, 830, "YOU FEEL IT LATER", RED, WHITE, 32, prog(t, k))


def s_battery_question(cr, t, d, A, C):
    lvl = 0.5 + 0.45 * math.sin(t * 1.4)
    battery(cr, CX, 520, 560, 240, lvl)
    with pop(cr, CX, 520, popin(t, 0.45 * d)):
        circle(cr, CX, 520, 90); fillc(cr, GOLD); text(cr, "?", CX, 560, 120, DARK)
    text(cr, "NOT \"WHICH ONE IS BETTER?\"", CX, 250, 44, GREY, prog(t, 0.05))
    tag(cr, CX, 820, "WHAT DOES MY BATTERY NEED TODAY?", GOLD, DARK, 44, prog(t, 0.55 * d))


SCENES.update({k[2:]: v for k, v in globals().items() if k.startswith("s_")})
