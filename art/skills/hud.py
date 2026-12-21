import sys, math, numpy as np
sys.path.insert(0, '/home/claude/v3/art/skills')
from lib import *
from icons import taper, tongue, bez, sparks, capsule
OUT = '/home/claude/v3/art/skills/'
RO, RI = 250, 220  # outer rim radius, inner content radius
D = np.sqrt((XX - 256) ** 2 + (YY - 256) ** 2)


def finish_round(img, name):
    img = bloom(img)
    d = D / RI
    img = img * (1 - 0.6 * np.clip(d, 0, 1) ** 3)[..., None]
    img = tonemap(img)
    img = img + rng.normal(0, 0.02, (S, S)).astype(np.float32)[..., None]
    rim = np.clip(RO - D + .5, 0, 1) * np.clip(D - RI + .5, 0, 1)
    # inner shadow
    sh = np.clip((RI + 24 - D) / 24, 0, 1)
    img = img * (1 - 0.8 * (1 - sh) * (D < RI))[..., None]
    metal = np.array([0.30, 0.28, 0.26], np.float32)
    col = shade(rim, metal, light=(-0.7, -0.7), soft=4, strength=3.0, tex=0.35, seed=5, dark=.25, spec=.3)
    col *= (0.75 + 0.35 * noise(30, 5))[..., None]
    img = img * (1 - rim[..., None]) + col * rim[..., None]
    # studs
    st = mask(lambda c: [(c.arc(256 + math.cos(a) * 235, 256 + math.sin(a) * 235, 6, 0, 7), c.fill()) for a in np.linspace(0, 6.283, 9)[:-1] + .39])
    img = img * (1 - st[..., None]) + shade(st, np.array([.55, .48, .38]), soft=2, strength=4, spec=.6) * st[..., None]
    hl = np.clip(1 - np.abs(D - (RI + 1.5)) / 1.5, 0, 1)
    img = add(img, hl, [.55, .45, .3], .35)
    a = np.clip(RO - D + .5, 0, 1)
    img = np.clip(img, 0, 1)
    rgba = np.dstack([img[..., ::-1], a]) * 255
    out = cv2.resize(rgba.astype(np.uint8), (256, 256), interpolation=cv2.INTER_AREA)
    cv2.imwrite(OUT + name + '.png', out)


def flask(colh, name):
    col = hexc(colh)
    img = background(col, 30 + len(name), (256, 300), 0.3)
    def bottle(c):
        c.arc(256, 310, 112, 0, 7); c.fill()
        c.rectangle(222, 130, 68, 110); c.fill()
        c.save(); c.translate(256, 132); c.scale(1, .4); c.arc(0, 0, 46, 0, 7); c.restore(); c.fill()
    bm = mask(bottle)
    img = drop_shadow(img, bm, (8, 12), 10, .8)
    img = over(img, bm * .55, col * .08 + .03)  # dark glass
    liq = bm * mask(lambda c: (c.rectangle(0, 262, S, S), c.fill())) * mask(lambda c: (c.arc(256, 310, 104, 0, 7), c.fill()))
    n = noise(26, 2)
    img = glow(img, liq, col, 30, 0.9)
    lc = col * (0.3 + 0.5 * np.clip(1 - (YY - 262) / 170, 0, 1) + 0.15 * n)[..., None]
    img = img * (1 - liq[..., None]) + lc * liq[..., None]
    img = add(img, liq * radial(256, 320, 90) ** 1.5, col * .7 + .3, 0.5)
    surf = mask(lambda c: (c.save(), c.translate(256, 263), c.scale(1, .16), c.arc(0, 0, 100, 0, 7), c.restore(), c.fill()))
    img = add(img, surf, col * .5 + .5, 0.8)
    # bubbles
    r = np.random.default_rng(3)
    bb = mask(lambda c: [(c.arc(r.uniform(190, 320), r.uniform(280, 390), r.uniform(3, 8), 0, 7), c.fill()) for _ in range(9)])
    img = add(img, bb * liq, [1, 1, 1], 0.6)
    # glass rim light + highlight
    e = bm - cv2.erode(bm, np.ones((7, 7), np.uint8))
    img = add(img, e, col * .4 + .4, 0.7)
    hl = mask(lambda c: (c.set_line_width(14), c.arc(256, 310, 86, math.radians(195), math.radians(250)), c.stroke()))
    img = add(img, blur(hl, 2), [1, 1, 1], 0.7)
    img = add(img, mask(lambda c: (c.rectangle(232, 150, 10, 70), c.fill())), [1, 1, 1], 0.35)
    # cork
    ck = mask(lambda c: (c.move_to(228, 140), c.line_to(284, 140), c.line_to(280, 96), c.curve_to(270, 88, 242, 88, 232, 96), c.close_path(), c.fill()))
    img = paint_shape(img, ck, np.array([.5, .34, .2]), soft=3, strength=3, tex=.4)
    # leather tie
    tie = mask(lambda c: (c.rectangle(218, 150, 76, 14), c.fill()))
    img = paint_shape(img, tie, np.array([.28, .18, .1]), soft=2, strength=3)
    finish_round(img, name)


def dash():
    col = hexc('#7ff0d8')
    img = background(col, 41, (280, 256), 0.3)
    r = np.random.default_rng(4)
    sl = mask(lambda c: [taper(c, [(x, y), (x - L, y)], r.uniform(3, 7), 0, False) for x, y, L in [(r.uniform(200, 420), r.uniform(120, 400), r.uniform(80, 200)) for _ in range(16)]])
    img = add(img, sl, col, 0.45)
    for i, (ox, k) in enumerate(((150, .25), (220, .5), (300, 1.0))):
        def chev(c):
                        c.move_to(ox - 60, 150); c.line_to(ox + 40, 256); c.line_to(ox - 60, 362); c.line_to(ox - 10, 362); c.line_to(ox + 90, 256); c.line_to(ox - 10, 150); c.close_path(); c.fill()
        m = mask(chev)
        img = glow(img, m, col, 20, 0.8 * k)
        img = over(img, m * k, col * (0.6 + 0.5 * k))
        if k == 1.0:
            img = add(img, m - cv2.erode(m, np.ones((5, 5), np.uint8)), [1, 1, 1], 0.6)
    finish_round(img, 'hud_dash')


def portal():
    col = hexc('#6fa8ff')
    img = background(col, 42, (256, 256), 0.35)
    cx, cy = 256, 256
    rim = mask(lambda c: (c.save(), c.translate(cx, cy), c.scale(.72, 1), c.arc(0, 0, 160, 0, 7), c.restore(), c.fill()))
    img = glow(img, rim, col, 30, 1.0)
    img = over(img, rim, col * .12)
    def spiral(c, wm):
        for k in range(4):
            pts = []
            for i in range(60):
                t = i / 59; th = k * 1.5708 + t * 5.0; rr = 10 + t * 150
                pts.append((cx + math.cos(th) * rr * .72, cy + math.sin(th) * rr))
            taper(c, pts, 4 * wm, 30 * wm, False)
    o = mask(lambda c: spiral(c, 1)) * rim
    i2 = mask(lambda c: spiral(c, .4)) * rim
    img = over(img, o * .8, col * .7)
    img = add(img, blur(i2, 2), col * .5 + .6, 0.9)
    e = rim - cv2.erode(rim, np.ones((9, 9), np.uint8))
    img = add(img, blur(e, 2), col * .5 + .6, 1.3)
    img = add(img, blur(mask(lambda c: (c.arc(cx, cy, 24, 0, 7), c.fill())), 10), [1, 1, 1], 1.2)
    img = sparks(img, col, cx, cy, 190, 18, 5, (1.5, 3.5))
    finish_round(img, 'hud_portal')


def pause():
    col = hexc('#f0dcae')
    img = background(hexc('#bfa37a'), 43, (256, 256), 0.25)
    m = mask(lambda c: (capsule(c, 200, 150, 200, 362, 22, 22), capsule(c, 312, 150, 312, 362, 22, 22),
                        [(c.arc(x + dx, y, 20, 0, 7), c.fill()) for x in (200, 312) for y in (150, 362) for dx in (-14, 14)]))
    img = drop_shadow(img, m, (8, 10), 8, .8)
    img = glow(img, m, col, 20, 0.4)
    img = paint_shape(img, m, col, soft=5, strength=3.2, dark=.22, ramp=np.clip(1.2 - (YY - 140) / 400, .5, 1.2))
    finish_round(img, 'hud_pause')


def empty():
    img = background(np.array([.5, .5, .55]), 44, (256, 256), 0.08)
    img *= .7
    sock = mask(lambda c: (c.arc(256, 256, 120, 0, 7), c.fill()))
    ring = np.clip(130 - D, 0, 1) * np.clip(D - 108, 0, 1)
    img = img * (1 - 0.6 * blur(sock, 14) * sock)[..., None]
    img = over(img, sock * np.clip((D - 60) / 60, 0, 1) * .6, [0.0, 0, 0])
    img = paint_shape(img, ring, np.array([.3, .28, .26]), soft=3, strength=-3.0, dark=.3)
    # inner bevel: dark top, light bottom (recessed)
    inner = np.clip(1 - np.abs(D - 106) / 3, 0, 1)
    img = add(img, inner * np.clip((YY - 256) / 120, 0, 1), [.5, .45, .4], .4)
    img = add(img, blur(mask(lambda c: (c.arc(220, 220, 10, 0, 7), c.fill())), 6), [.6, .65, .7], .3)
    finish_round(img, 'hud_skill_empty')


if __name__ == '__main__':
    flask('#e2333f', 'hud_life'); flask('#3f7dff', 'hud_mana'); dash(); portal(); pause(); empty(); print('ok')
