#!/usr/bin/env python3
"""Format viral « escalator » : caméra fixe, le coloris change à chaque temps (120 BPM), puis spin réversible.

    python3 boutique/outils/montage_viral.py      # clips + musique + index.html (projet boutique/videos/maison)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import montage_maison as M  # noqa: E402

M.T = 0.5  # 120 BPM : coupes plus nerveuses que la campagne
ORDRE = ["kaki", "bordeaux", "marine", "noir", "gris", "marron"]
NOMS = {"kaki": ("Kaki", "& crème"), "bordeaux": ("Bordeaux", "& crème"), "marine": ("Marine", "& crème"),
        "noir": ("Noir", "& crème"), "gris": ("Gris", "& gris clair"), "marron": ("Marron", "& camel")}

seq = []
# 1re montée : un coloris par temps, le temps du clip avance -> il monte sans s'arrêter
for i, c in enumerate(ORDRE):
    texte = ("POV", ["1 gilet.", "6 *coloris*."]) if i == 0 else None
    seq.append((f"r{i}", f"X-{c}", round(i * 0.5, 2), 1, 1.0, texte, NOMS[c] + ("",)))
# 2e montée : deux fois plus vite, la batterie entre
for i in range(12):
    c = ORDRE[i % 6]
    texte = ("Du S au XXL", ["Tu", "prends", "*lequel* ?"]) if i == 0 else None
    seq.append((f"q{i}", f"X-{c}", round(i * 0.25, 2), 0.5, 1.0, texte, ("", "", "")))
seq.append(("s", "S", 1.0, 8, 1.0, ("Réversible", ["Il se", "*retourne*."]), None))
seq.append(("fin", "M2", 1.9, 10, 0.6, None, None))

M.VERSIONS["viral"] = {"seq": seq, "drop": "q0", "zip": None, "lumiere": None, "eclats": ["q0", "s"]}
M.CSS += """
      .h { font-size: 100px; }
      #barres { display: none; }
      .voile { opacity: 1; background: radial-gradient(closest-side, rgba(20,24,21,.62), rgba(20,24,21,0)); }
      #t-s .titre { top: 640px; color: var(--encre); text-shadow: none; }
      #t-s .h { font-size: 84px; }
      #t-s .voile { display: none; }
"""

if __name__ == "__main__":
    M.version("viral", sys.argv[1] if len(sys.argv) > 1 else "tout")
