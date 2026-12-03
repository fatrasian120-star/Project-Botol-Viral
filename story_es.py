"""Cerita 3: "Benarkah Minum Es Bikin Batuk?"  ->  python build.py --story story_es"""
import math
from story import *
from story_makan import panel, GREY

CAPCOL = dict(VIRUS=(.5, .95, .35), BATUK=BLUE, MITOS=RED, TUNGGU=YELLOW, DOKTER=GREEN)
ICE = (.62, .86, 1)

def glass(cv, cam, x, y, z, s=1., tint=ICE, t=0., ice=True):
    cyl(cv, cam, x, y, z, .1 * s, .28 * s, tint, n=14, a=.62)
    if ice:
        for i in range(3): box(cv, cam, x + (i - 1) * .05 * s, y + (.06 + .07 * i + .008 * math.sin(t * 3 + i)) * s, z, .06 * s, .06 * s, .06 * s, (.9, .98, 1), ry=t + i, a=.95)

def virus(cv, x, y, r, t=0., col=(.45, .85, .3), mad=True):
    for i in range(12):
        a = i * math.pi / 6 + t * .5; ex, ey = x + math.cos(a) * r * 1.3, y + math.sin(a) * r * 1.3
        cv.line([(x + math.cos(a) * r * .9, y + math.sin(a) * r * .9), (ex, ey)], max(4, r * .12), INK); cv.circle(ex, ey, r * .14, col, INK, 3)
    cv.circle(x, y, r, col, INK, max(5, r * .07))
    for s_ in (-1, 1):
        cv.circle(x + s_ * r * .32, y - r * .1, r * .2, WHITE, INK, 3); cv.circle(x + s_ * r * .32, y - r * .08, r * .09, INK)
        if mad: cv.line([(x + s_ * r * .55, y - r * .42 + (0 if s_ < 0 else 0)), (x + s_ * r * .12, y - r * .3)], max(4, r * .07), INK)
    cv.pline([(x - r * .3 + i * r * .1, y + r * .38 + (r * .06 if i % 2 else 0)) for i in range(7)], max(4, r * .06), INK)

def warn(cv, x, y, s=40):
    cv.circle(x, y, s, YELLOW, INK, 5); cv.text("!", x, y + 2, s * 1.5, INK, 0)

# ===== 1. HOOK =====
def e_hook(T):
    t = T.t; cam = Cam(math.sin(t * .4) * .1, 1.3, -2.6 + .3 * ease(T.p())); cv = backdrop("day", cam, t)
    q = T.t >= T.ls[1][0]
    j = char(cv, cam, 0, .2, hero_pose(T, A=(40, 125), B=(10, 10), eyes="wide" if q else "n", brow=.8 if q else 0), .85)
    hw = j["W"](*j["hands"]["A"]); glass(cv, cam, hw[0], hw[1] - .13, .1, 1.7, t=t)
    ag = T.lt(0) - 1.0
    if ag > 0 and not q:
        sc = back(ag / .35); cv.rect(W / 2 - 330 * sc, 590 - 75 * sc, W / 2 + 330 * sc, 590 + 75 * sc, WHITE, r=36); cv.text("JANGAN MINUM ES!", W / 2, 590, 56 * sc, INK, 0)
        cv.poly([(W / 2 - 40, 660), (W / 2 + 30, 660), (W / 2 - 10, 720)], WHITE)
    pop(cv, "MINUM ES", 220, T.t - .2, 100, WHITE); pop(cv, "BIKIN BATUK?", 330, T.lt(1) - .1 if q else T.t - .7, 100, BLUE)
    if q:
        for i, (x, y) in enumerate(((.2, .35), (.8, .5), (.5, .25))): pop(cv, "UHUK!", 600 + i * 90 + 60, T.lt(1) - .4 - i * .5, 64, YELLOW, x=W * (.25 + .5 * (i % 2)))
    return cv
def e_hook_fx(ls): return [(0, "whoosh", .7), (ls[0][0] + 1.0, "pop", .8), (ls[1][0] + .2, "scratch", .5), (ls[1][0] + .6, "pop", .7), (ls[1][0] + 1.1, "pop", .7), (ls[1][0] + 1.6, "pop", .7)]

# ===== 2. MITOS: KEBETULAN =====
def e_mitos(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("day", cam, t); a, l = T.ls[0]
    pop(cv, "MITOS", 230, T.t - .2, 140, RED)
    cv.rect(110, 706, 970, 722, INK, r=8); arrowhead(cv, [(900, 714), (968, 714)], INK, 34)
    for i, (x, lab, day) in enumerate(((220, "VIRUS MASUK", "HARI 1"), (540, "MINUM ES", "HARI 2"), (860, "BATUK!", "HARI 3"))):
        ag = t - (a + l * (.18 + .27 * i))
        if ag < 0: continue
        sc = back(ag / .4); cv.text(day, x, 560, 46 * sc, WHITE, 7, INK)
        if i == 0: virus(cv, x, 714, 62 * sc, t)
        elif i == 1:
            cv.poly([(x - 50 * sc, 660), (x + 50 * sc, 660), (x + 36 * sc, 770), (x - 36 * sc, 770)], ICE, 5)
            for k in range(2): cv.rect(x - 28 + k * 30, 676 + k * 12, x - 6 + k * 30, 698 + k * 12, WHITE, .9, r=5)
        else: cv.circle(x, 714, 62 * sc, (1, .55, .5), INK, 6); cv.text("UHUK", x, 714, 30 * sc, INK, 0)
        cv.text(lab, x, 840, 38 * sc, YELLOW, 6, INK)
    pop(cv, "HANYA KEBETULAN!", 1000, T.t - (a + l * .86), 76, RED)
    char(cv, cam, 0, .3, hero_pose(T, A=(10, 10), B=(10, 10), eyes="n", brow=.6, look=(0, -1)), .55)
    return cv
def e_mitos_fx(ls): a, l = ls[0]; return [(0, "whoosh", .6), (a + l * .18, "pop", .8), (a + l * .45, "pop", .8), (a + l * .72, "pop", .8), (a + l * .86, "impact", .7), (a + l * .88, "glitch", .4)]

# ===== 3. FAKTA =====
def e_fakta(T):
    t = T.t; cam = Cam(0, 1.2, -2.0); cv = backdrop("day", cam, t)
    glass(cv, cam, 0, 0, .6, 2.6, t=t)
    if T.t < T.ls[1][0]:
        pop(cv, "PENYEBAB:", 220, T.t - .2, 90, WHITE); pop(cv, "VIRUS", 330, T.t - .6, 110, (.5, .95, .35))
        virus(cv, W / 2, 640 + 14 * math.sin(t * 3), 120 * back((T.t - .3) / .5), t)
        if T.lt(0) > T.ls[0][1] * .55: cross(cv, W / 2, 1050, 330); pop(cv, "BUKAN ES", 1250, T.lt(0) - T.ls[0][1] * .55, 100, RED)
    else:
        f = ease(T.f(1)); pop(cv, "TUBUH", 230, T.lt(1) - .1, 100, YELLOW); pop(cv, "MENGHANGATKAN", 335, T.lt(1) - .5, 90, ORANGE)
        cv.rect(150, 480, 930, 560, (0, 0, 0), .4, r=40)
        for i in range(40):
            if (i + 1) / 40 <= f: cv.rect(160 + i * 19.2, 490, 160 + (i + 1) * 19.2 + 1, 550, mixc(BLUE, ORANGE, i / 39))
        cv.text("DINGIN", 200, 620, 44, BLUE, 7, INK); cv.text("HANGAT", 880, 620, 44, ORANGE, 7, INK)
    return cv
def e_fakta_fx(ls): a, l = ls[0]; return [(0, "whoosh", .6), (a + .3, "pop", .8), (a + l * .55, "error", .7), (a + l * .57, "impact", .6), (ls[1][0] + .1, "pop", .8), (ls[1][0] + 1.0, "riser", .35), (ls[1][0] + ls[1][1] * .8, "ding", .6)]

# ===== 4. TWIST =====
def e_twist(T):
    t = T.t; sx, sy = shake(t, 9 * (1 - ease(T.f(0))) + 2); cam = Cam(sx * .004, 1.3 + sy * .004, -2.4); cv = backdrop("red", cam, t)
    for i in range(-2, 14):
        for yy in (60, H - 150):
            x = i * 110 - (t * 80) % 110; cv.poly([(x, yy + 90), (x + 55, yy + 90), (x + 110, yy), (x + 55, yy)], YELLOW if i % 2 else (.1, .1, .15))
    char(cv, cam, 0, 0, hero_pose(T, A=(150, 10), B=(150, 10), eyes="wide", brow=1.3, mouth=.9), .95, ORANGE)
    cv.rect(0, 0, W, H, RED, max(0, 1 - T.t * 4) * .5)
    for o, col in ((-16, (.2, 1, 1)), (16, RED), (0, WHITE)): pop(cv, "TAPI TUNGGU!", 380, T.t - .25, 108, col, 12, x=W / 2 + o * (1 + math.sin(t * 25) * .5))
    pop(cv, "ES TIDAK SELALU AMAN", 520, T.t - .9, 60, YELLOW)
    return cv
def e_twist_fx(ls): return [(0, "impact", .9), (.05, "glitch", .8), (ls[0][0] + .6, "scratch", .6)]

# ===== 5. KONDISI TERTENTU =====
def e_cond(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("day", cam, t); L2 = T.t >= T.ls[2][0]; L1 = T.ls[1][0] <= T.t < T.ls[2][0]
    j = char(cv, cam, 0, .3, hero_pose(T, A=(40, 125) if L1 else (10, 10), B=(10, 10), eyes="wide" if L1 else "n", brow=-1.1 if not L1 else .8, mouth=.5 if not L1 else talk(T)), .9)
    if T.t < T.ls[1][0]:
        nx, ny = j["P"](0, 1.08); cv.glow(nx, ny, 90, RED, .7 + .2 * math.sin(t * 8))
        pop(cv, "TENGGOROKAN RADANG", 230, T.t - .2, 66, RED); pop(cv, "ES TERASA PERIH", 320, T.t - .8, 70, WHITE)
        pop(cv, "UHUK!", 600, T.lt(0) - 1.4, 80, YELLOW, x=W * .75)
    elif L1:
        hw = j["W"](*j["hands"]["A"]); glass(cv, cam, hw[0], hw[1] - .13, .25, 1.7, (.65, .55, .3), t, ice=False)
        gx, gy = j["P"](*j["hands"]["A"])
        for i in range(7):
            a = t * 1.4 + i * .9; vx, vy = gx + math.cos(a) * (150 + 20 * i % 3), gy - 40 + math.sin(a * 1.3) * 120; virus(cv, vx, vy, 22, t + i, (.55, .8, .3), True)
        pop(cv, "ES TIDAK BERSIH", 230, T.lt(1) - .1, 80, RED); pop(cv, "KUMAN = SAKIT PERUT", 325, T.lt(1) - .7, 62, WHITE)
    else:
        for i, txt in enumerate(("KEBERSIHAN ES", "BANYAKNYA GULA", "KONDISI TENGGOROKAN")):
            ag = T.lt(2) - T.ls[2][1] * (.15 + .27 * i); panel(cv, txt, 250 + i * 130, ag, 48, WHITE, 860)
            if ag > .2: warn(cv, 130, 250 + i * 130, 34)
    return cv
def e_cond_fx(ls): a, l = ls[2]; return [(0, "whoosh", .5), (ls[0][0] + .3, "boing", .5), (ls[0][0] + 1.4, "pop", .7), (ls[1][0] + .1, "error", .6), (ls[1][0] + .8, "glitch", .3)] + [(a + l * (.15 + .27 * i), "pop", .8) for i in range(3)]

# ===== 6. KESIMPULAN =====
def e_end(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("safe", cam, t)
    j = char(cv, cam, 0, .3, hero_pose(T, A=(40, 125), B=(10, 10), eyes="happy"), .85)
    hw = j["W"](*j["hands"]["A"]); glass(cv, cam, hw[0], hw[1] - .13, .2, 1.6, t=t)
    if T.t < T.ls[1][0]:
        pop(cv, "ES BUKAN PENYEBAB", 230, T.t - .2, 70, WHITE); pop(cv, "LANGSUNG BATUK", 320, T.t - .7, 80, GREEN); check(cv, W / 2, 470, 120)
    else:
        for i, txt in enumerate(("JAGA KEBERSIHAN", "JANGAN BERLEBIHAN", "BATUK LAMA? KE DOKTER")):
            ag = T.lt(1) - T.ls[1][1] * (.12 + .27 * i); panel(cv, txt, 250 + i * 130, ag, 50, WHITE, 880)
            if ag > .2: check(cv, 130, 250 + i * 130, 55, GREEN)
    return cv
def e_end_fx(ls): a, l = ls[1]; return [(0, "whoosh", .6), (ls[0][0] + .3, "pop", .8), (ls[0][0] + 1.0, "success", .6)] + [(a + l * (.12 + .27 * i) + .1, "ding", .6) for i in range(3)] + [(a + l * .9, "sparkle", .5)]

# ===== 7. TEASER =====
def e_teaser(T):
    t = T.t; cam = Cam(0, 1.3, -2.4); cv = backdrop("dusk", cam, t)
    j = char(cv, cam, 0, .3, hero_pose(T, A=(35, 130), B=(35, 130), eyes="n", brow=-.6, walk=0), .8)
    for i in range(7):
        y = 800 + i * 70; ph = t * 4 + i
        cv.pline([(x, y + math.sin(x / 90 + ph) * 28) for x in range(60 if i % 2 else 140, 1020, 40)], 8, WHITE, .5)
    pop(cv, "BESOK:", 250, T.t - .2, 96, YELLOW); pop(cv, "APA SIH SEBENARNYA", 370, T.t - .8, 66, WHITE); pop(cv, "MASUK ANGIN?", 470, T.t - 1.2, 96, (.6, .9, 1))
    pul = 1 + .06 * math.sin(t * 7); cv.rect(W / 2 - 190 * pul, 1440, W / 2 + 190 * pul, 1440 + 110 * pul, RED, r=55); cv.text("FOLLOW", W / 2, 1495, 62 * pul, WHITE, 0)
    cv.text("Informasi umum, bukan pengganti saran dokter.", W / 2, 1800, 26, WHITE, 4, INK, .9)
    ev = T.dur - .75
    if T.t > ev: cv.im = Image.blend(cv.im, e_hook(Tm(0, 10, [(.3, 3), (3.5, 3)])).im, ease((T.t - ev) / .75))
    return cv
def e_teaser_fx(ls): a, l = ls[0]; return [(0, "whoosh", .6), (a + .2, "pop", .7), (a + 1.2, "pop", .7), (a + l - .9, "pop", .8), (a + l - .3, "whoosh", .5)]

SHOTS = [
 dict(draw=e_hook, fx=e_hook_fx, lines=["Dari kecil kita sering dilarang, jangan minum es, nanti batuk! Tapi... benarkah es yang bikin batuk?", "Jawabannya mungkin beda dari yang kamu kira."]),
 dict(draw=e_mitos, fx=e_mitos_fx, lines=["Mitos ini muncul karena kebetulan. Orang biasanya mulai batuk setelah minum es, padahal virusnya sudah masuk beberapa hari sebelumnya."]),
 dict(draw=e_fakta, fx=e_fakta_fx, lines=["Batuk dan pilek disebabkan oleh virus, bukan oleh dinginnya minuman. Penelitian belum menemukan bukti kuat bahwa minuman dingin menyebabkan infeksi.", "Minuman dingin hanya sebentar melewati tenggorokan, lalu tubuhmu menghangatkannya."]),
 dict(draw=e_twist, fx=e_twist_fx, lines=["Tapi tunggu. Bukan berarti es selalu aman."]),
 dict(draw=e_cond, fx=e_cond_fx, lines=["Kalau tenggorokanmu sedang radang, minuman dingin bisa terasa perih dan memicu batuk karena iritasi.", "Selain itu, es dari air yang tidak bersih bisa membawa kuman penyebab sakit perut.", "Jadi yang perlu diperhatikan: kebersihan es, banyaknya gula, dan kondisi tenggorokanmu."]),
 dict(draw=e_end, fx=e_end_fx, lines=["Jadi kesimpulannya, es bukan penyebab langsung batuk.", "Yang penting jaga kebersihan, jangan berlebihan, dan kalau batuk tidak kunjung reda, periksa ke dokter."]),
 dict(draw=e_teaser, fx=e_teaser_fx, lines=["Besok, kita bahas apa sebenarnya masuk angin itu. Follow ya!"]),
]


PACKAGE = {'judul': 'Minum Es Bikin Batuk? Ini Jawaban yang Sebenarnya 🧊', 'deskripsi': 'Dari kecil kita sering dilarang minum es karena katanya bikin batuk. Benarkah? Ternyata jawabannya tidak sesederhana itu, dan ada hal yang tetap perlu diwaspadai.\n\nRingkasan: batuk dan pilek disebabkan virus, bukan dinginnya minuman. Tapi tenggorokan yang sedang radang dan es yang tidak bersih tetap bisa jadi masalah.\n\nInformasi umum, bukan pengganti saran dokter. Kalau batuk tidak kunjung reda, periksa ke dokter.\n\nBesok: apa sih sebenarnya masuk angin? Follow ya!', 'hashtag': '#mitosvsfakta #minumes #batuk #kesehatan #tahukahkamu #edukasi #shorts #faktaunik', 'komentar': 'Kamu dulu pernah dilarang minum es juga? Apa alasan yang orang tuamu bilang? 👇'}
