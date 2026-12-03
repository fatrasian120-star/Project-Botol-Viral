#!/usr/bin/env python3
"""Render video: python build.py [--fast] [--dry] [--snap 1.5,10,30]
Hasil: out/video.mp4 (1080x1920, siap upload Shorts)."""
import argparse, asyncio, os, subprocess, sys, shutil, wave
ap = argparse.ArgumentParser()
ap.add_argument("--fast", action="store_true", help="draft cepat (anti-alias rendah, 24 fps)")
ap.add_argument("--dry", action="store_true", help="tanpa suara narator (untuk tes)")
ap.add_argument("--snap", default="", help="simpan PNG pada detik tertentu, mis. 1.5,10,30")
ap.add_argument("--out", default="out")
ap.add_argument("--story", default="story", help="nama modul cerita, mis. story_air")
ap.add_argument("--voice", default=os.environ.get("VOICE", "ardi"), help="nama preset suara (lihat PRESETS) atau nama suara edge-tts")
ap.add_argument("--voicetest", action="store_true", help="buat contoh suara semua preset")
args = ap.parse_args()
if args.fast: os.environ.setdefault("SS", "1.0")
FPS = int(os.environ.get("FPS", "24" if args.fast else "30"))

import numpy as np
from PIL import Image
from multiprocessing import get_context
from engine import *
import importlib, engine, sfx
mod = importlib.import_module(args.story); Tm, SHOTS = mod.Tm, mod.SHOTS
CAPCOL = dict(KIRI=(1, .62, .2), KANAN=(.4, .95, .45), TERBALIK=(1, .32, .36)); CAPCOL.update(getattr(mod, 'CAPCOL', {}))

PRESETS = {   # nama: (suara edge-tts, kecepatan, nada)
    "ardi": ("id-ID-ArdiNeural", "+6%", "+0Hz"),            # laki-laki, standar
    "ardi_ceria": ("id-ID-ArdiNeural", "+14%", "+4Hz"),     # laki-laki, energik
    "ardi_tenang": ("id-ID-ArdiNeural", "-2%", "-4Hz"),     # laki-laki, berat & tenang
    "gadis": ("id-ID-GadisNeural", "+6%", "+0Hz"),          # perempuan, standar
    "gadis_ceria": ("id-ID-GadisNeural", "+14%", "+4Hz"),   # perempuan, energik
    "gadis_lembut": ("id-ID-GadisNeural", "+0%", "-2Hz"),   # perempuan, lembut
    "ava": ("en-US-AvaMultilingualNeural", "+6%", "+0Hz"),       # eksperimen (multibahasa)
    "andrew": ("en-US-AndrewMultilingualNeural", "+6%", "+0Hz"), # eksperimen (multibahasa)
    "emma": ("en-US-EmmaMultilingualNeural", "+6%", "+0Hz"),     # eksperimen (multibahasa)
    "brian": ("en-US-BrianMultilingualNeural", "+6%", "+0Hz"),   # eksperimen (multibahasa)
    "osman": ("ms-MY-OsmanNeural", "+6%", "+0Hz"),          # eksperimen (Melayu, laki-laki)
    "yasmin": ("ms-MY-YasminNeural", "+6%", "+0Hz"),        # eksperimen (Melayu, perempuan)
}
_sel = args.voice.strip()
VOICE, RATE, PITCH = PRESETS.get(_sel, (_sel, "+6%", "+0Hz"))
RATE, PITCH = os.environ.get("RATE", RATE), os.environ.get("PITCH", PITCH)
SR = sfx.SR; LEAD, GAP, TAIL, HALF = .3, .3, .5, .3
OUT = args.out; os.makedirs(OUT, exist_ok=True)

# ---------------- suara narator ----------------
def decode(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ar", str(SR), "-ac", "1", "-f", "s16le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float64) / 32768

def trim(x):
    idx = np.where(np.abs(x) > .012)[0]
    if len(idx) == 0: return x
    x = x[max(0, idx[0] - int(.03 * SR)): idx[-1] + int(.1 * SR)]
    x = x / max(.01, np.abs(x).max()) * .95
    return np.tanh(1.5 * x) / np.tanh(1.5)

async def tts_all(texts, voice, rate, pitch):
    import edge_tts
    for i, t in enumerate(texts):           # satu per satu + coba ulang, supaya tidak diblokir server
        for k in range(6):
            try: await edge_tts.Communicate(t, voice, rate=rate, pitch=pitch).save(f"{OUT}/v{i}.mp3"); break
            except Exception as e: print("  tts retry", i, k, str(e)[:70], flush=True); await asyncio.sleep(3 + k * 3)
        else: raise RuntimeError(f"edge-tts gagal pada kalimat {i}")

def voices(texts):
    if args.dry: return [np.zeros(int(SR * (len(t) / 14 + .4))) for t in texts]
    tries = [(VOICE, RATE, PITCH)] + ([PRESETS["ardi"]] if VOICE != PRESETS["ardi"][0] else [])
    for v in tries:
        try:
            print("Suara:", v)
            for f in os.listdir(OUT):
                if f.startswith("v") and f.endswith(".mp3"): os.remove(f"{OUT}/{f}")
            asyncio.run(tts_all(texts, *v)); return [trim(decode(f"{OUT}/v{i}.mp3")) for i in range(len(texts))]
        except Exception as e: print("!! suara gagal:", v[0], e)
    if shutil.which("espeak-ng"):
        out = []
        for i, t in enumerate(texts):
            subprocess.run(["espeak-ng", "-v", "id", "-s", "150", "-w", f"{OUT}/v{i}.wav", t], check=True); out.append(trim(decode(f"{OUT}/v{i}.wav")))
        return out
    print("!! Lanjut tanpa suara narator."); return [np.zeros(int(SR * (len(t) / 14 + .4))) for t in texts]

def voicetest():
    import edge_tts
    txt = "Halo! Ini contoh suara narator untuk video Shorts kamu. Tahukah kamu, tutup botol ternyata punya cerita yang menarik?"
    async def one(name, v, r, p):
        try: await edge_tts.Communicate(txt, v, rate=r, pitch=p).save(f"{OUT}/tes_{name}.mp3"); print("OK  ", name)
        except Exception as e: print("GAGAL", name, "-", e)
    async def run():
        for name, (v, r, p) in PRESETS.items(): await one(name, v, r, p)
    asyncio.run(run())

if args.voicetest: voicetest(); sys.exit()

# ---------------- timeline ----------------
texts = [l for s in SHOTS for l in s["lines"]]
print(f"Membuat suara ({len(texts)} kalimat)...")
vo = voices(texts); k = 0; a = 0.; SH = []
for s in SHOTS:
    ls, t = [], LEAD
    for _ in s["lines"]: d = len(vo[k]) / SR; ls.append((t, d)); t += d + GAP; k += 1
    dur = t - GAP + TAIL; SH.append(dict(s, a=a, dur=dur, ls=ls)); a += dur
TOTAL = a; NF = min(int(TOTAL * FPS), int(os.environ.get('MAXF', 10 ** 9)))
print(f"Durasi total {TOTAL:.1f} detik, {NF} frame @ {FPS} fps, supersampling {engine.S}")

def movavg(x, w): c = np.cumsum(np.pad(x, (w, 0))); return (c[w:] - c[:-w]) / w

def make_audio(path):
    n = int((TOTAL + .6) * SR); voice = np.zeros(n); fx = np.zeros(n); k = 0
    for s in SH:
        for (st, ln) in s["ls"]: sfx.put(voice, vo[k], s["a"] + st); k += 1
        for (t, name, g) in s["fx"](s["ls"]): sfx.put(fx, sfx.get(name) * g, s["a"] + t)
    env = np.clip(movavg(np.abs(voice), int(.12 * SR)) * 6, 0, 1)
    mus = sfx.music(TOTAL + .6)[:n] * (1 - .6 * env)
    fade = np.clip((TOTAL + .6 - np.arange(n) / SR) / 1.2, 0, 1)
    mix = np.tanh(1.1 * (voice + fx * .55 + mus * .6)) * .95 * fade
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())

# ---------------- teks subtitle ----------------
CAPS = []
for s in SH:
    for (st, ln), text in zip(s["ls"], s["lines"]):
        grp, cur = [], []
        for w in text.replace("...", "…").split():
            cur.append(w)
            if len(cur) >= 3 or w[-1] in ".,?!:…": grp.append(cur); cur = []
        if cur: grp.append(cur)
        tot = sum(len(" ".join(g)) for g in grp); t0 = s["a"] + st
        for g in grp:
            c = len(" ".join(g)); CAPS.append((t0, t0 + ln * c / tot, " ".join(g).upper().strip(".,:…"))); t0 += ln * c / tot

def caption(im, g):
    cur = next((c for c in CAPS if c[0] <= g < c[1] + .06), None)
    if not cur: return im
    cv = Cv(im, copy=False); txt = cur[2]
    col = next((c for k, c in CAPCOL.items() if k in txt), WHITE)
    size = min(104, 930 / (len(txt) * .78)) * lerp(.8, 1, back((g - cur[0]) / .16))
    cv.text(txt, W / 2, 1655, size, col, 15, INK)
    return cv.im
ORANGE_, GREEN_, RED_ = (1, .62, .2), (.4, .95, .45), (1, .32, .36)

_vig = None
def vignette(im):
    global _vig
    if _vig is None:
        w, h = im.size; y, x = np.mgrid[0:h, 0:w]; r = np.hypot((x - w / 2) / (w / 2), (y - h / 2) / (h / 2))
        _vig = Image.fromarray((np.clip((r - .6) / .8, 0, 1) ** 2 * 120).astype(np.uint8)), Image.new("RGB", im.size, (0, 0, 0))
    return Image.composite(_vig[1], im, _vig[0])

# ---------------- render frame ----------------
def frame_image(g):
    im = None
    for i, s in enumerate(SH):
        if not (s["a"] - HALF <= g <= s["a"] + s["dur"] + HALF): continue
        img = s["draw"](Tm(g - s["a"], s["dur"], s["ls"])).im
        if im is None: im = img; continue
        al = ease((g - (s["a"] - HALF)) / (2 * HALF)); z = lerp(1.1, 1, al); w, h = img.size; mx, my = (1 - 1 / z) / 2 * w, (1 - 1 / z) / 2 * h
        img = img.resize(img.size, Image.BILINEAR, box=(mx, my, w - mx, h - my))
        im = Image.blend(im, img, al)
        im = Image.blend(im, Image.new("RGB", im.size, (255, 255, 255)), .2 * (1 - abs(2 * al - 1)))
    im = vignette(caption(im, g))
    return im.resize((W, H), Image.LANCZOS) if engine.S != 1 else im

def render(i): return frame_image(i / FPS).tobytes()

if __name__ == "__main__":
    if args.snap:
        for t in args.snap.split(","): frame_image(float(t)).save(f"{OUT}/snap_{float(t):06.2f}.png"); print("snap", t)
        sys.exit()
    pk = getattr(mod, "PACKAGE", None)
    if pk:
        with open(f"{OUT}/paket_upload.txt", "w", encoding="utf-8") as f:
            f.write(f"JUDUL\n{pk['judul']}\n\nDESKRIPSI\n{pk['deskripsi']}\n\nHASHTAG\n{pk['hashtag']}\n\nKOMENTAR TERSEMAT (opsional)\n{pk['komentar']}\n")
    make_audio(f"{OUT}/audio.wav"); print("Audio selesai. Mulai render frame...")
    crf, preset = ("23", "veryfast") if args.fast else ("17", "medium")
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-i", f"{OUT}/audio.wav", "-c:v", "libx264", "-preset", preset, "-crf", crf, "-pix_fmt", "yuv420p", "-profile:v", "high",
                           "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", f"{OUT}/video.mp4"], stdin=subprocess.PIPE)
    with get_context("fork").Pool(os.cpu_count() or 2) as pool:
        for n, buf in enumerate(pool.imap(render, range(NF), chunksize=3)):
            ff.stdin.write(buf)
            if n % 150 == 0: print(f"  frame {n}/{NF} ({100 * n // NF}%)", flush=True)
    ff.stdin.close(); ff.wait(); print("SELESAI ->", f"{OUT}/video.mp4")
