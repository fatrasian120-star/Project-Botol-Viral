"""Cerita 5: "Benarkah Kerokan Itu Ampuh?"  ->  python build.py --story story_kerokan"""
import math
from story import *
from story_makan import panel
from story_es import glass, warn

CAPCOL = dict(KEROKAN=ORANGE, DOKTER=GREEN, MEMAR=RED, OBAT=RED, TUNGGU=YELLOW, AIR=BLUE)
SKINP = (1, .8, .66); REDL = (.9, .25, .3); GOLD_K = (1, .8, .25)

def coin(cv, x, y, r=58):
    cv.circle(x, y, r, GOLD_K, INK, 6); cv.circle(x, y, r * .68, None, sh(GOLD_K, .75), 5); cv.text("500", x, y, r * .6, sh(GOLD_K, .6), 0)

def marks(cv, j, n=4, a=.9):
    for i in range(n):
        x0, y0 = j["P"](-.12 + i * .08, .98); x1, y1 = j["P"](-.16 + i * .08, .68); cv.line([(x0, y0), (x1, y1)], 7, REDL, a)

# ===== 1. HOOK =====
def k_hook(T):
    t = T.t; cam = Cam(math.sin(t * .4) * .1, 1.3, -2.6 + .3 * ease(T.p())); cv = backdrop("dusk", cam, t); q = T.t >= T.ls[1][0]
    j = char(cv, cam, 0, .2, hero_pose(T, A=(30, 90), B=(30, 90), eyes="happy" if not q else "n", brow=0 if not q else .6), .85)
    if T.lt(0) > 1.4: marks(cv, j, 4)
    cv.glow(*j["P"](0, .85), 110, ORANGE, .3)
    if not q:
        pop(cv, "KEROKAN", 220, T.t - .2, 110, ORANGE); pop(cv, "= AMPUH?", 335, T.t - .7, 100, WHITE)
        ag = T.lt(0) - 3.0
        if ag > 0:
            sc = back(ag / .35); cv.rect(W / 2 - 300 * sc, 600 - 70 * sc, W / 2 + 300 * sc, 600 + 70 * sc, WHITE, r=36); cv.text("AAH, LEGA...", W / 2, 600, 58 * sc, INK, 0)
            cv.poly([(W / 2 - 40, 670), (W / 2 + 30, 670), (W / 2 - 5, 730)], WHITE)
    else:
        pop(cv, "TIDAK SESEDERHANA", 220, T.lt(1) - .1, 70, WHITE); pop(cv, "ITU!", 330, T.lt(1) - .5, 110, YELLOW); cv.text("?", W / 2, 560, 260 * back((T.lt(1) - .8) / .5), YELLOW, 16, INK)
    return cv
def k_hook_fx(ls): return [(0, "whoosh", .7), (ls[0][0] + 1.4, "ratchet", .6), (ls[0][0] + 3.0, "pop", .8), (ls[1][0] + .1, "scratch", .5), (ls[1][0] + .8, "pop", .8)]

# ===== 2. APA ITU KEROKAN =====
def k_apa(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("day", cam, t); p = ease(T.f(0) * 1.05)
    pop(cv, "KEROKAN:", 190, T.t - .1, 84, ORANGE); pop(cv, "GOSOK KULIT SAMPAI MERAH", 290, T.t - .6, 60, WHITE)
    cv.rect(180, 650, 900, 1330, INK, r=64); cv.rect(192, 662, 888, 1318, SKINP, r=56)
    cx, cy = 0, 0
    for i in range(6):
        pr = clamp(p * 6 - i); x0, y0, x1, y1 = (280 + i * 100, 740, 250 + i * 100, 1240)
        if i % 2: y0, y1 = y1, y0
        if pr > 0:
            ex, ey = lerp(x0, x1, pr), lerp(y0, y1, pr); cv.line([(x0, y0), (ex, ey)], 20, REDL, .8); cx, cy = ex, ey
    if p < 1 and cx: coin(cv, cx, cy)
    for i, (txt, col) in enumerate((("KOIN / SENDOK", GOLD_K), ("+ MINYAK", YELLOW))): pop(cv, txt, 1440 + i * 85, T.lt(0) - 1.0 - i * 1.2, 56, col)
    return cv
def k_apa_fx(ls): a, l = ls[0]; return [(0, "whoosh", .6), (a + l * .15, "ratchet", .5), (a + l * .35, "ratchet", .5), (a + l * .55, "ratchet", .5), (a + l * .75, "ratchet", .5), (a + 1.0, "pop", .7), (a + 2.2, "pop", .7)]

# ===== 3. GARIS MERAH =====
def k_marks(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("day", cam, t); f = T.f(0)
    pop(cv, "BUKAN ANGIN KELUAR", 190, T.t - .1, 66, RED)
    for i in range(3): wind(cv, 160, 420, 330 + i * 40, t * 4 + i, .8, 9) if False else cv.pline([(x, 330 + i * 40 + math.sin(x / 40 + t * 4 + i) * 12) for x in range(180, 420, 20)], 8, WHITE, .9)
    cross(cv, 300, 370, 150)
    cv.rect(100, 700, 980, 790, INK, r=10); cv.rect(106, 706, 974, 784, (1, .85, .75)); cv.rect(100, 790, 980, 1150, INK, r=10); cv.rect(106, 796, 974, 1144, (.95, .6, .55))
    cv.text("KULIT", 190, 745, 36, INK, 0); cv.text("LAPISAN DALAM", 280, 1120, 34, INK, 0)
    cx = 200 + 680 * f
    for i in range(5):
        x = 240 + i * 150; broke = cx > x
        cv.pline([(xx, 980 + math.sin(xx / 30) * 8) for xx in range(int(x - 70), int(x + 70), 10)], 8, (.7, .1, .25), 1)
        if broke:
            ag = clamp((cx - x) / 120); 
            for k in range(9): a = k * .7 + i; cv.circle(x + math.cos(a) * 36 * ag, 980 + math.sin(a) * 30 * ag + 10 * ag, 8, REDL)
            cv.circle(x, 980, 16 * ag + 4, REDL)
    coin(cv, cx, 720, 48)
    if f > .45: pop(cv, "PEMBULUH DARAH KECIL", 1260, (f - .45) * T.ls[0][1], 58, WHITE); pop(cv, "PECAH KARENA GESEKAN", 1340, (f - .55) * T.ls[0][1], 58, RED)
    return cv
def k_marks_fx(ls): a, l = ls[0]; return [(0, "whoosh", .6), (a + .4, "pop", .7), (a + l * .4, "ratchet", .6)] + [(a + l * (.22 + .13 * i), "tick", .8) for i in range(5)] + [(a + l * .55, "pop", .8)]

# ===== 4. KENAPA LEGA =====
def k_lega(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("safe", cam, t); a, l = T.ls[0]
    j = char(cv, cam, 0, .35, hero_pose(T, A=(30, 40), B=(30, 40), eyes="happy", mouth=.1, blink=0), .85)
    cv.glow(*j["P"](0, .85), 150 + 15 * math.sin(t * 3), ORANGE, .4)
    pop(cv, "KENAPA TERASA LEGA?", 190, T.t - .1, 66, WHITE)
    for i, (txt, col) in enumerate((("EFEK HANGAT", ORANGE), ("PIJATAN", PINK), ("RASA RILEKS", BLUE))): panel(cv, txt, 290 + i * 100, t - (a + l * (.15 + .15 * i)), 52, col, 700)
    ag = t - (a + l * .62)
    panel(cv, "NYERI OTOT BERKURANG SEMENTARA", 640, ag, 40, WHITE, 940); panel(cv, "BUKTI MASIH TERBATAS", 735, t - (a + l * .8), 46, YELLOW, 800)
    return cv
def k_lega_fx(ls): a, l = ls[0]; return [(0, "whoosh", .6)] + [(a + l * (.15 + .15 * i), "pop", .8) for i in range(3)] + [(a + l * .62, "pop", .8), (a + l * .8, "error", .4)]

# ===== 5. TWIST =====
def k_twist(T):
    t = T.t; sx, sy = shake(t, 9 * (1 - ease(T.f(0))) + 2); cam = Cam(sx * .004, 1.3 + sy * .004, -2.4); cv = backdrop("red", cam, t)
    for i in range(-2, 14):
        for yy in (60, H - 150):
            x = i * 110 - (t * 80) % 110; cv.poly([(x, yy + 90), (x + 55, yy + 90), (x + 110, yy), (x + 55, yy)], YELLOW if i % 2 else (.1, .1, .15))
    char(cv, cam, 0, 0, hero_pose(T, A=(150, 10), B=(150, 10), eyes="wide", brow=1.3, mouth=.9), .95, ORANGE)
    cv.rect(0, 0, W, H, RED, max(0, 1 - T.t * 4) * .5)
    for o, col in ((-16, (.2, 1, 1)), (16, RED), (0, WHITE)): pop(cv, "TAPI TUNGGU!", 380, T.t - .25, 108, col, 12, x=W / 2 + o * (1 + math.sin(t * 25) * .5))
    pop(cv, "BUKAN OBAT PENYEBAB SAKIT", 520, T.t - .9, 50, YELLOW)
    return cv
def k_twist_fx(ls): return [(0, "impact", .9), (.05, "glitch", .8), (ls[0][0] + .6, "scratch", .6)]

# ===== 6. RISIKO =====
def k_risk(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("red", cam, t); a, l = T.ls[0]; L1 = T.t >= T.ls[1][0]
    j = char(cv, cam, 0, .35, hero_pose(T, A=(20, 30), B=(20, 30), eyes="wide", brow=1.0, mouth=.3), .85)
    if not L1:
        marks(cv, j, 5)
        for i, txt in enumerate(("KEROK KERAS = MEMAR", "ALAT KOTOR = INFEKSI")):
            ag = t - (a + l * (.1 + .35 * i)); panel(cv, txt, 270 + i * 110, ag, 52, WHITE, 900)
            if ag > .2: warn(cv, 100, 270 + i * 110, 34)
    else:
        pop(cv, "SEBAIKNYA HINDARI JIKA:", 190, T.lt(1) - .1, 56, YELLOW); b, m = T.ls[1]
        for i, txt in enumerate(("MINUM PENGENCER DARAH", "KULIT BERMASALAH", "GANGGUAN PEMBEKUAN DARAH")):
            ag = t - (b + m * (.12 + .22 * i)); panel(cv, txt, 290 + i * 100, ag, 42, WHITE, 900)
            if ag > .2: cross(cv, 105, 290 + i * 100, 40)
        pop(cv, "TANYA DOKTER", 640, t - (b + m * .8), 76, GREEN)
    return cv
def k_risk_fx(ls): a, l = ls[0]; b, m = ls[1]; return [(0, "whoosh", .6), (a + l * .1, "error", .6), (a + l * .45, "error", .6), (b + .1, "pop", .8)] + [(b + m * (.12 + .22 * i), "pop", .7) for i in range(3)] + [(b + m * .8, "ding", .7)]

# ===== 7. KESIMPULAN =====
def k_end(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("safe", cam, t)
    char(cv, cam, 0, .35, hero_pose(T, A=(40, 100), B=(40, 100), eyes="happy"), .85)
    if T.t < T.ls[1][0]:
        a, l = T.ls[0]; panel(cv, "PIJATAN NYAMAN", 290, t - (a + l * .2), 62, WHITE, 800); check(cv, 130, 290, 55, GREEN)
        panel(cv, "BUKAN OBAT", 420, t - (a + l * .55), 62, WHITE, 800); cross(cv, 130, 420, 55)
    else:
        for i, txt in enumerate(("PELAN-PELAN", "ALAT BERSIH", "GEJALA BERAT? KE DOKTER")):
            ag = T.lt(1) - T.ls[1][1] * (.1 + .25 * i); panel(cv, txt, 270 + i * 120, ag, 50, WHITE, 860)
            if ag > .2: check(cv, 130, 270 + i * 120, 55, GREEN)
    return cv
def k_end_fx(ls): a, l = ls[0]; b, m = ls[1]; return [(0, "whoosh", .6), (a + l * .2, "ding", .6), (a + l * .55, "error", .5)] + [(b + m * (.1 + .25 * i) + .1, "ding", .6) for i in range(3)] + [(b + m * .9, "sparkle", .5)]

# ===== 8. TEASER =====
def k_teaser(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("dusk", cam, t)
    for r, z in enumerate((1.3, .7)):
        for i in range(4):
            n = r * 4 + i; ag = t - (.8 + n * .18)
            if ag > 0: glass(cv, cam, -.6 + i * .4 + (r * .2), 0, z, 1.5 * back(ag / .3), (.5, .8, 1), t)
    char(cv, cam, -.85, .3, hero_pose(T, A=(10, 10), B=(160 + 20 * math.sin(t * 6), 10), eyes="happy"), .5)
    pop(cv, "BESOK:", 270, T.t - .2, 96, YELLOW); pop(cv, "BENARKAH HARUS 8 GELAS", 390, T.t - .8, 60, WHITE); pop(cv, "AIR PUTIH SEHARI?", 480, T.t - 1.2, 74, BLUE)
    pul = 1 + .06 * math.sin(t * 7); cv.rect(W / 2 - 190 * pul, 1440, W / 2 + 190 * pul, 1440 + 110 * pul, RED, r=55); cv.text("FOLLOW", W / 2, 1495, 62 * pul, WHITE, 0)
    cv.text("Informasi umum, bukan pengganti saran dokter.", W / 2, 1800, 26, WHITE, 4, INK, .9)
    ev = T.dur - .75
    if T.t > ev: cv.im = Image.blend(cv.im, k_hook(Tm(0, 10, [(.3, 3), (3.5, 3)])).im, ease((T.t - ev) / .75))
    return cv
def k_teaser_fx(ls): a, l = ls[0]; return [(0, "whoosh", .6), (a + .2, "pop", .7), (a + 1.2, "pop", .7)] + [(.8 + n * .18, "tick", .6) for n in range(8)] + [(a + l - .9, "pop", .8), (a + l - .3, "whoosh", .5)]

SHOTS = [
 dict(draw=k_hook, fx=k_hook_fx, lines=["Badan nggak enak, langsung minta dikerok! Muncul garis merah, lalu rasanya lega. Tapi... benarkah kerokan itu ampuh?", "Jawabannya ternyata nggak sesederhana itu."]),
 dict(draw=k_apa, fx=k_apa_fx, lines=["Kerokan adalah tradisi menggosok kulit dengan benda tumpul, biasanya koin atau sendok, yang diberi minyak, sampai muncul garis kemerahan."]),
 dict(draw=k_marks, fx=k_marks_fx, lines=["Garis merah itu bukan angin yang keluar. Itu adalah pembuluh darah kecil di bawah kulit yang pecah akibat gesekan."]),
 dict(draw=k_lega, fx=k_lega_fx, lines=["Lalu kenapa terasa lega? Karena ada efek hangat, pijatan, dan rasa rileks. Beberapa penelitian kecil menunjukkan nyeri otot bisa berkurang sementara, tapi buktinya masih terbatas."]),
 dict(draw=k_twist, fx=k_twist_fx, lines=["Tapi tunggu. Kerokan tidak mengobati penyebab sakitnya."]),
 dict(draw=k_risk, fx=k_risk_fx, lines=["Kerokan terlalu keras bisa membuat kulit memar, dan alat yang kotor berisiko infeksi.", "Sebaiknya hindari kerokan kalau kamu minum obat pengencer darah, kulitmu bermasalah, atau punya gangguan pembekuan darah. Tanyakan dulu ke dokter."]),
 dict(draw=k_end, fx=k_end_fx, lines=["Jadi kesimpulannya, kerokan bisa jadi pijatan yang bikin nyaman, tapi bukan obat.", "Lakukan pelan-pelan dengan alat bersih, dan kalau gejalanya berat atau tidak membaik, periksa ke dokter."]),
 dict(draw=k_teaser, fx=k_teaser_fx, lines=["Besok, kita bahas benarkah harus minum delapan gelas air putih sehari. Follow ya!"]),
]


PACKAGE = {'judul': 'Kerokan Itu Ampuh? Ini Penjelasannya (Jangan Salah Paham!) 🪙', 'deskripsi': 'Badan nggak enak, langsung minta dikerok, lalu terasa lega. Tapi benarkah kerokan itu ampuh? Jawabannya tidak sesederhana itu.\n\nRingkasan: garis merah adalah pembuluh darah kecil yang pecah akibat gesekan. Rasa lega bisa muncul dari efek hangat, pijatan, dan rileks, dengan bukti penelitian yang masih terbatas. Kerokan bukan obat penyebab sakit. Hindari atau tanyakan dokter jika minum pengencer darah, kulit bermasalah, atau punya gangguan pembekuan darah.\n\nInformasi umum, bukan pengganti saran dokter.\n\nBesok: benarkah harus minum 8 gelas air putih sehari? Follow ya!', 'hashtag': '#kerokan #masukangin #mitosvsfakta #kesehatan #tahukahkamu #edukasi #shorts', 'komentar': 'Kamu tim kerokan atau tim pijat? Tulis di komentar 👇'}
