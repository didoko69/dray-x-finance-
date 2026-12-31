import math, random
import cairocffi as cairo

W, H = 1920, 1080
WHITE = (0.95, 0.95, 0.97)
GOLD = (0.97, 0.75, 0.27)
TEAL = (0.31, 0.82, 0.77)
RED = (0.96, 0.38, 0.38)
GREY = (0.55, 0.6, 0.7)
DARK = (0.06, 0.07, 0.11)
PANEL = (0.11, 0.13, 0.2)
BLUE = (0.45, 0.65, 1.0)
GREEN = (0.4, 0.85, 0.5)


# ---------- easing ----------
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def lin(t, a, b):
    if b <= a: return 1.0 if t >= b else 0.0
    return clamp((t - a) / (b - a))


def eo(x):  # ease out cubic
    x = clamp(x); return 1 - (1 - x) ** 3


def eio(x):
    x = clamp(x); return x * x * (3 - 2 * x)


def back(x):
    x = clamp(x); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (x - 1) ** 3 + c1 * (x - 1) ** 2


def prog(t, a, dur=0.4, f=eo):
    return f(lin(t, a, a + dur))


def mix(a, b, f):
    return a + (b - a) * f


def mixc(c1, c2, f):
    return tuple(mix(x, y, f) for x, y in zip(c1, c2))


# ---------- primitives ----------
def font(cr, size, bold=True, face="Montserrat"):
    cr.select_font_face(face, cairo.FONT_SLANT_NORMAL,
                        cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    cr.set_font_size(size)


def tw(cr, s):
    return cr.text_extents(s)[4]


def text(cr, s, x, y, size, col=WHITE, a=1.0, align="c", face="Montserrat", bold=True):
    font(cr, size, bold, face)
    w = tw(cr, s)
    if align == "c": x -= w / 2
    elif align == "r": x -= w
    cr.set_source_rgba(*col, a)
    cr.move_to(x, y); cr.show_text(s)
    return w


def rrect(cr, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    cr.new_sub_path()
    cr.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    cr.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    cr.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    cr.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    cr.close_path()


def fillc(cr, col, a=1.0):
    cr.set_source_rgba(*col, a); cr.fill()


def strokec(cr, col, w=4, a=1.0):
    cr.set_source_rgba(*col, a); cr.set_line_width(w); cr.stroke()


def circle(cr, x, y, r):
    cr.new_sub_path(); cr.arc(x, y, r, 0, 2 * math.pi)


def line(cr, x1, y1, x2, y2, col=WHITE, w=4, a=1.0):
    cr.set_line_cap(cairo.LINE_CAP_ROUND)
    cr.move_to(x1, y1); cr.line_to(x2, y2); strokec(cr, col, w, a)


def glow(cr, x, y, r, col, a=0.4):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0)
    cr.set_source(g); circle(cr, x, y, r); cr.fill()


class pop:
    """context manager: scale around (x,y) with back ease"""
    def __init__(self, cr, x, y, f):
        self.cr, self.x, self.y, self.f = cr, x, y, f
    def __enter__(self):
        cr = self.cr; cr.save(); cr.translate(self.x, self.y)
        s = max(0.0001, self.f); cr.scale(s, s); cr.translate(-self.x, -self.y)
    def __exit__(self, *a):
        self.cr.restore()


EVENTS = set()


def popin(t, t0, dur=0.45):
    EVENTS.add(round(t0, 2))
    return back(lin(t, t0, t0 + dur))


def arrow(cr, x1, y1, x2, y2, col=WHITE, w=6, a=1.0, head=22):
    line(cr, x1, y1, x2, y2, col, w, a)
    ang = math.atan2(y2 - y1, x2 - x1)
    cr.move_to(x2, y2)
    cr.line_to(x2 - head * math.cos(ang - 0.45), y2 - head * math.sin(ang - 0.45))
    cr.line_to(x2 - head * math.cos(ang + 0.45), y2 - head * math.sin(ang + 0.45))
    cr.close_path(); fillc(cr, col, a)


def check(cr, x, y, s, f, col=GOLD, w=8):
    """animated checkmark, f 0..1"""
    if f <= 0: return
    p1 = (x - 0.5 * s, y); p2 = (x - 0.15 * s, y + 0.35 * s); p3 = (x + 0.55 * s, y - 0.45 * s)
    cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND)
    cr.move_to(*p1)
    if f < 0.4:
        g = f / 0.4; cr.line_to(mix(p1[0], p2[0], g), mix(p1[1], p2[1], g))
    else:
        g = (f - 0.4) / 0.6; cr.line_to(*p2); cr.line_to(mix(p2[0], p3[0], g), mix(p2[1], p3[1], g))
    strokec(cr, col, w)


def cross(cr, x, y, s, f, col=RED, w=9):
    if f <= 0: return
    g1 = clamp(f * 2); g2 = clamp(f * 2 - 1)
    line(cr, x - s, y - s, x - s + 2 * s * g1, y - s + 2 * s * g1, col, w)
    if g2 > 0: line(cr, x + s, y - s, x + s - 2 * s * g2, y - s + 2 * s * g2, col, w)


def bubble(cr, x, y, w, h, col=PANEL, border=WHITE, tail=None, a=1.0):
    rrect(cr, x - w / 2, y - h / 2, w, h, 26)
    cr.set_source_rgba(*col, a); cr.fill_preserve()
    cr.set_source_rgba(*border, 0.5 * a); cr.set_line_width(3); cr.stroke()
    if tail:
        tx, ty = tail
        cr.move_to(x - 22, y + h / 2 - 2); cr.line_to(tx, ty); cr.line_to(x + 22, y + h / 2 - 2)
        cr.close_path(); cr.set_source_rgba(*col, a); cr.fill()


def thought(cr, x, y, w, h, fx, fy, a=1.0):
    rrect(cr, x - w / 2, y - h / 2, w, h, 60)
    cr.set_source_rgba(*PANEL, a); cr.fill_preserve(); cr.set_source_rgba(*WHITE, 0.45 * a); cr.set_line_width(3); cr.stroke()
    for i, r in enumerate([16, 11, 7]):
        f = (i + 1) / 4
        cx, cy = mix(x - w * 0.25, fx, f), mix(y + h / 2 + 10, fy, f)
        circle(cr, cx, cy, r); cr.set_source_rgba(*PANEL, a); cr.fill_preserve(); cr.set_source_rgba(*WHITE, 0.45 * a); cr.set_line_width(2); cr.stroke()


# ---------- person ----------
OUTLINE = (0.03, 0.03, 0.05)


def person(cr, x, y, s=1.0, la=20, ra=-20, le=None, re=None, ll=12, rl=-12, lean=0,
           face="neutral", col=WHITE, a=1.0, look=0, sit=False, head_only=False, lw=None):
    """Stick-man character (matches the channel thumbnails): big round white head with a thick black outline,
    thin white limbs with black outlines, expressive brows. x,y = feet position.
    angles in degrees from straight down (positive = to the left on screen). Returns head centre."""
    cr.save()
    cr.translate(x, y); cr.scale(s, s)
    cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND)
    lw = lw or 10
    hip = (0, -84) if not sit else (0, -55)
    segs = []
    def limb(ox, oy, ang, ln, ang2=None, ln2=None, w=lw):
        r = math.radians(ang)
        ex, ey = ox - math.sin(r) * ln, oy + math.cos(r) * ln
        pts = [(ox, oy), (ex, ey)]
        if ang2 is not None:
            r2 = math.radians(ang2); pts.append((ex - math.sin(r2) * ln2, ey + math.cos(r2) * ln2))
        segs.append((pts, w))
    R = 46
    if not head_only:
        cr.save(); cr.translate(0, 2); cr.scale(1, 0.22)
        g = cairo.RadialGradient(0, 0, 0, 0, 0, 60)
        g.add_color_stop_rgba(0, 0, 0, 0, 0.45 * a); g.add_color_stop_rgba(1, 0, 0, 0, 0)
        cr.set_source(g); circle(cr, 0, 0, 60); cr.fill(); cr.restore()
        if sit:
            limb(hip[0], hip[1], -80, 45, 0, 50); limb(hip[0], hip[1], -70, 45, 5, 50)
        else:
            limb(hip[0], hip[1], ll, 84); limb(hip[0], hip[1], rl, 84)
        lr = math.radians(lean)
        sh = (hip[0] + math.sin(lr) * 72, hip[1] - math.cos(lr) * 72)
        segs.append(([hip, sh], lw * 1.25))
        limb(sh[0], sh[1] + 6, la, 40, le if le is not None else la, 38)
        limb(sh[0], sh[1] + 6, ra, 40, re if re is not None else ra, 38)
        hx, hy = sh[0] + math.sin(lr) * (R + 2), sh[1] - math.cos(lr) * (R + 2)
        for pts, w in segs:  # black outline
            cr.move_to(*pts[0]); [cr.line_to(*p) for p in pts[1:]]
            cr.set_source_rgba(*OUTLINE, a); cr.set_line_width(w + 9); cr.stroke()
        for pts, w in segs:  # white fill
            cr.move_to(*pts[0]); [cr.line_to(*p) for p in pts[1:]]
            cr.set_source_rgba(*col, a); cr.set_line_width(w); cr.stroke()
        # hands: small round mitts
        for pts, w in segs[-2:]:
            px_, py_ = pts[-1]
            circle(cr, px_, py_, 9); cr.set_source_rgba(*OUTLINE, a); cr.fill()
            circle(cr, px_, py_, 6); cr.set_source_rgba(*col, a); cr.fill()
    else:
        hx, hy = 0, 0
    # head: flat white disc, thick black outline, soft inner shade
    circle(cr, hx, hy, R + 4); cr.set_source_rgba(*OUTLINE, a); cr.fill()
    g = cairo.RadialGradient(hx - 14, hy - 16, 4, hx, hy, R)
    g.add_color_stop_rgba(0, min(1, col[0] + 0.05), min(1, col[1] + 0.05), min(1, col[2] + 0.05), a)
    g.add_color_stop_rgba(0.75, *col, a)
    g.add_color_stop_rgba(1, *(c * 0.82 for c in col), a)
    cr.set_source(g); circle(cr, hx, hy, R); cr.fill()
    ex = look * 7
    D = OUTLINE
    def brow(x1, y1, x2, y2, w=4.5):
        line(cr, hx + x1 + ex, hy + y1, hx + x2 + ex, hy + y2, D, w, a)
    def mouth_arc(cy, r, a0, a1, w=4.5):
        cr.new_path(); cr.arc(hx + ex, hy + cy, r, a0 * math.pi, a1 * math.pi)
        cr.set_source_rgba(*D, a); cr.set_line_width(w); cr.stroke()
    # eyes
    if face == "tired":
        for sx in (-1, 1):
            cr.new_path(); cr.arc(hx + sx * 13 + ex, hy - 4, 7, 0, math.pi); cr.close_path(); cr.set_source_rgba(*D, a); cr.fill()
            line(cr, hx + sx * 13 + ex - 9, hy - 5, hx + sx * 13 + ex + 9, hy - 5, D, 4, a)
    elif face == "shock":
        for sx in (-1, 1):
            circle(cr, hx + sx * 14 + ex, hy - 6, 11); cr.set_source_rgba(*D, a); cr.fill()
            circle(cr, hx + sx * 14 + ex, hy - 6, 8); cr.set_source_rgba(1, 1, 1, a); cr.fill()
            circle(cr, hx + sx * 14 + ex * 1.4, hy - 6, 4.5); cr.set_source_rgba(*D, a); cr.fill()
    else:
        for sx in (-1, 1):
            cr.save(); cr.translate(hx + sx * 13 + ex, hy - 5); cr.scale(1, 1.35)
            circle(cr, 0, 0, 5); cr.set_source_rgba(*D, a); cr.fill(); cr.restore()
            circle(cr, hx + sx * 13 + ex + 1.5, hy - 8, 1.6); cr.set_source_rgba(1, 1, 1, 0.9 * a); cr.fill()
    # brows + mouth per emotion
    if face == "angry":
        brow(-24, -24, -6, -14, 5.5); brow(24, -24, 6, -14, 5.5)
        mouth_arc(26, 11, 1.15, 1.85)
    elif face == "cold":
        brow(-22, -17, -5, -15); brow(22, -21, 5, -15)
        mouth_arc(6, 11, 0.2, 0.55)
    elif face == "happy":
        brow(-21, -19, -6, -22); brow(21, -19, 6, -22)
        cr.new_path(); cr.move_to(hx - 14 + ex, hy + 9); cr.arc_negative(hx + ex, hy + 9, 14, math.pi, 0); cr.close_path()
        cr.new_path(); cr.arc(hx + ex, hy + 9, 14, 0, math.pi); cr.close_path(); cr.set_source_rgba(*D, a); cr.fill()
        cr.new_path(); cr.arc(hx + ex, hy + 15, 7, 0.1 * math.pi, 0.9 * math.pi); cr.close_path(); cr.set_source_rgba(0.95, 0.45, 0.5, a); cr.fill()
    elif face == "sad":
        brow(-21, -16, -6, -21); brow(21, -16, 6, -21)
        mouth_arc(24, 10, 1.15, 1.85)
    elif face == "tired":
        brow(-21, -14, -6, -16); brow(21, -14, 6, -16)
        mouth_arc(24, 9, 1.2, 1.8)
    elif face == "shock":
        brow(-24, -25, -6, -28); brow(24, -25, 6, -28)
        cr.save(); cr.translate(hx + ex, hy + 18); cr.scale(1, 1.3)
        circle(cr, 0, 0, 8); cr.set_source_rgba(*D, a); cr.fill(); cr.restore()
        # sweat drop
        dx_, dy_ = hx + 34, hy - 22
        cr.new_path(); cr.move_to(dx_, dy_ - 12); cr.curve_to(dx_ + 9, dy_, dx_ + 7, dy_ + 9, dx_, dy_ + 9)
        cr.curve_to(dx_ - 7, dy_ + 9, dx_ - 9, dy_, dx_, dy_ - 12); cr.close_path(); cr.set_source_rgba(0.45, 0.75, 1.0, a); cr.fill()
    elif face == "strain":
        brow(-22, -20, -6, -15); brow(22, -20, 6, -15)
        cr.move_to(hx - 12 + ex, hy + 16); cr.line_to(hx - 4 + ex, hy + 11); cr.line_to(hx + 4 + ex, hy + 16); cr.line_to(hx + 12 + ex, hy + 11)
        cr.set_source_rgba(*D, a); cr.set_line_width(4.5); cr.stroke()
    else:
        brow(-20, -19, -7, -19); brow(20, -19, 7, -19)
        line(cr, hx - 8 + ex, hy + 15, hx + 8 + ex, hy + 15, D, 4.5, a)
    cr.restore()
    return x + hx * s, y + hy * s


def walk_pose(t, speed=6.0, amp=24):
    p = math.sin(t * speed)
    return dict(ll=amp * p, rl=-amp * p, la=-amp * 0.8 * p, ra=amp * 0.8 * p)


def run_pose(t, speed=12.0):
    p = math.sin(t * speed)
    return dict(ll=40 * p, rl=-40 * p, la=-60 * p - 10, ra=60 * p - 10, le=-60 * p - 100, re=60 * p - 100, lean=-12)


# ---------- objects ----------
def phone(cr, x, y, s=1.0, scroll=0.0, glow_a=0.0, rot=0, buzz=0):
    cr.save(); cr.translate(x + buzz, y); cr.rotate(math.radians(rot)); cr.scale(s, s)
    if glow_a > 0: glow(cr, 0, 0, 260, BLUE, 0.35 * glow_a)
    rrect(cr, -55, -100, 110, 200, 18); fillc(cr, (0.12, 0.13, 0.18))
    rrect(cr, -55, -100, 110, 200, 18); strokec(cr, WHITE, 4, 0.8)
    cr.save(); rrect(cr, -46, -86, 92, 172, 8); cr.clip()
    cr.set_source_rgb(0.18, 0.24, 0.42); cr.paint()
    off = (scroll * 90) % 60
    for i in range(-1, 5):
        yy = -86 + i * 60 - off + 30
        rrect(cr, -38, yy - 22, 76, 44, 6); fillc(cr, (0.35, 0.45, 0.75), 0.8)
        rrect(cr, -38, yy + 26, 50, 6, 3); fillc(cr, WHITE, 0.5)
    cr.restore()
    cr.restore()


def clock_face(cr, x, y, r, hours, col=WHITE, a=1.0):
    circle(cr, x, y, r); fillc(cr, PANEL, a); circle(cr, x, y, r); strokec(cr, col, 5, a)
    for i in range(12):
        an = i * math.pi / 6
        line(cr, x + math.sin(an) * r * 0.8, y - math.cos(an) * r * 0.8, x + math.sin(an) * r * 0.9, y - math.cos(an) * r * 0.9, col, 3, a)
    ha = hours / 12 * 2 * math.pi; ma = (hours % 1) * 2 * math.pi
    line(cr, x, y, x + math.sin(ha) * r * 0.5, y - math.cos(ha) * r * 0.5, col, 6, a)
    line(cr, x, y, x + math.sin(ma) * r * 0.75, y - math.cos(ma) * r * 0.75, GOLD, 4, a)


def digital_clock(cr, x, y, s, col=RED, a=1.0):
    rrect(cr, x - 130, y - 50, 260, 100, 16); fillc(cr, (0.04, 0.04, 0.06), a)
    rrect(cr, x - 130, y - 50, 260, 100, 16); strokec(cr, WHITE, 3, 0.3 * a)


def checkbox(cr, x, y, sz, f, a=1.0):
    rrect(cr, x - sz / 2, y - sz / 2, sz, sz, 8); strokec(cr, WHITE, 4, 0.7 * a)
    check(cr, x, y, sz * 0.55, f)


def dumbbell(cr, x, y, s=1.0, col=WHITE):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    rrect(cr, -45, -5, 90, 10, 4); fillc(cr, col)
    for sx in (-1, 1):
        rrect(cr, sx * 45 - 10, -26, 20, 52, 5); fillc(cr, col)
        rrect(cr, sx * 60 - 7, -18, 14, 36, 4); fillc(cr, col)
    cr.restore()


def cake(cr, x, y, s=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.move_to(-70, 40); cr.line_to(70, 40); cr.line_to(70, -10); cr.line_to(-70, 30); cr.close_path(); fillc(cr, (0.95, 0.85, 0.7))
    cr.move_to(-70, 30); cr.line_to(70, -10); cr.line_to(70, -30); cr.line_to(-70, 12); cr.close_path(); fillc(cr, (0.9, 0.45, 0.6))
    circle(cr, 50, -40, 14); fillc(cr, RED)
    cr.restore()


def coin(cr, x, y, r=22):
    circle(cr, x, y, r); fillc(cr, GOLD); circle(cr, x, y, r * 0.7); strokec(cr, (0.75, 0.55, 0.15), 3)


def star(cr, x, y, r, col=GOLD, a=1.0):
    for i in range(10):
        an = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        (cr.move_to if i == 0 else cr.line_to)(x + math.cos(an) * rr, y + math.sin(an) * rr)
    cr.close_path(); fillc(cr, col, a)


def brain(cr, x, y, s=1.0, col=(0.95, 0.55, 0.7), a=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    for (bx, by, r) in [(-40, -20, 45), (0, -40, 48), (40, -20, 45), (-30, 20, 42), (30, 20, 42), (0, 10, 45)]:
        circle(cr, bx, by, r); fillc(cr, col, a)
    cr.set_line_width(5); cr.set_source_rgba(*DARK, 0.35 * a)
    cr.move_to(0, -80); cr.curve_to(-15, -40, 15, -10, 0, 50); cr.stroke()
    for (sx, sy) in [(-45, -25), (45, -20), (-35, 20), (35, 25)]:
        cr.move_to(sx - 18, sy); cr.curve_to(sx - 6, sy - 14, sx + 6, sy + 14, sx + 18, sy); cr.stroke()
    cr.restore()


def lightning(cr, x, y, s=1.0, col=GOLD, a=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    for i, (px, py) in enumerate([(10, -40), (-14, 4), (4, 4), (-10, 40), (16, -6), (-2, -6)]):
        (cr.move_to if i == 0 else cr.line_to)(px, py)
    cr.close_path(); fillc(cr, col, a); cr.restore()


def house(cr, x, y, s=1.0, col=WHITE, a=1.0, lit=0.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    cr.rectangle(-80, -100, 160, 100); fillc(cr, PANEL, a)
    cr.rectangle(-80, -100, 160, 100); strokec(cr, col, 5, a)
    cr.move_to(-100, -95); cr.line_to(0, -170); cr.line_to(100, -95); strokec(cr, col, 6, a)
    cr.rectangle(-55, -75, 36, 32); fillc(cr, mixc((0.2, 0.25, 0.35), GOLD, lit), a)
    cr.rectangle(19, -75, 36, 32); fillc(cr, mixc((0.2, 0.25, 0.35), GOLD, lit), a)
    cr.rectangle(-16, -45, 32, 45); fillc(cr, col, 0.7 * a)
    cr.restore()


def cloud(cr, x, y, s=1.0, col=WHITE, a=1.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    for (cx, cy, r) in [(-60, 0, 40), (-15, -25, 55), (40, -10, 45), (75, 10, 32), (0, 15, 40)]:
        circle(cr, cx, cy, r); fillc(cr, col, a)
    cr.restore()


def sun(cr, x, y, r, t, a=1.0):
    glow(cr, x, y, r * 2.6, GOLD, 0.35 * a)
    for i in range(12):
        an = i * math.pi / 6 + t * 0.6
        line(cr, x + math.cos(an) * r * 1.25, y + math.sin(an) * r * 1.25, x + math.cos(an) * r * 1.65, y + math.sin(an) * r * 1.65, GOLD, 6, a)
    circle(cr, x, y, r); fillc(cr, GOLD, a)


def tree(cr, x, y, g, t=0, fruit=0.0):
    """g growth 0..1"""
    if g <= 0: return
    h = 260 * g
    line(cr, x, y, x, y - h, (0.6, 0.45, 0.3), 16 * g + 4)
    if g > 0.25:
        k = (g - 0.25) / 0.75
        for (bx, by, r) in [(0, -1.0, 95), (-70, -0.85, 70), (70, -0.85, 70), (-35, -1.2, 70), (40, -1.2, 70)]:
            circle(cr, x + bx * k, y + by * h, r * k); fillc(cr, (0.3, 0.7, 0.45))
        for i, (fx, fy) in enumerate([(-60, -0.9), (50, -1.05), (0, -1.25), (-20, -0.8), (75, -0.8)]):
            f = clamp(fruit * 5 - i)
            if f > 0: coin(cr, x + fx * k, y + fy * h, 15 * back(f))


def board(cr, x, y, w, h, title=None, a=1.0):
    rrect(cr, x - w / 2, y - h / 2, w, h, 24); fillc(cr, PANEL, a)
    rrect(cr, x - w / 2, y - h / 2, w, h, 24); strokec(cr, WHITE, 3, 0.35 * a)
    if title:
        text(cr, title, x, y - h / 2 + 62, 40, GOLD, a)


def battery(cr, x, y, w, h, level, a=1.0, label=None):
    rrect(cr, x - w / 2, y - h / 2, w, h, 18); strokec(cr, WHITE, 7, a)
    rrect(cr, x + w / 2 + 4, y - h * 0.18, 20, h * 0.36, 6); fillc(cr, WHITE, a)
    col = mixc(RED, GREEN, clamp(level * 1.6)) if level < 0.6 else GREEN
    if level > 0.01:
        rrect(cr, x - w / 2 + 12, y - h / 2 + 12, (w - 24) * level, h - 24, 10); fillc(cr, col, a)
    if label: text(cr, label, x, y + h / 2 + 60, 40, WHITE, a)


def bar(cr, x, y, w, h, f, col, label=None, val=None, a=1.0):
    rrect(cr, x, y, w, h, h / 2); fillc(cr, WHITE, 0.08 * a)
    if f > 0.005:
        rrect(cr, x, y, max(h, w * f), h, h / 2); fillc(cr, col, a)
    if label: text(cr, label, x, y - 22, 34, WHITE, a, "l")
    if val: text(cr, val, x + w, y - 22, 34, col, a, "r")


def door(cr, x, y, a=1.0):
    rrect(cr, x - 70, y - 220, 140, 220, 10); fillc(cr, (0.25, 0.2, 0.18), a)
    rrect(cr, x - 70, y - 220, 140, 220, 10); strokec(cr, WHITE, 4, 0.6 * a)
    circle(cr, x + 45, y - 110, 8); fillc(cr, GOLD, a)


def table(cr, x, y, w=360):
    rrect(cr, x - w / 2, y - 14, w, 16, 6); fillc(cr, (0.55, 0.42, 0.32))
    line(cr, x - w / 2 + 30, y, x - w / 2 + 30, y + 120, (0.55, 0.42, 0.32), 10)
    line(cr, x + w / 2 - 30, y, x + w / 2 - 30, y + 120, (0.55, 0.42, 0.32), 10)


def laptop(cr, x, y, s=1.0, glow_a=0.0):
    cr.save(); cr.translate(x, y); cr.scale(s, s)
    if glow_a: glow(cr, 0, -60, 200, BLUE, 0.3 * glow_a)
    rrect(cr, -80, -120, 160, 110, 8); fillc(cr, (0.15, 0.17, 0.24)); rrect(cr, -80, -120, 160, 110, 8); strokec(cr, WHITE, 4, 0.8)
    rrect(cr, -70, -110, 140, 90, 4); fillc(cr, (0.2, 0.3, 0.5))
    rrect(cr, -100, -10, 200, 12, 4); fillc(cr, WHITE, 0.8)
    cr.restore()


def ground(cr, y, x1=0, x2=W, a=0.25):
    line(cr, x1, y, x2, y, WHITE, 3, a)
