#!/usr/bin/env python3
"""Campagne Vander « Deux faces » (Maison Vander) : 30 s, 15 s et 6 s.

    python3 boutique/outils/montage_maison.py prep          # assets communs
    python3 boutique/outils/montage_maison.py 30            # clips + musique + index.html de la version 30 s
    cd boutique/videos/maison && npm run check && npx hyperframes render ...

Chaque version a son propre montage (pas une simple coupe) : grille 100 BPM,
un temps = 0,6 s, chaque coupe tombe sur un temps.
"""
import json
import shutil
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pub_vander as V  # noqa: E402
import montage_kling as K  # noqa: E402  (pluck, zip_son, scintille, nappe, étalonnage)

RACINE = Path(__file__).resolve().parents[2]
PROJET = RACINE / "boutique" / "videos" / "maison"
CLIPS = RACINE / "boutique" / "videos" / "pub-kling" / "clips"
A = PROJET / "assets"
SR = V.SR
T = 0.6

# Textes : (label, lignes du titre) ; « *mot* » = italique
# Plan : id, clip, début dans le clip, temps à l'écran, vitesse, texte, coloris (nom, doublure, compteur)
VERSIONS = {
    "30": {
        "seq": [
            ("m1", "M1", 1.0, 4, 1.0, ("Le réversible", ["Un", "gilet."]), None),
            ("m2", "M2", 1.9, 5, 1.0, ("Kaki · crème", ["Deux", "*faces*."]), None),
            ("c", "C", 1.2, 3, 1.15, ("Col montant", ["Zip", "intégral."]), None),
            ("a", "A", 1.0, 4, 1.3, ("Réversible", ["Retourne-", "le."]), None),
            ("b", "B", 0.2, 3, 1.0, ("Côté clair", ["Un autre", "*look*."]), None),
            ("d", "D", 1.4, 3, 1.0, ("L'ensemble", ["Trois", "pièces."], "Gilet · haut · pantalon"), None),
            ("m3", "M3", 0.6, 4, 1.0, ("Du S au XXL", ["Six", "*coloris*."]), ("Bordeaux", "& crème", "02")),
            ("m4", "M4", 0.1, 3, 1.0, None, ("Marine", "& crème", "03")),
            ("m5", "M5", 2.2, 4, 1.0, None, ("Noir", "& crème", "04")),
            ("m6", "M6", 0.1, 3, 1.0, None, ("Gris", "& gris clair", "05")),
            ("m7", "M7", 1.6, 3, 1.0, None, ("Marron", "& camel", "06")),
            ("m8", "M8", 0.4, 4, 1.0, ("Vander", ["L'élégance se *retourne*."]), None),
            ("fin", "M2", 2.3, 7, 0.6, None, None),
        ],
        "drop": "d",       # la batterie entre quand le gilet s'ouvre
        "zip": "a",
        "lumiere": "c",
        "eclats": ["m2", "d", "m8"],
    },
    "15": {
        "seq": [
            ("m1", "M1", 1.6, 3, 1.0, ("Le réversible", ["Un", "gilet."]), None),
            ("m2", "M2", 2.3, 4, 1.0, ("Kaki · crème", ["Deux", "*faces*."]), None),
            ("a", "A", 1.0, 3, 1.4, ("Zip intégral", ["Retourne-", "le."]), None),
            ("m3", "M3", 1.2, 2, 1.0, ("Du S au XXL", ["Six", "*coloris*."]), ("Bordeaux", "& crème", "")),
            ("m5", "M5", 2.6, 2, 1.0, None, ("Noir", "& crème", "")),
            ("m4", "M4", 0.2, 2, 1.0, None, ("Marine", "& crème", "")),
            ("m8", "M8", 1.0, 2, 1.0, None, None),
            ("fin", "M2", 2.3, 7, 0.6, None, None),
        ],
        "drop": "m2",
        "zip": "a",
        "lumiere": None,
        "eclats": ["m2", "m8"],
    },
    "6": {
        "seq": [
            ("m1", "M1", 2.0, 2, 1.0, ("Le réversible", ["Un", "gilet."]), None),
            ("m2", "M2", 2.8, 3, 1.0, ("Kaki · crème", ["Deux", "*faces*."]), None),
            ("fin", "M2", 2.3, 5, 0.6, None, None),
        ],
        "drop": "m2",
        "zip": None,
        "lumiere": None,
        "eclats": ["m2"],
    },
}


def temps(seq):
    t, out = 0.0, {}
    for p in seq:
        out[p[0]] = (round(t, 3), round(p[3] * T, 3))
        t += p[3] * T
    return out, round(t, 3)


# ------------------------------------------------------------------ préparation

def prep():
    src = RACINE / "boutique" / "videos" / "pub-kling"
    (A / "clips").mkdir(parents=True, exist_ok=True)
    for d in ("fonts", "vendor"):
        shutil.copytree(src / "assets" / d, A / d, dirs_exist_ok=True)
    for f in ("grain.png", "logo-creme.png", "logo-encre.png"):
        shutil.copy(src / "assets" / f, A / f)
    (PROJET / "hyperframes.json").write_text((src / "hyperframes.json").read_text())
    (PROJET / "meta.json").write_text(json.dumps({"id": "vander-deux-faces", "name": "Vander – Deux faces"}))
    (PROJET / "package.json").write_text(json.dumps({
        "name": "vander-deux-faces", "private": True, "type": "module",
        "scripts": {"check": "npx --yes hyperframes@0.10.46 check"}}, indent=2) + "\n")
    (PROJET / ".gitignore").write_text(".hyperframes/\nnode_modules/\nassets/clips/\n")


def couper(v, seq):
    tps, _ = temps(seq)
    for sid, clip, ms, n, vit, *_ in seq:
        d = n * T
        lent = ",minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:vsbmc=1" if vit < 1 else ",fps=30"
        vf = f"setpts=(PTS-STARTPTS)/{vit}{lent},scale=1080:1920:flags=lanczos,{K.ETALONNAGE}"
        sortie = A / "clips" / f"{v}-{sid}.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ms), "-i", str(CLIPS / f"{clip}.mp4"),
                        "-t", str(d * vit + 0.2), "-vf", vf, "-t", str(d + 0.05), "-an", "-c:v", "libx264",
                        "-crf", "15", "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                        str(sortie)], check=True)
        dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                    str(sortie)], capture_output=True, text=True).stdout)
        print("clip", v, sid, tps[sid], "->", round(dur, 2), "s", "" if dur >= d - 0.04 else "  !! TROP COURT")


# ------------------------------------------------------------------ musique

def musique(chemin, conf):
    seq = conf["seq"]
    tps, duree = temps(seq)
    n = int((duree + 0.2) * SR)
    pad, pl, bat, bas, sfx = (np.zeros(n) for _ in range(5))
    fin = tps["fin"][0]
    drop = tps[conf["drop"]][0]
    logo = fin + 0.55
    accords = [[50, 53, 57, 60, 64], [46, 50, 53, 57, 62], [41, 53, 57, 60, 64], [43, 50, 53, 57, 58]]
    racines = [38, 34, 29, 31]
    mesures = int(np.ceil(duree / (4 * T)))
    for m in range(mesures):
        t0 = m * 4 * T
        if t0 >= fin:
            break
        coupure = 700 + 1500 * min(1, t0 / max(drop, 0.1)) if t0 < drop else 2400
        V.placer(pad, K.nappe(accords[m % 4], min(4 * T, fin - t0) + 0.9, coupure), t0)
    V.placer(pad, K.nappe([41, 48, 55, 57, 64, 67], duree - fin + 0.2, 1800) * 1.4, fin)
    motif = [(0, 2), (1.5, 3), (2, 4), (3, 3)]
    for m in range(mesures):
        t0 = m * 4 * T
        for pos, r in motif:
            t = t0 + pos * T
            if t < fin:
                acc = accords[m % 4]
                V.placer(pl, K.pluck(V.note(acc[r % len(acc)] + 12), 1.6, seed=int(t * 10), brillance=0.35), t, 0.18)
    for k, p in enumerate([77, 74, 72, 69]):
        V.placer(pl, K.pluck(V.note(p), 2.4, seed=90 + k, brillance=0.5), logo + k * T / 2, 0.16)
    kk, cl = V.kick(), V.clap()
    i = 0
    while i * T < duree:
        t = i * T
        if drop <= t < fin:
            if i % 4 in (0, 2):
                V.placer(bat, kk, t, 0.85)
            if i % 4 == 2:
                V.placer(bat, cl, t, 0.35)
            V.placer(bat, V.hat(seed=10 + i % 5), t + T / 2, 0.32)
            V.placer(bat, V.hat(seed=30 + i % 3), t + T / 4 * 3, 0.12)
            if i % 4 in (0, 2, 3):
                nb = int(0.5 * SR)
                tb = np.arange(nb) / SR
                f = V.note(racines[int(t // (4 * T)) % 4])
                b = (np.sin(2 * np.pi * f * tb) + 0.25 * np.sin(4 * np.pi * f * tb)) * np.exp(-tb * 4) * 0.33
                b[:300] *= np.linspace(0, 1, 300)
                V.placer(bas, np.tanh(b * 1.4), t + (T / 2 if i % 4 == 3 else 0))
        elif t < drop:
            V.placer(sfx, V.tick() * (1.0 if i % 2 == 0 else 0.6), t, 0.35)
        i += 1
    V.placer(sfx, V.impact(1.8), 0.0, 0.55)
    for sid, (s, d) in tps.items():
        if 0 < s < fin and s != drop:
            V.placer(sfx, V.whoosh(0.4 if d > 1.3 else 0.25, seed=int(s * 13)), s - (0.2 if d > 1.3 else 0.12), 0.26)
    if conf["zip"]:
        V.placer(sfx, K.zip_son(1.45), tps[conf["zip"]][0] + 0.05, 0.9)
    if conf["lumiere"]:
        V.placer(sfx, K.scintille(), tps[conf["lumiere"]][0] + 0.9, 0.8)
    if drop > 0.6:
        V.placer(sfx, V.riser(min(1.2, drop - 0.1)), drop - min(1.2, drop - 0.1), 0.55)
    V.placer(sfx, V.impact(2.0), drop, 0.9)
    V.placer(sfx, V.whoosh(0.6, seed=77), fin - 0.3, 0.5)
    V.placer(sfx, V.impact(2.6), fin, 0.8)
    V.placer(sfx, K.scintille(2.0, 33), logo, 0.9)
    duck = np.ones(n)
    i = 0
    while i * T < duree:
        t = i * T
        if drop <= t < fin and i % 4 in (0, 2):
            a, L = int(t * SR), int(0.28 * SR)
            duck[a:a + L] = np.minimum(duck[a:a + L], 0.5 + 0.5 * np.linspace(0, 1, L) ** 0.7)
        i += 1
    delai = np.zeros(n)
    dl = int(0.45 * SR)
    delai[dl:] = pl[:-dl] * 0.35
    delai[2 * dl:] += pl[:-2 * dl] * 0.15
    mix = (V.reverb(pad, 2.6, 0.5) * duck + bas * duck + V.reverb(bat, 0.8, 0.1)
           + V.reverb(pl + delai * 0.6, 2.2, 0.4) * duck + V.reverb(sfx, 1.6, 0.28))
    fade = np.ones(n)
    a = int((duree - 1.0) * SR)
    fade[a:] = np.linspace(1, 0, n - a) ** 2
    mix = np.tanh(mix * fade * 1.15)
    g = mix + 0.12 * V.reverb(pad + pl, 2.6, 1.0, seed=11)
    d = mix + 0.12 * V.reverb(pad + pl, 2.6, 1.0, seed=12)
    g[dl // 3:] += 0.25 * delai[: -(dl // 3)]
    d += 0.25 * delai
    st = np.stack([g, d], 1)
    st *= 0.89 / np.max(np.abs(st))
    pcm = (st[: int(duree * SR)] * 32767).astype(np.int16)
    with wave.open(str(chemin), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print("musique", chemin.name, duree, "s")


# ------------------------------------------------------------------ composition

CSS = r"""
      @font-face { font-family: "Cormorant"; src: url("assets/fonts/Cormorant-SemiBold.woff2") format("woff2"); font-weight: 600; font-style: normal; font-display: block; }
      @font-face { font-family: "Cormorant"; src: url("assets/fonts/Cormorant-SemiBoldItalic.woff2") format("woff2"); font-weight: 600; font-style: italic; font-display: block; }
      @font-face { font-family: "Nunito Sans"; src: url("assets/fonts/NunitoSans.woff2") format("woff2"); font-weight: 200 1000; font-display: block; }
      :root { --sable: #e2d8c6; --creme: #f5f0e6; --vert: #1f3329; --encre: #1c211d; --lin: #c8b99f;
              --serif: "Cormorant", Georgia, serif; --sans: "Nunito Sans", Arial, sans-serif; }
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { width: 1080px; height: 1920px; overflow: hidden; background: var(--encre); }
      #root { position: relative; width: 1080px; height: 1920px; overflow: hidden; background: var(--encre); color: var(--creme); }
      .clip, .scene { position: absolute; inset: 0; }
      video.plan { position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; z-index: 1; }
      .scene { z-index: 5; }
      .voile { position: absolute; left: -260px; top: 40px; width: 1100px; height: 900px;
               background: radial-gradient(closest-side, rgba(20,24,21,.5), rgba(20,24,21,0)); }
      .titre { position: absolute; left: 120px; top: 300px; width: 760px; text-shadow: 0 2px 24px rgba(0,0,0,.28); }
      .label { display: flex; align-items: center; gap: 18px; font: 800 28px/1 var(--sans); letter-spacing: .26em; text-transform: uppercase; margin-bottom: 24px; }
      .label i { display: block; width: 46px; height: 2px; background: currentColor; transform-origin: 0 50%; }
      .h { font: 600 116px/.95 var(--serif); letter-spacing: -.012em; }
      .h em { font-style: italic; }
      .ligne { display: block; overflow: hidden; padding-bottom: .12em; margin-bottom: -.12em; }
      .ligne > .in { display: inline-block; }
      .sous { margin-top: 26px; font: 700 30px/1.3 var(--sans); }
      .bas-voile { position: absolute; left: -300px; top: 760px; width: 1200px; height: 760px; z-index: 5;
                   background: radial-gradient(closest-side, rgba(20,24,21,.5), rgba(20,24,21,0)); }
      .haut-voile { position: absolute; right: -200px; top: 120px; width: 700px; height: 380px; z-index: 5;
                    background: radial-gradient(closest-side, rgba(20,24,21,.4), rgba(20,24,21,0)); }
      #t-a, #t-b { color: var(--encre); } #t-a .titre, #t-b .titre { text-shadow: none; } #t-a .voile, #t-b .voile { display: none; }
      .fond-produit { z-index: 0; background: radial-gradient(70% 55% at 50% 58%, rgb(240,234,222) 0%, rgb(222,214,198) 100%); }
      .reduit { transform: scale(.8); transform-origin: 50% 100%;
                -webkit-mask-image: linear-gradient(to bottom, transparent 0%, #000 10%), linear-gradient(to right, transparent 0%, #000 8%, #000 92%, transparent 100%);
                -webkit-mask-composite: source-in; mask-composite: intersect; }
      #t-m8 .h { font-size: 74px; }
      .nom { position: absolute; left: 120px; top: 1080px; font: 600 72px/1 var(--serif); white-space: nowrap; z-index: 6;
             text-shadow: 0 2px 22px rgba(0,0,0,.4); }
      .nom em { font-style: italic; }
      .nom small { display: block; margin-top: 14px; font: 800 28px/1 var(--sans); letter-spacing: .26em; text-transform: uppercase; }
      .compteur { position: absolute; right: 120px; top: 300px; font: 800 28px/1 var(--sans); letter-spacing: .24em; z-index: 6;
                  text-shadow: 0 2px 16px rgba(0,0,0,.35); }
      #marque { position: absolute; inset: 1224px auto auto 120px; width: 170px; height: auto; z-index: 7; opacity: .92; }
      #eclat { position: absolute; top: 0; left: -700px; width: 600px; height: 1920px; z-index: 8; mix-blend-mode: screen; opacity: 0;
               background: linear-gradient(100deg, rgba(255,248,232,0) 0%, rgba(255,248,232,.5) 50%, rgba(255,248,232,0) 100%); }
      #barres { z-index: 9; pointer-events: none; }
      #barres i { position: absolute; left: 0; right: 0; height: 0; background: #0d100e; }
      #vignette { position: absolute; inset: 0; z-index: 9; pointer-events: none;
                  background: radial-gradient(120% 80% at 50% 45%, rgba(0,0,0,0) 55%, rgba(16,20,17,.3) 100%); }
      #fin { z-index: 10; background: var(--vert); color: var(--creme); }
      #arche { position: absolute; inset: auto; left: 280px; top: 118px; width: 520px; height: 700px; z-index: 11; object-fit: cover;
               object-position: 50% 30%; border-radius: 260px 260px 0 0; }
      #arche-cadre { position: absolute; left: 50%; top: 100px; width: 556px; height: 736px; margin-left: -278px; border: 2px solid rgba(245,240,230,.55);
                     border-radius: 278px 278px 0 0; border-bottom: 0; }
      #logo { position: absolute; left: 50%; top: 880px; width: 500px; margin-left: -250px; }
      #devise { position: absolute; left: 120px; width: 840px; top: 964px; text-align: center; font: 600 60px/1 var(--serif); }
      #prix { position: absolute; left: 120px; width: 840px; top: 1052px; text-align: center; font: 700 32px/1 var(--sans); }
      #livraison { position: absolute; left: 120px; width: 840px; top: 1100px; text-align: center; font: 800 28px/1 var(--sans);
                   letter-spacing: .1em; text-transform: uppercase; color: var(--lin); }
      #bouton { position: absolute; left: 50%; top: 1152px; transform: translateX(-50%); border: 2px solid var(--creme);
                font: 900 28px/1 var(--sans); letter-spacing: .28em; text-transform: uppercase; padding: 24px 54px 23px; white-space: nowrap; }
      #grain { position: absolute; left: -128px; top: -128px; width: 1336px; height: 2176px; background: url("assets/grain.png");
               opacity: .08; mix-blend-mode: overlay; pointer-events: none; z-index: 50; }
"""


def em(txt):
    import re
    return re.sub(r"\*(.+?)\*", r"<em>\1</em>", txt.replace("&", "&amp;"))


def composer(v):
    conf = VERSIONS[v]
    seq = conf["seq"]
    tps, duree = temps(seq)
    fs, fd = tps["fin"]
    logo = round(fs + 0.55, 3)
    court = v == "6"
    h, js = [], []
    for sid, clip, ms, n, vit, texte, col in seq:
        if sid == "fin":
            continue
        s, d = tps[sid]
        if sid in ("a", "b"):
            h.append(f'      <div class="clip fond-produit" data-start="{s}" data-duration="{d}"></div>')
        red = " reduit" if sid in ("a", "b") else ""
        h.append(f'      <video id="v-{sid}" class="clip plan{red}" data-start="{s}" data-duration="{d}" '
                 f'src="assets/clips/{v}-{sid}.mp4" muted playsinline></video>')
    # titres : un titre couvre son plan et les plans « sans texte » qui le suivent quand ce sont des coloris
    i = 0
    while i < len(seq):
        sid, clip, ms, n, vit, texte, col = seq[i]
        if texte:
            j = i + 1
            if col:
                while j < len(seq) and seq[j][6] and not seq[j][5]:
                    j += 1
            s = tps[sid][0]
            e = round(tps[seq[j - 1][0]][0] + tps[seq[j - 1][0]][1], 3)
            label, lignes, *sous = texte
            ls = "".join(f'<span class="ligne"><span class="in">{em(x)}</span></span>' for x in lignes)
            ss = f'<div class="sous">{em(sous[0])}</div>' if sous else ""
            h.append(f'      <div id="t-{sid}" class="scene clip" data-start="{s}" data-duration="{round(e - s, 3)}">'
                     f'<div class="voile"></div><div class="titre"><div class="label"><i></i>{em(label)}</div>'
                     f'<div class="h">{ls}</div>{ss}</div></div>')
            js.append(f'      TITRE("#t-{sid}", {s}, {e});')
        i += 1
    for sid, clip, ms, n, vit, texte, col in seq:
        if col:
            s, d = tps[sid]
            nom, doublure, k = col
            cpt = f'<div class="compteur">{k} / 06</div>' if k else ""
            h.append(f'      <div id="c-{sid}" class="scene clip" data-start="{s}" data-duration="{d}">'
                     f'<div class="bas-voile"></div>{'<div class="haut-voile"></div>' if k else ''}<div class="nom"><em>{nom}</em><small>{em(doublure)}</small></div>{cpt}</div>')
            js.append(f'      tl.fromTo("#c-{sid} .nom", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }}, {s});')
    for sid in conf["eclats"]:
        js.append(f'      ECLAT({tps[sid][0]});')
    # barres cinéma qui s'ouvrent au premier plan
    js.append('      tl.fromTo("#barres .haut, #barres .bas", { height: 260 }, { height: 0, duration: 1.1, ease: "power3.inOut" }, 0.05);')
    js.append(f'      tl.fromTo("#marque", {{ opacity: 0 }}, {{ opacity: .92, duration: 0.6 }}, 0.3);')
    devise_t = logo + 0.45
    js += [
        f'      tl.fromTo("#fin", {{ yPercent: 100 }}, {{ yPercent: 0, duration: 0.55, ease: "power4.inOut" }}, {round(fs - 0.3, 3)});',
        f'      tl.fromTo("#arche", {{ clipPath: "inset(100% 0% 0% 0%)" }}, {{ clipPath: "inset(0% 0% 0% 0%)", duration: 0.8, ease: "power3.inOut" }}, {round(fs + 0.15, 3)});',
        f'      tl.fromTo("#arche-cadre", {{ opacity: 0, scale: 0.97 }}, {{ opacity: 1, scale: 1, duration: 0.8, ease: "power2.out" }}, {round(fs + 0.4, 3)});',
        f'      tl.fromTo("#logo", {{ clipPath: "inset(0% 100% 0% 0%)" }}, {{ clipPath: "inset(0% 0% 0% 0%)", duration: 0.8, ease: "power3.inOut" }}, {logo});',
        f'      tl.fromTo("#devise .in", {{ yPercent: 115 }}, {{ yPercent: 0, duration: 0.7, ease: "expo.out" }}, {round(devise_t, 3)});',
        f'      tl.fromTo("#prix", {{ opacity: 0, y: 12 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power2.out" }}, {round(logo + 0.75, 3)});',
        f'      tl.fromTo("#livraison", {{ opacity: 0, y: 12 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power2.out" }}, {round(logo + 0.9, 3)});',
        f'      tl.fromTo("#bouton", {{ opacity: 0, scale: 0.9 }}, {{ opacity: 1, scale: 1, duration: 0.45, ease: "back.out(2)" }}, {round(logo + 1.0, 3)});',
        f'      tl.to("#bouton", {{ backgroundColor: "rgba(245,240,230,.16)", duration: 0.3, yoyo: true, repeat: 1 }}, {round(logo + 2.0, 3)});',
    ]
    livraison = "" if court else '<div id="livraison">Livraison offerte dès 60 €</div>'
    bouton_top = ' style="top:1110px"' if court else ""
    html = f"""<!doctype html>
<html lang="fr" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/vendor/gsap.min.js"></script>
    <style>{CSS}    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{duree}" data-width="1080" data-height="1920">
{chr(10).join(h)}
      <img id="marque" class="clip" data-start="0" data-duration="{round(fs - 0.3, 3)}" src="assets/logo-creme.png" alt="Vander" />
      <div id="fin" class="scene clip" data-start="{round(fs - 0.3, 3)}" data-duration="{round(fd + 0.3, 3)}">
        <div id="arche-cadre"></div>
        <img id="logo" src="assets/logo-creme.png" alt="Vander" />
        <div id="devise"><span class="ligne"><span class="in">Le gilet réversible</span></span></div>
        <div id="prix">L'ensemble 3 pièces · 119,99 €</div>
        {livraison}
        <div id="bouton"{bouton_top}>Lien en bio</div>
      </div>
      <video id="arche" class="clip" data-start="{fs}" data-duration="{fd}" src="assets/clips/{v}-fin.mp4" muted playsinline></video>
      <div id="eclat" class="clip" data-start="0" data-duration="{duree}"></div>
      <div id="barres" class="clip" data-start="0" data-duration="1.3"><i class="haut" style="top:0"></i><i class="bas" style="bottom:0"></i></div>
      <div id="vignette" class="clip" data-start="0" data-duration="{duree}"></div>
      <div id="grain" class="clip" data-start="0" data-duration="{duree}"></div>
      <audio id="musique" data-start="0" data-duration="{duree}" data-volume="1" src="assets/musique-{v}.wav"></audio>
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      function TITRE(sel, t, fin) {{
        tl.fromTo(sel + " .voile", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, t);
        tl.fromTo(sel + " .label", {{ opacity: 0, x: -14 }}, {{ opacity: 1, x: 0, duration: 0.45, ease: "power2.out" }}, t + 0.05);
        tl.fromTo(sel + " .label i", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.5, ease: "power3.out" }}, t + 0.05);
        tl.fromTo(sel + " .h .in", {{ yPercent: 115 }}, {{ yPercent: 0, duration: 0.7, ease: "expo.out", stagger: 0.07 }}, t + 0.1);
        tl.fromTo(sel + " .sous", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, t + 0.4);
        tl.to(sel, {{ opacity: 0, duration: 0.18, ease: "power1.in" }}, fin - 0.2);
      }}
      function ECLAT(t) {{
        tl.fromTo("#eclat", {{ x: 0, opacity: 0.85 }}, {{ x: 2400, opacity: 0.85, duration: 0.55, ease: "power2.inOut", immediateRender: false }}, t - 0.3);
        tl.set("#eclat", {{ opacity: 0 }}, t + 0.26);
      }}
      tl.set("#eclat", {{ opacity: 0, x: 0 }}, 0);
{chr(10).join(js)}
      for (let f = 0; f < Math.ceil({duree} * 15); f++) {{
        tl.set("#grain", {{ x: -Math.round(64 + 60 * Math.sin(f * 12.9898)), y: -Math.round(64 + 60 * Math.sin(f * 78.233)) }}, f / 15);
      }}
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
"""
    (PROJET / "versions").mkdir(exist_ok=True)
    (PROJET / "versions" / f"index-{v}.html").write_text(html)
    (PROJET / "index.html").write_text(html)
    print("index.html", v, duree, "s")


def version(v, etapes="tout"):
    conf = VERSIONS[v]
    if etapes in ("tout", "couper"):
        couper(v, conf["seq"])
    if etapes in ("tout", "musique"):
        musique(A / f"musique-{v}.wav", conf)
    composer(v)


if __name__ == "__main__":
    a = sys.argv[1:] or ["prep"]
    if a[0] == "prep":
        prep()
    else:
        version(a[0], a[1] if len(a) > 1 else "tout")
