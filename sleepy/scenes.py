"""Procedural painted night scenes for Sleepy History Hour (1280x720).
spec = {"sky": "night"|"dusk"|"dawn"|"storm", "seed": int,
        "layers": [ "mountains", "hills", "sea", "river", "forest", "village", "castle", "temple",
                    "pyramids", "ship", "tents", "pagoda", "palms", "domes", "huts", "city",
                    "lighthouse", "church", "fields", "walls", "bridge", "snow" ],
        "moon": true, "stars": true, "fog": 0.0-1.0}
Usage: python3 scenes.py spec.json out.jpg
"""
import sys, json, math, random
import numpy as np, cairocffi as cairo, cv2

W, H = 1280, 720
SKIES = {
    "night": [(0.03, 0.05, 0.12), (0.10, 0.14, 0.28), (0.22, 0.24, 0.38)],
    "dusk":  [(0.10, 0.08, 0.22), (0.45, 0.25, 0.35), (0.90, 0.55, 0.35)],
    "dawn":  [(0.12, 0.16, 0.30), (0.50, 0.45, 0.55), (0.95, 0.75, 0.55)],
    "storm": [(0.05, 0.06, 0.08), (0.15, 0.17, 0.20), (0.28, 0.30, 0.33)],
}
WARM = (1.0, 0.72, 0.35)


def mix(a, b, t):
    return tuple(a[i] * (1 - t) + b[i] * t for i in range(3))


def sil(sky, depth):
    """silhouette colour: far layers take the sky colour, near layers go dark."""
    base = (0.02, 0.025, 0.05)
    return mix(base, sky[2], 0.55 * (1 - depth))


def ridge(ctx, rnd, y0, amp, rough, col, step=8):
    ctx.move_to(0, H)
    y = y0
    pts = []
    for x in range(0, W + step, step):
        y += rnd.uniform(-rough, rough)
        y = min(max(y, y0 - amp), y0 + amp)
        pts.append((x, y))
    for x, y in pts:
        ctx.line_to(x, y)
    ctx.line_to(W, H)
    ctx.close_path()
    ctx.set_source_rgb(*col)
    ctx.fill()
    return pts


def window(ctx, x, y, w, h, glow=True):
    ctx.set_source_rgb(*WARM)
    ctx.rectangle(x, y, w, h)
    ctx.fill()


def house(ctx, x, base, w, h, col, rnd, lit=True):
    ctx.set_source_rgb(*col)
    ctx.rectangle(x, base - h, w, h)
    ctx.fill()
    ctx.move_to(x - 4, base - h)
    ctx.line_to(x + w / 2, base - h - w * 0.55)
    ctx.line_to(x + w + 4, base - h)
    ctx.close_path()
    ctx.fill()
    if lit and rnd.random() < 0.7:
        window(ctx, x + w * 0.3, base - h * 0.65, w * 0.18, h * 0.22)


def draw(spec, out):
    rnd = random.Random(spec.get("seed", 1))
    sky = SKIES.get(spec.get("sky", "night"), SKIES["night"])
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H)
    ctx = cairo.Context(surf)
    g = cairo.LinearGradient(0, 0, 0, H * 0.75)
    g.add_color_stop_rgb(0, *sky[0]); g.add_color_stop_rgb(0.6, *sky[1]); g.add_color_stop_rgb(1, *sky[2])
    ctx.set_source(g); ctx.paint()
    if spec.get("stars", spec.get("sky", "night") == "night"):
        for _ in range(260):
            a = rnd.uniform(0.15, 0.9)
            ctx.set_source_rgba(1, 1, 0.95, a)
            ctx.arc(rnd.uniform(0, W), rnd.uniform(0, H * 0.55), rnd.uniform(0.4, 1.6), 0, 2 * math.pi)
            ctx.fill()
    if spec.get("moon", True):
        mx, my, mr = rnd.uniform(W * 0.6, W * 0.85), rnd.uniform(H * 0.12, H * 0.25), 34
        for r, a in ((mr * 4, 0.06), (mr * 2.2, 0.10)):
            rg = cairo.RadialGradient(mx, my, mr, mx, my, r)
            rg.add_color_stop_rgba(0, 1, 0.97, 0.85, a); rg.add_color_stop_rgba(1, 1, 0.97, 0.85, 0)
            ctx.set_source(rg); ctx.arc(mx, my, r, 0, 2 * math.pi); ctx.fill()
        ctx.set_source_rgb(0.98, 0.95, 0.84); ctx.arc(mx, my, mr, 0, 2 * math.pi); ctx.fill()

    layers = spec.get("layers", ["hills"])
    horizon = H * 0.62
    n = len(layers)
    for i, name in enumerate(layers):
        depth = i / max(1, n - 1) if n > 1 else 1.0   # 0 far -> 1 near
        col = sil(sky, depth)
        base = horizon + depth * H * 0.22
        if name == "mountains":
            ridge(ctx, rnd, horizon - 110, 90, 14, col, 12)
        elif name == "hills":
            ridge(ctx, rnd, base - 20, 30, 4, col)
        elif name in ("sea", "river"):
            y = base - 10
            gr = cairo.LinearGradient(0, y, 0, H)
            gr.add_color_stop_rgb(0, *mix(sky[2], col, 0.4)); gr.add_color_stop_rgb(1, *col)
            ctx.set_source(gr); ctx.rectangle(0, y, W, H - y); ctx.fill()
            ctx.set_source_rgba(1, 0.95, 0.8, 0.25)
            for _ in range(70):
                x = rnd.uniform(W * 0.55, W * 0.9); yy = rnd.uniform(y + 5, H)
                ctx.rectangle(x, yy, rnd.uniform(10, 40), 1.5); ctx.fill()
        elif name == "forest":
            ctx.set_source_rgb(*col)
            for x in range(-20, W + 20, 14):
                h = rnd.uniform(50, 120)
                ctx.move_to(x, base); ctx.line_to(x + 12, base - h); ctx.line_to(x + 24, base); ctx.close_path(); ctx.fill()
            ctx.rectangle(0, base, W, H - base); ctx.fill()
        elif name in ("village", "huts", "city"):
            ctx.set_source_rgb(*col); ctx.rectangle(0, base, W, H - base); ctx.fill()
            x = rnd.uniform(-20, 40)
            while x < W:
                w = rnd.uniform(40, 80) if name != "city" else rnd.uniform(30, 60)
                h = rnd.uniform(30, 60) if name != "city" else rnd.uniform(60, 160)
                if name == "huts":
                    ctx.set_source_rgb(*col); ctx.rectangle(x, base - h * 0.6, w, h * 0.6); ctx.fill()
                    ctx.move_to(x - 8, base - h * 0.6); ctx.line_to(x + w / 2, base - h * 1.25); ctx.line_to(x + w + 8, base - h * 0.6); ctx.fill()
                    if rnd.random() < 0.5:
                        window(ctx, x + w * 0.4, base - h * 0.35, w * 0.2, h * 0.3)
                else:
                    house(ctx, x, base, w, h, col, rnd)
                x += w + rnd.uniform(4, 40)
        elif name == "castle":
            cx = rnd.uniform(W * 0.25, W * 0.55); ctx.set_source_rgb(*col)
            ctx.rectangle(cx, base - 140, 260, 140); ctx.fill()
            for t in (cx - 30, cx + 110, cx + 260):
                ctx.rectangle(t, base - 210, 46, 210); ctx.fill()
                for k in range(3):
                    ctx.rectangle(t + k * 17, base - 222, 11, 14); ctx.fill()
            window(ctx, cx + 120, base - 170, 10, 18); window(ctx, cx + 60, base - 90, 10, 16)
        elif name == "temple":
            cx = rnd.uniform(W * 0.2, W * 0.5); ctx.set_source_rgb(*col)
            ctx.rectangle(cx - 20, base - 20, 360, 20); ctx.fill()
            for k in range(8):
                ctx.rectangle(cx + k * 44, base - 150, 22, 130); ctx.fill()
            ctx.move_to(cx - 30, base - 150); ctx.line_to(cx + 165, base - 215); ctx.line_to(cx + 360, base - 150); ctx.fill()
        elif name == "pyramids":
            ctx.set_source_rgb(*col)
            for px, s in ((W * 0.25, 230), (W * 0.52, 300), (W * 0.75, 170)):
                ctx.move_to(px - s, base); ctx.line_to(px, base - s * 0.75); ctx.line_to(px + s, base); ctx.fill()
            ctx.rectangle(0, base, W, H - base); ctx.fill()
        elif name == "ship":
            sx = rnd.uniform(W * 0.2, W * 0.45); y = base + 10; ctx.set_source_rgb(*col)
            ctx.move_to(sx, y - 30); ctx.line_to(sx + 300, y - 30); ctx.line_to(sx + 260, y); ctx.line_to(sx + 40, y); ctx.fill()
            for m, hh in ((sx + 90, 210), (sx + 180, 240), (sx + 250, 170)):
                ctx.rectangle(m, y - 30 - hh, 5, hh); ctx.fill()
                ctx.set_source_rgba(*mix(col, sky[2], 0.35), 1)
                ctx.move_to(m - 50, y - 30 - hh + 20); ctx.line_to(m + 50, y - 30 - hh + 20); ctx.line_to(m + 40, y - 60); ctx.line_to(m - 40, y - 60); ctx.fill()
                ctx.set_source_rgb(*col)
            window(ctx, sx + 220, y - 24, 8, 8)
        elif name == "tents":
            ctx.set_source_rgb(*col); ctx.rectangle(0, base, W, H - base); ctx.fill()
            for k in range(6):
                tx = rnd.uniform(0, W); s = rnd.uniform(40, 80)
                ctx.move_to(tx - s, base); ctx.line_to(tx, base - s); ctx.line_to(tx + s, base); ctx.fill()
            fx = rnd.uniform(W * 0.3, W * 0.6)
            rg = cairo.RadialGradient(fx, base - 6, 2, fx, base - 6, 70)
            rg.add_color_stop_rgba(0, 1, 0.6, 0.2, 0.8); rg.add_color_stop_rgba(1, 1, 0.5, 0.1, 0)
            ctx.set_source(rg); ctx.arc(fx, base - 6, 70, 0, 2 * math.pi); ctx.fill()
        elif name == "pagoda":
            cx = rnd.uniform(W * 0.3, W * 0.6); ctx.set_source_rgb(*col)
            for k in range(5):
                w = 160 - k * 26; y = base - k * 48
                ctx.rectangle(cx - w / 2 + 14, y - 40, w - 28, 40); ctx.fill()
                ctx.move_to(cx - w / 2 - 20, y - 36); ctx.line_to(cx, y - 62); ctx.line_to(cx + w / 2 + 20, y - 36); ctx.fill()
            window(ctx, cx - 6, base - 30, 12, 16)
        elif name == "palms":
            ctx.set_source_rgb(*col)
            for k in range(4):
                px = rnd.uniform(0, W); h = rnd.uniform(120, 200)
                ctx.set_line_width(7); ctx.move_to(px, base); ctx.curve_to(px + 10, base - h / 2, px - 10, base - h, px + 5, base - h); ctx.stroke()
                for a in range(7):
                    ang = a / 7 * math.pi * 2
                    ctx.set_line_width(5); ctx.move_to(px + 5, base - h)
                    ctx.curve_to(px + 5 + math.cos(ang) * 40, base - h - 25, px + 5 + math.cos(ang) * 70, base - h + 10, px + 5 + math.cos(ang) * 80, base - h + 30); ctx.stroke()
        elif name == "domes":
            ctx.set_source_rgb(*col); ctx.rectangle(0, base, W, H - base); ctx.fill()
            for k in range(5):
                dx = rnd.uniform(60, W - 60); r = rnd.uniform(30, 70)
                ctx.rectangle(dx - r, base - r * 1.2, 2 * r, r * 1.2); ctx.fill()
                ctx.arc(dx, base - r * 1.2, r, math.pi, 2 * math.pi); ctx.fill()
                window(ctx, dx - 4, base - r * 0.8, 8, 14)
            mx = rnd.uniform(100, W - 100); ctx.rectangle(mx, base - 260, 22, 260); ctx.fill()
        elif name == "lighthouse":
            lx = rnd.uniform(W * 0.6, W * 0.8); ctx.set_source_rgb(*col)
            ctx.move_to(lx - 30, base); ctx.line_to(lx - 16, base - 240); ctx.line_to(lx + 16, base - 240); ctx.line_to(lx + 30, base); ctx.fill()
            ctx.set_source_rgb(*WARM); ctx.rectangle(lx - 14, base - 262, 28, 20); ctx.fill()
            ctx.set_source_rgba(1, 0.85, 0.5, 0.12); ctx.move_to(lx, base - 252); ctx.line_to(0, base - 330); ctx.line_to(0, base - 190); ctx.fill()
        elif name == "church":
            cx = rnd.uniform(W * 0.3, W * 0.6); ctx.set_source_rgb(*col)
            ctx.rectangle(cx, base - 110, 200, 110); ctx.fill()
            ctx.move_to(cx - 10, base - 110); ctx.line_to(cx + 100, base - 170); ctx.line_to(cx + 210, base - 110); ctx.fill()
            ctx.rectangle(cx + 150, base - 230, 40, 230); ctx.fill()
            ctx.move_to(cx + 145, base - 230); ctx.line_to(cx + 170, base - 300); ctx.line_to(cx + 195, base - 230); ctx.fill()
            for k in range(3):
                window(ctx, cx + 25 + k * 40, base - 80, 10, 26)
        elif name == "fields":
            ridge(ctx, rnd, base, 8, 1, col)
            ctx.set_source_rgba(*mix(col, sky[2], 0.25), 0.8)
            for k in range(14):
                y = base + 10 + k * 14
                ctx.rectangle(0, y, W, 2); ctx.fill()
        elif name == "walls":
            ctx.set_source_rgb(*col); ctx.rectangle(0, base - 70, W, H - base + 70); ctx.fill()
            for x in range(0, W, 30):
                ctx.rectangle(x, base - 84, 18, 14); ctx.fill()
        elif name == "bridge":
            ctx.set_source_rgb(*col); y = base - 30
            ctx.rectangle(0, y, W, 16); ctx.fill()
            for k in range(6):
                ax = k * W / 5
                ctx.arc(ax, y + 90, 80, math.pi, 2 * math.pi); ctx.set_line_width(14); ctx.stroke()
        elif name == "snow":
            ctx.set_source_rgba(0.9, 0.93, 1, 0.8)
            for _ in range(500):
                ctx.arc(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(0.5, 2), 0, 2 * math.pi); ctx.fill()

    # paint finish: fog, soft blur, grain, vignette (OpenCV, uint8)
    img = np.ndarray((H, W, 4), np.uint8, surf.get_data())[:, :, :3].copy()
    fog = spec.get("fog", 0.25)
    if fog:
        band = np.zeros((H, W, 3), np.uint8); band[:] = [int(c * 255) for c in sky[2][::-1]]
        mask = np.clip((np.arange(H) - horizon + 120) / 160.0, 0, 1) * (1 - np.clip((np.arange(H) - horizon - 60) / 160.0, 0, 1))
        m = (mask[:, None] * fog * 0.6)[:, :, None]
        img = (img * (1 - m) + band * m).astype(np.uint8)
    img = cv2.addWeighted(img, 0.7, cv2.GaussianBlur(img, (0, 0), 1.6), 0.3, 0)
    noise = np.random.default_rng(spec.get("seed", 1)).normal(0, 7, (H // 2, W // 2)).astype(np.float32)
    noise = cv2.resize(noise, (W, H))
    img = np.clip(img.astype(np.int16) + noise[:, :, None].astype(np.int16), 0, 255).astype(np.uint8)
    yy, xx = np.mgrid[0:H, 0:W]
    v = 1 - 0.55 * (((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 1.6)) ** 2)
    img = (img * np.clip(v, 0.35, 1)[:, :, None]).astype(np.uint8)
    cv2.imwrite(out, img, [cv2.IMWRITE_JPEG_QUALITY, 92])


if __name__ == "__main__":
    draw(json.load(open(sys.argv[1])) if sys.argv[1].endswith(".json") else json.loads(sys.argv[1]), sys.argv[2])
