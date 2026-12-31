import math, random
from lib_v2scenes import *
from lib_v3scenes import tag, heart
from lib_v3scenes import SCENES as _V3

CX = 960
NAMES10 = ["", "THE .99", "THE DECOY", "THE FRAME", "THE CROWD", "THE DEFAULT", "THE FREE TRIAL",
           "THE GUILT BUTTON", "THE SLOT MACHINE", "THE MIRROR", "YOURSELF"]
PURPLE = (0.7, 0.55, 1.0)
WOOD = (0.55, 0.42, 0.32)
BEEF = (0.85, 0.35, 0.38)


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


def price_tag(cr, x, y, s, col=GOLD, tcol=DARK, size=56, a=1.0, rot=0.0):
    cr.save(); cr.translate(x, y); cr.rotate(rot)
    font(cr, size, True); w = tw(cr, s) + 70; h = size * 1.6
    cr.move_to(-w / 2, -h / 2); cr.line_to(w / 2 - 10, -h / 2); cr.line_to(w / 2 + 30, 0); cr.line_to(w / 2 - 10, h / 2)
    cr.line_to(-w / 2, h / 2); cr.close_path(); fillc(cr, col, a)
    circle(cr, w / 2 - 8, 0, 8); fillc(cr, DARK, a)
    text(cr, s, -10, size * 0.36, size, tcol, a)
    cr.restore()


def big_phone(cr, x, y, w, h, a=1.0, glow_a=0.0):
    if glow_a: glow(cr, x, y, max(w, h) * 0.9, BLUE, 0.25 * glow_a)
    rrect(cr, x - w / 2, y - h / 2, w, h, 40); fillc(cr, (0.12, 0.13, 0.18), a)
    rrect(cr, x - w / 2, y - h / 2, w, h, 40); strokec(cr, WHITE, 5, 0.8 * a)
    rrect(cr, x - w / 2 + 16, y - h / 2 + 40, w - 32, h - 80, 14); fillc(cr, (0.16, 0.2, 0.34), a)


def moon(cr, x, y, r, a=1.0):
    glow(cr, x, y, r * 2.5, (0.8, 0.85, 1.0), 0.2 * a)
    circle(cr, x, y, r); fillc(cr, (0.92, 0.92, 0.82), a)
    circle(cr, x + r * 0.45, y - r * 0.25, r * 0.9); fillc(cr, (0.05, 0.07, 0.14), a)


def cart_icon(cr, x, y, s=1.0, col=WHITE, a=1.0, items=0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    for i in range(items):
        rrect(cr, -50 + (i % 3) * 34, -70 - (i // 3) * 30, 30, 30, 6); fillc(cr, [GOLD, TEAL, RED, BLUE, GREEN, PURPLE][i % 6], a)
    cr.move_to(-90, -80); cr.line_to(-65, -80); cr.line_to(-45, 0); cr.line_to(50, 0); cr.line_to(65, -60); cr.line_to(-55, -60)
    strokec(cr, col, 8, a)
    circle(cr, -35, 25, 12); fillc(cr, col, a); circle(cr, 40, 25, 12); fillc(cr, col, a)
    cr.restore()


def mug(cr, x, y, s=1.0, col=WHITE, a=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.new_path(); cr.arc(52, -40, 26, -math.pi / 2, math.pi / 2); strokec(cr, col, 10, a)
    rrect(cr, -50, -90, 100, 100, 14); fillc(cr, col, a)
    rrect(cr, -50, -90, 100, 18, 8); fillc(cr, GOLD, a)
    cr.restore()


def towel(cr, x, y, s=1.0, col=TEAL, a=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    rrect(cr, -60, -80, 120, 160, 10); fillc(cr, col, a)
    for k in (-40, 40): line(cr, -60, k, 60, k, WHITE, 5, 0.5 * a)
    cr.restore()


def ticket(cr, x, y, s, col=GOLD, a=1.0, size=34):
    font(cr, size, True); w = tw(cr, s) + 60
    rrect(cr, x - w / 2, y - 34, w, 68, 10); fillc(cr, col, a)
    for sx in (-1, 1):
        circle(cr, x + sx * w / 2, y, 14); fillc(cr, (0.06, 0.08, 0.13), a)
    text(cr, s, x, y + size * 0.36, size, DARK, a)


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
    draw_stairs(cr, 1480, 900, 58, 48, n if t > 0.8 else n - 1, pos, t, face="shock" if (t > 1.2 and n >= 8) else ("cold" if t > 1.2 else "neutral"))


# ------------------------------------------------------------ ladder
def s_trick_ladder(cr, t, d, A, C):
    m = A["mode"]; sw, sh = 104, 58; cx, gy = 1000, 900
    x0 = cx - 5 * sw
    if m == "reveal":
        built = lin(t, 0.2, 0.55 * d) * 10
        draw_stairs(cr, cx, gy, sw, sh, 0, 0, t, built=built)
        f1 = prog(t, 0.3 * d)
        rrect(cr, x0, gy + 0, 4 * sw, 10, 5); fillc(cr, GOLD, f1)
        if f1 > 0: price_tag(cr, x0 + 2 * sw, 470, "$9.99", GOLD, DARK, 40, f1, -0.08)
        arrow(cr, x0 + 2 * sw, 520, x0 + 2 * sw, gy - 3 * sh - 30, GOLD, 4, f1)
        f = prog(t, 0.6 * d)
        if f > 0:
            x = x0 + 9 * sw + sw / 2; y = gy - 10 * sh
            tag(cr, x - 60, y - 200, "INSIDE YOUR HEAD", RED, WHITE, 34, f)
            with pop(cr, x, y - 80, f):
                brain(cr, x, y - 70, 0.55)
    elif m == "question":
        draw_stairs(cr, cx, gy, sw, sh, 0, 0, t, hl=(1, 2, 3), hl_col=TEAL)
        n = 3; x = x0 + n * sw; y = gy - n * sh
        cr.set_dash([14, 10]); line(cr, x, y - 10, x, 260, TEAL, 4, prog(t, 0.2)); cr.set_dash([])
        with pop(cr, x, 210, popin(t, 0.2)):
            rrect(cr, x - 310, 160, 620, 90, 20); fillc(cr, TEAL, 0.9)
            text(cr, "MOST PEOPLE NOTICE THESE", x, 220, 34, DARK)
        k = 0.5 * d
        x = x0 + 9 * sw + sw / 2; y = gy - 10 * sh
        pulse = 1 + 0.08 * math.sin(t * 5)
        glow(cr, x, y - 90, 200, RED, 0.45 * prog(t, k))
        with pop(cr, x, y - 90, popin(t, k) * pulse):
            text(cr, "?", x, y - 50, 150, GOLD)
        text(cr, "NOBODY ELSE NEEDED", x - 150, y - 210, 32, GOLD, prog(t, k + 0.3))
    elif m == "highlight":
        draw_stairs(cr, cx, gy, sw, sh, A["at"], A["at"], t, hl=(6, 7, 8, 9, 10), hl_col=RED)
        with pop(cr, 760, 200, popin(t, 0.1 * d)):
            tag(cr, 560, 200, "STORES", GOLD, DARK, 36); tag(cr, 820, 200, "MENUS", GOLD, DARK, 36)
        labs = [("YOUR PHONE", 0.4), ("YOUR PEOPLE", 0.55), ("YOUR HEAD", 0.72)]
        for i, (s, k) in enumerate(labs):
            f = popin(t, k * d)
            if f > 0:
                with pop(cr, 1360, 260 + i * 100, f):
                    tag(cr, 1360, 260 + i * 100, s, RED, WHITE, 36)
    elif m == "outro":
        draw_stairs(cr, cx, gy, sw, sh, 0, 0, t)
        for i, (n, lab) in enumerate([(1, "THE .99"), (6, "FREE TRIAL"), (8, "SLOT MACHINE")]):
            ti = d * (0.15 + 0.22 * i)
            f = popin(t, ti)
            x = x0 + (n - 1) * sw + sw / 2; y = gy - n * sh
            if f > 0:
                with pop(cr, x, y - 70, f):
                    circle(cr, x, y - 70, 42); fillc(cr, GOLD); text(cr, "?", x, y - 50, 56, DARK)
                text(cr, lab, x, y - 140, 28, GOLD, prog(t, ti))
        text(cr, "WHICH ONE GETS YOU?", 640, 250, 54, WHITE, prog(t, 0.05))


# ------------------------------------------------------------ hook
def s_midnight_app(cr, t, d, A, C):
    ph = A["phase"]
    rrect(cr, 160, 180, 300, 240, 14); fillc(cr, (0.05, 0.07, 0.14)); rrect(cr, 160, 180, 300, 240, 14); strokec(cr, WHITE, 4, 0.35)
    moon(cr, 380, 260, 34)
    digital_clock(cr, 310, 540, 1)
    text(cr, "12:00 AM" if ph == 1 else "12:40 AM", 310, 562, 52, RED)
    hx, hy = person(cr, 700, 880, 1.45, face="neutral" if ph == 1 else "shock", ra=-150, re=-170, look=1)
    phone(cr, hx + 120, hy + 70, 0.75, scroll=t * (0.4 if ph == 1 else 2.5), glow_a=1.0, rot=10)
    if ph == 1:
        with pop(cr, 1350, 420, popin(t, 0.3 * d)):
            mini_bubble(cr, 1350, 420, "JUST CHECKING ONE THING", PANEL, WHITE, 40)
    else:
        items = [("NEW SUBSCRIPTION", RED), ("FULL CART", GOLD), ("HOW DID THIS HAPPEN?", TEAL)]
        tt = seq(t, d, 3, 0.1, 0.6)
        for i, (s, col) in enumerate(items):
            f = popin(t, tt[i])
            if f > 0:
                y = 280 + i * 170
                with pop(cr, 1400, y, f):
                    panel(cr, 1400, y, 640, 120, PANEL, col)
                    if i == 0:
                        rrect(cr, 1130, y - 30, 70, 60, 10); fillc(cr, RED); text(cr, "$", 1165, y + 18, 44, WHITE)
                    elif i == 1:
                        cart_icon(cr, 1165, y + 10, 0.5, GOLD, 1, 5)
                    else:
                        text(cr, "?", 1165, y + 24, 70, TEAL)
                    text(cr, s, 1230, y + 14, fit(cr, s, 38, 480), WHITE, 1, "l")


def s_ab_test(cr, t, d, A, C):
    # two screen versions tested on crowds
    for i, (x, lab, col) in enumerate([(560, "VERSION A", GREY), (1360, "VERSION B", GOLD)]):
        f = popin(t, 0.05 * d + i * 0.4)
        if f <= 0: continue
        with pop(cr, x, 420, f):
            big_phone(cr, x, 420, 260, 440)
            rrect(cr, x - 90, 340, 180, 60, 12); fillc(cr, col)
            text(cr, "BUY", x, 382, 34, DARK)
            text(cr, lab, x, 700, 40, col)
    # crowd dots flowing to B
    for k in range(40):
        rr = random.Random(k)
        st = rr.random() * 0.6 * d
        f = lin(t, st, st + 1.2)
        if f <= 0 or f >= 1: continue
        tx = 1360 if rr.random() < 0.75 else 560
        x = mix(960 + rr.uniform(-80, 80), tx + rr.uniform(-80, 80), eio(f)); y = mix(880, 560, eio(f))
        circle(cr, x, y, 9); fillc(cr, WHITE, 0.8 * (1 - f))
    k = 0.45 * d
    f = prog(t, k)
    if f > 0:
        bar(cr, 1200, 800, 320, 26, 0.75 * f, GOLD, None, "WINNER", 1)
        bar(cr, 400, 800, 320, 26, 0.25 * f, GREY)
    with pop(cr, CX, 180, popin(t, 0.65 * d)):
        tag(cr, CX, 180, "TESTED ON MILLIONS", RED, WHITE, 44)


# ------------------------------------------------------------ L1 .99
def s_left_digit(cr, t, d, A, C):
    with pop(cr, 700, 440, popin(t, 0.05)):
        price_tag(cr, 700, 440, "$9.99", GOLD, DARK, 120, 1, -0.05)
    # eye scanning first digit only
    f = prog(t, 0.25 * d)
    hx, hy = person(cr, 1500, 880, 1.3, face="happy" if t > 0.6 * d else "neutral", look=-1)
    if f > 0:
        cr.set_dash([12, 10]); line(cr, hx - 40, hy - 10, 560, 440, TEAL, 4, f); cr.set_dash([])
        circle(cr, 560, 440, 80); strokec(cr, TEAL, 6, f)
    k = 0.55 * d
    f2 = popin(t, k)
    if f2 > 0:
        with pop(cr, 1400, 300, f2):
            thought(cr, 1400, 300, 360, 140, hx - 30, hy - 60)
            text(cr, "≈ $9", 1400, 322, 64, GOLD)
    text(cr, "NOT $10", 700, 700, 64, RED, prog(t, 0.75 * d))


def s_catalog_three(cr, t, d, A, C):
    ph = A["phase"]
    prices = ["$44", "$49", "$54"]; sales = [0.5, 0.82, 0.5]
    tag(cr, CX, 170, "SAME CLOTHES · THREE CATALOGS", PANEL, WHITE, 38, prog(t, 0.05))
    for i, p in enumerate(prices):
        x = 520 + i * 440
        f = popin(t, 0.1 * d + i * 0.25) if ph == 1 else 1
        if f <= 0: continue
        with pop(cr, x, 450, f):
            panel(cr, x, 440, 320, 400, PANEL, GOLD if (ph == 2 and i == 1) else WHITE)
            # little shirt
            cr.save(); cr.translate(x, 380)
            cr.move_to(-60, -60); cr.line_to(-20, -75); cr.line_to(20, -75); cr.line_to(60, -60); cr.line_to(90, -20)
            cr.line_to(60, 0); cr.line_to(50, -20); cr.line_to(50, 60); cr.line_to(-50, 60); cr.line_to(-50, -20); cr.line_to(-60, 0)
            cr.line_to(-90, -20); cr.close_path(); fillc(cr, PURPLE); cr.restore()
            text(cr, p, x, 560, 70, GOLD if i == 1 else WHITE)
        if ph == 2:
            g = prog(t, 0.1 * d + i * 0.15, 0.8)
            h = 180 * sales[i] * g
            rrect(cr, x - 60, 880 - h, 120, h, 10); fillc(cr, GOLD if i == 1 else GREY)
            if i == 1 and g > 0.9:
                text(cr, "SOLD MORE", x, 880 - h - 24, 34, GOLD)
    if ph == 2:
        with pop(cr, 1640, 300, popin(t, 0.6 * d)):
            star(cr, 1640, 300, 50)


# ------------------------------------------------------------ L2 decoy
def popcorn_box(cr, x, y, s, col=RED, a=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    for i in range(9):
        circle(cr, -45 + (i % 5) * 22, -160 - (i // 5) * 22 + (i % 2) * 6, 20); fillc(cr, (0.98, 0.95, 0.8), a)
    cr.move_to(-70, -150); cr.line_to(70, -150); cr.line_to(50, 0); cr.line_to(-50, 0); cr.close_path(); fillc(cr, WHITE, a)
    for k in (-35, 0, 35):
        cr.move_to(k - 10, -150); cr.line_to(k + 10, -150); cr.line_to(k * 0.7 + 7, 0); cr.line_to(k * 0.7 - 7, 0); cr.close_path(); fillc(cr, col, a)
    cr.restore()


def s_popcorn(cr, t, d, A, C):
    ph = A["phase"]
    items = [("SMALL", "$4", 0.7, 520), ("MEDIUM", "$7.50", 0.9, 960), ("LARGE", "$8", 1.15, 1400)]
    for i, (n, p, s, x) in enumerate(items):
        if i == 1 and ph == 1:
            f = popin(t, 0.55 * d)
        else:
            f = 1 if ph == 2 else popin(t, 0.05 * d + (0 if i == 0 else 0.25 * d))
        if f <= 0: continue
        dim = 0.35 if (ph == 2 and i == 1) else 1
        with pop(cr, x, 600, f):
            popcorn_box(cr, x, 640, s, RED, dim)
            text(cr, n, x, 720, 40, WHITE, dim)
            price_tag(cr, x, 800, p, GOLD if i != 1 else GREY, DARK, 40, dim)
    if ph == 1:
        text(cr, "NEW!", 960, 300, 44, TEAL, prog(t, 0.65 * d))
    else:
        f = prog(t, 0.15 * d)
        cross(cr, 960, 480, 90, f, RED, 12)
        with pop(cr, 1400, 260, popin(t, 0.45 * d)):
            tag(cr, 1400, 260, "WHAT A DEAL!", GOLD, DARK, 44)
        person(cr, 1720, 880, 1.0, face="happy", ra=-140, re=-150)


def s_decoy_scale(cr, t, d, A, C):
    # balance: A vs B, decoy dropped next to B tips it
    tilt = 0.18 * eio(lin(t, 0.35 * d, 0.65 * d))
    cx, cy = CX, 420
    cr.move_to(cx - 60, 860); cr.line_to(cx, cy + 20); cr.line_to(cx + 60, 860); cr.close_path(); fillc(cr, PANEL)
    cr.save(); cr.translate(cx, cy); cr.rotate(tilt)
    line(cr, -520, 0, 520, 0, WHITE, 10)
    for sx, lab, col in ((-1, "A", TEAL), (1, "B", GOLD)):
        line(cr, sx * 460, 0, sx * 460, 140, WHITE, 3, 0.6)
        rrect(cr, sx * 460 - 110, 140, 220, 30, 10); fillc(cr, WHITE, 0.8)
        circle(cr, sx * 460 - (40 if sx > 0 and t > 0.3 * d else 0), 90, 50); fillc(cr, col)
        text(cr, lab, sx * 460 - (40 if sx > 0 and t > 0.3 * d else 0), 110, 54, DARK)
    f = popin(t, 0.25 * d)
    if f > 0:
        with pop(cr, 520, 100, f):
            circle(cr, 520, 100, 36); fillc(cr, GREY); text(cr, "B-", 520, 116, 36, DARK)
    cr.restore()
    circle(cr, cx, cy, 16); fillc(cr, GOLD)
    text(cr, "THE DECOY", 1640, 300, 44, GREY, prog(t, 0.3 * d))
    arrow(cr, 1640, 330, 1520, 400, GREY, 4, prog(t, 0.3 * d))
    with pop(cr, CX, 200, popin(t, 0.7 * d)):
        tag(cr, CX, 200, "NEVER CHOSEN. STILL WORKS.", RED, WHITE, 40)


def s_menu_board(cr, t, d, A, C):
    board(cr, 820, 500, 900, 640, "MENU")
    rows = [("Coffee", "$3"), ("Latte", "$5"), ("Latte, medium", "$5.80"), ("Latte, large", "$6")]
    for i, (n, p) in enumerate(rows):
        f = prog(t, 0.08 * d + i * 0.3)
        y = 330 + i * 110
        text(cr, n, 420, y, 46, WHITE, f, "l"); text(cr, p, 1220, y, 46, GOLD, f, "r")
    k = 0.5 * d
    if t > k:
        f = prog(t, k)
        rrect(cr, 400, 330 + 2 * 110 - 52, 840, 74, 14); strokec(cr, RED, 6, f)
        with pop(cr, 1520, 440, popin(t, k + 0.2)):
            mini_bubble(cr, 1520, 440, "WHY IS THIS HERE?", PANEL, WHITE, 36)
    person(cr, 1550, 880, 1.1, face="neutral" if t < k else "cold", look=-1)


# ------------------------------------------------------------ L3 frame
def beef_pack(cr, x, y, s=1.0, a=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    rrect(cr, -150, -90, 300, 180, 24); fillc(cr, WHITE, 0.9 * a)
    for k in range(12):
        rr = random.Random(k)
        circle(cr, rr.uniform(-110, 110), rr.uniform(-55, 55), rr.uniform(22, 36)); fillc(cr, mixc(BEEF, (0.95, 0.8, 0.8), rr.random() * 0.4), a)
    cr.restore()


def s_beef_labels(cr, t, d, A, C):
    for i, (x, lab, col) in enumerate([(560, "75% LEAN", GREEN), (1360, "25% FAT", RED)]):
        f = popin(t, 0.05 * d + i * 0.3 * d)
        if f <= 0: continue
        with pop(cr, x, 460, f):
            beef_pack(cr, x, 440, 1.2)
            tag(cr, x, 640, lab, col, DARK if col == GREEN else WHITE, 56)
    f = popin(t, 0.7 * d)
    if f > 0:
        with pop(cr, CX, 450, f):
            circle(cr, CX, 450, 60); fillc(cr, GOLD); text(cr, "=", CX, 478, 80, DARK)
        text(cr, "SAME MEAT. TURNED AROUND.", CX, 820, 48, GOLD, prog(t, 0.75 * d))


def s_taste_test(cr, t, d, A, C):
    tag(cr, CX, 160, "1988 TASTE STUDY", PANEL, WHITE, 38, prog(t, 0.02))
    table(cr, CX, 700, 900)
    for i, (x, lab, col, face) in enumerate([(640, "75% LEAN", GREEN, "happy"), (1280, "25% FAT", RED, "cold")]):
        person(cr, x + (-150 if i == 0 else 150), 880, 1.15, face=face if t > 0.3 * d else "neutral", ra=-100, re=-160)
        beef_pack(cr, x, 640, 0.55)
        tag(cr, x, 540, lab, col, DARK if col == GREEN else WHITE, 34)
        sc = [4.5, 3.0][i]
        for k in range(5):
            f = prog(t, 0.25 * d + k * 0.12)
            star(cr, x - 120 + k * 60, 380, 24, GOLD if k < sc else (0.3, 0.32, 0.4), f * (1 if k < sc else 0.8))
    with pop(cr, CX, 260, popin(t, 0.65 * d)):
        tag(cr, CX, 260, "AFTER TASTING: STILL PULLED, JUST LESS", TEAL, DARK, 34)


def s_frame_flip(cr, t, d, A, C):
    flip = eio(lin(t, 0.35 * d, 0.55 * d))
    sc = abs(math.cos(flip * math.pi))
    front = flip < 0.5
    cr.save(); cr.translate(CX, 440); cr.scale(max(0.02, sc), 1)
    panel(cr, 0, 0, 900, 340, GREEN if front else RED, WHITE, 0.9)
    text(cr, "90% SURVIVE" if front else "10% DIE", 0, 40, 120, DARK if front else WHITE)
    cr.restore()
    face = "happy" if front else "shock"
    person(cr, 400, 880, 1.1, face=face, look=1)
    person(cr, 1520, 880, 1.1, face=face, look=-1)
    with pop(cr, CX, 760, popin(t, 0.7 * d)):
        tag(cr, CX, 760, "SAME MATH. DIFFERENT FEELING.", GOLD, DARK, 40)


# ------------------------------------------------------------ L4 crowd
def s_crowd_badges(cr, t, d, A, C):
    big_phone(cr, 760, 500, 420, 700, glow_a=1)
    rrect(cr, 610, 250, 300, 220, 14); fillc(cr, PURPLE, 0.8)
    text(cr, "$29.99", 760, 540, 48, WHITE)
    badges = [("BESTSELLER", GOLD, 1350, 280), ("MOST POPULAR", TEAL, 1450, 480), ("10,000 BOUGHT TODAY", RED, 1380, 680)]
    tt = seq(t, d, 3, 0.05, 0.6)
    for i, (s, col, x, y) in enumerate(badges):
        f = popin(t, tt[i])
        if f > 0:
            with pop(cr, x, y, f):
                tag(cr, x, y, s, col, DARK if col != RED else WHITE, 44)
            arrow(cr, x - 200, y + 20, 990, 450 + i * 40, col, 4, 0.6 * prog(t, tt[i]))


def s_towel_card(cr, t, d, A, C):
    ph = A["phase"]
    towel(cr, 380, 620, 1.3, TEAL)
    card_txt = ["HELP SAVE THE", "ENVIRONMENT."] if ph == 1 else ["MOST GUESTS AT THIS HOTEL", "REUSE THEIR TOWELS."]
    with pop(cr, 900, 400, popin(t, 0.05)):
        panel(cr, 900, 400, 720, 260, WHITE, WHITE, 0.95, 18)
        for k, l in enumerate(card_txt):
            text(cr, l, 900, 380 + k * 70, fit(cr, l, 50, 640), DARK)
    val = 0.35 if ph == 1 else 0.44
    f = prog(t, 0.3 * d, 1.0)
    shown = (0.35 if ph == 1 else mix(0.35, 0.44, f)) if ph == 2 else 0.35 * f
    x0 = 620; w = 640
    bar(cr, x0, 720, w, 40, shown / 0.6, GOLD if ph == 2 else GREY, "TOWELS REUSED", f"{int(round(shown * 100))}%")
    if ph == 2:
        with pop(cr, 1580, 380, popin(t, 0.6 * d)):
            tag(cr, 1580, 380, "ONE SENTENCE", RED, WHITE, 40)
        person(cr, 1600, 880, 1.0, face="happy")


def s_fake_crowd(cr, t, d, A, C):
    hx, hy = person(cr, 500, 880, 1.3, face="neutral", look=1)
    with pop(cr, 520, 330, popin(t, 0.1 * d)):
        thought(cr, 520, 330, 300, 120, hx, hy - 70)
        text(cr, "NOT SURE...", 520, 345, 40, WHITE)
    # crowd of cardboard figures
    for i in range(6):
        x = 1050 + i * 130
        f = popin(t, 0.25 * d + i * 0.12)
        if f <= 0: continue
        with pop(cr, x, 880, f):
            person(cr, x, 880, 0.85, face="happy", ra=-150, re=-160)
        if t > 0.6 * d:
            # props reveal: flat stand behind
            line(cr, x + 30, 880, x + 55, 760, WOOD, 6, prog(t, 0.6 * d))
    with pop(cr, 1370, 300, popin(t, 0.62 * d)):
        tag(cr, 1370, 300, "EASY TO FAKE", RED, WHITE, 46)


def s_restaurant_line(cr, t, d, A, C):
    # two restaurants, one empty, one with line
    for x, name, busy in ((520, "EMPTY", False), (1340, "PACKED", True)):
        rrect(cr, x - 220, 300, 440, 320, 16); fillc(cr, PANEL); rrect(cr, x - 220, 300, 440, 320, 16); strokec(cr, WHITE, 3, 0.4)
        cr.move_to(x - 240, 300); cr.line_to(x, 220); cr.line_to(x + 240, 300); cr.close_path(); fillc(cr, RED if busy else GREY, 0.8)
        door(cr, x, 620)
        text(cr, name, x, 280, 30, WHITE, 0.8)
    for i in range(6):
        f = prog(t, 0.05 * d + i * 0.15)
        person(cr, 1500 + i * 70 - 300 * (1 - f), 880, 0.7, face="neutral", a=f, look=-1)
    p = eio(lin(t, 0.4 * d, 0.8 * d))
    person(cr, mix(900, 1880, p), 880, 0.95, face="happy" if p > 0.9 else "neutral", look=1, **(walk_pose(t * 1.5) if 0 < p < 1 else {}))
    with pop(cr, 520, 760, popin(t, 0.55 * d)):
        mini_bubble(cr, 520, 760, "PROBABLY GREAT FOOD", PANEL, GREY, 30)


# ------------------------------------------------------------ L5 default
def s_ticked_boxes(cr, t, d, A, C):
    panel(cr, 820, 500, 1000, 600)
    text(cr, "CHECKOUT", 820, 270, 46, GOLD)
    rows = ["Subscribe to our newsletter", "Share my data with partners", "Auto-renew: ON"]
    tt = seq(t, d, 3, 0.1, 0.6)
    for i, s in enumerate(rows):
        f = prog(t, tt[i])
        y = 400 + i * 130
        checkbox(cr, 420, y, 60, 1 if f > 0 else 0, f)
        text(cr, s, 480, y + 16, 44, WHITE, f, "l")
    hx, hy = person(cr, 1600, 880, 1.2, face="neutral" if t < 0.7 * d else "shock", look=-1)
    with pop(cr, 1600, 330, popin(t, 0.72 * d)):
        mini_bubble(cr, 1600, 330, "I NEVER TICKED THAT", PANEL, WHITE, 34, tail=(1570, 460))


def s_donor_bars(cr, t, d, A, C):
    tag(cr, CX, 170, "ONLINE ORGAN DONOR EXPERIMENT", PANEL, WHITE, 36, prog(t, 0.02))
    rows = [("DEFAULT: DONOR", 0.82, GOLD), ("DEFAULT: NOT A DONOR", 0.42, RED)]
    for i, (lab, v, col) in enumerate(rows):
        k = 0.15 * d + i * 0.35 * d
        f = prog(t, k, 1.2)
        y = 380 + i * 220
        bar(cr, 460, y, 1000, 64, v * f, col, lab if f > 0 else None, f"{int(round(v * 100 * f))}%" if f > 0 else None, 1)
        if f > 0:
            checkbox(cr, 400, y + 32, 50, 1 if i == 0 else 0)
    heart(cr, 1650, 830, 50, RED, prog(t, 0.75 * d))
    text(cr, "SAME PEOPLE. ONE TICKED BOX.", 860, 840, 44, WHITE, prog(t, 0.75 * d))


def s_nothing_choice(cr, t, d, A, C):
    hx, hy = person(cr, 640, 880, 1.4, face="neutral", la=10, ra=-10)
    text(cr, "DO NOTHING", 640, 400, 48, GREY, prog(t, 0.05))
    k = 0.4 * d
    f = prog(t, k, 0.6)
    if f > 0:
        # hand from above ticking the box
        x = mix(1700, 1250, f); y = mix(150, 440, f)
        line(cr, x + 60, 120, x, y, WHITE, 14)
        circle(cr, x, y, 18); fillc(cr, WHITE)
        checkbox(cr, 1250, 500, 90, prog(t, k + 0.5))
        text(cr, "SOMEONE ELSE CHOSE", 1250, 640, 44, RED, prog(t, k + 0.6))
    cr.set_dash([10, 10]); line(cr, 760, 500, 1180, 500, GREY, 3, prog(t, k)); cr.set_dash([])


# ------------------------------------------------------------ L6 free trial
def s_free_trial(cr, t, d, A, C):
    ph = A["phase"]
    if ph == 1:
        big_phone(cr, 760, 500, 420, 700, glow_a=1)
        text(cr, "FREE", 760, 420, 90, GREEN)
        text(cr, "30 DAYS", 760, 510, 54, WHITE)
        f = popin(t, 0.4 * d)
        if f > 0:
            with pop(cr, 760, 640, f):
                rrect(cr, 620, 600, 280, 80, 40); fillc(cr, GREEN); text(cr, "START", 760, 655, 38, DARK)
        tags = [("NO RISK", 0.2), ("CANCEL ANYTIME", 0.55)]
        for i, (s, k) in enumerate(tags):
            with pop(cr, 1400, 380 + i * 160, popin(t, k * d)):
                tag(cr, 1400, 380 + i * 160, s, TEAL, DARK, 44)
    else:
        # calendar of 30 days filling, then MINE heart
        f = lin(t, 0.05 * d, 0.45 * d)
        for k in range(30):
            x = 330 + (k % 10) * 80; y = 300 + (k // 10) * 80
            on = k < f * 30
            rrect(cr, x - 32, y - 32, 64, 64, 10); fillc(cr, GOLD if on else PANEL, 0.9 if on else 1)
        hx, hy = person(cr, 1450, 880, 1.3, face="happy" if t < 0.6 * d else "sad", la=60, ra=-60, le=120, re=-120)
        with pop(cr, 1450, 300, popin(t, 0.4 * d)):
            mini_bubble(cr, 1450, 300, "IT'S MINE NOW", PANEL, GOLD, 40)
        if t > 0.6 * d:
            heart(cr, 700, 720, 60, RED, 1, broken=prog(t, 0.65 * d))
            text(cr, "LOSING IT HURTS", 700, 840, 44, RED, prog(t, 0.65 * d))


def s_mug_prices(cr, t, d, A, C):
    tag(cr, CX, 160, "THE MUG EXPERIMENT", PANEL, WHITE, 40, prog(t, 0.02))
    # owner
    person(cr, 520, 880, 1.2, face="cold", ra=-110, re=-150)
    mug(cr, 640, 740, 0.9)
    text(cr, "OWNER", 520, 410, 40, WHITE, prog(t, 0.1 * d))
    person(cr, 1400, 880, 1.2, face="neutral", look=-1, la=40, ra=-40)
    text(cr, "BUYER", 1400, 410, 40, WHITE, prog(t, 0.25 * d))
    f1 = popin(t, 0.35 * d)
    if f1 > 0:
        with pop(cr, 520, 300, f1):
            mini_bubble(cr, 520, 300, "SELL FOR ~$7", PANEL, GOLD, 40)
    f2 = popin(t, 0.5 * d)
    if f2 > 0:
        with pop(cr, 1400, 300, f2):
            mini_bubble(cr, 1400, 300, "PAY ~$3", PANEL, TEAL, 40)
    with pop(cr, CX, 560, popin(t, 0.7 * d)):
        tag(cr, CX, 560, "SAME MUG · 2X+", GOLD, DARK, 46)


def s_still_paying(cr, t, d, A, C):
    # dusty app icon, monthly charges stacking
    rrect(cr, 380, 320, 280, 280, 50); fillc(cr, PURPLE, 0.4); rrect(cr, 380, 320, 280, 280, 50); strokec(cr, WHITE, 4, 0.3)
    text(cr, "LAST OPENED:", 520, 680, 34, GREY, prog(t, 0.1 * d))
    text(cr, "5 MONTHS AGO", 520, 730, 40, WHITE, prog(t, 0.15 * d))
    for k in range(6):
        rr = random.Random(k)
        circle(cr, 400 + rr.random() * 240, 340 + rr.random() * 240, 4 + rr.random() * 4); fillc(cr, GREY, 0.5)
    months = ["JAN", "FEB", "MAR", "APR", "MAY"]
    tt = seq(t, d, 5, 0.15, 0.7)
    for i, m in enumerate(months):
        f = popin(t, tt[i])
        if f > 0:
            y = 280 + i * 110
            with pop(cr, 1300, y, f):
                panel(cr, 1300, y, 560, 90, PANEL, RED)
                text(cr, m, 1080, y + 14, 36, WHITE, 1, "l")
                text(cr, "- $12.99", 1530, y + 14, 40, RED, 1, "r")


# ------------------------------------------------------------ L7 guilt
def s_guilt_popup(cr, t, d, A, C):
    with pop(cr, 820, 480, popin(t, 0.05)):
        panel(cr, 820, 480, 900, 600, WHITE, WHITE, 0.96, 30)
        text(cr, "WAIT! 20% OFF", 820, 300, 64, DARK)
        text(cr, "just for you", 820, 360, 36, GREY)
    f = popin(t, 0.25 * d)
    if f > 0:
        with pop(cr, 820, 490, f):
            rrect(cr, 520, 440, 600, 110, 55); fillc(cr, GREEN)
            text(cr, "YES, I WANT TO SAVE!", 820, 510, 44, DARK)
    f2 = prog(t, 0.5 * d)
    if f2 > 0:
        s = "no thanks, I don't like saving money"
        text(cr, s, 820, 660, fit(cr, s, 30, 760), GREY, f2)
        line(cr, 480, 672, 1160, 672, GREY, 2, f2)
    person(cr, 1590, 880, 1.2, face="sad" if t > 0.6 * d else "neutral", look=-1)


def s_shame_no(cr, t, d, A, C):
    hx, hy = person(cr, 760, 880, 1.4, face="sad" if t > 0.4 * d else "neutral", ra=-60, re=-80)
    # finger hovering over NO, which shrinks
    sz = mix(1.0, 0.55, eio(lin(t, 0.3 * d, 0.6 * d)))
    with pop(cr, 1300, 480, sz):
        rrect(cr, 1150, 430, 300, 100, 50); fillc(cr, GREY, 0.6); text(cr, "NO", 1300, 498, 50, WHITE)
    with pop(cr, 1300, 330, popin(t, 0.1 * d)):
        rrect(cr, 1100, 270, 400, 120, 60); fillc(cr, GREEN); text(cr, "YES", 1300, 350, 60, DARK)
    for k in range(3):
        f = popin(t, 0.45 * d + k * 0.25)
        if f > 0:
            with pop(cr, 1580 + k * 50, 600 + k * 60, f):
                text(cr, "!", 1580 + k * 50, 620 + k * 60, 60, RED)
    with pop(cr, CX, 200, popin(t, 0.65 * d)):
        tag(cr, CX, 200, "SAYING NO FEELS EMBARRASSING", RED, WHITE, 40)


def s_dark_patterns(cr, t, d, A, C):
    items = [("CANCEL? 5 MENUS DEEP", 0.05), ("SNEAKY ITEMS IN CART", 0.3), ("FTC 2022: \"DARK PATTERNS\"", 0.62)]
    # nested menus
    for k in range(5):
        f = prog(t, 0.05 * d + k * 0.12)
        rrect(cr, 260 + k * 40, 260 + k * 40, 360, 240, 16); fillc(cr, PANEL, f); rrect(cr, 260 + k * 40, 260 + k * 40, 360, 240, 16); strokec(cr, WHITE, 2, 0.4 * f)
    text(cr, "cancel", 610, 600, 26, GREY, prog(t, 0.6))
    f = prog(t, 0.3 * d)
    cart_icon(cr, 1460, 480, 1.4, WHITE, f, int(lin(t, 0.3 * d, 0.55 * d) * 5))
    if f > 0:
        with pop(cr, 1560, 280, popin(t, 0.45 * d)):
            tag(cr, 1560, 280, "+1 ADDED", RED, WHITE, 34)
    for i, (s, k) in enumerate(items):
        ff = popin(t, k * d)
        if ff > 0:
            x = [500, 1460, CX][i]; y = [760, 760, 170][i]
            with pop(cr, x, y, ff):
                tag(cr, x, y, s, GOLD if i == 2 else PANEL, DARK if i == 2 else WHITE, 36)


# ------------------------------------------------------------ L8 slot machine
def s_pigeon_lever(cr, t, d, A, C):
    tag(cr, CX, 160, "B. F. SKINNER", PANEL, WHITE, 40, prog(t, 0.02))
    # box
    rrect(cr, 560, 300, 800, 520, 20); strokec(cr, WHITE, 5, 0.6)
    # lever
    press = abs(math.sin(t * 5)) > 0.6
    line(cr, 1180, 600, 1240, 560 if press else 520, GOLD, 12)
    # pigeon: body + head
    bob = 10 if press else 0
    cr.save(); cr.translate(1030, 700)
    cr.save(); cr.scale(1.5, 1); circle(cr, 0, 0, 70); fillc(cr, GREY); cr.restore()
    circle(cr, 90, -50 + bob, 40); fillc(cr, GREY)
    circle(cr, 102, -58 + bob, 7); fillc(cr, DARK)
    cr.move_to(125, -50 + bob); cr.line_to(150, -42 + bob); cr.line_to(125, -36 + bob); cr.close_path(); fillc(cr, GOLD)
    line(cr, -20, 70, -30, 110, GOLD, 5); line(cr, 20, 70, 30, 110, GOLD, 5)
    cr.restore()
    # random pellets
    for k in range(6):
        tk = (0.15 + k * 0.13 + (k % 3) * 0.04) * d
        f = lin(t, tk, tk + 0.4)
        if 0 < f < 1:
            circle(cr, 1260, mix(420, 790, f), 12); fillc(cr, GOLD, 1 - f * 0.3)
    k = 0.6 * d
    with pop(cr, 1640, 460, popin(t, k)):
        tag(cr, 1640, 400, "RANDOM FOOD", GOLD, DARK, 34)
        tag(cr, 1640, 480, "= MORE PRESSING", RED, WHITE, 34)


def s_pull_refresh(cr, t, d, A, C):
    big_phone(cr, 820, 500, 440, 760, glow_a=1)
    cyc = 1.3
    u = (t % cyc) / cyc; n = int(t // cyc)
    pull = math.sin(min(1, u / 0.5) * math.pi) * 120 if u < 0.5 else 0
    # spinner
    if pull > 10:
        cr.new_path(); cr.arc(820, 220 + pull * 0.6, 22, t * 8, t * 8 + 4.5); strokec(cr, WHITE, 5)
    for i in range(5):
        y = 230 + pull + i * 110
        if y < 820:
            rrect(cr, 640, y, 360, 90, 12); fillc(cr, (0.3, 0.38, 0.62), 0.8)
    hit = (n % 3 == 2)
    if u > 0.5:
        lab = "1 NEW!" if hit else "NOTHING NEW"
        col = GOLD if hit else GREY
        f = prog(u * cyc, 0.5 * cyc, 0.3)
        tag(cr, 820, 180, lab, col, DARK, 34, f)
    hx, hy = person(cr, 1480, 880, 1.3, face="happy" if (hit and u > 0.5) else "neutral", look=-1, ra=-130, re=-120 + (pull * 0.3))
    with pop(cr, 1500, 300, popin(t, 0.55 * d)):
        mini_bubble(cr, 1500, 300, "ONE MORE PULL...", PANEL, WHITE, 36)


def s_quote_card(cr, t, d, A, C):
    panel(cr, CX, 450, 1400, 460, PANEL, PURPLE)
    text(cr, "\u201C", 340, 360, 220, PURPLE, prog(t, 0.05))
    l1, l2 = A["q"]
    text(cr, l1, CX, 430, fit(cr, l1, 60, 1200), WHITE, prog(t, 0.15 * d))
    text(cr, l2, CX, 520, fit(cr, l2, 60, 1200), GOLD, prog(t, 0.45 * d))
    text(cr, "— " + A["who"], CX, 620, 30, GREY, prog(t, 0.6 * d))
    phone(cr, 1620, 800, 0.6, scroll=t, glow_a=0.6)


def s_check_again(cr, t, d, A, C):
    hx, hy = person(cr, 700, 880, 1.4, face="neutral" if t < 0.5 * d else "tired", ra=-150, re=-170, look=1)
    phone(cr, hx + 120, hy + 70, 0.75, scroll=0, glow_a=0.8, rot=10)
    with pop(cr, 1300, 330, popin(t, 0.1 * d)):
        mini_bubble(cr, 1300, 330, "NOTHING.", PANEL, GREY, 44)
    digital_clock(cr, 1320, 560, 1)
    text(cr, "9:14" if t < 0.55 * d else "9:15", 1320, 582, 56, RED)
    with pop(cr, 1300, 760, popin(t, 0.6 * d)):
        tag(cr, 1300, 760, "CHECK AGAIN", GOLD, DARK, 44)


# ------------------------------------------------------------ L9 mirror
def s_mirror_two(cr, t, d, A, C):
    ph = A["phase"]
    sway = math.sin(t * 2) * 8
    if ph == 1:
        big_phone(cr, 420, 460, 200, 340, 0.4)
        cross(cr, 420, 460, 70, prog(t, 0.2 * d), RED, 10)
        person(cr, 1000, 880, 1.3, face="neutral", lean=sway, ra=-60, re=-100, look=1)
        person(cr, 1400, 880, 1.3, face="happy", lean=-sway * 0.2, look=-1)
        with pop(cr, 1200, 300, popin(t, 0.4 * d)):
            tag(cr, 1200, 300, "IT COMES FROM A PERSON", GOLD, DARK, 40)
    else:
        lag = math.sin((t - 0.3) * 2) * 8
        person(cr, 700, 880, 1.4, face="happy", lean=sway, ra=-60, re=-100, look=1)
        person(cr, 1220, 880, 1.4, face="happy", lean=-lag, la=60, le=100, look=-1)
        cr.set_dash([10, 10]); line(cr, CX, 260, CX, 880, TEAL, 3, 0.5); cr.set_dash([])
        labs = ["WORDS", "POSTURE", "ENERGY"]
        tt = seq(t, d, 3, 0.1, 0.45)
        for i, s in enumerate(labs):
            with pop(cr, CX, 300 + i * 90, popin(t, tt[i])):
                tag(cr, CX, 300 + i * 90, s, TEAL, DARK, 34)
        f = prog(t, 0.65 * d)
        if f > 0:
            # shield dropping
            y = mix(560, 860, f)
            cr.move_to(1420, y - 70); cr.line_to(1500, y - 50); cr.line_to(1500, y + 10); cr.line_to(1420, y + 60); cr.line_to(1340, y + 10); cr.line_to(1340, y - 50); cr.close_path()
            fillc(cr, GREY, 1 - 0.5 * f)
            text(cr, "GUARD DROPS", 1420, 480, 34, RED, f)


def s_waitress_order(cr, t, d, A, C):
    table(cr, 620, 760, 420)
    person(cr, 520, 880, 1.1, face="neutral", sit=True, look=1)
    person(cr, 980, 880, 1.25, face="happy", ra=-100, re=-160, look=-1)
    rrect(cr, 1030, 640, 70, 90, 6); fillc(cr, WHITE)
    with pop(cr, 420, 330, popin(t, 0.05 * d)):
        mini_bubble(cr, 420, 330, "SALAD, NO ONIONS", PANEL, WHITE, 34, tail=(470, 460))
    with pop(cr, 1000, 230, popin(t, 0.25 * d)):
        mini_bubble(cr, 1000, 230, "SALAD, NO ONIONS.", TEAL, DARK, 34, tail=(990, 360))
    k = 0.6 * d
    f = popin(t, k)
    if f > 0:
        with pop(cr, 1520, 450, f):
            panel(cr, 1520, 450, 520, 260, PANEL, GREY)
            text(cr, "OTHER HALF:", 1520, 380, 32, GREY)
            text(cr, "\"COMING RIGHT UP!\"", 1520, 480, 40, WHITE)
    text(cr, "THE NETHERLANDS", 260, 180, 30, GREY, prog(t, 0.02), "l")


def s_tip_jar(cr, t, d, A, C):
    for i, (x, lab, n, col) in enumerate([(640, "NOT COPIED", 3, GREY), (1280, "COPIED", 6, GOLD)]):
        # jar
        rrect(cr, x - 130, 400, 260, 380, 30); strokec(cr, WHITE, 6, 0.7)
        rrect(cr, x - 150, 380, 300, 30, 10); fillc(cr, WHITE, 0.5)
        k = int(lin(t, 0.1 * d, 0.6 * d) * n * 3)
        for c in range(min(k, n * 3)):
            coin(cr, x - 90 + (c % 4) * 60, 750 - (c // 4) * 40, 24)
        text(cr, lab, x, 340, 40, col)
    with pop(cr, CX, 200, popin(t, 0.65 * d)):
        tag(cr, CX, 200, "BIGGER TIPS", GOLD, DARK, 46)
    text(cr, "one report: almost double", 1280, 850, 30, GREY, prog(t, 0.7 * d))


def s_mirror_roles(cr, t, d, A, C):
    roles = [("FRIENDS", "NATURALLY", GREEN, "happy"), ("SALESPERSON", "ON PURPOSE", GOLD, "happy"),
             ("SCAMMER", "ON PURPOSE", RED, "cold"), ("SMOOTH TALKER", "ON PURPOSE", PURPLE, "cold")]
    tt = seq(t, d, 4, 0.05, 0.6)
    for i, (r, how, col, face) in enumerate(roles):
        f = popin(t, tt[i])
        if f <= 0: continue
        x = 330 + i * 420
        with pop(cr, x, 700, f):
            person(cr, x, 860, 1.0, face=face)
            tag(cr, x, 500, r, col, DARK if col != RED else WHITE, 32)
            text(cr, how, x, 420, 28, GREY)


# ------------------------------------------------------------ L10 yourself
def s_ski_trips(cr, t, d, A, C):
    tag(cr, CX, 160, "1985 SUNK COST STUDY", PANEL, WHITE, 38, prog(t, 0.02))
    for i, (x, price, fun, col) in enumerate([(560, "$100", "LESS FUN", GREY), (1360, "$50", "MORE FUN", GREEN)]):
        f = popin(t, 0.08 * d + i * 0.25)
        if f <= 0: continue
        with pop(cr, x, 440, f):
            panel(cr, x, 440, 520, 380, PANEL, col)
            # mountain
            cr.move_to(x - 160, 520); cr.line_to(x - 40, 340); cr.line_to(x + 30, 430); cr.line_to(x + 80, 370); cr.line_to(x + 170, 520); cr.close_path(); fillc(cr, BLUE, 0.7)
            cr.move_to(x - 75, 395); cr.line_to(x - 40, 340); cr.line_to(x - 10, 385); cr.close_path(); fillc(cr, WHITE)
            text(cr, price, x, 320, 64, GOLD)
            text(cr, fun, x, 590, 38, col)
    k = 0.55 * d
    if t > k:
        f = prog(t, k, 0.8)
        circle(cr, 560, 440, 290 * f + 1); strokec(cr, RED, 8, f)
        with pop(cr, 560, 820, popin(t, k + 0.3)):
            tag(cr, 560, 820, "MOST PICKED THIS", RED, WHITE, 38)
    person(cr, CX, 880, 0.9, face="shock" if t > k else "neutral")


def s_theater_seats(cr, t, d, A, C):
    tag(cr, CX, 160, "THEATER SEASON TICKETS", PANEL, WHITE, 38, prog(t, 0.02))
    rows = [("FULL PRICE", 4.11, GOLD), ("DISCOUNT", 3.3, GREY)]
    for i, (lab, v, col) in enumerate(rows):
        y = 380 + i * 230
        ticket(cr, 420, y, lab, col, prog(t, 0.05 * d + i * 0.2), 30)
        n = int(lin(t, 0.2 * d, 0.7 * d) * 5 * v / 4.11 + 0.5)
        for s in range(5):
            on = s < n if i == 0 else s < min(n, 3)
            person(cr, 720 + s * 170, y + 100, 0.6, face="happy" if on else "neutral", a=1 if on else 0.18, head_only=False)
    text(cr, "SHOWS ATTENDED, FIRST HALF OF SEASON", CX, 880, 32, GREY, prog(t, 0.6 * d))


def s_sunk_boat(cr, t, d, A, C):
    # sinking boat labelled with paid things; person keeps bailing
    sink = 60 * eio(lin(t, 0.1 * d, 0.9 * d))
    rock = math.sin(t * 2) * 0.05
    cr.save(); cr.translate(900, 640 + sink); cr.rotate(rock)
    cr.move_to(-320, -40); cr.line_to(320, -40); cr.line_to(240, 80); cr.line_to(-240, 80); cr.close_path(); fillc(cr, WOOD)
    cr.restore()
    person(cr, 860, 600 + sink, 1.1, face="strain", ra=-150, re=-170, la=150, le=170)
    # water
    cr.rectangle(0, 700, W, 220); fillc(cr, BLUE, 0.35)
    for k in range(8):
        x = (k * 260 + t * 60) % W
        cr.new_path(); cr.arc(x, 700, 40, math.pi, 2 * math.pi); strokec(cr, WHITE, 3, 0.3)
    labs = [("TERRIBLE MOVIE", 0.15), ("YEARS INVESTED", 0.5)]
    for i, (s, k) in enumerate(labs):
        with pop(cr, [460, 1400][i], 300, popin(t, k * d)):
            tag(cr, [460, 1400][i], 300, s, PANEL, WHITE, 38)
            text(cr, "\"BUT I PAID\"" if i == 0 else "\"BUT I GAVE IT YEARS\"", [460, 1400][i], 400, 34, GOLD)
    text(cr, "SUNK COST", 1500, 560, 56, RED, prog(t, 0.7 * d))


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
            text(cr, "WHICH TRICK?", CX, 850, 60, GOLD)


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
SCENES.update({k: v for k, v in _V3.items() if k not in SCENES})
SCENES.update({k[2:]: v for k, v in globals().items() if k.startswith("s_")})
