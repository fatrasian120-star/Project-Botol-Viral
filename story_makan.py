"""Cerita 2: "Makan Malam Setelah Jam 8 Bikin Gemuk?"  ->  python build.py --story story_makan"""
import math
from story import *           # Tm, talk, blink, shake, hero_pose, warna, + seluruh engine

THEMES["night"] = dict(sky=((.03, .04, .14), (.24, .18, .48)), floor=((.05, .06, .18), (.15, .13, .36)), grid=(.5, .6, 1), bld=(.1, .1, .3), sun=(.95, .95, .8))
CAPCOL = dict(MITOS=RED, GEMUK=RED, KEBIASAAN=GREEN, KALORI=YELLOW, TIDUR=BLUE, BATUK=BLUE)
GREY = (.6, .65, .75)

def clock(cv, x, y, r, hh, mm, glow=None):
    if glow: cv.glow(x, y, r * 1.5, glow, .55)
    cv.circle(x, y, r, WHITE, INK, max(6, r * .05))
    for i in range(12):
        a = i * math.pi / 6; cv.line([(x + math.sin(a) * r * .82, y - math.cos(a) * r * .82), (x + math.sin(a) * r * .92, y - math.cos(a) * r * .92)], max(3, r * .04), INK)
    ah, am = (hh % 12 + mm / 60) / 12 * 2 * math.pi, mm / 60 * 2 * math.pi
    cv.line([(x, y), (x + math.sin(ah) * r * .5, y - math.cos(ah) * r * .5)], max(4, r * .07), INK)
    cv.line([(x, y), (x + math.sin(am) * r * .76, y - math.cos(am) * r * .76)], max(3, r * .045), INK)
    cv.circle(x, y, max(4, r * .06), INK)

def food(cv, cam, x, y, z, s=1.):
    cyl(cv, cam, x, y, z, .3 * s, .03 * s, WHITE, n=20); sphere(cv, cam, x, y + .1 * s, z, .17 * s, (1, .76, .3))

def panel(cv, txt, y, age, size, col, w=900):
    if age < 0: return
    sc = back(age / .35); cv.rect(W / 2 - w / 2 * sc, y - size * .85 * sc, W / 2 + w / 2 * sc, y + size * .85 * sc, (.05, .05, .15), .55, r=30)
    cv.text(txt, W / 2, y, size * sc, col, 8 * sc, INK, clamp(age / .1))

# ===== 1. HOOK =====
def m_hook(T):
    t = T.t; cam = Cam(math.sin(t * .4) * .1, 1.3, -2.6 + .3 * ease(T.p())); cv = backdrop("night", cam, t)
    red = T.t >= T.ls[1][0]; g = cam.p(0, 1.7, 1.6); r = 190 * back(t / .5)
    clock(cv, g[0], g[1], r, 8, 0, RED if red and int(t * 6) % 2 else None)
    box(cv, cam, .5, 0, .2, 1.0, .55, .7, WOOD); food(cv, cam, .5, .55, .2, 1.0)
    for i in range(3):
        q = cam.p(.5 + math.sin(t * 2 + i) * .06, .85 + ((t * .35 + i / 3) % 1) * .35, .2); cv.circle(q[0], q[1], 10, WHITE, a=.35 * (1 - ((t * .35 + i / 3) % 1)))
    char(cv, cam, -.55, .2, hero_pose(T, A=(10, 10), B=(50, 70), eyes="wide" if red else "n", brow=.8 if red else 0, look=(1, 1)), .85)
    pop(cv, "MAKAN SETELAH JAM 8", 200, T.t - .3, 72, WHITE); pop(cv, "= GEMUK?", 300, T.lt(0) - .3, 100, RED)
    return cv
def m_hook_fx(ls): return [(0, "whoosh", .7), (ls[0][0] + .3, "pop", .7), (ls[0][0] + 2.2, "tock", .8), (ls[1][0] + .1, "scratch", .5), (ls[1][0] + .4, "error", .5)]

# ===== 2. MITOS =====
def m_mitos(T):
    t = T.t; cam = Cam(0, 1.2, -2.3, .03 * math.sin(t * .5)); cv = backdrop("night", cam, t)
    box(cv, cam, .55, 0, 1.3, 1.1, .6, .5, (.12, .12, .18))
    a, b, c, d = [cam.p(.55 + sx * .46, y, 1.04) for sx, y in ((-1, .06), (1, .06), (1, .54), (-1, .54))]
    cv.poly([a[:2], b[:2], c[:2], d[:2]], mixc(BLUE, PINK, .5 + .5 * math.sin(t * 7)), 4)
    cv.glow(540 + 130, a[1] - 60, 260, BLUE, .2)
    ph = math.sin(t * 6)
    j = char(cv, cam, -.5, .6, hero_pose(T, A=(125 + 20 * ph, 120), B=(35, 90), eyes="happy"), .8, ORANGE)
    hw = j["W"](*j["hands"]["B"]); box(cv, cam, hw[0], hw[1] - .05, .55, .14, .2, .06, RED)
    if T.t < T.ls[1][0]:
        pop(cv, "MITOS", 250, T.t - .2, 170, RED)
        for i, (txt, col) in enumerate((("NGEMIL SAMBIL NONTON", YELLOW), ("PORSI TIDAK TERKONTROL", WHITE), ("MINYAK & MANIS", PINK))):
            panel(cv, txt, 480 + i * 100, T.lt(0) - T.ls[0][1] * (.22 + .24 * i), 50, col)
    else:
        pop(cv, "KEBIASAAN", 260, T.lt(1) - .2, 120, GREEN); pop(cv, "BUKAN JAMNYA", 400, T.lt(1) - .9, 90, RED)
        clock(cv, W / 2, 620, 95, 8, 0); cross(cv, W / 2, 620, 190) if T.lt(1) > 1.4 else None
    return cv
def m_mitos_fx(ls):
    a, l = ls[0]; return [(0, "whoosh", .6), (a + .2, "impact", .6)] + [(a + l * (.22 + .24 * i), "pop", .8) for i in range(3)] + [(ls[1][0] + .1, "pop", .8), (ls[1][0] + .9, "pop", .8), (ls[1][0] + 1.4, "error", .6)]

# ===== 3. TIMBANGAN =====
def m_scale(T):
    t = T.t; cam = Cam(0, 1.1, -1.8); cv = backdrop("day", cam, t)
    cyl(cv, cam, 0, 0, .8, .3, .05, GREY, n=20); cyl(cv, cam, 0, .05, .8, .04, .9, METAL)
    f2 = T.f(2) if T.t >= T.ls[2][0] else 0
    tilt = .22 * math.cos(f2 * math.pi * 3) * (1 - f2) if f2 else .1 * math.sin(t * 2)
    pts = [cam.p(sx * .55, .97 + sx * tilt * .8, .8) for sx in (-1, 1)]
    cv.line([p[:2] for p in pts], 18, INK); cv.line([p[:2] for p in pts], 10, GOLD_)
    for sx, hh in ((-1, 6), (1, 10)):
        ey = .97 + sx * tilt * .8; top = cam.p(sx * .55, ey, .8); pan = cam.p(sx * .55, ey - .5, .8)
        cv.line([top[:2], (pan[0] - 60, pan[1]), (pan[0] + 60, pan[1])] if False else [top[:2], pan[:2]], 4, INK)
        cyl(cv, cam, sx * .55, ey - .5, .8, .3, .03, GREY, n=20); food(cv, cam, sx * .55, ey - .47, .8, .8)
        if f2 and f2 > .3: clock(cv, pan[0], pan[1] - 230, 70, hh, 0); cv.text("18.00" if sx < 0 else "22.00", pan[0], pan[1] - 130, 44, WHITE, 7, INK)
    if T.t < T.ls[1][0]:
        clock(cv, W / 2, 560, 130, 8, 0); cross(cv, W / 2, 560, 230); pop(cv, "TUBUH TIDAK PUNYA", 220, T.t - .2, 70, WHITE); pop(cv, "ALARM LEMAK", 310, T.t - .6, 84, RED)
    elif T.t < T.ls[2][0]:
        pop(cv, "TOTAL KALORI", 230, T.lt(1) - .1, 104, YELLOW); pop(cv, "SEPANJANG HARI", 330, T.lt(1) - .5, 64, WHITE)
        cv.rect(170, 450, 910, 490, (0, 0, 0), .35, r=20); cv.rect(170, 450, 170 + 740 * ease(T.f(1) * 1.1), 490, ORANGE, r=20)
    else: pop(cv, "KALORI SAMA", 230, T.lt(2) - .1, 100, GREEN); pop(cv, "HASIL SERUPA", 340, T.lt(2) - .9, 84, WHITE)
    return cv
GOLD_ = (1, .8, .25)
def m_scale_fx(ls): return [(0, "whoosh", .6), (ls[0][0] + .3, "tock", .7), (ls[0][0] + 1.6, "error", .6), (ls[1][0] + .1, "pop", .8), (ls[1][0] + 1.0, "ratchet", .5), (ls[2][0] + .1, "boing", .6), (ls[2][0] + ls[2][1] * .55, "clack", .8), (ls[2][0] + ls[2][1] * .6, "success", .6)]

# ===== 4. PLOT TWIST =====
def m_twist(T):
    t = T.t; sx, sy = shake(t, 9 * (1 - ease(T.f(0))) + 2); cam = Cam(sx * .004, 1.3 + sy * .004, -2.4); cv = backdrop("red", cam, t)
    for i in range(-2, 14):
        for yy in (60, H - 150):
            x = i * 110 - (t * 80) % 110; cv.poly([(x, yy + 90), (x + 55, yy + 90), (x + 110, yy), (x + 55, yy)], YELLOW if i % 2 else (.1, .1, .15))
    char(cv, cam, 0, 0, hero_pose(T, A=(150, 10), B=(150, 10), eyes="wide", brow=1.3, mouth=.9), .95, ORANGE)
    cv.rect(0, 0, W, H, RED, max(0, 1 - T.t * 4) * .5)
    for o, col in ((-16, (.2, 1, 1)), (16, RED), (0, WHITE)): pop(cv, "TAPI TUNGGU!", 380, T.t - .25, 108, col, 12, x=W / 2 + o * (1 + math.sin(t * 25) * .5))
    pop(cv, "BUKAN BERARTI BEBAS", 520, T.t - .9, 62, YELLOW)
    return cv
def m_twist_fx(ls): return [(0, "impact", .9), (.05, "glitch", .8), (ls[0][0] + .6, "scratch", .6)]

# ===== 5. TIDUR =====
def m_sleep(T):
    t = T.t; cam = Cam(0, 1.2, -2.4); cv = backdrop("night", cam, t)
    cv.glow(W * .82, 520, 140, (1, 1, .8), .5); cv.circle(W * .82, 520, 70, (1, 1, .85), INK, 5); cv.circle(W * .82 + 25, 505, 60, (.12, .1, .3))
    box(cv, cam, 0, 0, 1.4, 2.2, .4, 1.1, (.3, .35, .75)); box(cv, cam, -.7, .4, 1.15, .7, .12, .4, WHITE)
    j = char(cv, cam, 0, .4, hero_pose(T, A=(60, 110), B=(10, 10), eyes="n", brow=-1.1, mouth=.55, blink=1 if (t % 2.6) < 1.1 else 0), .8, (.55, .7, 1))
    if T.t < T.ls[1][0]:
        fy = lerp(.72, 1.25, (t * .5) % 1); fx, fy_ = j["P"](0, fy); flame(cv, fx, fy_, .13 * j["u"], t)
        hx, hy = j["head"]
        for i in range(3): cv.text("Z", hx + 160 + i * 45, hy - 90 - i * 70 - ((t * 40 + i * 30) % 60), 60 + i * 20, WHITE, 8, INK, .9 - i * .2)
        pop(cv, "ASAM LAMBUNG NAIK", 250, T.t - .2, 70, RED); pop(cv, "TIDUR TIDAK NYENYAK", 340, T.t - .8, 62, WHITE)
    elif T.t < T.ls[2][0]:
        k = ease(T.f(1)); pop(cv, "KURANG TIDUR", 230, T.lt(1) - .1, 80, BLUE); pop(cv, "= LEBIH LAPAR", 325, T.lt(1) - .7, 80, RED)
        cv.rect(250, 760 - 120, 390, 760, BLUE, r=14); cv.rect(690, 760 - 120 - 300 * k, 830, 760, RED, r=14)
        cv.text("TIDUR", 320, 800, 40, WHITE, 6); cv.text("LAPAR", 760, 800, 40, WHITE, 6)
    else:
        pop(cv, "MAKAN LEBIH BANYAK", 230, T.lt(2) - .1, 70, YELLOW); pop(cv, "SECARA TOTAL", 320, T.lt(2) - .6, 70, WHITE)
        for i in range(5):
            ag = T.lt(2) - .8 - i * .35
            if ag > 0: food(cv, cam, -.8 + i * .4, 0, -.1, .55 * back(ag / .35))
    return cv
def m_sleep_fx(ls): return [(0, "whoosh", .5), (ls[0][0] + .4, "boing", .5), (ls[1][0] + .1, "pop", .8), (ls[1][0] + 1.0, "riser", .5), (ls[2][0] + .8, "pop", .7), (ls[2][0] + 1.15, "pop", .7), (ls[2][0] + 1.5, "pop", .7), (ls[2][0] + 1.85, "pop", .7)]

# ===== 6. KESIMPULAN =====
def m_end(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("safe", cam, t)
    j = char(cv, cam, 0, .3, hero_pose(T, A=(40, 100), B=(45, 100), eyes="happy"), .85)
    hw = j["W"](*j["hands"]["A"]); food(cv, cam, hw[0], hw[1] - .04, .2, .35)
    gw = j["W"](*j["hands"]["B"]); cyl(cv, cam, gw[0], gw[1] - .1, .2, .05, .15, BLUE, a=.8)
    if T.t < T.ls[1][0]:
        clock(cv, W / 2, 470, 130, 8, 0); cross(cv, W / 2, 470, 230); pop(cv, "BUKAN SOAL JAM 8", 230, T.t - .2, 84, WHITE)
    else:
        for i, txt in enumerate(("TOTAL KALORI", "PILIHAN MAKANAN", "JEDA 2-3 JAM SEBELUM TIDUR")):
            ag = T.lt(1) - T.ls[1][1] * (.12 + .27 * i); panel(cv, txt, 250 + i * 135, ag, 44 if i == 2 else 54, WHITE, 900)
            if ag > .2: check(cv, 130, 250 + i * 135, 60, GREEN)
    return cv
def m_end_fx(ls): a, l = ls[1]; return [(0, "whoosh", .6), (ls[0][0] + .1, "pop", .8), (ls[0][0] + .6, "error", .5)] + [(a + l * (.12 + .27 * i) + .1, "ding", .6) for i in range(3)] + [(a + l * .9, "sparkle", .5)]

# ===== 7. TEASER =====
def m_teaser(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("day", cam, t)
    cyl(cv, cam, .1, 0, .6, .36, .04, GREY, n=20); cyl(cv, cam, .1, .04, .6, .2, .65, (.6, .85, 1), n=16, a=.6)
    for i in range(3): box(cv, cam, .1 + (i - 1) * .17, .5 + .04 * math.sin(t * 2 + i) + (i == 1) * .08, .6, .15, .15, .15, (.85, .97, 1), ry=t + i, a=.9)
    pop(cv, "BESOK:", 300, T.t - .2, 96, YELLOW); pop(cv, "BENARKAH MINUM ES", 420, T.t - .8, 66, WHITE); pop(cv, "BIKIN BATUK?", 510, T.t - 1.2, 80, BLUE)
    pop(cv, "UHUK!", 760, T.t - 1.8, 90, YELLOW, x=W * .78)
    char(cv, cam, -.8, .3, hero_pose(T, A=(10, 10), B=(160 + 20 * math.sin(t * 6), 10), eyes="happy"), .5)
    pul = 1 + .06 * math.sin(t * 7); cv.rect(W / 2 - 190 * pul, 1440, W / 2 + 190 * pul, 1440 + 110 * pul, RED, r=55); cv.text("FOLLOW", W / 2, 1495, 62 * pul, WHITE, 0)
    cv.text("Informasi umum, bukan pengganti saran dokter/ahli gizi.", W / 2, 1800, 25, WHITE, 4, INK, .9)
    ev = T.dur - .75
    if T.t > ev: cv.im = Image.blend(cv.im, m_hook(Tm(0, 10, [(.3, 3), (3.5, 3)])).im, ease((T.t - ev) / .75))
    return cv
def m_teaser_fx(ls): a, l = ls[0]; return [(0, "whoosh", .6), (a + .2, "pop", .7), (a + 1.2, "pop", .7), (a + 1.8, "glitch", .3), (a + l - .9, "pop", .8), (a + l - .3, "whoosh", .5)]

SHOTS = [
 dict(draw=m_hook, fx=m_hook_fx, lines=["Katanya, makan setelah jam delapan malam bikin gemuk. Kamu pasti pernah dengar, kan?", "Tapi... benarkah begitu? Jawabannya bakal bikin kamu kaget."]),
 dict(draw=m_mitos, fx=m_mitos_fx, lines=["Mitos ini lahir dari satu pola. Orang yang makan larut malam biasanya ngemil sambil nonton, porsinya tidak terkontrol, dan pilihannya makanan berminyak atau manis.", "Jadi yang bikin gemuk sebenarnya kebiasaannya, bukan jamnya."]),
 dict(draw=m_scale, fx=m_scale_fx, lines=["Tubuhmu tidak punya alarm yang tiba-tiba mengubah makanan jadi lemak, saat jarum jam melewati angka delapan.", "Yang paling menentukan berat badan adalah total kalori sepanjang hari, bukan kapan kamu memakannya.", "Kalau kalorinya sama, makan jam enam sore atau jam sepuluh malam, hasilnya pada dasarnya serupa."]),
 dict(draw=m_twist, fx=m_twist_fx, lines=["Tapi tunggu. Bukan berarti makan malam itu bebas."]),
 dict(draw=m_sleep, fx=m_sleep_fx, lines=["Makan terlalu dekat dengan jam tidur bisa memicu asam lambung naik, dan bikin tidurmu tidak nyenyak.", "Dan kurang tidur itu sendiri membuat nafsu makan naik keesokan harinya.", "Beberapa penelitian juga menunjukkan, makan sangat larut cenderung membuat orang makan lebih banyak secara total."]),
 dict(draw=m_end, fx=m_end_fx, lines=["Jadi kesimpulannya, bukan soal jam delapan.", "Yang penting total kalori, pilihan makanan, dan beri jeda dua sampai tiga jam sebelum tidur."]),
 dict(draw=m_teaser, fx=m_teaser_fx, lines=["Sekarang kamu sudah tahu mitosnya. Besok, kita bahas benarkah minum es bikin batuk. Follow ya!"]),
]


PACKAGE = {'judul': 'Makan Malam Setelah Jam 8 Bikin Gemuk? Ini Faktanya 😳', 'deskripsi': 'Mitos yang sudah kamu dengar bertahun-tahun, ternyata tidak sesederhana itu. Tonton sampai habis untuk plot twist-nya!\n\nRingkasan: yang paling menentukan adalah total kalori, pilihan makanan, dan jeda sebelum tidur, bukan jamnya.\n\nInformasi umum, bukan pengganti saran dokter atau ahli gizi. Orang dengan kondisi tertentu (misalnya asam lambung atau diabetes) punya aturan makan sendiri.\n\nBesok: benarkah minum es bikin batuk? Follow untuk mitos vs fakta lainnya!', 'hashtag': '#mitosvsfakta #faktaunik #tahukahkamu #kesehatan #edukasi #shorts #gayahidupsehat', 'komentar': 'Kamu tim makan malam atau tim puasa malam? Ceritakan kebiasaanmu di komentar 👇'}
