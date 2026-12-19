#!/usr/bin/env python3
"""« Livraison de nuit » : autoroute de nuit, tension, et le coffre s'ouvre sur les ensembles Vander.

    python3 boutique/outils/montage_nuit.py      # clips + musique + index.html (projet boutique/videos/maison)

G3-flou.mp4 = G3 avec le logo du constructeur flouté (suivi image par image).
"""
import sys
import wave
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import montage_maison as M  # noqa: E402

V, K, SR = M.V, M.K, M.SR

seq = [
    ("g1", "G1", 0.0, 4, 1.0, ("Amsterdam → Paris · 03 h 12", ["Il rentre", "de *nuit*."]), None),
    ("g2", "G2", 0.0, 5, 1.0, ("A1 · direction Paris", ["Colis", "*précieux*."]), None),
    ("g3", "G3-flou", 0.2, 8, 1.0, ("Parking · 04 h 07", ["Livraison", "*spéciale*."]), None),
    ("fin", "G3-flou", 3.0, 7, 0.4, None, None),
]
M.VERSIONS["nuit"] = {"seq": seq, "drop": "g3", "zip": None, "lumiere": None, "eclats": ["g3"]}
M.CSS += """
      .h { font-size: 96px; }
      #barres { display: none; }
"""


def musique(chemin, conf):
    tps, duree = M.temps(conf["seq"])
    T = M.T
    n = int((duree + 0.3) * SR)
    sombre, bat, sfx, clair = (np.zeros(n) for _ in range(4))
    g3, fin = tps["g3"][0], tps["fin"][0]
    ouverture = g3 + 1.0          # le coffre commence à s'ouvrir
    revele = g3 + 2.0             # les ensembles apparaissent
    # nappe grave et inquiète (ré mineur, quinte), filtre qui s'ouvre jusqu'au parking
    for m in range(int(np.ceil(g3 / (4 * T)))):
        t0 = m * 4 * T
        V.placer(sombre, K.nappe([26, 38, 45, 50], min(4 * T, g3 - t0) + 0.6, 260 + 500 * t0 / g3) * 2.2, t0)
    # pouls : kick « cœur » + doubles croches de charley
    kk = V.kick()
    i = 0
    while i * T < g3:
        t = i * T
        V.placer(bat, kk, t, 0.75)
        V.placer(bat, kk, t + T * 0.38, 0.35)
        for s in range(4):
            V.placer(bat, V.hat(seed=40 + s), t + s * T / 4, 0.14 if s % 2 else 0.22)
        i += 1
    V.placer(sfx, V.whoosh(1.6, seed=3), 0.0, 0.55)              # passage de la voiture
    V.placer(sfx, V.whoosh(0.5, seed=8), tps["g2"][0] - 0.25, 0.4)
    for k in range(6):                                            # lampadaires qui défilent
        V.placer(sfx, V.whoosh(0.25, seed=20 + k), 0.3 + k * 0.65, 0.18)
    V.placer(sfx, V.riser(1.4), g3 - 1.4, 0.6)
    V.placer(sfx, V.impact(1.4), g3, 0.75)                        # coupure : parking
    V.placer(sfx, V.tick(), ouverture, 0.9)                       # clac de la serrure
    V.placer(sfx, V.tick(seed=9), ouverture + 0.08, 0.6)
    V.placer(sfx, V.whoosh(1.2, seed=5), ouverture + 0.1, 0.35)   # le hayon se lève
    V.placer(sfx, K.scintille(2.2, 35), revele, 1.0)
    # révélation : accord chaud et ouvert (fa maj9) jusqu'à la fin
    V.placer(clair, K.nappe([41, 48, 55, 57, 64, 67], duree - revele + 0.2, 1900) * 1.6, revele)
    for k, p in enumerate([65, 69, 72, 76, 79]):
        V.placer(clair, K.pluck(V.note(p), 2.4, seed=60 + k, brillance=0.5), revele + k * T / 2, 0.2)
    V.placer(sfx, V.whoosh(0.6, seed=77), fin - 0.3, 0.45)
    V.placer(sfx, V.impact(2.4), fin, 0.7)
    for k, p in enumerate([77, 74, 72, 69]):
        V.placer(clair, K.pluck(V.note(p), 2.4, seed=90 + k, brillance=0.5), fin + 0.55 + k * T / 2, 0.16)
    V.placer(sfx, K.scintille(2.0, 33), fin + 0.55, 0.8)
    coupe = np.ones(n)
    a = int(g3 * SR)
    coupe[a:] = 0.0  # la tension s'arrête net au parking
    mix = (V.reverb(sombre, 2.4, 0.4) * coupe + V.reverb(bat, 0.7, 0.12) * coupe
           + V.reverb(sfx, 1.8, 0.3) + V.reverb(clair, 2.6, 0.45))
    fade = np.ones(n)
    b = int((duree - 1.0) * SR)
    fade[b:] = np.linspace(1, 0, n - b) ** 2
    mix = np.tanh(mix * fade * 1.2)
    g = mix + 0.1 * V.reverb(clair + sombre, 2.6, 1.0, seed=11)
    d = mix + 0.1 * V.reverb(clair + sombre, 2.6, 1.0, seed=12)
    st = np.stack([g, d], 1)
    st *= 0.89 / np.max(np.abs(st))
    pcm = (st[: int(duree * SR)] * 32767).astype(np.int16)
    with wave.open(str(chemin), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print("musique", chemin.name, duree, "s")


M.musique = musique

if __name__ == "__main__":
    M.version("nuit", sys.argv[1] if len(sys.argv) > 1 else "tout")
