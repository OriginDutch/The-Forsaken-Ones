import sys, math, numpy as np
sys.path.insert(0, '/home/claude/v3/art/skills')
from lib import *
from icons import taper, tongue, bez, sparks
OUT = '/home/claude/v3/art/skills/'
SUP = dict(fork='#7fd6a0', chain='#7db4ff', echo='#c79bff', volley='#ffd166', burst='#ff8a5c', heavy='#d96a6a', haste='#9be36b',
           burn='#ff9b3d', chill='#9fe3ff', leech='#e2545a', thrift='#8fb8c9', mleech='#5c8dff', wide='#d7c7a0', pull='#b58cff', linger='#8fd0c0', pierce='#e0c890')
CX, CY, R = 256, 262, 190


def drop(c, x, y, s):
    c.move_to(x, y - 70 * s); c.curve_to(x + 20 * s, y - 30 * s, x + 50 * s, y, x + 50 * s, y + 25 * s)
    c.curve_to(x + 50 * s, y + 55 * s, x - 50 * s, y + 55 * s, x - 50 * s, y + 25 * s)
    c.curve_to(x - 50 * s, y, x - 20 * s, y - 30 * s, x, y - 70 * s); c.fill()


def arrowhead(c, x, y, ang, s=1):
    ca, sa = math.cos(ang), math.sin(ang)
    P = lambda u, v: (x + u * ca - v * sa, y + u * sa + v * ca)
    poly(c, [P(30 * s, 0), P(-12 * s, 20 * s), P(-4 * s, 0), P(-12 * s, -20 * s)]); c.fill()


def emblem(k, c):
    x, y = CX, CY
    c.set_line_width(14)
    if k == 'fork':
        c.move_to(x, y + 75); c.line_to(x, y + 10); c.line_to(x - 42, y - 40); c.move_to(x, y + 10); c.line_to(x + 42, y - 40); c.stroke()
        arrowhead(c, x - 46, y - 46, math.radians(-130), 1.2); arrowhead(c, x + 46, y - 46, math.radians(-50), 1.2)
    elif k == 'chain':
        for (dx, dy, rot) in ((-26, 22, -0.75), (26, -22, -0.75)):
            c.save(); c.translate(x + dx, y + dy); c.rotate(rot); c.scale(1.6, 1); c.arc(0, 0, 26, 0, 7); c.restore(); c.stroke()
    elif k == 'echo':
        c.arc(x - 18, y, 46, 0, 7); c.stroke(); c.set_line_width(9); c.arc(x + 22, y, 46, 0, 7); c.stroke()
    elif k == 'volley':
        c.set_line_width(8)
        for o in (-38, 0, 38):
            c.move_to(x - 45 + o * .7, y + 55 + o * .7); c.line_to(x + 30 + o * .7, y - 20 + o * .7); c.stroke()
            arrowhead(c, x + 34 + o * .7, y - 24 + o * .7, math.radians(-45), 0.9)
    elif k == 'burst':
        c.arc(x, y, 30, 0, 7); c.fill()
        for i in range(10):
            a = i / 10 * 6.283
            L = 78 if i % 2 else 60
            poly(c, [(x + math.cos(a - .14) * 34, y + math.sin(a - .14) * 34), (x + math.cos(a) * L, y + math.sin(a) * L), (x + math.cos(a + .14) * 34, y + math.sin(a + .14) * 34)]); c.fill()
    elif k == 'heavy':
        for i in range(4):
            c.save(); c.translate(x - 39 + i * 26, y - 22); c.scale(1, 1.25); c.arc(0, 0, 14, 0, 7); c.restore(); c.fill()
        c.rectangle(x - 54, y - 26, 108, 60); c.fill()
        c.arc(x - 30, y + 34, 24, 0, 7); c.fill(); c.arc(x + 30, y + 34, 24, 0, 7); c.fill()
        c.rectangle(x - 34, y + 34, 68, 40); c.fill()
    elif k == 'haste':
        for i in range(5):
            a = math.radians(-150 + i * 22)
            L = 95 - i * 10
            p = bez((x + 40, y + 40), (x + 40 + math.cos(a) * L * .4, y + 40 + math.sin(a) * L * .4 - 10), (x + 40 + math.cos(a) * L * .8, y + 40 + math.sin(a) * L * .8 - 10), (x + 40 + math.cos(a) * L * 1.2, y + 40 + math.sin(a) * L * 1.2), 20)
            taper(c, p, 30, 4)
    elif k == 'burn':
        tongue(c, x, y + 66, x + 6, y - 80, 100, 0.08); tongue(c, x - 26, y + 60, x - 50, y - 20, 50, -0.1); tongue(c, x + 26, y + 60, x + 52, y - 10, 46, 0.1)
    elif k == 'chill':
        c.set_line_width(11)
        for i in range(3):
            a = i * math.pi / 3 + math.pi / 2
            c.move_to(x + math.cos(a) * 76, y + math.sin(a) * 76); c.line_to(x - math.cos(a) * 76, y - math.sin(a) * 76)
        c.stroke(); c.set_line_width(8)
        for i in range(6):
            a = i * math.pi / 3 + math.pi / 2
            for d in (46,):
                bx, by = x + math.cos(a) * d, y + math.sin(a) * d
                for s2 in (-1, 1):
                    c.move_to(bx, by); c.line_to(bx + math.cos(a + s2 * .8) * 22, by + math.sin(a + s2 * .8) * 22)
        c.stroke()
    elif k in ('leech', 'mleech'):
        drop(c, x, y + 4, 1.05)
    elif k == 'thrift':
        c.arc(x, y, 64, 0, 7); c.fill()
    elif k == 'wide':
        c.set_line_width(10)
        for rr in (22, 48, 74):
            c.arc(x, y, rr, 0, 7); c.stroke()
    elif k == 'linger':
        c.rectangle(x - 52, y - 82, 104, 12); c.fill(); c.rectangle(x - 52, y + 70, 104, 12); c.fill()
        c.set_line_width(9)
        c.move_to(x - 40, y - 70); c.curve_to(x - 40, y - 20, x - 8, y - 10, x - 6, y); c.curve_to(x - 8, y + 10, x - 40, y + 20, x - 40, y + 70)
        c.move_to(x + 40, y - 70); c.curve_to(x + 40, y - 20, x + 8, y - 10, x + 6, y); c.curve_to(x + 8, y + 10, x + 40, y + 20, x + 40, y + 70)
        c.stroke()
        poly(c, [(x - 28, y - 56), (x + 28, y - 56), (x, y - 14)]); c.fill()
        poly(c, [(x, y + 34), (x + 32, y + 66), (x - 32, y + 66)]); c.fill()
    elif k == 'pierce':
        c.set_line_width(11); c.save(); c.translate(x + 6, y); c.scale(.42, 1); c.arc(0, 0, 66, 0, 7); c.restore(); c.stroke()
        c.set_line_width(10); c.move_to(x - 90, y); c.line_to(x + 66, y); c.stroke()
        arrowhead(c, x + 72, y, 0, 1.4)
        c.set_line_width(5)
        for o in (0, 14):
            c.move_to(x - 88 + o, y); c.line_to(x - 102 + o, y - 16); c.move_to(x - 88 + o, y); c.line_to(x - 102 + o, y + 16)
        c.stroke()
    elif k == 'pull':
        pts = []
        for i in range(80):
            t = i / 79; th = t * 9.5; rr = 6 + t * 72
            pts.append((x + math.cos(th) * rr, y + math.sin(th) * rr))
        taper(c, pts, 4, 18, False)


def emblem_cut(k, c):
    """dark details cut into the emblem"""
    x, y = CX, CY
    if k == 'thrift':
        c.set_line_width(6); c.arc(x, y, 48, 0, 7); c.stroke()
        c.set_line_width(8); poly(c, [(x, y - 26), (x + 22, y), (x, y + 26), (x - 22, y)]); c.stroke()
    elif k == 'leech':
        poly(c, [(x - 22, y + 6), (x - 8, y + 6), (x - 15, y + 40)]); c.fill(); poly(c, [(x + 8, y + 6), (x + 22, y + 6), (x + 15, y + 40)]); c.fill()
    elif k == 'heavy':
        c.set_line_width(4)
        for i in range(1, 4):
            c.move_to(x - 52 + i * 26, y - 30); c.line_to(x - 52 + i * 26, y + 6)
        c.stroke()


def gem(k):
    col = hexc(SUP[k])
    img = background(col, 20 + len(k), (CX, CY), 0.18)
    n = 6
    P = [(CX + math.cos(math.radians(-90 + i * 60)) * R * (1.0 if i % 3 == 0 else 0.92), CY + math.sin(math.radians(-90 + i * 60)) * R) for i in range(n)]
    Q = [(CX + (px - CX) * .56, CY + (py - CY) * .56) for px, py in P]
    whole = mask(lambda c: (poly(c, P), c.fill()))
    img = drop_shadow(img, whole, (10, 14), 14, .9)
    img = glow(img, whole, col, 30, 0.35)
    lx, ly = -0.55, -0.83
    nz = noise(18, 3)
    for i in range(n):
        j = (i + 1) % n
        fm = mask(lambda c: (poly(c, [P[i], P[j], Q[j], Q[i]]), c.fill()))
        mx = (P[i][0] + P[j][0]) / 2 - CX; my = (P[i][1] + P[j][1]) / 2 - CY
        d = math.hypot(mx, my); b = (mx * lx + my * ly) / d
        t = 0.55 + 0.45 * b
        fc = col * (0.06 + 0.62 * t ** 1.6)
        layer = np.zeros_like(img) + fc
        layer *= (0.85 + 0.3 * nz)[..., None]
        # inner gradient toward table
        img = img * (1 - fm[..., None]) + layer * fm[..., None]
    tm = mask(lambda c: (poly(c, Q), c.fill()))
    tb = col * 0.45
    tl = np.zeros_like(img) + tb
    g = np.clip(1.2 - np.sqrt((XX - CX + 40) ** 2 + (YY - CY + 50) ** 2) / 160, 0, 1)
    tl = tl * (0.35 + 0.75 * g)[..., None]
    img = img * (1 - tm[..., None]) + tl * tm[..., None]
    # facet edges
    def edges(c):
        c.set_line_width(2.5)
        for i in range(n):
            c.move_to(*P[i]); c.line_to(*Q[i])
        poly(c, Q); c.stroke()
    img = add(img, mask(edges) * whole, col * .5 + .5, 0.25)
    hl = mask(lambda c: (c.set_line_width(5), c.move_to(*P[4]), c.line_to(*P[5]), c.line_to(*P[0]), c.stroke(), c.set_line_width(3), c.move_to(*Q[5]), c.line_to(*P[5]), c.stroke()))
    img = glow(img, hl, [1, 1, 1], 4, 0.6); img = add(img, hl, [1, 1, 1], 0.8)
    def rim(c):
        c.set_line_width(5); poly(c, P); c.stroke()
    img = over(img, mask(rim), col * .2)
    # emblem
    em = mask(lambda c: emblem(k, c))
    cut = mask(lambda c: emblem_cut(k, c))
    em = np.clip(em - cut, 0, 1)
    img = over(img, blur(em, 6) * .8, col * .1)
    img = glow(img, em, col * .5 + .5, 8, 0.8)
    img = over(img, em, np.array([1, 1, 1]) * .35 + col * .75)
    img = add(img, em * np.clip(1 - (YY - CY + 80) / 200, 0, 1), [1, 1, 1], 0.3)
    # sparkle
    spk = mask(lambda c: (c.move_to(CX - 85, CY - 120), c.line_to(CX - 78, CY - 98), c.line_to(CX - 56, CY - 91), c.line_to(CX - 78, CY - 84), c.line_to(CX - 85, CY - 62), c.line_to(CX - 92, CY - 84), c.line_to(CX - 114, CY - 91), c.line_to(CX - 92, CY - 98), c.close_path(), c.fill()))
    img = glow(img, spk, [1, 1, 1], 8, 1.4); img = add(img, spk, [1, 1, 1], 1.6)
    finish(img, OUT + 'sup_' + k + '.png')


if __name__ == '__main__':
    for k in (sys.argv[1:] or SUP):
        gem(k); print('ok', k)
