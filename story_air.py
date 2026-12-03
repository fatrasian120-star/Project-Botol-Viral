"""Cerita 6: "Benarkah Harus 8 Gelas Air Putih Sehari?"  ->  python build.py --story story_air"""
import math
from story import *
from story_makan import panel
from story_es import glass, warn

CAPCOL = dict(URINE=YELLOW, DOKTER=GREEN, BERLEBIHAN=RED, TUNGGU=YELLOW, HAUS=BLUE, AIR=BLUE)
WATER = (.5, .8, 1)

def medcross(cv, x, y, s):
    cv.rect(x - s, y - s, x + s, y + s, WHITE, r=int(s * .3)); cv.rect(x - s * .22, y - s * .75, x + s * .22, y + s * .75, RED); cv.rect(x - s * .75, y - s * .22, x + s * .75, y + s * .22, RED)

def sun(cv, x, y, r, t):
    for i in range(10):
        a = i * math.pi / 5 + t; cv.line([(x + math.cos(a) * r * 1.3, y + math.sin(a) * r * 1.3), (x + math.cos(a) * r * 1.8, y + math.sin(a) * r * 1.8)], 9, YELLOW)
    cv.circle(x, y, r, (1, .9, .3), INK, 6)

def big8(cv, x, y, r, t):
    k = 1 + .04 * math.sin(t * 4); cv.circle(x, y, r * k, YELLOW, INK, 10); cv.text("8", x, y + 8, r * 1.6 * k, INK, 0)

# ===== 1. HOOK =====
def w_hook(T):
    t = T.t; cam = Cam(math.sin(t * .4) * .1, 1.3, -2.6 + .3 * ease(T.p())); cv = backdrop("dusk", cam, t); q = T.t >= T.ls[1][0]; a, l = T.ls[0]
    j = char(cv, cam, 0, .5, hero_pose(T, A=(40, 125), B=(10, 10), eyes="wide" if q else "n", brow=.8 if q else 0), .8)
    hw = j["W"](*j["hands"]["A"]); glass(cv, cam, hw[0], hw[1] - .13, .4, 1.5, WATER, t, ice=False)
    n = 0
    for i in range(8):
        ag = t - (a + l * (.5 + .06 * i))
        if ag > 0: n += 1; glass(cv, cam, -.9 + i * .26, 0, -.1, 1.3 * back(ag / .3), WATER, t, ice=False)
    if not q:
        pop(cv, "WAJIB 8 GELAS", 220, T.t - .2, 92, WHITE); pop(cv, "SEHARI?", 330, T.t - .7, 100, BLUE)
        if n: cv.text(str(n), W / 2, 560, 220, YELLOW, 14, INK)
    else:
        pop(cv, "ANGKA ITU", 220, T.lt(1) - .1, 90, WHITE); pop(cv, "PUNYA CERITA", 330, T.lt(1) - .5, 100, YELLOW)
    return cv
def w_hook_fx(ls): a, l = ls[0]; return [(0, "whoosh", .7)] + [(a + l * (.5 + .06 * i), "pop", .6) for i in range(8)] + [(ls[1][0] + .1, "scratch", .5), (ls[1][0] + .5, "pop", .8)]

# ===== 2. ASAL ANGKA =====
def w_asal(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("day", cam, t); a, l = T.ls[0]
    pop(cv, "ATURAN POPULER", 210, T.t - .1, 84, YELLOW); big8(cv, W / 2, 540, 170 * back((T.t - .3) / .5), t)
    ag = t - (a + l * .4)
    if ag > 0:
        sc = back(ag / .4); cv.rect(W / 2 - 190 * sc, 860, W / 2 + 190 * sc, 860 + 400 * sc, INK, r=24); cv.rect(W / 2 - 180 * sc, 870, W / 2 + 180 * sc, 860 + 390 * sc, WHITE, r=20)
        for i in range(6): cv.rect(W / 2 - 130 * sc, 920 + i * 55 * sc, W / 2 + (130 - (i % 3) * 50) * sc, 935 + i * 55 * sc, (.75, .78, .85), r=6)
        pop(cv, "BUKTI PENELITIAN KUAT?", 1330, ag - .1, 52, WHITE)
    if t - (a + l * .65) > 0:
        s2 = back((t - (a + l * .65)) / .3); cv.rect(W / 2 - 260 * s2, 1010 - 60 * s2, W / 2 + 260 * s2, 1010 + 60 * s2, RED, a=.92, r=16); cv.text("TIDAK ADA", W / 2, 1010, 80 * s2, WHITE, 0)
    return cv
def w_asal_fx(ls): a, l = ls[0]; return [(0, "whoosh", .6), (a + .3, "pop", .8), (a + l * .4, "pop", .7), (a + l * .65, "impact", .8), (a + l * .66, "error", .5)]

# ===== 3. KEBUTUHAN BEDA =====
def w_need(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("day", cam, t); a, l = T.ls[0]
    for i, txt in enumerate(("BERAT BADAN", "AKTIVITAS", "CUACA", "KONDISI KESEHATAN")): panel(cv, txt, 270 + i * 95, t - (a + l * (.12 + .18 * i)), 46, (WHITE, ORANGE, YELLOW, GREEN)[i], 780)
    sun(cv, W * .84, 780, 42, t * 2)
    cfg = ((-.75, dict(A=(110, 40), B=(70, -30), walk=t * 8, eyes="n", mouth=.5), 1.8, "AKTIF"), (0, dict(A=(40, 125), B=(10, 10), eyes="happy"), .9, "SANTAI"), (.75, dict(A=(40, 125), B=(10, 10), eyes="n", brow=-.8, mouth=.1), 1.8, "PANAS"))
    for x, pose, gs, lab in cfg:
        j = char(cv, cam, x, .5, hero_pose(T, **pose), .5)
        hw = j["W"](*j["hands"]["A"]); glass(cv, cam, hw[0], hw[1] - .06, .4, gs * .8, WATER, t, ice=False)
        g = cam.p(x, 0, .5); cv.text(lab, g[0], g[1] + 50, 40, WHITE, 7, INK)
    return cv
def w_need_fx(ls): a, l = ls[0]; return [(0, "whoosh", .6)] + [(a + l * (.12 + .18 * i), "pop", .8) for i in range(4)]

# ===== 4. SUMBER CAIRAN =====
def w_src(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("safe", cam, t); a, l = T.ls[0]
    pop(cv, "CAIRAN JUGA DARI:", 230, T.t - .1, 70, WHITE)
    items = (("BUAH", lambda x, y, z, s: sphere(cv, cam, x, y + .1 * s, z, .1 * s, RED)), ("SAYUR", lambda x, y, z, s: sphere(cv, cam, x, y + .1 * s, z, .1 * s, (.4, .85, .35))),
             ("TEH & KOPI", lambda x, y, z, s: cyl(cv, cam, x, y, z, .07 * s, .1 * s, (.55, .33, .18), n=14)), ("MAKANAN\nBERKUAH", lambda x, y, z, s: cyl(cv, cam, x, y, z, .13 * s, .08 * s, (.95, .75, .3), n=16)))
    for i, (lab, fn) in enumerate(items):
        ag = t - (a + l * (.25 + .17 * i))
        if ag < 0: continue
        x = -.75 + i * .5; sb = back(ag / .4); cyl(cv, cam, x, 0, .2, .2, .03, (.1, .4, .35), n=20); fn(x, .03, .2, 1.8 * sb)
        g = cam.p(x, 0, .2); cv.text(lab, g[0], g[1] + 70, 36, WHITE, 6, INK)
    return cv
def w_src_fx(ls): a, l = ls[0]; return [(0, "whoosh", .6)] + [(a + l * (.25 + .17 * i), "pop", .8) for i in range(4)] + [(a + l * .95, "ding", .5)]

# ===== 5. TWIST =====
def w_twist(T):
    t = T.t; sx, sy = shake(t, 9 * (1 - ease(T.f(0))) + 2); cam = Cam(sx * .004, 1.3 + sy * .004, -2.4); cv = backdrop("red", cam, t)
    for i in range(-2, 14):
        for yy in (60, H - 150):
            x = i * 110 - (t * 80) % 110; cv.poly([(x, yy + 90), (x + 55, yy + 90), (x + 110, yy), (x + 55, yy)], YELLOW if i % 2 else (.1, .1, .15))
    char(cv, cam, 0, 0, hero_pose(T, A=(150, 10), B=(150, 10), eyes="wide", brow=1.3, mouth=.9), .95, ORANGE)
    cv.rect(0, 0, W, H, RED, max(0, 1 - T.t * 4) * .5)
    for o, col in ((-16, (.2, 1, 1)), (16, RED), (0, WHITE)): pop(cv, "TAPI TUNGGU!", 380, T.t - .25, 108, col, 12, x=W / 2 + o * (1 + math.sin(t * 25) * .5))
    pop(cv, "BUKAN BERARTI BOLEH CUEK", 520, T.t - .9, 50, YELLOW)
    return cv
def w_twist_fx(ls): return [(0, "impact", .9), (.05, "glitch", .8), (ls[0][0] + .6, "scratch", .6)]

# ===== 6. WARNA URINE =====
def w_urine(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("day", cam, t); a, l = T.ls[0]
    pop(cv, "CEK WARNA URINE", 230, T.t - .1, 84, YELLOW)
    cols = [(1, 1, .85), (1, .96, .55), (1, .88, .3), (.95, .72, .15), (.8, .5, .08)]
    for i, c in enumerate(cols):
        ag = t - (a + l * (.1 + .06 * i))
        if ag > 0: glass(cv, cam, -.8 + i * .4, 0, .4, 1.8 * back(ag / .3), c, t, ice=False)
    ptr = .15 + .7 * ((t * .25) % 1) if False else 0
    ag = t - (a + l * .4); panel(cv, "KUNING PUCAT = CUKUP", 400, ag, 50, GREEN, 860)
    if ag > .2: check(cv, 130, 400, 50, GREEN)
    ag = t - (a + l * .7); panel(cv, "KUNING PEKAT = MINUM LAGI", 515, ag, 50, ORANGE, 900)
    return cv
def w_urine_fx(ls): a, l = ls[0]; return [(0, "whoosh", .6)] + [(a + l * (.1 + .06 * i), "pop", .6) for i in range(5)] + [(a + l * .4, "ding", .6), (a + l * .7, "pop", .8)]

# ===== 7. BERLEBIHAN =====
def w_over(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("red", cam, t); a, l = T.ls[0]
    glass(cv, cam, 0, 0, .6, 3.4, WATER, t, ice=False); g = cam.p(0, .95, .6)
    for i in range(11):
        x = g[0] + (i - 5) * 24; ph = (t * 2 + i * .27) % 1; cv.line([(x, g[1] + 6), (x, g[1] + 40 + 150 * ph)], 11, (.5, .8, 1), .85 * (1 - ph * .6))
    pop(cv, "BERLEBIHAN", 220, T.t - .1, 100, RED); pop(cv, "JUGA TIDAK BAIK", 330, T.t - .6, 74, WHITE)
    panel(cv, "PENYAKIT GINJAL / JANTUNG?", 1250, t - (a + l * .4), 46, YELLOW, 900)
    ag = t - (a + l * .7)
    if ag > 0: medcross(cv, W / 2 - 330, 1390, 60 * back(ag / .4)); pop(cv, "TANYA DOKTER", 1395, ag - .1, 72, GREEN, x=W / 2 + 70)
    return cv
def w_over_fx(ls): a, l = ls[0]; return [(0, "whoosh", .6), (a + .1, "error", .5), (a + l * .4, "pop", .8), (a + l * .7, "ding", .7)]

# ===== 8. KESIMPULAN =====
def w_end(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("safe", cam, t)
    char(cv, cam, 0, .5, hero_pose(T, A=(40, 100), B=(40, 100), eyes="happy"), .75)
    if T.t < T.ls[1][0]:
        a = T.lt(0); big8(cv, W / 2, 520, 150 * back(a / .4), t)
        if a > 1.3: cross(cv, W / 2, 520, 330)
        pop(cv, "BUKAN ATURAN WAJIB", 240, a - .1, 70, WHITE)
    else:
        for i, txt in enumerate(("DENGARKAN RASA HAUS", "CEK WARNA URINE", "SESUAIKAN AKTIVITAS")):
            ag = T.lt(1) - T.ls[1][1] * (.1 + .25 * i); panel(cv, txt, 270 + i * 125, ag, 50, WHITE, 880)
            if ag > .2: check(cv, 125, 270 + i * 125, 55, GREEN)
    return cv
def w_end_fx(ls): b, m = ls[1]; return [(0, "whoosh", .6), (ls[0][0] + .3, "pop", .8), (ls[0][0] + 1.4, "error", .6)] + [(b + m * (.1 + .25 * i) + .1, "ding", .6) for i in range(3)] + [(b + m * .9, "sparkle", .5)]

# ===== 9. TEASER =====
def w_teaser(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("dusk", cam, t)
    for r in range(4):
        for c in range(3): box(cv, cam, -.04 + c * .2, .0, .45 + r * .2, .17, .07, .17, (.4, .22, .12), ry=0)
    j = char(cv, cam, -.85, .3, hero_pose(T, A=(10, 10), B=(160 + 20 * math.sin(t * 6), 10), eyes="happy"), .5)
    for dx, dy in ((-.12, 1.22), (.1, 1.18), (.0, 1.1)): px, py = j["P"](dx, dy); cv.circle(px, py, 7, REDP, INK, 2)
    pop(cv, "BESOK:", 270, T.t - .2, 96, YELLOW); pop(cv, "BENARKAH COKELAT", 390, T.t - .8, 66, WHITE); pop(cv, "BIKIN JERAWATAN?", 480, T.t - 1.2, 74, (.8, .5, .3))
    pul = 1 + .06 * math.sin(t * 7); cv.rect(W / 2 - 190 * pul, 1440, W / 2 + 190 * pul, 1440 + 110 * pul, RED, r=55); cv.text("FOLLOW", W / 2, 1495, 62 * pul, WHITE, 0)
    cv.text("Informasi umum, bukan pengganti saran dokter.", W / 2, 1800, 26, WHITE, 4, INK, .9)
    ev = T.dur - .75
    if T.t > ev: cv.im = Image.blend(cv.im, w_hook(Tm(0, 10, [(.3, 3), (3.5, 3)])).im, ease((T.t - ev) / .75))
    return cv
REDP = (.95, .3, .35)
def w_teaser_fx(ls): a, l = ls[0]; return [(0, "whoosh", .6), (a + .2, "pop", .7), (a + 1.2, "pop", .7), (a + l - .9, "pop", .8), (a + l - .3, "whoosh", .5)]

SHOTS = [
 dict(draw=w_hook, fx=w_hook_fx, lines=["Katanya, kamu wajib minum delapan gelas air putih setiap hari. Kamu pasti pernah dengar, kan? Tapi... benarkah harus tepat delapan?", "Ternyata, angka itu punya cerita yang menarik."]),
 dict(draw=w_asal, fx=w_asal_fx, lines=["Aturan delapan gelas ini sangat populer, tapi tidak ada penelitian kuat yang menetapkan angka persis itu untuk semua orang."]),
 dict(draw=w_need, fx=w_need_fx, lines=["Kebutuhan cairan setiap orang berbeda. Tergantung berat badan, aktivitas, cuaca, dan kondisi kesehatan."]),
 dict(draw=w_src, fx=w_src_fx, lines=["Dan cairan tidak hanya dari air putih. Buah, sayur, teh, kopi, dan makanan berkuah juga ikut menyumbang cairan."]),
 dict(draw=w_twist, fx=w_twist_fx, lines=["Tapi tunggu. Bukan berarti boleh cuek."]),
 dict(draw=w_urine, fx=w_urine_fx, lines=["Cara sederhana mengeceknya adalah warna urine. Kuning pucat biasanya tanda cairan cukup. Kalau kuning pekat, kamu mungkin perlu minum lebih banyak."]),
 dict(draw=w_over, fx=w_over_fx, lines=["Minum berlebihan juga tidak baik, apalagi kalau kamu punya penyakit ginjal atau jantung. Tanyakan dulu ke dokter."]),
 dict(draw=w_end, fx=w_end_fx, lines=["Jadi kesimpulannya, delapan gelas itu bukan aturan wajib.", "Dengarkan rasa haus, perhatikan warna urine, dan sesuaikan dengan aktivitasmu."]),
 dict(draw=w_teaser, fx=w_teaser_fx, lines=["Besok, kita bahas benarkah cokelat bikin jerawatan. Follow ya!"]),
]


PACKAGE = {'judul': 'Wajib 8 Gelas Air Putih Sehari? Ini Faktanya 💧', 'deskripsi': 'Katanya kita wajib minum 8 gelas air putih setiap hari. Benarkah harus tepat delapan? Ternyata angka itu punya cerita yang menarik.\n\nRingkasan: tidak ada penelitian kuat yang menetapkan angka itu untuk semua orang. Kebutuhan cairan tergantung berat badan, aktivitas, cuaca, dan kondisi kesehatan, dan cairan juga datang dari buah, sayur, minuman lain, dan makanan berkuah. Warna urine kuning pucat biasanya tanda cukup cairan. Penderita penyakit ginjal atau jantung sebaiknya bertanya ke dokter soal batas minum.\n\nInformasi umum, bukan pengganti saran dokter.\n\nBesok: benarkah cokelat bikin jerawatan? Follow ya!', 'hashtag': '#airputih #minumair #mitosvsfakta #kesehatan #tahukahkamu #edukasi #shorts #faktaunik', 'komentar': 'Sehari kamu biasanya minum berapa gelas? Jujur di komentar 👇'}
