"""Cerita 8: "Benarkah Membunyikan Jari Bikin Sendi Bermasalah?"  ->  python build.py --story story_jari"""
import math
from story import *
from story_makan import panel
from story_es import warn
from story_air import medcross

CAPCOL = dict(KREK=YELLOW, DOKTER=GREEN, TUNGGU=YELLOW, SENDI=(.6, .9, 1), CEDERA=RED)
BONE = (.96, .92, .8); FLUID = (.45, .75, 1)

def hand(cv, x, y, s, a=1.):
    for ang, ln in ((-52, .8), (-26, 1.0), (0, 1.1), (24, 1.0), (48, .85)):
        r = math.radians(ang); p0 = (x + math.sin(r) * s * .35, y - math.cos(r) * s * .35); p1 = (x + math.sin(r) * s * (.35 + ln), y - math.cos(r) * s * (.35 + ln))
        cv.line([p0, p1], s * .3, INK, a); cv.line([p0, p1], s * .22, SKIN, a)
    cv.circle(x, y, s * .5, SKIN, INK, 6, a)

# ===== 1. HOOK =====
def j_hook(T):
    t = T.t; cam = Cam(math.sin(t * .4) * .1, 1.3, -2.6 + .3 * ease(T.p())); cv = backdrop("dusk", cam, t); q = T.t >= T.ls[1][0]; a, l = T.ls[0]
    crack = (t - a) % 1.4 < .15 and T.lt(0) > l * .3
    j = char(cv, cam, 0, .2, hero_pose(T, A=(38, 100), B=(38, 100), eyes="happy" if not q else "wide", brow=0 if not q else .8), .85)
    if not q:
        pop(cv, "MEMBUNYIKAN JARI", 220, T.t - .2, 80, WHITE); pop(cv, "= BERBAHAYA?", 330, T.t - .7, 92, ORANGE)
        for k, fr in enumerate((.3, .55, .8)):
            ag = t - (a + l * fr)
            if 0 < ag < .5: cv.text("KREK!", W * (.28 + .22 * k), 760 + 40 * k, 90 * back(ag / .2), YELLOW, 10, INK)
        ag = T.lt(0) - l * .7
        if ag > 0:
            sc = back(ag / .35); cv.rect(W / 2 - 340 * sc, 600 - 70 * sc, W / 2 + 340 * sc, 600 + 70 * sc, WHITE, r=36); cv.text("NANTI SENDINYA RUSAK!", W / 2, 600, 46 * sc, INK, 0)
            cv.poly([(W / 2 - 40, 670), (W / 2 + 30, 670), (W / 2 - 5, 730)], WHITE)
    else:
        pop(cv, "APA YANG TERJADI", 220, T.lt(1) - .1, 72, WHITE); pop(cv, "DI DALAM SENDI?", 330, T.lt(1) - .5, 88, (.6, .9, 1)); cv.text("?", W / 2, 560, 240 * back((T.lt(1) - .8) / .5), YELLOW, 16, INK)
    return cv
def j_hook_fx(ls): a, l = ls[0]; return [(0, "whoosh", .7)] + [(a + l * f, "clack", .9) for f in (.3, .55, .8)] + [(a + l * .7, "pop", .8), (ls[1][0] + .1, "scratch", .5), (ls[1][0] + .8, "pop", .8)]

# ===== 2. BUNYI KREK =====
def j_joint(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("day", cam, t); a, l = T.ls[0]; f = T.f(0)
    pull = ease(clamp(f * 1.6)) * (1 - ease(clamp((f - .62) * 5)) * .8); gap = 30 + 110 * pull
    top = 760 - gap / 2; bot = 880 + gap / 2 - 0
    cv.rect(300, 540, 780, top, INK, r=60); cv.rect(310, 550, 770, top - 10, BONE, r=52)
    cv.rect(300, bot, 780, bot + 260, INK, r=60); cv.rect(310, bot + 10, 770, bot + 250, BONE, r=52)
    cv.rect(320, top, 760, bot, FLUID, .65)
    if f > .35 and f < .64: cv.circle(540, (top + bot) / 2, 16 + 70 * ease((f - .35) / .25), WHITE, INK, 5, .9)
    if .64 <= f < .76:
        ag = (f - .64) / .12
        for i in range(10): ang = i * .63; cv.circle(540 + math.cos(ang) * 130 * ag, (top + bot) / 2 + math.sin(ang) * 90 * ag, 12 * (1 - ag * .6), WHITE, INK, 3)
        cv.text("KREK!", W / 2, 400, 150 * back(ag * 2), YELLOW, 14, INK)
    pop(cv, "DI DALAM SENDI:", 190, T.t - .1, 70, WHITE)
    panel(cv, "CAIRAN PELUMAS (SINOVIAL)", 1330, t - (a + l * .15), 44, (.6, .9, 1), 880); panel(cv, "GELEMBUNG GAS TERBENTUK / PECAH", 1440, t - (a + l * .45), 42, YELLOW, 940)
    return cv
def j_joint_fx(ls): a, l = ls[0]; return [(0, "whoosh", .6), (a + l * .15, "pop", .8), (a + l * .35, "riser", .35), (a + l * .64, "clack", 1.0), (a + l * .66, "pop", .8), (a + l * .45, "pop", .7)]

# ===== 3. BELUM ADA BUKTI KUAT =====
def j_proof(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("day", cam, t); a, l = T.ls[0]
    pop(cv, "PENYEBAB RADANG SENDI?", 210, T.t - .1, 56, WHITE)
    cv.rect(260, 380, 820, 1060, INK, r=26); cv.rect(272, 392, 808, 1048, WHITE, r=22)
    for i in range(7): cv.rect(330, 450 + i * 80, 750 - (i % 3) * 90, 468 + i * 80, (.75, .78, .85), r=6)
    ag = t - (a + l * .25); mx, my = 540 + 120 * math.sin(t * 1.2), 760 + 80 * math.cos(t * 1.7)
    if ag > 0: cv.circle(mx, my, 110, WHITE, (.3, .3, .35), 14, .25); cv.line([(mx + 78, my + 78), (mx + 190, my + 190)], 26, INK)
    s2 = t - (a + l * .6)
    if s2 > 0: sc = back(s2 / .3); cv.rect(W / 2 - 330 * sc, 1160 - 70 * sc, W / 2 + 330 * sc, 1160 + 70 * sc, RED, a=.95, r=18); cv.text("BELUM TERBUKTI", W / 2, 1160, 56 * sc, WHITE, 0)
    panel(cv, "BUKTI KUAT BELUM DITEMUKAN", 1330, t - (a + l * .75), 46, YELLOW, 880)
    return cv
def j_proof_fx(ls): a, l = ls[0]; return [(0, "whoosh", .6), (a + l * .25, "pop", .7), (a + l * .6, "impact", .8), (a + l * .62, "error", .5), (a + l * .75, "pop", .7)]

# ===== 4. DOKTER 60 TAHUN =====
def j_doc(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("safe", cam, t); a, l = T.ls[0]; f = T.f(0)
    pop(cv, "SEORANG DOKTER", 210, T.t - .1, 76, WHITE)
    hand(cv, 300, 760, 190); hand(cv, 780, 760, 190)
    cv.text("KIRI", 300, 1000, 56, YELLOW, 8, INK); cv.text("KANAN", 780, 1000, 56, WHITE, 8, INK)
    if int(t * 4) % 2: cv.text("KREK!", 300, 520, 70, YELLOW, 8, INK)
    cv.text("DIBUNYIKAN", 300, 1065, 38, WHITE, 6, INK); cv.text("TIDAK", 780, 1065, 38, WHITE, 6, INK)
    n = int(60 * ease(clamp(f / .55))); cv.text(f"{n}+ TAHUN", W / 2, 1210, 96, YELLOW, 10, INK)
    ag = t - (a + l * .55)
    if ag > 0: panel(cv, "TIDAK ADA RADANG SENDI", 1330, ag, 48, GREEN, 860); check(cv, 130, 1330, 50, GREEN)
    ag = t - (a + l * .78)
    if ag > 0: panel(cv, "TAPI 1 ORANG BUKAN BUKTI CUKUP", 1440, ag, 40, YELLOW, 940)
    return cv
def j_doc_fx(ls): a, l = ls[0]; return [(0, "whoosh", .6), (a + .3, "clack", .8), (a + l * .1, "ratchet", .4), (a + l * .55, "ding", .7), (a + l * .78, "error", .4)]

# ===== 5. TWIST =====
def j_twist(T):
    t = T.t; sx, sy = shake(t, 9 * (1 - ease(T.f(0))) + 2); cam = Cam(sx * .004, 1.3 + sy * .004, -2.4); cv = backdrop("red", cam, t)
    for i in range(-2, 14):
        for yy in (60, H - 150):
            x = i * 110 - (t * 80) % 110; cv.poly([(x, yy + 90), (x + 55, yy + 90), (x + 110, yy), (x + 55, yy)], YELLOW if i % 2 else (.1, .1, .15))
    char(cv, cam, 0, 0, hero_pose(T, A=(150, 10), B=(150, 10), eyes="wide", brow=1.3, mouth=.9), .95, ORANGE)
    cv.rect(0, 0, W, H, RED, max(0, 1 - T.t * 4) * .5)
    for o, col in ((-16, (.2, 1, 1)), (16, RED), (0, WHITE)): pop(cv, "TAPI TUNGGU!", 380, T.t - .25, 108, col, 12, x=W / 2 + o * (1 + math.sin(t * 25) * .5))
    pop(cv, "BUKAN BERARTI BOLEH SEMBARANGAN", 520, T.t - .9, 44, YELLOW)
    return cv
def j_twist_fx(ls): return [(0, "impact", .9), (.05, "glitch", .8), (ls[0][0] + .6, "scratch", .6)]

# ===== 6. RISIKO =====
def j_risk(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("red", cam, t); L1 = T.t >= T.ls[1][0]
    char(cv, cam, 0, .35, hero_pose(T, A=(20, 30), B=(20, 30), eyes="wide", brow=1.0, mouth=.4), .85)
    if not L1:
        a, l = T.ls[0]
        for i, (txt, col) in enumerate((("DIPAKSA SAMPAI SAKIT = CEDERA", WHITE), ("BENGKAK / GENGGAMAN LEMAH?", WHITE))):
            ag = t - (a + l * (.1 + .3 * i)); panel(cv, txt, 270 + i * 110, ag, 42, col, 940)
            if ag > .2: warn(cv, 90, 270 + i * 110, 32)
        panel(cv, "HASIL STUDI BELUM KONSISTEN", 520, t - (a + l * .75), 46, YELLOW, 880)
    else:
        ag = T.lt(1); medcross(cv, W / 2, 440, 130 * back(ag / .4) * (1 + .05 * math.sin(t * 7)))
        pop(cv, "NYERI • BENGKAK • MACET?", 210, ag - .1, 56, YELLOW); pop(cv, "KE DOKTER", 700, ag - .5, 100, GREEN)
    return cv
def j_risk_fx(ls): a, l = ls[0]; return [(0, "whoosh", .6), (a + l * .1, "error", .6), (a + l * .4, "error", .6), (a + l * .75, "pop", .7), (ls[1][0] + .1, "pop", .9), (ls[1][0] + .6, "ding", .7)]

# ===== 7. KESIMPULAN =====
def j_end(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("safe", cam, t)
    char(cv, cam, 0, .35, hero_pose(T, A=(40, 100), B=(40, 100), eyes="happy"), .85)
    if T.t < T.ls[1][0]:
        pop(cv, "BUNYI KREK", 230, T.t - .2, 100, YELLOW); pop(cv, "UMUMNYA AMAN", 345, T.t - .7, 90, WHITE); check(cv, W / 2, 520, 110)
    else:
        for i, txt in enumerate(("JANGAN DIPAKSA", "PERHATIKAN RASA SAKIT")):
            ag = T.lt(1) - T.ls[1][1] * (.15 + .3 * i); panel(cv, txt, 280 + i * 130, ag, 52, WHITE, 880)
            if ag > .2: check(cv, 120, 280 + i * 130, 55, GREEN)
    return cv
def j_end_fx(ls): b, m = ls[1]; return [(0, "whoosh", .6), (ls[0][0] + .3, "pop", .8), (ls[0][0] + 1.2, "success", .6), (b + m * .15, "ding", .6), (b + m * .45, "ding", .6), (b + m * .9, "sparkle", .5)]

# ===== 8. TEASER =====
def j_teaser(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("dusk", cam, t)
    box(cv, cam, .35, 0, .8, 1.1, .75, .6, (.12, .12, .18))
    a, b, c, d = [cam.p(.35 + sx * .5, y, .49) for sx, y in ((-1, .1), (1, .1), (1, .7), (-1, .7))]
    cv.poly([a[:2], b[:2], c[:2], d[:2]], mixc(BLUE, PINK, .5 + .5 * math.sin(t * 6)), 4)
    j = char(cv, cam, -.55, .3, hero_pose(T, A=(10, 10), B=(160 + 20 * math.sin(t * 6), 10), eyes="wide", brow=.8), .6)
    pop(cv, "BESOK:", 250, T.t - .2, 96, YELLOW); pop(cv, "BENARKAH DUDUK DEKAT TV", 360, T.t - .8, 54, WHITE); pop(cv, "BIKIN MATA RUSAK?", 450, T.t - 1.2, 70, (.6, .9, 1))
    pul = 1 + .06 * math.sin(t * 7); cv.rect(W / 2 - 190 * pul, 1440, W / 2 + 190 * pul, 1440 + 110 * pul, RED, r=55); cv.text("FOLLOW", W / 2, 1495, 62 * pul, WHITE, 0)
    cv.text("Informasi umum, bukan pengganti saran dokter.", W / 2, 1800, 26, WHITE, 4, INK, .9)
    ev = T.dur - .75
    if T.t > ev: cv.im = Image.blend(cv.im, j_hook(Tm(0, 10, [(.3, 3), (3.5, 3)])).im, ease((T.t - ev) / .75))
    return cv
def j_teaser_fx(ls): a, l = ls[0]; return [(0, "whoosh", .6), (a + .3, "pop", .7), (a + 1.2, "pop", .7), (a + l - .9, "pop", .8), (a + l - .3, "whoosh", .5)]

SHOTS = [
 dict(draw=j_hook, fx=j_hook_fx, lines=["Ada yang suka membunyikan jari sampai krek-krek? Terus langsung diingatkan, awas, nanti sendimu rusak! Tapi... benarkah begitu?", "Mari kita lihat apa yang sebenarnya terjadi di dalam sendi."]),
 dict(draw=j_joint, fx=j_joint_fx, lines=["Sendi dikelilingi cairan pelumas yang disebut cairan sinovial. Saat sendi ditarik atau ditekuk, tekanan di dalam cairan berubah dan gelembung gas diduga terbentuk atau pecah. Itulah yang menimbulkan bunyi krek."]),
 dict(draw=j_proof, fx=j_proof_fx, lines=["Penelitian sejauh ini belum menemukan bukti kuat bahwa kebiasaan ini menyebabkan radang sendi atau arthritis."]),
 dict(draw=j_doc, fx=j_doc_fx, lines=["Bahkan ada seorang dokter yang membunyikan jari tangan kirinya selama puluhan tahun, dan tidak menemukan radang sendi. Tapi tentu saja, satu orang bukan bukti yang cukup."]),
 dict(draw=j_twist, fx=j_twist_fx, lines=["Tapi tunggu. Bukan berarti boleh sembarangan."]),
 dict(draw=j_risk, fx=j_risk_fx, lines=["Kalau kamu memaksa sendi sampai terasa sakit, itu bisa menyebabkan cedera. Beberapa studi kecil juga mengaitkan kebiasaan ini dengan bengkak atau genggaman yang lebih lemah, meski hasilnya belum konsisten.", "Kalau bunyi sendi disertai nyeri, bengkak, atau sendi terasa macet, periksa ke dokter."]),
 dict(draw=j_end, fx=j_end_fx, lines=["Jadi kesimpulannya, bunyi krek itu sendiri umumnya tidak berbahaya.", "Yang penting jangan dipaksa, dan perhatikan kalau ada rasa sakit."]),
 dict(draw=j_teaser, fx=j_teaser_fx, lines=["Besok, kita bahas benarkah duduk terlalu dekat TV bikin mata rusak. Follow ya!"]),
]

PACKAGE = dict(
 judul="Membunyikan Jari Bikin Sendi Rusak? Ini Faktanya 🤏",
 deskripsi="Suka membunyikan jari sampai krek-krek, lalu diingatkan 'nanti sendimu rusak'? Benarkah? Ayo lihat apa yang sebenarnya terjadi di dalam sendi.\n\nRingkasan: bunyi krek diduga berasal dari gelembung gas di cairan sendi. Penelitian sejauh ini belum menemukan bukti kuat bahwa kebiasaan ini menyebabkan radang sendi. Tapi jangan memaksa sendi sampai sakit, dan jika bunyi disertai nyeri, bengkak, atau sendi terasa macet, periksa ke dokter.\n\nInformasi umum, bukan pengganti saran dokter.\n\nBesok: benarkah duduk dekat TV bikin mata rusak? Follow ya!",
 hashtag="#membunyikanjari #sendi #mitosvsfakta #kesehatan #tahukahkamu #edukasi #shorts #faktaunik",
 komentar="Kamu termasuk yang hobi bunyiin jari? Jujur di komentar 👇")
