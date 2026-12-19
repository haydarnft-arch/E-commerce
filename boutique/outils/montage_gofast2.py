#!/usr/bin/env python3
"""Go-fast Vander v2 (30 s) : une seule voiture (RS3, logos et plaques floutés), conducteur énervé,
aucun texte à l'écran, coupes rapides, sons natifs Kling seulement (pas de musique).

    python3 boutique/outils/montage_gofast2.py
"""
import sys
import wave
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import montage_maison as M  # noqa: E402
import montage_gofast as G  # noqa: E402

M.T = 0.5
V, SR = M.V, M.SR

seq = [
    ("q1", "E0-flou", 0.0, 5, 1.0, None, None),
    ("q2", "E2", 0.3, 2, 1.0, None, None),
    ("q3", "E3", 0.2, 3, 1.0, None, None),
    ("q4", "E0-flou", 2.5, 2, 1.0, None, None),
    ("q5", "E4", 0.0, 2, 1.0, None, None),
    ("q6", "E1", 0.0, 4, 1.0, None, None),
    ("q7", "E3", 1.8, 2, 1.0, None, None),
    ("q8", "E5", 0.0, 3, 1.0, None, None),
    ("q9", "E2", 1.6, 2, 1.0, None, None),
    ("q10", "E3", 2.9, 3, 1.0, None, None),
    ("q11", "E1", 2.1, 3, 1.0, None, None),
    ("q12", "E5", 1.45, 3, 1.0, None, None),
    ("q13", "E0-flou", 3.5, 2, 1.0, None, None),
    ("q14", "E4", 1.0, 2, 1.0, None, None),
    ("q15", "E3", 4.45, 1, 1.0, None, None),
    ("q16", "E6-flou", 0.6, 5, 1.0, None, None),
    ("q17", "E7b-nuit", 0.9, 2, 1.0, None, None),
    ("q18", "E8-flou", 2.3, 6, 0.9, None, None),
    ("fin", "E8-flou", 3.4, 6, 0.5, None, None),
]
M.VERSIONS["gofast2"] = {"seq": seq, "drop": None, "zip": None, "lumiere": None, "eclats": []}
M.CSS += """
      #marque, #barres, #devise, #prix, #livraison, #bouton { display: none !important; }
"""


def musique(chemin, conf):
    """Sons natifs de chaque plan (moteur, pneus, portière, coffre) + impacts secs sur les temps forts."""
    tps, duree = M.temps(conf["seq"])
    n = int((duree + 0.5) * SR)
    piste = np.zeros((n, 2))
    f = int(0.03 * SR)
    for sid, clip, ms, nb, vit, *_ in conf["seq"]:
        if sid == "fin":
            continue
        s, d = tps[sid]
        x = G.lire_son(clip, ms, d * vit + 0.06)
        if not len(x):
            continue
        if vit != 1.0:  # étire le son comme l'image
            idx = np.clip((np.arange(int(len(x) / vit)) * vit).astype(int), 0, len(x) - 1)
            x = x[idx]
        env = np.ones(len(x))
        env[:f] = np.linspace(0, 1, f)
        env[-f:] = np.linspace(1, 0, f)
        x = x * env[:, None]
        x *= 0.25 / max(1e-4, np.sqrt(np.mean(x ** 2)))  # même énergie sur chaque plan
        a = int(s * SR)
        b = min(n, a + len(x))
        piste[a:b] += x[: b - a]
    for sid, g in (("q1", 0.6), ("q6", 0.45), ("q16", 0.55), ("q17", 0.4), ("q18", 0.7), ("fin", 0.5)):
        imp = V.impact(1.6) * g
        a = int(tps[sid][0] * SR)
        b = min(n, a + len(imp))
        piste[a:b] += imp[: b - a, None]
    queue = int(tps["fin"][0] * SR)
    piste[queue:] *= np.linspace(1, 0.3, n - queue)[:, None]
    fade = int((duree - 0.8) * SR)
    piste[fade:] *= np.linspace(1, 0, n - fade)[:, None] ** 2
    piste = np.tanh(piste * 1.6)
    piste *= 0.89 / np.max(np.abs(piste))
    pcm = (piste[: int(duree * SR)] * 32767).astype(np.int16)
    with wave.open(str(chemin), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print("bande son", chemin.name, duree, "s")


M.musique = musique

if __name__ == "__main__":
    M.version("gofast2", sys.argv[1] if len(sys.argv) > 1 else "tout")
