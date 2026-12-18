#!/usr/bin/env python3
"""Prépare la pub Vander (HyperFrames) : images détourées, photos, polices, logo, musique.

    python3 boutique/outils/pub_vander.py
    cd boutique/videos/pub-vander && npx hyperframes render -o ../sortie/vander-pub-20s.mp4

La composition est dans boutique/videos/pub-vander/index.html.
La musique est synthétisée ici (aucun service payant) : 120 BPM, la mineur.
"""
import shutil
import subprocess
import urllib.request
import wave
from pathlib import Path

import cv2
import numpy as np
from PIL import Image
from scipy.signal import butter, sosfilt, fftconvolve

RACINE = Path(__file__).resolve().parents[2]
PHOTOS = RACINE / "photos" / "ensemble-gilet-reversible"
PROJET = RACINE / "boutique" / "videos" / "pub-vander"
A = PROJET / "assets"
COULEURS = ["kaki", "noir", "bordeaux", "marine", "gris", "marron"]


# ------------------------------------------------------------------ images

def detourer(chemin):
    """Gilet photographié sur fond gris #F0F0F0 -> RGBA recadré au plus près."""
    im = cv2.imread(str(chemin))
    px = im.astype(np.int16)
    d = np.abs(px - 240).max(axis=2)
    neutre = (px.max(axis=2) - px.min(axis=2) < 7) & (px.min(axis=2) > 206)  # ombre grise sous le gilet
    fond = ((d < 9) | neutre).astype(np.uint8)
    _, lab = cv2.connectedComponents(fond)
    bord = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    m = (~np.isin(lab, list(bord))).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, lab2, st, _ = cv2.connectedComponentsWithStats(m)
    k = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
    m = np.where(lab2 == k, 255, 0).astype(np.uint8)
    m = cv2.GaussianBlur(cv2.erode(m, np.ones((3, 3), np.uint8)), (5, 5), 0)
    rgba = cv2.cvtColor(im, cv2.COLOR_BGR2RGBA)
    rgba[..., 3] = m
    out = Image.fromarray(rgba)
    return out.crop(out.getbbox())


def webp(im, chemin, hauteur):
    im = im.resize((round(im.width * hauteur / im.height), hauteur), Image.LANCZOS)
    im.save(chemin, "WEBP", quality=90, method=6)


def jpg(src, chemin, hauteur=1920):
    im = Image.open(src).convert("RGB")
    im = im.resize((round(im.width * hauteur / im.height), hauteur), Image.LANCZOS)
    im.save(chemin, "JPEG", quality=88, optimize=True, progressive=True)


def images():
    (A / "gilets").mkdir(parents=True, exist_ok=True)
    (A / "photos").mkdir(parents=True, exist_ok=True)
    f = lambda c, n: PHOTOS / f"ensemble-gilet-reversible-{c}-{n}.jpg"
    for c in COULEURS:
        webp(detourer(f(c, "7-gilet-ouvert")), A / "gilets" / f"{c}-ouvert.webp", 1400)
    webp(detourer(f("kaki", "6-gilet-seul")), A / "gilets" / "kaki-face.webp", 1400)
    webp(detourer(f("kaki", "3-cote-clair")), A / "gilets" / "kaki-clair.webp", 1400)
    for c, n in [("kaki", "1-face"), ("kaki", "2-ouvert"), ("kaki", "5-a-plat"), ("bordeaux", "1-face"),
                 ("marine", "1-face"), ("gris", "2-ouvert"), ("noir", "1-face"), ("marron", "2-ouvert"),
                 ("kaki", "4-dos")]:
        jpg(f(c, n), A / "photos" / f"{c}-{n}.jpg")
    lineup = Image.open(RACINE / "boutique" / "theme-images" / "vander-gilets-6-couleurs.jpg").convert("RGB")
    lineup.resize((2160, round(lineup.height * 2160 / lineup.width)), Image.LANCZOS).save(
        A / "photos" / "six-gilets.jpg", "JPEG", quality=88, optimize=True)
    shutil.copy(RACINE / "boutique" / "charte" / "vander-logo-creme.png", A / "logo-creme.png")
    # grain : tuile de bruit fixe (déterministe)
    rng = np.random.default_rng(7)
    g = (128 + rng.normal(0, 38, (512, 512))).clip(0, 255).astype(np.uint8)
    Image.fromarray(g, "L").save(A / "grain.png")


def polices():
    (A / "fonts").mkdir(parents=True, exist_ok=True)
    src = Path("/tmp/claude-0/s/934577054897/scratchpad/charte/project/fonts")
    for n in ["Cormorant-SemiBold", "Cormorant-SemiBoldItalic", "NunitoSans"]:
        dst = A / "fonts" / f"{n}.woff2"
        if not dst.exists():
            shutil.copy(src / f"{n}.woff2", dst)
    (A / "vendor").mkdir(parents=True, exist_ok=True)
    gs = A / "vendor" / "gsap.min.js"
    if not gs.exists():
        urllib.request.urlretrieve("https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js", gs)


# ------------------------------------------------------------------ musique

SR = 44100
DUREE = 20.0
BPM = 120
B = 60 / BPM  # 0,5 s


def note(n):  # n = numéro MIDI
    return 440.0 * 2 ** ((n - 69) / 12)


def filtre(x, f, kind="low", ordre=2):
    sos = butter(ordre, f, btype=kind, fs=SR, output="sos")
    return sosfilt(sos, x)


def env_adsr(n, a, r, sustain_len):
    e = np.ones(n)
    na, nr = int(a * SR), int(r * SR)
    e[:na] = np.linspace(0, 1, na) if na else 1
    s_end = min(n, int(sustain_len * SR))
    if s_end < n:
        e[s_end:] = np.exp(-np.arange(n - s_end) / max(1, nr) * 5)
    return e


def placer(piste, son, t, gain=1.0):
    i = int(t * SR)
    if i >= len(piste):
        return
    j = min(len(piste), i + len(son))
    piste[i:j] += son[: j - i] * gain


def scie(f, n, detune=0.0):
    t = np.arange(n) / SR
    ph = (f * (1 + detune) * t) % 1.0
    return 2 * ph - 1


def kick():
    n = int(0.45 * SR)
    t = np.arange(n) / SR
    f = 45 + 110 * np.exp(-t * 28)
    ph = 2 * np.pi * np.cumsum(f) / SR
    k = np.sin(ph) * np.exp(-t * 7.5)
    k[:200] += np.random.default_rng(1).normal(0, 0.4, 200) * np.linspace(1, 0, 200)
    return np.tanh(k * 1.6)


def clap():
    rng = np.random.default_rng(2)
    n = int(0.35 * SR)
    t = np.arange(n) / SR
    bruit = filtre(rng.normal(0, 1, n), [900, 3200], "band")
    e = np.zeros(n)
    for d in (0, 0.011, 0.022):
        i = int(d * SR)
        e[i:] += np.exp(-(t[: n - i]) * 38)
    e += 0.35 * np.exp(-t * 9)
    return bruit * e * 0.8


def hat(ouvert=False, seed=3):
    rng = np.random.default_rng(seed)
    n = int((0.25 if ouvert else 0.06) * SR)
    t = np.arange(n) / SR
    return filtre(rng.normal(0, 1, n), 7500, "high") * np.exp(-t * (14 if ouvert else 70)) * 0.5


def impact(long=1.6):
    rng = np.random.default_rng(4)
    n = int(long * SR)
    t = np.arange(n) / SR
    f = 30 + 90 * np.exp(-t * 6)
    boom = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.8)
    crash = filtre(rng.normal(0, 1, n), 2500, "high") * np.exp(-t * 4) * 0.25
    return np.tanh((boom + crash) * 1.3)


def whoosh(d=0.5, seed=5, montant=True):
    rng = np.random.default_rng(seed)
    n = int(d * SR)
    x = rng.normal(0, 1, n)
    out = np.zeros(n)
    blocs = 32
    for b in range(blocs):
        a, z = b * n // blocs, (b + 1) * n // blocs
        p = b / (blocs - 1)
        fc = 400 + (5000 if montant else 2500) * (p if montant else 1 - p)
        out[a:z] = filtre(x[max(0, a - 2000):z], [fc * 0.6, min(fc * 1.6, 18000)], "band")[-(z - a):]
    e = np.sin(np.linspace(0, np.pi, n)) ** 2
    return out * e * 0.5


def tick(seed=6):
    n = int(0.03 * SR)
    t = np.arange(n) / SR
    return np.sin(2 * np.pi * 2600 * t) * np.exp(-t * 180) * 0.35


def riser(d):
    rng = np.random.default_rng(8)
    n = int(d * SR)
    t = np.arange(n) / SR
    p = t / d
    bruit = filtre(rng.normal(0, 1, n), 3000, "high") * p ** 2 * 0.35
    f = 220 + 660 * p ** 2
    ton = np.sin(2 * np.pi * np.cumsum(f) / SR) * p ** 3 * 0.12
    return bruit + ton


def reverb(x, duree=1.6, mix=0.25, seed=9):
    rng = np.random.default_rng(seed)
    n = int(duree * SR)
    ir = rng.normal(0, 1, n) * np.exp(-np.arange(n) / SR * (6.9 / duree))
    ir = filtre(ir, 5000, "low")
    ir /= np.sqrt(np.sum(ir ** 2))
    w = fftconvolve(x, ir)[: len(x)]
    return x * (1 - mix) + w * mix


def musique(chemin):
    n = int((DUREE + 0.1) * SR)
    batterie, basse, nappe, sfx = (np.zeros(n) for _ in range(4))
    # Am7 - Fmaj7 - Cmaj7 - Em7, une mesure (2 s) chacun
    accords = [[57, 60, 64, 67], [53, 57, 60, 64], [48, 55, 59, 64], [52, 55, 59, 62]]
    racines = [33, 29, 36, 28]
    for m in range(10):
        t0 = m * 4 * B
        acc = accords[m % 4]
        nn = int(2.3 * SR)
        v = np.zeros(nn)
        for k, p in enumerate(acc):
            for dt in (-0.004, 0.0, 0.005):
                v += scie(note(p + 12 * (k == 0)), nn, dt)
        v = filtre(v, 900 if m < 1 or m >= 8 else 1500, "low") * env_adsr(nn, 0.25, 0.4, 2.05) * 0.045
        placer(nappe, v, t0)
        # basse : temps 1, « et » du 2, temps 3, « et » du 4
        for pos, dur in ((0, 0.42), (1.5, 0.3), (2, 0.42), (3.5, 0.3)):
            if 1 <= m < 7 or m == 9 or (m in (7,) and pos < 3):
                nb = int(dur * SR)
                tb = np.arange(nb) / SR
                f = note(racines[m % 4])
                b = (np.sin(2 * np.pi * f * tb) + 0.3 * np.sin(4 * np.pi * f * tb)) * np.exp(-tb * 3) * 0.32
                b[: 300] *= np.linspace(0, 1, 300)
                placer(basse, np.tanh(b * 1.5), t0 + pos * B)
    k, cl = kick(), clap()
    for i in range(40):
        t = i * B
        groove = 2.0 <= t < 15.5 or 17.5 <= t < 19.5
        if groove:
            placer(batterie, k, t, 0.9)
            if i % 2 == 1 and (t >= 4.0):
                placer(batterie, cl, t, 0.55)
        if t >= 1.0 and (groove or t < 2.0 or 15.5 <= t < 17.5):
            placer(batterie, hat(seed=10 + i % 5), t + B / 2, 0.5 if groove else 0.3)
            if groove and i % 4 == 3:
                placer(batterie, hat(True, 20 + i), t + B / 2, 0.25)
    # roulement avant la chute
    for j in range(8):
        placer(batterie, cl, 14.5 + j * 0.125, 0.12 + 0.04 * j)
    # effets calés sur le montage
    placer(sfx, impact(), 0.0, 0.9)
    for t in (0.85, 1.6, 2.1):
        placer(sfx, whoosh(0.32, seed=int(t * 10)), t - 0.12, 0.45)
    for t, d in ((2.5, 0.5), (3.75, 0.45), (5.0, 0.5), (8.0, 0.5), (9.0, 0.5), (12.5, 0.45)):
        placer(sfx, whoosh(d, seed=int(t * 7)), t - d / 2, 0.5)
    for t in (5.5, 6.0, 6.5, 7.0, 7.5):
        placer(sfx, tick(), t, 0.5)
    for t in (9.5, 10.0, 10.5):
        placer(sfx, tick(), t, 0.9)
    placer(sfx, riser(1.5), 14.0, 0.9)
    placer(sfx, impact(2.2), 15.5, 1.0)
    placer(sfx, impact(2.0), 19.5, 0.45)
    # pompage façon sidechain sous le kick
    duck = np.ones(n)
    for i in range(40):
        t = i * B
        if 2.0 <= t < 15.5 or 17.5 <= t < 19.5:
            a = int(t * SR)
            L = int(0.25 * SR)
            duck[a:a + L] = np.minimum(duck[a:a + L], 0.45 + 0.55 * np.linspace(0, 1, L) ** 0.7)
    mix = (reverb(nappe, 2.2, 0.45) * duck + basse * duck + reverb(batterie, 0.9, 0.12) + reverb(sfx, 1.4, 0.25))
    fade = np.ones(n)
    fin = int(19.6 * SR)
    fade[fin:] = np.linspace(1, 0, n - fin) ** 2
    mix *= fade
    mix = np.tanh(mix * 1.2)
    mix *= 0.89 / np.max(np.abs(mix))
    gauche = mix + 0.15 * reverb(nappe, 2.2, 1.0, seed=11) * duck
    droite = mix + 0.15 * reverb(nappe, 2.2, 1.0, seed=12) * duck
    st = np.stack([gauche, droite], axis=1)
    st *= 0.89 / np.max(np.abs(st))
    pcm = (st[: int(DUREE * SR)] * 32767).astype(np.int16)
    with wave.open(str(chemin), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())


if __name__ == "__main__":
    A.mkdir(parents=True, exist_ok=True)
    images()
    polices()
    musique(A / "musique.wav")
    subprocess.run(["du", "-sh", str(A)])
