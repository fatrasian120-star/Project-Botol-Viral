"""Cerita 4: "Apa Sih Sebenarnya Masuk Angin?"  ->  python build.py --story story_angin"""
import math
from story import *
from story_makan import panel, GREY
from story_es import warn

CAPCOL = dict(ANGIN=(.6, .9, 1), DOKTER=GREEN, KELELAHAN=YELLOW, TUNGGU=YELLOW, KEROKAN=ORANGE)
AIR = (.6, .9, 1)

def wind(cv, x0, x1, y, ph, a=.55, wd=8):
    cv.pline([(x, y + math.sin(x / 80 + ph) * 22) for x in range(int(x0), int(x1), 30)], wd, WHITE, a)

def sick(T, **kw):
    d = dict(eyes="n", brow=-1.1, mouth=.1, bob=math.sin(T.t * 2) * .5); d.update(kw); return hero_pose(T, **d)

# ===== 1. HOOK =====
def a_hook(T):
    t = T.t; cam = Cam(math.sin(t * .4) * .1, 1.3, -2.6 + .3 * ease(T.p())); cv = backdrop("dusk", cam, t); q = T.t >= T.ls[1][0]
    j = char(cv, cam, 0, .2, sick(T, A=(25, 40), B=(25, 40), mouth=talk(T) if T.on() else .1), .85)
    bx, by = j["P"](0, .8); cv.circle(bx, by, .21 * j["u"] * (1 + .04 * math.sin(t * 3)), ORANGE, INK, 5)
    hx, hy = j["head"]
    for i in range(3): a = t * 3 + i * 2.09; star(cv, hx + math.cos(a) * 190, hy - 190 + math.sin(a) * 36, 26, YELLOW)
    if T.lt(0) > .3: cv.ellipse(hx + 150, hy + 10 + (t * 60) % 40, 16, 24, AIR, INK, 3)
    for i in range(4): wind(cv, 0, 420 + 60 * i, 900 + i * 90, t * 4 + i, .35)
    if not q:
        ag = T.lt(0) - 2.0
        if ag > 0:
            sc = back(ag / .35); cv.rect(W / 2 - 360 * sc, 600 - 75 * sc, W / 2 + 360 * sc, 600 + 75 * sc, WHITE, r=36); cv.text("KAMU MASUK ANGIN!", W / 2, 600, 56 * sc, INK, 0)
            cv.poly([(W / 2 - 40, 675), (W / 2 + 30, 675), (W / 2 - 5, 735)], WHITE)
        pop(cv, "APA ITU", 220, T.t - .2, 90, WHITE); pop(cv, "MASUK ANGIN?", 330, T.t - .6, 100, AIR)
    else:
        a2 = T.lt(1); sc = back((a2 - .6) / .5)
        pop(cv, "BUKAN ISTILAH", 220, a2 - .1, 80, WHITE); pop(cv, "KEDOKTERAN RESMI", 320, a2 - .5, 80, YELLOW)
        if sc > 0:
            cv.rect(180, 480, 900, 690, INK, r=26); cv.rect(190, 490, 890, 680, (.25, .35, .8), r=22)
            cv.text("KAMUS KEDOKTERAN", W / 2, 540, 44 * sc, WHITE, 0); cv.text("MASUK ANGIN", W / 2, 625, 62 * sc, YELLOW, 6, INK)
            if a2 > 1.4: cv.line([(300, 625), (780, 625)], 12, RED); cross(cv, 840, 690, 90)
    return cv
def a_hook_fx(ls): return [(0, "whoosh", .7), (ls[0][0] + .4, "boing", .5), (ls[0][0] + 2.0, "pop", .8), (ls[1][0] + .1, "scratch", .5), (ls[1][0] + .3, "pop", .8)]

# ===== 2. GEJALA =====
SYM = [("PERUT KEMBUNG", ORANGE), ("MUAL", (.6, .9, .4)), ("BADAN PEGAL", PINK), ("PUSING", YELLOW), ("MERIANG", AIR)]
def a_gejala(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("day", cam, t); a, l = T.ls[0]
    j = char(cv, cam, 0, .35, sick(T, A=(25, 40), B=(25, 40), blink=blink(t)), .85)
    bx, by = j["P"](0, .8); cv.circle(bx, by, .21 * j["u"], ORANGE, INK, 5)
    pop(cv, "GEJALANYA:", 190, T.t - .1, 80, WHITE)
    for i, (txt, col) in enumerate(SYM):
        panel(cv, txt, 300 + i * 95, t - (a + l * (.2 + .15 * i)), 46, col, 760)
    return cv
def a_gejala_fx(ls): a, l = ls[0]; return [(0, "whoosh", .6)] + [(a + l * (.2 + .15 * i), "pop", .8) for i in range(5)]

# ===== 3. ANGIN TIDAK MENEMBUS =====
def a_angin(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("day", cam, t)
    j = char(cv, cam, .3, .35, hero_pose(T, A=(10, 10), B=(10, 10), eyes="n", brow=.4), .85)
    hx, hy = j["P"](0, .85); R = .62 * j["u"]
    cv.circle(hx, hy, R, AIR, (.3, .6, 1), 8, .18); cv.circle(hx, hy, R, None, (.4, .7, 1), 8, .8)
    for i in range(6):
        y = 760 + i * 95; ph = t * 4 + i; x_hit = hx - math.sqrt(max(0, R * R - (y - hy) ** 2)) if abs(y - hy) < R else hx - R - 40
        pts = [(x, y + math.sin(x / 80 + ph) * 18) for x in range(0, int(x_hit), 30)]
        dy = (y - hy) / R * 160 if abs(y - hy) < R else 0
        pts += [(x_hit - k * 18, pts[-1][1] + dy * k * .15 - 14 * k) for k in range(1, 6)] if pts else []
        cv.pline(pts, 9, WHITE, .75)
    pop(cv, "ANGIN TIDAK BISA", 210, T.t - .2, 78, WHITE); pop(cv, "MENEMBUS KULIT", 315, T.t - .7, 86, AIR)
    if T.lt(0) > 2: cross(cv, hx - R - 30, hy, 110)
    return cv
def a_angin_fx(ls): a, l = ls[0]; return [(0, "whoosh", .8), (a + .3, "whoosh", .4), (a + l * .55, "clack", .8), (a + l * .6, "error", .5)]

# ===== 4. PENYEBAB =====
CAUSE = [("KELELAHAN", YELLOW), ("KURANG TIDUR", BLUE), ("TELAT MAKAN", ORANGE), ("STRES", PINK), ("AWAL INFEKSI VIRUS", (.5, .95, .35))]
def a_cause(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("safe", cam, t); a, l = T.ls[0]
    char(cv, cam, 0, .35, hero_pose(T, A=(10, 10), B=(10, 10), eyes="n", brow=-.8, mouth=.15), .85, ORANGE)
    pop(cv, "PENYEBAB SEBENARNYA:", 190, T.t - .1, 62, WHITE)
    for i, (txt, col) in enumerate(CAUSE): panel(cv, txt, 300 + i * 95, t - (a + l * (.1 + .17 * i)), 46, col, 800)
    return cv
def a_cause_fx(ls): a, l = ls[0]; return [(0, "whoosh", .6)] + [(a + l * (.1 + .17 * i), "pop", .8) for i in range(5)] + [(a + l * .93, "ding", .5)]

# ===== 5. TWIST =====
def a_twist(T):
    t = T.t; sx, sy = shake(t, 9 * (1 - ease(T.f(0))) + 2); cam = Cam(sx * .004, 1.3 + sy * .004, -2.4); cv = backdrop("red", cam, t)
    for i in range(-2, 14):
        for yy in (60, H - 150):
            x = i * 110 - (t * 80) % 110; cv.poly([(x, yy + 90), (x + 55, yy + 90), (x + 110, yy), (x + 55, yy)], YELLOW if i % 2 else (.1, .1, .15))
    char(cv, cam, 0, 0, hero_pose(T, A=(150, 10), B=(150, 10), eyes="wide", brow=1.3, mouth=.9), .95, ORANGE)
    cv.rect(0, 0, W, H, RED, max(0, 1 - T.t * 4) * .5)
    for o, col in ((-16, (.2, 1, 1)), (16, RED), (0, WHITE)): pop(cv, "TAPI TUNGGU!", 380, T.t - .25, 108, col, 12, x=W / 2 + o * (1 + math.sin(t * 25) * .5))
    pop(cv, "BISA PENYAKIT LAIN", 520, T.t - .9, 64, YELLOW)
    return cv
def a_twist_fx(ls): return [(0, "impact", .9), (.05, "glitch", .8), (ls[0][0] + .6, "scratch", .6)]

# ===== 6. TANDA BAHAYA =====
DANGER = ["DEMAM TINGGI", "NYERI DADA", "SESAK NAPAS", "MUNTAH TERUS-MENERUS"]
def a_danger(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("red", cam, t); a, l = T.ls[0]; L1 = T.t >= T.ls[1][0]
    char(cv, cam, 0, .35, hero_pose(T, A=(20, 30) if not L1 else (10, 10), B=(20, 30) if not L1 else (150, 10), eyes="wide", brow=1.1, mouth=.4 if not L1 else talk(T)), .85)
    if not L1:
        pop(cv, "BUKAN SEKADAR MASUK ANGIN", 190, T.t - .1, 52, WHITE)
        for i, txt in enumerate(DANGER):
            ag = t - (a + l * (.15 + .2 * i)); panel(cv, txt, 300 + i * 100, ag, 50, WHITE, 840)
            if ag > .2: warn(cv, 120, 300 + i * 100, 34)
    else:
        ag = T.lt(1); p = 1 + .06 * math.sin(t * 7); sc = back(ag / .4) * p
        cv.rect(W / 2 - 130 * sc, 440 - 130 * sc, W / 2 + 130 * sc, 440 + 130 * sc, WHITE, r=40); cv.rect(W / 2 - 28 * sc, 440 - 100 * sc, W / 2 + 28 * sc, 440 + 100 * sc, RED); cv.rect(W / 2 - 100 * sc, 440 - 28 * sc, W / 2 + 100 * sc, 440 + 28 * sc, RED)
        pop(cv, "SEGERA PERIKSA", 190, ag - .1, 80, WHITE); pop(cv, "KE DOKTER", 290, ag - .5, 100, GREEN)
    return cv
def a_danger_fx(ls): a, l = ls[0]; return [(0, "whoosh", .6)] + [(a + l * (.15 + .2 * i), "error", .5) for i in range(4)] + [(ls[1][0] + .1, "pop", .9), (ls[1][0] + .6, "ding", .7)]

# ===== 7. KESIMPULAN =====
def a_end(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("safe", cam, t)
    char(cv, cam, 0, .35, hero_pose(T, A=(40, 100), B=(40, 100), eyes="happy"), .85)
    if T.t < T.ls[1][0]:
        pop(cv, "MASUK ANGIN =", 230, T.t - .2, 80, WHITE); pop(cv, "TUBUH KELELAHAN", 330, T.t - .7, 80, YELLOW)
    else:
        for i, txt in enumerate(("ISTIRAHAT CUKUP", "MAKAN TERATUR", "BANYAK MINUM AIR")):
            ag = T.lt(1) - T.ls[1][1] * (.1 + .25 * i); panel(cv, txt, 260 + i * 130, ag, 52, WHITE, 840)
            if ag > .2: check(cv, 130, 260 + i * 130, 55, GREEN)
    return cv
def a_end_fx(ls): a, l = ls[1]; return [(0, "whoosh", .6), (ls[0][0] + .3, "pop", .8)] + [(a + l * (.1 + .25 * i) + .1, "ding", .6) for i in range(3)] + [(a + l * .9, "sparkle", .5)]

# ===== 8. TEASER =====
def a_teaser(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("dusk", cam, t)
    for i in range(3):
        k = i * .3; cyl(cv, cam, .1 + (i - 1) * .12, .02 + .0 * i, .6 - i * .05, .2, .025, GOLD_C, rot=t * (1 + i), n=24)
    cyl(cv, cam, .1, .08, .55, .2, .025, GOLD_C, rot=t * 2, n=24)
    char(cv, cam, -.8, .3, hero_pose(T, A=(10, 10), B=(160 + 20 * math.sin(t * 6), 10), eyes="happy"), .5)
    pop(cv, "BESOK:", 300, T.t - .2, 96, YELLOW); pop(cv, "BENARKAH KEROKAN", 420, T.t - .8, 68, WHITE); pop(cv, "ITU AMPUH?", 510, T.t - 1.2, 96, ORANGE)
    pul = 1 + .06 * math.sin(t * 7); cv.rect(W / 2 - 190 * pul, 1440, W / 2 + 190 * pul, 1440 + 110 * pul, RED, r=55); cv.text("FOLLOW", W / 2, 1495, 62 * pul, WHITE, 0)
    cv.text("Informasi umum, bukan pengganti saran dokter.", W / 2, 1800, 26, WHITE, 4, INK, .9)
    ev = T.dur - .75
    if T.t > ev: cv.im = Image.blend(cv.im, a_hook(Tm(0, 10, [(.3, 3), (3.5, 3)])).im, ease((T.t - ev) / .75))
    return cv
GOLD_C = (1, .8, .25)
def a_teaser_fx(ls): a, l = ls[0]; return [(0, "whoosh", .6), (a + .2, "pop", .7), (a + 1.2, "pop", .7), (a + l - .9, "pop", .8), (a + l - .3, "whoosh", .5)]

SHOTS = [
 dict(draw=a_hook, fx=a_hook_fx, lines=["Perutmu kembung, badan pegal, kepala pusing, lalu orang bilang, wah, kamu masuk angin! Tapi... apa sih sebenarnya masuk angin itu?", "Ternyata, ini bukan diagnosis resmi dalam dunia kedokteran."]),
 dict(draw=a_gejala, fx=a_gejala_fx, lines=["Masuk angin adalah sebutan untuk sekumpulan gejala: perut kembung, mual, badan pegal, pusing, dan meriang."]),
 dict(draw=a_angin, fx=a_angin_fx, lines=["Dan anginnya sendiri tidak benar-benar masuk ke tubuhmu. Angin tidak bisa menembus kulit."]),
 dict(draw=a_cause, fx=a_cause_fx, lines=["Penyebab sebenarnya biasanya kelelahan, kurang tidur, telat makan, stres, atau awal infeksi virus."]),
 dict(draw=a_twist, fx=a_twist_fx, lines=["Tapi tunggu. Gejalanya bisa sama dengan penyakit lain."]),
 dict(draw=a_danger, fx=a_danger_fx, lines=["Kalau ada demam tinggi, nyeri dada, sesak napas, atau muntah terus-menerus, itu bukan sekadar masuk angin.", "Segera periksa ke dokter."]),
 dict(draw=a_end, fx=a_end_fx, lines=["Jadi kesimpulannya, masuk angin adalah istilah untuk tubuh yang kelelahan dan tidak fit.", "Istirahat cukup, makan teratur, dan banyak minum air."]),
 dict(draw=a_teaser, fx=a_teaser_fx, lines=["Besok, kita bahas benarkah kerokan itu ampuh. Follow ya!"]),
]


PACKAGE = {'judul': "Apa Sih Sebenarnya 'Masuk Angin'? Ternyata... 😮", 'deskripsi': "Perut kembung, badan pegal, pusing, lalu orang bilang 'kamu masuk angin'. Tapi apa sebenarnya masuk angin itu? Ternyata ini bukan diagnosis resmi dalam dunia kedokteran.\n\nRingkasan: masuk angin adalah sebutan untuk sekumpulan gejala, biasanya terkait kelelahan, kurang tidur, telat makan, stres, atau awal infeksi virus. Waspadai tanda bahaya seperti demam tinggi, nyeri dada, sesak napas, atau muntah terus-menerus, segera periksa ke dokter.\n\nInformasi umum, bukan pengganti saran dokter.\n\nBesok: benarkah kerokan itu ampuh? Follow ya!", 'hashtag': '#masukangin #mitosvsfakta #kesehatan #tahukahkamu #edukasi #shorts #faktaunik', 'komentar': "Biasanya kamu 'masuk angin' karena apa? Telat makan atau begadang? 👇"}
