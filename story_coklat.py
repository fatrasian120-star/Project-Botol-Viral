"""Cerita 7: "Benarkah Cokelat Bikin Jerawatan?"  ->  python build.py --story story_coklat"""
import math
from story import *
from story_makan import panel
from story_es import virus, warn, glass
from story_air import medcross

CAPCOL = dict(COKELAT=(.8, .5, .3), JERAWAT=RED, DOKTER=GREEN, TUNGGU=YELLOW, GULA=PINK)
CHOC = (.4, .22, .12); PIMP = (.95, .3, .35)

def choco(cv, cam, x, y, z, s=1.):
    for r in range(4):
        for c in range(3): box(cv, cam, x + (c - 1) * .085 * s, y, z + (r - 1.5) * .085 * s, .075 * s, .035 * s, .075 * s, CHOC)

def pimples(cv, j, n):
    for dx, dy in ((-.12, 1.22), (.1, 1.18), (0, 1.1), (-.05, 1.32), (.14, 1.28), (-.16, 1.12))[:n]:
        px, py = j["P"](dx, dy); cv.circle(px, py, 8, PIMP, INK, 2); cv.circle(px - 2, py - 2, 3, WHITE)

# ===== 1. HOOK =====
def c_hook(T):
    t = T.t; cam = Cam(math.sin(t * .4) * .1, 1.3, -2.6 + .3 * ease(T.p())); cv = backdrop("dusk", cam, t); q = T.t >= T.ls[1][0]; a, l = T.ls[0]
    j = char(cv, cam, 0, .2, hero_pose(T, A=(40, 125), B=(10, 10), eyes="wide" if q else "happy", brow=.8 if q else 0), .85)
    hw = j["W"](*j["hands"]["A"]); choco(cv, cam, hw[0], hw[1] - .03, .1, 2.2)
    pimples(cv, j, int(clamp((t - (a + l * .5)) / (l * .4)) * 6))
    if not q:
        pop(cv, "COKELAT", 220, T.t - .2, 100, (.8, .5, .3)); pop(cv, "= JERAWATAN?", 330, T.t - .7, 92, WHITE)
        ag = T.lt(0) - l * .3
        if ag > 0:
            sc = back(ag / .35); cv.rect(W / 2 - 360 * sc, 600 - 70 * sc, W / 2 + 360 * sc, 600 + 70 * sc, WHITE, r=36); cv.text("JANGAN MAKAN COKELAT!", W / 2, 600, 42 * sc, INK, 0)
            cv.poly([(W / 2 - 40, 670), (W / 2 + 30, 670), (W / 2 - 5, 730)], WHITE)
    else:
        pop(cv, "LEBIH RUMIT", 220, T.lt(1) - .1, 100, YELLOW); pop(cv, "DARI YANG KAMU KIRA", 330, T.lt(1) - .5, 64, WHITE); cv.text("?", W / 2, 560, 260 * back((T.lt(1) - .8) / .5), YELLOW, 16, INK)
    return cv
def c_hook_fx(ls): a, l = ls[0]; return [(0, "whoosh", .7), (a + l * .3, "pop", .8)] + [(a + l * (.5 + .066 * i), "tick", .7) for i in range(6)] + [(ls[1][0] + .1, "scratch", .5), (ls[1][0] + .8, "pop", .8)]

# ===== 2. PENYEBAB =====
def c_pore(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("day", cam, t); a, l = T.ls[0]; f = T.f(0)
    cv.rect(90, 840, 990, 1330, INK, r=12); cv.rect(98, 848, 982, 925, (1, .85, .75)); cv.rect(98, 925, 982, 1322, (.95, .62, .58))
    cv.rect(470, 830, 610, 1180, (.45, .18, .2))
    n = int(f * 36)
    for i in range(n): cv.circle(500 + (i % 3) * 40, 1160 - (i // 3) * 26, 15, YELLOW, INK, 2)
    if f > .25:
        for k in range(5): cv.rect(480 + k * 24, 836, 500 + k * 24, 858, (.7, .7, .75), r=3)
    if f > .45:
        for k in range(3): virus(cv, 520 + k * 36 - 20 + 6 * math.sin(t * 3 + k), 1020 - k * 50, 16, t + k, mad=True)
    if f > .55:
        r = 30 + 70 * ease((f - .55) * 2.2); cv.circle(540, 840 - r * .3, r, PIMP, INK, 6); cv.circle(540, 840 - r * .55, r * .22, WHITE)
    pop(cv, "JERAWAT MUNCUL KARENA:", 190, T.t - .1, 58, WHITE)
    panel(cv, "MINYAK + SEL KULIT MATI", 300, t - (a + l * .12), 46, YELLOW, 860); panel(cv, "BAKTERI BERKEMBANG", 400, t - (a + l * .45), 46, (.5, .95, .35), 860)
    panel(cv, "HORMON • GENETIK • STRES", 1450, t - (a + l * .72), 46, WHITE, 880)
    return cv
def c_pore_fx(ls): a, l = ls[0]; return [(0, "whoosh", .6), (a + l * .12, "pop", .8), (a + l * .25, "ratchet", .4), (a + l * .45, "pop", .8), (a + l * .6, "boing", .6), (a + l * .72, "pop", .8)]

# ===== 3. HASIL BELUM SERAGAM =====
def c_study(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("day", cam, t); a, l = T.ls[0]
    pop(cv, "HASIL PENELITIAN", 210, T.t - .1, 70, WHITE); pop(cv, "BELUM SERAGAM", 310, T.t - .5, 84, YELLOW)
    for side, (x, lab, col, st) in enumerate(((290, "ADA KAITAN", ORANGE, .35), (790, "TIDAK ADA", BLUE, .6))):
        ag = t - (a + l * st); 
        if ag > 0: cv.text(lab, x, 490, 54 * back(ag / .3), col, 8, INK)
        for i in range(3):
            g = t - (a + l * (st + .08 + .08 * i))
            if g > 0:
                sc = back(g / .3); cv.rect(x - 90 * sc, 660 + i * 190 - 80 * sc, x + 90 * sc, 660 + i * 190 + 80 * sc, INK, r=16); cv.rect(x - 82 * sc, 668 + i * 190 - 80 * sc, x + 82 * sc, 652 + i * 190 + 80 * sc, WHITE, r=12)
                for k in range(3): cv.rect(x - 55 * sc, 660 + i * 190 - 40 * sc + k * 30 * sc, x + (55 - k * 18) * sc, 660 + i * 190 - 28 * sc + k * 30 * sc, col, r=4)
    if t - (a + l * .9) > 0: cv.text("?", W / 2, 840, 220 * back((t - (a + l * .9)) / .4), YELLOW, 14, INK)
    return cv
def c_study_fx(ls): a, l = ls[0]; return [(0, "whoosh", .6), (a + l * .35, "pop", .8)] + [(a + l * (.43 + .08 * i), "pop", .6) for i in range(3)] + [(a + l * .6, "pop", .8)] + [(a + l * (.68 + .08 * i), "pop", .6) for i in range(3)] + [(a + l * .9, "scratch", .5)]

# ===== 4. GULA & SUSU =====
def c_sugar(T):
    t = T.t; cam = Cam(0, 1.3, -2.2); cv = backdrop("safe", cam, t); a, l = T.ls[0]
    pop(cv, "YANG DICURIGAI:", 220, T.t - .1, 72, WHITE)
    for i, (x, lab) in enumerate(((-.6, "GULA"), (0, "SUSU"), (.6, "COKELAT?"))):
        ag = t - (a + l * (.2 + .22 * i))
        if ag < 0: continue
        sb = back(ag / .4); cyl(cv, cam, x, 0, .3, .25, .03, (.1, .4, .35), n=20)
        if i == 0:
            for k in range(3): box(cv, cam, x + (k - 1) * .09 * sb, .03, .3, .08 * sb, .08 * sb, .08 * sb, WHITE, ry=.3 * k)
        elif i == 1: glass(cv, cam, x, .03, .3, 2.0 * sb, (.97, .97, 1), t, ice=False)
        else: choco(cv, cam, x, .03, .3, 2.0 * sb)
        g = cam.p(x, 0, .3); cv.text(lab, g[0], g[1] + 70, 44, PINK if i < 2 else YELLOW, 7, INK)
        if i < 2: warn(cv, g[0] + 120, g[1] - 160, 30)
    panel(cv, "PADA SEBAGIAN ORANG", 1450, t - (a + l * .75), 50, YELLOW, 860)
    return cv
def c_sugar_fx(ls): a, l = ls[0]; return [(0, "whoosh", .6)] + [(a + l * (.2 + .22 * i), "pop", .8) for i in range(3)] + [(a + l * .75, "ding", .5)]

# ===== 5. TWIST =====
def c_twist(T):
    t = T.t; sx, sy = shake(t, 9 * (1 - ease(T.f(0))) + 2); cam = Cam(sx * .004, 1.3 + sy * .004, -2.4); cv = backdrop("red", cam, t)
    for i in range(-2, 14):
        for yy in (60, H - 150):
            x = i * 110 - (t * 80) % 110; cv.poly([(x, yy + 90), (x + 55, yy + 90), (x + 110, yy), (x + 55, yy)], YELLOW if i % 2 else (.1, .1, .15))
    char(cv, cam, 0, 0, hero_pose(T, A=(150, 10), B=(150, 10), eyes="wide", brow=1.3, mouth=.9), .95, ORANGE)
    cv.rect(0, 0, W, H, RED, max(0, 1 - T.t * 4) * .5)
    for o, col in ((-16, (.2, 1, 1)), (16, RED), (0, WHITE)): pop(cv, "TAPI TUNGGU!", 380, T.t - .25, 108, col, 12, x=W / 2 + o * (1 + math.sin(t * 25) * .5))
    pop(cv, "KULIT SETIAP ORANG BEDA", 520, T.t - .9, 54, YELLOW)
    return cv
def c_twist_fx(ls): return [(0, "impact", .9), (.05, "glitch", .8), (ls[0][0] + .6, "scratch", .6)]

# ===== 6. TIPS =====
def c_tips(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("safe", cam, t); L0 = T.t < T.ls[1][0]; L1 = T.ls[1][0] <= T.t < T.ls[2][0]
    if L0:
        a, l = T.ls[0]; pop(cv, "CATAT POLANYA", 210, T.t - .1, 84, YELLOW)
        cv.rect(230, 330, 850, 1130, INK, r=30); cv.rect(242, 342, 838, 1118, (1, .98, .85), r=26)
        for i, (txt, ok) in enumerate((("COKELAT", 1), ("NASI GORENG", 0), ("ES KRIM", 1), ("SALAD", 0))):
            ag = t - (a + l * (.2 + .15 * i)); y = 470 + i * 150
            if ag > 0:
                cv.text(txt, 420, y, 44 * back(ag / .3), INK, 0); cv.circle(720, y, 36, PIMP if ok else (.5, .85, .4), INK, 4)
                cv.text("JERAWAT" if ok else "AMAN", 720, y + 62, 26, INK, 0)
    elif L1:
        char(cv, cam, 0, .35, hero_pose(T, A=(40, 100), B=(40, 100), eyes="happy"), .85)
        b, m = T.ls[1]
        for i, txt in enumerate(("CUCI MUKA LEMBUT", "JANGAN PEGANG / PENCET", "GANTI SARUNG BANTAL")):
            ag = t - (b + m * (.12 + .27 * i)); panel(cv, txt, 270 + i * 125, ag, 48, WHITE, 880)
            if ag > .2: check(cv, 125, 270 + i * 125, 55, GREEN)
    else:
        char(cv, cam, 0, .35, hero_pose(T, A=(20, 30), B=(20, 30), eyes="n", brow=.6), .85)
        ag = T.lt(2); medcross(cv, W / 2, 440, 130 * back(ag / .4) * (1 + .05 * math.sin(t * 7)))
        pop(cv, "MERADANG / NYERI / BEKAS?", 210, ag - .1, 56, YELLOW); pop(cv, "KE DOKTER KULIT", 700, ag - .5, 84, GREEN)
    return cv
def c_tips_fx(ls): a, l = ls[0]; b, m = ls[1]; return [(0, "whoosh", .6)] + [(a + l * (.2 + .15 * i), "pop", .8) for i in range(4)] + [(b + m * (.12 + .27 * i), "ding", .6) for i in range(3)] + [(ls[2][0] + .1, "pop", .9), (ls[2][0] + .6, "ding", .7)]

# ===== 7. KESIMPULAN =====
def c_end(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("safe", cam, t)
    j = char(cv, cam, 0, .35, hero_pose(T, A=(40, 125), B=(10, 10), eyes="happy"), .85)
    hw = j["W"](*j["hands"]["A"]); choco(cv, cam, hw[0], hw[1] - .03, .2, 1.8)
    if T.t < T.ls[1][0]:
        pop(cv, "COKELAT BUKAN", 230, T.t - .2, 84, WHITE); pop(cv, "TERSANGKA TUNGGAL", 335, T.t - .7, 74, YELLOW); check(cv, W / 2, 500, 110)
    else:
        for i, txt in enumerate(("TIDAK PERLU BERHENTI", "PERHATIKAN REAKSI KULITMU")):
            ag = T.lt(1) - T.ls[1][1] * (.15 + .3 * i); panel(cv, txt, 280 + i * 130, ag, 52, WHITE, 900)
            if ag > .2: check(cv, 110, 280 + i * 130, 55, GREEN)
    return cv
def c_end_fx(ls): b, m = ls[1]; return [(0, "whoosh", .6), (ls[0][0] + .3, "pop", .8), (ls[0][0] + 1.2, "success", .6), (b + m * .15, "ding", .6), (b + m * .45, "ding", .6), (b + m * .9, "sparkle", .5)]

# ===== 8. TEASER =====
def c_teaser(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("dusk", cam, t)
    char(cv, cam, 0, .3, hero_pose(T, A=(100, 90), B=(100, 90), eyes="wide", brow=.9, mouth=.5), .8)
    if int(t * 3) % 2: 
        sc = 1 + .08 * math.sin(t * 20); cv.poly([(W / 2 + math.cos(i * math.pi / 8) * (r := 300 if i % 2 == 0 else 190) * sc, 760 + math.sin(i * math.pi / 8) * r * .7 * sc) for i in range(16)], YELLOW, 8); cv.text("KRAK!", W / 2, 760, 110 * sc, RED, 10, INK)
    pop(cv, "BESOK:", 250, T.t - .2, 96, YELLOW); pop(cv, "BENARKAH MEMBUNYIKAN JARI", 360, T.t - .8, 54, WHITE); pop(cv, "BIKIN SENDI BERMASALAH?", 450, T.t - 1.2, 60, (.7, .9, 1))
    pul = 1 + .06 * math.sin(t * 7); cv.rect(W / 2 - 190 * pul, 1440, W / 2 + 190 * pul, 1440 + 110 * pul, RED, r=55); cv.text("FOLLOW", W / 2, 1495, 62 * pul, WHITE, 0)
    cv.text("Informasi umum, bukan pengganti saran dokter.", W / 2, 1800, 26, WHITE, 4, INK, .9)
    ev = T.dur - .75
    if T.t > ev: cv.im = Image.blend(cv.im, c_hook(Tm(0, 10, [(.3, 3), (3.5, 3)])).im, ease((T.t - ev) / .75))
    return cv
def c_teaser_fx(ls): a, l = ls[0]; return [(0, "whoosh", .6), (a + .3, "clack", .9), (a + .7, "clack", .9), (a + 1.2, "pop", .7), (a + l - .9, "pop", .8), (a + l - .3, "whoosh", .5)]

SHOTS = [
 dict(draw=c_hook, fx=c_hook_fx, lines=["Suka cokelat tapi takut jerawatan? Kamu pasti pernah dengar, makan cokelat bikin wajah jerawatan! Tapi... benarkah begitu?", "Jawabannya ternyata lebih rumit dari yang kamu kira."]),
 dict(draw=c_pore, fx=c_pore_fx, lines=["Jerawat muncul karena pori-pori tersumbat oleh minyak dan sel kulit mati, lalu bakteri ikut berkembang. Hormon, genetik, dan stres juga punya peran besar."]),
 dict(draw=c_study, fx=c_study_fx, lines=["Soal cokelat, hasil penelitian belum seragam. Sebagian studi menemukan kaitan, sebagian lainnya tidak."]),
 dict(draw=c_sugar, fx=c_sugar_fx, lines=["Yang sering dicurigai justru kandungan gula dan susu pada cokelat manis, bukan cokelatnya sendiri. Makanan bergula tinggi bisa memicu jerawat pada sebagian orang."]),
 dict(draw=c_twist, fx=c_twist_fx, lines=["Tapi tunggu. Setiap kulit punya reaksi yang berbeda."]),
 dict(draw=c_tips, fx=c_tips_fx, lines=["Kalau kamu curiga, coba catat. Perhatikan kapan jerawat muncul setelah makan makanan tertentu.", "Kebiasaan lain juga penting: cuci muka dengan lembut, jangan memegang atau memencet jerawat, dan ganti sarung bantal secara rutin.", "Kalau jerawatmu meradang, nyeri, atau meninggalkan bekas, periksa ke dokter kulit."]),
 dict(draw=c_end, fx=c_end_fx, lines=["Jadi kesimpulannya, cokelat bukan tersangka tunggal.", "Kamu tidak harus berhenti makan cokelat, cukup perhatikan reaksi kulitmu."]),
 dict(draw=c_teaser, fx=c_teaser_fx, lines=["Besok, kita bahas benarkah membunyikan jari bikin sendi bermasalah. Follow ya!"]),
]

PACKAGE = dict(
 judul="Cokelat Bikin Jerawatan? Ini Fakta yang Sebenarnya 🍫",
 deskripsi="Suka cokelat tapi takut jerawatan? Ternyata jawabannya lebih rumit dari yang kamu kira, dan ada hal yang sering dicurigai selain cokelatnya.\n\nRingkasan: jerawat muncul karena pori tersumbat, bakteri, hormon, genetik, dan stres. Hasil penelitian soal cokelat belum seragam. Gula dan susu pada cokelat manis sering dicurigai, dan reaksinya berbeda pada tiap orang. Kalau jerawat meradang, nyeri, atau meninggalkan bekas, periksa ke dokter kulit.\n\nInformasi umum, bukan pengganti saran dokter.\n\nBesok: benarkah membunyikan jari bikin sendi bermasalah? Follow ya!",
 hashtag="#cokelat #jerawat #mitosvsfakta #kesehatan #perawatankulit #tahukahkamu #edukasi #shorts",
 komentar="Kulitmu cocok atau malah jerawatan kalau makan cokelat? Ceritakan di komentar 👇")
