"""Naskah + koreografi visual. Tiap SHOT = beberapa kalimat narasi + fungsi gambar + sound effect."""
import math
from engine import *

ORANGE, GREEN, RED, YELLOW, BLUE, PINK = (1, .58, .2), (.35, .88, .42), (.96, .27, .32), (1, .83, .2), (.3, .66, 1), (1, .5, .75)
METAL = (.8, .82, .88); WOOD = (.72, .5, .3)

class Tm:
    """Pembantu waktu satu shot. t = detik sejak shot mulai, ls = [(mulai, durasi)] tiap kalimat."""
    def __init__(s, t, dur, ls): s.t, s.dur, s.ls = max(0., t), dur, ls
    def f(s, i): st, ln = s.ls[i]; return clamp((s.t - st) / ln)
    def lt(s, i): return s.t - s.ls[i][0]
    def on(s, i=None): return any(st <= s.t <= st + ln for st, ln in (s.ls if i is None else [s.ls[i]]))
    def p(s): return clamp(s.t / s.dur)

def talk(T): return abs(math.sin(T.t * 13)) * .8 + .15 if T.on() else .05
def blink(t): return 1 if (t % 3.1) < .12 else 0
def shake(t, a): return math.sin(t * 91) * a, math.cos(t * 77) * a

# ---------- benda 3D ----------
def o_bottle(cv, cam, x, y, z, s=1., rot=0.):
    cyl(cv, cam, x, y, z, .085 * s, .24 * s, BLUE, a=.96); cyl(cv, cam, x, y + .24 * s, z, .06 * s, .05 * s, BLUE)
    cyl(cv, cam, x, y + .29 * s, z, .042 * s, .03 * s, BLUE); cyl(cv, cam, x, y + .32 * s, z, .052 * s, .04 * s, YELLOW, rot, stripe=1, mark=True)
def o_bolt(cv, cam, x, y, z, s=1., rot=0.):
    cyl(cv, cam, x, y, z, .03 * s, .22 * s, METAL, n=10); ph = (rot / (2 * math.pi)) % 1
    for j in range(6): cyl(cv, cam, x, y + (j + ph) / 6 * .2 * s, z, .036 * s, .014 * s, sh(METAL, .75), n=10, lw=1)
    cyl(cv, cam, x, y + .22 * s, z, .06 * s, .05 * s, sh(METAL, .95), rot, n=6, mark=True)
def o_faucet(cv, cam, x, y, z, s=1., rot=0.):
    cyl(cv, cam, x, y, z, .05 * s, .08 * s, (.6, .65, .75)); cyl(cv, cam, x, y + .08 * s, z, .026 * s, .1 * s, METAL)
    cyl(cv, cam, x, y + .18 * s, z, .058 * s, .035 * s, RED, rot, n=6, mark=True)
def o_bulb(cv, cam, x, y, z, s=1., rot=0.):
    cyl(cv, cam, x, y, z, .032 * s, .06 * s, METAL, rot, stripe=1); sphere(cv, cam, x, y + .13 * s, z, .07 * s, (1, .93, .55))
def o_jar(cv, cam, x, y, z, s=1., rot=0.):
    cyl(cv, cam, x, y, z, .075 * s, .15 * s, PINK, a=.95); cyl(cv, cam, x, y + .15 * s, z, .08 * s, .035 * s, YELLOW, rot, stripe=1, mark=True)

def hook_cam(p): return Cam(-.2 + .35 * ease(p), 1.3, -3.0 + .7 * ease(p), .03 * math.sin(p * 4))
def hero_pose(T, **kw):
    d = dict(bob=math.sin(T.t * 4), mouth=talk(T), blink=blink(T.t)); d.update(kw); return d

# ================= SHOT 1: HOOK =================
def hook(T):
    t = T.t; cam = hook_cam(T.p()); cv = backdrop("dusk", cam, t)
    rot = 7 * ease(T.f(0)); wave = 160 + 18 * math.sin(t * 5)
    q = T.f(1) if T.t > T.ls[1][0] else 0
    j = char(cv, cam, 0, 0, hero_pose(T, A=(20, 130), B=(wave, 10) if T.t < T.ls[1][0] else (40, 100), eyes="wide" if q else "n", brow=q * 1.2,
             look=(0, 0)), .85)
    hx, hy = j["W"](.4, .86)
    o_bottle(cv, cam, hx, hy - .26, -.12, 1.9, rot)
    if T.ls[1][0] < T.t < T.ls[2][0]:
        for i, (qx, qy, qs) in enumerate(((-.95, 1.55, 1), (.95, 1.75, .8), (-.55, 2.0, .7), (.6, 2.15, 1.1), (0, 2.4, .9))):
            ag = T.lt(1) - i * .16
            if ag > 0:
                g = cam.p(qx, qy + .05 * math.sin(t * 3 + i), 1.2)
                cv.text("?", g[0], g[1], 190 * qs * back(ag / .4), (1, .9, .4), 14, INK)
    pop(cv, "KENAPA KE KIRI?", 300, T.lt(1) - .2, 104, YELLOW)
    pop(cv, "KIRI", 520, T.lt(2) - .1, 120, ORANGE, x=W * .27); pop(cv, "KANAN", 520, T.lt(2) + .9, 120, GREEN, x=W * .73)
    return cv
def hook_fx(ls):
    return [(0, "whoosh", .7), (ls[0][0] + .1, "ratchet", .55), (ls[0][0] + ls[0][1] - .3, "tick", .8), (ls[1][0] + .2, "scratch", .45),
            (ls[1][0] + .3, "pop", .8), (ls[2][0] + .1, "pop", .7), (ls[2][0] + 1.0, "pop", .7), (ls[2][0] + ls[2][1] * .6, "riser", .4)]

# ================= SHOT 2: DAFTAR BENDA =================
OBJ = [o_bottle, o_bolt, o_faucet, o_bulb, o_jar]; NAMES = ["BOTOL", "BAUT", "KRAN", "BOHLAM", "TOPLES"]; FR = [.04, .3, .48, .64, .8]
def lst(T):
    t = T.t; cam = Cam(math.sin(t * .5) * .05, .85, -1.25, .04 * math.sin(t * .4)); cv = backdrop("teal", cam, t)
    p1 = T.f(1); rot = -8 * ease(p1 * 2) if p1 < .5 else -8 * (1 - ease(p1 * 2 - 1))
    for i in range(5):
        x = -.58 + i * .29; ag = t - (T.ls[0][0] + T.ls[0][1] * FR[i])
        if ag < 0: continue
        sb = back(ag / .45); cyl(cv, cam, x, 0, .6, .15 * sb, .03, (.1, .4, .5), n=20)
        OBJ[i](cv, cam, x, .03, .6, 1.25 * sb, rot)
        g = cam.p(x, 0, .6); cv.text(NAMES[i], g[0], g[1] + 38, 36, WHITE, 6, INK, clamp(ag * 3))
    c = cam.p(0, .85, .6)
    if T.on(1):
        first = p1 < .5
        curved_arrow(cv, c[0], c[1], 440, 105, first, GREEN if first else ORANGE)
        pop(cv, "KANAN = KENCANG" if first else "KIRI = BUKA", 380, T.lt(1) if first else T.lt(1) - T.ls[1][1] * .5, 92, GREEN if first else ORANGE)
    if T.t >= T.ls[2][0]:
        ag = T.lt(2); g = cam.p(0, 1.2, 1.2); R = 150 * back(ag / .5)
        cv.circle(g[0], g[1], R, BLUE, INK, 8)
        for k in (-.6, 0, .6): cv.ellipse(g[0], g[1] - R * math.sin(k), R * math.cos(k), R * math.cos(k) * .22, line=WHITE, lw=3, a=.55)
        for k in range(3): cv.ellipse(g[0], g[1], R * abs(math.cos(t * .9 + k * 1.05)), R, line=WHITE, lw=3, a=.55)
        pop(cv, "STANDAR DUNIA", 330, ag - .3, 100, YELLOW)
    return cv
def lst_fx(ls):
    a, l = ls[0]; ev = [(0, "whoosh", .6)] + [(a + l * f, "pop", .85) for f in FR]
    return ev + [(ls[1][0] + .1, "ratchet", .6), (ls[1][0] + ls[1][1] * .5, "ratchet", .6), (ls[2][0] + .1, "ding", .6), (ls[2][0] + .5, "sparkle", .4)]

# ================= SHOT 3: 90% TANGAN KANAN =================
def crowd(T):
    t = T.t; cam = Cam(0, 1.35, -2.7 + .3 * T.p()); cv = backdrop("day", cam, t)
    cols = [ORANGE, BLUE, GREEN, PINK, YELLOW, (.7, .5, 1), (.3, .85, .85), ORANGE, BLUE, GREEN]
    rows = [(1.3, [-.64, -.21, .21, .64, 1.06]), (.3, [-.85, -.42, 0, .42, .85])]; idx = 0; kid = None
    ras = ease((T.f(0) - .45) * 6)
    for z, xs in rows:
        for x in xs:
            ag = t - (T.ls[0][0] + .6 + idx * .17); idx += 1
            if ag < 0: continue
            lefty = (z == .3 and x == .42)
            pose = dict(bob=math.sin(t * 4 + idx), mouth=.1, eyes="happy", blink=blink(t + idx),
                        A=(10 + 160 * ras, 5) if lefty else (10, 10), B=(10, 10) if lefty else (10 + 160 * ras, 5))
            j = char(cv, cam, x, z, pose, .6 * back(ag / .35), RED if lefty else cols[idx - 1], y=max(0, .12 * math.sin(ag * 9) * (1 - ag)) if ag < 1 else 0)
            if lefty: kid = j
    n = int(90 * ease(T.f(0) / .75))
    cv.text(f"{n}%", W / 2, 470, 250, YELLOW, 16, INK); cv.text("MANUSIA PAKAI TANGAN KANAN", W / 2, 640, 50, WHITE, 8, INK)
    if kid and ras > .5: pop(cv, "KIDAL", kid["head"][1] - 260, (ras - .5) * 3, 56, RED, 8, x=kid["head"][0])
    return cv
def crowd_fx(ls):
    a, l = ls[0]; return [(0, "whoosh", .6)] + [(a + .6 + i * .17, "pop", .5) for i in range(10)] + [(a + l * .5, "success", .5), (a + l * .78, "ding", .5)]

# ================= SHOT 4: OTOT BISEP =================
def muscle(T):
    t = T.t; cam = Cam(0, 1.05, -2.0, .02 * math.sin(t)); cv = backdrop("day", cam, t)
    pulse = .5 + .5 * math.sin(t * 6)
    j = char(cv, cam, 0, 0, hero_pose(T, A=(90, 90 - 18 * pulse), B=(35, -50), eyes="n", brow=-.6, look=(0, 0)), 1.0)
    P, u = j["P"], j["u"]; bx, by = P(.31, 1.0)
    cv.circle(bx, by, .1 * u * (1 + .35 * pulse), SKIN, INK, 5)
    for i in range(8):
        a = i * math.pi / 4 + t * 2; cv.line([(bx + math.cos(a) * .17 * u, by + math.sin(a) * .17 * u), (bx + math.cos(a) * (.22 + .05 * pulse) * u, by + math.sin(a) * (.22 + .05 * pulse) * u)], 7, YELLOW)
    hx, hy = P(.45, 1.16); curved_arrow(cv, hx, hy - 40, 110, 34, True, GREEN, wd=16)
    pop(cv, "PUTAR KANAN = KUAT", 190, T.lt(0) - .6, 76, GREEN); pop(cv, "OTOT BISEP", 290, T.lt(0) - 1.6, 68, YELLOW)
    return cv
def muscle_fx(ls): a, l = ls[0]; return [(0, "whoosh", .6), (a + .6, "pop", .8), (a + 1.6, "pop", .8), (a + l * .45, "clack", .6), (a + l * .75, "ding", .4)]

# ================= SHOT 5: ULIR / SEKRUP =================
def screw_shot(T):
    t = T.t; cam = Cam(.1, 1.0, -1.25, .03 * math.sin(t * .6)); cv = backdrop("day", cam, t)
    d = ease(T.f(0)) * (1 - ease(T.f(1))); rot = -14 * d; top = .25; X, Z = .3, .5
    box(cv, cam, X, 0, Z, .7, top, .55, WOOD)
    hb = top + .03 + .5 * (1 - d * .94); ph = (rot / (2 * math.pi)) % 1
    cyl(cv, cam, X, top, Z, .055, hb - top, METAL, n=10)
    for j in range(8):
        yy = top + ((j + ph) % 8) * .07
        if yy < hb - .02: cyl(cv, cam, X, yy, Z, .066, .02, sh(METAL, .7), n=10, lw=1)
    cyl(cv, cam, X, hb, Z, .12, .07, sh(METAL, .95), rot, n=6, mark=True)
    g = cam.p(X, hb + .07, Z); opening = T.t >= T.ls[1][0]
    if T.on():
        curved_arrow(cv, g[0], g[1] - 25, 170, 42, not opening, ORANGE if opening else GREEN, wd=18)
    pose = hero_pose(T, A=(10 + 150 * (1 - d) * 0, 10), B=(165, 5) if d > .95 else (10, 10), eyes="happy" if d > .9 else "n", mouth=talk(T))
    char(cv, cam, -.33, .3, pose, .4, ORANGE)
    pop(cv, "TENAGA TERBESAR", 300, T.lt(0) - .3, 84, YELLOW); pop(cv, "KANAN = MENGUNCI", 420, T.lt(0) - 2.4, 84, GREEN) if not opening else pop(cv, "KIRI = MEMBUKA", 420, T.lt(1) - .2, 84, ORANGE)
    if d > .97 and not opening:
        pop(cv, "KENCANG!", 600, T.lt(0) - T.ls[0][1] * .85, 120, RED)
        for i in range(6): star(cv, g[0] + math.cos(i) * 200, g[1] + math.sin(i * 1.7) * 90, 26, YELLOW)
    return cv
def screw_fx(ls):
    a, l = ls[0]; b, m = ls[1]
    return [(0, "whoosh", .5), (a + .2, "ratchet", .5), (a + l * .35, "ratchet", .5), (a + l * .65, "ratchet", .5), (a + l * .85, "impact", .7), (b + .2, "ratchet", .6), (b + .8, "ratchet", .5)]

# ================= SHOT 6: PLOT TWIST =================
def twist(T):
    t = T.t; sx, sy = shake(t, 9 * (1 - ease(T.f(0))) + 2); cam = Cam(sx * .004, 1.3 + sy * .004, -2.4); cv = backdrop("red", cam, t)
    for i in range(-2, 14):
        for yy in (60, H - 150):
            x = i * 110 - (t * 80) % 110; cv.poly([(x, yy + 90), (x + 55, yy + 90), (x + 110, yy), (x + 55, yy)], YELLOW if i % 2 else (.1, .1, .15))
    j = char(cv, cam, 0, 0, hero_pose(T, A=(150, 10), B=(150, 10), eyes="wide", brow=1.3, mouth=.9, look=(0, 0)), .95, ORANGE)
    flash = max(0, 1 - T.t * 4) * .5 + (.12 if int(t * 10) % 2 else 0) * (1 - T.p())
    cv.rect(0, 0, W, H, RED, flash)
    for o, col in ((-16, (.2, 1, 1)), (16, RED), (0, WHITE)):
        pop(cv, "TERBALIK!", 430 + (math.sin(t * 40) * 4 if o else 0), T.t - .25, 150, col, 12, x=W / 2 + o * (1 + math.sin(t * 25) * .5))
    return cv
def twist_fx(ls): return [(0, "impact", .9), (.05, "glitch", .8), (ls[0][0] + .1, "scratch", .6), (ls[0][0] + ls[0][1] * .6, "glitch", .6)]

# ================= SHOT 7: PEDAL SEPEDA =================
def bike(T):
    t = T.t; p = T.f(0); cam = Cam(-.85, 1.0, -1.55, .45); cv = backdrop("teal", cam, t)
    th = t * 2.4; C = (0, .8); R = .5
    ring = [cam.p(C[0] + R * math.cos(a), C[1] + R * math.sin(a), 0) for a in [i * math.pi / 20 for i in range(41)]]
    cv.line([q[:2] for q in ring], 26, INK); cv.line([q[:2] for q in ring], 16, (.75, .78, .85))
    for i in range(5):
        a = th + i * 1.2566; e = cam.p(C[0] + R * math.cos(a), C[1] + R * math.sin(a), 0); c0 = cam.p(*C, 0); cv.line([c0[:2], e[:2]], 12, (.6, .64, .74))
    bad = .12 < p < .5; zoff = 0.; fall = 0.
    if bad: q = (p - .12) / .38; zoff = .7 * ease(q); fall = max(0, q - .75) * 4
    lab, col = ("ULIR BIASA", RED) if p < .52 else ("ULIR TERBALIK", GREEN)
    E = (C[0] + .55 * math.cos(th), C[1] + .55 * math.sin(th)); a0, a1 = cam.p(*C, 0), cam.p(E[0], E[1], 0)
    cv.line([a0[:2], a1[:2]], 36, INK); cv.line([a0[:2], a1[:2]], 24, (.62, .66, .76))
    pz = .06 + zoff; ax = cam.p(E[0], E[1], 0); bx = cam.p(E[0], E[1], pz)
    cv.line([ax[:2], bx[:2]], 14, METAL)
    box(cv, cam, E[0], E[1] - .03 - fall * .6, pz + .2, .34, .07, .4, ORANGE)
    pop(cv, lab, 330, T.lt(0) - .2 if p < .52 else T.lt(0) - T.ls[0][1] * .52, 100, col)
    if bad and zoff > .3: pop(cv, "LONGGAR!", 460, (p - .25) * T.ls[0][1], 90, RED)
    if p > .56:
        check(cv, W / 2, 1480, 120); pop(cv, "TERKUNCI", 1330, (p - .56) * T.ls[0][1], 80, GREEN)
    elif p > .45: cross(cv, W / 2, 1480, 120)
    return cv
def bike_fx(ls):
    a, l = ls[0]; return [(0, "whoosh", .6), (a + l * .12, "tick", .7), (a + l * .22, "ratchet", .6), (a + l * .4, "boing", .8), (a + l * .46, "error", .6), (a + l * .54, "whoosh", .5), (a + l * .6, "clack", .9), (a + l * .66, "success", .6)]

# ================= SHOT 8: TABUNG GAS =================
def gas(T):
    t = T.t; p = T.f(0); cam = Cam(0, 1.0, -1.3, .03 * math.sin(t * .5)); cv = backdrop("red", cam, t)
    X, Z = -.1, .7; cyl(cv, cam, X, 0, Z, .17, .55, (.9, .2, .22), n=16); sphere(cv, cam, X, .55, Z, .17, (.95, .25, .27))
    cyl(cv, cam, X, .7, Z, .05, .09, METAL)
    if p < .24: dy = .12 + .78 * (1 - ease(p / .24))
    elif p < .36: dy = .12 - .1 * ease((p - .24) / .12)
    elif p < .5: dy = .02 + .58 * ease((p - .36) / .14)
    elif p < .62: dy = .6
    elif p < .8: dy = .6 * (1 - ease((p - .62) / .18))
    else: dy = 0
    cyl(cv, cam, X, .79 + dy, Z, .1, .16, BLUE if p < .62 else GREEN, n=14, mark=True)
    g = cam.p(.78, 1.35, .8); s = 150; cv.poly([(g[0], g[1] - s), (g[0] + s, g[1] + s * .7), (g[0] - s, g[1] + s * .7)], YELLOW, 10)
    cv.text("!", g[0], g[1] + s * .22, 150, INK, 0); flame(cv, g[0], g[1] - s - 95, 80, t)
    if p < .62: pop(cv, "ULIR BIASA", 330, T.lt(0) - 1.2, 96, RED)
    else: pop(cv, "ULIR TERBALIK", 330, T.lt(0) - T.ls[0][1] * .62, 96, GREEN)
    if .38 < p < .62: cross(cv, W / 2, 1400, 120); pop(cv, "TIDAK COCOK", 1260, (p - .38) * T.ls[0][1], 76, RED)
    if p > .8: check(cv, W / 2, 1400, 120); pop(cv, "AMAN & PAS", 1260, (p - .8) * T.ls[0][1], 76, GREEN)
    return cv
def gas_fx(ls): a, l = ls[0]; return [(0, "whoosh", .6), (a + l * .35, "clack", .7), (a + l * .4, "error", .7), (a + l * .62, "whoosh", .4), (a + l * .8, "clack", .9), (a + l * .83, "success", .6)]


# ================= SHOT 9: SISTEM KESELAMATAN =================
def safe(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("safe", cam, t); p = T.f(0)
    for i in range(14):
        a = i * math.pi / 7 + t * .5; cv.poly([(W / 2, 780), (W / 2 + math.cos(a) * 900, 780 + math.sin(a) * 900), (W / 2 + math.cos(a + .1) * 900, 780 + math.sin(a + .1) * 900)], WHITE, 0, .07)
    sc = 340 * (1 + .04 * math.sin(t * 5)) * back((T.t - .1) / .5)
    shield(cv, W / 2, 780, sc, GREEN); check(cv, W / 2, 780, sc * .55, WHITE)
    pop(cv, "BUKAN SALAH PABRIK", 330, T.t - .1, 68, RED); 
    if p > .35: cross(cv, W / 2, 330, 110, RED, 1)
    pop(cv, "SISTEM KESELAMATAN", 1250, T.lt(0) - T.ls[0][1] * .5, 68, YELLOW)
    if p > .5: [star(cv, W / 2 + math.cos(i * 1.1 + t) * 380, 780 + math.sin(i * 1.3 + t) * 300, 30, YELLOW) for i in range(7)]
    return cv
def safe_fx(ls): a, l = ls[0]; return [(0, "whoosh", .6), (.1, "impact", .6), (a + l * .35, "error", .5), (a + l * .52, "success", .8), (a + l * .55, "sparkle", .6)]

# ================= SHOT 10: PENUTUP (loop ke HOOK) =================
def outro(T):
    t = T.t; fin = ease((T.p() - .82) / .18)
    c0 = hook_cam(0); cam = Cam(lerp(-.1, c0.x, fin), 1.3, lerp(-2.5, c0.z, fin), 0); cv = backdrop("dusk", cam, t)
    rot = 4 * ease(T.f(0)) * (1 - fin); l1 = T.t >= T.ls[1][0]
    j = char(cv, cam, 0, 0, hero_pose(T, A=(20, 130), B=(40, 100) if not l1 else (160 + 15 * math.sin(t * 6), 10), eyes="happy" if T.t > T.ls[0][0] + 1 else "n"), .85)
    hx, hy = j["W"](.4, .86); o_bottle(cv, cam, hx, hy - .26, -.12, 1.9, rot * (1 - fin))
    for i, (txt, col, x, y) in enumerate(() if T.t >= T.ls[2][0] else (("TANGAN", ORANGE, W * .27, 360), ("OTOT", GREEN, W * .73, 360), ("KESELAMATAN", BLUE, W * .5, 500))):
        pop(cv, txt, y, T.lt(1) - .2 - i * .55, 84, col, x=x)
    if T.t >= T.ls[2][0]:
        ag = T.lt(2); g = j["head"]; cv.glow(g[0], g[1] - 330, 150 * back(ag / .4), YELLOW, .6); cv.circle(g[0], g[1] - 330, 62 * back(ag / .4), (1, .95, .55), INK, 6)
        cv.rect(g[0] - 26, g[1] - 285, g[0] + 26, g[1] - 255, METAL, r=8)
        for i in range(8): star(cv, g[0] + math.cos(i * .8 + t * 2) * 330, g[1] - 330 + math.sin(i * 1.3 + t * 2) * 140, 22, YELLOW, clamp(ag * 2))
    return cv
def outro_fx(ls): return [(0, "whoosh", .6), (ls[0][0] + .2, "tada", .6), (ls[1][0] + .1, "pop", .8), (ls[1][0] + .65, "pop", .8), (ls[1][0] + 1.2, "pop", .8), (ls[2][0] + .1, "ding", .8), (ls[2][0] + .12, "sparkle", .5)]

# ================= SHOT 11: TEASER =================
def teaser(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("dusk", cam, t)
    g = cam.p(0, 1.75, .5); r = 230 * back(T.t / .5); cv.glow(g[0], g[1], r * 1.4, YELLOW, .3)
    cv.circle(g[0], g[1], r, WHITE, INK, 10)
    for i in range(12): a = i * math.pi / 6; cv.line([(g[0] + math.sin(a) * r * .84, g[1] - math.cos(a) * r * .84), (g[0] + math.sin(a) * r * .94, g[1] - math.cos(a) * r * .94)], 8, INK)
    for ln, ang, wd in ((.6, t * 1.2, 12), (.8, t * 14.4, 8)):
        cv.line([(g[0], g[1]), (g[0] + math.sin(ang) * r * ln, g[1] - math.cos(ang) * r * ln)], wd, INK)
    curved_arrow(cv, g[0], g[1] + r * .25, r * 1.15, r * .35, True, GREEN, wd=16) if T.t > 1.2 else None
    pop(cv, "BESOK:", 330, T.t - .2, 96, YELLOW); pop(cv, "KENAPA JARUM JAM", 940, T.t - 1.0, 64, WHITE); pop(cv, "BERPUTAR KE KANAN?", 1015, T.t - 1.4, 64, GREEN)
    wv = 160 + 20 * math.sin(t * 6)
    char(cv, cam, -.8, .3, hero_pose(T, A=(10, 10), B=(wv, 10), eyes="happy"), .5)
    pul = 1 + .06 * math.sin(t * 7); cv.rect(W / 2 - 190 * pul, 1330, W / 2 + 190 * pul, 1330 + 110 * pul, RED, r=55); cv.text("FOLLOW", W / 2, 1385, 62 * pul, WHITE, 0)
    ev = T.dur - .75
    if T.t > ev: cv.im = Image.blend(cv.im, hook(Tm(0, 10, [(.3, 2), (2.5, 3), (6, 3)])).im, ease((T.t - ev) / .75))
    return cv
def teaser_fx(ls): a, l = ls[0]; return [(0, "whoosh", .6), (a + .1, "pop", .7), (a + .6, "tock", .8), (a + 1.0, "tock", .5), (a + 1.4, "tock", .8), (a + l - .9, "pop", .8), (a + l - .3, "whoosh", .5)]

# ================= DAFTAR SHOT =================
SHOTS = [
 dict(draw=hook, fx=hook_fx, lines=["Kamu sudah membuka tutup botol ribuan kali.", "Tapi pernah nggak sih, kamu bertanya... kenapa harus diputar ke kiri?", "Kenapa bukan ke kanan? Jawabannya... ternyata berhubungan dengan tangan kamu!"]),
 dict(draw=lst, fx=lst_fx, lines=["Dan ini bukan cuma botol. Baut, kran air, bohlam, toples selai... hampir semuanya sama.", "Putar ke kanan untuk mengencangkan. Putar ke kiri untuk membuka.", "Ini bukan kebetulan. Ini sudah jadi aturan standar dunia... dan ada alasannya."]),
 dict(draw=crowd, fx=crowd_fx, lines=["Alasan yang paling diterima ada pada tangan kita. Sekitar sembilan puluh persen manusia, menggunakan tangan kanan."]),
 dict(draw=muscle, fx=muscle_fx, lines=["Dan bagi tangan kanan, memutar ke arah kanan itu lebih kuat, karena otot bisep ikut bekerja di arah itu."]),
 dict(draw=screw_shot, fx=screw_fx, lines=["Padahal, saat mengencangkan, kita butuh tenaga paling besar. Jadi ulir dibuat searah dengan gerakan terkuat: ke kanan untuk mengunci.", "Dan sebaliknya... saat dibuka, arahnya otomatis ke kiri."]),
 dict(draw=twist, fx=twist_fx, lines=["Tapi tunggu... ada yang sengaja dibalik!"]),
 dict(draw=bike, fx=bike_fx, lines=["Pedal kiri sepeda memakai ulir terbalik. Kalau tidak, setiap kali kamu mengayuh, pedalnya akan perlahan terlepas sendiri."]),
 dict(draw=gas, fx=gas_fx, lines=["Dan tabung gas yang mudah terbakar juga memakai ulir terbalik, supaya tidak bisa dipasang sembarangan ke alat yang salah."]),
 dict(draw=safe, fx=safe_fx, lines=["Jadi ulir terbalik itu bukan salah pabrik... tapi sistem keselamatan."]),
 dict(draw=outro, fx=outro_fx, lines=["Jadi sekarang kamu tahu: tutup botol itu bukan asal diputar ke kiri.", "Ada tangan, ada otot, bahkan ada soal keselamatan di baliknya.", "Dan sekarang, setiap kali kamu membuka botol... kamu akan ingat video ini."]),
 dict(draw=teaser, fx=teaser_fx, lines=["Besok, kita bahas kenapa jarum jam berputar ke kanan. Follow ya!"]),
]


PACKAGE = {'judul': 'Ternyata Ini Alasan Tutup Botol Dibuka ke KIRI 😳', 'deskripsi': 'Kamu pasti sudah ribuan kali membuka tutup botol, tapi tahu nggak kenapa arahnya ke kiri? Ternyata ada hubungannya dengan tangan kamu, otot lengan, bahkan soal keselamatan! Tonton sampai habis, ada plot twist soal pedal sepeda dan tabung gas.\n\nCatatan: ini adalah penjelasan yang paling banyak diterima, asal-usul arah ulir sebenarnya punya beberapa teori.\n\nBesok: kenapa jarum jam berputar ke kanan? Follow supaya tidak ketinggalan fakta unik lainnya!', 'hashtag': '#faktaunik #tahukahkamu #edukasi #shorts #sains #fakta #belajar #animasi', 'komentar': 'Menurut kamu, benda apa lagi yang arah putarnya ternyata terbalik? Tulis di komentar 👇'}
