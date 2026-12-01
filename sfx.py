"""Sound effect & musik latar, disintesis 100% lewat numpy (tanpa file audio eksternal)."""
import numpy as np
SR = 44100
rng = np.random.default_rng(3)

def T(d): return np.arange(int(SR * d)) / SR
def box(x, w): return np.convolve(x, np.ones(w) / w, "same")
def tone(f0, f1, d, dec=6., kind="sin", g=1.):
    t = T(d); f = f0 * (f1 / f0) ** (t / d); ph = 2 * np.pi * np.cumsum(f) / SR
    w = np.sin(ph) if kind == "sin" else np.sign(np.sin(ph)) * .6 if kind == "sq" else 2 * np.abs(2 * ((ph / (2 * np.pi)) % 1) - 1) - 1
    return w * np.minimum(t / .004, 1) * np.exp(-dec * t) * g
def noise(d): return rng.standard_normal(int(SR * d))
def put(dst, src, at):
    i = int(at * SR)
    if i < len(dst): n = min(len(src), len(dst) - i); dst[i:i + n] += src[:n]

def whoosh(d=.6):
    t = T(d); n = noise(d); mix = np.linspace(0, 1, len(t))
    x = box(n, 70) * (1 - mix) * 4 + box(n, 9) * mix * 3
    return x * np.sin(np.pi * t / d) ** 2 * .5
def pop(): return tone(620, 190, .14, 26) * .9 + box(noise(.14), 3) * np.exp(-90 * T(.14)) * .3
def tick(): return tone(2200, 1500, .03, 140, g=.6) + noise(.03) * np.exp(-200 * T(.03)) * .2
def ratchet(n=9):
    o = np.zeros(int(SR * (.07 * n + .1)))
    for i in range(n): put(o, tick() * (.7 + .3 * (i % 2)), i * .075)
    return o
def ding(): t = T(1.1); return (tone(1318, 1318, 1.1, 4) + .5 * tone(1975, 1975, 1.1, 5) + .3 * tone(2637, 2637, 1.1, 7)) * .5
def impact(): return tone(120, 36, .6, 7, g=1.2) + box(noise(.6), 40) * np.exp(-12 * T(.6)) * 3
def riser(d=1.4):
    t = T(d); n = noise(d); x = (n - box(n, 25)) * (t / d) ** 2 * .35
    return (x + tone(180, 1500, d, -1.5, g=.25)[:len(t)] * (t / d)) * np.minimum(1, (d - t) / .05)
def error():
    o = np.zeros(int(SR * .4)); put(o, tone(190, 180, .14, 4, "sq", .5), 0); put(o, tone(150, 140, .2, 4, "sq", .5), .17); return o
def success():
    o = np.zeros(int(SR * 1.0))
    for i, f in enumerate((523, 659, 784, 1047)): put(o, tone(f, f, .5, 6, g=.55), i * .08)
    return o
def glitch():
    x = noise(.35); m = np.repeat(rng.integers(0, 2, 14), len(x) // 14 + 1)[:len(x)]
    return (x - box(x, 5)) * m * .35 + tone(90, 70, .35, 5, "sq", .25)
def scratch(): t = T(.3); return (noise(.3) - box(noise(.3), 6)) * np.exp(-6 * t) * .5 + tone(900, 200, .3, 8, "saw", .3)
def sparkle():
    o = np.zeros(int(SR * .8))
    for i in range(7): put(o, tone(rng.uniform(2200, 4200), 1500, .25, 12, g=.3), i * .055)
    return o
def clack(): return tone(320, 90, .09, 40, g=.9) + noise(.09) * np.exp(-120 * T(.09)) * .5
def boing(): t = T(.5); f = 250 + 160 * np.sin(2 * np.pi * 9 * t) * np.exp(-6 * t); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-5 * t) * .6
def tada(): return (tone(523, 523, 1, 3) + tone(659, 659, 1, 3) + tone(784, 784, 1, 3) + tone(1047, 1047, 1, 3)) * .22
def tock(): return tone(900, 500, .06, 60, g=.6)

BANK = dict(whoosh=whoosh, pop=pop, tick=tick, ratchet=ratchet, ding=ding, impact=impact, riser=riser, error=error,
            success=success, glitch=glitch, scratch=scratch, sparkle=sparkle, clack=clack, boing=boing, tada=tada, tock=tock)
_cache = {}
def get(name):
    if name not in _cache:
        a = BANK[name](); _cache[name] = a / max(1., float(np.abs(a).max()))
    return _cache[name]

def music(dur):
    """Lofi ceria 96 BPM: pad + bass + arpeggio + kick/hat tipis."""
    out = np.zeros(int(SR * dur) + SR); beat = 60 / 96
    chords = [(220, 261.6, 329.6), (174.6, 220, 261.6), (261.6, 329.6, 392), (196, 246.9, 293.7)]
    bar = 0; t0 = 0.
    while t0 < dur:
        ch = chords[bar % 4]; d = beat * 4; t = T(d)
        env = np.minimum(t / .5, 1) * np.minimum((d - t) / .5, 1)
        pad = sum(np.sin(2 * np.pi * f * t) + .3 * np.sin(2 * np.pi * f * 2 * t) for f in ch) * env * .035
        put(out, pad + np.sin(2 * np.pi * ch[0] / 2 * t) * env * .09, t0)
        for i in range(8): put(out, tone(ch[i % 3] * 2, ch[i % 3] * 2, .3, 9, "saw", .05), t0 + i * beat / 2)
        for i in range(4):
            put(out, tone(130, 45, .22, 14, g=.34), t0 + i * beat)
            put(out, (noise(.05) - box(noise(.05), 4)) * np.exp(-70 * T(.05)) * .08, t0 + i * beat + beat / 2)
        t0 += d; bar += 1
    return out[:int(SR * dur)]
