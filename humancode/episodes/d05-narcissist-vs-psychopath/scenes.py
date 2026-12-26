import math, random
from lib_v2scenes import *
from lib_v3scenes import tag, heart, psycho, mask_shape, PSY
from lib_v3scenes import SCENES as _V3

CX = 960
NARC = (1.0, 0.55, 0.78)      # narcissist colour (pink-magenta)
NAMES8 = ["", "THE FUEL", "THE MIRROR", "THE HONEST QUESTION", "THE TRIGGER", "EMPATHY", "THE MASK", "HOW MANY?", "WHO IS MORE DANGEROUS?"]


# ------------------------------------------------------------ helpers
def fit(cr, s, size, maxw):
    font(cr, size, True)
    w = tw(cr, s)
    return size if w <= maxw else size * maxw / w


def panel(cr, x, y, w, h, col=PANEL, border=WHITE, a=1.0, r=24):
    rrect(cr, x - w / 2, y - h / 2, w, h, r); fillc(cr, col, a)
    rrect(cr, x - w / 2, y - h / 2, w, h, r); strokec(cr, border, 3, 0.35 * a)


def crown(cr, x, y, s=1.0, col=GOLD, a=1.0, crack=0.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.move_to(-40, 20); cr.line_to(-44, -22); cr.line_to(-22, 0); cr.line_to(0, -32); cr.line_to(22, 0); cr.line_to(44, -22); cr.line_to(40, 20); cr.close_path()
    fillc(cr, col, a)
    for px in (-44, 0, 44):
        circle(cr, px, -26 if px else -36, 6); fillc(cr, WHITE, 0.8 * a)
    if crack > 0:
        cr.move_to(-6, -20); cr.line_to(4, -6); cr.line_to(-4, 4); cr.line_to(8, 20)
        strokec(cr, DARK, 4, a * crack)
    cr.restore()


def narc(cr, x, y, s=1.0, face="happy", a=1.0, label=False, crown_a=1.0, crack=0.0, **pose):
    hx, hy = person(cr, x, y, s, face=face, a=a, col=(0.98, 0.93, 0.96), **pose)
    # scarf
    cr.save(); cr.translate(hx, hy); cr.scale(s, s)
    rrect(cr, -26, 30, 52, 14, 7); fillc(cr, NARC, a)
    cr.move_to(10, 40); cr.line_to(24, 90); cr.line_to(8, 88); cr.close_path(); fillc(cr, NARC, a)
    cr.restore()
    if crown_a > 0:
        crown(cr, hx, hy - 50 * s, 0.7 * s, GOLD, a * crown_a, crack)
    if label: text(cr, "NARCISSIST", x, y + 60 * s, 40 * min(1.2, s), NARC, a)
    return hx, hy


def psy(cr, x, y, s=1.0, face="cold", a=1.0, label=False, **pose):
    hx, hy = psycho(cr, x, y, s, face=face, a=a, **pose)
    if label: text(cr, "PSYCHOPATH", x, y + 60 * s, 40 * min(1.2, s), PSY, a)
    return hx, hy


def split_bg(cr, a=1.0):
    g = cairo.LinearGradient(0, 0, W, 0)
    g.add_color_stop_rgba(0, *NARC, 0.07 * a); g.add_color_stop_rgba(0.5, 0, 0, 0, 0); g.add_color_stop_rgba(1, *PSY, 0.07 * a)
    cr.set_source(g); cr.paint()
    line(cr, CX, 160, CX, 900, WHITE, 3, 0.18 * a)


def desk(cr, x, y, w=300):
    rrect(cr, x - w / 2, y - 14, w, 18, 6); fillc(cr, (0.55, 0.42, 0.32))
    line(cr, x - w / 2 + 24, y, x - w / 2 + 24, y + 110, (0.55, 0.42, 0.32), 10)
    line(cr, x + w / 2 - 24, y, x + w / 2 - 24, y + 110, (0.55, 0.42, 0.32), 10)


def donut(cr, x, y, r=26, a=1.0):
    circle(cr, x, y, r); fillc(cr, (0.85, 0.6, 0.35), a)
    circle(cr, x, y, r * 0.78); fillc(cr, NARC, a)
    circle(cr, x, y, r * 0.32); fillc(cr, DARK, a)


def speaker(cr, x, y, s=1.0, a=1.0, waves=0.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    rrect(cr, -30, -26, 34, 52, 6); fillc(cr, WHITE, a)
    cr.move_to(4, -26); cr.line_to(40, -56); cr.line_to(40, 56); cr.line_to(4, 26); cr.close_path(); fillc(cr, WHITE, a)
    for i in range(3):
        if waves > i / 3:
            cr.new_path(); cr.arc(50, 0, 30 + i * 26, -0.7, 0.7); strokec(cr, GOLD, 6, a * (1 - i * 0.25))
    cr.restore()


def mini_bubble(cr, x, y, s, col=PANEL, tcol=WHITE, size=34, a=1.0, tail=None):
    font(cr, size, True); w = tw(cr, s) + 60
    bubble(cr, x, y, w, size * 2.2, col=col, border=col if col != PANEL else WHITE, tail=tail, a=a)
    text(cr, s, x, y + size * 0.35, size, tcol, a)


def heartline(cr, x0, y0, w, amp, t, col, a=1.0, speed=1.0):
    cr.new_path()
    for k in range(0, int(w), 4):
        u = (k / 140.0 + t * speed) % 1.0
        yy = 0
        if 0.40 < u < 0.45: yy = -amp
        elif 0.45 < u < 0.5: yy = amp * 0.5
        cr.line_to(x0 + k, y0 + yy)
    strokec(cr, col, 5, a)


# ------------------------------------------------------------ round card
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
    narc(cr, mix(-200, 300, prog(t, 0.2, 0.6)), 900, 1.1, face="happy")
    psy(cr, mix(2120, 1620, prog(t, 0.2, 0.6)), 900, 1.1, face="cold")
    # mini progress dots
    for i in range(8):
        x = CX - 210 + i * 60
        circle(cr, x, 760, 14); fillc(cr, GOLD if i < n else WHITE, 1 if i < n else 0.2)


# ------------------------------------------------------------ rounds board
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
            tag(cr, CX, 860, "MOST PEOPLE PICK WRONG", RED, WHITE, 36)
        narc(cr, 400, 910, 0.55, a=prog(t, 0.2)); psy(cr, 1520, 910, 0.55, a=prog(t, 0.2))
    if m == "highlight":
        with pop(cr, CX, 870, popin(t, 0.3 * d)):
            tag(cr, CX, 870, "THE REAL SPLIT STARTS HERE", RED, WHITE, 36)


# ------------------------------------------------------------ hook
def s_office_donuts(cr, t, d, A, C):
    ground(cr, 880, 0, W, 0.2)
    # window with morning sun
    rrect(cr, 140, 180, 360, 260, 14); fillc(cr, (0.25, 0.4, 0.6), 0.6); rrect(cr, 140, 180, 360, 260, 14); strokec(cr, WHITE, 4, 0.4)
    sun(cr, 420, 260, 40, t, 0.9)
    text(cr, "MONDAY 9:00 AM", 320, 500, 34, GOLD, prog(t, 0.05))
    desk(cr, 1250, 740, 520)
    # donut box
    rrect(cr, 1080, 640, 340, 90, 10); fillc(cr, WHITE)
    for i in range(4):
        donut(cr, 1120 + i * 86, 690, 30)
    u = eio(lin(t, 0.05 * d, 0.3 * d))
    pose = walk_pose(t, 7, 20) if 0 < u < 1 else {"ra": -120}
    hx, hy = narc(cr, mix(400, 760, u), 880, 1.3, face="happy", crown_a=0, **pose)
    for i, x in enumerate([1520, 1700]):
        person(cr, x, 880, 1.05, face="happy" if t > 0.35 * d else "neutral")
    names = ["HI SARAH!", "MIKE, RIGHT?"]
    tt = seq(t, d, 2, 0.35, 0.55)
    for i, nme in enumerate(names):
        f = popin(t, tt[i])
        if f > 0:
            with pop(cr, 1120 + i * 380, 360, f): mini_bubble(cr, 1120 + i * 380, 360, nme, GOLD, DARK, 32)
    k = 0.7 * d
    if t > k:
        tag(cr, hx, hy - 140, "SO FUNNY STORY...", PANEL, WHITE, 30, prog(t, k))


def s_two_desks(cr, t, d, A, C):
    split_bg(cr)
    tag(cr, CX, 170, "FRIDAY", GOLD, DARK, 44, prog(t, 0.05))
    # left: narcissist wants applause
    narc(cr, 480, 860, 1.25, face="happy", ra=-150, re=-170)
    f = prog(t, 0.25 * d)
    for i in range(3):
        a_ = f * (0.6 + 0.4 * math.sin(t * 6 + i))
        x = 280 + i * 200
        cr.save(); cr.translate(x, 340 + 10 * math.sin(t * 5 + i)); cr.rotate(-0.2 + i * 0.2)
        text(cr, "CLAP", 0, 0, 40, NARC, a_); cr.restore()
    text(cr, "NEEDS YOU TO CLAP", 480, 470, 38, NARC, prog(t, 0.3 * d))
    # right: psychopath doesn't need you
    hx, hy = psy(cr, 1440, 860, 1.25, face="cold")
    g = prog(t, 0.55 * d)
    text(cr, "DOESN'T NEED YOU AT ALL", 1440, 470, 36, PSY, g)
    person(cr, 1700, 860, 0.8, face="sad", a=0.35 * g)
    cross(cr, 1700, 640, 40, prog(t, 0.65 * d, 0.4), RED)


def s_same_outside(cr, t, d, A, C):
    f = eio(lin(t, 0.15 * d, 0.6 * d))
    # two identical silhouettes in suits, labels appear underneath
    for i, (x, col, lab) in enumerate([(700, NARC, "NARCISSIST"), (1220, PSY, "PSYCHOPATH")]):
        person(cr, x, 820, 1.5, face="happy", col=(0.8, 0.82, 0.88))
        cr.save(); cr.translate(x, 820); cr.scale(1.5, 1.5)
        cr.move_to(-7, -150); cr.line_to(7, -150); cr.line_to(4, -100); cr.line_to(0, -92); cr.line_to(-4, -100); cr.close_path(); fillc(cr, GREY)
        cr.restore()
        tag(cr, x, 890, lab, col, DARK, 34, prog(t, 0.2 * d + i * 0.4))
    with pop(cr, CX, 250, popin(t, 0.6 * d)):
        tag(cr, CX, 250, "SAME ON THE OUTSIDE", GOLD, DARK, 44)
    text(cr, "=", CX, 600, 120, WHITE, 0.6 * prog(t, 0.5 * d))


def s_pro_only(cr, t, d, A, C):
    with pop(cr, CX, 420, popin(t, 0.1)):
        panel(cr, CX, 420, 1100, 320, PANEL, WHITE, 1, 30)
        circle(cr, 560, 420, 70); fillc(cr, TEAL); text(cr, "+", 560, 450, 90, DARK)
        text(cr, "ONLY A TRAINED PROFESSIONAL", 1030, 400, 42, WHITE); text(cr, "CAN DIAGNOSE", 1030, 470, 44, TEAL)
    k = 0.55 * d
    f = popin(t, k)
    if f > 0:
        with pop(cr, CX, 730, f):
            tag(cr, 700, 730, "PATTERNS", GREEN, DARK, 40)
            tag(cr, 1220, 730, "LABELS FOR YOUR EX", PANEL, GREY, 34)
        line(cr, 1050, 730, mix(1050, 1390, prog(t, k + 0.4)), 730, RED, 8, f)


# ------------------------------------------------------------ R1 fuel
def s_narc_signs(cr, t, d, A, C):
    narc(cr, 330, 880, 1.4, face="happy", ra=-100)
    board(cr, 1150, 500, 1100, 600, "9 SIGNS · 3 OF THE BIGGEST")
    items = [("GRANDIOSE", "sense of self-importance"), ("NEEDS", "admiration"), ("LACKS", "empathy")]
    tt = seq(t, d, 3, 0.25, 0.75)
    for i, (h, s) in enumerate(items):
        f = popin(t, tt[i])
        if f <= 0: continue
        y = 340 + i * 150
        with pop(cr, 1150, y, f):
            rrect(cr, 650, y - 55, 1000, 110, 18); fillc(cr, (0.16, 0.18, 0.27))
            text(cr, h, 700, y + 16, 46, NARC, 1, "l")
            text(cr, s, 1070, y + 14, fit(cr, s, 38, 560), WHITE, 1, "l")
    for i in range(6):
        circle(cr, 870 + i * 56, 770, 16); fillc(cr, WHITE, 0.15)
    text(cr, "+ 6 MORE", 1300, 782, 30, GREY, prog(t, 0.8 * d))


def s_praise_battery(cr, t, d, A, C):
    hx, hy = narc(cr, 420, 880, 1.4, face="strain" if t < 0.55 * d else "happy")
    k = 0.5 * d
    lvl = 0.03 if t < k else mix(0.03, 1.0, eio(lin(t, k, k + 1.4)))
    with pop(cr, 1150, 420, popin(t, 0.05)):
        battery(cr, 1150, 420, 520, 220, lvl)
        text(cr, f"{int(lvl * 100)}%", 1150, 440, 70, WHITE if lvl > 0.3 else RED)
    if t < k:
        text(cr, "PANIC", 1150, 640, 50, RED, 0.6 + 0.4 * math.sin(t * 8))
    else:
        f = prog(t, k)
        cr.set_dash([14, 10]); line(cr, 1150, 540, 1150, 700, GOLD, 6, f); cr.set_dash([])
        tag(cr, 1150, 760, "PRAISE = CHARGER", GOLD, DARK, 40, f)
        for i in range(3):
            star(cr, 1500 + i * 90, 300 + 30 * math.sin(t * 4 + i), 24, GOLD, f)


def s_boredom_meter(cr, t, d, A, C):
    psy(cr, 400, 880, 1.4, face="tired" if t < 0.6 * d else "cold")
    board(cr, 1200, 470, 900, 520, "HARE PSYCHOPATHY CHECKLIST")
    f = popin(t, 0.15 * d)
    if f > 0:
        with pop(cr, 1200, 380, f):
            checkbox(cr, 830, 380, 50, prog(t, 0.3 * d, 0.4))
            text(cr, "Need for stimulation", 880, 395, 44, WHITE, 1, "l")
            text(cr, "/ gets bored easily", 880, 455, 36, GREY, 1, "l")
    k = 0.45 * d
    lvl = clamp(lin(t, k, k + 1.6))
    bar(cr, 850, 620, 700, 40, lvl, mixc(GOLD, RED, lvl), "BOREDOM", f"{int(lvl * 100)}%", prog(t, k))
    if lvl > 0.95:
        text(cr, "Z  z  z", 400, 560, 50, GREY, 0.7)


def s_likes_vs_risk(cr, t, d, A, C):
    split_bg(cr)
    # left: narcissist checking likes
    hx, hy = narc(cr, 420, 880, 1.2, face="happy", ra=-150, re=-170)
    phone(cr, hx + 90, hy + 70, 1.0)
    n = int(lin(t, 0.1 * d, 0.6 * d) * 248)
    heart(cr, 380, 360, 36, RED, prog(t, 0.1 * d))
    text(cr, f"{n}", 470, 380, 60, WHITE, prog(t, 0.1 * d), "l")
    text(cr, "WHO LIKED IT?", 480, 470, 34, NARC, prog(t, 0.3 * d))
    # right: psychopath bored at party, eyeing a red button / fast car
    k = 0.5 * d
    psy(cr, 1300, 880, 1.2, face="tired" if t < k + 0.6 else "cold", look=1)
    for i in range(3):
        x = 1100 + i * 120
        line(cr, x, 220, x + 40, 260, [GOLD, NARC, TEAL][i], 6, 0.6)
    text(cr, "PARTY", 1240, 330, 32, GREY, prog(t, 0.05))
    f = popin(t, k)
    if f > 0:
        with pop(cr, 1640, 560, f):
            circle(cr, 1640, 560, 70); fillc(cr, RED); circle(cr, 1640, 560, 70); strokec(cr, WHITE, 5, 0.6)
            text(cr, "RISK", 1640, 575, 34, WHITE)
        text(cr, "SOMETHING RISKIER", 1500, 430, 32, PSY, prog(t, k + 0.3))


def s_watch_vs_happen(cr, t, d, A, C):
    split_bg(cr)
    # narcissist on stage, spotlight, eye watching
    cr.move_to(420, 140); cr.line_to(250, 850); cr.line_to(590, 850); cr.close_path(); fillc(cr, GOLD, 0.12)
    narc(cr, 420, 850, 1.2, face="happy", ra=-150, la=150)
    with pop(cr, 420, 260, popin(t, 0.15 * d)):
        cr.save(); cr.translate(420, 260); cr.scale(1.8, 1)
        circle(cr, 0, 0, 30); fillc(cr, WHITE); cr.restore()
        circle(cr, 420, 260, 18); fillc(cr, NARC)
    tag(cr, 420, 380, "WATCH ME", NARC, DARK, 38, prog(t, 0.2 * d))
    # psychopath: lightning / dice
    k = 0.5 * d
    psy(cr, 1500, 850, 1.2, face="cold")
    f = popin(t, k)
    if f > 0:
        with pop(cr, 1500, 300, f):
            lightning(cr, 1440, 300, 1.4, GOLD)
            rrect(cr, 1520, 250, 90, 90, 14); fillc(cr, WHITE); circle(cr, 1545, 275, 8); fillc(cr, DARK); circle(cr, 1585, 315, 8); fillc(cr, DARK)
        tag(cr, 1500, 420, "MAKE SOMETHING HAPPEN", PSY, DARK, 32, prog(t, k + 0.2))


def s_convo_arrows(cr, t, d, A, C):
    tag(cr, CX, 170, "YOU'LL KNOW IF...", PANEL, GREY, 36, prog(t, 0.05))
    you = (420, 880); them = (1580, 880)
    person(cr, *you, 1.3, face="neutral" if t < 0.5 * d else "tired")
    hx, hy = narc(cr, *them, 1.3, face="happy")
    topics = ["MY DAY WAS...", "MY PROMOTION", "MY TRIP", "MY NEW CAR"]
    tt = seq(t, d, 4, 0.1, 0.7)
    for i, s in enumerate(topics):
        f = popin(t, tt[i])
        if f <= 0: continue
        y = 300 + i * 110
        mine = i == 0
        x = 620 if mine else 1150
        with pop(cr, x, y, f):
            mini_bubble(cr, x, y, s, PANEL if mine else NARC, WHITE if mine else DARK, 32)
        if mine and t > tt[1]:
            line(cr, 520, y, 760, y, RED, 6, prog(t, tt[1]))


# ------------------------------------------------------------ R2 mirror
def s_both_crowns(cr, t, d, A, C):
    split_bg(cr)
    narc(cr, 560, 880, 1.4, face="happy", crown_a=prog(t, 0.2 * d))
    hx, hy = psy(cr, 1360, 880, 1.4, face="cold")
    crown(cr, hx, hy - 70, 1.0, GOLD, prog(t, 0.45 * d))
    with pop(cr, CX, 250, popin(t, 0.6 * d)):
        tag(cr, CX, 250, "GRANDIOSE SELF-WORTH", GOLD, DARK, 44)
    text(cr, "ON BOTH LISTS", CX, 360, 36, WHITE, prog(t, 0.7 * d))


def s_glass_crown(cr, t, d, A, C):
    k = 0.45 * d
    crack = prog(t, k + 0.5, 0.3)
    hx, hy = narc(cr, 520, 880, 1.6, face="happy" if t < k + 0.5 else "shock", crown_a=0)
    # big glass crown
    with pop(cr, 520, 420, popin(t, 0.1)):
        crown(cr, 520, 420, 2.4, (0.75, 0.9, 1.0), 0.55, crack)
    glow(cr, 520, 400, 160, (0.75, 0.9, 1.0), 0.25)
    text(cr, "GLASS", 520, 260, 54, (0.75, 0.9, 1.0), prog(t, 0.15 * d))
    items = ["FRAGILE SELF-ESTEEM", "VERY SENSITIVE TO CRITICISM"]
    tt = seq(t, d, 2, 0.35, 0.6)
    for i, s in enumerate(items):
        f = popin(t, tt[i])
        if f > 0:
            with pop(cr, 1330, 420 + i * 150, f):
                panel(cr, 1330, 420 + i * 150, 800, 110, PANEL, NARC)
                text(cr, s, 1330, 436 + i * 150, fit(cr, s, 40, 740), WHITE)


def s_stone_crown(cr, t, d, A, C):
    hx, hy = psy(cr, 1400, 880, 1.6, face="cold")
    with pop(cr, 1400, 420, popin(t, 0.1)):
        crown(cr, 1400, 420, 2.4, (0.5, 0.52, 0.56), 1.0)
        for i in range(6):
            circle(cr, 1340 + i * 24, 440 + (i % 2) * 10, 4); fillc(cr, DARK, 0.4)
    text(cr, "STONE", 1400, 260, 54, GREY, prog(t, 0.15 * d))
    # small people holding signs fading out — doesn't need them
    k = 0.4 * d
    for i in range(3):
        x = 300 + i * 220
        a_ = 1 - 0.75 * prog(t, k + i * 0.2)
        person(cr, x, 880, 0.8, face="happy", ra=-160, a=a_)
        rrect(cr, x - 60, 560, 120, 70, 8); fillc(cr, WHITE, a_); text(cr, "YAY", x, 608, 30, DARK, a_)
    tag(cr, 520, 400, "DOESN'T NEED FANS", PSY, DARK, 36, prog(t, 0.6 * d))


# ------------------------------------------------------------ R3 honest question
def s_one_question(cr, t, d, A, C):
    tag(cr, CX, 170, "OHIO STATE · 2014", PANEL, GOLD, 36, prog(t, 0.05))
    with pop(cr, CX, 430, popin(t, 0.35 * d)):
        panel(cr, CX, 430, 1300, 260, WHITE, WHITE, 1, 30)
        text(cr, "\"I AM A NARCISSIST.\"", CX, 420, 76, DARK)
        text(cr, "To what extent do you agree?", CX, 500, 34, (0.3, 0.32, 0.4))
    k = 0.6 * d
    sel = 7 if t > k + 1.0 else 0
    for i in range(7):
        x = CX - 390 + i * 130
        f = popin(t, k + i * 0.08)
        if f <= 0: continue
        with pop(cr, x, 700, f):
            circle(cr, x, 700, 46); fillc(cr, GOLD if i + 1 == sel else PANEL)
            circle(cr, x, 700, 46); strokec(cr, WHITE, 3, 0.5)
            text(cr, str(i + 1), x, 716, 44, DARK if i + 1 == sel else WHITE)
    text(cr, "NOT TRUE OF ME", CX - 390, 800, 26, GREY, prog(t, k), "c")
    text(cr, "VERY TRUE OF ME", CX + 390, 800, 26, GREY, prog(t, k), "c")


def s_experiments_grid(cr, t, d, A, C):
    tt = seq(t, d, 11, 0.05, 0.4)
    for i in range(11):
        f = popin(t, tt[i])
        if f <= 0: continue
        x = 360 + (i % 6) * 240; y = 330 + (i // 6) * 200
        if i >= 6: x += 120
        with pop(cr, x, y, f):
            rrect(cr, x - 90, y - 70, 180, 140, 16); fillc(cr, PANEL); rrect(cr, x - 90, y - 70, 180, 140, 16); strokec(cr, GOLD, 3, 0.5)
            text(cr, f"#{i + 1}", x, y + 14, 44, GOLD)
    k = 0.5 * d
    n = int(lin(t, k, k + 1.5) * 2200)
    text(cr, f"{n:,}+ PEOPLE", CX, 720, 80, WHITE, prog(t, k))
    if t > k + 1.5:
        with pop(cr, CX, 840, popin(t, k + 1.5)):
            tag(cr, CX, 840, "ONE QUESTION WORKED", GREEN, DARK, 40)


def s_proud_hand(cr, t, d, A, C):
    hx, hy = narc(cr, 700, 880, 1.6, face="happy", ra=-170, re=-175)
    # raised hand -> "ME!"
    with pop(cr, hx + 140, hy - 220, popin(t, 0.2 * d)):
        mini_bubble(cr, hx + 140, hy - 220, "YEP, THAT'S ME!", NARC, DARK, 38)
    k = 0.5 * d
    f = popin(t, k)
    if f > 0:
        with pop(cr, 1400, 500, f):
            panel(cr, 1400, 500, 620, 260, PANEL, GOLD)
            text(cr, "\"ALMOST PROUD", 1400, 470, 44, GOLD); text(cr, "OF THE FACT\"", 1400, 540, 44, GOLD)
        text(cr, "not a negative quality to them", 1400, 700, 32, GREY, prog(t, k + 0.4))


def s_honest_bubble(cr, t, d, A, C):
    tag(cr, CX, 170, "YOU'LL KNOW IF...", PANEL, GREY, 36, prog(t, 0.05))
    hx, hy = narc(cr, 560, 880, 1.4, face="happy")
    person(cr, 1400, 880, 1.4, face="neutral" if t < 0.55 * d else "sad")
    with pop(cr, 700, 360, popin(t, 0.15 * d)):
        mini_bubble(cr, 700, 360, "I'M JUST BRUTALLY HONEST", NARC, DARK, 36, tail=(620, 560))
    k = 0.5 * d
    items = ["YOUR HAIR", "YOUR JOB", "YOUR COOKING"]
    for i, s in enumerate(items):
        f = popin(t, k + i * 0.35)
        if f <= 0: continue
        x = 1400 + (i - 1) * 170 * 0
        with pop(cr, 1400, 300 + i * 90, f):
            tag(cr, 1400, 300 + i * 90, s, RED, WHITE, 30)
        arrow(cr, 880, 420, 1220, 300 + i * 90, RED, 4, 0.4 * f, 14)


def s_magician(cr, t, d, A, C):
    hx, hy = psy(cr, 520, 880, 1.5, face="cold", ra=-100)
    # top hat
    cr.save(); cr.translate(hx, hy - 40)
    rrect(cr, -50, -10, 100, 14, 4); fillc(cr, (0.08, 0.08, 0.1)); rrect(cr, -32, -80, 64, 74, 6); fillc(cr, (0.08, 0.08, 0.1))
    rrect(cr, -32, -24, 64, 10, 3); fillc(cr, RED); cr.restore()
    # wand + sparkles
    line(cr, hx + 120, hy + 60, hx + 230, hy - 20, WHITE, 8)
    for i in range(5):
        an = t * 3 + i * 1.25
        star(cr, hx + 240 + 40 * math.cos(an), hy - 30 + 40 * math.sin(an), 10, GOLD, 0.8)
    board(cr, 1300, 480, 760, 520, "ON THE CHECKLIST")
    items = ["Pathological lying", "Conning", "Superficial charm"]
    tt = seq(t, d, 3, 0.1, 0.5)
    for i, s in enumerate(items):
        f = prog(t, tt[i], 0.3)
        if f > 0:
            checkbox(cr, 990, 400 + i * 100 - 14, 44, prog(t, tt[i] + 0.2, 0.3), f)
            text(cr, s, 1040, 400 + i * 100, 40, WHITE, f, "l")
    k = 0.7 * d
    if t > k:
        with pop(cr, CX, 850, popin(t, k)):
            tag(cr, 1300, 850, "ASKING = USELESS", RED, WHITE, 36)


# ------------------------------------------------------------ R4 trigger
def s_noise_game(cr, t, d, A, C):
    tag(cr, CX, 170, "JONES & PAULHUS · 2010", PANEL, GOLD, 34, prog(t, 0.05))
    # student writes essay -> reaction game with headphones
    person(cr, 420, 880, 1.2, face="neutral", sit=False, ra=-60)
    rrect(cr, 520, 560, 180, 230, 10); fillc(cr, WHITE, prog(t, 0.1 * d))
    for i in range(6):
        rrect(cr, 540, 590 + i * 30, 140 * prog(t, 0.15 * d + i * 0.1), 8, 4); fillc(cr, GREY, prog(t, 0.1 * d))
    text(cr, "ESSAY", 610, 530, 32, GOLD, prog(t, 0.1 * d))
    k = 0.45 * d
    f = prog(t, k)
    if f > 0:
        laptop(cr, 1260, 760, 1.6, 0.6)
        text(cr, "REACTION GAME", 1260, 470, 36, WHITE, f)
        speaker(cr, 1600, 560, 1.4, f, waves=lin(t, k + 0.3, k + 1.3))
        person(cr, 1750, 880, 0.9, face="shock" if t > k + 0.8 else "neutral", a=f)
        tag(cr, 1600, 380, "LOUD WHITE NOISE", RED, WHITE, 30, prog(t, k + 0.5))


def s_essay_note(cr, t, d, A, C):
    with pop(cr, 760, 500, popin(t, 0.05)):
        cr.save(); cr.translate(760, 500); cr.rotate(-0.04)
        rrect(cr, -300, -360, 600, 720, 12); fillc(cr, WHITE)
        for i in range(10):
            rrect(cr, -250, -300 + i * 50, 420 + 60 * math.sin(i), 10, 5); fillc(cr, GREY, 0.6)
        cr.restore()
    k = 0.3 * d
    f = prog(t, k, 0.3)
    if f > 0:
        cr.save(); cr.translate(760, 560); cr.rotate(-0.12)
        rrect(cr, -330, -110, 660, 220, 14); fillc(cr, (1, 0.93, 0.55), f)
        text(cr, "THIS IS THE WORST ESSAY", 0, -20, fit(cr, "THIS IS THE WORST ESSAY", 44, 620), RED, f)
        text(cr, "I HAVE EVER READ!!", 0, 50, 44, RED, f)
        cr.restore()
    narc(cr, 1500, 880, 1.4, face="shock" if t > k + 0.3 else "happy", crack=prog(t, k + 0.5))


def s_blast_meter(cr, t, d, A, C):
    narcw = A["who"] == "narc"
    col = NARC if narcw else PSY
    lab = "AFTER AN INSULT" if narcw else "AFTER BEING BLASTED FIRST"
    tag(cr, CX, 170, lab, col, DARK, 40, prog(t, 0.05))
    # two gauges: narcissism vs psychopathy predictor
    for i, (x, nm, c, hot) in enumerate([(620, "NARCISSISM", NARC, narcw), (1300, "PSYCHOPATHY", PSY, not narcw)]):
        lvl = (0.9 if hot else 0.25) * eio(lin(t, 0.2 * d, 0.7 * d))
        cx_, cy_ = x, 640
        cr.new_path(); cr.arc(cx_, cy_, 220, math.pi, 2 * math.pi); strokec(cr, WHITE, 26, 0.12)
        cr.new_path(); cr.arc(cx_, cy_, 220, math.pi, math.pi + math.pi * lvl); strokec(cr, c if hot else GREY, 26, 1)
        an = math.pi + math.pi * lvl
        line(cr, cx_, cy_, cx_ + math.cos(an) * 180, cy_ + math.sin(an) * 180, WHITE, 8)
        circle(cr, cx_, cy_, 18); fillc(cr, WHITE)
        text(cr, nm, cx_, cy_ + 90, 40, c)
        if hot:
            with pop(cr, cx_, 330, popin(t, 0.7 * d)):
                tag(cr, cx_, 330, "LOUDER BLASTS", RED, WHITE, 32)
            speaker(cr, cx_ + 250, 440, 0.9, 1, waves=(t * 2) % 1)
    if narcw:
        narc(cr, CX, 900, 0.75, face="angry", crown_a=0.8, crack=1)
    else:
        psy(cr, CX, 900, 0.75, face="angry")


def s_pride_vs_way(cr, t, d, A, C):
    split_bg(cr)
    # left: hurt pride -> enemy
    narc(cr, 460, 880, 1.3, face="angry", crack=1)
    tag(cr, 460, 260, "HURT THEIR PRIDE", NARC, DARK, 36, prog(t, 0.05))
    with pop(cr, 460, 380, popin(t, 0.25 * d)):
        tag(cr, 460, 380, "= AN ENEMY", RED, WHITE, 40)
    # right: you in the way -> target
    k = 0.5 * d
    psy(cr, 1640, 880, 1.3, face="cold")
    person(cr, 1260, 880, 1.0, face="shock" if t > k + 0.5 else "neutral", a=prog(t, k))
    f = prog(t, k + 0.3)
    for r in (110, 75, 40):
        circle(cr, 1260, 630, r); strokec(cr, RED, 6, f)
    circle(cr, 1260, 630, 10); fillc(cr, RED, f)
    tag(cr, 1450, 260, "GET IN THEIR WAY", PSY, DARK, 36, prog(t, k))
    with pop(cr, 1450, 380, popin(t, k + 0.4)):
        tag(cr, 1450, 380, "= A TARGET", RED, WHITE, 40)


# ------------------------------------------------------------ R5 empathy
def s_video_screen(cr, t, d, A, C):
    tag(cr, CX, 170, "HEPPER ET AL. · 2014", PANEL, GOLD, 34, prog(t, 0.05))
    with pop(cr, 1150, 480, popin(t, 0.1)):
        rrect(cr, 750, 260, 800, 460, 20); fillc(cr, (0.05, 0.06, 0.1)); rrect(cr, 750, 260, 800, 460, 20); strokec(cr, WHITE, 5, 0.6)
        person(cr, 1150, 720, 1.2, face="sad", col=(0.9, 0.88, 0.92))
        for i in range(3):
            circle(cr, 1185, 560 + ((t * 80 + i * 40) % 120), 6); fillc(cr, BLUE, 0.8)
        circle(cr, 1500, 300, 12); fillc(cr, RED, 0.5 + 0.5 * math.sin(t * 5))
        text(cr, "HER STORY", 1150, 780, 32, GREY)
    for i, x in enumerate([260, 460]):
        person(cr, x, 880, 1.0, face="neutral", look=1)
    text(cr, "PARTICIPANTS WATCH", 360, 560, 30, WHITE, prog(t, 0.4 * d))


def s_heart_rate(cr, t, d, A, C):
    ph = A["phase"]
    narc(cr, 300, 880, 1.2, face="neutral" if ph == 1 else "sad")
    board(cr, 1150, 470, 1150, 560, "HEART RATE")
    amp = 30 if ph == 1 else mix(30, 110, prog(t, 0.35 * d, 1.0))
    heartline(cr, 610, 520, 1080, amp, t, NARC, 1, 0.8)
    text(cr, "HIGH NARCISSISM", 640, 330, 30, NARC, 1, "l")
    cr.set_dash([10, 10]); line(cr, 610, 520 - 110, 1690, 520 - 110, GREEN, 3, 0.5); cr.set_dash([])
    text(cr, "NORMAL", 1690, 395, 26, GREEN, 0.7, "r")
    if ph == 1:
        with pop(cr, 1150, 700, popin(t, 0.4 * d)):
            tag(cr, 1150, 700, "LESS CONCERN · LOWER HEART RATE", PANEL, WHITE, 32)
    else:
        with pop(cr, 1150, 220, popin(t, 0.1)):
            pass
        mini_bubble(cr, 300, 520, "IMAGINE HOW SHE FEELS", GOLD, DARK, 24)
        with pop(cr, 1150, 700, popin(t, 0.6 * d)):
            tag(cr, 1150, 700, "THE GAP CLOSED", GREEN, DARK, 40)


def s_switch_wire(cr, t, d, A, C):
    split_bg(cr)
    # left: a light switch (off -> on)
    on = t > 0.35 * d
    with pop(cr, 480, 440, popin(t, 0.05)):
        rrect(cr, 380, 290, 200, 300, 20); fillc(cr, WHITE)
        rrect(cr, 445, 330 if on else 450, 70, 110, 12); fillc(cr, NARC)
    glow(cr, 480, 200, 120, GOLD, 0.5 if on else 0.0)
    circle(cr, 480, 200, 40); fillc(cr, GOLD if on else GREY, 1 if on else 0.4)
    text(cr, "A SWITCH TURNED OFF", 480, 700, 38, NARC, prog(t, 0.1 * d))
    narc(cr, 480, 900, 0.6, face="happy" if on else "neutral")
    # right: cut wire
    k = 0.5 * d
    f = prog(t, k)
    line(cr, 1180, 440, 1400, 440, GREY, 14, f); line(cr, 1480, 440, 1700, 440, GREY, 14, f)
    for xx, s in ((1400, 1), (1480, -1)):
        for j in range(3):
            line(cr, xx, 440, xx + s * 30, 440 + (j - 1) * 22, GOLD, 4, f)
    text(cr, "A MISSING WIRE?", 1440, 700, 38, PSY, prog(t, k + 0.2))
    with pop(cr, CX, 830, popin(t, 0.8 * d)):
        tag(cr, CX, 830, "RESEARCHERS STILL DEBATE", PANEL, GREY, 32)


def s_dog_car(cr, t, d, A, C):
    tag(cr, CX, 170, "YOU'VE SEEN THIS", PANEL, GREY, 36, prog(t, 0.05))
    person(cr, 360, 880, 1.3, face="sad")
    with pop(cr, 520, 350, popin(t, 0.1 * d)):
        mini_bubble(cr, 520, 350, "MY DOG DIED...", PANEL, WHITE, 36)
    hx, hy = narc(cr, 1600, 880, 1.3, face="happy", ra=-120)
    k = 0.3 * d
    with pop(cr, 1340, 480, popin(t, k)):
        mini_bubble(cr, 1340, 480, "THAT'S LIKE WHEN MY CAR BROKE DOWN", NARC, DARK, 30)
    k2 = 0.65 * d
    if t > k2:
        with pop(cr, CX, 700, popin(t, k2)):
            tag(cr, CX, 700, "THEY CAN CARE. THEY RARELY START THERE.", GOLD, DARK, 32)


def s_cold_checklist(cr, t, d, A, C):
    glow(cr, 400, 600, 300, PSY, 0.15)
    psy(cr, 400, 880, 1.5, face="cold")
    for i in range(10):
        x = (i * 173 + t * 40) % W
        circle(cr, x, (i * 97 + t * 60) % 900 + 120, 4); fillc(cr, (0.8, 0.9, 1.0), 0.5)
    board(cr, 1220, 480, 900, 560, "THE CHECKLIST READS COLDER")
    items = ["Callous / lack of empathy", "Shallow emotions", "No remorse or guilt"]
    tt = seq(t, d, 3, 0.15, 0.6)
    for i, s in enumerate(items):
        f = prog(t, tt[i], 0.3)
        if f > 0:
            checkbox(cr, 860, 380 + i * 120 - 14, 50, prog(t, tt[i] + 0.2, 0.3), f)
            text(cr, s, 910, 380 + i * 120, 42, PSY if i == 0 else WHITE, f, "l")


# ------------------------------------------------------------ R6 mask
def s_stage_mask(cr, t, d, A, C):
    # curtains
    for sx in (0, 1):
        x = 160 if sx == 0 else 1760
        rrect(cr, x - 160, 120, 320, 780, 10); fillc(cr, (0.55, 0.12, 0.2), 0.8)
    narc(cr, CX, 860, 1.4, face="happy", ra=-150, re=-170)
    props = [("BIG CAR", 560, 360), ("PERFECT PHOTOS", 1360, 360), ("I ALWAYS WIN", CX, 220)]
    tt = seq(t, d, 3, 0.2, 0.65)
    for i, (s, x, y) in enumerate(props):
        f = popin(t, tt[i])
        if f > 0:
            with pop(cr, x, y, f): tag(cr, x, y, s, NARC if i < 2 else GOLD, DARK, 36)


def s_mask_crack(cr, t, d, A, C):
    k = 0.3 * d
    # audience walks away
    for i in range(4):
        u = eio(lin(t, 0.05 * d + i * 0.2, k + i * 0.2))
        person(cr, 300 + i * 120 - 400 * u, 880, 0.8, face="neutral", a=1 - u, **walk_pose(t, 6, 18))
    hx, hy = narc(cr, 1150, 900, 1.2, face="angry" if t > k + 0.6 else "sad", crack=1 if t > k + 0.6 else 0)
    with pop(cr, 1150, 300, popin(t, 0.05)):
        cr.save(); cr.translate(1150, 300); cr.scale(2.0, 2.0)
        mask_shape(cr, 0, 0, 1.0, WHITE, 1)
        crk = prog(t, k + 0.3, 0.5)
        cr.move_to(-4, -40); cr.line_to(6, -18); cr.line_to(-6, 0); cr.line_to(8, 22); cr.line_to(0, 40)
        strokec(cr, DARK, 3, crk)
        cr.restore()
    k2 = 0.6 * d
    f = popin(t, k2)
    if f > 0:
        with pop(cr, 1150, 480, f):
            tag(cr, 1150, 480, "ANGER · EVEN RAGE", RED, WHITE, 38)
        text(cr, "when criticized or rejected", 1150, 560, 32, GREY, prog(t, k2 + 0.3))


def s_charm_tool(cr, t, d, A, C):
    hx, hy = psy(cr, 720, 880, 1.4, face="happy", ra=-110)
    # toolbox with "CHARM" label
    with pop(cr, 360, 760, popin(t, 0.1 * d)):
        rrect(cr, 220, 700, 280, 160, 14); fillc(cr, RED); rrect(cr, 300, 670, 120, 40, 10); strokec(cr, WHITE, 6)
        text(cr, "TOOLS", 360, 795, 38, WHITE)
    tag(cr, 720, 470, "CHARM = A TOOL", PSY, DARK, 38, prog(t, 0.2 * d))
    # target holding a gold bag; then bag empty -> walks away
    k = 0.6 * d
    has = t < k
    person(cr, 1400, 880, 1.2, face="happy" if has else "sad")
    if has:
        circle(cr, 1500, 760, 46); fillc(cr, GOLD); text(cr, "$", 1500, 778, 50, DARK)
        heart(cr, 1060, 520, 30, RED, 0.6 + 0.4 * math.sin(t * 5))
    else:
        text(cr, "ONLY WHILE THEY NEED IT", 1300, 400, 36, RED, prog(t, k))


# ------------------------------------------------------------ R7 how many
def s_people_grid(cr, t, d, A, C):
    m = A["mode"]
    col = NARC if m == "narc" else PSY
    tag(cr, CX, 165, "NARCISSISTIC PERSONALITY DISORDER" if m == "narc" else "PSYCHOPATHY · 2021 REVIEW", col, DARK, 34, prog(t, 0.05))
    n = int(lin(t, 0.05 * d, 0.45 * d) * 100)
    lit = (5 if t > 0.75 * d else 1) if m == "narc" else 1
    for i in range(100):
        if i >= n: break
        r, c = divmod(i, 20)
        x = 470 + c * 50; y = 300 + r * 70
        special = i < lit and n >= 100
        person(cr, x, y + 40, 0.22, face="neutral", col=col if special else (0.6, 0.62, 0.7), a=1 if special else 0.6)
    if m == "narc":
        f = prog(t, 0.5 * d)
        text(cr, "0.5% – 5%", CX, 760, 90, NARC, f)
        text(cr, "estimates in the U.S. · experts aren't sure", CX, 830, 30, GREY, f)
    else:
        f = prog(t, 0.5 * d)
        text(cr, "ABOUT 1.2%", CX, 760, 90, PSY, f)
        text(cr, "of adults, with Hare's checklist", CX, 830, 30, GREY, f)


def s_prison_bars(cr, t, d, A, C):
    tag(cr, CX, 170, "IN PRISONS", RED, WHITE, 44, prog(t, 0.05))
    for i in range(7):
        x = 630 + i * 110
        line(cr, x, 260, x, 860, GREY, 14, 0.8)
    line(cr, 590, 260, 1330, 260, GREY, 18, 0.8); line(cr, 590, 860, 1330, 860, GREY, 18, 0.8)
    psy(cr, CX, 830, 1.2, face="cold")
    f = prog(t, 0.3 * d)
    lo = 10 * eio(lin(t, 0.3 * d, 0.7 * d)); hi = 35 * eio(lin(t, 0.3 * d, 0.7 * d))
    with pop(cr, 1600, 520, popin(t, 0.3 * d)):
        panel(cr, 1600, 520, 400, 240, PANEL, RED)
        text(cr, f"{int(lo)}% – {int(hi)}%", 1600, 530, 60, RED)
        text(cr, "often", 1600, 595, 30, GREY)
    with pop(cr, 330, 520, popin(t, 0.5 * d)):
        panel(cr, 330, 520, 340, 200, PANEL, GREY)
        text(cr, "~1.2%", 330, 520, 58, WHITE); text(cr, "general adults", 330, 580, 26, GREY)


def s_harm_link(cr, t, d, A, C):
    board(cr, 700, 480, 900, 520, "ALSO ON THE CHECKLIST")
    items = ["Early behavior problems", "Juvenile delinquency", "Criminal versatility"]
    tt = seq(t, d, 3, 0.05, 0.4)
    for i, s in enumerate(items):
        f = prog(t, tt[i], 0.3)
        if f > 0:
            checkbox(cr, 330, 390 + i * 110 - 14, 48, prog(t, tt[i] + 0.2, 0.3), f)
            text(cr, s, 380, 390 + i * 110, 42, WHITE, f, "l")
    k = 0.55 * d
    f = prog(t, k)
    if f > 0:
        psy(cr, 1480, 880, 1.4, face="cold")
        with pop(cr, 1480, 300, popin(t, k)):
            tag(cr, 1480, 300, "NO ACCIDENT", RED, WHITE, 44)
        arrow(cr, 1160, 480, 1360, 480, RED, 6, f)


def s_trait_slider(cr, t, d, A, C):
    text(cr, "TRAITS COME IN DEGREES", CX, 220, 56, WHITE, prog(t, 0.05))
    x0, x1, y = 360, 1560, 520
    rrect(cr, x0, y - 14, x1 - x0, 28, 14)
    g = cairo.LinearGradient(x0, 0, x1, 0); g.add_color_stop_rgb(0, *GREEN); g.add_color_stop_rgb(0.5, *GOLD); g.add_color_stop_rgb(1, *RED)
    cr.set_source(g); cr.fill()
    u = 0.5 + 0.38 * math.sin(t * 1.3)
    kx = mix(x0, x1, u)
    circle(cr, kx, y, 40); fillc(cr, WHITE); circle(cr, kx, y, 40); strokec(cr, DARK, 4, 0.4)
    text(cr, "A LITTLE", x0, y + 90, 32, GREEN, 1, "l"); text(cr, "A LOT", x1, y + 90, 32, RED, 1, "r")
    for i in range(6):
        person(cr, 460 + i * 200, 880, 0.75, face="happy" if i < 4 else "neutral", a=prog(t, 0.3 * d + i * 0.1))
    with pop(cr, CX, 360, popin(t, 0.55 * d)):
        tag(cr, CX, 360, "MOST NEVER HURT ANYONE SERIOUSLY", TEAL, DARK, 34)


# ------------------------------------------------------------ R8 danger
def s_narc_everyday(cr, t, d, A, C):
    tag(cr, CX, 165, "\"THE NARCISSIST!\"", NARC, DARK, 40, prog(t, 0.05))
    # left: boss takes credit
    hx, hy = narc(cr, 520, 880, 1.2, face="happy", ra=-160, re=-170)
    person(cr, 300, 880, 0.9, face="sad")
    with pop(cr, 520, 330, popin(t, 0.25 * d)):
        rrect(cr, 400, 290, 240, 90, 12); fillc(cr, GOLD); text(cr, "MY IDEA!", 520, 348, 36, DARK)
    text(cr, "THE BOSS WHO TAKES CREDIT", 480, 470, 30, WHITE, prog(t, 0.3 * d))
    # right: partner blaming
    k = 0.55 * d
    f = prog(t, k)
    if f > 0:
        narc(cr, 1360, 880, 1.2, face="angry", a=f, ra=-90)
        person(cr, 1640, 880, 1.0, face="sad", a=f)
        with pop(cr, 1500, 330, popin(t, k)):
            mini_bubble(cr, 1500, 330, "THIS IS YOUR FAULT", RED, WHITE, 32)
        text(cr, "EVERY FIGHT IS YOUR FAULT", 1480, 470, 30, WHITE, prog(t, k + 0.2))


def s_slow_drip(cr, t, d, A, C):
    # dripping tap filling a glass labelled SELF-ESTEEM draining
    rrect(cr, 760, 230, 240, 60, 12); fillc(cr, GREY); rrect(cr, 960, 230, 40, 120, 10); fillc(cr, GREY)
    for i in range(3):
        yy = 360 + ((t * 220 + i * 140) % 300)
        circle(cr, 980, yy, 12); fillc(cr, NARC, 0.9)
    # heart slowly cracking under the drip
    br = clamp(lin(t, 0.2 * d, 0.9 * d)) * 0.8
    heart(cr, 980, 760, 110, RED, 1, broken=br)
    text(cr, "SLOW", 450, 420, 60, NARC, prog(t, 0.1 * d))
    text(cr, "EVERYDAY", 450, 520, 60, NARC, prog(t, 0.35 * d))
    text(cr, "PERSONAL", 450, 620, 60, NARC, prog(t, 0.6 * d))
    narc(cr, 1500, 880, 1.3, face="happy")


def s_no_reason(cr, t, d, A, C):
    glow(cr, 1300, 560, 400, PSY, 0.15)
    psy(cr, 1300, 880, 1.6, face="cold")
    items = [("NO INSULT REQUIRED", 0.2), ("NO GUILT AFTERWARD", 0.55)]
    for s, k in items:
        f = popin(t, k * d)
        if f > 0:
            y = 400 if k < 0.5 else 580
            with pop(cr, 560, y, f):
                panel(cr, 560, y, 760, 120, PANEL, PSY)
                cross(cr, 260, y, 28, prog(t, k * d + 0.3), RED)
                text(cr, s, 600, y + 16, fit(cr, s, 42, 560), WHITE)


def s_verdict(cr, t, d, A, C):
    split_bg(cr)
    tag(cr, CX, 170, "A FAIR WAY TO PUT IT", GOLD, DARK, 44, prog(t, 0.05))
    narc(cr, 480, 880, 1.3, face="happy")
    psy(cr, 1440, 880, 1.3, face="cold")
    f1 = popin(t, 0.25 * d)
    if f1 > 0:
        with pop(cr, 480, 400, f1):
            panel(cr, 480, 400, 680, 200, PANEL, NARC)
            text(cr, "MORE DANGEROUS TO", 480, 380, 32, GREY); text(cr, "YOUR SELF-ESTEEM", 480, 445, 46, NARC)
            heart(cr, 760, 320, 30, RED, 1, broken=0.6)
    f2 = popin(t, 0.6 * d)
    if f2 > 0:
        with pop(cr, 1440, 400, f2):
            panel(cr, 1440, 400, 680, 200, PANEL, PSY)
            text(cr, "MORE DANGEROUS TO", 1440, 380, 32, GREY); text(cr, "YOUR SAFETY", 1440, 445, 50, PSY)


# ------------------------------------------------------------ quiz
def s_quiz(cr, t, d, A, C):
    tag(cr, CX, 170, "QUICK TEST", GOLD, DARK, 50, prog(t, 0.05))
    panel(cr, CX, 480, 1200, 420, PANEL, WHITE, 1, 30)
    tt = seq(t, d, len(A["lines"]), 0.1, 0.55)
    for i, l in enumerate(A["lines"]):
        f = popin(t, tt[i])
        if f > 0:
            with pop(cr, 500, 360 + i * 120, f):
                circle(cr, 470, 348 + i * 120, 14); fillc(cr, GOLD)
                text(cr, l, 510, 365 + i * 120, fit(cr, l, 50, 1000), WHITE, 1, "l")
    k = 0.7 * d
    if t > k:
        narc(cr, 300, 900, 0.8, a=prog(t, k)); psy(cr, 1620, 900, 0.8, a=prog(t, k))
        with pop(cr, CX, 800, popin(t, k)):
            text(cr, "NARCISSIST OR PSYCHOPATH?", CX, 820, 50, GOLD)


def s_quiz_answer(cr, t, d, A, C):
    isn = A["ans"] == "NARCISSIST"
    col = NARC if isn else PSY
    glow(cr, CX, 560, 420, col, 0.25)
    if isn: narc(cr, CX, 900, 1.6, face="sad", crack=1)
    else: psy(cr, CX, 900, 1.6, face="cold")
    with pop(cr, CX, 220, popin(t, 0.05, 0.5)):
        cr.save(); cr.translate(CX, 220); cr.rotate(-0.06)
        font(cr, 90, True); w = tw(cr, A["ans"])
        rrect(cr, -w / 2 - 30, -70, w + 60, 120, 12); strokec(cr, col, 9)
        text(cr, A["ans"], 0, 30, 90, col); cr.restore()
    tag(cr, CX, 370, A["why"], PANEL, WHITE, 36, prog(t, 0.5))


# ------------------------------------------------------------ outro
def s_final_score(cr, t, d, A, C):
    split_bg(cr)
    tag(cr, CX, 170, "THE PATTERN", GOLD, DARK, 50, prog(t, 0.05))
    narc(cr, 220, 880, 1.1, face="happy")
    psy(cr, 1700, 880, 1.1, face="cold")
    L = ["NEEDS APPLAUSE", "GLASS CROWN", "HURT BY INSULTS"]; R = ["NEEDS STIMULATION", "STONE CROWN", "NO REMORSE"]
    tt = seq(t, d, 6, 0.08, 0.6)
    for i in range(3):
        f = popin(t, tt[i])
        if f > 0:
            with pop(cr, 560, 290 + i * 100, f): tag(cr, 560, 290 + i * 100, L[i], NARC, DARK, 32)
        g = popin(t, tt[i + 3])
        if g > 0:
            with pop(cr, 1360, 290 + i * 100, g): tag(cr, 1360, 290 + i * 100, R[i], PSY, DARK, 32)
    with pop(cr, CX, 700, popin(t, 0.75 * d)):
        tag(cr, CX, 700, "ONLY A PROFESSIONAL CAN DIAGNOSE", TEAL, DARK, 30)


def s_help_card(cr, t, d, A, C):
    glow(cr, CX, 520, 500, TEAL, 0.15)
    tag(cr, CX, 190, "IF SOMEONE MAKES YOU FEEL UNSAFE", TEAL, DARK, 42, prog(t, 0.05))
    items = [("TALK", "to someone you trust"), ("REACH OUT", "to a professional")]
    tt = seq(t, d, 2, 0.15, 0.55)
    for i, (h, s) in enumerate(items):
        f = popin(t, tt[i])
        if f <= 0: continue
        y = 420 + i * 200
        with pop(cr, CX, y, f):
            panel(cr, CX, y, 1200, 150, PANEL, TEAL)
            check(cr, 440, y, 34, prog(t, tt[i] + 0.3), GREEN, 10)
            text(cr, h, 510, y + 18, 50, TEAL, 1, "l")
            text(cr, s, 900, y + 16, fit(cr, s, 40, 640), WHITE, 1, "l")


SCENES = dict(SCENES)
SCENES.update({k[2:]: v for k, v in globals().items() if k.startswith("s_")})
