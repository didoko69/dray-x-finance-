import math, random
from lib_v2scenes import *
from lib_v3scenes import tag, heart, vs_badge, split_bg, PSY, SOC, s_subscribe
from lib_v3scenes import SCENES as _V3

CX = 960
BLUE2 = (0.45, 0.68, 1.0)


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


def iq_card(cr, x, y, label, col, face, t, t0, sub=None):
    f = popin(t, t0)
    if f <= 0: return
    with pop(cr, x, y, f):
        rrect(cr, x - 300, y - 330, 600, 660, 34); fillc(cr, PANEL); rrect(cr, x - 300, y - 330, 600, 660, 34); strokec(cr, col, 4, 0.7)
        tag(cr, x, y - 240, label, col, DARK, 56)
        person(cr, x, y + 250, 1.35, face=face)
        if sub: text(cr, sub, x, y + 300, 30, GREY)


def s_compare_cards(cr, t, d, A, C):
    iq_card(cr, 560, 520, A["l"], GREY, "neutral", t, 0.1)
    iq_card(cr, 1360, 520, A["r"], GOLD, "happy", t, 0.5)
    k = 0.6 * d
    if t > k:
        with pop(cr, CX, 520, popin(t, k)):
            circle(cr, CX, 520, 90); fillc(cr, GOLD); text(cr, "?", CX, 556, 110, DARK)
        text(cr, "10 YEARS LATER...", CX, 160, 54, WHITE, prog(t, k + 0.3))


def s_reunion(cr, t, d, A, C):
    ground(cr, 880)
    # top student stuck at desk
    f = prog(t, 0.05)
    rrect(cr, 200, 220, 680, 600, 30); fillc(cr, PANEL, f)
    tag(cr, 540, 290, "TOP STUDENT", BLUE2, DARK, 38, f)
    table(cr, 560, 690, 360); laptop(cr, 600, 676, 0.8)
    person(cr, 460, 820, 1.1, sit=True, la=-60, ra=-70, face="tired", a=f)
    for i in range(3):
        rrect(cr, 700 + i * 30, 500 - i * 22, 120, 26, 6); fillc(cr, WHITE, 0.5)
    k = 0.45 * d
    g = prog(t, k)
    if g > 0:
        rrect(cr, 1040, 220, 680, 600, 30); fillc(cr, PANEL, g)
        tag(cr, 1380, 290, "BARELY PASSED", GOLD, DARK, 38, g)
        rrect(cr, 1170, 420, 420, 240, 16); fillc(cr, (0.2, 0.25, 0.38), g)
        tag(cr, 1380, 470, "OPEN", GREEN, DARK, 34, g)
        person(cr, 1300, 820, 1.2, face="happy", ra=-150, a=g)
        for i in range(4):
            coin(cr, 1480 + 30 * math.sin(t * 2 + i), 760 - ((t * 80 + i * 60) % 260), 16)


def s_bell_curve(cr, t, d, A, C):
    ox, oy, w, h = 260, 820, 1400, 520
    f = eio(lin(t, 0.05, 0.4 * d)) if A["phase"] == 1 else 1
    def y_of(u):  # u 0..1 maps IQ 40..200
        iq = 40 + 160 * u
        return oy - h * math.exp(-((iq - 100) / 15) ** 2 / 2)
    n = 220
    # highlight band
    def band(lo, hi, col, a):
        u0 = (lo - 40) / 160; u1 = (hi - 40) / 160
        cr.move_to(ox + w * u0, oy)
        for i in range(int(u0 * n), int(u1 * n) + 1):
            u = i / n; cr.line_to(ox + w * u, y_of(u))
        cr.line_to(ox + w * u1, oy); cr.close_path(); fillc(cr, col, a)
    if A["phase"] == 1:
        g = prog(t, 0.45 * d, 0.6)
        if g > 0: band(85, 115, GOLD, 0.45 * g)
        if g > 0.5:
            tag(cr, ox + w * (60 / 160) + 420, 380, "2 OUT OF 3 PEOPLE", GOLD, DARK, 40)
            text(cr, "score 85 – 115", ox + w * (60 / 160) + 420, 460, 36, WHITE)
    else:
        band(130, 200, BLUE2, 0.55 * prog(t, 0.1, 0.6))
        tag(cr, ox + w * (100 / 160), 220, "ABOUT 2% ABOVE 130", BLUE2, DARK, 38, prog(t, 0.3))
        k = 0.55 * d
        if t > k:
            x = ox + w * (160 / 160) - 30
            with pop(cr, x, 640, popin(t, k)):
                circle(cr, x, 640, 70); fillc(cr, RED); text(cr, "200?", x, 655, 40, WHITE)
            text(cr, "too rare to measure reliably", x - 260, 560, 32, GREY, prog(t, k + 0.4))
    cr.move_to(ox, oy)
    for i in range(int(n * f) + 1):
        u = i / n; cr.line_to(ox + w * u, y_of(u))
    strokec(cr, WHITE, 6)
    line(cr, ox, oy, ox + w, oy, WHITE, 3, 0.5)
    for iq in (70, 85, 100, 115, 130, 145, 160, 200):
        x = ox + w * (iq - 40) / 160
        line(cr, x, oy, x, oy + 12, WHITE, 3, 0.5)
        text(cr, str(iq), x, oy + 50, 28, WHITE if iq != 100 else GOLD, 0.8)
    text(cr, "IQ SCORE", ox + w / 2, oy + 100, 30, GREY)


def s_facts_in(cr, t, d, A, C):
    hx, hy = person(cr, 1300, 900, 1.6, face="happy")
    items = A["items"]; tt = seq(t, d, len(items), 0.05, 0.7)
    for i, it in enumerate(items):
        f = eio(lin(t, tt[i], tt[i] + 1.1))
        if f <= 0 or f >= 1: continue
        x0, y0 = 260 + (i % 2) * 180, 250 + i * 120
        x = mix(x0, hx, f); y = mix(y0, hy, f) - math.sin(f * math.pi) * 120
        with pop(cr, x, y, 1 - 0.7 * f):
            tag(cr, x, y, it, PANEL, WHITE, 44)
    glow(cr, hx, hy, 140, GOLD, 0.25 + 0.15 * math.sin(t * 5))
    text(cr, "STORED", 1300, 200, 54, GOLD, prog(t, 0.7 * d))


def s_phone_memory(cr, t, d, A, C):
    split_bg(cr, 0.6)
    person(cr, 560, 880, 1.5, face="strain")
    with pop(cr, 560, 300, popin(t, 0.1)):
        thought(cr, 560, 300, 420, 130, 600, 520); text(cr, "Uhh... the date was...", 560, 314, 32, WHITE)
    k = 0.4 * d
    phone(cr, 1360, 540, 1.7, scroll=t * 0.3, glow_a=0.9)
    if t > k:
        with pop(cr, 1360, 540, popin(t, k)):
            rrect(cr, 1290, 450, 140, 180, 12); fillc(cr, WHITE)
            text(cr, "0.2s", 1360, 560, 46, DARK)
        tag(cr, 1360, 250, "FASTER THAN YOU", BLUE2, DARK, 40, prog(t, k + 0.3))


def s_why_chain(cr, t, d, A, C):
    with pop(cr, 520, 420, popin(t, 0.1)):
        rrect(cr, 260, 300, 520, 240, 26); fillc(cr, PANEL)
        text(cr, "WHAT", 520, 400, 80, WHITE); text(cr, "\"Ice floats.\"", 520, 480, 38, GREY)
    k = 0.4 * d
    g = prog(t, k, 0.6)
    if g > 0: arrow(cr, 820, 420, 820 + 260 * g, 420, GOLD, 10, 1, 40)
    if t > k + 0.5:
        with pop(cr, 1400, 420, popin(t, k + 0.5)):
            rrect(cr, 1110, 300, 580, 240, 26); fillc(cr, GOLD)
            text(cr, "WHY", 1400, 400, 80, DARK); text(cr, "\"It's less dense.\"", 1400, 480, 38, DARK)
    person(cr, CX, 900, 1.2, face="happy" if t > k + 0.5 else "neutral", look=1 if t > k else -1)


def s_explain_kid(cr, t, d, A, C):
    person(cr, 640, 900, 1.6, ra=-120, re=-150, face="happy")
    person(cr, 1180, 900, 1.0, face="happy" if t > 0.65 * d else "neutral", look=-1)
    with pop(cr, 760, 300, popin(t, 0.15)):
        bubble(cr, 760, 300, 600, 140, tail=(700, 460))
        text(cr, "So basically...", 760, 314, 40, WHITE)
    k = 0.6 * d
    if t > k:
        with pop(cr, 1300, 520, popin(t, k)):
            bubble(cr, 1300, 520, 300, 100, col=GOLD, border=GOLD, tail=(1220, 640)); text(cr, "Oh! I get it!", 1300, 534, 34, DARK)
    tag(cr, 1450, 200, "AGE 12", PANEL, WHITE, 36, prog(t, 0.3))


def s_hooks_wall(cr, t, d, A, C):
    rrect(cr, 260, 200, 1400, 620, 24); fillc(cr, (0.14, 0.16, 0.24))
    hooks = [(420 + (i % 5) * 270, 320 + (i // 5) * 240) for i in range(10)]
    tt = seq(t, d, 10, 0.05, 0.8)
    for i, (x, y) in enumerate(hooks):
        circle(cr, x, y, 12); fillc(cr, GOLD)
        cr.new_path(); cr.arc(x, y + 22, 14, 0, math.pi); strokec(cr, GOLD, 5)
        f = eio(lin(t, tt[i], tt[i] + 0.7))
        if f > 0:
            yy = mix(y - 300, y + 70, f)
            line(cr, x, y + 36, x, yy - 30, WHITE, 2, 0.6 * f)
            tag(cr, x, yy, ["IDEA", "FACT", "SKILL", "WORD", "RULE"][i % 5], PANEL if i % 2 else BLUE2, WHITE if i % 2 else DARK, 26)
    text(cr, "EVERY NEW FACT HAS A HOOK", CX, 900 - 20, 40, GOLD, prog(t, 0.7 * d))


def s_football(cr, t, d, A, C):
    cr.rectangle(160, 360, 1600, 520); fillc(cr, (0.15, 0.42, 0.25))
    cr.rectangle(160, 360, 1600, 520); strokec(cr, WHITE, 4, 0.6)
    line(cr, CX, 360, CX, 880, WHITE, 3, 0.6); circle(cr, CX, 620, 90); strokec(cr, WHITE, 3, 0.6)
    k = 0.45 * d
    # rulebook
    with pop(cr, 420, 230, popin(t, 0.1)):
        rrect(cr, 300, 150, 240, 160, 10); fillc(cr, WHITE); text(cr, "RULES", 420, 245, 40, DARK)
    tag(cr, 420, 110 + 240, "LEVEL 1", PANEL, WHITE, 30, prog(t, 0.2))
    if t > k:
        f = lin(t, k, d)
        x = mix(500, 1500, f)
        person(cr, x, 820, 1.1, face="happy", **run_pose(t, 11))
        bx = x + 50; by = 820 - abs(math.sin(t * 8)) * 40
        circle(cr, bx, by, 18); fillc(cr, WHITE); circle(cr, bx, by, 18); strokec(cr, DARK, 3)
        tag(cr, 1500, 230, "LEVEL 3", GOLD, DARK, 44, prog(t, k))


def s_icon_row(cr, t, d, A, C):
    items = A["items"]; tt = seq(t, d, len(items), 0.15, 0.7)
    if A.get("top"): text(cr, A["top"], CX, 220, 40, GREY, prog(t, 0.05))
    for i, it in enumerate(items):
        x = 420 + i * 540
        f = popin(t, tt[i])
        if f <= 0: continue
        with pop(cr, x, 560, f):
            rrect(cr, x - 230, 330, 460, 460, 30); fillc(cr, PANEL); rrect(cr, x - 230, 330, 460, 460, 30); strokec(cr, GOLD, 3, 0.6)
            check(cr, x, 500, 70, prog(t, tt[i] + 0.3, 0.4), GOLD, 14)
            font(cr, 40, True); size = 40 if tw(cr, it) < 400 else 40 * 400 / tw(cr, it)
            text(cr, it, x, 700, size, WHITE)


def s_pattern_week(cr, t, d, A, C):
    days = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]
    for w in range(3):
        for i, dd in enumerate(days):
            x = 400 + i * 180; y = 300 + w * 200
            rrect(cr, x - 75, y - 70, 150, 140, 16); fillc(cr, PANEL)
            if w == 0: text(cr, dd, x, 250 - 30, 28, GREY)
            hit = (i == 6)
            f = prog(t, 0.2 + w * 0.25 * d, 0.4)
            if hit and f > 0:
                with pop(cr, x, y, back(f)):
                    circle(cr, x, y, 46); fillc(cr, BLUE2); person(cr, x, y + 40, 0.28, face="sad", head_only=True)
    if t > 0.8 * d:
        cr.set_line_width(6); cr.set_source_rgba(*GOLD, 1); cr.new_path()
        rrect(cr, 400 + 6 * 180 - 95, 200, 190, 560, 30); cr.stroke()
        tag(cr, 400 + 6 * 180, 840, "PATTERN", GOLD, DARK, 40)


def s_matrix(cr, t, d, A, C):
    ox, oy, sz = 560, 200, 200
    for r in range(3):
        for c in range(3):
            x = ox + c * sz; y = oy + r * sz
            rrect(cr, x + 8, y + 8, sz - 16, sz - 16, 16); fillc(cr, PANEL)
            if (r, c) == (2, 2):
                if t > 0.6 * d:
                    with pop(cr, x + sz / 2, y + sz / 2, popin(t, 0.6 * d)):
                        for k in range(3):
                            circle(cr, x + 50 + k * 50, y + 100, 18); fillc(cr, GOLD)
                else:
                    text(cr, "?", x + sz / 2, y + sz / 2 + 40, 110, GOLD, 0.6 + 0.4 * math.sin(t * 5))
                continue
            n = c + 1
            for k in range(n):
                cx_ = x + sz / 2 + (k - (n - 1) / 2) * 50; cy_ = y + sz / 2
                if r == 0: circle(cr, cx_, cy_, 18); fillc(cr, WHITE)
                elif r == 1: cr.rectangle(cx_ - 16, cy_ - 16, 32, 32); fillc(cr, BLUE2)
                else: circle(cr, cx_, cy_, 18); fillc(cr, GOLD)
    text(cr, "FIND THE RULE", 1450, 420, 54, WHITE, prog(t, 0.1))
    text(cr, "like an IQ test", 1450, 490, 34, GREY, prog(t, 0.2))


def s_questioning(cr, t, d, A, C):
    with pop(cr, CX, 280, popin(t, 0.1)):
        rrect(cr, 460, 200, 1000, 160, 22); fillc(cr, WHITE)
        text(cr, "\"EVERYONE KNOWS THAT...\"", CX, 300, 50, DARK)
    for i in range(8):
        crowd_x = 300 + i * 190
        person(cr, crowd_x, 900, 0.8, face="happy", a=0.5, la=40 if i % 2 else 20)
    k = 0.45 * d
    person(cr, CX, 920, 1.3, face="neutral", col=GOLD)
    if t > k:
        for i, q in enumerate(["SAYS WHO?", "BASED ON WHAT?"]):
            with pop(cr, 700 + i * 520, 500, popin(t, k + i * 0.6)):
                tag(cr, 700 + i * 520, 500, q, GOLD, DARK, 44)


def s_foundation(cr, t, d, A, C):
    # foundation blocks
    for i in range(6):
        x = 560 + i * 140
        cracked = (i == 3)
        rrect(cr, x, 760, 130, 80, 8); fillc(cr, (0.45, 0.45, 0.5) if not cracked else (0.5, 0.35, 0.35))
        if cracked:
            line(cr, x + 30, 760, x + 70, 800, DARK, 5); line(cr, x + 70, 800, x + 50, 840, DARK, 5)
    g = prog(t, 0.55 * d, 0.8)
    if g > 0:
        house(cr, CX + 60, 760, 2.0 * g + 0.0001, WHITE, g, lit=0.5)
    # magnifier scanning
    mx = 560 + 840 * (0.5 + 0.5 * math.sin(t * 1.2)) if t < 0.5 * d else 560 + 3 * 140 + 65
    circle(cr, mx, 700, 70); strokec(cr, GOLD, 10); line(cr, mx + 50, 650, mx + 110, 590, GOLD, 14)
    if t > 0.5 * d: tag(cr, 980, 960 - 70, "CHECK THE FOUNDATION", GOLD, DARK, 38)


def s_idea_filter(cr, t, d, A, C):
    # funnel
    cr.move_to(660, 300); cr.line_to(1260, 300); cr.line_to(1020, 620); cr.line_to(900, 620); cr.close_path(); fillc(cr, PANEL)
    cr.move_to(660, 300); cr.line_to(1260, 300); cr.line_to(1020, 620); cr.line_to(900, 620); cr.close_path(); strokec(cr, GOLD, 5)
    text(cr, "LEVEL 5 FILTER", CX, 380, 36, GOLD)
    srcs = ["ADS", "HEADLINES", "FRIENDS", "TIKTOK", "RUMORS", "FACTS"]
    for i, s in enumerate(srcs):
        p = ((t * 0.35 + i / 6) % 1)
        good = s == "FACTS" or i == 2
        if p < 0.5:
            x = mix(200 + i * 300, CX, p * 2); y = mix(160, 340, p * 2)
        else:
            q = (p - 0.5) * 2
            if good: x = CX; y = mix(340, 760, q)
            else: x = mix(CX, CX + (1 if i % 2 else -1) * 700, q); y = 340 - 200 * math.sin(q * math.pi)
        tag(cr, x, y, s, GREEN if (good and p > 0.5) else (RED if p > 0.5 else WHITE), DARK, 26)
    text(cr, "only what checks out gets in", CX, 880, 36, GREY, prog(t, 0.3 * d))


def s_meta_mind(cr, t, d, A, C):
    person(cr, 760, 900, 1.6, face="angry", ra=-60, la=40)
    person(cr, 1200, 900, 1.4, face="angry", look=-1)
    with pop(cr, 560, 260, popin(t, 0.4 * d)):
        thought(cr, 560, 260, 520, 200, 720, 520)
        person(cr, 470, 330, 0.45, face="neutral", col=GOLD)
        text(cr, "Wait... am I right,", 640, 250, 30, WHITE); text(cr, "or just angry?", 640, 295, 30, GOLD)
    tag(cr, 1450, 200, "METACOGNITION", BLUE2, DARK, 36, prog(t, 0.1))


def s_self_correct(cr, t, d, A, C):
    board(cr, CX, 500, 1000, 560, "MY PLAN")
    lines = ["Quit job today", "Buy the course", "Ask for a raise first"]
    for i, l in enumerate(lines):
        y = 380 + i * 120
        text(cr, l, 620, y, 46, WHITE, prog(t, 0.1 + i * 0.3), "l")
    g = prog(t, 0.4 * d, 0.4)
    font(cr, 46, True); w = tw(cr, lines[0])
    if g > 0: line(cr, 610, 365, 610 + (w + 20) * g, 365, RED, 8)
    check(cr, 1360, 600, 50, prog(t, 0.65 * d, 0.4))
    tag(cr, CX, 870, "CAUGHT IT FIRST", GOLD, DARK, 40, prog(t, 0.7 * d))


def s_dk_chart(cr, t, d, A, C):
    ox, oy = 420, 800
    line(cr, ox, oy, 1600, oy, WHITE, 3, 0.5)
    cats = [("LOWEST SCORES", 0.12, 0.62), ("TOP SCORES", 0.87, 0.74)]
    for i, (lab, actual, guess) in enumerate(cats):
        x = 620 + i * 680
        f = eio(lin(t, 0.15 + i * 0.25 * d, 0.15 + i * 0.25 * d + 1.0))
        rrect(cr, x - 150, oy - 500 * actual * f, 120, 500 * actual * f, 8); fillc(cr, BLUE2)
        rrect(cr, x + 20, oy - 500 * guess * f, 120, 500 * guess * f, 8); fillc(cr, GOLD)
        text(cr, lab, x, oy + 60, 34, WHITE)
    rrect(cr, 1250, 160, 30, 30, 6); fillc(cr, BLUE2); text(cr, "real score", 1300, 185, 30, WHITE, 1, "l")
    rrect(cr, 1250, 210, 30, 30, 6); fillc(cr, GOLD); text(cr, "how they rated themselves", 1300, 235, 30, WHITE, 1, "l")
    tag(cr, 560, 200, "DUNNING–KRUGER (1999)", PANEL, WHITE, 34, prog(t, 0.05))
    text(cr, "illustration of the idea, not exact data", CX, 920, 24, GREY, 0.7)


def s_knowledge_circle(cr, t, d, A, C):
    r = 60 + 260 * eio(lin(t, 0.1, 0.85 * d))
    cr.new_path(); circle(cr, CX, 520, r + 60); strokec(cr, RED, 6, 0.8)
    circle(cr, CX, 520, r); fillc(cr, GOLD, 0.85)
    text(cr, "WHAT YOU KNOW", CX, 530, 40 if r > 180 else 24, DARK)
    text(cr, "WHAT YOU KNOW YOU DON'T KNOW", CX, 520 - r - 85, 34, RED)
    person(cr, 1620, 900, 1.2, face="shock" if r > 250 else "neutral", look=-1)


def s_dominoes(cr, t, d, A, C):
    ground(cr, 760, 200, 1720, 0.4)
    for i in range(9):
        x = 360 + i * 150
        fall = clamp((t - 0.3 * d - i * 0.25) / 0.3)
        cr.save(); cr.translate(x + 30, 760); cr.rotate(fall * 1.2)
        rrect(cr, -30, -200, 60, 200, 8); fillc(cr, WHITE)
        circle(cr, 0, -150, 7); fillc(cr, DARK); circle(cr, 0, -60, 7); fillc(cr, DARK)
        cr.restore()
    tag(cr, 520, 200, "WHAT HAPPENS NEXT?", PANEL, WHITE, 40, prog(t, 0.1))
    tag(cr, 1350, 200, "AND THEN WHAT?", GOLD, DARK, 48, prog(t, 0.5 * d))


def s_chain_steps(cr, t, d, A, C):
    items = A["items"]; n = len(items); tt = seq(t, d, n, 0.05, 0.75)
    for i, it in enumerate(items):
        x = 260 + i * 350; y = 520 + (40 if i % 2 else -40)
        f = popin(t, tt[i])
        if f <= 0: continue
        col = GOLD if i < 2 else RED
        with pop(cr, x, y, f): tag(cr, x, y, it, col, DARK if i < 2 else WHITE, 30)
        if i < n - 1 and t > tt[i] + 0.4:
            arrow(cr, x + 130, y, x + 220, y + (-80 if i % 2 else 80), WHITE, 5, 0.6)
    psy = 0
    person(cr, 260, 900, 1.0, face="happy" if t < tt[2] else ("sad" if t < tt[4] else "tired"))


def s_chess_think(cr, t, d, A, C):
    bx, by, sz = 1000, 230, 72
    for r in range(8):
        for c in range(8):
            cr.rectangle(bx + c * sz, by + r * sz, sz, sz); fillc(cr, WHITE if (r + c) % 2 == 0 else (0.25, 0.28, 0.38))
    person(cr, 560, 900, 1.6, face="neutral", ra=-150, re=-190)
    # ghost moves
    for k in range(3):
        f = clamp((t - 0.2 * d - k * 0.8) / 0.6)
        if f <= 0: continue
        c0, r0 = [(1, 6), (2, 4), (4, 3)][k]; c1, r1 = [(2, 4), (4, 3), (5, 1)][k]
        x0 = bx + c0 * sz + 36; y0 = by + r0 * sz + 36; x1 = bx + c1 * sz + 36; y1 = by + r1 * sz + 36
        arrow(cr, x0, y0, mix(x0, x1, f), mix(y0, y1, f), GOLD, 6, 0.8, 18)
        circle(cr, x1, y1, 22); fillc(cr, GOLD, 0.35 * f)
    with pop(cr, 560, 300, popin(t, 0.15)):
        thought(cr, 560, 300, 400, 120, 600, 520); text(cr, "3 moves ahead", 560, 314, 36, WHITE)


def s_belief_scale(cr, t, d, A, C):
    tilt = 0.3 * eio(lin(t, 0.3 * d, 0.7 * d))
    line(cr, CX, 300, CX, 820, WHITE, 8)
    cr.save(); cr.translate(CX, 340); cr.rotate(tilt)
    line(cr, -420, 0, 420, 0, WHITE, 8)
    for sx, lab, col in [(-1, "OLD BELIEF", GREY), (1, "NEW EVIDENCE", GOLD)]:
        line(cr, sx * 400, 0, sx * 340, 140, WHITE, 3); line(cr, sx * 400, 0, sx * 460, 140, WHITE, 3)
        cr.new_path(); cr.arc(sx * 400, 140, 100, 0, math.pi); fillc(cr, col, 0.9)
        text(cr, lab, sx * 400, 280, 36, col)
    cr.restore()
    person(cr, 1640, 900, 1.2, face="happy" if t > 0.75 * d else "strain")
    tag(cr, 400, 200, "UPDATE", GOLD, DARK, 44, prog(t, 0.75 * d))


def s_clothes(cr, t, d, A, C):
    line(cr, 300, 260, 1100, 260, WHITE, 8, 0.7)
    cols = [RED, BLUE2, GREEN, GOLD]
    labs = ["OPINION A", "OPINION B", "OPINION C", "OPINION D"]
    for i in range(4):
        x = 400 + i * 200
        line(cr, x, 260, x, 290, WHITE, 4)
        cr.move_to(x - 60, 300); cr.line_to(x - 25, 290); cr.line_to(x + 25, 290); cr.line_to(x + 60, 300); cr.line_to(x + 50, 330); cr.line_to(x + 40, 325)
        cr.line_to(x + 40, 440); cr.line_to(x - 40, 440); cr.line_to(x - 40, 325); cr.line_to(x - 50, 330); cr.close_path(); fillc(cr, cols[i])
        text(cr, labs[i], x, 480, 22, WHITE, 0.8)
    k = int(lin(t, 0.2 * d, 0.9 * d) * 3.99)
    person(cr, 1450, 900, 1.6, face="happy")
    x, y = 1450, 900 - 1.6 * 150
    cr.move_to(x - 70, y - 40); cr.line_to(x + 70, y - 40); cr.line_to(x + 60, y + 90); cr.line_to(x - 60, y + 90); cr.close_path(); fillc(cr, cols[k], 0.95)
    tag(cr, 1450, 200, "NOT YOUR IDENTITY", GOLD, DARK, 38, prog(t, 0.4 * d))


def s_map_update(cr, t, d, A, C):
    f = eio(lin(t, 0.2 * d, 0.85 * d))
    rrect(cr, 460, 200, 1000, 620, 20); fillc(cr, (0.85, 0.82, 0.7))
    rnd = random.Random(5)
    for i in range(40):
        x = 480 + rnd.random() * 960; y = 220 + rnd.random() * 580
        circle(cr, x, y, 20 + 30 * rnd.random()); fillc(cr, (0.6, 0.55, 0.45), 0.35 * (1 - f))
    # roads appear
    cr.move_to(500, 700); cr.curve_to(800, 500, 1000, 760, 1420, 300); strokec(cr, (0.3, 0.3, 0.35), 14, f)
    cr.move_to(700, 220); cr.line_to(900, 800); strokec(cr, (0.3, 0.3, 0.35), 10, f)
    circle(cr, 1420, 300, 26); fillc(cr, RED, f)
    for i in range(int(f * 6)):
        tag(cr, 560 + i * 150, 860, "UPDATE", GOLD, DARK, 22)
    text(cr, "YOUR MAP OF THE WORLD", CX, 160, 46, WHITE, prog(t, 0.05))


def s_untangle(cr, t, d, A, C):
    f = eio(lin(t, 0.35 * d, 0.85 * d))
    rnd = random.Random(2)
    pts = [(300 + i * 1320 / 40, 520 + (1 - f) * (rnd.random() - 0.5) * 520) for i in range(41)]
    cr.move_to(*pts[0])
    for i in range(1, 41):
        x, y = pts[i]; px, py = pts[i - 1]
        cr.curve_to(px + 30, py - (1 - f) * 200 * math.sin(i), x - 30, y + (1 - f) * 200 * math.cos(i), x, y)
    strokec(cr, mixc(RED, GOLD, f), 8)
    text(cr, "COMPLICATED", 500, 250, 50, RED, 1 - f)
    text(cr, "SIMPLE", 1420, 250, 60, GOLD, f)


def s_three_sentences(cr, t, d, A, C):
    board(cr, 820, 500, 1000, 560, "EXPLAIN IT IN 3")
    for i in range(3):
        y = 370 + i * 120
        f = lin(t, 0.15 * d + i * 0.6, 0.15 * d + i * 0.6 + 0.6)
        circle(cr, 400, y - 14, 30); fillc(cr, GOLD, prog(t, 0.15 * d + i * 0.6)); text(cr, str(i + 1), 400, y, 34, DARK, prog(t, 0.15 * d + i * 0.6))
        rrect(cr, 460, y - 30, 760 * f * (1 - 0.2 * (i == 2)), 26, 13); fillc(cr, WHITE, 0.5)
    person(cr, 1560, 900, 1.4, face="happy" if t > 0.7 * d else "neutral", look=-1)
    if t > 0.7 * d:
        with pop(cr, 1560, 420, popin(t, 0.7 * d)):
            bubble(cr, 1560, 420, 280, 100, col=GOLD, border=GOLD, tail=(1560, 560)); text(cr, "Got it!", 1560, 434, 38, DARK)


def s_flynn(cr, t, d, A, C):
    ox, oy = 360, 820
    line(cr, ox, oy, 1600, oy, WHITE, 3, 0.5)
    decades = ["1900", "1920", "1940", "1960", "1980", "2000"]
    tt = seq(t, d, 6, 0.1, 0.7)
    for i, dec in enumerate(decades):
        x = ox + 60 + i * 200
        hgt = 180 + i * 60
        f = eio(lin(t, tt[i], tt[i] + 0.6))
        rrect(cr, x, oy - hgt * f, 120, hgt * f, 10); fillc(cr, mixc(BLUE2, GOLD, i / 5))
        text(cr, dec, x + 60, oy + 50, 30, WHITE)
    arrow(cr, 420, 640, 1580, 260, GOLD, 8, prog(t, 0.75 * d), 30)
    tag(cr, 640, 220, "≈ +3 POINTS PER DECADE", GOLD, DARK, 38, prog(t, 0.4 * d))
    text(cr, "THE FLYNN EFFECT", 640, 150, 34, GREY, prog(t, 0.05))
    text(cr, "illustrative bars", 1500, 900, 24, GREY, 0.6)


def s_brain_gym(cr, t, d, A, C):
    lift = 0.5 + 0.5 * math.sin(t * 4)
    brain(cr, CX, 480, 1.8 + 0.05 * lift)
    glow(cr, CX, 480, 300, (0.95, 0.55, 0.7), 0.2)
    for sx in (-1, 1):
        line(cr, CX + sx * 130, 480, CX + sx * 260, 480 - 120 * lift, WHITE, 18)
    dumbbell(cr, CX, 480 - 120 * lift - 30, 3.0)
    items = ["SCHOOL", "NUTRITION", "COMPLEX LIFE"]
    for i, it in enumerate(items):
        with pop(cr, 400 + i * 560, 840, popin(t, 0.1 + i * 0.25 * d)): tag(cr, 400 + i * 560, 840, it, PANEL, WHITE, 34)
    tag(cr, CX, 170, "TRAINABLE", GOLD, DARK, 54, prog(t, 0.65 * d))


def s_quiz_lvl(cr, t, d, A, C):
    tag(cr, CX, 170, "QUICK TEST", GOLD, DARK, 50, prog(t, 0.05))
    rrect(cr, 360, 260, 1200, 440, 30); fillc(cr, PANEL); rrect(cr, 360, 260, 1200, 440, 30); strokec(cr, WHITE, 3, 0.3)
    tt = seq(t, d, len(A["lines"]), 0.1, 0.55)
    for i, l in enumerate(A["lines"]):
        f = popin(t, tt[i])
        if f > 0:
            with pop(cr, 500, 360 + i * 120, f):
                circle(cr, 470, 348 + i * 120, 14); fillc(cr, GOLD)
                text(cr, l, 510, 365 + i * 120, 50, WHITE, 1, "l")
    k = 0.65 * d
    if t > k:
        with pop(cr, CX, 790, popin(t, k)):
            text(cr, "WHICH LEVEL?", CX, 800, 64, GOLD)


def s_quiz_lvl_answer(cr, t, d, A, C):
    glow(cr, CX, 560, 420, GOLD, 0.25)
    draw_stairs(cr, CX, 900, 80, 50, A["n"], A["n"], t, face="neutral")
    with pop(cr, CX, 200, popin(t, 0.05, 0.5)):
        cr.save(); cr.translate(CX, 200); cr.rotate(-0.05)
        txt = f"LEVEL {A['n']}: {A['name']}"
        font(cr, 80, True); w = tw(cr, txt)
        rrect(cr, -w / 2 - 30, -65, w + 60, 115, 12); strokec(cr, GOLD, 9)
        text(cr, txt, 0, 28, 80, GOLD); cr.restore()
    tag(cr, CX, 330, A["why"], PANEL, WHITE, 34, prog(t, 0.5))


SCENES = dict(_V3)
SCENES.update({k[2:]: v for k, v in globals().items() if k.startswith("s_")})
