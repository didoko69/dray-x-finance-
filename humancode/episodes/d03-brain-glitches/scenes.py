import math, random
from lib_v2scenes import *
from lib_v3scenes import tag, heart
from lib_v3scenes import SCENES as _V3

CX = 960
CYAN = (0.35, 0.85, 1.0)
MAG = (1.0, 0.35, 0.65)
CARRED = (0.9, 0.22, 0.25)
GNAMES = ["", "EVERYWHERE", "THE SPOTLIGHT", "THE BAD ECHO", "THE ANCHOR", "THE YES MAN",
          "I KNEW IT", "THE GORILLA", "THE REWRITE", "THE FAKE REASON", "THE BLIND SPOT"]


# ------------------------------------------------------------ helpers
def gtext(cr, s, x, y, size, col=WHITE, t=0.0, a=1.0, amt=1.0):
    """glitchy RGB-split text"""
    j = math.sin(t * 23) * math.sin(t * 7.1)
    off = (4 + 8 * max(0, j)) * amt
    text(cr, s, x - off, y, size, MAG, 0.55 * a)
    text(cr, s, x + off, y + off * 0.3, size, CYAN, 0.55 * a)
    text(cr, s, x, y, size, col, a)


def fit(cr, s, size, maxw):
    font(cr, size, True)
    w = tw(cr, s)
    return size if w <= maxw else size * maxw / w


def speech(cr, x, y, s, size=34, col=PANEL, tcol=WHITE, tail=None, a=1.0):
    font(cr, size, True); w = tw(cr, s) + 60
    bubble(cr, x, y, w, size * 2.2, col=col, border=col if col != PANEL else WHITE, tail=tail, a=a)
    text(cr, s, x, y + size * 0.35, size, tcol, a)


def scanlines(cr, t, a=0.06):
    y0 = (t * 120) % 12
    for i in range(int(H / 12) + 1):
        cr.rectangle(0, y0 + i * 12, W, 2)
    fillc(cr, WHITE, a)


def car(cr, x, y, s=1.0, col=CARRED, a=1.0, flip=False):
    cr.save(); cr.translate(x, y); cr.scale(-s if flip else s, s)
    rrect(cr, -110, -60, 220, 55, 18); fillc(cr, col, a)
    cr.move_to(-60, -58); cr.line_to(-35, -100); cr.line_to(45, -100); cr.line_to(70, -58); cr.close_path(); fillc(cr, col, a)
    cr.move_to(-48, -60); cr.line_to(-30, -90); cr.line_to(5, -90); cr.line_to(5, -60); cr.close_path(); fillc(cr, (0.6, 0.8, 1.0), 0.6 * a)
    cr.move_to(15, -60); cr.line_to(15, -90); cr.line_to(40, -90); cr.line_to(58, -60); cr.close_path(); fillc(cr, (0.6, 0.8, 1.0), 0.6 * a)
    for wx in (-65, 65):
        circle(cr, wx, -5, 24); fillc(cr, (0.1, 0.1, 0.12), a); circle(cr, wx, -5, 10); fillc(cr, GREY, a)
    circle(cr, 104, -40, 7); fillc(cr, GOLD, a)
    cr.restore()


def eye(cr, x, y, r, a=1.0, look=0.0, col=WHITE):
    cr.save(); cr.translate(x, y); cr.scale(1, 0.62)
    circle(cr, 0, 0, r); fillc(cr, col, a)
    cr.restore()
    circle(cr, x + look * r * 0.4, y, r * 0.38); fillc(cr, (0.2, 0.45, 0.8), a)
    circle(cr, x + look * r * 0.4, y, r * 0.18); fillc(cr, DARK, a)


def tshirt(cr, x, y, s=1.0, col=(0.95, 0.85, 0.3), a=1.0, face=True):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.move_to(-50, -70); cr.line_to(-90, -40); cr.line_to(-70, -10); cr.line_to(-50, -25); cr.line_to(-50, 70)
    cr.line_to(50, 70); cr.line_to(50, -25); cr.line_to(70, -10); cr.line_to(90, -40); cr.line_to(50, -70)
    cr.curve_to(25, -50, -25, -50, -50, -70); cr.close_path(); fillc(cr, col, a)
    if face:
        circle(cr, 0, 5, 26); fillc(cr, (0.85, 0.6, 0.45), a)
        cr.arc(0, -5, 28, math.pi, 2 * math.pi); fillc(cr, (0.45, 0.3, 0.15), a)
        circle(cr, -9, 4, 3); fillc(cr, DARK, a); circle(cr, 9, 4, 3); fillc(cr, DARK, a)
        cr.set_line_width(3); cr.set_source_rgba(*DARK, a); cr.new_path(); cr.arc(0, 10, 9, 0.15 * math.pi, 0.85 * math.pi); cr.stroke()
    cr.restore()


def gorilla(cr, x, y, s=1.0, a=1.0, thump=0.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    col = (0.12, 0.12, 0.14)
    for lx in (-28, 28):
        rrect(cr, lx - 18, -90, 36, 90, 14); fillc(cr, col, a)
    cr.save(); cr.translate(0, -150); cr.scale(1, 1.1); circle(cr, 0, 0, 72); fillc(cr, col, a); cr.restore()
    ay = -175 + 12 * thump
    for sx in (-1, 1):
        line(cr, sx * 60, -200, sx * 22, ay, col, 34, a)
        circle(cr, sx * 22, ay, 20); fillc(cr, (0.2, 0.2, 0.22), a)
    circle(cr, 0, -255, 42); fillc(cr, col, a)
    cr.save(); cr.translate(0, -245); cr.scale(1, 0.75); circle(cr, 0, 0, 26); fillc(cr, (0.35, 0.3, 0.3), a); cr.restore()
    circle(cr, -13, -266, 5); fillc(cr, WHITE, a); circle(cr, 13, -266, 5); fillc(cr, WHITE, a)
    cr.restore()


def ball(cr, x, y, r=18, a=1.0):
    circle(cr, x, y, r); fillc(cr, (0.95, 0.55, 0.2), a)
    line(cr, x - r, y, x + r, y, DARK, 2, a); line(cr, x, y - r, x, y + r, DARK, 2, a)


def jar(cr, x, y, s, col, label, a=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    rrect(cr, -60, -80, 120, 150, 22); fillc(cr, col, a)
    rrect(cr, -66, -104, 132, 34, 8); fillc(cr, GOLD, a)
    rrect(cr, -46, -30, 92, 56, 8); fillc(cr, WHITE, 0.9 * a)
    cr.restore()
    text(cr, label, x, y + 8 * s, 18 * s, DARK, a)


def face_photo(cr, x, y, w, h, hair, earrings=False, a=1.0, label=None):
    rrect(cr, x - w / 2, y - h / 2, w, h, 16); fillc(cr, WHITE, a)
    rrect(cr, x - w / 2 + 14, y - h / 2 + 14, w - 28, h - 70, 10); fillc(cr, (0.75, 0.82, 0.92), a)
    fx, fy = x, y - 30
    cr.save(); cr.translate(fx, fy - 10); cr.scale(1, 1.1); circle(cr, 0, 0, 74); fillc(cr, hair, a); cr.restore()
    cr.rectangle(fx - 74, fy - 10, 148, 110); fillc(cr, hair, a)
    cr.save(); cr.translate(fx, fy); cr.scale(1, 1.2); circle(cr, 0, 0, 52); fillc(cr, (0.93, 0.76, 0.62), a); cr.restore()
    circle(cr, fx - 18, fy - 6, 5); fillc(cr, DARK, a); circle(cr, fx + 18, fy - 6, 5); fillc(cr, DARK, a)
    cr.set_line_width(4); cr.set_source_rgba(0.7, 0.3, 0.35, a); cr.new_path(); cr.arc(fx, fy + 18, 14, 0.2 * math.pi, 0.8 * math.pi); cr.stroke()
    if earrings:
        for sx in (-1, 1):
            circle(cr, fx + sx * 54, fy + 26, 9); fillc(cr, GOLD, a)
    if label: text(cr, label, x, y + h / 2 - 22, 30, DARK, a)


# ------------------------------------------------------------ level card
def s_level_card(cr, t, d, A, C):
    n = A["n"]
    f = prog(t, 0.0, 0.5)
    scanlines(cr, t, 0.03)
    sx = mix(-400, 2400, lin(t, 0, 0.7))
    g = cairo.LinearGradient(sx - 400, 0, sx, 0)
    g.add_color_stop_rgba(0, *CYAN, 0); g.add_color_stop_rgba(1, *CYAN, 0.35)
    cr.set_source(g); cr.rectangle(sx - 400, 430, 400, 8); cr.fill()
    text(cr, "GLITCH", mix(180, 260, f), 330, 56, GOLD, f, "l")
    with pop(cr, 360, 480, popin(t, 0.1, 0.5)):
        gtext(cr, f"{n}", 360, 560, 300, WHITE, t, 1, 0.8 if t < 0.8 else 0.2)
    name = A["name"]
    size = fit(cr, name, 100, 960)
    font(cr, size, True); w = tw(cr, name)
    x0 = mix(180, 260, prog(t, 0.25, 0.5))
    gtext(cr, name, x0 + w / 2, 720, size, WHITE, t, prog(t, 0.25, 0.5), 0.3)
    rrect(cr, 260, 760, 180 * prog(t, 0.4, 0.5), 10, 5); fillc(cr, GOLD)
    pos = (n - 1) + eio(lin(t, 0.3, 1.2))
    draw_stairs(cr, 1480, 900, 58, 48, n if t > 0.8 else n - 1, pos, t, hl_col=CYAN, face="shock" if t > 1.2 and n >= 7 else ("neutral" if t < 1.2 else "happy"))


# ------------------------------------------------------------ hook
def s_awkward_replay(cr, t, d, A, C):
    # bedroom at night: person in bed, thought bubble replaying a moment
    rrect(cr, 180, 200, 300, 240, 14); fillc(cr, (0.05, 0.07, 0.14)); rrect(cr, 180, 200, 300, 240, 14); strokec(cr, WHITE, 4, 0.35)
    circle(cr, 410, 260, 30); fillc(cr, (0.95, 0.92, 0.8), 0.85)
    digital_clock(cr, 330, 560, 1)
    text(cr, "2:00 AM", 330, 582, 56, RED, 0.6 + 0.4 * abs(math.sin(t * 2)))
    # bed
    rrect(cr, 560, 720, 760, 120, 30); fillc(cr, (0.25, 0.28, 0.42))
    rrect(cr, 560, 660, 140, 120, 30); fillc(cr, (0.3, 0.33, 0.48))
    person(cr, 640, 700, 0.9, face="strain", head_only=True)
    rrect(cr, 690, 690, 620, 70, 30); fillc(cr, (0.45, 0.55, 0.85))
    # thought bubble replay
    k = 0.2 * d
    f = popin(t, k)
    if f > 0:
        with pop(cr, 1240, 360, f):
            thought(cr, 1240, 360, 760, 330, 720, 600)
            # mini scene: person waving at someone who waved at someone else
            loop = (t * 0.8) % 1
            person(cr, 1080, 470, 0.7, face="happy", ra=-150 + 20 * math.sin(t * 8))
            person(cr, 1400, 470, 0.7, face="neutral", look=1)
            text(cr, "REPLAY", 1240, 260, 30, GOLD)
            for i in range(3):
                circle(cr, 1190 + i * 50, 300, 8); fillc(cr, RED if int(t * 2) % 3 == i else GREY)
    text(cr, "3 YEARS AGO", 1240, 580, 34, GREY, prog(t, 0.45 * d))
    if t > 0.6 * d:
        for i in range(3):
            tx = 1500 + 60 * math.sin(t + i); ty = 640 + i * 70
            text(cr, "WHY DID I SAY THAT", tx, ty, 26, WHITE, 0.25 + 0.2 * i)


def s_nobody_remembers(cr, t, d, A, C):
    # you on stage-ish with eyes around; then the eyes close / people busy
    k = 0.45 * d
    after = t > k
    person(cr, CX, 860, 1.5, face="shock" if not after else "neutral")
    for i in range(6):
        ang = math.pi * (0.1 + 0.8 * i / 5)
        x = CX + math.cos(ang) * 620; y = 560 - math.sin(ang) * 300
        if not after:
            with pop(cr, x, y, popin(t, 0.1 + i * 0.08)):
                eye(cr, x, y, 50, look=(CX - x) / 600)
        else:
            f = prog(t, k + i * 0.08)
            person(cr, x, y + 180, 0.7, face="neutral", ra=-120, re=-170, a=f)
            if f > 0: phone(cr, x + 30, y + 40, 0.3, scroll=t * 2)
    tag(cr, CX, 190, "\"EVERYONE REMEMBERS\"" if not after else "ALMOST NOBODY DOES", RED if not after else GOLD, WHITE if not after else DARK, 44)


def s_brain_shortcuts(cr, t, d, A, C):
    glow(cr, 560, 520, 300, MAG, 0.18)
    brain(cr, 560, 540, 2.6)
    # incoming info arrows
    rnd = random.Random(3)
    for i in range(14):
        p = (t * 0.5 + i / 14) % 1
        y = 220 + rnd.random() * 640
        x = mix(-40, 380, p)
        rrect(cr, x, y, 60, 22, 8); fillc(cr, rnd.choice([CYAN, GOLD, WHITE, MAG]), 0.6 * (1 - p) + 0.2)
    text(cr, "TOO MUCH INFO", 560, 200, 40, GREY, prog(t, 0.05))
    # shortcut path
    k = 0.3 * d
    f = lin(t, k, k + 1.2)
    if f > 0:
        cr.set_dash([22, 14]); line(cr, 860, 600, 860 + 760 * f, 600, GOLD, 8, 1); cr.set_dash([])
        tag(cr, 1240, 520, "SHORTCUT", GOLD, DARK, 40, prog(t, k))
        line(cr, 860, 600, 1100, 820, WHITE, 6, 0.25); line(cr, 1100, 820, 1400, 820, WHITE, 6, 0.25); line(cr, 1400, 820, 1620, 600, WHITE, 6, 0.25)
        text(cr, "the long way", 1250, 870, 26, GREY, f)
    k2 = 0.7 * d
    if t > k2:
        with pop(cr, 1500, 330, popin(t, k2)):
            gtext(cr, "SOMETIMES IT LIES", 1350, 340, 48, RED, t)


def s_glitch_ladder(cr, t, d, A, C):
    m = A["mode"]; sw, sh = 104, 58; cx, gy = 1000, 900
    x0 = cx - 5 * sw
    if m == "reveal":
        built = lin(t, 0.2, 0.55 * d) * 10
        draw_stairs(cr, cx, gy, sw, sh, 0, 0, t, built=built)
        text(cr, "HARMLESS", x0 + 50, gy + 0 - 140, 30, GREEN, prog(t, 0.3 * d))
        f = prog(t, 0.6 * d)
        if f > 0:
            x = x0 + 9 * sw + sw / 2; y = gy - 10 * sh
            text(cr, "CHANGES YOUR MEMORY", x - 160, y - 120, 32, RED, f)
            for i in range(3):
                gx = x0 + (7 + i) * sw + sw / 2
                gtext(cr, "!", gx, gy - (8 + i) * sh - 20, 50, RED, t + i, f)
    elif m == "question":
        draw_stairs(cr, cx, gy, sw, sh, 0, 0, t, hl=(1, 2, 3), hl_col=CYAN)
        n = 3; x = x0 + n * sw; y = gy - n * sh
        cr.set_dash([14, 10]); line(cr, x, y - 10, x, 260, RED, 4, prog(t, 0.2)); cr.set_dash([])
        with pop(cr, x, 210, popin(t, 0.2)):
            rrect(cr, x - 290, 160, 580, 90, 20); fillc(cr, RED, 0.9)
            text(cr, "MOST PEOPLE STOP HERE", x, 220, 36, WHITE)
        k = 0.5 * d
        x = x0 + 9 * sw + sw / 2; y = gy - 10 * sh
        pulse = 1 + 0.08 * math.sin(t * 5)
        glow(cr, x, y - 90, 200, GOLD, 0.45 * prog(t, k))
        with pop(cr, x, y - 90, popin(t, k) * pulse):
            gtext(cr, "?", x, y - 50, 150, GOLD, t)
        text(cr, "FOOLING YOU RIGHT NOW", x - 180, y - 210, 34, GOLD, prog(t, k + 0.3))
    elif m == "highlight":
        draw_stairs(cr, cx, gy, sw, sh, A["at"], A["at"], t, hl=(4, 5, 6, 7, 8, 9, 10), hl_col=CYAN)
        with pop(cr, 1100, 200, popin(t, 0.35 * d)):
            rrect(cr, 700, 150, 800, 96, 22); fillc(cr, CYAN, 0.9)
            text(cr, "NOW THEY CHANGE YOUR DECISIONS", 1100, 212, 34, DARK)
    elif m == "outro":
        draw_stairs(cr, cx, gy, sw, sh, 0, 0, t)
        for i, (n, lab) in enumerate([(2, "SPOTLIGHT"), (3, "BAD ECHO"), (8, "REWRITE")]):
            ti = d * (0.2 + 0.25 * i)
            f = popin(t, ti)
            x = x0 + (n - 1) * sw + sw / 2; y = gy - n * sh
            if f > 0:
                with pop(cr, x, y - 70, f):
                    circle(cr, x, y - 70, 42); fillc(cr, GOLD); text(cr, "?", x, y - 50, 56, DARK)
                ly = y - 140 - (60 if n == 3 else 0)
                text(cr, lab, x + (-40 if n == 2 else 0), ly, 28, GOLD, prog(t, ti))
        text(cr, "WHICH ONE FOOLS YOU?", 640, 250, 54, WHITE, prog(t, 0.05))


# ------------------------------------------------------------ L1 everywhere
def s_red_cars(cr, t, d, A, C):
    ground(cr, 820, 0, W, 0.3)
    # road scrolling with cars; more red cars "noticed" over time
    k = 0.15 * d
    person(cr, 260, 820, 1.2, face="happy", ra=-60)
    car(cr, 460, 820, 1.0, CARRED)
    tag(cr, 400, 560, "MY NEW CAR", GOLD, DARK, 32, prog(t, 0.05))
    cols = [CARRED, GREY, (0.3, 0.5, 0.8), CARRED, WHITE, CARRED, (0.3, 0.6, 0.4), CARRED]
    for i, c in enumerate(cols):
        x = 2200 - ((t * 260 + i * 330) % 1700)
        if x < 700: continue
        red = c == CARRED
        car(cr, x, 720 if i % 2 else 820, 0.8, c, a=1.0 if red else 0.35)
        if red and t > k:
            with pop(cr, x, 560 if i % 2 else 660, popin(t, k)):
                circle(cr, x, 560 if i % 2 else 660, 40); strokec(cr, GOLD, 6)
                text(cr, "!", x, (560 if i % 2 else 660) + 16, 44, GOLD)
    text(cr, "SUDDENLY... EVERYWHERE", 1300, 250, 52, WHITE, prog(t, 0.4 * d))


def s_frequency_counter(cr, t, d, A, C):
    # two counters: real red cars vs noticed red cars
    board(cr, 600, 500, 620, 520, "RED CARS ON THE ROAD")
    text(cr, "SAME AS BEFORE", 600, 520, 40, GREY, prog(t, 0.1))
    for i in range(5):
        car(cr, 400 + i * 100, 680, 0.4, CARRED)
    board(cr, 1320, 500, 620, 520, "RED CARS YOU NOTICE")
    n = int(lin(t, 0.15 * d, 0.6 * d) * 47)
    gtext(cr, str(max(1, n)), 1320, 580, 150, GOLD, t)
    k = 0.65 * d
    with pop(cr, CX, 860, popin(t, k)):
        tag(cr, CX, 860, "THE FREQUENCY ILLUSION", CYAN, DARK, 46)


def s_new_word(cr, t, d, A, C):
    tag(cr, CX, 190, "YOU'LL KNOW THIS ONE IF...", PANEL, GREY, 34, prog(t, 0.05))
    rrect(cr, 640, 260, 640, 150, 20); fillc(cr, WHITE, prog(t, 0.1))
    text(cr, "NEW WORD", CX, 320, 30, GREY, prog(t, 0.1))
    text(cr, "\"serendipity\"", CX, 380, 54, DARK, prog(t, 0.1))
    days = ["MON", "WED", "FRI"]
    srcs = ["PODCAST", "A FRIEND", "A MOVIE"]
    tt = seq(t, d, 3, 0.3, 0.7)
    for i in range(3):
        x = 460 + i * 500
        f = popin(t, tt[i])
        if f <= 0: continue
        with pop(cr, x, 660, f):
            rrect(cr, x - 200, 520, 400, 280, 24); fillc(cr, PANEL); rrect(cr, x - 200, 520, 400, 280, 24); strokec(cr, GOLD, 3, 0.6)
            text(cr, days[i], x, 590, 44, GOLD)
            text(cr, srcs[i], x, 660, 36, WHITE)
            speech(cr, x, 740, "serendipity", 28, GOLD, DARK)


# ------------------------------------------------------------ L2 spotlight
def s_coffee_stain(cr, t, d, A, C):
    # spotlight on person with stain; then reveal people looking at phones
    k = 0.5 * d
    cr.move_to(CX - 60, 0); cr.line_to(CX + 60, 0); cr.line_to(CX + 260, 880); cr.line_to(CX - 260, 880); cr.close_path()
    g = cairo.LinearGradient(0, 0, 0, 880); g.add_color_stop_rgba(0, *GOLD, 0.35); g.add_color_stop_rgba(1, *GOLD, 0.05)
    cr.set_source(g); cr.fill()
    hx, hy = person(cr, CX, 870, 1.6, face="strain", col=(0.75, 0.85, 1.0))
    sf = prog(t, 0.1)
    cr.save(); cr.translate(CX + 10, 870 - 1.6 * 120); cr.scale(1.3, 1)
    circle(cr, 0, 0, 26 * sf); fillc(cr, (0.45, 0.28, 0.15), 0.9); cr.restore()
    circle(cr, CX + 46, 870 - 1.6 * 105, 9 * sf); fillc(cr, (0.45, 0.28, 0.15), 0.9)
    for i, x in enumerate([260, 520, 1400, 1660]):
        person(cr, x, 870, 1.0, face="neutral", ra=-120, re=-170, look=0)
        phone(cr, x + 30, 870 - 150, 0.3, scroll=t * 2 + i)
    if t < k:
        for i, x in enumerate([260, 520, 1400, 1660]):
            text(cr, "?", x + (40 if x < CX else -40), 560, 40, GREY, 0.5)
        tag(cr, CX, 220, "EVERYONE SEES IT", RED, WHITE, 44, prog(t, 0.2))
    else:
        tag(cr, CX, 220, "NOBODY LOOKED UP", GOLD, DARK, 44, prog(t, k))


def s_tshirt_room(cr, t, d, A, C):
    ph = A["phase"]
    # room with students at desks; one walks in wearing a face t-shirt
    for i, x in enumerate([1080, 1300, 1520, 1740]):
        y = 820 if i % 2 == 0 else 760
        person(cr, x, y, 0.9, face="neutral", sit=True, ra=-60, la=40)
        rrect(cr, x - 70, y - 70, 140, 12, 4); fillc(cr, (0.55, 0.42, 0.32))
    door(cr, 240, 860)
    if ph == 1:
        x = mix(240, 700, eio(lin(t, 0.2, 0.6 * d)))
        pose = walk_pose(t, 7, 22) if t < 0.6 * d else {}
        person(cr, x, 860, 1.3, face="strain", **pose)
        tshirt(cr, x, 860 - 1.3 * 118, 0.55)
        text(cr, "EMBARRASSING T-SHIRT", 560, 300, 40, GOLD, prog(t, 0.45 * d))
        arrow(cr, 560, 330, x + 10, 860 - 1.3 * 140, GOLD, 5, prog(t, 0.5 * d))
    else:
        person(cr, 560, 860, 1.3, face="neutral")
        tshirt(cr, 560, 860 - 1.3 * 118, 0.55)
        # guess vs reality bars (no fake numbers: tall vs short, labeled)
        f = prog(t, 0.15 * d, 0.8)
        rrect(cr, 300, 220, 560, 320, 24); fillc(cr, PANEL)
        text(cr, "HOW MANY NOTICED?", 580, 280, 32, WHITE)
        hg = 180 * f
        rrect(cr, 400, 500 - hg, 120, hg, 10); fillc(cr, RED)
        text(cr, "GUESS", 460, 530, 26, RED)
        k = 0.45 * d
        hr = 70 * prog(t, k, 0.8)
        rrect(cr, 640, 500 - hr, 120, hr, 10); fillc(cr, GOLD)
        text(cr, "REALITY", 700, 530, 26, GOLD, prog(t, k))
        if t > 0.6 * d:
            tag(cr, 1410, 300, "FAR TOO HIGH", RED, WHITE, 40, prog(t, 0.6 * d))
            for i, x in enumerate([1080, 1300, 1520, 1740]):
                y = 820 if i % 2 == 0 else 760
                thought(cr, x, y - 250, 120, 70, x - 20, y - 190, prog(t, 0.6 * d + 0.1 * i))
                text(cr, "ME", x, y - 240, 30, GOLD, prog(t, 0.6 * d + 0.1 * i))


def s_many_spotlights(cr, t, d, A, C):
    xs = [300, 640, 980, 1320, 1660]
    for i, x in enumerate(xs):
        f = prog(t, 0.1 + i * 0.12 * d / 3)
        cr.move_to(x - 30, 120); cr.line_to(x + 30, 120); cr.line_to(x + 150, 860); cr.line_to(x - 150, 860); cr.close_path()
        g = cairo.LinearGradient(0, 120, 0, 860); g.add_color_stop_rgba(0, *GOLD, 0.3 * f); g.add_color_stop_rgba(1, *GOLD, 0.04 * f)
        cr.set_source(g); cr.fill()
        person(cr, x, 860, 1.0, face=["strain", "neutral", "shock", "strain", "neutral"][i], a=0.4 + 0.6 * f)
    text(cr, "EVERYONE HAS THEIR OWN SPOTLIGHT", CX, 200, 46, WHITE, prog(t, 0.5 * d))


# ------------------------------------------------------------ L3 bad echo
def s_compliments_one_joke(cr, t, d, A, C):
    hx, hy = person(cr, CX, 880, 1.4, face="happy" if t < 0.55 * d else "sad")
    good = ["Nice jacket!", "Love it", "So cool", "Great look", "Wow!", "Stylish", "Looks great", "10/10", "Fire", "Nice!"]
    tt = seq(t, d, 10, 0.05, 0.4)
    for i, g in enumerate(good):
        f = popin(t, tt[i])
        if f <= 0: continue
        x = 300 + (i % 5) * 330; y = 230 + (i // 5) * 110
        al = max(0.25, 1 - lin(t, 0.6 * d, 0.75 * d))
        with pop(cr, x, y, f):
            tag(cr, x, y, g, GREEN, DARK, 30, al)
    k = 0.48 * d
    f = popin(t, k)
    if f > 0:
        with pop(cr, 1500, 560, f):
            speech(cr, 1500, 560, "lol what is that?", 36, RED, WHITE, tail=(1350, 640))
    if t > 0.65 * d:
        thought(cr, 560, 560, 420, 120, hx - 30, hy - 40, prog(t, 0.65 * d))
        text(cr, "\"what is that?\"", 560, 572, 34, RED, prog(t, 0.65 * d))


def s_scale_bad(cr, t, d, A, C):
    tilt = 0.28 * prog(t, 0.35 * d, 1.0)
    px, py = CX, 360
    line(cr, px, py, px, 820, WHITE, 12, 0.8)
    rrect(cr, px - 160, 800, 320, 30, 10); fillc(cr, WHITE, 0.8)
    cr.save(); cr.translate(px, py); cr.rotate(-tilt)
    line(cr, -460, 0, 460, 0, GOLD, 12)
    cr.restore()
    lx, ly = px - 460 * math.cos(tilt), py + 460 * math.sin(tilt)
    rx, ry = px + 460 * math.cos(tilt), py - 460 * math.sin(tilt)
    for (x, y, col, lab, n) in [(lx, ly, RED, "BAD", 1), (rx, ry, GREEN, "GOOD", 3)]:
        line(cr, x, y, x - 120, y + 200, WHITE, 3, 0.5); line(cr, x, y, x + 120, y + 200, WHITE, 3, 0.5)
        rrect(cr, x - 150, y + 200, 300, 30, 12); fillc(cr, WHITE, 0.7)
        if lab == "BAD":
            rrect(cr, x - 80, y + 90, 160, 110, 16); fillc(cr, col)
            text(cr, lab, x, y + 160, 40, WHITE)
        else:
            for j in range(n):
                rrect(cr, x - 130 + j * 90, y + 150, 80, 50, 10); fillc(cr, col)
            text(cr, lab, x, y + 130, 34, GREEN)
    text(cr, "NEGATIVITY BIAS", CX, 220, 56, WHITE, prog(t, 0.1))


def s_berry_snake(cr, t, d, A, C):
    ground(cr, 840, 0, W, 0.3)
    # left: berry bush; right: snake
    for (bx, by, r) in [(420, 760, 90), (330, 790, 70), (510, 790, 70)]:
        circle(cr, bx, by, r); fillc(cr, (0.25, 0.55, 0.35))
    for i in range(7):
        circle(cr, 330 + (i * 37) % 200, 730 + (i * 23) % 80, 12); fillc(cr, MAG)
    tag(cr, 420, 560, "MISSED A BERRY", GREEN, DARK, 34, prog(t, 0.15 * d))
    text(cr, "small loss", 420, 640, 30, GREY, prog(t, 0.2 * d))
    k = 0.4 * d
    f = prog(t, k)
    if f > 0:
        cr.save(); cr.translate(1450, 800)
        cr.move_to(-200, 20)
        for i in range(30):
            x = -200 + i * 13; y = 20 + 22 * math.sin(i * 0.5 + t * 3)
            cr.line_to(x, y)
        cr.set_line_cap(cairo.LINE_CAP_ROUND); strokec(cr, (0.45, 0.7, 0.3), 30, f)
        circle(cr, 190, 20 + 22 * math.sin(29 * 0.5 + t * 3), 26); fillc(cr, (0.45, 0.7, 0.3), f)
        cr.restore()
        tag(cr, 1450, 560, "MISSED A SNAKE", RED, WHITE, 34, f)
        text(cr, "game over", 1450, 640, 30, RED, f)
    k2 = 0.7 * d
    if t > k2:
        with pop(cr, CX, 300, popin(t, k2)):
            brain(cr, CX, 330, 1.2)
            text(cr, "DANGER FIRST", CX, 220, 44, GOLD)
    person(cr, CX, 860, 1.1, face="shock" if t > k else "neutral", look=1 if t > k else -1)


def s_impact_bars(cr, t, d, A, C):
    rrect(cr, 380, 200, 1160, 600, 30); fillc(cr, PANEL)
    text(cr, "IMPACT ON YOU (ROUGH ESTIMATE)", CX, 270, 36, GREY, prog(t, 0.05))
    f = prog(t, 0.15 * d, 0.6)
    bar(cr, 520, 420, 880, 54, 0.22 * f, GREEN, "ONE GOOD THING", None)
    k = 0.35 * d
    g = prog(t, k, 1.0)
    lo = 0.44 * g; hi = 0.88 * g
    bar(cr, 520, 600, 880, 54, hi, RED, "ONE BAD THING", None)
    rrect(cr, 520 + 880 * lo, 600, max(1, 880 * (hi - lo)), 54, 27); fillc(cr, (1.0, 0.6, 0.6), 0.5 * g)
    if g > 0.9:
        text(cr, "2x - 4x", 520 + 880 * hi - 10, 720, 52, RED, prog(t, k + 1.0), "r")
    text(cr, "ROY BAUMEISTER", 640, 760, 28, GOLD, prog(t, 0.2 * d))


def s_day_pie(cr, t, d, A, C):
    cx, cy, r = 700, 540, 260
    f = lin(t, 0.1, 0.4 * d)
    cr.move_to(cx, cy); cr.arc(cx, cy, r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * 0.9 * f); cr.close_path(); fillc(cr, GREEN, 0.85)
    k = 0.4 * d
    g = prog(t, k)
    if g > 0:
        cr.move_to(cx, cy); cr.arc(cx, cy, r + 20 * g, -math.pi / 2 + 2 * math.pi * 0.9, -math.pi / 2 + 2 * math.pi); cr.close_path(); fillc(cr, RED, g)
    text(cr, "90% GOOD DAY", cx, cy + 20, 48, DARK, prog(t, 0.3 * d))
    tag(cr, CX, 190, "YOU'LL KNOW THIS ONE IF...", PANEL, GREY, 34, prog(t, 0.05))
    if g > 0:
        with pop(cr, 1340, 420, popin(t, k)):
            rrect(cr, 1120, 330, 440, 180, 20); fillc(cr, WHITE)
            for i in range(5):
                star(cr, 1180 + i * 46, 380, 20, GOLD if i == 0 else (0.75, 0.75, 0.8))
            text(cr, "\"Not great.\"", 1340, 470, 36, DARK)
        hx, hy = person(cr, 1340, 880, 1.0, face="sad" if t > k + 0.6 else "happy")
        text(cr, "DAY RUINED", 1340, 600, 40, RED, prog(t, k + 0.8))


# ------------------------------------------------------------ L4 anchor
def s_price_tag(cr, t, d, A, C):
    # jacket on hanger + tag 200 crossed -> 80
    cr.save(); cr.translate(620, 560)
    line(cr, 0, -260, 0, -220, WHITE, 6); line(cr, -150, -180, 0, -220, WHITE, 6); line(cr, 150, -180, 0, -220, WHITE, 6)
    cr.move_to(-150, -180); cr.line_to(-230, -60); cr.line_to(-190, -20); cr.line_to(-140, -80); cr.line_to(-140, 220)
    cr.line_to(140, 220); cr.line_to(140, -80); cr.line_to(190, -20); cr.line_to(230, -60); cr.line_to(150, -180); cr.close_path()
    fillc(cr, (0.3, 0.45, 0.7))
    line(cr, 0, -180, 0, 220, DARK, 4, 0.5)
    for i in range(4): circle(cr, 16, -120 + i * 80, 8); fillc(cr, GOLD)
    cr.restore()
    with pop(cr, 1260, 440, popin(t, 0.1)):
        rrect(cr, 1020, 300, 480, 300, 24); fillc(cr, WHITE)
        text(cr, "$200", 1260, 420, 100, DARK)
        k = 0.2 * d
        g = prog(t, k)
        line(cr, 1130, 385, 1130 + 260 * g, 385, RED, 12)
        text(cr, "$80", 1260, 550, 100, RED, prog(t, k + 0.2))
    k2 = 0.4 * d
    if t > k2:
        tag(cr, 1260, 700, "WHAT A DEAL!", GOLD, DARK, 44, prog(t, k2))
    k3 = 0.62 * d
    if t > k3:
        with pop(cr, 1260, 820, popin(t, k3)):
            tag(cr, 1260, 820, "...WITHOUT THE $200?", PANEL, WHITE, 38)


def s_anchor_drop(cr, t, d, A, C):
    # anchor dropping into water, numbers tied to it
    wy = 420
    cr.rectangle(0, wy, W, 520); fillc(cr, (0.1, 0.2, 0.38), 0.6)
    for i in range(12):
        x = (i * 170 + t * 40) % (W + 100) - 50
        line(cr, x, wy + 6 * math.sin(t * 2 + i), x + 70, wy + 6 * math.sin(t * 2 + i + 1), CYAN, 4, 0.4)
    y = mix(180, 760, eo(lin(t, 0.1, 0.4 * d)))
    line(cr, CX, 120, CX, y - 110, GREY, 6)
    cr.save(); cr.translate(CX, y)
    circle(cr, 0, -110, 22); strokec(cr, GOLD, 10)
    line(cr, 0, -88, 0, 60, GOLD, 18)
    line(cr, -60, -50, 60, -50, GOLD, 14)
    cr.new_path(); cr.arc(0, -20, 90, 0.2 * math.pi, 0.8 * math.pi); strokec(cr, GOLD, 16)
    cr.restore()
    text(cr, "FIRST NUMBER", CX, y + 130 if y < 700 else 900, 40, GOLD, prog(t, 0.1))
    k = 0.5 * d
    nums = ["$150?", "$120?", "$90?"]
    for i, n in enumerate(nums):
        f = popin(t, k + i * 0.3)
        if f <= 0: continue
        x = 400 + i * 560 if i != 1 else 1500
        x = [420, 1500, 1500][i]; yy = [620, 560, 760][i]
        with pop(cr, x, yy, f):
            tag(cr, x, yy, n, WHITE, DARK, 40)
        cr.set_dash([10, 8]); line(cr, x + (100 if x < CX else -100), yy, CX + (-60 if x < CX else 60), y - 20, WHITE, 3, 0.5 * f); cr.set_dash([])


def wheel_draw(cr, cx, cy, r, ang, a=1.0):
    nums = [10, 65, 10, 65, 10, 65, 10, 65]
    for i in range(8):
        a0 = ang + i * math.pi / 4
        cr.move_to(cx, cy); cr.arc(cx, cy, r, a0, a0 + math.pi / 4); cr.close_path()
        fillc(cr, [GOLD, CYAN, MAG, (0.4, 0.85, 0.5)][i % 4], 0.85 * a)
        am = a0 + math.pi / 8
        text(cr, str(nums[i]), cx + math.cos(am) * r * 0.66, cy + math.sin(am) * r * 0.66 + 14, 40, DARK, a)
    circle(cr, cx, cy, r); strokec(cr, WHITE, 8, a)
    circle(cr, cx, cy, 24); fillc(cr, WHITE, a)
    cr.move_to(cx - 26, cy - r - 40); cr.line_to(cx + 26, cy - r - 40); cr.line_to(cx, cy - r + 10); cr.close_path(); fillc(cr, RED, a)


def s_wheel(cr, t, d, A, C):
    ph = A["phase"]
    if ph == 1:
        spin = 9 * (1 - (1 - clamp(t / (0.7 * d))) ** 3)
        # stop so pointer (top, -pi/2) lands on a '10' segment
        ang = -math.pi / 2 - math.pi / 8 + spin * 2 * math.pi / 9 * 9 - (9 * 2 * math.pi / 9 * 9 % (2 * math.pi)) * 0
        ang = -math.pi / 2 - math.pi / 8 - spin * 2 * math.pi
        wheel_draw(cr, 700, 540, 300, ang)
        text(cr, "1974", 1350, 300, 60, GOLD, prog(t, 0.05))
        text(cr, "TVERSKY & KAHNEMAN", 1350, 380, 44, WHITE, prog(t, 0.15))
        tag(cr, 1350, 560, "RIGGED", RED, WHITE, 50, prog(t, 0.55 * d))
        text(cr, "lands on 10 or 65", 1350, 660, 36, GREY, prog(t, 0.6 * d))
    else:
        text(cr, "% OF UN COUNTRIES THAT ARE AFRICAN?", CX, 200, 46, WHITE, prog(t, 0.05))
        for i, (n, est) in enumerate([(10, 25), (65, 45)]):
            x = 560 + i * 800
            k = 0.3 * d + i * 0.15 * d
            rrect(cr, x - 300, 280, 600, 560, 30); fillc(cr, PANEL, prog(t, 0.1))
            tag(cr, x, 350, f"SAW {n}", CYAN if i == 0 else MAG, DARK, 44, prog(t, 0.15))
            hb = 290 * est / 50 * prog(t, k, 0.9)
            rrect(cr, x - 90, 800 - hb, 180, hb, 14); fillc(cr, GOLD)
            text(cr, f"~{est}%", x, 790 - hb - 20, 60, GOLD, prog(t, k + 0.4))
            text(cr, "MEDIAN GUESS", x, 860, 26, GREY, prog(t, k))


def s_salary_table(cr, t, d, A, C):
    tag(cr, CX, 190, "YOU'LL KNOW THIS ONE IF...", PANEL, GREY, 34, prog(t, 0.05))
    table(cr, CX, 720, 700)
    person(cr, 540, 880, 1.2, face="strain", sit=True, ra=-70)
    person(cr, 1380, 880, 1.2, face="neutral", sit=True, la=70)
    with pop(cr, CX, 600, popin(t, 0.2 * d)):
        rrect(cr, CX - 170, 540, 340, 120, 14); fillc(cr, WHITE)
        text(cr, "$40,000", CX, 620, 64, DARK)
    k = 0.5 * d
    if t > k:
        for i, v in enumerate(["$42k?", "$45k?"]):
            with pop(cr, [560, 1360][i], 420, popin(t, k + i * 0.3)):
                speech(cr, [560, 1360][i], 420, v, 38, PANEL, WHITE, tail=([560, 1360][i], 500))
        tag(cr, CX, 330, "ANCHORED", GOLD, DARK, 40, prog(t, k + 0.5))


# ------------------------------------------------------------ L5 yes man
def s_search_bar(cr, t, d, A, C):
    q = "why I'm right about"
    rrect(cr, 360, 220, 1200, 110, 55); fillc(cr, WHITE)
    circle(cr, 440, 275, 22); strokec(cr, GREY, 6); line(cr, 456, 291, 476, 311, GREY, 6)
    n = int(lin(t, 0.05 * d, 0.3 * d) * len(q))
    text(cr, q[:n] + ("|" if math.sin(t * 8) > 0 else ""), 500, 292, 46, DARK, 1, "l")
    tt = seq(t, d, 4, 0.35, 0.7)
    for i in range(4):
        f = popin(t, tt[i])
        if f <= 0: continue
        y = 420 + i * 120
        with pop(cr, CX, y, f):
            rrect(cr, 420, y - 45, 1080, 100, 16); fillc(cr, PANEL); rrect(cr, 420, y - 45, 1080, 100, 16); strokec(cr, WHITE, 2, 0.3)
            rrect(cr, 450, y - 20, 420 + 80 * (i % 2), 20, 8); fillc(cr, WHITE, 0.5)
            rrect(cr, 450, y + 15, 600, 14, 7); fillc(cr, WHITE, 0.25)
            check(cr, 1420, y + 5, 26, 1.0, GREEN)
            text(cr, "AGREES", 1290, y + 18, 32, GREEN)


def s_filter_funnel(cr, t, d, A, C):
    # facts falling: green (agree) pass, red (disagree) bounce off
    cx = 780
    cr.move_to(cx - 300, 300); cr.line_to(cx + 300, 300); cr.line_to(cx + 60, 600); cr.line_to(cx - 60, 600); cr.close_path(); fillc(cr, WHITE, 0.1)
    cr.move_to(cx - 300, 300); cr.line_to(cx + 300, 300); cr.line_to(cx + 60, 600); cr.line_to(cx - 60, 600); cr.close_path(); strokec(cr, WHITE, 4, 0.5)
    brain(cr, cx, 770, 1.2)
    for i in range(10):
        p = (t * 0.45 + i / 10) % 1
        agree = i % 2 == 0
        if agree:
            x = cx + (i - 5) * 50 * (1 - p); y = mix(140, 700, p)
            tag(cr, x, y, "YES", GREEN, DARK, 24, 1 - max(0, p - 0.85) * 6)
        else:
            x = cx + (i - 5) * 50 + (0 if p < 0.35 else (p - 0.35) * 1400); y = mix(140, 300, min(p, 0.35) / 0.35) - (0 if p < 0.35 else 200 * (p - 0.35))
            tag(cr, x, y, "NO", RED, WHITE, 24, 1 - p)
    text(cr, "CONFIRMATION", 1480, 420, 60, CYAN, prog(t, 0.2 * d))
    text(cr, "BIAS", 1480, 500, 60, CYAN, prog(t, 0.2 * d))
    text(cr, "keeps the yes, skips the no", 1480, 580, 30, GREY, prog(t, 0.4 * d))


def s_two_viewers(cr, t, d, A, C):
    rrect(cr, 710, 220, 500, 300, 20); fillc(cr, (0.04, 0.05, 0.08)); rrect(cr, 710, 220, 500, 300, 20); strokec(cr, WHITE, 4, 0.6)
    cr.move_to(920, 320); cr.line_to(1020, 370); cr.line_to(920, 420); cr.close_path(); fillc(cr, WHITE, 0.8)
    text(cr, "SAME VIDEO", CX, 580, 40, GREY, prog(t, 0.05))
    k = 0.35 * d
    for i, (x, col) in enumerate([(420, CYAN), (1500, MAG)]):
        hx, hy = person(cr, x, 880, 1.3, face="happy" if t > k else "neutral", ra=-150 if (t > k and i == 1) else -20, la=150 if (t > k and i == 0) else 20)
        if t > k:
            with pop(cr, x, 480, popin(t, k + i * 0.25)):
                speech(cr, x, 480, "SEE? I WAS RIGHT!", 32, col, DARK, tail=(x, 560))


def s_rude_notes(cr, t, d, A, C):
    tag(cr, CX, 190, "YOU'LL KNOW THIS ONE IF...", PANEL, GREY, 34, prog(t, 0.05))
    person(cr, 1450, 870, 1.3, face="neutral", look=-1)
    hx, hy = person(cr, 420, 870, 1.3, face="angry", ra=-80, re=-140)
    rrect(cr, 600, 300, 520, 520, 18); fillc(cr, (0.98, 0.93, 0.6))
    text(cr, "RUDE LIST", 860, 370, 40, DARK)
    items = ["didn't say hi", "looked at phone", "short reply", "sat far away"]
    tt = seq(t, d, 4, 0.2, 0.7)
    for i, it in enumerate(items):
        f = prog(t, tt[i])
        if f <= 0: continue
        text(cr, "• " + it, 640, 460 + i * 80, 34, DARK, f, "l")
        cross(cr, 1080, 448 + i * 80, 16, f, RED, 6)


# ------------------------------------------------------------ L6 I knew it
def s_i_knew_it(cr, t, d, A, C):
    # scoreboard + fan
    rrect(cr, 560, 200, 800, 220, 20); fillc(cr, (0.04, 0.05, 0.08)); rrect(cr, 560, 200, 800, 220, 20); strokec(cr, GOLD, 4, 0.6)
    text(cr, "FINAL", CX, 260, 34, GREY)
    text(cr, "HOME  1 - 3  AWAY", CX, 370, 72, RED)
    k = 0.3 * d
    hx, hy = person(cr, 760, 880, 1.4, face="sad" if t < k else "angry", ra=-140 if t > k else -20, re=-170 if t > k else -20)
    if t > k:
        with pop(cr, 1300, 560, popin(t, k)):
            speech(cr, 1300, 560, "I KNEW IT!", 56, GOLD, DARK, tail=(880, 640))
    if t > 0.65 * d:
        text(cr, "\"that coach was a mistake\"", 1300, 700, 34, GREY, prog(t, 0.65 * d))


def s_rewrite_past(cr, t, d, A, C):
    # meter of certainty: before = 50%, after rewritten to 90%
    rrect(cr, 260, 220, 640, 600, 28); fillc(cr, PANEL)
    tag(cr, 580, 290, "BEFORE THE GAME", GREY, DARK, 34)
    text(cr, "HOW SURE?", 580, 400, 36, WHITE)
    bar(cr, 340, 480, 480, 54, 0.5 * prog(t, 0.1, 0.6), GREY)
    text(cr, "\"no idea\"", 580, 650, 44, GREY, prog(t, 0.2))
    k = 0.4 * d
    f = prog(t, k)
    rrect(cr, 1020, 220, 640, 600, 28); fillc(cr, PANEL, f)
    tag(cr, 1340, 290, "AFTER THE GAME", GOLD, DARK, 34, f)
    text(cr, "HOW SURE YOU \"WERE\"?", 1340, 400, 36, WHITE, f)
    bar(cr, 1100, 480, 480, 54, 0.95 * prog(t, k + 0.2, 0.8), GOLD, a=f)
    text(cr, "\"totally knew it\"", 1340, 650, 44, GOLD, prog(t, k + 0.5))
    if t > 0.7 * d:
        with pop(cr, CX, 880, popin(t, 0.7 * d)):
            gtext(cr, "REWRITTEN", CX, 875, 60, RED, t)


def s_maze_end(cr, t, d, A, C):
    # maze: from the start many paths; from the end one obvious path
    ox, oy, s = 560, 520, 50
    rnd = random.Random(5)
    for i in range(-5, 6):
        for j in range(-5, 6):
            if rnd.random() < 0.5:
                line(cr, ox + i * s, oy + j * s, ox + i * s + s, oy + j * s, WHITE, 4, 0.3)
            else:
                line(cr, ox + i * s, oy + j * s, ox + i * s, oy + j * s + s, WHITE, 4, 0.3)
    text(cr, "FROM THE START", ox, 200, 40, GREY, prog(t, 0.05))
    for k in range(5):
        a0 = k * 1.2
        cr.move_to(ox - 260, oy + 250)
        for u in range(12):
            cr.line_to(ox - 260 + u * 45 + 20 * math.sin(u + a0), oy + 250 - u * 40 + 40 * math.cos(u * 0.8 + a0))
        strokec(cr, GREY, 3, 0.4)
    k = 0.4 * d
    f = prog(t, k)
    ox2 = 1360
    for i in range(-5, 6):
        for j in range(-5, 6):
            rnd2 = random.Random(i * 31 + j)
            if rnd2.random() < 0.5:
                line(cr, ox2 + i * s, oy + j * s, ox2 + i * s + s, oy + j * s, WHITE, 4, 0.3 * f)
            else:
                line(cr, ox2 + i * s, oy + j * s, ox2 + i * s, oy + j * s + s, WHITE, 4, 0.3 * f)
    text(cr, "FROM THE END", ox2, 200, 40, GOLD, f)
    g = lin(t, k + 0.3, k + 1.5)
    pts = [(ox2 - 260, oy + 250), (ox2 - 260, oy + 50), (ox2 - 60, oy + 50), (ox2 - 60, oy - 150), (ox2 + 160, oy - 150), (ox2 + 160, oy - 250)]
    tot = len(pts) - 1
    cr.move_to(*pts[0])
    for i in range(1, len(pts)):
        u = clamp(g * tot - (i - 1))
        if u <= 0: break
        cr.line_to(mix(pts[i - 1][0], pts[i][0], u), mix(pts[i - 1][1], pts[i][1], u))
    strokec(cr, GOLD, 10, f)
    star(cr, ox2 + 160, oy - 250, 30, GOLD, f)
    tag(cr, CX, 870, "THE PAST ALWAYS LOOKS OBVIOUS", GOLD, DARK, 40, prog(t, 0.7 * d))


# ------------------------------------------------------------ L7 gorilla
def court(cr, a=1.0):
    rrect(cr, 260, 200, 1400, 660, 20); fillc(cr, (0.55, 0.38, 0.22), 0.55 * a)
    rrect(cr, 260, 200, 1400, 660, 20); strokec(cr, WHITE, 4, 0.5 * a)
    line(cr, CX, 200, CX, 860, WHITE, 3, 0.4 * a)
    circle(cr, CX, 530, 90); strokec(cr, WHITE, 3, 0.4 * a)


def s_gorilla(cr, t, d, A, C):
    ph = A["phase"]
    court(cr)
    tm = t + (0 if ph == 1 else 7)
    pos_w = [(560 + 160 * math.sin(tm * 1.1), 780), (820 + 120 * math.cos(tm * 0.9), 620), (1300 + 120 * math.sin(tm * 0.8), 760)]
    pos_b = [(700 + 140 * math.cos(tm * 1.2), 700), (1100 + 160 * math.sin(tm), 820), (1450 + 100 * math.cos(tm * 1.3), 640)]
    for (x, y) in pos_b:
        person(cr, x, y, 0.85, col=(0.25, 0.25, 0.3), **walk_pose(tm, 5, 18))
    for (x, y) in pos_w:
        person(cr, x, y, 0.85, **walk_pose(tm, 5, 18))
    # ball passing between white team
    seg = (tm * 0.9) % 3; i0 = int(seg); u = seg - i0
    (ax, ay), (bx, by) = pos_w[i0], pos_w[(i0 + 1) % 3]
    ball(cr, mix(ax, bx, u), mix(ay, by, u) - 120 - 80 * math.sin(u * math.pi))
    passes = int(tm * 0.9)
    if ph == 1:
        rrect(cr, 1380, 770, 260, 74, 16); fillc(cr, PANEL, 0.9)
        text(cr, f"PASSES: {passes}", 1510, 820, 36, GOLD)
        tag(cr, CX, 150, "COUNT THE WHITE TEAM'S PASSES", CYAN, DARK, 34, prog(t, 0.1))
    if ph >= 2:
        if ph == 2:
            gx = mix(-150, CX, eo(lin(t, 0.1, 0.35 * d)))
            if t > 0.75 * d: gx = mix(CX, 2100, eio(lin(t, 0.75 * d, d)))
            thump = abs(math.sin(t * 12)) if 0.4 * d < t < 0.75 * d else 0
            gorilla(cr, gx, 800, 1.1, thump=thump)
            if 0.4 * d < t < 0.75 * d:
                text(cr, "THUMP THUMP", gx, 360, 40, GOLD, 0.8)
        else:
            gorilla(cr, CX, 800, 1.1, a=0.18 + 0.1 * math.sin(t * 3))
            rrect(cr, 360, 140, 1200, 130, 24); fillc(cr, PANEL, 0.95)
            f = prog(t, 0.15)
            pc = int(50 * f)
            text(cr, f"ABOUT {pc}% NEVER SAW HER", CX, 228, 64, RED)


def s_focus_beam(cr, t, d, A, C):
    # darkness with a spotlight on one ball; gorilla hidden in dark
    cr.rectangle(0, 0, W, H); fillc(cr, (0, 0, 0), 0.55)
    bx, by = 700 + 120 * math.sin(t * 1.2), 520 + 60 * math.cos(t * 1.6)
    glow(cr, bx, by, 220, WHITE, 0.25)
    ball(cr, bx, by, 34)
    eye(cr, 260, 520, 70, look=1)
    line(cr, 330, 520, bx - 40, by, GOLD, 4, 0.6)
    gorilla(cr, 1450, 860, 1.2, a=0.08 + 0.04 * math.sin(t * 2))
    k = 0.4 * d
    text(cr, "WHAT YOU WATCH", bx, by - 90, 36, GOLD, prog(t, 0.1))
    text(cr, "WHAT GETS DELETED", 1450, 330, 40, RED, prog(t, k))
    if t > 0.7 * d:
        text(cr, "(right in front of you)", 1450, 390, 30, GREY, prog(t, 0.7 * d))


def s_keys_counter(cr, t, d, A, C):
    tag(cr, CX, 180, "YOU'LL KNOW THIS ONE IF...", PANEL, GREY, 34, prog(t, 0.05))
    # kitchen: cabinets, drawers flying open
    for i in range(5):
        x = 240 + i * 300
        rrect(cr, x, 260, 260, 180, 12); fillc(cr, (0.45, 0.35, 0.28))
        op = 40 * abs(math.sin(t * 3 + i)) if t < 0.6 * d else 0
        rrect(cr, x + 10, 270 + op * 0.2, 240, 160, 8); strokec(cr, WHITE, 3, 0.25)
    rrect(cr, 200, 700, 1520, 40, 10); fillc(cr, (0.75, 0.75, 0.8))
    # keys right there
    kx, ky = CX + 30, 690
    circle(cr, kx, ky - 10, 18); strokec(cr, GOLD, 6)
    line(cr, kx + 18, ky - 10, kx + 80, ky - 10, GOLD, 8); line(cr, kx + 64, ky - 10, kx + 64, ky + 4, GOLD, 6)
    sx = 560 + 300 * math.sin(t * 2.2) if t < 0.6 * d else 760
    person(cr, sx, 880, 1.2, face="strain" if t < 0.6 * d else "shock", **(walk_pose(t, 7, 22) if t < 0.6 * d else {"ra": -60}))
    k = 0.6 * d
    if t > k:
        with pop(cr, kx + 40, 590, popin(t, k)):
            circle(cr, kx + 40, 690, 90); strokec(cr, RED, 8)
        tag(cr, 1440, 560, "THE WHOLE TIME", RED, WHITE, 38, prog(t, k + 0.3))


# ------------------------------------------------------------ L8 rewrite
def s_camera_vs_puzzle(cr, t, d, A, C):
    # left: camera (crossed out); right: puzzle being rebuilt with a shifting piece
    cr.save(); cr.translate(520, 520)
    rrect(cr, -200, -110, 400, 240, 30); fillc(cr, (0.2, 0.22, 0.3)); rrect(cr, -200, -110, 400, 240, 30); strokec(cr, WHITE, 4, 0.6)
    circle(cr, 0, 10, 80); fillc(cr, (0.1, 0.1, 0.15)); circle(cr, 0, 10, 50); strokec(cr, CYAN, 6)
    rrect(cr, -150, -150, 90, 40, 10); fillc(cr, (0.2, 0.22, 0.3))
    cr.restore()
    text(cr, "VIDEO CAMERA", 520, 280, 40, GREY, prog(t, 0.05))
    cross(cr, 520, 530, 170, prog(t, 0.25 * d, 0.5), RED, 14)
    k = 0.4 * d
    f = prog(t, k)
    text(cr, "REBUILT EVERY TIME", 1380, 280, 40, GOLD, f)
    for i in range(3):
        for j in range(3):
            idx = i * 3 + j
            px, py = 1230 + i * 105, 380 + j * 105
            g = prog(t, k + idx * 0.12)
            shift = 0
            if idx == 4 and t > 0.75 * d:
                shift = 18 * math.sin(t * 6)
            rrect(cr, px + shift, py - 30 * (1 - g), 96, 96, 10); fillc(cr, MAG if idx == 4 and t > 0.75 * d else CYAN, g * 0.85)
    if t > 0.75 * d:
        text(cr, "a piece can change", 1380, 760, 34, MAG, prog(t, 0.75 * d))


def s_crash_question(cr, t, d, A, C):
    ph = A["phase"]
    if ph == 1:
        rrect(cr, 260, 200, 820, 520, 20); fillc(cr, (0.04, 0.05, 0.08)); rrect(cr, 260, 200, 820, 520, 20); strokec(cr, WHITE, 4, 0.5)
        u = clamp(t / (0.5 * d))
        ground(cr, 620, 280, 1060, 0.4)
        car(cr, mix(320, 600, u), 620, 0.8, CARRED)
        car(cr, mix(1020, 740, u), 620, 0.8, (0.3, 0.5, 0.85), flip=True)
        if u >= 1:
            star(cr, 670, 560, 60, GOLD, 0.8)
        text(cr, "1974 · LOFTUS & PALMER", 670, 790, 38, GOLD, prog(t, 0.1))
        k = 0.5 * d
        if t > k:
            with pop(cr, 1450, 460, popin(t, k)):
                rrect(cr, 1170, 300, 560, 320, 24); fillc(cr, PANEL); rrect(cr, 1170, 300, 560, 320, 24); strokec(cr, GOLD, 3, 0.6)
                text(cr, "ONE QUESTION", 1450, 380, 40, WHITE)
                text(cr, "ONE WORD", 1450, 470, 54, GOLD)
                text(cr, "CHANGED", 1450, 550, 54, GOLD)
    else:
        text(cr, "\"HOW FAST WERE THE CARS GOING WHEN THEY ___ EACH OTHER?\"", CX, 200, 36, WHITE, prog(t, 0.05))
        for i, (w, v, col) in enumerate([("CONTACTED", 32, CYAN), ("SMASHED", 41, RED)]):
            k = 0.05 * d + i * 0.45 * d
            x = 560 + i * 800
            f = prog(t, k)
            rrect(cr, x - 320, 280, 640, 560, 30); fillc(cr, PANEL, f)
            tag(cr, x, 350, w, col, DARK if i == 0 else WHITE, 46, f)
            # speedometer
            cx, cy, r = x, 680, 200
            cr.new_path(); cr.arc(cx, cy, r, math.pi, 2 * math.pi); strokec(cr, WHITE, 10, 0.4 * f)
            val = v * prog(t, k + 0.2, 1.0)
            an = math.pi + (val / 60) * math.pi
            line(cr, cx, cy, cx + math.cos(an) * (r - 30), cy + math.sin(an) * (r - 30), col, 10, f)
            circle(cr, cx, cy, 18); fillc(cr, col, f)
            text(cr, f"~{int(round(val))} MPH", cx, cy + 90, 52, col, f)


def s_broken_glass(cr, t, d, A, C):
    text(cr, "ONE WEEK LATER: \"DID YOU SEE BROKEN GLASS?\"", CX, 200, 40, WHITE, prog(t, 0.05))
    with pop(cr, CX, 330, popin(t, 0.15 * d)):
        tag(cr, CX, 320, "THERE WAS NONE IN THE FILM", PANEL, GREY, 34)
    groups = [("HIT", 7, CYAN, "about 1 in 7"), ("SMASHED", 16, RED, "about 1 in 3")]
    for gi, (lab, n, col, s) in enumerate(groups):
        k = 0.3 * d + gi * 0.25 * d
        x0 = 330 + gi * 760
        text(cr, lab, x0 + 300, 440, 44, col, prog(t, k))
        for j in range(50):
            px = x0 + (j % 10) * 62; py = 490 + (j // 10) * 62
            on = j < n and t > k + 0.4 + j * 0.03
            circle(cr, px + 20, py, 20); fillc(cr, col if on else WHITE, 1 if on else 0.12 * prog(t, k))
        text(cr, s, x0 + 300, 860, 40, col, prog(t, k + 1.2))
    # glass shards
    for i in range(6):
        an = i * 1.05 + 0.3
        f = prog(t, 0.8 * d)
        cr.move_to(1720 + math.cos(an) * 20, 500 + math.sin(an) * 20); cr.line_to(1720 + math.cos(an) * 80 * f, 500 + math.sin(an) * 80 * f)
        cr.line_to(1720 + math.cos(an + 0.3) * 60 * f, 500 + math.sin(an + 0.3) * 60 * f); cr.close_path(); fillc(cr, CYAN, 0.6 * f)


def s_two_memories(cr, t, d, A, C):
    tag(cr, CX, 180, "YOU'LL KNOW THIS ONE IF...", PANEL, GREY, 34, prog(t, 0.05))
    for i, (x, col, mem) in enumerate([(520, CYAN, ("RAINING", "pizza", "you left first")), (1400, MAG, ("CLEAR SKY", "burgers", "I left first"))]):
        k = 0.15 * d + i * 0.3 * d
        hx, hy = person(cr, x, 880, 1.2, face="happy" if t > 0.75 * d else "neutral")
        f = prog(t, k)
        thought(cr, x, 450, 560, 300, hx, hy - 60, f)
        for j, m in enumerate(mem):
            text(cr, m, x, 380 + j * 70, 42 if j == 0 else 36, col if j == 0 else WHITE, prog(t, k + 0.15 * j))
    if t > 0.75 * d:
        with pop(cr, CX, 700, popin(t, 0.75 * d)):
            tag(cr, CX, 700, "BOTH 100% SURE", GOLD, DARK, 44)


# ------------------------------------------------------------ L9 fake reason
def s_face_cards(cr, t, d, A, C):
    ph = A["phase"]
    H1, H2 = (0.35, 0.22, 0.12), (0.85, 0.7, 0.35)
    person(cr, CX, 900, 1.1, face="neutral" if ph == 1 else "happy", ra=-80 if ph == 1 else -20)
    if ph == 1:
        for i, (x, hair) in enumerate([(640, H1), (1280, H2)]):
            with pop(cr, x, 450, popin(t, 0.1 + i * 0.2)):
                face_photo(cr, x, 450, 300, 400, hair, earrings=(i == 1), label=["A", "B"][i])
        text(cr, "LUND UNIVERSITY, SWEDEN", CX, 190, 36, GOLD, prog(t, 0.3 * d))
        if t > 0.6 * d:
            with pop(cr, 640, 450, popin(t, 0.6 * d)):
                rrect(cr, 480, 240, 320, 420, 18); strokec(cr, GOLD, 10)
            tag(cr, 640, 720, "PICKED A", GOLD, DARK, 36, prog(t, 0.6 * d))
    else:
        # magician swap animation: cards slide, then B given
        u = eio(lin(t, 0.1 * d, 0.45 * d))
        xa = mix(640, 1280, u); xb = mix(1280, 640, u)
        face_photo(cr, xb, 450, 300, 400, H2, earrings=True, label="B")
        face_photo(cr, xa, 450, 300, 400, H1, label="A", a=1 - 0.7 * u)
        if 0.15 * d < t < 0.45 * d:
            for i in range(5):
                star(cr, CX + 80 * math.cos(t * 6 + i), 300 + 60 * math.sin(t * 5 + i), 14, GOLD, 0.8)
        k = 0.55 * d
        if t > k:
            with pop(cr, 1400, 760, popin(t, k)):
                speech(cr, 1400, 760, "Why did you choose this one?", 32, PANEL, WHITE)
            tag(cr, 640, 720, "NOT THE ONE THEY PICKED", RED, WHITE, 30, prog(t, k + 0.3))


def s_earrings(cr, t, d, A, C):
    H1, H2 = (0.35, 0.22, 0.12), (0.85, 0.7, 0.35)
    face_photo(cr, 400, 470, 320, 420, H2, earrings=True, label="HANDED OVER")
    k0 = 0.15 * d
    if t > k0:
        with pop(cr, 1300, 330, popin(t, k0)):
            speech(cr, 1300, 330, "\"I liked her earrings.\"", 40, GOLD, DARK)
    hx, hy = person(cr, 1300, 880, 1.2, face="happy", ra=-140, re=-160)
    k = 0.55 * d
    if t > k:
        f = prog(t, k)
        with pop(cr, 800, 470, popin(t, k)):
            face_photo(cr, 800, 470, 320, 420, H1, label="ACTUALLY PICKED")
        tag(cr, 800, 760, "NO EARRINGS", RED, WHITE, 36, prog(t, k + 0.4))
    text(cr, "MOST DIDN'T NOTICE THE SWAP", 1300, 560, 36, WHITE, prog(t, 0.35 * d))


def s_jam_switch(cr, t, d, A, C):
    rrect(cr, 240, 640, 1440, 30, 8); fillc(cr, (0.55, 0.42, 0.32))
    text(cr, "SUPERMARKET TASTE TEST", CX, 190, 44, GOLD, prog(t, 0.05))
    u = eio(lin(t, 0.4 * d, 0.6 * d))
    jar(cr, mix(760, 1160, u), 620, 1.1, (0.75, 0.15, 0.25), "BERRY")
    jar(cr, mix(1160, 760, u), 620, 1.1, (0.95, 0.6, 0.15), "CITRUS")
    k = 0.2 * d
    if t > k and t < 0.4 * d:
        check(cr, 760, 400, 40, prog(t, k), GREEN, 10)
    person(cr, 400, 880, 1.2, face="happy", ra=-60)
    tag(cr, 400, 520, "TASTY!", GREEN, DARK, 32, prog(t, 0.65 * d))
    k2 = 0.7 * d
    if t > k2:
        with pop(cr, 1460, 380, popin(t, k2)):
            tag(cr, 1460, 380, "SWITCHED", RED, WHITE, 40)
        text(cr, "most of the time, nobody caught it", CX, 830, 36, GREY, prog(t, k2 + 0.3))


# ------------------------------------------------------------ L10 blind spot
def s_thinking_of_others(cr, t, d, A, C):
    hx, hy = person(cr, 520, 880, 1.4, face="happy", look=1)
    thought(cr, 1180, 450, 900, 460, hx + 40, hy - 60, prog(t, 0.1 * d))
    k1, k2 = 0.3 * d, 0.6 * d
    if t > k1:
        person(cr, 960, 620, 0.9, face="happy", a=prog(t, k1), ra=-140)
        speech(cr, 960, 300, "I KNEW IT!", 30, GOLD, DARK, a=prog(t, k1))
        text(cr, "THE FRIEND", 960, 670, 28, GREY, prog(t, k1))
    if t > k2:
        person(cr, 1400, 620, 0.9, face="angry", a=prog(t, k2))
        rrect(cr, 1440, 470, 90, 110, 6); fillc(cr, WHITE, prog(t, k2))
        text(cr, "ONE SIDE", 1400, 300, 30, RED, prog(t, k2))
        text(cr, "THE UNCLE", 1400, 670, 28, GREY, prog(t, k2))


def s_blind_spot_mirror(cr, t, d, A, C):
    # left: others with glitch tags, clearly seen; right: mirror with blurred self
    for i, (x, lab) in enumerate([(260, "ANCHOR"), (500, "YES MAN"), (740, "I KNEW IT")]):
        person(cr, x, 860, 0.9, face="neutral")
        with pop(cr, x, 480, popin(t, 0.1 + i * 0.15)):
            tag(cr, x, 480, lab, RED, WHITE, 26)
    text(cr, "OTHERS: EASY TO SEE", 500, 300, 40, WHITE, prog(t, 0.2))
    k = 0.4 * d
    f = prog(t, k)
    rrect(cr, 1180, 220, 480, 640, 200); fillc(cr, (0.6, 0.75, 0.9), 0.25 * f)
    rrect(cr, 1180, 220, 480, 640, 200); strokec(cr, WHITE, 6, 0.7 * f)
    person(cr, 1420, 820, 1.2, face="happy", a=f)
    cr.save(); circle(cr, 1420, 560, 160); cr.clip()
    for i in range(30):
        circle(cr, 1420 + 120 * math.sin(i * 2.1), 560 + 120 * math.cos(i * 1.7), 50); fillc(cr, GREY, 0.08 * f)
    cr.restore()
    text(cr, "YOU: ???", 1420, 195, 44, GOLD, f)
    if t > 0.7 * d:
        tag(cr, 760, 170, "THE BIAS BLIND SPOT", CYAN, DARK, 40, prog(t, 0.7 * d))


def s_catch_list(cr, t, d, A, C):
    tag(cr, CX, 180, "YOU CAN'T DELETE THEM. YOU CAN CATCH THEM.", GOLD, DARK, 38, prog(t, 0.05))
    items = [("WAIT", "before trusting the first number"), ("SEARCH", "for the other side"), ("ASK", "am I sure, or does it FEEL sure?")]
    tt = seq(t, d, 3, 0.3, 0.75)
    for i, (h, s) in enumerate(items):
        f = popin(t, tt[i])
        if f <= 0: continue
        y = 350 + i * 180
        with pop(cr, CX, y, f):
            rrect(cr, 380, y - 70, 1160, 140, 24); fillc(cr, PANEL); rrect(cr, 380, y - 70, 1160, 140, 24); strokec(cr, CYAN, 3, 0.6)
            check(cr, 460, y, 34, prog(t, tt[i] + 0.3), GREEN, 10)
            text(cr, h, 540, y + 18, 52, CYAN, 1, "l")
            text(cr, s, 820, y + 14, 36, WHITE, 1, "l")


# ------------------------------------------------------------ quiz
def s_quiz(cr, t, d, A, C):
    tag(cr, CX, 170, "QUICK TEST", GOLD, DARK, 50, prog(t, 0.05))
    rrect(cr, 360, 260, 1200, 480, 30); fillc(cr, PANEL); rrect(cr, 360, 260, 1200, 480, 30); strokec(cr, WHITE, 3, 0.3)
    tt = seq(t, d, len(A["lines"]), 0.1, 0.55)
    for i, l in enumerate(A["lines"]):
        f = popin(t, tt[i])
        if f > 0:
            with pop(cr, 500, 360 + i * 120, f):
                circle(cr, 470, 348 + i * 120, 14); fillc(cr, GOLD)
                text(cr, l, 510, 365 + i * 120, fit(cr, l, 50, 1000), WHITE, 1, "l")
    k = 0.7 * d
    if t > k:
        brain(cr, 640, 850, 0.8, a=prog(t, k))
        with pop(cr, CX, 830, popin(t, k)):
            gtext(cr, "?", CX, 870, 120, GOLD, t)


def s_quiz_answer(cr, t, d, A, C):
    glow(cr, CX, 560, 420, CYAN, 0.2)
    with pop(cr, CX, 520, popin(t, 0.05, 0.5)):
        cr.save(); cr.translate(CX, 520); cr.rotate(-0.04)
        size = fit(cr, A["ans"], 110, 1500)
        font(cr, size, True); w = tw(cr, A["ans"])
        rrect(cr, -w / 2 - 40, -size * 0.85, w + 80, size * 1.4, 14); strokec(cr, GOLD, 9)
        gtext(cr, A["ans"], 0, size * 0.33, size, GOLD, t, 1, 0.4)
        cr.restore()
    tag(cr, CX, 760, A["why"], PANEL, WHITE, 40, prog(t, 0.5))


SCENES = dict(SCENES)
SCENES.update({k[2:]: v for k, v in globals().items() if k.startswith("s_")})
