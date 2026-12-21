import sys, math, numpy as np
sys.path.insert(0, '/home/claude/v3/art/skills')
from lib import *

OUT = '/home/claude/v3/art/skills/'
W = [1, 1, 1]


def bez(p0, p1, p2, p3, n=40):
    out = []
    for i in range(n + 1):
        t = i / n
        u = 1 - t
        out.append((u**3 * p0[0] + 3*u*u*t*p1[0] + 3*u*t*t*p2[0] + t**3*p3[0],
                    u**3 * p0[1] + 3*u*u*t*p1[1] + 3*u*t*t*p2[1] + t**3*p3[1]))
    return out


def taper(c, pts, w0, w1, cap=True):
    """filled tapered stroke along polyline pts, width w0->w1"""
    n = len(pts)
    L, R = [], []
    for i, (x, y) in enumerate(pts):
        a = pts[max(i - 1, 0)]; b = pts[min(i + 1, n - 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        d = math.hypot(dx, dy) or 1
        nx, ny = -dy / d, dx / d
        w = (w0 + (w1 - w0) * i / (n - 1)) / 2
        L.append((x + nx * w, y + ny * w)); R.append((x - nx * w, y - ny * w))
    poly(c, L + R[::-1]); c.fill()
    if cap and w0 > 1:
        c.arc(pts[0][0], pts[0][1], w0 / 2, 0, 7); c.fill()


def tongue(c, bx, by, tx, ty, w, bend=0.0):
    dx, dy = tx - bx, ty - by
    L = math.hypot(dx, dy)
    nx, ny = -dy / L, dx / L
    pts = bez((bx, by), (bx + dx * .35 + nx * bend * L, by + dy * .35 + ny * bend * L),
              (bx + dx * .7 - nx * bend * L * .6, by + dy * .7 - ny * bend * L * .6), (tx, ty), 50)
    taper(c, pts, w, 0)


def fire(img, col, tongues, core_scale=0.45, seed=0):
    col = np.asarray(col, np.float32)
    outer = mask(lambda c: [tongue(c, *t) for t in tongues])
    mid = mask(lambda c: [tongue(c, t[0], t[1], t[0] + (t[2] - t[0]) * .78, t[1] + (t[3] - t[1]) * .78, t[4] * .7, t[5]) for t in tongues])
    core = mask(lambda c: [tongue(c, t[0], t[1], t[0] + (t[2] - t[0]) * core_scale, t[1] + (t[3] - t[1]) * core_scale, t[4] * .42, t[5]) for t in tongues])
    n = noise(40, seed)
    img = glow(img, outer, col, 30, 0.9)
    img = over(img, np.clip(outer * (0.7 + 0.5 * n), 0, 1), col * 0.75)
    img = over(img, blur(mid, 3) * 0.9, col * 1.0)
    img = add(img, blur(core, 4), col * 0.6 + 0.6, 1.2)
    return img


def sparks(img, col, cx, cy, rad, n, seed, size=(2, 5), k=1.4):
    r = np.random.default_rng(seed)
    def f(c):
        for _ in range(n):
            a = r.random() * 6.283; d = r.random() * rad
            c.arc(cx + math.cos(a) * d, cy + math.sin(a) * d * 0.9, r.uniform(*size), 0, 7); c.fill()
    m = mask(f)
    img = glow(img, m, col, 5, 1.5)
    return add(img, m, np.asarray(col) * .5 + .5, k)


# ---------------------------------------------------------------- bolt
def bolt():
    col = hexc('#86f2d6')
    img = background(col, 1, (300, 210), 0.3)
    hx, hy = 330, 182
    r = np.random.default_rng(3)
    ts = []
    for i in range(11):
        o = (i - 5) / 5
        L = 330 - abs(o) * 80 + r.uniform(-30, 30)
        ang = math.radians(135 + o * 22)
        ts.append((hx + o * 30, hy - o * 30, hx + math.cos(ang) * L, hy + math.sin(ang) * L, 120 - abs(o) * 50, r.uniform(-.2, .2)))
    img = fire(img, col, ts, 0.3, 2)
    head = mask(lambda c: (c.arc(hx, hy, 86, 0, 7), c.fill()))
    img = glow(img, head, col, 36, 1.0)
    img = over(img, blur(head, 3), col * 1.05)
    img = add(img, blur(head, 10) * radial(hx + 14, hy - 14, 90), [1, 1, 1], 1.0)
    # ghost skull face in the flame head
    def face(c):
        c.save(); c.translate(hx - 4, hy + 4); c.rotate(-0.78 + 1.57 * 0)
        for sx in (-1, 1):
            c.save(); c.translate(sx * 30, -6); c.rotate(sx * .5); c.scale(1, .6); c.arc(0, 0, 22, 0, 7); c.fill(); c.restore()
        poly(c, [(0, 20), (-9, 38), (9, 38)]); c.fill()
        for k in range(-2, 3):
            c.rectangle(k * 11 - 4, 50, 7, 12); c.fill()
        c.restore()
    fm = mask(face)
    img = over(img, blur(fm, 1.5) * .92, col * .12)
    img = sparks(img, col, 210, 320, 170, 24, 4)
    finish(img, OUT + 'bolt.png')


# ---------------------------------------------------------------- spear
def spear():
    col = hexc('#f1e6c8')
    img = background(hexc('#d9b97f'), 2, (300, 220), 0.5)
    # motion streaks
    r = np.random.default_rng(5)
    def streaks(c):
        for i in range(16):
            o = r.uniform(-120, 120); L = r.uniform(80, 220); s = r.uniform(30, 260)
            x0, y0 = 120 + o * .7 - s * .7 + 200, 400 + o * .7 + s * .7 - 200
            taper(c, [(x0 - t * L * .707, y0 + t * L * .707) for t in np.linspace(0, 1, 10)], r.uniform(2, 6), 0)
    st = mask(streaks)
    img = add(img, st, col, 0.25)
    # shards cone
    def shards(c):
        for i in range(14):
            d = r.uniform(120, 330); spread = r.uniform(-1, 1) * d * 0.33
            ax, ay = 420 - d * .707 + spread * .707, 92 + d * .707 + spread * .707
            ln = r.uniform(34, 70); w = r.uniform(9, 17)
            a = math.radians(-45 + r.uniform(-12, 12))
            pts = [(ax + math.cos(a) * ln, ay + math.sin(a) * ln), (ax + math.cos(a + 1.7) * w, ay + math.sin(a + 1.7) * w),
                   (ax - math.cos(a) * ln * .4, ay - math.sin(a) * ln * .4), (ax + math.cos(a - 1.7) * w, ay + math.sin(a - 1.7) * w)]
            poly(c, pts); c.fill()
    sh = mask(shards)
    img = glow(img, sh, col, 10, 0.4)
    img = paint_shape(img, sh, col * .85, soft=2, strength=3, dark=.3)
    # main spear: long tapered bone with jagged butt
    tip = (440, 72)
    def sp(c):
        # in rotated space: x along axis
        ang = math.radians(-45)
        ca, sa = math.cos(ang), math.sin(ang)
        def T(u, v): return (tip[0] - u * ca * -1 * -1 + 0 if False else tip[0] - u * 0.7071 + v * 0.7071, tip[1] + u * 0.7071 + v * 0.7071)
        prof = [(0, 0), (40, 13), (95, 30), (150, 34), (200, 26), (250, 24), (300, 27), (340, 34), (370, 20), (382, 38), (400, 10),
                (408, 0), (396, -14), (380, -36), (366, -22), (336, -32), (296, -25), (250, -22), (200, -24), (150, -32), (95, -28), (40, -11)]
        poly(c, [T(u * 1.02, v * 1.35) for u, v in prof]); c.fill()
    m = mask(sp)
    img = drop_shadow(img, m, (10, 12), 10, .8)
    img = glow(img, m, col, 30, 1.1)
    ramp = np.clip(1.15 - np.sqrt((XX - 440) ** 2 + (YY - 72) ** 2) / 700, 0.55, 1.2)
    img = paint_shape(img, m, col * 1.25, soft=4, strength=4.0, dark=0.22, ramp=ramp * 1.2, spec=0.8)
    img = add(img, blur(mask(lambda c: (c.arc(436, 78, 22, 0, 7), c.fill())), 10), col, 1.0)
    img = add(img, (m - cv2.erode(m, np.ones((5, 5), np.uint8))), col, 0.5)
    # grooves
    def gr(c):
        c.set_line_width(3)
        for k in (-8, 8):
            c.move_to(440 - 60 * .7071 + k * .7071, 72 + 60 * .7071 + k * .7071)
            c.line_to(440 - 300 * .7071 + k * .7071, 72 + 300 * .7071 + k * .7071)
        c.stroke()
    img = over(img, mask(gr) * m * .5, col * .35)
    img = sparks(img, col, 410, 110, 40, 8, 6, (1.5, 3.5), 1.0)
    finish(img, OUT + 'spear.png')


# ---------------------------------------------------------------- arc
def lightning(img, col, segs, w, seed):
    r = np.random.default_rng(seed)
    allpts = []
    for (a, b, n, amp) in segs:
        allpts.append(jag(a[0], a[1], b[0], b[1], n, amp, r))
    def thick(c):
        c.set_line_width(w)
        for p in allpts:
            poly(c, p, False); c.stroke()
    def thin(c):
        c.set_line_width(w * .38)
        for p in allpts:
            poly(c, p, False); c.stroke()
    def fil(c):
        c.set_line_width(2)
        for p in allpts:
            for i in range(len(p) - 1):
                if r.random() < .6:
                    x, y = p[i]; L = r.uniform(18, 50); a = r.uniform(0, 6.28)
                    q = jag(x, y, x + math.cos(a) * L, y + math.sin(a) * L, 4, 6, r)
                    poly(c, q, False); c.stroke()
    t = mask(thick); n = mask(thin); f = mask(fil)
    img = glow(img, t, col, 34, 1.3)
    img = glow(img, t, col, 10, 1.0)
    img = add(img, f, col, 0.9)
    img = over(img, t, col * 1.05)
    img = add(img, blur(n, 1.5), [1, 1, 1], 1.0)
    return img


def arc():
    col = hexc('#b7a2ff')
    img = background(col, 3, (256, 256), 0.3)
    pts = [(96, 120), (262, 250), (414, 150), (372, 412)]
    img = lightning(img, col, [(pts[0], pts[1], 7, 26), (pts[1], pts[2], 6, 22), (pts[1], pts[3], 7, 22)], 16, 8)
    for (x, y), rr in zip(pts, (34, 26, 30, 30)):
        o = mask(lambda c: (c.arc(x, y, rr, 0, 7), c.fill()))
        img = glow(img, o, col, 26, 1.6)
        img = add(img, blur(o, 5), col * .5 + .6, 1.3)
    img = sparks(img, col, 262, 250, 200, 20, 9, (1.5, 3.5))
    finish(img, OUT + 'arc.png')


# ---------------------------------------------------------------- skull helper
def skull_masks(cx, cy, s):
    def cran(c):
        c.save(); c.translate(cx, cy); c.scale(s, s)
        c.move_to(-100, 40)
        c.curve_to(-125, -40, -95, -125, 0, -128)
        c.curve_to(95, -125, 125, -40, 100, 40)
        c.curve_to(95, 70, 72, 72, 66, 92)
        c.line_to(62, 128); c.curve_to(30, 142, -30, 142, -62, 128)
        c.line_to(-66, 92); c.curve_to(-72, 72, -95, 70, -100, 40)
        c.close_path(); c.fill(); c.restore()
    def eyes(c):
        c.save(); c.translate(cx, cy); c.scale(s, s)
        for sx in (-1, 1):
            c.save(); c.translate(sx * 44, 18); c.rotate(sx * 0.25); c.scale(1.0, 0.8)
            c.move_to(-30, -4); c.curve_to(-30, -34, 30, -34, 30, -4); c.curve_to(30, 26, -30, 30, -30, -4); c.fill(); c.restore()
        poly(c, [(0, 50), (-14, 80), (14, 80)]); c.fill()
        c.restore()
    def teeth(c):
        c.save(); c.translate(cx, cy); c.scale(s, s)
        c.set_line_width(5)
        c.move_to(-50, 108); c.line_to(50, 108); c.stroke()
        for x in range(-40, 50, 16):
            c.move_to(x, 96); c.line_to(x, 128); c.stroke()
        c.restore()
    return mask(cran), mask(eyes), mask(teeth)


def burst(c, cx, cy, n, r0, r1, seed, w=0.16):
    r = np.random.default_rng(seed)
    for i in range(n):
        a = i / n * 6.283 + r.uniform(-.1, .1)
        L = r.uniform(r0, r1)
        poly(c, [(cx + math.cos(a - w) * r0 * .5, cy + math.sin(a - w) * r0 * .5), (cx + math.cos(a) * L, cy + math.sin(a) * L),
                 (cx + math.cos(a + w) * r0 * .5, cy + math.sin(a + w) * r0 * .5)]); c.fill()


def bomb():
    col = hexc('#86f2d6')
    img = background(col, 4, (256, 270), 0.4)
    b = mask(lambda c: burst(c, 256, 280, 22, 170, 250, 2))
    img = glow(img, b, col, 20, 0.8)
    img = add(img, blur(b, 2), col, 0.45)
    cr, ey, te = skull_masks(256, 282, 1.25)
    img = drop_shadow(img, cr, (8, 14), 14, .9)
    bone = np.array([0.78, 0.76, 0.66], np.float32)
    img = paint_shape(img, cr, bone, soft=8, strength=2.4, dark=0.2, ramp=np.clip(1.25 - (YY - 120) / 420, .5, 1.2))
    # cracks glowing
    r = np.random.default_rng(12)
    def cracks(c):
        c.set_line_width(4)
        for a, b2 in [((200, 140), (236, 230)), ((320, 130), (296, 210)), ((350, 230), (300, 260))]:
            p = jag(a[0], a[1], b2[0], b2[1], 5, 10, r); poly(c, p, False); c.stroke()
    ck = mask(cracks) * cr
    img = over(img, ck, col * .3)
    img = glow(img, ck, col, 6, 1.4)
    img = add(img, ck, col, 1.0)
    ey = ey * cr
    img = over(img, ey, [0.01, 0.02, 0.02])
    eyeglow = mask(lambda c: [(c.arc(x, 304, 14, 0, 7), c.fill()) for x in (201, 311)])
    img = glow(img, eyeglow, col, 16, 2.4)
    img = add(img, blur(eyeglow, 3), col * .4 + .7, 1.4)
    img = over(img, te * cr, [0.08, 0.07, 0.06])
    # fuse spark top
    fz = mask(lambda c: (c.set_line_width(9), c.move_to(300, 130), c.curve_to(320, 100, 350, 96, 360, 78), c.stroke()))
    img = paint_shape(img, fz, np.array([0.35, 0.28, 0.2], np.float32), soft=2)
    sp = mask(lambda c: burst(c, 362, 74, 10, 16, 46, 5, 0.25))
    img = glow(img, sp, col, 14, 2.0)
    img = add(img, sp, [1, 1, 1], 1.2)
    finish(img, OUT + 'bomb.png')


# ---------------------------------------------------------------- spikes
def spike_path(c, bx, by, h, w, lean):
    tx, ty = bx + lean, by - h
    c.move_to(bx - w / 2, by)
    c.curve_to(bx - w * .45, by - h * .45, tx - w * .1 - lean * .2, ty + h * .25, tx, ty)
    c.curve_to(tx + w * .05 - lean * .1, ty + h * .3, bx + w * .45, by - h * .4, bx + w / 2, by)
    c.curve_to(bx + w * .2, by + 10, bx - w * .2, by + 10, bx - w / 2, by)
    c.fill()


def spikes():
    col = hexc('#f0dcae')
    img = background(hexc('#c7a86a'), 5, (256, 330), 0.3)
    # ground plane
    gnd = mask(lambda c: (c.rectangle(0, 360, S, S), c.fill()))
    gnd = blur(gnd, 4)
    img = over(img, gnd * .85, [0.05, 0.045, 0.04])
    r = np.random.default_rng(3)
    def cr(c):
        c.set_line_width(5)
        p = jag(60, 450, 470, 360, 12, 14, r); poly(c, p, False); c.stroke()
        c.set_line_width(3)
        for i in range(6):
            x = r.uniform(80, 440); y = 450 - (x - 60) * 90 / 410
            q = jag(x, y, x + r.uniform(-60, 60), y + r.uniform(-20, 40), 4, 8, r); poly(c, q, False); c.stroke()
    ck = mask(cr) * gnd
    img = glow(img, ck, col * np.array([1, .8, .5]), 12, 1.0)
    img = add(img, ck, col, 1.0)
    # spikes back to front
    sp = [(400, 372, 150, 46, 18), (330, 392, 220, 60, 14), (150, 432, 200, 62, -24), (240, 424, 330, 92, 6)]
    for i, (bx, by, h, w, lean) in enumerate(sp):
        m = mask(lambda c: spike_path(c, bx, by, h, w, lean))
        img = drop_shadow(img, m, (12, 6), 10, .7)
        img = glow(img, m, col, 18, 0.35)
        ramp = np.clip(0.55 + (by - YY) / h * 0.7, .45, 1.25)
        img = paint_shape(img, m, col, soft=6, strength=3, dark=.26, ramp=ramp, seed=i)
        # base debris
        db = mask(lambda c: [(c.arc(bx + r.uniform(-w, w), by + r.uniform(-6, 10), r.uniform(4, 10), 0, 7), c.fill()) for _ in range(7)])
        img = paint_shape(img, db, np.array([.3, .26, .2]), soft=2)
    img = sparks(img, col, 256, 330, 200, 16, 7, (1.5, 3))
    finish(img, OUT + 'spikes.png')


# ---------------------------------------------------------------- storm
def storm():
    col = hexc('#6fe0ff')
    img = background(col, 6, (256, 280), 0.35)
    cx, cy = 256, 270
    arms = 5
    def spiral(c, wmul, lenf=1.0):
        for k in range(arms):
            pts = []
            for i in range(60):
                t = i / 59 * lenf
                th = k * 6.283 / arms + t * 4.2
                rr = 20 + t * 200
                pts.append((cx + math.cos(th) * rr, cy + math.sin(th) * rr * 0.62))
            taper(c, pts, 4 * wmul, 34 * wmul, False)
    outer = mask(lambda c: spiral(c, 1.0))
    inner = mask(lambda c: spiral(c, 0.42))
    img = glow(img, outer, col, 30, 1.0)
    img = over(img, outer * .8, col * .5)
    img = over(img, blur(inner, 2), col)
    img = add(img, blur(inner, 4), [1, 1, 1], .5)
    # soul wisps: little ghost heads riding the arms
    r = np.random.default_rng(4)
    def souls(c):
        for k in range(arms):
            t = 0.7 + r.uniform(-.1, .15)
            th = k * 6.283 / arms + t * 4.2
            rr = 20 + t * 200
            x, y = cx + math.cos(th) * rr, cy + math.sin(th) * rr * .62
            c.arc(x, y, 15, 0, 7); c.fill()
    so = mask(souls)
    img = glow(img, so, col, 12, 1.5)
    img = add(img, blur(so, 2), [1, 1, 1], 1.0)
    eye = mask(lambda c: (c.save(), c.translate(cx, cy), c.scale(1, .62), c.arc(0, 0, 40, 0, 7), c.fill(), c.restore()))
    img = glow(img, eye, col, 30, 1.8)
    img = add(img, blur(eye, 8), [1, 1, 1], 1.3)
    finish(img, OUT + 'storm.png')


# ---------------------------------------------------------------- hand
def hand_caps(ox, oy, s, rot, curl=0.35, spread=1.0, arm=True):
    """list of capsules for a skeletal hand pointing up (before rotation)."""
    caps = []
    def P(x, y):
        x, y = x * s, y * s
        ca, sa = math.cos(rot), math.sin(rot)
        return (ox + x * ca - y * sa, oy + x * sa + y * ca)
    if arm:
        caps.append((P(-14, 240), P(-12, 40), 15 * s, 12 * s))
        caps.append((P(16, 240), P(14, 40), 13 * s, 12 * s))
    # carpals
    carp = [(-20, 20), (0, 16), (20, 20), (-10, 0), (12, 0)]
    for (x, y) in carp:
        caps.append((P(x, y), P(x, y - 4), 12 * s, 12 * s))
    fingers = [(-40, -10, -0.55 * spread, 0.9), (-22, -26, -0.2 * spread, 1.05), (0, -30, 0.02, 1.15), (22, -26, 0.2 * spread, 1.05), (40, -14, 0.45 * spread, 0.85)]
    for fi, (x, y, a, ln) in enumerate(fingers):
        segs = [62, 40, 30, 22] if fi > 0 else [46, 36, 26]
        if fi == 0:
            a = -1.0 * spread
        ang = a
        px, py = x, y
        rr = 12.5
        for j, L in enumerate(segs):
            L *= ln
            if j > 0:
                ang += curl * (-1 if a > 0.05 else (1 if a < -0.05 else 0.3)) * (1 if fi else -1)
            nx, ny = px + math.sin(ang) * L, py - math.cos(ang) * L
            caps.append((P(px, py), P(nx, ny), rr * s, (rr - 1.8) * s))
            px, py = nx, ny
            rr -= 2.2
        # claw tip
        ca2 = ang + curl * (-1 if a > 0.05 else (1 if a < -0.05 else 0.3)) * (1 if fi else -1)
        caps.append(('claw', P(px, py), P(px + math.sin(ca2) * 24, py - math.cos(ca2) * 24), (rr + 1) * s))
    return caps


def draw_caps(c, caps):
    for cp in caps:
        if cp[0] == 'claw':
            _, a, b, r = cp
            dx, dy = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dy); nx, ny = -dy / L, dx / L
            poly(c, [(a[0] + nx * r, a[1] + ny * r), b, (a[0] - nx * r, a[1] - ny * r)]); c.fill()
        else:
            a, b, r1, r2 = cp
            capsule(c, a[0], a[1], b[0], b[1], r1, r2)


def raise_():
    col = hexc('#a8f08a')
    img = background(col, 7, (256, 400), 0.45)
    # grave soil
    def soil(c):
        c.move_to(0, 430); c.curve_to(120, 380, 390, 380, S, 430); c.line_to(S, S); c.line_to(0, S); c.close_path(); c.fill()
    sm = mask(soil)
    gl = radial(256, 420, 230)
    img = glow(img, gl, col, 10, 0.5)
    bone = np.array([0.86, 0.85, 0.74], np.float32)
    # small hand back
    for (ox, oy, s, rot, sh) in [(120, 420, 0.6, -0.55, 0.6), (402, 424, 0.56, 0.5, 0.6), (258, 330, 1.0, 0.06, 1.0)]:
        caps = hand_caps(ox, oy, s * 1.45, rot, curl=0.22, spread=1.25)
        m = mask(lambda c: draw_caps(c, caps))
        img = drop_shadow(img, m, (8, 8), 8, .6)
        img = glow(img, m, col, 14, 0.5 * sh)
        img = paint_shape(img, m, bone * sh, soft=4, strength=3.2, dark=.18, ramp=np.clip(1.25 - (YY - 60) / 500, .45, 1.2))
        # rim light from below in green
        rim = m * np.clip(blur(m, 3) < 0.9, 0, 1) * 0
        e = m - cv2.erode(m, np.ones((5, 5), np.uint8))
        img = add(img, e * np.clip((YY - 200) / 250, 0, 1), col, 0.9)
    img = over(img, blur(sm, 2), [0.04, 0.05, 0.03])
    n = noise(20, 3)
    img = add(img, sm * (n > 0.62) * np.clip(1 - np.abs(XX - 256) / 260, 0, 1) * np.clip(1 - (YY - 400) / 120, 0, 1), col, 0.5)
    r = np.random.default_rng(2)
    def crk(c):
        c.set_line_width(4)
        for i in range(7):
            x = 100 + i * 50; y = 420 + r.uniform(0, 30)
            p = jag(x, y, x + r.uniform(-50, 50), y + r.uniform(30, 70), 4, 9, r); poly(c, p, False); c.stroke()
    ck = mask(crk) * sm
    img = glow(img, ck, col, 8, 1.4); img = add(img, ck, col * .5 + .5, 1.0)
    img = sparks(img, col, 256, 330, 200, 18, 3, (1.5, 3.5))
    finish(img, OUT + 'raise.png')



# ---------------------------------------------------------------- cage
def cage():
    col = hexc('#e8dcc0')
    img = background(hexc('#d8c08a'), 8, (256, 300), 0.35)
    cx, cy, rx, ry = 256, 410, 185, 52
    # trapped victim glow
    vic = mask(lambda c: (c.save(), c.translate(256, 300), c.scale(.8, 1.2), c.arc(0, 0, 60, 0, 7), c.fill(), c.restore()))
    img = glow(img, vic, hexc('#e2545a'), 40, 0.5)
    gnd = mask(lambda c: (c.save(), c.translate(cx, cy), c.scale(1, ry / rx), c.arc(0, 0, rx + 30, 0, 7), c.fill(), c.restore()))
    img = over(img, blur(gnd, 8) * .7, [0.03, 0.03, 0.025])
    n = 9
    bars = []
    for i in range(n):
        th = i / n * 6.283 + 0.2
        bx, by = cx + math.cos(th) * rx, cy + math.sin(th) * ry
        tx, ty = cx + math.cos(th) * rx * 0.22, 92 + math.sin(th) * ry * 0.3
        c1 = (cx + math.cos(th) * rx * 1.25, by - 150)
        c2 = (cx + math.cos(th) * rx * 0.85, ty + 20)
        bars.append((math.sin(th), bez((bx, by), c1, c2, (tx, ty), 50)))
    bars.sort(key=lambda b: b[0])
    for depth, pts in bars:
        front = depth > 0
        m = mask(lambda c: taper(c, pts, 36 if front else 26, 6))
        k = 1.0 if front else 0.5
        if front:
            img = drop_shadow(img, m, (8, 6), 8, .6)
        img = glow(img, m, col, 14, 0.3 * k)
        img = paint_shape(img, m, col * k, soft=4, strength=3, dark=.22, light=(-0.8, -0.4), ramp=np.clip(1.25 - (YY - 100) / 520, .55, 1.2))
        # base burst debris
    r = np.random.default_rng(5)
    deb = mask(lambda c: [(c.arc(cx + math.cos(t) * rx * r.uniform(.9, 1.15), cy + math.sin(t) * ry * r.uniform(.9, 1.2), r.uniform(4, 9), 0, 7), c.fill()) for t in r.uniform(0, 6.28, 30)])
    img = paint_shape(img, deb, col * .6, soft=2)
    img = sparks(img, col, 256, 260, 200, 14, 2, (1.5, 3))
    finish(img, OUT + 'cage.png')


# ---------------------------------------------------------------- nova
def nova():
    col = hexc('#9fd84a')
    img = background(col, 9, (256, 256), 0.4)
    cx, cy = 256, 260
    d = np.sqrt((XX - cx) ** 2 + (YY - cy) ** 2)
    ang = np.arctan2(YY - cy, XX - cx)
    n = noise(28, 4)
    sp = np.abs(np.sin(ang * 11 + n * 4)) ** 3
    ring_out = 170 + 30 * n + 26 * sp
    ring_in = 128 + 10 * n
    ring = np.clip((ring_out - d) / 4, 0, 1) * np.clip((d - ring_in) / 18, 0, 1)
    inner = np.clip((d - ring_in + 50) / 60, 0, 1) * np.clip((ring_out - d) / 6, 0, 1)
    img = add(img, inner * 0.25, col, 1)
    img = glow(img, ring, col, 26, 1.0)
    shading = np.clip((ring_out - d) / 40, 0, 1)
    img = over(img, ring, col * (0.45 + 0.6 * shading)[..., None])
    bright = ring * np.clip(1 - np.abs(d - (ring_in + 22)) / 16, 0, 1)
    img = add(img, blur(bright, 2), col * .6 + .5, 0.9)
    # bubbles / droplets flung outward
    r = np.random.default_rng(3)
    def drops(c):
        for i in range(26):
            a = r.uniform(0, 6.28); rr = r.uniform(195, 235); s2 = r.uniform(5, 12)
            x, y = cx + math.cos(a) * rr, cy + math.sin(a) * rr
            taper(c, [(x - math.cos(a) * s2 * 3 * t, y - math.sin(a) * s2 * 3 * t) for t in np.linspace(0, 1, 8)], s2 * 1.6, 0)
    dm = mask(drops)
    img = glow(img, dm, col, 8, 0.8)
    img = paint_shape(img, dm, col, soft=2, strength=3)
    # caster: hooded silhouette in centre
    def hood(c):
        c.move_to(256, 200); c.curve_to(290, 202, 300, 250, 304, 300); c.curve_to(280, 312, 232, 312, 208, 300)
        c.curve_to(212, 250, 222, 202, 256, 200); c.fill()
    hm = mask(hood)
    img = glow(img, hm, col, 20, 0.6)
    img = over(img, hm, [0.02, 0.025, 0.015])
    ey = mask(lambda c: [(c.arc(x, 238, 4.5, 0, 7), c.fill()) for x in (246, 266)])
    img = glow(img, ey, col, 6, 2); img = add(img, ey, [1, 1, 1], 1)
    finish(img, OUT + 'nova.png')


# ---------------------------------------------------------------- siphon
def siphon():
    col = hexc('#e2545a')
    img = background(col, 10, (200, 330), 0.35)
    # victim soul orb bottom-left
    ox, oy = 150, 380
    # threads to fingertips
    caps = hand_caps(350, 150, 1.25, math.radians(200), curl=0.25, spread=1.1, arm=True)
    tips = [cp[2] for cp in caps if cp[0] == 'claw']
    def threads(c, w):
        r = np.random.default_rng(1)
        for (tx, ty) in tips:
            for j in range(2):
                p = bez((ox + r.uniform(-20, 20), oy + r.uniform(-20, 20)), (ox + 60 + r.uniform(-40, 40), oy - 160 + r.uniform(-40, 40)),
                        (tx - 120 + r.uniform(-40, 40), ty + 40 + r.uniform(-30, 30)), (tx, ty), 50)
                taper(c, p, w, w * .35)
    th = mask(lambda c: threads(c, 9))
    thc = mask(lambda c: threads(c, 3))
    img = glow(img, th, col, 16, 1.0)
    img = over(img, th * .9, col * .9)
    img = add(img, thc, col * .4 + .6, 0.9)
    orb = mask(lambda c: (c.arc(ox, oy, 46, 0, 7), c.fill()))
    img = glow(img, orb, col, 40, 1.6)
    img = over(img, blur(orb, 3), col)
    img = add(img, blur(orb, 10) * radial(ox, oy, 60), [1, .9, .9], 1.4)
    m = mask(lambda c: draw_caps(c, caps))
    img = drop_shadow(img, m, (10, 12), 10, .8)
    bone = np.array([0.62, 0.56, 0.52], np.float32)
    img = paint_shape(img, m, bone, soft=4, strength=3.2, dark=.15, light=(-0.4, -0.9))
    e = m - cv2.erode(m, np.ones((5, 5), np.uint8))
    rim = np.clip(1 - np.sqrt((XX - ox) ** 2 + (YY - oy) ** 2) / 380, 0, 1)
    img = add(img, e * rim, col, 1.6)
    img = sparks(img, col, 230, 300, 140, 18, 5, (1.5, 3.5))
    finish(img, OUT + 'siphon.png')


# ---------------------------------------------------------------- wail
def wail():
    col = hexc('#cfe8ff')
    img = background(hexc('#8fb6e8'), 11, (256, 250), 0.35)
    # sound arcs
    def arcs(c, w):
        for i, rr in enumerate((150, 200, 250)):
            c.set_line_width(w * (1 - i * .2))
            c.arc(180, 300, rr, math.radians(-50), math.radians(50)); c.stroke()
    am = mask(lambda c: arcs(c, 12))
    img = glow(img, am, col, 14, 0.9)
    img = add(img, am, col, 0.6)
    # ghost head with flowing tail
    def ghost(c):
        c.move_to(190, 82)
        c.curve_to(290, 80, 300, 190, 290, 270)
        c.curve_to(280, 340, 300, 400, 250, 470)
        c.curve_to(240, 420, 220, 430, 200, 470)
        c.curve_to(190, 420, 160, 440, 130, 466)
        c.curve_to(120, 380, 80, 300, 86, 200)
        c.curve_to(90, 120, 130, 84, 190, 82)
        c.fill()
    gm = mask(ghost)
    ramp = np.clip(1.25 - (YY - 120) / 380, 0, 1.2)
    img = glow(img, gm, col, 30, 0.8)
    img = over(img, gm * np.clip(ramp, 0.0, 0.85) * (0.7 + 0.4 * noise(20, 3)), col * np.array([.7, .8, 1.0]))
    img = add(img, blur(gm, 12) * gm * ramp, [1, 1, 1], 0.35)
    def holes(c):
        for sx, rot in ((-1, .4), (1, -.4)):
            c.save(); c.translate(188 + sx * 46, 180); c.rotate(rot); c.scale(1, .7); c.arc(0, 0, 34, 0, 7); c.fill(); c.restore()
        c.save(); c.translate(190, 300); c.scale(.6, 1.45); c.arc(0, 0, 52, 0, 7); c.fill(); c.restore()
    hm = blur(mask(holes), 2)
    img = over(img, hm * gm, [0.02, 0.03, 0.06])
    pp = mask(lambda c: [(c.arc(x, 184, 6, 0, 7), c.fill()) for x in (146, 230)])
    img = glow(img, pp, col, 8, 2.0); img = add(img, pp, [1, 1, 1], 1.0)
    img = vignette(img, 0.2)
    finish(img, OUT + 'wail.png')


# ---------------------------------------------------------------- mark
def mark():
    col = hexc('#b58cff')
    img = background(col, 12, (256, 256), 0.3)
    cx, cy = 256, 256
    def sig(c, w):
        c.set_line_width(w)
        c.arc(cx, cy, 170, 0, 7); c.stroke()
        c.arc(cx, cy, 135, 0, 7); c.stroke()
        pts = [(cx + math.cos(math.radians(90 + k * 120)) * 135, cy + math.sin(math.radians(90 + k * 120)) * 135) for k in range(3)]
        pts = [(x, 2 * cy - y) for x, y in pts]
        poly(c, [(x, 2 * cy - y) for x, y in pts]); c.stroke()
        # eye
        c.move_to(cx - 62, cy + 4); c.curve_to(cx - 25, cy - 40, cx + 25, cy - 40, cx + 62, cy + 4)
        c.curve_to(cx + 25, cy + 44, cx - 25, cy + 44, cx - 62, cy + 4); c.stroke()
        # runes between circles
        for k in range(12):
            a = k / 12 * 6.283 + .26
            r0, r1 = 141, 164
            x0, y0 = cx + math.cos(a) * r0, cy + math.sin(a) * r0
            x1, y1 = cx + math.cos(a) * r1, cy + math.sin(a) * r1
            c.move_to(x0, y0); c.line_to(x1, y1)
            if k % 2:
                a2 = a + .06
                c.line_to(cx + math.cos(a2) * (r0 + 8), cy + math.sin(a2) * (r0 + 8))
            c.stroke()
    t = mask(lambda c: sig(c, 11))
    th = mask(lambda c: sig(c, 3.5))
    pup = mask(lambda c: (c.arc(cx, cy + 4, 15, 0, 7), c.fill()))
    # branded skin scorch
    sc = blur(t, 10)
    img = over(img, np.clip(sc * 1.5, 0, .8), [0.03, 0.01, 0.03])
    img = glow(img, t, col, 30, 1.2)
    img = glow(img, t, col, 8, 0.9)
    img = over(img, t, col * 1.05)
    img = add(img, th, [1, 1, 1], 0.9)
    img = glow(img, pup, col, 12, 2); img = add(img, pup, [1, 1, 1], 1.2)
    img = sparks(img, col, 256, 256, 220, 20, 7, (1.5, 3))
    finish(img, OUT + 'mark.png')


# ---------------------------------------------------------------- colossus
def colossus():
    col = hexc('#f0dcae')
    img = background(hexc('#c9a35e'), 13, (256, 230), 0.18)
    bone = col * 0.92
    caps = []
    # legs
    caps += [((205, 380), (190, 470), 26, 24), ((307, 380), (322, 470), 26, 24)]
    # spine/pelvis
    caps += [((256, 200), (256, 380), 18, 18), ((205, 372), (307, 372), 26, 26)]
    # arms (huge, hanging, slightly out)
    caps += [((150, 175), (110, 300), 34, 30), ((110, 300), (100, 410), 30, 26), ((362, 175), (402, 300), 34, 30), ((402, 300), (412, 410), 30, 26)]
    def body(c):
        for a, b, r1, r2 in caps:
            capsule(c, a[0], a[1], b[0], b[1], r1, r2)
        # ribcage
        c.save(); c.translate(256, 262); c.scale(1.0, 1.1); c.arc(0, 0, 92, 0, 7); c.fill(); c.restore()
        # fists
        for x in (100, 412):
            c.arc(x, 430, 46, 0, 7); c.fill()
        # shoulders
        for x in (148, 364):
            c.arc(x, 170, 58, 0, 7); c.fill()
        # head small, low between shoulders
        c.save(); c.translate(256, 132); c.scale(.85, 1.0); c.arc(0, 0, 44, 0, 7); c.fill(); c.restore()
        c.rectangle(232, 140, 48, 40); c.fill()
        for sx in (-1, 1):
            for (dx, dy, h, w) in ((40, -10, 90, 26), (10, -40, 70, 22), (70, 20, 60, 20)):
                bx, by = 256 + sx * (92 + dx), 170 + dy
                ang = math.radians(-90 + sx * (30 + dx * .5))
                poly(c, [(bx + math.cos(ang + 1.57) * w / 2, by + math.sin(ang + 1.57) * w / 2), (bx + math.cos(ang) * h, by + math.sin(ang) * h),
                         (bx - math.cos(ang + 1.57) * w / 2, by - math.sin(ang + 1.57) * w / 2)]); c.fill()
    m = mask(body)
    img = drop_shadow(img, m, (12, 14), 14, .85)
    img = glow(img, m, col, 26, 0.4)
    img = paint_shape(img, m, bone, soft=5, strength=4.2, dark=.12, ramp=np.clip(1.3 - (YY - 80) / 460, .4, 1.25))
    # rib gaps (dark grooves)
    def ribs(c):
        c.set_line_width(9)
        for i, y in enumerate((222, 256, 290, 322)):
            w = 70 - i * 4
            c.move_to(256 - w, y); c.curve_to(256 - w * .5, y - 16, 256 - 16, y - 12, 256 - 16, y - 4); c.stroke()
            c.move_to(256 + w, y); c.curve_to(256 + w * .5, y - 16, 256 + 16, y - 12, 256 + 16, y - 4); c.stroke()
        # knuckles split
        c.set_line_width(5)
        for x in (100, 412):
            for k in (-12, 12):
                c.move_to(x + k, 404); c.line_to(x + k, 432); c.stroke()
    rb = mask(ribs) * m
    img = over(img, rb, [0.06, 0.04, 0.03])
    # chest soul core glowing between ribs
    core = mask(lambda c: (c.arc(256, 262, 26, 0, 7), c.fill()))
    gcol = hexc('#ffcf7a')
    img = glow(img, core, gcol, 30, 1.0)
    img = add(img, blur(core, 6), gcol * .6 + .4, 1.0)
    # eyes
    ey = mask(lambda c: [(c.save(), c.translate(x, 132), c.scale(1, .7), c.arc(0, 0, 11, 0, 7), c.fill(), c.restore()) for x in (238, 274)])
    img = over(img, blur(ey, 1) * 1.0, [0.02, 0.01, 0])
    eg = mask(lambda c: [(c.arc(x, 133, 5, 0, 7), c.fill()) for x in (238, 274)])
    img = glow(img, eg, gcol, 8, 2.5); img = add(img, eg, [1, 1, 1], 1)
    finish(img, OUT + 'colossus.png')


# ---------------------------------------------------------------- totem
def totem():
    col = hexc('#86f2d6')
    img = background(col, 14, (256, 160), 0.35)
    def stone(c):
        c.move_to(140, 450); c.line_to(150, 230)
        c.curve_to(150, 120, 362, 120, 362, 230)
        c.line_to(372, 450); c.close_path(); c.fill()
    sm = mask(stone)
    # chip off a corner
    chip = mask(lambda c: (poly(c, [(362, 236), (330, 228), (346, 270), (366, 262)]), c.fill()))
    sm = np.clip(sm - chip, 0, 1)
    def mound(c):
        c.move_to(40, 470); c.curve_to(150, 420, 360, 420, 472, 470); c.line_to(472, 490); c.line_to(40, 490); c.close_path(); c.fill()
    img = drop_shadow(img, sm, (14, 8), 14, .8)
    stonec = np.array([0.48, 0.5, 0.48], np.float32)
    img = paint_shape(img, sm, stonec, soft=6, strength=3.0, dark=.25, tex=0.35, ramp=np.clip(1.2 - (YY - 140) / 420, .5, 1.2))
    # moss / tint
    img = over(img, sm * (noise(30, 9) > .7) * .35, [0.16, 0.22, 0.14])
    r = np.random.default_rng(6)
    def crack(c):
        c.set_line_width(5)
        p = jag(246, 160, 270, 440, 9, 16, r); poly(c, p, False); c.stroke()
        c.set_line_width(3)
        p = jag(262, 330, 330, 380, 4, 8, r); poly(c, p, False); c.stroke()
    ck = mask(crack) * sm
    img = over(img, ck, [0.02, 0.03, 0.03])
    img = add(img, blur(ck, 3) * sm * .5, col, 0.6)
    # eye holes
    eyes = [(214, 236), (298, 236)]
    em = mask(lambda c: [(c.save(), c.translate(x, y), c.rotate(.3 if x < 256 else -.3), c.scale(1, .75), c.arc(0, 0, 25, 0, 7), c.fill(), c.restore()) for x, y in eyes])
    img = over(img, em, [0.0, 0.02, 0.02])
    # flames rising out of eyes
    ts = []
    for (x, y) in eyes:
        for k in range(5):
            o = (k - 2)
            ts.append((x + o * 7, y + 6, x + o * 26 + r.uniform(-15, 15) + (x - 256) * .3, y - 190 - r.uniform(0, 50) + abs(o) * 35, 46 - abs(o) * 8, r.uniform(-.25, .25)))
    img = fire(img, col, ts, 0.5, 7)
    img = glow(img, em, col, 14, 1.2)
    img = add(img, blur(em, 4) * radial(0, 0, 1) * 0 + blur(mask(lambda c: [(c.arc(x, y, 12, 0, 7), c.fill()) for x, y in eyes]), 4), [1, 1, 1], 0.6)
    img = over(img, blur(mask(mound), 3), [0.05, 0.05, 0.045])
    img = sparks(img, col, 256, 120, 130, 16, 8, (1.5, 3))
    finish(img, OUT + 'totem.png')


if __name__ == '__main__':
    fns = sys.argv[1:] or ['bolt', 'spear', 'arc', 'bomb', 'spikes', 'storm', 'raise_', 'cage', 'nova', 'siphon', 'wail', 'mark', 'colossus', 'totem']
    for f in fns:
        globals()[f]()
        print('ok', f)
