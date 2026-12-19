#!/usr/bin/env python3
"""Go-fast Vander 30 s : Amsterdam → Paris de nuit, le coffre s'ouvre sur les ensembles.

    python3 boutique/outils/montage_gofast.py     # clips + bande son (sons réels Kling, sans musique) + index.html

Pas de musique : la musique tendance est ajoutée sur TikTok / Instagram. La bande son garde uniquement
les sons natifs des plans Kling (moteur, vent, portière, coffre) + 2 impacts discrets.
"""
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import montage_maison as M  # noqa: E402

V, SR = M.V, M.SR

seq = [
    ("pa", "C2", 2.6, 4, 1.0, ("Amsterdam · 02 h 47", ["Départ."]), None),
    ("pb", "D1", 0.3, 4, 1.0, ("A2 → A1 · Paris", ["500 km."]), None),
    ("pc", "C1", 1.4, 3, 1.0, None, None),
    ("pd", "D2", 1.0, 4, 1.0, None, None),
    ("pe", "D3", 0.3, 4, 1.0, None, None),
    ("pf", "D1", 2.9, 3, 1.0, None, None),
    ("pg", "D4", 1.5, 5, 1.0, ("Paris · 04 h 07", ["Arrivée."]), None),
    ("ph", "D5b-flou", 0.8, 5, 1.0, None, None),
    ("pi", "D6b", 1.8, 5, 1.0, ("Six coloris · du S au XXL", ["Livraison", "*spéciale*."]), None),
    ("pj", "D7", 1.2, 6, 1.0, None, None),
    ("fin", "D6b", 3.1, 7, 0.4, None, None),
]
M.VERSIONS["gofast"] = {"seq": seq, "drop": "pg", "zip": None, "lumiere": None, "eclats": []}
M.CSS += """
      .h { font-size: 104px; }
      #barres { display: none; }
"""
CLIPS = M.CLIPS


def lire_son(clip, debut, duree):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(debut), "-i", str(CLIPS / f"{clip}.mp4"), "-t", str(duree),
                        "-vn", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True)
    x = np.frombuffer(r.stdout, np.float32).reshape(-1, 2).copy()
    return x


def musique(chemin, conf):
    """Bande son « réelle » : sons natifs de chaque plan, raccords de 60 ms, aucun instrument."""
    tps, duree = M.temps(conf["seq"])
    n = int((duree + 0.5) * SR)
    piste = np.zeros((n, 2))
    for sid, clip, ms, nb, vit, *_ in conf["seq"]:
        s, d = tps[sid]
        if sid == "fin":
            continue
        x = lire_son(clip, ms, d + 0.12)
        if not len(x):
            continue
        f = int(0.06 * SR)
        env = np.ones(len(x))
        env[:f] = np.linspace(0, 1, f)
        env[-f:] = np.linspace(1, 0, f)
        x = x * env[:, None]
        a = int(max(0, s - 0.03) * SR)
        b = min(n, a + len(x))
        piste[a:b] += x[: b - a]
    # niveau homogène par plan, puis 2 impacts discrets (arrivée, coffre) et la fin
    for t, g in ((tps["pg"][0], 0.35), (tps["pi"][0] + 0.4, 0.45), (tps["fin"][0], 0.5)):
        imp = V.impact(1.8) * g
        a = int(t * SR)
        b = min(n, a + len(imp))
        piste[a:b] += imp[: b - a, None]
    queue = int(tps["fin"][0] * SR)
    piste[queue:] *= np.linspace(1, 0.25, n - queue)[:, None]
    fade = int((duree - 0.8) * SR)
    piste[fade:] *= np.linspace(1, 0, n - fade)[:, None] ** 2
    piste = np.tanh(piste * 1.1)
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
    M.version("gofast", sys.argv[1] if len(sys.argv) > 1 else "tout")
