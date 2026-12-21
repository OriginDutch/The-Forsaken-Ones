import math, numpy as np, cv2, cairocffi as cairo

S = 512
rng = np.random.default_rng(7)


def hexc(h):
    h = h.lstrip('#')
    return np.array([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)], np.float32)


def mask(fn, aa=True):
    surf = cairo.ImageSurface(cairo.FORMAT_A8, S, S)
    ctx = cairo.Context(surf)
    ctx.set_source_rgba(0, 0, 0, 1)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_line_join(cairo.LINE_JOIN_ROUND)
    fn(ctx)
    surf.flush()
    st = surf.get_stride()
    a = np.frombuffer(surf.get_data(), np.uint8).reshape(S, st)[:, :S].astype(np.float32) / 255
    return a.copy()


def blur(a, sig):
    if sig <= 0:
        return a
    if sig > 6:
        f = 4
        small = cv2.resize(a, (S // f, S // f), interpolation=cv2.INTER_AREA)
        small = cv2.GaussianBlur(small, (0, 0), sig / f)
        return cv2.resize(small, (S, S), interpolation=cv2.INTER_CUBIC)
    return cv2.GaussianBlur(a, (0, 0), sig)


def noise(scale, seed=None, octaves=4):
    r = np.random.default_rng(seed) if seed is not None else rng
    out = np.zeros((S, S), np.float32)
    amp, tot = 1.0, 0
    s = scale
    for _ in range(octaves):
        n = max(2, int(S / s))
        sm = r.random((n, n)).astype(np.float32)
        out += amp * cv2.resize(sm, (S, S), interpolation=cv2.INTER_CUBIC)
        tot += amp
        amp *= 0.5
        s /= 2
    out /= tot
    out = (out - out.min()) / (out.max() - out.min() + 1e-6)
    return out


def over(img, a, col):
    a = np.clip(a, 0, 1)[..., None]
    col = np.asarray(col, np.float32)
    return img * (1 - a) + col * a


def add(img, a, col, k=1.0):
    return img + np.clip(a, 0, None)[..., None] * np.asarray(col, np.float32) * k


def glow(img, a, col, sig, k=1.0):
    return add(img, blur(a, sig), col, k)


YY, XX = np.mgrid[0:S, 0:S].astype(np.float32)


def radial(cx, cy, r):
    d = np.sqrt((XX - cx) ** 2 + (YY - cy) ** 2) / r
    return np.clip(1 - d, 0, 1)


def shade(a, base, light=(-0.6, -0.8), soft=6, strength=2.2, tex=0.18, seed=1, dark=0.35, spec=0.5, ramp=None):
    """Return an RGB layer for shape a: embossed, textured."""
    h = blur(a, soft)
    gx = cv2.Sobel(h, cv2.CV_32F, 1, 0, ksize=3)
    gy = cv2.Sobel(h, cv2.CV_32F, 0, 1, ksize=3)
    lx, ly = light
    l = -(gx * lx + gy * ly) * strength
    l = np.clip(l, -1, 1)
    n = noise(24, seed) * 2 - 1
    base = np.asarray(base, np.float32)
    shadecol = base * dark
    t = np.clip(0.62 + 0.5 * l + tex * n, 0, 1.4)
    if ramp is not None:
        t = t * ramp
    col = shadecol[None, None] + (base - shadecol)[None, None] * t[..., None]
    col += np.clip(l - 0.35, 0, 1)[..., None] * spec
    return col


def paint_shape(img, a, base, **kw):
    col = shade(a, base, **kw)
    return img * (1 - a[..., None]) + col * a[..., None]


def drop_shadow(img, a, off=(8, 10), sig=10, k=0.75):
    M = np.float32([[1, 0, off[0]], [0, 1, off[1]]])
    sh = cv2.warpAffine(a, M, (S, S))
    sh = blur(sh, sig)
    return img * (1 - k * np.clip(sh, 0, 1)[..., None])


def background(col, seed=0, centre=(256, 256), glowk=0.35):
    col = hexc(col) if isinstance(col, str) else col
    n1 = noise(90, seed)
    n2 = noise(18, seed + 11)
    base = 0.035 + 0.06 * n1 + 0.025 * n2
    img = np.stack([base] * 3, -1).astype(np.float32)
    img *= np.array([0.95, 0.92, 1.0], np.float32)
    # tint with colour
    img += (base[..., None] * 0.6) * col[None, None]
    # brushy streaks
    st = cv2.resize(rng.random((S // 8, 4)).astype(np.float32), (S, S), interpolation=cv2.INTER_CUBIC)
    st = cv2.warpAffine(st, cv2.getRotationMatrix2D((256, 256), 35, 1.4), (S, S), borderMode=cv2.BORDER_REFLECT)
    img += (st[..., None] - 0.5) * 0.03
    # centre glow
    g = radial(centre[0], centre[1], 330) ** 2.2
    img += g[..., None] * col[None, None] * glowk
    return img


def vignette(img, k=0.75):
    d = np.sqrt((XX - 256) ** 2 + (YY - 256) ** 2) / 362
    v = 1 - k * np.clip(d, 0, 1) ** 2.4
    return img * v[..., None]


def bloom(img, thr=0.75, sig=14, k=0.55):
    lum = img.max(-1)
    b = np.clip(img * (np.clip(lum - thr, 0, None) / (lum + 1e-4))[..., None] * 2.5, 0, 3)
    b = np.stack([blur(b[..., i], sig) for i in range(3)], -1)
    return img + b * k


def tonemap(img):
    # soft shoulder so glows go to white instead of clipping colour
    return 1 - np.exp(-img * 1.35)


FRAME_W = 26


def frame(img, seed=5):
    W = FRAME_W
    fm = np.zeros((S, S), np.float32)
    fm[:W, :] = 1; fm[-W:, :] = 1; fm[:, :W] = 1; fm[:, -W:] = 1
    # corner plates
    def corners(c):
        for (x, y) in [(0, 0), (S, 0), (0, S), (S, S)]:
            c.move_to(x, y)
            sx = 1 if x == 0 else -1
            sy = 1 if y == 0 else -1
            c.line_to(x + sx * 70, y)
            c.line_to(x + sx * 44, y + sy * 44)
            c.line_to(x, y + sy * 70)
            c.close_path()
        c.fill()
    cm = mask(corners)
    fm = np.maximum(fm, cm)
    # inner shadow on content
    inner = 1 - fm
    sh = blur(fm, 9) * inner
    img = img * (1 - 0.85 * np.clip(sh * 1.6, 0, 1))[..., None]
    n = noise(30, seed)
    scratch = noise(4, seed + 3, octaves=2)
    metal = np.array([0.30, 0.28, 0.26], np.float32)
    col = shade(fm, metal, light=(-0.7, -0.7), soft=3, strength=3.0, tex=0.35, seed=seed, dark=0.25, spec=0.25)
    col *= (0.75 + 0.35 * n)[..., None]
    col += ((scratch > 0.9) * 0.08)[..., None]
    # edge highlight lines
    def bev(c):
        c.set_line_width(2)
        c.rectangle(W - 1, W - 1, S - 2 * W + 2, S - 2 * W + 2)
        c.stroke()
    bl = mask(bev)
    img = img * (1 - fm[..., None]) + col * fm[..., None]
    img = add(img, bl, [0.55, 0.45, 0.3], 0.35)
    def outer(c):
        c.set_line_width(3)
        c.rectangle(1.5, 1.5, S - 3, S - 3)
        c.stroke()
    img = over(img, mask(outer), [0.02, 0.02, 0.02])
    # rivets
    def riv(c):
        for (x, y) in [(22, 22), (S - 22, 22), (22, S - 22), (S - 22, S - 22)]:
            c.arc(x, y, 7, 0, 2 * math.pi); c.fill()
    rm = mask(riv)
    rc = shade(rm, np.array([0.55, 0.48, 0.38], np.float32), soft=2, strength=4, tex=0.1, spec=0.6)
    img = img * (1 - rm[..., None]) + rc * rm[..., None]
    return img


def finish(img, path, col=None, grain=0.025):
    img = bloom(img)
    img = vignette(img, 0.55)
    img = tonemap(img)
    g = rng.normal(0, grain, (S, S)).astype(np.float32)
    img = img + g[..., None]
    img = frame(img)
    img = np.clip(img, 0, 1)
    out = (img[..., ::-1] * 255).astype(np.uint8)
    out = cv2.resize(out, (256, 256), interpolation=cv2.INTER_AREA)
    cv2.imwrite(path, out)


# ---- path helpers ----
def poly(c, pts, close=True):
    c.move_to(*pts[0])
    for p in pts[1:]:
        c.line_to(*p)
    if close:
        c.close_path()


def capsule(c, x1, y1, x2, y2, r1, r2=None):
    """tapered bone segment with knobbed ends"""
    r2 = r1 if r2 is None else r2
    ang = math.atan2(y2 - y1, x2 - x1)
    nx, ny = -math.sin(ang), math.cos(ang)
    c.move_to(x1 + nx * r1 * .75, y1 + ny * r1 * .75)
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    rm = (r1 + r2) / 2 * 0.55
    c.curve_to(mx + nx * rm, my + ny * rm, mx + nx * rm, my + ny * rm, x2 + nx * r2 * .75, y2 + ny * r2 * .75)
    c.line_to(x2 - nx * r2 * .75, y2 - ny * r2 * .75)
    c.curve_to(mx - nx * rm, my - ny * rm, mx - nx * rm, my - ny * rm, x1 - nx * r1 * .75, y1 - ny * r1 * .75)
    c.close_path(); c.fill()
    c.arc(x1, y1, r1, 0, 2 * math.pi); c.fill()
    c.arc(x2, y2, r2, 0, 2 * math.pi); c.fill()


def jag(x1, y1, x2, y2, n, amp, r):
    pts = [(x1, y1)]
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy)
    nx, ny = -dy / L, dx / L
    for i in range(1, n):
        t = i / n
        o = (r.random() * 2 - 1) * amp
        pts.append((x1 + dx * t + nx * o, y1 + dy * t + ny * o))
    pts.append((x2, y2))
    return pts
