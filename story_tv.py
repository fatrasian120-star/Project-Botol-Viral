"""Cerita 9: "Benarkah Duduk Dekat TV Bikin Mata Rusak?"  ->  python build.py --story story_tv"""
import math
from story import *
from story_makan import panel
from story_es import warn
from story_air import medcross

CAPCOL = dict(MATA=(.6, .9, 1), DOKTER=GREEN, TUNGGU=YELLOW, RUSAK=RED, ISTIRAHAT=GREEN)

def eye(cv, x, y, r, open_=1., red=0., look=0.):
    ry = r * .62 * open_
    if ry < 5: cv.line([(x - r, y), (x + r, y)], 14, INK); return
    cv.ellipse(x, y, r, ry, WHITE, INK, 10)
    ir = min(r * .42, ry * .95); ix = x + look * r * .2
    cv.circle(ix, y, ir, (.3, .62, .92), INK, 5); cv.circle(ix, y, ir * .5, INK); cv.circle(ix - ir * .25, y - ir * .25, ir * .18, WHITE)
    for i in range(int(red * 7)):
        yy = (i - 3) * ry * .2; cv.pline([(x - r * .95, y + yy), (x - r * .55, y + yy * .6)], 4, (.9, .25, .3), .85); cv.pline([(x + r * .95, y + yy), (x + r * .55, y + yy * .6)], 4, (.9, .25, .3), .85)

def tv(cv, cam, x, z, s, t, flick=True):
    box(cv, cam, x, 0, z, 1.1 * s, .75 * s, .5 * s, (.12, .12, .18))
    c = [cam.p(x + sx * .5 * s, y * s, z - .25 * s - .01) for sx, y in ((-1, .08), (1, .08), (1, .68), (-1, .68))]
    if None in c: return None
    cv.poly([q[:2] for q in c], mixc(BLUE, PINK, .5 + .5 * math.sin(t * 6)) if flick else BLUE, 4)
    return ((c[0][0] + c[1][0]) / 2, (c[0][1] + c[2][1]) / 2)

# ===== 1. HOOK =====
def v_hook(T):
    t = T.t; cam = Cam(math.sin(t * .4) * .1, 1.3, -2.6 + .3 * ease(T.p())); cv = backdrop("dusk", cam, t); q = T.t >= T.ls[1][0]; a, l = T.ls[0]
    tv(cv, cam, .4, .7, 1.0, t); cv.glow(W * .72, 1130, 280, BLUE, .15)
    char(cv, cam, -.5, .25, hero_pose(T, A=(10, 10), B=(10, 10), eyes="wide", brow=.3, look=(1, 0)), .85)
    if not q:
        pop(cv, "DUDUK DEKAT TV", 220, T.t - .2, 88, WHITE); pop(cv, "= MATA RUSAK?", 330, T.t - .7, 90, (.6, .9, 1))
        ag = T.lt(0) - l * .35
        if ag > 0:
            sc = back(ag / .35); cv.rect(W / 2 - 360 * sc, 600 - 70 * sc, W / 2 + 360 * sc, 600 + 70 * sc, WHITE, r=36); cv.text("JANGAN DEKAT-DEKAT TV!", W / 2, 600, 46 * sc, INK, 0)
            cv.poly([(W / 2 - 40, 670), (W / 2 + 30, 670), (W / 2 - 5, 730)], WHITE)
    else:
        pop(cv, "JAWABAN DOKTER", 220, T.lt(1) - .1, 78, WHITE); pop(cv, "MENGEJUTKAN", 330, T.lt(1) - .5, 100, YELLOW); cv.text("?", W / 2, 560, 240 * back((T.lt(1) - .8) / .5), YELLOW, 16, INK)
    return cv
def v_hook_fx(ls): a, l = ls[0]; return [(0, "whoosh", .7), (a + l * .35, "pop", .8), (ls[1][0] + .1, "scratch", .5), (ls[1][0] + .8, "pop", .8)]

# ===== 2. KATA DOKTER MATA =====
def v_fact(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("day", cam, t); a, l = T.ls[0]; f = T.f(0)
    pop(cv, "KATA DOKTER MATA:", 200, T.t - .1, 70, WHITE)
    tx = 120 + 330 * ease(clamp(f * 1.4)); eye(cv, 720, 740, 190, 1, 0, -.5)
    cv.rect(tx - 90, 640, tx + 90, 780, INK, r=20); cv.rect(tx - 80, 650, tx + 80, 770, mixc(BLUE, PINK, .5 + .5 * math.sin(t * 6)), r=14)
    for k in range(3): cv.pline([(tx + 100 + k * 30, 710 + k * 8), (tx + 130 + k * 30, 710 + k * 8)], 5, YELLOW, .8)
    ag = t - (a + l * .45)
    if ag > 0: shield = back(ag / .4); cv.circle(W / 2, 1060, 95 * shield, GREEN, INK, 8); check(cv, W / 2, 1065, 95 * shield, WHITE)
    panel(cv, "TIDAK RUSAK PERMANEN", 1260, t - (a + l * .55), 56, GREEN, 860)
    return cv
def v_fact_fx(ls): a, l = ls[0]; return [(0, "whoosh", .6), (a + l * .1, "riser", .35), (a + l * .45, "ding", .8), (a + l * .46, "success", .5), (a + l * .55, "pop", .7)]

# ===== 3. KENAPA ANAK DUDUK DEKAT =====
def v_kid(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("safe", cam, t); a, l = T.ls[0]
    c = tv(cv, cam, .45, .8, 1.0, t)
    char(cv, cam, -.15, .25, hero_pose(T, A=(10, 10), B=(10, 10), eyes="happy", look=(1, 0)), .55, ORANGE)
    if c:
        for i in range(12):
            ang = i * math.pi / 6 + t * 2; cv.pline([(c[0] + math.cos(ang) * 120, c[1] + math.sin(ang) * 120), (c[0] + math.cos(ang + .3) * 120, c[1] + math.sin(ang + .3) * 120)], 8, YELLOW)
        cv.text("FOKUS", c[0], c[1], 54, WHITE, 8, INK)
    pop(cv, "ANAK-ANAK", 210, T.t - .1, 84, YELLOW)
    panel(cv, "FOKUS KE JARAK DEKAT", 330, t - (a + l * .3), 52, WHITE, 860); panel(cv, "BERJALAN DENGAN MUDAH", 440, t - (a + l * .55), 52, GREEN, 860)
    return cv
def v_kid_fx(ls): a, l = ls[0]; return [(0, "whoosh", .6), (a + .3, "pop", .7), (a + l * .3, "pop", .8), (a + l * .55, "ding", .6)]

# ===== 4. MATA LELAH =====
def v_tired(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("day", cam, t); a, l = T.ls[0]; f = T.f(0)
    ph = (t % 4.0); op = 1 if ph > .25 else abs(ph - .125) / .125 * 1; blinkk = clamp(op)
    eye(cv, W / 2, 700, 280, blinkk, ease(f) * 1.0)
    for i in range(3): cv.circle(W / 2 + 200 + i * 40, 880 + ((t * 80 + i * 40) % 90), 10, (.5, .8, 1), INK, 2, .8)
    pop(cv, "MENATAP LAYAR LAMA", 200, T.t - .1, 68, WHITE)
    panel(cv, "KEDIP BERKURANG", 1040, t - (a + l * .25), 54, YELLOW, 780); panel(cv, "LELAH • KERING • PEGAL", 1150, t - (a + l * .45), 50, (.6, .9, 1), 860)
    ag = t - (a + l * .75); panel(cv, "BIASANYA HILANG SETELAH ISTIRAHAT", 1290, ag, 38, GREEN, 940)
    if ag > .2: check(cv, 100, 1290, 45, GREEN)
    return cv
def v_tired_fx(ls): a, l = ls[0]; return [(0, "whoosh", .6), (a + l * .25, "pop", .7), (a + l * .45, "pop", .7), (a + l * .75, "ding", .7)]

# ===== 5. TWIST =====
def v_twist(T):
    t = T.t; sx, sy = shake(t, 9 * (1 - ease(T.f(0))) + 2); cam = Cam(sx * .004, 1.3 + sy * .004, -2.4); cv = backdrop("red", cam, t)
    for i in range(-2, 14):
        for yy in (60, H - 150):
            x = i * 110 - (t * 80) % 110; cv.poly([(x, yy + 90), (x + 55, yy + 90), (x + 110, yy), (x + 55, yy)], YELLOW if i % 2 else (.1, .1, .15))
    char(cv, cam, 0, 0, hero_pose(T, A=(150, 10), B=(150, 10), eyes="wide", brow=1.3, mouth=.9), .95, ORANGE)
    cv.rect(0, 0, W, H, RED, max(0, 1 - T.t * 4) * .5)
    for o, col in ((-16, (.2, 1, 1)), (16, RED), (0, WHITE)): pop(cv, "TAPI TUNGGU!", 380, T.t - .25, 108, col, 12, x=W / 2 + o * (1 + math.sin(t * 25) * .5))
    pop(cv, "ADA SATU HAL PENTING", 520, T.t - .9, 54, YELLOW)
    return cv
def v_twist_fx(ls): return [(0, "impact", .9), (.05, "glitch", .8), (ls[0][0] + .6, "scratch", .6)]

# ===== 6. TANDA RABUN JAUH =====
def v_sign(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("red", cam, t); L1 = T.t >= T.ls[1][0]; a, l = T.ls[0]
    tv(cv, cam, .5, .5, .9, t)
    char(cv, cam, -.3, .2, hero_pose(T, A=(10, 10), B=(10, 10), eyes="n", brow=-1.1, mouth=.1, look=(1, 0)), .75)
    if not L1:
        for i, txt in enumerate(("SELALU DUDUK SANGAT DEKAT", "MENYIPITKAN MATA", "SERING PUSING")):
            ag = t - (a + l * (.12 + .18 * i)); panel(cv, txt, 250 + i * 100, ag, 46, WHITE, 900)
            if ag > .2: warn(cv, 90, 250 + i * 100, 32)
        panel(cv, "BISA TANDA RABUN JAUH", 590, t - (a + l * .72), 52, YELLOW, 860)
    else:
        ag = T.lt(1); medcross(cv, W / 2, 400, 120 * back(ag / .4) * (1 + .05 * math.sin(t * 7))); eye(cv, W / 2, 640, 120, 1)
        pop(cv, "PERIKSA KE", 190, ag - .1, 72, WHITE); pop(cv, "DOKTER MATA", 790, ag - .5, 96, GREEN)
    return cv
def v_sign_fx(ls): a, l = ls[0]; return [(0, "whoosh", .6)] + [(a + l * (.12 + .18 * i), "error", .5) for i in range(3)] + [(a + l * .72, "pop", .8), (ls[1][0] + .1, "pop", .9), (ls[1][0] + .6, "ding", .7)]

# ===== 7. ATURAN 20-20-20 =====
def v_rule(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("safe", cam, t); a, l = T.ls[0]
    pop(cv, "ATURAN 20-20-20", 210, T.t - .1, 90, YELLOW)
    for i, (num, lab, col) in enumerate((("20", "MENIT", ORANGE), ("20", "KAKI (±6 M)", BLUE), ("20", "DETIK", GREEN))):
        ag = t - (a + l * (.2 + .22 * i)); x = 190 + i * 350
        if ag < 0: continue
        sc = back(ag / .4); cv.circle(x, 620, 140 * sc, col, INK, 10); cv.text(num, x, 625, 140 * sc, WHITE, 10, INK); cv.text(lab, x, 830, 40 * sc, WHITE, 7, INK)
        if i == 2: cv.pline(arc(x, 620, 165, 165, -90, -90 + 360 * ((t * .5) % 1), 40), 12, WHITE, .9)
    ag = t - (a + l * .72); panel(cv, "LIHAT BENDA JAUH", 1000, ag, 54, WHITE, 800)
    char(cv, cam, 0, .4, hero_pose(T, A=(10, 10), B=(10, 10), eyes="happy", look=(0, -1)), .6)
    return cv
def v_rule_fx(ls): a, l = ls[0]; return [(0, "whoosh", .6)] + [(a + l * (.2 + .22 * i), "pop", .8) for i in range(3)] + [(a + l * .72, "ding", .7)]

# ===== 8. KESIMPULAN =====
def v_end(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("safe", cam, t)
    char(cv, cam, 0, .35, hero_pose(T, A=(40, 100), B=(40, 100), eyes="happy"), .85)
    if T.t < T.ls[1][0]:
        pop(cv, "BUKAN PENYEBAB", 230, T.t - .2, 84, WHITE); pop(cv, "MATA RUSAK PERMANEN", 335, T.t - .7, 62, YELLOW); check(cv, W / 2, 500, 110)
    else:
        for i, txt in enumerate(("ISTIRAHATKAN MATA", "PERIKSA JIKA TIDAK NYAMAN")):
            ag = T.lt(1) - T.ls[1][1] * (.15 + .3 * i); panel(cv, txt, 280 + i * 130, ag, 50, WHITE, 880)
            if ag > .2: check(cv, 120, 280 + i * 130, 55, GREEN)
    return cv
def v_end_fx(ls): b, m = ls[1]; return [(0, "whoosh", .6), (ls[0][0] + .3, "pop", .8), (ls[0][0] + 1.2, "success", .6), (b + m * .15, "ding", .6), (b + m * .45, "ding", .6), (b + m * .9, "sparkle", .5)]

# ===== 9. TEASER =====
def v_teaser(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("dusk", cam, t)
    cx, cy = W / 2 + 120, 1050; sw = 8 * math.sin(t * 3)
    for k in (-1, 0, 1): cv.line([(cx - 150 + k * 40, cy - 280), (cx - 150 + k * 60 + sw, cy - 400)], 22, (.3, .8, .3))
    cv.poly([(cx - 180, cy - 280), (cx - 100, cy - 290), (cx + 150, cy + 130), (cx - 270, cy + 40)][:3] + [(cx - 270, cy - 180)], (1, .55, .12), 8) if False else cv.poly([(cx - 230, cy - 290), (cx - 70, cy - 290), (cx - 150, cy + 150)], (1, .55, .12), 8)
    for k in range(3): cv.pline([(cx - 200 + k * 40, cy - 200 + k * 90), (cx - 150 + k * 20, cy - 190 + k * 90)], 6, (.8, .35, .05))
    char(cv, cam, -.75, .3, hero_pose(T, A=(10, 10), B=(160 + 20 * math.sin(t * 6), 10), eyes="happy"), .5)
    pop(cv, "BESOK:", 250, T.t - .2, 96, YELLOW); pop(cv, "BENARKAH WORTEL", 360, T.t - .8, 66, WHITE); pop(cv, "BIKIN MATA TAJAM?", 450, T.t - 1.2, 70, (1, .65, .25))
    pul = 1 + .06 * math.sin(t * 7); cv.rect(W / 2 - 190 * pul, 1440, W / 2 + 190 * pul, 1440 + 110 * pul, RED, r=55); cv.text("FOLLOW", W / 2, 1495, 62 * pul, WHITE, 0)
    cv.text("Informasi umum, bukan pengganti saran dokter.", W / 2, 1800, 26, WHITE, 4, INK, .9)
    ev = T.dur - .75
    if T.t > ev: cv.im = Image.blend(cv.im, v_hook(Tm(0, 10, [(.3, 3), (3.5, 3)])).im, ease((T.t - ev) / .75))
    return cv
def v_teaser_fx(ls): a, l = ls[0]; return [(0, "whoosh", .6), (a + .3, "pop", .7), (a + 1.2, "pop", .7), (a + l - .9, "pop", .8), (a + l - .3, "whoosh", .5)]

SHOTS = [
 dict(draw=v_hook, fx=v_hook_fx, lines=["Dari kecil kita sering diomeli, jangan duduk terlalu dekat TV, nanti matamu rusak! Tapi... benarkah begitu?", "Ternyata, jawaban dokter mungkin mengejutkan."]),
 dict(draw=v_fact, fx=v_fact_fx, lines=["Para dokter mata menyatakan, duduk dekat TV tidak menyebabkan kerusakan permanen pada mata."]),
 dict(draw=v_kid, fx=v_kid_fx, lines=["Anak-anak sering duduk dekat karena mata mereka mampu memfokuskan benda dari jarak dekat dengan mudah."]),
 dict(draw=v_tired, fx=v_tired_fx, lines=["Tapi menatap layar lama-lama bisa membuat mata lelah, kering, dan pegal, karena kita jadi lebih jarang berkedip. Biasanya gejala ini hilang setelah istirahat."]),
 dict(draw=v_twist, fx=v_twist_fx, lines=["Tapi tunggu. Ada satu hal yang perlu diperhatikan."]),
 dict(draw=v_sign, fx=v_sign_fx, lines=["Kalau anak selalu duduk sangat dekat, menyipitkan mata, atau sering mengeluh pusing, itu bisa jadi tanda rabun jauh, bukan akibat duduk dekat TV.", "Segera periksakan ke dokter mata."]),
 dict(draw=v_rule, fx=v_rule_fx, lines=["Untuk mengurangi mata lelah, coba aturan dua puluh. Setiap dua puluh menit, lihat benda sejauh sekitar enam meter, selama dua puluh detik."]),
 dict(draw=v_end, fx=v_end_fx, lines=["Jadi kesimpulannya, duduk dekat TV bukan penyebab mata rusak permanen.", "Tapi tetap beri mata waktu istirahat, dan periksa kalau ada tanda tidak nyaman."]),
 dict(draw=v_teaser, fx=v_teaser_fx, lines=["Besok, kita bahas benarkah wortel bikin mata tajam. Follow ya!"]),
]

PACKAGE = dict(
 judul="Duduk Dekat TV Bikin Mata Rusak? Ini Kata Dokter 📺",
 deskripsi="Dari kecil kita diomeli 'jangan duduk dekat TV, nanti matamu rusak!'. Benarkah? Jawaban dokter mata mungkin mengejutkan, tapi ada satu tanda yang tidak boleh diabaikan.\n\nRingkasan: duduk dekat TV tidak menyebabkan kerusakan permanen pada mata, tapi menatap layar lama bisa membuat mata lelah dan kering. Anak yang selalu duduk sangat dekat, menyipitkan mata, atau sering pusing sebaiknya diperiksakan ke dokter mata karena bisa jadi tanda rabun jauh. Coba aturan 20-20-20: tiap 20 menit, lihat benda sejauh ±6 meter selama 20 detik.\n\nInformasi umum, bukan pengganti saran dokter.\n\nBesok: benarkah wortel bikin mata tajam? Follow ya!",
 hashtag="#matasehat #duduktv #mitosvsfakta #kesehatan #tahukahkamu #edukasi #shorts #faktaunik",
 komentar="Dulu kamu juga sering diomeli soal duduk dekat TV? Ceritakan di komentar 👇")
