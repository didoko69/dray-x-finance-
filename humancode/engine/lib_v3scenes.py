import math, random
from gfx import *
from lib_v2scenes import s_big_text, s_subscribe, seq, s_endscreen

PSY = (0.45, 0.68, 1.0)   # psychopath colour
SOC = RED                  # sociopath colour
CX = 960


# ------------------------------------------------------------ characters
def psycho(cr, x, y, s=1.0, face="cold", a=1.0, label=False, **pose):
    hx, hy = person(cr, x, y, s, face=face, a=a, **pose)
    # slick hair
    cr.save(); cr.translate(hx, hy); cr.scale(s, s)
    cr.new_path(); cr.arc(0, 0, 35, math.pi * 1.05, math.pi * 1.95); cr.close_path(); fillc(cr, (0.15, 0.17, 0.25), a)
    # tie
    cr.move_to(-7, 36); cr.line_to(7, 36); cr.line_to(4, 46); cr.line_to(10, 92); cr.line_to(0, 102); cr.line_to(-10, 92); cr.line_to(-4, 46); cr.close_path(); fillc(cr, PSY, a)
    cr.restore()
    if label: text(cr, "PSYCHOPATH", x, y + 70 * s, 40 * min(1.2, s), PSY, a)
    return hx, hy


def socio(cr, x, y, s=1.0, face="angry", a=1.0, label=False, **pose):
    hx, hy = person(cr, x, y, s, face=face, a=a, **pose)
    cr.save(); cr.translate(hx, hy); cr.scale(s, s)
    for i in range(7):
        an = math.pi * (1.1 + 0.8 * i / 6)
        x1, y1 = math.cos(an) * 26, math.sin(an) * 26
        x2, y2 = math.cos(an + 0.12) * 46, math.sin(an + 0.12) * 46
        cr.move_to(math.cos(an - 0.18) * 26, math.sin(an - 0.18) * 26); cr.line_to(x2, y2); cr.line_to(math.cos(an + 0.2) * 26, math.sin(an + 0.2) * 26); cr.close_path()
        fillc(cr, SOC, a)
    cr.restore()
    if label: text(cr, "SOCIOPATH", x, y + 70 * s, 40 * min(1.2, s), SOC, a)
    return hx, hy


def vs_badge(cr, t, t0=0.2, y=420):
    with pop(cr, CX, y, popin(t, t0)):
        circle(cr, CX, y, 80); fillc(cr, GOLD); text(cr, "VS", CX, y + 26, 70, DARK)


def tag(cr, x, y, s, col, txt_col=DARK, size=38, a=1.0):
    font(cr, size, True); w = tw(cr, s)
    rrect(cr, x - w / 2 - 28 + 5, y - size * 0.9 + 7, w + 56, size * 1.6, size * 0.8); fillc(cr, (0, 0, 0), 0.35 * a)
    rrect(cr, x - w / 2 - 28, y - size * 0.9, w + 56, size * 1.6, size * 0.8); fillc(cr, col, a)
    text(cr, s, x, y + size * 0.35, size, txt_col, a)


def heart(cr, x, y, r, col, a=1.0, broken=0.0):
    cr.save(); cr.translate(x, y); cr.scale(r / 50, r / 50)
    for sx in (-1, 1):
        cr.save(); cr.translate(sx * broken * 12, broken * 6 * sx); cr.rotate(sx * broken * 0.15)
        cr.move_to(0, 45); cr.curve_to(sx * -70, -5, sx * -35, -60, 0, -25); cr.close_path(); fillc(cr, col, a)
        cr.restore()
    cr.restore()


def mask_shape(cr, x, y, s=1.0, col=WHITE, a=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.new_path(); cr.arc(0, 0, 40, 0, 2 * math.pi); fillc(cr, col, a)
    circle(cr, -13, -6, 6); fillc(cr, DARK, a); circle(cr, 13, -6, 6); fillc(cr, DARK, a)
    cr.set_line_width(4); cr.set_source_rgba(*DARK, a); cr.new_path(); cr.arc(0, 6, 16, 0.15 * math.pi, 0.85 * math.pi); cr.stroke()
    cr.restore()


def split_bg(cr, a=1.0):
    g = cairo.LinearGradient(0, 0, W, 0)
    g.add_color_stop_rgba(0, *PSY, 0.07 * a); g.add_color_stop_rgba(0.5, 0, 0, 0, 0); g.add_color_stop_rgba(1, *SOC, 0.07 * a)
    cr.set_source(g); cr.paint()
    line(cr, CX, 140, CX, 900, WHITE, 3, 0.18 * a)


# ------------------------------------------------------------ hook
def s_boss_ex(cr, t, d, A, C):
    k = 0.45 * d
    # boss side
    f = prog(t, 0.05, 0.5)
    rrect(cr, 200, 260, 620, 560, 30); fillc(cr, PANEL, f)
    text(cr, "YOUR BOSS?", 510, 340, 50, PSY, f)
    table(cr, 510, 700, 380); laptop(cr, 560, 686, 0.8)
    psycho(cr, 400, 820, 1.25, face="happy", ra=-60, la=20, a=f)
    # ex side
    g = prog(t, k, 0.5)
    if g > 0:
        rrect(cr, 1100, 260, 620, 560, 30); fillc(cr, PANEL, g)
        text(cr, "YOUR EX?", 1410, 340, 50, SOC, g)
        socio(cr, 1300, 820, 1.25, face="angry", ra=-120, re=-160, la=20, a=g)
        phone(cr, 1530, 560, 0.7, scroll=t, glow_a=0.5)
        for i in range(3):
            h = popin(t, k + 0.4 + i * 0.3)
            if h > 0:
                with pop(cr, 1500, 440 + i * 0, h):
                    pass
        for i, m in enumerate(["why u ignoring me", "ANSWER ME", "fine. whatever."]):
            h = popin(t, k + 0.5 + i * 0.35)
            if h > 0:
                with pop(cr, 1620, 420 + i * 80, h):
                    rrect(cr, 1500, 390 + i * 80, 240, 56, 18); fillc(cr, SOC, 0.9); text(cr, m, 1620, 427 + i * 80, 24, WHITE)


def s_shared(cr, t, d, A, C):
    psycho(cr, 560, 860, 1.6, face="cold")
    socio(cr, 1360, 860, 1.6, face="angry")
    for i, w in enumerate(["LIE", "MANIPULATE", "NO GUILT"]):
        t0 = 0.1 + i * d * 0.25
        f = popin(t, t0, 0.35)
        if f > 0:
            with pop(cr, CX, 300 + i * 150, f):
                cr.save(); cr.translate(CX, 300 + i * 150); cr.rotate(-0.06)
                font(cr, 64, True); w_ = tw(cr, w)
                rrect(cr, -w_ / 2 - 30, -55, w_ + 60, 100, 12); strokec(cr, GOLD, 7)
                text(cr, w, 0, 22, 64, GOLD); cr.restore()


def s_vs_intro(cr, t, d, A, C):
    split_bg(cr, prog(t, 0))
    bob = 6 * math.sin(t * 2)
    psycho(cr, 560, 860 + bob * 0, 1.8, face="cold", label=False)
    socio(cr, 1360, 860, 1.8, face="angry", label=False, la=30 + 10 * math.sin(t * 6), ra=-30 - 10 * math.sin(t * 6))
    text(cr, "PSYCHOPATH", 560, 230, 64, PSY, prog(t, 0.1)); text(cr, "SOCIOPATH", 1360, 230, 64, SOC, prog(t, 0.2))
    vs_badge(cr, t, 0.3, 470)
    if A.get("q"):
        f = prog(t, 0.55 * d)
        tag(cr, CX, 990 - 100, "WHO IS MORE COMMON?", GOLD, DARK, 44, f)


def s_explode_calm(cr, t, d, A, C):
    split_bg(cr)
    k = 0.45 * d
    # sociopath explodes
    sh = 8 * math.sin(t * 40) * (t < k)
    socio(cr, 1360 + sh, 860, 1.6, face="angry", la=150, ra=-150)
    if t < k + 2:
        for i in range(10):
            an = i * 0.63 + t; r = 140 + 60 * ((t * 2 + i * 0.1) % 1)
            lightning(cr, 1360 + math.cos(an) * r, 520 + math.sin(an) * r * 0.6, 0.6, SOC, 0.8)
    text(cr, "EXPLODES", 1360, 230, 60, SOC, prog(t, 0.1))
    # psychopath calm
    psycho(cr, 560, 860, 1.6, face="cold")
    text(cr, "STAYS CALM", 560, 230, 60, PSY, prog(t, 0.35 * d))
    if t > k:
        glow(cr, 560, 560, 340, PSY, 0.25 * prog(t, k, 0.8))
        with pop(cr, 560, 330, popin(t, k + 0.6)):
            tag(cr, 560, 340, "THE ONE TO WATCH", PSY, DARK, 40)


# ------------------------------------------------------------ basics
def s_umbrella(cr, t, d, A, C):
    f = prog(t, 0.1, 0.6)
    cr.save(); cr.translate(CX, 500)
    cr.new_path(); cr.arc(0, 0, 360 * f, math.pi, 2 * math.pi)
    for i in range(6):
        x0 = -420 * f + i * 140 * f
        cr.curve_to(x0 + 140 * f * 0.3, 40, x0 + 140 * f * 0.7, 40, x0 + 140 * f, 0) if False else None
    cr.close_path(); fillc(cr, GOLD, f)
    line(cr, 0, 0, 0, 200, WHITE, 10, f)
    cr.restore()
    tag(cr, CX, 440, "ANTISOCIAL PERSONALITY DISORDER", DARK, GOLD, 36, prog(t, 0.6))
    psycho(cr, 760, 900, 1.2, face="cold", a=prog(t, 0.45 * d))
    socio(cr, 1160, 900, 1.2, face="angry", a=prog(t, 0.55 * d))
    text(cr, "PSYCHOPATHY", 760, 980 - 60, 0.1, PSY, 0)
    with pop(cr, 1500, 220, popin(t, 0.25 * d)):
        rrect(cr, 1320, 170, 360, 100, 20); fillc(cr, PANEL); text(cr, "NOT A DIAGNOSIS", 1500, 232, 32, RED)


def s_rounds_preview(cr, t, d, A, C):
    names = ["BORN OR MADE", "EMOTIONS", "THE MASK", "PLANNING", "RELATIONSHIPS", "WHERE THEY END UP"]
    tt = seq(t, d, 6, 0.35, 0.85)
    for i, n in enumerate(names):
        x = 420 + (i % 3) * 540; y = 360 + (i // 3) * 260
        f = popin(t, tt[i])
        if f > 0:
            with pop(cr, x, y, f):
                rrect(cr, x - 240, y - 100, 480, 200, 26); fillc(cr, PANEL); rrect(cr, x - 240, y - 100, 480, 200, 26); strokec(cr, GOLD, 3, 0.6)
                text(cr, f"ROUND {i + 1}", x, y - 20, 34, GOLD); text(cr, n, x, y + 45, 36, WHITE)
    text(cr, "HEAD TO HEAD", CX, 180, 60, WHITE, prog(t, 0.05))


def s_checklist(cr, t, d, A, C):
    board(cr, 700, 520, 820, 760, "THE HARE CHECKLIST")
    items = ["Superficial charm", "Constant lying", "Lack of remorse", "Manipulation", "No empathy", "Impulsivity", "+ 14 more"]
    tt = seq(t, d, len(items), 0.05, 0.55)
    for i, it in enumerate(items):
        y = 300 + i * 82
        f = prog(t, tt[i], 0.3)
        if f > 0:
            if i < 6: checkbox(cr, 380, y - 14, 44, prog(t, tt[i] + 0.2, 0.3), f)
            text(cr, it, 430, y, 40, WHITE if i < 6 else GREY, f, "l")
    # 1 in 100
    k = 0.62 * d
    if t > k:
        n = int(lin(t, k, k + 1.5) * 100)
        for i in range(100):
            r, c = divmod(i, 10)
            x = 1280 + c * 46; y = 300 + r * 46
            special = (i == 47)
            if i < n:
                circle(cr, x, y, 16 if special else 13); fillc(cr, GOLD if special else WHITE, 1 if special else 0.25)
        if n >= 100:
            glow(cr, 1280 + 7 * 46, 300 + 4 * 46, 80, GOLD, 0.6)
        text(cr, "ABOUT 1 IN 100", 1487, 820, 46, GOLD, prog(t, k + 1.2))


def s_scoreboard_mini(cr, t, d, A, C):
    rrect(cr, 460, 280, 1000, 420, 30); fillc(cr, PANEL); rrect(cr, 460, 280, 1000, 420, 30); strokec(cr, GOLD, 4, 0.6)
    text(cr, "SCOREBOARD", CX, 360, 44, GOLD)
    text(cr, "PSYCHOPATH", 700, 470, 40, PSY); text(cr, "SOCIOPATH", 1220, 470, 40, SOC)
    blink = 0.5 + 0.5 * math.sin(t * 6)
    text(cr, "0", 700, 620, 120, WHITE, blink); text(cr, "0", 1220, 620, 120, WHITE, blink)
    text(cr, ":", CX, 610, 100, GREY)


def s_round_card(cr, t, d, A, C):
    split_bg(cr, 0.8)
    sx = mix(-400, 2400, lin(t, 0, 0.7))
    g = cairo.LinearGradient(sx - 400, 0, sx, 0); g.add_color_stop_rgba(0, *GOLD, 0); g.add_color_stop_rgba(1, *GOLD, 0.4)
    cr.set_source(g); cr.rectangle(sx - 400, 600, 400, 8); cr.fill()
    with pop(cr, CX, 360, popin(t, 0.05, 0.5)):
        text(cr, f"ROUND {A['n']}", CX, 400, 150, WHITE)
    with pop(cr, CX, 520, popin(t, 0.35, 0.5)):
        tag(cr, CX, 530, A["title"], GOLD, DARK, 54)
    psycho(cr, mix(-200, 300, prog(t, 0.2, 0.6)), 900, 1.1, face="cold")
    socio(cr, mix(2120, 1620, prog(t, 0.2, 0.6)), 900, 1.1, face="angry")


# ------------------------------------------------------------ round 1
def s_brain_amygdala(cr, t, d, A, C):
    psycho(cr, 360, 880, 1.5, face="cold")
    text(cr, "BORN", 360, 330, 70, PSY, prog(t, 0.1))
    brain(cr, 1120, 470, 2.6, (0.85, 0.55, 0.7))
    k = 0.4 * d
    f = prog(t, k, 0.6)
    ax, ay = 1150, 520
    pulse = 0.5 + 0.5 * math.sin(t * 5)
    glow(cr, ax, ay, 90, mixc(GOLD, (0.3, 0.3, 0.4), f), 0.9 - 0.6 * f)
    circle(cr, ax, ay, 30); fillc(cr, mixc(GOLD, (0.35, 0.35, 0.45), f))
    if t > k:
        line(cr, ax + 30, ay + 20, 1500, 760, WHITE, 3, 0.7)
        with pop(cr, 1560, 800, popin(t, k + 0.3)):
            tag(cr, 1560, 800, "AMYGDALA", PANEL, WHITE, 36)
            text(cr, "fear + empathy", 1560, 880, 32, GREY)
        text(cr, "LESS ACTIVE", 1120, 200, 56, GOLD, prog(t, k + 0.6))
    # DNA
    for i in range(14):
        y = 300 + i * 32; ph = t * 3 + i * 0.5
        x1 = 640 + math.sin(ph) * 50; x2 = 640 - math.sin(ph) * 50
        line(cr, x1, y, x2, y, WHITE, 3, 0.3)
        circle(cr, x1, y, 8); fillc(cr, PSY); circle(cr, x2, y, 8); fillc(cr, GOLD)


def s_broken_home(cr, t, d, A, C):
    tt = seq(t, d, 3, 0.1, 0.6)
    storm = prog(t, 0.0, 1.0)
    for i in range(2):
        cloud(cr, 700 + i * 380 + 20 * math.sin(t + i), 230, 1.5, (0.3, 0.32, 0.42), 0.95)
    if math.sin(t * 3) > 0.92: lightning(cr, 900, 360, 1.5, GOLD, 0.9)
    cr.save(); cr.translate(900, 780); cr.rotate(-0.04)
    house(cr, 0, 0, 1.8, WHITE, 1, lit=0.15); cr.restore()
    # crack
    line(cr, 860, 600, 890, 660, DARK, 6); line(cr, 890, 660, 870, 720, DARK, 6)
    socio(cr, 1250, 880, 0.9, face="sad", la=10, ra=-10)
    for i, w in enumerate(["VIOLENT HOME", "NEGLECT", "TRAUMA"]):
        f = popin(t, tt[i])
        if f > 0:
            with pop(cr, 1560, 330 + i * 140, f): tag(cr, 1560, 330 + i * 140, w, SOC, WHITE, 38)
    text(cr, "MADE", 380, 330, 70, SOC, prog(t, 0.1))


def s_genes_script(cr, t, d, A, C):
    # stage
    rrect(cr, 360, 640, 1200, 60, 10); fillc(cr, (0.55, 0.42, 0.32))
    for sx in (-1, 1):
        x = CX + sx * 620
        cr.move_to(x, 140); cr.curve_to(x - sx * 140, 300, x - sx * 60, 500, x - sx * 10, 640); cr.line_to(x, 640); cr.close_path(); fillc(cr, RED, 0.75)
    text(cr, "GENES SET THE STAGE", CX, 230, 50, PSY, prog(t, 0.1))
    k = 0.4 * d
    f = popin(t, k)
    if f > 0:
        with pop(cr, CX, 450, f):
            rrect(cr, 820, 360, 280, 190, 10); fillc(cr, (0.94, 0.92, 0.86))
            for i in range(5): rrect(cr, 850, 395 + i * 30, 220 - (i % 2) * 60, 10, 5); fillc(cr, GREY)
        text(cr, "LIFE WRITES THE SCRIPT", CX, 800, 50, GOLD, prog(t, k + 0.3))
    psycho(cr, 660, 640, 0.9, face="cold"); socio(cr, 1260, 640, 0.9, face="angry")


def s_split_label(cr, t, d, A, C):
    split_bg(cr)
    psycho(cr, 560, 880, 1.6, face="cold"); socio(cr, 1360, 880, 1.6, face="sad")
    with pop(cr, 560, 300, popin(t, 0.1)): tag(cr, 560, 300, A["l"], PSY, DARK, 70)
    with pop(cr, 1360, 300, popin(t, 0.45 * d)): tag(cr, 1360, 300, A["r"], SOC, WHITE, 70)
    # wires vs hammer marks
    for i in range(4):
        y = 420 + i * 30
        cr.move_to(380, y)
        for k in range(12): cr.line_to(380 + k * 30, y + 10 * math.sin(k * 1.3 + t * 4 + i))
        strokec(cr, PSY, 3, 0.5)


# ------------------------------------------------------------ round 2
def s_socio_rage(cr, t, d, A, C):
    acts = ["SLAM THE DOOR", "SEND THE ANGRY TEXT", "START THE FIGHT"]
    tt = seq(t, d, 3, 0.35, 0.85)
    shake = 6 * math.sin(t * 35)
    door(cr, 450, 880)
    slam = math.exp(-5 * max(0, t - tt[0])) if t > tt[0] else 0
    if slam > 0.05:
        for i in range(5): line(cr, 380 - i * 15, 660 + i * 40, 340 - i * 20, 650 + i * 40, WHITE, 4, slam)
    socio(cr, 860 + shake, 880, 1.6, face="angry", la=60, ra=-100, re=-140)
    # anger meter
    lvl = 0.3 + 0.7 * prog(t, 0.05, 0.3 * d)
    rrect(cr, 1150, 250, 80, 560, 40); strokec(cr, WHITE, 5, 0.6)
    rrect(cr, 1160, 260 + 540 * (1 - lvl), 60, 540 * lvl, 30); fillc(cr, mixc(GOLD, SOC, lvl))
    text(cr, "ANGER", 1190, 880, 34, SOC)
    for i, a_ in enumerate(acts):
        f = popin(t, tt[i])
        if f > 0:
            with pop(cr, 1560, 330 + i * 170, f): tag(cr, 1560, 330 + i * 170, a_, SOC, WHITE, 34)


def s_heart_monitor(cr, t, d, A, C):
    def ecg(x0, y0, w, col, amp, rate, a=1.0):
        cr.save(); cr.rectangle(x0, y0 - 150, w, 300); cr.clip()
        cr.move_to(x0, y0)
        for i in range(int(w / 4)):
            x = x0 + i * 4; ph = ((x - x0) / w * rate - t * 0.8) % 1
            y = y0
            if 0.45 < ph < 0.48: y = y0 - amp
            elif 0.48 < ph < 0.51: y = y0 + amp * 0.6
            cr.line_to(x, y)
        strokec(cr, col, 5, a); cr.restore()
    rrect(cr, 220, 230, 1480, 280, 24); fillc(cr, (0.03, 0.05, 0.08))
    rrect(cr, 220, 580, 1480, 280, 24); fillc(cr, (0.03, 0.05, 0.08))
    ecg(240, 370, 1440, SOC, 120, 9)
    ecg(240, 720, 1440, PSY, 25, 4)
    text(cr, "SOCIOPATH", 260, 290, 34, SOC, 1, "l"); text(cr, "PSYCHOPATH", 260, 640, 34, PSY, 1, "l")
    text(cr, f"{int(150 + 10 * math.sin(t * 3))} BPM", 1660, 290, 34, SOC, 1, "r")
    text(cr, "62 BPM", 1660, 640, 34, PSY, 1, "r")
    with pop(cr, CX, 160, popin(t, 0.5 * d)):
        tag(cr, CX, 160, "BARELY REACTS TO THREATS", PSY, DARK, 36)


def s_traffic(cr, t, d, A, C):
    # road
    cr.rectangle(0, 620, W, 260); fillc(cr, (0.18, 0.2, 0.26))
    for i in range(10):
        x = ((i * 220 - t * 300) % 2200) - 100; cr.rectangle(x, 740, 110, 12); fillc(cr, GOLD, 0.7)
    def car(x, y, col, face_col):
        rrect(cr, x - 120, y - 50, 240, 80, 20); fillc(cr, col); rrect(cr, x - 70, y - 100, 140, 60, 16); fillc(cr, col)
        circle(cr, x - 70, y + 34, 22); fillc(cr, DARK); circle(cr, x + 70, y + 34, 22); fillc(cr, DARK)
    k = 0.15 * d
    cx_ = mix(2200, 1100, eo(lin(t, k - 0.4, k + 0.6)))
    car(cx_, 700, (0.5, 0.5, 0.55), WHITE)
    car(760, 800, SOC, WHITE)
    socio(cr, 760, 760 - 30, 0.55, face="angry", la=150, ra=-150, head_only=False)
    if t > k + 0.6:
        for i, w in enumerate(["HONK!", "!!!"]):
            with pop(cr, 640 + i * 200, 520, popin(t, k + 0.6 + i * 0.3)): tag(cr, 640 + i * 200, 520, w, SOC, WHITE, 40)
    k2 = 0.55 * d
    if t > k2:
        f = prog(t, k2, 0.5)
        rrect(cr, 1200, 160, 560, 380, 26); fillc(cr, PANEL, f)
        psycho(cr, 1480, 500, 1.0, face="cold", a=f)
        text(cr, "doesn't look up", 1480, 220, 34, PSY, f)
        g = prog(t, k2 + 1.4, 0.5)
        if g > 0:
            thought(cr, 1480, 610 + 0, 460, 90, 1490, 520, g)
            text(cr, "...I'll remember.", 1480, 622, 34, WHITE, g)


def s_storm_lake(cr, t, d, A, C):
    split_bg(cr)
    # storm right
    for i in range(3): cloud(cr, 1180 + i * 220, 300 + 20 * math.sin(t * 2 + i), 1.2, (0.35, 0.36, 0.46))
    for i in range(30):
        rnd = random.Random(i); x = 1100 + rnd.random() * 700; y = 340 + ((t * 800 + rnd.random() * 500) % 520)
        line(cr, x, y, x - 8, y + 26, BLUE, 3, 0.7)
    if math.sin(t * 4) > 0.9: lightning(cr, 1400, 500, 2, GOLD)
    text(cr, "STORM", 1360, 180, 70, SOC, prog(t, 0.1))
    # lake left
    cr.save(); cr.translate(560, 640); cr.scale(1, 0.32); circle(cr, 0, 0, 380); cr.restore(); fillc(cr, (0.75, 0.88, 1.0), 0.85)
    for i in range(5):
        an = i * 1.2
        line(cr, 560 + math.cos(an) * 80, 640 + math.sin(an) * 30, 560 + math.cos(an) * 260, 640 + math.sin(an) * 90, WHITE, 3, 0.7)
    for i in range(6):
        rnd = random.Random(i + 40); x = 260 + rnd.random() * 600; y = ((t * 60 + rnd.random() * 600) % 600) + 200
        star(cr, x, y, 7, WHITE, 0.7)
    text(cr, "FROZEN LAKE", 560, 180, 70, PSY, prog(t, 0.45 * d))


# ------------------------------------------------------------ round 3
def s_mask_copy(cr, t, d, A, C):
    # people being observed
    for i in range(3):
        x = 1200 + i * 200
        person(cr, x, 860, 1.0, face="happy", ra=-150 if i == 1 else -20, la=20)
    psycho(cr, 500, 880, 1.5, face="cold", look=1)
    # notebook copying
    rrect(cr, 640, 560, 160, 200, 10); fillc(cr, (0.94, 0.92, 0.86))
    for i in range(5): rrect(cr, 660, 590 + i * 32, 120 * prog(t, 0.2 + i * 0.4, 0.6), 8, 4); fillc(cr, GREY)
    items = ["THE SMILE", "EYE CONTACT", "THE RIGHT WORDS"]
    tt = seq(t, d, 3, 0.35, 0.85)
    for i, it in enumerate(items):
        f = popin(t, tt[i])
        if f > 0:
            with pop(cr, 1400, 260 + i * 120, f): tag(cr, 1400, 260 + i * 120, it, PSY, DARK, 36)
    text(cr, "STUDY + COPY", 500, 260, 56, PSY, prog(t, 0.1))


def s_mask_drop(cr, t, d, A, C):
    k = 0.4 * d
    hx, hy = psycho(cr, CX, 900, 2.0, face="cold")
    f = eio(lin(t, k, k + 1.0))
    mx = hx + f * 160; my = hy + f * 330; rot = f * 1.2
    cr.save(); cr.translate(mx, my); cr.rotate(rot); mask_shape(cr, 0, 0, 1.8); cr.restore()
    if t > k + 0.5:
        glow(cr, hx, hy, 180, (0.2, 0.25, 0.4), 0.5)
        text(cr, "...", hx, hy - 120, 80, GREY, prog(t, k + 0.8))
    text(cr, "A PERFORMANCE", CX, 200, 70, PSY, prog(t, 0.1))


def s_no_mask(cr, t, d, A, C):
    k = 0.5 * d
    socio(cr, 760, 880, 1.8, face="angry" if t < k else "angry", la=40, ra=-40)
    # mask on floor cracked
    cr.save(); cr.translate(1050, 860); cr.rotate(0.5); mask_shape(cr, 0, 0, 1.2, WHITE, 0.6); cr.restore()
    line(cr, 1020, 830, 1070, 890, DARK, 5)
    for i, w in enumerate(["ANGRY? YOU SEE IT.", "DISLIKES YOU? YOU KNOW IT."]):
        f = popin(t, 0.2 + i * k)
        if f > 0:
            with pop(cr, 1360, 330 + i * 160, f): tag(cr, 1360, 330 + i * 160, w, SOC, WHITE, 36)
    text(cr, "NO MASK", 760, 220, 70, SOC, prog(t, 0.05))


def s_lie_eye(cr, t, d, A, C):
    psycho(cr, 640, 880, 1.7, face="cold", ra=-70, la=20, look=1)
    person(cr, 1300, 880, 1.6, face="happy", look=-1)
    with pop(cr, 900, 330, popin(t, 0.2)):
        bubble(cr, 900, 330, 560, 120, tail=(760, 470))
        text(cr, "\"I would never lie to you.\"", 900, 344, 34, WHITE)
    # lie detector line calm
    cr.move_to(300, 200)
    for i in range(100): cr.line_to(300 + i * 13, 200 + 6 * math.sin(i * 0.6 + t * 5))
    strokec(cr, GREEN, 4, 0.8)
    text(cr, "LIE DETECTOR: CALM", 300, 170, 30, GREEN, 1, "l")
    with pop(cr, 1300, 520, popin(t, 0.55 * d)):
        tag(cr, 1300, 520, "LOOKING YOU IN THE EYE", PSY, DARK, 34)


def s_office_years(cr, t, d, A, C):
    rows = 2
    for r in range(rows):
        for c in range(4):
            x = 380 + c * 390; y = 470 + r * 260
            table(cr, x, y, 260); laptop(cr, x, y - 14, 0.6)
            if (r, c) == (1, 1): psycho(cr, x - 60, y + 130, 0.95, face="happy", sit=True, la=-60, ra=-70)
            else: person(cr, x - 60, y + 130, 0.95, sit=True, la=-60, ra=-70, a=0.5)
    yr = int(1 + 9 * lin(t, 0.2 * d, 0.9 * d))
    tag(cr, CX, 250, f"YEAR {yr}", GOLD, DARK, 50)
    text(cr, "Nobody noticed.", CX, 350, 40, GREY, prog(t, 0.6 * d))


# ------------------------------------------------------------ round 4
def s_impulse(cr, t, d, A, C):
    # grabbing
    k = 0.3 * d
    f = eio(lin(t, 0.1, k))
    socio(cr, mix(500, 860, f), 880, 1.6, face="angry", ra=-90, la=20, **({} if f >= 1 else {}))
    rrect(cr, 980, 560, 160, 160, 20); fillc(cr, GOLD); text(cr, "$", 1060, 680, 110, DARK)
    if t > k:
        g = lin(t, k, d)
        for i in range(12):
            rnd = random.Random(i); an = rnd.random() * 6.28; r = 100 + 500 * eo(g) * rnd.random()
            cr.rectangle(1060 + math.cos(an) * r, 640 + math.sin(an) * r * 0.6, 30, 30); fillc(cr, WHITE, 0.6 * (1 - g))
        tag(cr, 1060, 330, "NOW.", SOC, WHITE, 70)
        text(cr, "the mess comes later", 1060, 440, 36, GREY, prog(t, 0.6 * d))


def s_chess(cr, t, d, A, C):
    bx, by, sz = 1060, 250, 70
    for r in range(8):
        for c in range(8):
            cr.rectangle(bx + c * sz, by + r * sz, sz, sz); fillc(cr, WHITE if (r + c) % 2 == 0 else (0.25, 0.28, 0.38), 0.9 if (r + c) % 2 == 0 else 1)
    # pieces moving slowly
    moves = [(6, 1), (4, 2), (3, 4), (1, 5), (0, 4)]
    k = lin(t, 0.1 * d, 0.8 * d) * (len(moves) - 1); i0 = int(k); fk = eio(k - i0)
    a_ = moves[min(i0, len(moves) - 1)]; b_ = moves[min(i0 + 1, len(moves) - 1)]
    r = mix(a_[0], b_[0], fk); c = mix(a_[1], b_[1], fk)
    x = bx + c * sz + sz / 2; y = by + r * sz + sz / 2
    circle(cr, x, y, 24); fillc(cr, PSY); rrect(cr, x - 26, y + 14, 52, 14, 6); fillc(cr, PSY)
    circle(cr, bx + 4 * sz + sz / 2, by + 0 * sz + sz / 2, 26); fillc(cr, GOLD)
    psycho(cr, 560, 880, 1.6, face="cold", ra=-60, la=20)
    months = int(1 + 11 * lin(t, 0.1 * d, 0.85 * d))
    text(cr, f"MONTH {months}", 560, 300, 60, PSY)
    if t > 0.8 * d:
        tag(cr, 1340, 900, "CHECKMATE", GOLD, DARK, 44)


def s_store(cr, t, d, A, C):
    split_bg(cr)
    for x in (560, 1360):
        rrect(cr, x - 300, 300, 600, 480, 20); fillc(cr, PANEL); rrect(cr, x - 260, 340, 520, 70, 12); fillc(cr, GOLD)
        text(cr, "STORE", x, 392, 44, DARK)
    # sociopath runs out with bag
    k = 0.2 * d
    if t > k:
        f = lin(t, k, k + 2.0)
        socio(cr, mix(1360, 1950, f), 880, 1.3, face="angry", **run_pose(t, 12))
        with pop(cr, 1360, 220, popin(t, k)): tag(cr, 1360, 220, "ROBS IT", SOC, WHITE, 40)
    # psychopath manager taking coins slowly
    k2 = 0.5 * d
    if t > k2:
        psycho(cr, 560, 760, 1.0, face="happy", ra=-80, la=20)
        rrect(cr, 680, 620, 140, 120, 10); strokec(cr, WHITE, 4)
        n = int(lin(t, k2, d) * 10)
        for i in range(n): coin(cr, 700 + (i % 4) * 32, 720 - (i // 4) * 26, 14)
        with pop(cr, 560, 220, popin(t, k2)): tag(cr, 560, 220, "BECOMES THE MANAGER", PSY, DARK, 36)
        text(cr, f"YEAR {1 + n}", 560, 860, 40, GOLD)


def s_caught_story(cr, t, d, A, C):
    split_bg(cr)
    socio(cr, 1360, 880, 1.5, face="angry", la=-90, ra=90)
    for i, w in enumerate(["YOUR FAULT", "HIS FAULT", "NOT ME"]):
        f = popin(t, 0.2 + i * 0.35)
        if f > 0:
            with pop(cr, 1360 + (i - 1) * 220, 330 + (i % 2) * 90, f): tag(cr, 1360 + (i - 1) * 220, 330 + (i % 2) * 90, w, SOC, WHITE, 30)
    k = 0.45 * d
    psycho(cr, 440, 880, 1.5, face="cold", ra=-60)
    if t > k:
        with pop(cr, 520, 330, popin(t, k)):
            bubble(cr, 520, 330, 560, 110, tail=(470, 470)); text(cr, "\"Let me explain...\"", 520, 344, 36, WHITE)
        g = prog(t, k + 1.2, 0.5)
        person(cr, 760, 880, 1.2, face="sad", a=g, lean=12)
        if g > 0.5: text(cr, "\"sorry...\"", 800, 560, 34, GREY, g)


# ------------------------------------------------------------ round 5
def s_small_circle(cr, t, d, A, C):
    cx, cy = 760, 600
    circle(cr, cx, cy, 300); fillc(cr, SOC, 0.08); circle(cr, cx, cy, 300); strokec(cr, SOC, 4, 0.6)
    socio(cr, cx, cy + 260, 1.3, face="happy", la=60, ra=-60)
    for i, x in enumerate([cx - 180, cx + 180]):
        person(cr, x, cy + 260, 1.1, face="happy", a=prog(t, 0.2 + i * 0.4))
    heart(cr, cx, cy - 200, 50, SOC, 0.9 + 0.1 * math.sin(t * 4))
    text(cr, "THEIR PEOPLE", cx, 230, 44, SOC, prog(t, 0.2))
    for i in range(3):
        x = 1350 + i * 160
        person(cr, x, 860, 0.9, a=0.5, face="sad")
    text(cr, "STRANGERS", 1510, 560, 40, GREY, prog(t, 0.45 * d))


def s_guilt_meter(cr, t, d, A, C):
    split_bg(cr)
    f = prog(t, 0.1, 1.0)
    bar(cr, 1060, 420, 600, 60, 0.35 * f, SOC, "GUILT", "SOME")
    bar(cr, 260, 420, 600, 60, 0.03, PSY, "GUILT", "ALMOST NONE")
    socio(cr, 1360, 880, 1.4, face="sad"); psycho(cr, 560, 880, 1.4, face="cold")
    with pop(cr, 1360, 620, popin(t, 0.45 * d)): text(cr, "only for close people", 1360, 620, 32, GREY)


def s_tools(cr, t, d, A, C):
    psycho(cr, 400, 880, 1.6, face="cold", ra=-90)
    labels = [("USEFUL", GREEN), ("USEFUL", GREEN), ("NOT USEFUL", RED)]
    tt = seq(t, d, 3, 0.15, 0.55)
    for i, (lab, col) in enumerate(labels):
        x = 900 + i * 330
        person(cr, x, 880, 1.2, face="happy" if col == GREEN else "sad", a=prog(t, tt[i]))
        f = popin(t, tt[i] + 0.3)
        if f > 0:
            with pop(cr, x, 520, f): tag(cr, x, 520, lab, col, DARK, 30)
    k = 0.7 * d
    if t > k:
        with pop(cr, 400, 330, popin(t, k)):
            heart(cr, 400, 330, 50, PSY); text(cr, "= STRATEGY", 520, 345, 40, PSY, 1, "l")


def s_useful_drop(cr, t, d, A, C):
    k = 0.55 * d
    psycho(cr, 640, 880, 1.5, face="happy" if t < k else "cold", look=1)
    person(cr, 1200, 880, 1.5, face="happy" if t < k else "sad", look=-1)
    if t < k:
        for i in range(5):
            heart(cr, 900 + 60 * math.sin(t * 2 + i), 600 - ((t * 120 + i * 80) % 400), 24, PSY, 0.7)
        with pop(cr, 1200, 330, popin(t, 0.2)): tag(cr, 1200, 330, "USEFUL", GREEN, DARK, 40)
    else:
        f = eio(lin(t, k, k + 0.8))
        cr.save(); cr.translate(1200, 330 + f * 200); cr.rotate(f * 0.8); tag(cr, 0, 0, "USEFUL", GREEN, DARK, 40, 1 - f); cr.restore()
        with pop(cr, CX, 250, popin(t, k + 0.4)): text(cr, "...and then, gone.", CX, 260, 56, GREY)


# ------------------------------------------------------------ round 6
def s_burning_bridge(cr, t, d, A, C):
    # bridge
    cr.rectangle(300, 640, 1320, 40); fillc(cr, (0.55, 0.42, 0.32))
    for i in range(12): line(cr, 330 + i * 115, 640, 330 + i * 115, 560, (0.55, 0.42, 0.32), 8)
    line(cr, 300, 560, 1620, 560, (0.55, 0.42, 0.32), 6)
    burn = lin(t, 0.2 * d, d)
    for i in range(int(burn * 14)):
        x = 1600 - i * 95
        for j in range(3):
            fl = 40 + 30 * math.sin(t * 9 + i + j)
            cr.move_to(x - 25 + j * 20, 640); cr.curve_to(x - 30 + j * 20, 600, x - 10 + j * 20, 600 - fl, x + j * 20, 640 - fl - 10); cr.line_to(x + 15 + j * 20, 640); cr.close_path()
            fillc(cr, mixc(GOLD, SOC, j / 2), 0.85)
    socio(cr, 420, 640, 1.2, face="angry")
    for i, w in enumerate(["JOB", "HOME", "RELATIONSHIP"]):
        with pop(cr, 900 + i * 280, 300, popin(t, 0.15 + i * 0.25 * d)):
            tag(cr, 900 + i * 280, 300, w, SOC, WHITE, 34)
            cross(cr, 900 + i * 280, 300, 30, prog(t, 0.15 + i * 0.25 * d + 0.5, 0.4), WHITE, 6)


def s_caught_hidden(cr, t, d, A, C):
    split_bg(cr)
    # bars on right
    socio(cr, 1360, 880, 1.4, face="sad")
    f = prog(t, 0.2, 0.6)
    for i in range(7):
        x = 1120 + i * 80; line(cr, x, 260, x, 260 + 640 * f, GREY, 12)
    line(cr, 1100, 260, 1620, 260, GREY, 14, f)
    tag(cr, 1360, 200, "CAUGHT", SOC, WHITE, 44, f)
    # psychopath fades in shadow
    k = 0.5 * d
    g = prog(t, k, 1.0)
    psycho(cr, 560, 880, 1.4, face="cold", a=1 - 0.75 * g)
    yrs = int(1 + 29 * lin(t, k, d))
    tag(cr, 560, 200, f"HIDDEN: {yrs} YEARS", PSY, DARK, 40, prog(t, k))


def s_corp_ladder(cr, t, d, A, C):
    for i in range(8):
        y = 900 - i * 90
        line(cr, 560, y, 760, y, WHITE, 6, 0.6)
    line(cr, 560, 960, 560, 220, WHITE, 8, 0.7); line(cr, 760, 960, 760, 220, WHITE, 8, 0.7)
    lvl = eio(lin(t, 0.05, 0.45 * d))
    psycho(cr, 660, 900 - lvl * 560, 1.0, face="happy", la=150, ra=-150)
    tag(cr, 660, 170, "CEO", GOLD, DARK, 40, lvl)
    k = 0.4 * d
    n = int(lin(t, k, k + 1.5) * 100)
    for i in range(100):
        r, c = divmod(i, 10)
        x = 1120 + c * 52; y = 300 + r * 52
        hi = i in (12, 47, 63, 88)
        if i < n:
            circle(cr, x, y, 18 if hi else 15); fillc(cr, PSY if hi else WHITE, 1 if hi else 0.22)
    text(cr, "≈ 4 IN 100 MANAGERS", 1354, 840, 44, PSY, prog(t, k + 1.5))
    text(cr, "(general population ≈ 1 in 100)", 1354, 895, 30, GREY, prog(t, k + 2.0))


def s_job_list(cr, t, d, A, C):
    jobs = ["CEO", "LAWYER", "SALESPERSON", "SURGEON"]
    tt = seq(t, d, 4, 0.2, 0.6)
    for i, j in enumerate(jobs):
        x = 360 + i * 400
        f = popin(t, tt[i])
        if f > 0:
            with pop(cr, x, 520, f):
                rrect(cr, x - 170, 340, 340, 380, 26); fillc(cr, PANEL); rrect(cr, x - 170, 340, 340, 380, 26); strokec(cr, PSY, 4)
                psycho(cr, x, 620, 0.8, face="cold")
                text(cr, j, x, 690, 36, WHITE)
    tag(cr, CX, 870, "COLD UNDER PRESSURE PAYS", GOLD, DARK, 40, prog(t, 0.7 * d))
    text(cr, "Jobs that attract psychopathic traits", CX, 230, 44, PSY, prog(t, 0.05))


# ------------------------------------------------------------ story
def s_scientist(cr, t, d, A, C):
    tag(cr, 480, 220, "2005", GOLD, DARK, 60, prog(t, 0.05))
    person(cr, 520, 880, 1.6, face="neutral", ra=-80, look=1)
    # lab coat
    cr.move_to(470, 660); cr.line_to(570, 660); cr.line_to(600, 820); cr.line_to(440, 820); cr.close_path(); fillc(cr, WHITE, 0.25)
    text(cr, "JAMES FALLON", 520, 960 - 60, 0.1, WHITE, 0)
    tag(cr, 520, 330, "NEUROSCIENTIST", PANEL, WHITE, 34, prog(t, 0.3))
    # light box with scans
    rrect(cr, 900, 300, 820, 480, 20); fillc(cr, (0.85, 0.9, 1.0), 0.15); rrect(cr, 900, 300, 820, 480, 20); strokec(cr, WHITE, 4, 0.5)
    for i in range(3):
        f = popin(t, 0.3 + i * 0.5)
        x = 1040 + i * 270
        if f > 0:
            with pop(cr, x, 540, f):
                circle(cr, x, 540, 110); fillc(cr, (0.1, 0.12, 0.18)); brain(cr, x, 560, 0.85, (0.6, 0.6, 0.7))
                glow(cr, x, 570, 40, GOLD, 0.15)
    text(cr, "brain scans of killers", 1310, 860, 34, GREY, prog(t, 0.5 * d))


def s_scan_reveal(cr, t, d, A, C):
    text(cr, "FAMILY SCANS (COMPARISON)", CX, 200, 44, WHITE, prog(t, 0.05))
    tt = seq(t, d, 5, 0.05, 0.35)
    for i in range(5):
        x = 360 + i * 300
        f = popin(t, tt[i])
        if f <= 0: continue
        with pop(cr, x, 520, f):
            circle(cr, x, 520, 120); fillc(cr, (0.1, 0.12, 0.18)); brain(cr, x, 540, 0.9, (0.6, 0.6, 0.7))
            if i == 3:
                k = 0.55 * d
                g = prog(t, k, 0.5)
                circle(cr, x, 520, 125); strokec(cr, RED, 8, g)
                circle(cr, x + 10, 560, 26); fillc(cr, (0.3, 0.3, 0.4), g)
    if t > 0.6 * d:
        with pop(cr, 1260, 760, popin(t, 0.62 * d)): tag(cr, 1260, 780, "PSYCHOPATH PATTERN", RED, WHITE, 36)


def s_own_brain(cr, t, d, A, C):
    with pop(cr, CX, 400, popin(t, 0.05)):
        circle(cr, CX, 420, 200); fillc(cr, (0.1, 0.12, 0.18)); brain(cr, CX, 450, 1.5, (0.6, 0.6, 0.7))
        circle(cr, CX, 420, 205); strokec(cr, RED, 8)
    k = 0.35 * d
    f = popin(t, k)
    if f > 0:
        with pop(cr, CX, 720, f):
            rrect(cr, CX - 300, 670, 600, 100, 16); fillc(cr, WHITE)
            text(cr, "NAME: J. FALLON", CX, 735, 44, DARK)
    if t > k + 0.6:
        person(cr, 1550, 900, 1.3, face="shock", la=150, ra=-150)
        with pop(cr, 400, 820, popin(t, k + 0.8)): text(cr, "HIS OWN BRAIN", 400, 840, 64, RED)


def s_loving_childhood(cr, t, d, A, C):
    house(cr, 520, 800, 1.5, WHITE, 1, lit=1)
    glow(cr, 520, 640, 300, GOLD, 0.2)
    person(cr, 760, 880, 1.2, face="happy", la=60)
    person(cr, 880, 880, 0.75, face="happy", ra=-60)
    heart(cr, 820, 560, 40, GOLD, 0.9 + 0.1 * math.sin(t * 4))
    k = 0.45 * d
    with pop(cr, 1420, 380, popin(t, k)):
        tag(cr, 1420, 360, "BRAIN", PANEL, WHITE, 40); text(cr, "≠", 1420, 480, 80, GOLD); tag(cr, 1420, 560, "DESTINY", GOLD, DARK, 40)
    text(cr, "LOVING CHILDHOOD", 520, 250, 50, GOLD, prog(t, 0.15))


def s_book(cr, t, d, A, C):
    f = popin(t, 0.1, 0.6)
    with pop(cr, CX, 520, f):
        cr.save(); cr.translate(CX, 520); cr.rotate(-0.05 + 0.02 * math.sin(t))
        rrect(cr, -220, -300, 440, 600, 12); fillc(cr, (0.12, 0.14, 0.22)); rrect(cr, -220, -300, 440, 600, 12); strokec(cr, GOLD, 4)
        text(cr, "THE", 0, -170, 44, WHITE); text(cr, "PSYCHOPATH", 0, -100, 52, RED); text(cr, "INSIDE", 0, -30, 52, WHITE)
        brain(cr, 0, 150, 0.9, (0.6, 0.6, 0.7))
        cr.restore()


# ------------------------------------------------------------ protect
def s_actions_words(cr, t, d, A, C):
    tag(cr, CX, 180, "RULE 1", GOLD, DARK, 40, prog(t, 0.05))
    # scale
    tilt = 0.25 * eio(lin(t, 0.3 * d, 0.6 * d))
    line(cr, CX, 300, CX, 800, WHITE, 8)
    cr.save(); cr.translate(CX, 340); cr.rotate(-tilt)
    line(cr, -380, 0, 380, 0, WHITE, 8)
    for sx, lab, col in [(-1, "WORDS", GREY), (1, "ACTIONS", GOLD)]:
        line(cr, sx * 360, 0, sx * 300, 140, WHITE, 3); line(cr, sx * 360, 0, sx * 420, 140, WHITE, 3)
        cr.new_path(); cr.arc(sx * 360, 140, 90, 0, math.pi); fillc(cr, col, 0.9)
        text(cr, lab, sx * 360, 260, 40, col)
    cr.restore()
    k = 0.65 * d
    with pop(cr, 480, 880, popin(t, k)): tag(cr, 480, 880, "CHARM IS FREE", PANEL, WHITE, 36)
    with pop(cr, 1440, 880, popin(t, k + 0.6)): tag(cr, 1440, 880, "CONSISTENCY IS EXPENSIVE", GOLD, DARK, 36)


def s_waiter(cr, t, d, A, C):
    tag(cr, CX, 180, "RULE 2", GOLD, DARK, 40, prog(t, 0.05))
    table(cr, 760, 720, 420)
    psycho(cr, 600, 880, 1.3, face="cold", sit=True, la=-60, ra=-80)
    k = 0.3 * d
    person(cr, mix(1500, 1000, eo(lin(t, 0.1, k))), 880, 1.3, face="happy", ra=-100, la=20)
    rrect(cr, 900, 640, 140, 20, 8); fillc(cr, WHITE, 0.8)
    if t > k:
        with pop(cr, 600, 420, popin(t, k)):
            bubble(cr, 600, 420, 440, 110, tail=(600, 560)); text(cr, "\"Hurry up.\"", 600, 434, 40, WHITE)
    for i, w in enumerate(["WAITER", "CLEANER", "STRANGER"]):
        with pop(cr, 1500, 330 + i * 120, popin(t, 0.55 * d + i * 0.4)): tag(cr, 1500, 330 + i * 120, w, PANEL, WHITE, 34)


def s_pattern(cr, t, d, A, C):
    tag(cr, CX, 180, "RULE 3", GOLD, DARK, 40, prog(t, 0.05))
    seq_ = ["HURT", "SORRY", "HURT", "SORRY", "HURT"]
    tt = seq(t, d, len(seq_), 0.1, 0.65)
    for i, w in enumerate(seq_):
        x = 300 + i * 330
        f = popin(t, tt[i])
        if f > 0:
            with pop(cr, x, 520, f): tag(cr, x, 520, w, SOC if w == "HURT" else PANEL, WHITE, 40)
        if i < 4 and t > tt[i] + 0.3: arrow(cr, x + 100, 520, x + 220, 520, WHITE, 5, 0.6)
    if t > 0.75 * d:
        with pop(cr, CX, 780, popin(t, 0.75 * d)): text(cr, "THAT'S NOT SORRY.", CX, 800, 80, GOLD)


def s_love_bomb(cr, t, d, A, C):
    tag(cr, CX, 180, "RULE 4", GOLD, DARK, 40, prog(t, 0.05))
    psycho(cr, 560, 880, 1.5, face="happy", ra=-80)
    person(cr, 1360, 880, 1.5, face="happy", look=-1)
    n = int(lin(t, 0.1, 0.7 * d) * 24)
    for i in range(n):
        rnd = random.Random(i)
        x = mix(700, 1300, rnd.random()); y = 300 + rnd.random() * 400
        heart(cr, x, y, 18 + rnd.random() * 18, mixc(PSY, RED, rnd.random()), 0.85)
    if t > 0.65 * d:
        # hook
        f = prog(t, 0.65 * d, 0.6)
        line(cr, 1360, 120, 1360, 120 + 380 * f, GREY, 4)
        cr.new_path(); cr.arc(1340, 120 + 380 * f, 22, 0, math.pi); strokec(cr, GREY, 6)
        tag(cr, CX, 960 - 60, "TOO MUCH, TOO SOON", RED, WHITE, 40, f)


def s_distance(cr, t, d, A, C):
    f = eio(lin(t, 0.2 * d, 0.85 * d))
    psycho(cr, mix(860, 300, f), 880, 1.3, face="cold", a=1 - 0.4 * f)
    socio(cr, mix(1060, 1620, f), 880, 1.3, face="angry", a=1 - 0.4 * f)
    person(cr, CX, 880, 1.5, face="happy" if f > 0.6 else "neutral")
    glow(cr, CX, 650, 260, GOLD, 0.25 * f)
    if f > 0.3:
        arrow(cr, CX - 120, 400, CX - 400, 400, GOLD, 6, f); arrow(cr, CX + 120, 400, CX + 400, 400, GOLD, 6, f)
    tag(cr, CX, 260, "DISTANCE", GOLD, DARK, 60, prog(t, 0.6 * d))
    text(cr, "not fight. not fix.", CX, 960 - 70, 0.1, GREY, 0)


# ------------------------------------------------------------ outro
def s_scoreboard(cr, t, d, A, C):
    split_bg(cr)
    tag(cr, CX, 170, "FINAL SCORE", GOLD, DARK, 50, prog(t, 0.05))
    socio(cr, 1360, 880, 1.2, face="angry")
    psycho(cr, 560, 880, 1.2, face="cold")
    tt = seq(t, d, 6, 0.1, 0.8)
    L = ["LOUDER", "MESSIER", "EASIER TO CATCH"]; R = ["CALMER", "SMARTER", "HARDER TO SEE"]
    for i in range(3):
        f = popin(t, tt[i])
        if f > 0:
            with pop(cr, 1360, 290 + i * 100, f): tag(cr, 1360, 290 + i * 100, L[i], SOC, WHITE, 32)
        g = popin(t, tt[i + 3])
        if g > 0:
            with pop(cr, 560, 290 + i * 100, g): tag(cr, 560, 290 + i * 100, R[i], PSY, DARK, 32)


def s_disclaimer(cr, t, d, A, C):
    with pop(cr, CX, 420, popin(t, 0.1)):
        rrect(cr, 460, 250, 1000, 340, 30); fillc(cr, PANEL); rrect(cr, 460, 250, 1000, 340, 30); strokec(cr, WHITE, 3, 0.4)
        circle(cr, 620, 420, 70); fillc(cr, TEAL); text(cr, "+", 620, 450, 90, DARK)
        text(cr, "ONLY A PROFESSIONAL", 1050, 400, 44, WHITE); text(cr, "CAN DIAGNOSE", 1050, 470, 44, TEAL)
    text(cr, "Knowing the difference helps you see clearly.", CX, 720, 40, GREY, prog(t, 0.5 * d))


SCENES = {k[2:]: v for k, v in globals().items() if k.startswith("s_")}


def s_book(cr, t, d, A, C):
    title = A.get("title", ["THE", "PSYCHOPATH", "INSIDE"])
    f = popin(t, 0.1, 0.6)
    with pop(cr, CX, 520, f):
        cr.save(); cr.translate(CX, 520); cr.rotate(-0.05 + 0.02 * math.sin(t))
        rrect(cr, -220, -300, 440, 600, 12); fillc(cr, (0.12, 0.14, 0.22)); rrect(cr, -220, -300, 440, 600, 12); strokec(cr, GOLD, 4)
        for i, w in enumerate(title):
            text(cr, w, 0, -170 + i * 70, 52 if len(w) > 3 else 44, RED if i == 1 or w == "SNAKES" else WHITE)
        if "SUITS" in title:
            cr.new_path(); cr.move_to(-120, 160)
            for k in range(40): cr.line_to(-120 + k * 6, 160 + 25 * math.sin(k * 0.5 + t * 3))
            strokec(cr, GREEN, 14)
        else:
            brain(cr, 0, 150, 0.9, (0.6, 0.6, 0.7))
        cr.restore()


def s_quiz(cr, t, d, A, C):
    tag(cr, CX, 170, "QUICK TEST", GOLD, DARK, 50, prog(t, 0.05))
    rrect(cr, 360, 260, 1200, 480, 30); fillc(cr, PANEL); rrect(cr, 360, 260, 1200, 480, 30); strokec(cr, WHITE, 3, 0.3)
    tt = seq(t, d, len(A["lines"]), 0.1, 0.55)
    for i, l in enumerate(A["lines"]):
        f = popin(t, tt[i])
        if f > 0:
            with pop(cr, 500, 360 + i * 120, f):
                circle(cr, 470, 348 + i * 120, 14); fillc(cr, GOLD)
                text(cr, l, 510, 365 + i * 120, 50, WHITE, 1, "l")
    k = 0.7 * d
    if t > k:
        psycho(cr, 640, 900, 0.8, face="cold", a=prog(t, k)); socio(cr, 1280, 900, 0.8, face="angry", a=prog(t, k))
        with pop(cr, CX, 830, popin(t, k)):
            text(cr, "?", CX, 870, 120, GOLD)


def s_quiz_answer(cr, t, d, A, C):
    psy = A["ans"] == "PSYCHOPATH"
    col = PSY if psy else SOC
    glow(cr, CX, 560, 420, col, 0.25)
    (psycho if psy else socio)(cr, CX, 900, 1.7, face="cold" if psy else "angry")
    with pop(cr, CX, 220, popin(t, 0.05, 0.5)):
        cr.save(); cr.translate(CX, 220); cr.rotate(-0.06)
        font(cr, 90, True); w = tw(cr, A["ans"])
        rrect(cr, -w / 2 - 30, -70, w + 60, 120, 12); strokec(cr, col, 9)
        text(cr, A["ans"], 0, 30, 90, col); cr.restore()
    tag(cr, CX, 360, A["why"], PANEL, WHITE, 34, prog(t, 0.5))


SCENES = {k[2:]: v for k, v in globals().items() if k.startswith("s_")}
