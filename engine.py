"""Mesin render 2.5D: dunia 3D (kamera perspektif, lantai grid, gedung, benda 3D) + karakter 2D."""
import math, os, random
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
S = float(os.environ.get("SS", "1.5"))      # supersampling (anti-alias). 1.0 = cepat, 2.0 = paling halus
HY = 0.42                                   # posisi horizon (fraksi tinggi layar)
INK = (.07, .08, .17)
WHITE = (1, 1, 1)
SKIN, HAIR, PANTS, SHOE = (1, .82, .64), (.17, .11, .1), (.2, .26, .5), (.96, .96, .98)

def clamp(x, a=0., b=1.): return a if x < a else b if x > b else x
def lerp(a, b, t): return a + (b - a) * t
def ease(t): t = clamp(t); return t * t * (3 - 2 * t)
def eout(t): t = clamp(t); return 1 - (1 - t) ** 3
def back(t):
    t = clamp(t); c = 1.70158
    return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2
def sh(c, k): return tuple(clamp(v * k) for v in c)
def mixc(a, b, t): return tuple(lerp(x, y, t) for x, y in zip(a, b))

THEMES = {
 "dusk": dict(sky=((.14, .09, .34), (1, .52, .42)), floor=((.2, .12, .34), (.45, .24, .52)), grid=(1, .72, .85), bld=(.3, .17, .45), sun=(1, .86, .55)),
 "teal": dict(sky=((.02, .08, .2), (.1, .55, .62)), floor=((.03, .14, .26), (.06, .34, .44)), grid=(.35, 1, .9), bld=(.05, .26, .42), sun=(.6, 1, .92)),
 "day":  dict(sky=((.3, .7, 1), (.88, .97, 1)), floor=((.4, .78, .42), (.72, .93, .62)), grid=(1, 1, 1), bld=(.55, .78, .95), sun=(1, .96, .65)),
 "red":  dict(sky=((.1, .02, .09), (.68, .1, .2)), floor=((.12, .03, .1), (.34, .06, .16)), grid=(1, .35, .45), bld=(.27, .05, .15), sun=(1, .35, .3)),
 "safe": dict(sky=((.04, .16, .24), (.25, .78, .55)), floor=((.04, .2, .22), (.1, .42, .36)), grid=(.7, 1, .8), bld=(.08, .35, .38), sun=(.8, 1, .7)),
}

@lru_cache(None)
def font(sz):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/dejavu/DejaVuSans-Bold.ttf", "DejaVuSans-Bold.ttf"):
        try: return ImageFont.truetype(p, sz)
        except OSError: pass
    return ImageFont.load_default(sz)

class Cv:
    """Kanvas dengan koordinat logis 1080x1920 (otomatis diskalakan oleh S)."""
    def __init__(s, im=None, copy=True):
        s.im = (im.copy() if copy else im) if im is not None else Image.new("RGB", (int(W * S), int(H * S)))
        s.d = ImageDraw.Draw(s.im, "RGBA")
    def c(s, col, a=1): return (int(col[0] * 255), int(col[1] * 255), int(col[2] * 255), int(clamp(a) * 255))
    def xy(s, pts): return [(p[0] * S, p[1] * S) for p in pts]
    def poly(s, pts, fill, lw=0, a=1, line=INK):
        xy = s.xy(pts); s.d.polygon(xy, fill=s.c(fill, a))
        if lw: s.d.line(xy + [xy[0]], fill=s.c(line, a), width=max(1, round(lw * S)), joint="curve")
    def pline(s, pts, wd, col, a=1):
        if len(pts) > 1: s.d.line(s.xy(pts), fill=s.c(col, a), width=max(1, round(wd * S)), joint="curve")
    def line(s, pts, wd, col, a=1):
        xy = s.xy(pts); w = max(1, round(wd * S)); c = s.c(col, a)
        s.d.line(xy, fill=c, width=w, joint="curve"); r = w / 2
        for x, y in xy: s.d.ellipse((x - r, y - r, x + r, y + r), fill=c)
    def ellipse(s, x, y, rx, ry, fill=None, line=None, lw=2, a=1):
        rx, ry = abs(rx), abs(ry)
        s.d.ellipse(((x - rx) * S, (y - ry) * S, (x + rx) * S, (y + ry) * S),
                    fill=s.c(fill, a) if fill else None, outline=s.c(line, a) if line else None, width=max(1, round(lw * S)))
    def circle(s, x, y, r, fill=None, line=None, lw=2, a=1): s.ellipse(x, y, r, r, fill, line, lw, a)
    def rect(s, x0, y0, x1, y1, fill, a=1, r=0):
        x0, x1 = min(x0, x1), max(x0, x1); y0, y1 = min(y0, y1), max(y0, y1)
        r = min(r, (x1 - x0) / 2, (y1 - y0) / 2)
        if r > 0: s.d.rounded_rectangle((x0 * S, y0 * S, x1 * S, y1 * S), r * S, fill=s.c(fill, a))
        else: s.d.rectangle((x0 * S, y0 * S, x1 * S, y1 * S), fill=s.c(fill, a))
    def text(s, t, x, y, size, fill=WHITE, lw=0, col=INK, a=1, anchor="mm"):
        if size < 6: return
        s.d.text((x * S, y * S), t, font=font(int(size * S)), fill=s.c(fill, a), anchor=anchor,
                 stroke_width=round(lw * S), stroke_fill=s.c(col, a))
    def glow(s, x, y, r, col, a=.5):
        for i in range(8): s.circle(x, y, r * (1 - i / 9), fill=col, a=a / 8)

class Cam:
    def __init__(s, x=0., y=1.3, z=-2.4, yaw=0., f=1250.): s.x, s.y, s.z, s.yaw, s.f = x, y, z, yaw, f
    def p(s, x, y, z):
        dx, dy, dz = x - s.x, y - s.y, z - s.z
        c, n = math.cos(s.yaw), math.sin(s.yaw)
        rx, rz = c * dx - n * dz, n * dx + c * dz
        if rz < .1: return None
        k = s.f / rz
        return (W / 2 + rx * k, H * HY - dy * k, k, rz)

@lru_cache(None)
def bg_image(name):
    th = THEMES[name]; w, h = int(W * S), int(H * S); hy = int(HY * h)
    t = np.linspace(0, 1, hy)[:, None, None] ** 1.4
    sky = np.array(th["sky"][0]) + (np.array(th["sky"][1]) - np.array(th["sky"][0])) * t
    t = np.linspace(0, 1, h - hy)[:, None, None]
    flr = np.array(th["floor"][1]) + (np.array(th["floor"][0]) - np.array(th["floor"][1])) * t
    arr = np.concatenate([sky, flr], 0)
    arr = np.broadcast_to(arr, (h, w, 3))
    cv = Cv(Image.fromarray((arr * 255).astype(np.uint8)), copy=False)
    cv.glow(W * .5, H * HY - 120, 330, th["sun"], .55); cv.circle(W * .5, H * HY - 120, 120, fill=th["sun"], a=.9)
    return cv.im

_r = random.Random(7)
CITY = sorted([(_r.choice((-1, 1)) * _r.uniform(2.6, 13), _r.uniform(5, 38), _r.uniform(.9, 2.2), _r.uniform(1, 7), _r.uniform(.9, 2.2)) for _ in range(22)], key=lambda b: -b[1])
PARTS = [(_r.uniform(-5, 5), _r.uniform(.1, 4), _r.uniform(.5, 14), _r.uniform(.03, .09), _r.uniform(.05, .25)) for _ in range(34)]

def backdrop(name, cam, t):
    th = THEMES[name]; cv = Cv(bg_image(name)); g = th["grid"]
    x0 = math.floor(cam.x)
    for ix in range(x0 - 13, x0 + 14):
        pts = [cam.p(ix, 0, cam.z + .6 + (j / 9) ** 2 * 46) for j in range(10)]
        cv.pline([q[:2] for q in pts if q], 1.6, g, .38)
    z0 = math.ceil(cam.z + 1)
    for iz in range(z0, z0 + 46):
        pts = [cam.p(cam.x + (j - 6) * 2.3, 0, iz) for j in range(13)]
        cv.pline([q[:2] for q in pts if q], 1.6, g, .38)
    hy = H * HY
    for i in range(14): cv.rect(0, hy, W, hy + (i + 1) * 17, th["sky"][1], .1)          # kabut horizon
    for (x, z, w, h, d) in CITY:
        q = cam.p(x, 0, z)
        if q: box(cv, cam, x, 0, z, w, h, d, mixc(th["bld"], th["sky"][1], clamp(q[3] / 42)), lw=1.5)
    for (x, y, z, r, v) in PARTS:
        q = cam.p(x + math.sin(t * .6 + z) * .2, (y + t * v) % 4.2, z)
        if q: cv.circle(q[0], q[1], r * q[2], fill=WHITE, a=.2)
    return cv

L = (-.5, .75, -.43)
def runs(vis, pts):
    cur = []
    for i, v in enumerate(vis):
        if v and pts[i] and pts[i + 1]:
            if not cur: cur = [pts[i][:2]]
            cur.append(pts[i + 1][:2])
        elif cur: yield cur; cur = []
    if cur: yield cur

def cyl(cv, cam, x, y, z, r, h, col, rot=0., n=12, stripe=0, a=1., mark=False, lw=None):
    g = cam.p(x, y + h / 2, z)
    if not g: return
    lw = lw if lw is not None else clamp(g[2] * .008, 1.4, 5)
    ang = [rot + 2 * math.pi * i / n for i in range(n + 1)]
    pb = [cam.p(x + r * math.cos(t), y, z + r * math.sin(t)) for t in ang]
    pt = [cam.p(x + r * math.cos(t), y + h, z + r * math.sin(t)) for t in ang]
    vis = []
    for i in range(n):
        am = (ang[i] + ang[i + 1]) / 2; nx, nz = math.cos(am), math.sin(am)
        v = (cam.x - (x + r * nx)) * nx + (cam.z - (z + r * nz)) * nz > 0; vis.append(v)
        if not v or not (pb[i] and pb[i + 1] and pt[i] and pt[i + 1]): continue
        k = .62 + .55 * max(0, nx * L[0] + nz * L[2])
        if stripe and i % 2: k *= .84
        cv.poly([pb[i][:2], pb[i + 1][:2], pt[i + 1][:2], pt[i][:2]], sh(col, k), 0, a)
    for i in range(n):
        if vis[i] != vis[i - 1] and pb[i] and pt[i]: cv.pline([pb[i][:2], pt[i][:2]], lw, INK, a)
    for ln in runs(vis, pb): cv.pline(ln, lw, INK, a)
    if cam.y > y + h and all(pt[:n]):
        cv.poly([q[:2] for q in pt[:n]], sh(col, 1.18), lw, a)
        if mark: cv.pline([(g2 := cam.p(x, y + h, z))[:2], pt[0][:2]], lw * 1.6, sh(col, .55), a)
    else:
        for ln in runs(vis, pt): cv.pline(ln, lw, INK, a)

def sphere(cv, cam, x, y, z, r, col, a=1.):
    g = cam.p(x, y, z)
    if not g: return
    R = r * g[2]
    cv.circle(g[0], g[1], R, sh(col, .68), INK, max(1.5, R * .05), a)
    cv.circle(g[0] - R * .14, g[1] - R * .14, R * .8, sh(col, 1.0), a=a)
    cv.circle(g[0] - R * .3, g[1] - R * .3, R * .42, sh(col, 1.25), a=a * .95)

def box(cv, cam, x, y, z, w, h, d, col, ry=0., a=1., lw=None):
    c, s = math.cos(ry), math.sin(ry)
    def P(i, j, k):
        lx, lz = i * w / 2, k * d / 2
        return cam.p(x + c * lx + s * lz, y + j * h, z - s * lx + c * lz)
    F = [((0, 1, 0), [(-1, 1, -1), (1, 1, -1), (1, 1, 1), (-1, 1, 1)]),
         ((0, 0, -1), [(-1, 0, -1), (1, 0, -1), (1, 1, -1), (-1, 1, -1)]),
         ((0, 0, 1), [(-1, 0, 1), (1, 0, 1), (1, 1, 1), (-1, 1, 1)]),
         ((-1, 0, 0), [(-1, 0, -1), (-1, 0, 1), (-1, 1, 1), (-1, 1, -1)]),
         ((1, 0, 0), [(1, 0, -1), (1, 0, 1), (1, 1, 1), (1, 1, -1)])]
    g = cam.p(x, y + h / 2, z)
    if not g: return
    lw = lw if lw is not None else clamp(g[2] * .008, 1.4, 5)
    for n, cs in F:
        nx, ny, nz = c * n[0] + s * n[2], n[1], -s * n[0] + c * n[2]
        cx = x + c * n[0] * w / 2 + s * n[2] * d / 2; cy = y + h / 2 + ny * h / 2; cz = z - s * n[0] * w / 2 + c * n[2] * d / 2
        if (cam.x - cx) * nx + (cam.y - cy) * ny + (cam.z - cz) * nz <= 0: continue
        pts = [P(*q) for q in cs]
        if None in pts: continue
        cv.poly([q[:2] for q in pts], sh(col, .6 + .55 * max(0, nx * L[0] + ny * L[1] + nz * L[2])), lw, a)

# ---------- karakter 2D ----------
def chain(cv, pts, wd, col, ol):
    cv.line(pts, wd + ol * 2, INK); cv.line(pts, wd, col)

def char(cv, cam, x, z, pose=None, sc=1., shirt=(1, .58, .2), y=0.):
    P = dict(bob=0, lean=0, A=(10, 10), B=(10, 10), walk=0, eyes="n", mouth=.2, brow=0, blink=0, look=(0, 0))
    P.update(pose or {})
    g = cam.p(x, y, z)
    if not g: return None
    sx, sy, k, rz = g; u = k * sc
    px = lambda lx, ly: (sx + lx * u, sy - ly * u)
    ol = clamp(u * .028, 2, 7); bob = P["bob"] * .03; ln = P["lean"] * .06
    cv.ellipse(sx, sy, .38 * u, .1 * u, fill=(0, 0, 0), a=.28)
    for s_, ph in ((1, 0), (-1, math.pi)):
        off = math.sin(P["walk"] + ph) * .16 if P["walk"] else 0
        lift = max(0, math.cos(P["walk"] + ph)) * .08 if P["walk"] else 0
        hip, foot = px(s_ * .09 + ln * .3, .66 + bob), px(s_ * .12 + off, lift)
        chain(cv, [hip, foot], .1 * u, PANTS, ol)
        cv.ellipse(foot[0] + s_ * .02 * u, foot[1], .09 * u, .045 * u, SHOE, INK, ol * .8)
    chain(cv, [px(ln * .5, .66 + bob), px(ln, .9 + bob)], .35 * u, shirt, ol)
    hands = {}
    for s_, key in ((1, "A"), (-1, "B")):
        a1, a2 = P[key]; r1, r2 = math.radians(a1), math.radians(a1 + a2)
        sh_ = (ln + s_ * .15, .9 + bob)
        e = (sh_[0] + s_ * .27 * math.sin(r1), sh_[1] - .27 * math.cos(r1))
        h_ = (e[0] + s_ * .25 * math.sin(r2), e[1] - .25 * math.cos(r2))
        chain(cv, [px(*sh_), px(*e), px(*h_)], .09 * u, shirt, ol)
        hp = px(*h_); cv.circle(hp[0], hp[1], .065 * u, SKIN, INK, ol * .8); hands[key] = h_
    hx, hy = px(ln * 2, 1.3 + bob); R = .27 * u
    cv.circle(hx, hy, R, SKIN, INK, ol)
    ang = [math.pi * 1.03 + i * math.pi * .94 / 14 for i in range(15)]
    up = [(hx + R * math.cos(a), hy + R * math.sin(a)) for a in ang]
    lo = [(hx + R * .98 * math.cos(a), hy - R * .3 + R * .08 * math.sin(a * 7)) for a in reversed(ang)]
    cv.poly(up + lo, HAIR); cv.poly([(hx - .06 * u, hy - R * .95), (hx + .03 * u, hy - R * 1.28), (hx + .1 * u, hy - R * .93)], HAIR)
    cv.circle(hx, hy, R, None, INK, ol)
    ey = hy - .02 * u
    for s_ in (-1, 1):
        ex = hx + s_ * .105 * u; mode = "blink" if P["blink"] else P["eyes"]
        if mode == "happy": cv.pline([(ex + .055 * u * i / 3, ey - .03 * u * (1 - (i / 3) ** 2)) for i in range(-3, 4)], ol * .9, INK)
        elif mode == "blink": cv.pline([(ex - .05 * u, ey), (ex + .05 * u, ey)], ol, INK)
        else:
            r = .062 * u * (1.25 if mode == "wide" else 1)
            cv.circle(ex, ey, r, WHITE, INK, ol * .7)
            cv.circle(ex + P["look"][0] * .02 * u, ey + P["look"][1] * .02 * u, r * (.4 if mode == "wide" else .55), INK)
        by = ey - .095 * u - P["brow"] * .04 * u
        cv.pline([(ex - .05 * u, by + s_ * P["brow"] * -.01 * u), (ex + .05 * u, by - s_ * P["brow"] * -.01 * u)], ol, INK)
        cv.ellipse(hx + s_ * .17 * u, hy + .06 * u, .045 * u, .028 * u, (1, .45, .5), a=.4)
    mx, my = hx, hy + .12 * u
    if P["mouth"] < .2: cv.pline([(mx + .07 * u * i / 3, my - .01 * u + .03 * u * (1 - (i / 3) ** 2)) for i in range(-3, 4)], ol, INK)
    else: cv.ellipse(mx, my, .05 * u * (1 + .2 * P["mouth"]), (.02 + .06 * P["mouth"]) * u, (.55, .1, .18), INK, ol * .8)
    return dict(P=px, W=lambda lx, ly: (x + lx * sc, y + ly * sc), head=(hx, hy), u=u, hands=hands, rz=rz)

# ---------- ikon & teks ----------
def pop(cv, txt, y, age, size=96, col=WHITE, lw=12, x=W / 2):
    if age < 0: return
    sc = back(age / .35); cv.text(txt, x, y, size * sc, col, lw * sc, INK, clamp(age / .1))
def arc(cx, cy, rx, ry, a0, a1, n=28): return [(cx + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
def arrowhead(cv, pts, col, sz):
    (x0, y0), (x1, y1) = pts[-2], pts[-1]; a = math.atan2(y1 - y0, x1 - x0)
    tri = [(x1 + math.cos(a) * sz, y1 + math.sin(a) * sz), (x1 + math.cos(a + 2.5) * sz, y1 + math.sin(a + 2.5) * sz), (x1 + math.cos(a - 2.5) * sz, y1 + math.sin(a - 2.5) * sz)]
    cv.poly(tri, col, 5)
def curved_arrow(cv, cx, cy, rx, ry, cw, col, a=1., wd=22):
    pts = arc(cx, cy, rx, ry, 25, 155) if cw else arc(cx, cy, rx, ry, 155, 25)
    cv.line(pts, wd + 10, INK, a); cv.line(pts, wd, col, a); arrowhead(cv, pts, col, wd * 1.5)
def check(cv, x, y, s, col=(.3, .9, .4), a=1.):
    p = [(x - .5 * s, y), (x - .15 * s, y + .4 * s), (x + .55 * s, y - .45 * s)]
    cv.line(p, .3 * s, INK, a); cv.line(p, .2 * s, col, a)
def cross(cv, x, y, s, col=(.95, .25, .3), a=1.):
    for p in ([(x - .45 * s, y - .45 * s), (x + .45 * s, y + .45 * s)], [(x + .45 * s, y - .45 * s), (x - .45 * s, y + .45 * s)]):
        cv.line(p, .3 * s, INK, a); cv.line(p, .2 * s, col, a)
def star(cv, x, y, r, col, a=1.):
    cv.poly([(x + (r if i % 2 == 0 else r * .25) * math.cos(i * math.pi / 4), y + (r if i % 2 == 0 else r * .25) * math.sin(i * math.pi / 4)) for i in range(8)], col, 0, a)
def shield(cv, x, y, s, col, a=1.):
    cv.poly([(x - .5 * s, y - .55 * s), (x, y - .72 * s), (x + .5 * s, y - .55 * s), (x + .5 * s, y + .05 * s), (x + .3 * s, y + .42 * s), (x, y + .72 * s), (x - .3 * s, y + .42 * s), (x - .5 * s, y + .05 * s)], col, 8, a)
def flame(cv, x, y, s, t):
    j = lambda i: 1 + .12 * math.sin(t * 17 + i * 2)
    for sc, col in ((1, (1, .42, .1)), (.62, (1, .85, .25))):
        q = [(0, -1.05 * j(0)), (.3, -.45), (.52, .1), (.42, .62), (0, .85), (-.42, .62), (-.52, .1), (-.28, -.5)]
        cv.poly([(x + a * s * sc * j(i), y + b * s * sc) for i, (a, b) in enumerate(q)], col, 5 if sc == 1 else 0)
