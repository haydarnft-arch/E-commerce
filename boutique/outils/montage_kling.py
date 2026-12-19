#!/usr/bin/env python3
"""Montage de la pub Vander « Réversible » à partir des clips Kling.

    python3 boutique/outils/montage_kling.py          # clips coupés + musique + index.html
    cd boutique/videos/pub-kling && npm run check && npm run render

Le rythme suit une grille de 100 BPM (un temps = 0,6 s) : chaque coupe tombe
sur un temps, la batterie entre quand le gilet s'ouvre sur le mannequin.
"""
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import pub_vander as V  # noqa: E402  (outils audio partagés)

RACINE = Path(__file__).resolve().parents[2]
PROJET = RACINE / "boutique" / "videos" / "pub-kling"
CLIPS = PROJET / "clips"
A = PROJET / "assets"
SR = V.SR
T = 0.6  # un temps à 100 BPM

# id, clip Kling, début dans le clip (s), durée à l'écran (temps), vitesse
SEQ = [
    ("o", "O", 0.3, 4, 1.0),
    ("c", "C", 1.2, 3, 1.15),
    ("a", "A", 1.0, 5, 1.3),
    ("b", "B", 0.2, 3, 1.0),
    ("d", "D", 1.2, 5, 1.0),
    ("e", "E", 0.6, 4, 1.4),
    ("f1", "F-bordeaux", 0.8, 1, 1.0),
    ("f2", "F-marine", 0.8, 1, 1.0),
    ("f3", "F-noir", 0.8, 1, 1.0),
    ("f4", "F-gris", 0.8, 1, 1.0),
    ("f5", "F-marron", 0.8, 1, 1.0),
    ("fin", "O2", 0.2, 7, 1.0),
]


def temps():
    t, out = 0.0, {}
    for sid, clip, ms, n, v in SEQ:
        out[sid] = (round(t, 3), round(n * T, 3))
        t += n * T
    return out, round(t, 3)


# ------------------------------------------------------------------ clips

ETALONNAGE = ("eq=contrast=1.035:saturation=0.97:gamma=0.99,"
              "curves=r='0/0.025 0.5/0.505 1/0.985':g='0/0.02 0.5/0.5 1/0.975':b='0/0.02 0.5/0.49 1/0.95'")


def couper():
    (A / "clips").mkdir(parents=True, exist_ok=True)
    tps, _ = temps()
    for sid, clip, ms, n, v in SEQ:
        if not clip:
            continue
        src = CLIPS / f"{clip}.mp4"
        if not src.exists():
            print("manque", src.name)
            continue
        d = n * T
        vf = f"setpts=(PTS-STARTPTS)/{v},fps=30,scale=1080:1920:flags=lanczos,{ETALONNAGE}"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ms), "-i", str(src), "-t", str(d * v + 0.2),
                        "-vf", vf, "-t", str(d + 0.05), "-an", "-c:v", "libx264", "-crf", "15", "-preset", "slow",
                        "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(A / "clips" / f"{sid}.mp4")], check=True)
        print("clip", sid, tps[sid])


# ------------------------------------------------------------------ musique

def pluck(f, d=1.6, seed=0, brillance=0.5):
    """Corde pincée (Karplus-Strong) : harpe / guitare nylon feutrée."""
    rng = np.random.default_rng(seed)
    n = int(d * SR)
    p = max(2, int(SR / f))
    out = np.zeros(n + p + 1)
    out[:p + 1] = V.filtre(rng.uniform(-1, 1, 4 * (p + 1)), 2000 + 6000 * brillance, "low")[-(p + 1):]
    for a in range(p + 1, n + p + 1, p):  # y[n] = moyenne(y[n-p], y[n-p-1]) * perte, par blocs
        b = min(a + p, n + p + 1)
        out[a:b] = 0.5 * (out[a - p:b - p] + out[a - p - 1:b - p - 1]) * 0.996
    out = out[:n] * np.exp(-np.arange(n) / SR * 1.2)
    return out / (np.max(np.abs(out)) + 1e-9)


def zip_son(d, seed=21):
    """Fermeture éclair : petits clics de dents de plus en plus serrés."""
    rng = np.random.default_rng(seed)
    n = int(d * SR)
    out = np.zeros(n)
    t = 0.0
    while t < d:
        p = t / d
        i = int(t * SR)
        L = int(0.004 * SR)
        clic = rng.normal(0, 1, L) * np.exp(-np.arange(L) / (0.0012 * SR))
        out[i:i + L] += clic[: max(0, min(L, n - i))] * (0.6 + 0.4 * np.sin(np.pi * p))
        t += 1 / (70 + 90 * np.sin(np.pi * p))
    out = V.filtre(out, [1800, 9000], "band")
    env = np.sin(np.linspace(0, np.pi, n)) ** 0.6
    return out * env * 0.5


def scintille(d=1.4, seed=31):
    n = int(d * SR)
    t = np.arange(n) / SR
    out = np.zeros(n)
    for k, f in enumerate((2637, 3136, 3951, 5274)):
        out += np.sin(2 * np.pi * f * t + k) * np.exp(-t * (2.5 + k)) * (0.5 / (k + 1))
    out *= np.minimum(1, t / 0.02)
    return out * 0.25


def nappe(accord, d, coupure):
    n = int(d * SR)
    v = np.zeros(n)
    for p in accord:
        for dt in (-0.005, 0.0, 0.006):
            v += V.scie(V.note(p), n, dt)
    v = V.filtre(v, coupure, "low", 2)
    return v * V.env_adsr(n, 0.6, 0.8, d - 0.2) * 0.03


def musique(chemin, cues):
    tps, duree = temps()
    n = int((duree + 0.2) * SR)
    pad, pl, bat, bas, sfx = (np.zeros(n) for _ in range(5))
    drop, fin = cues["drop"], tps["fin"][0]
    # une mesure = 4 temps = 2,4 s : Ré m9 - Si♭ maj7 - Fa maj7 - Sol m9
    accords = [[50, 53, 57, 60, 64], [46, 50, 53, 57, 62], [41, 53, 57, 60, 64], [43, 50, 53, 57, 58]]
    racines = [38, 34, 29, 31]
    mesures = int(np.ceil(duree / (4 * T)))
    for m in range(mesures):
        t0 = m * 4 * T
        if t0 >= fin:
            break
        acc = accords[m % 4]
        coupure = 700 + 1500 * min(1, t0 / drop) if t0 < drop else 2400
        V.placer(pad, nappe(acc, 4 * T + 0.9, coupure), t0)
    # accord final : Fa maj9, long
    V.placer(pad, nappe([41, 48, 55, 57, 64, 67], duree - fin + 0.2, 1800) * 1.4, fin)
    # arpège pincé (dès la 2e scène)
    motif = [(0, 2), (1.5, 3), (2, 4), (3, 3)]  # (temps dans la mesure, rang de note)
    for m in range(mesures):
        t0 = m * 4 * T
        acc = accords[m % 4]
        for pos, r in motif:
            t = t0 + pos * T
            if cues["arpege"] <= t < fin:
                f = V.note(acc[r % len(acc)] + 12)
                V.placer(pl, pluck(f, 1.6, seed=int(t * 10), brillance=0.35), t, 0.18)
    for k, p in enumerate([77, 74, 72, 69]):  # petite cascade sur le logo
        V.placer(pl, pluck(V.note(p), 2.4, seed=90 + k, brillance=0.5), cues["logo"] + k * T / 2, 0.16)
    # batterie et basse : du « drop » à l'écran final
    k, cl = V.kick(), V.clap()
    i = 0
    while i * T < duree:
        t = i * T
        if drop <= t < fin:
            if i % 4 in (0, 2):
                V.placer(bat, k, t, 0.85)
            if i % 4 == 2:
                V.placer(bat, cl, t, 0.35)
            V.placer(bat, V.hat(seed=10 + i % 5), t + T / 2, 0.32)
            V.placer(bat, V.hat(seed=30 + i % 3), t + T / 4 * 3, 0.12)
            if i % 4 in (0, 2) or i % 4 == 3:
                nb = int(0.5 * SR)
                tb = np.arange(nb) / SR
                f = V.note(racines[int(t // (4 * T)) % 4])
                b = (np.sin(2 * np.pi * f * tb) + 0.25 * np.sin(4 * np.pi * f * tb)) * np.exp(-tb * 4) * 0.33
                b[:300] *= np.linspace(0, 1, 300)
                V.placer(bas, np.tanh(b * 1.4), t + (T / 2 if i % 4 == 3 else 0))
        elif t < drop:  # horloge discrète avant le drop
            V.placer(sfx, V.tick() * (1.0 if i % 2 == 0 else 0.6), t, 0.35)
        i += 1
    # effets calés sur l'image
    V.placer(sfx, V.impact(1.8), 0.0, 0.55)
    for sid in ("c", "a", "b", "d", "e", "f1"):
        V.placer(sfx, V.whoosh(0.4, seed=len(sid) * 7 + int(tps[sid][0])), tps[sid][0] - 0.2, 0.28)
    for sid in ("f2", "f3", "f4", "f5"):
        V.placer(sfx, V.whoosh(0.25, seed=int(tps[sid][0] * 13)), tps[sid][0] - 0.12, 0.22)
    V.placer(sfx, zip_son(cues["zip"][1]), cues["zip"][0], 0.9)
    V.placer(sfx, scintille(), cues["lumiere"], 0.8)
    V.placer(sfx, V.riser(1.2), drop - 1.2, 0.55)
    V.placer(sfx, V.impact(2.0), drop, 0.9)
    V.placer(sfx, V.whoosh(0.6, seed=77), fin - 0.3, 0.5)
    V.placer(sfx, V.impact(2.6), fin, 0.8)
    V.placer(sfx, scintille(2.0, 33), cues["logo"], 0.9)
    # mixage : pompage léger sous le kick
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
    a = int((duree - 1.2) * SR)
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
    print("musique", duree, "s")


# ------------------------------------------------------------------ composition HyperFrames

def logo_encre():
    from PIL import Image
    im = Image.open(A / "logo-creme.png").convert("RGBA")
    a = im.split()[3]
    encre = Image.new("RGBA", im.size, (28, 33, 29, 255))
    encre.putalpha(a)
    encre.save(A / "logo-encre.png")


GABARIT = r"""<!doctype html>
<html lang="fr" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
      @font-face { font-family: "Cormorant"; src: url("assets/fonts/Cormorant-SemiBold.woff2") format("woff2"); font-weight: 600; font-style: normal; font-display: block; }
      @font-face { font-family: "Cormorant"; src: url("assets/fonts/Cormorant-SemiBoldItalic.woff2") format("woff2"); font-weight: 600; font-style: italic; font-display: block; }
      @font-face { font-family: "Nunito Sans"; src: url("assets/fonts/NunitoSans.woff2") format("woff2"); font-weight: 200 1000; font-display: block; }
      :root { --sable: #e2d8c6; --creme: #f5f0e6; --vert: #1f3329; --encre: #1c211d; --lin: #c8b99f;
              --serif: "Cormorant", Georgia, serif; --sans: "Nunito Sans", Arial, sans-serif; }
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { width: 1080px; height: 1920px; overflow: hidden; background: var(--sable); }
      #root { position: relative; width: 1080px; height: 1920px; overflow: hidden; background: var(--sable); color: var(--encre); }
      .clip, .scene { position: absolute; inset: 0; }
      video.plan { position: absolute; inset: 0; width: 1080px; height: 1920px; object-fit: cover; z-index: 1; }
      .scene { z-index: 5; }

      .titre { position: absolute; left: 120px; top: 282px; width: 800px; z-index: 1; }
      .label { display: flex; align-items: center; gap: 18px; font: 800 26px/1 var(--sans); letter-spacing: .26em; text-transform: uppercase; margin-bottom: 24px; }
      .label i { display: block; width: 46px; height: 2px; background: currentColor; transform-origin: 0 50%; }
      .h { font: 600 128px/.95 var(--serif); letter-spacing: -.012em; }
      .h em { font-style: italic; }
      .ligne { display: block; overflow: hidden; padding-bottom: .12em; margin-bottom: -.12em; }
      .ligne > .in { display: inline-block; }
      .sous { margin-top: 24px; font: 700 28px/1.3 var(--sans); letter-spacing: 0; }
      .etroit .h { font-size: 112px; }
      #voile-o { position: absolute; left: -200px; top: 60px; width: 900px; height: 700px; z-index: 0;
                 background: radial-gradient(closest-side, rgba(240,233,220,.72), rgba(240,233,220,0)); }
      #fond-coloris { z-index: 0; background: radial-gradient(70% 55% at 50% 58%, rgb(228,221,206) 0%, rgb(214,206,190) 100%); }
      #fond-produit { z-index: 0; background: radial-gradient(70% 55% at 50% 58%, rgb(226,218,195) 0%, rgb(212,204,178) 100%); }
      #v-a, #v-b, #v-f1, #v-f2, #v-f3, #v-f4, #v-f5 { transform: scale(.86); transform-origin: 50% 100%;
                   -webkit-mask-image: linear-gradient(to bottom, transparent 0%, #000 10%), linear-gradient(to right, transparent 0%, #000 8%, #000 92%, transparent 100%);
                   -webkit-mask-composite: source-in; mask-composite: intersect; }
      #v-f1, #v-f2, #v-f3, #v-f4 { transform: translateX(60px) scale(.86); }
      #v-f5 { transform: translateX(150px) scale(.86); }

      /* repère technique : point + trait + légende */
      .repere { position: absolute; z-index: 6; }
      .repere .pt { position: absolute; width: 18px; height: 18px; margin: -9px 0 0 -9px; border-radius: 50%; background: var(--creme);
                    box-shadow: 0 0 0 2px var(--encre); }
      .repere .anneau { opacity: 0; position: absolute; width: 18px; height: 18px; margin: -9px 0 0 -9px; border-radius: 50%; border: 2px solid var(--encre); }
      .repere .trait { position: absolute; height: 2px; background: var(--encre); top: -1px; transform-origin: 100% 50%; }
      .repere .txt { position: absolute; white-space: nowrap; font: 800 26px/1 var(--sans); letter-spacing: .22em; text-transform: uppercase; top: -84px; }
      .repere .txt b { display: block; font: 600 46px/1 var(--serif); letter-spacing: 0; text-transform: none; margin-top: 10px; }

      #marque { position: absolute; inset: 290px 120px auto auto; width: 150px; height: auto; z-index: 7; }
      #compteur { position: absolute; right: 120px; top: 284px; font: 800 26px/1 var(--sans); letter-spacing: .24em; z-index: 7; white-space: nowrap; }
      #compteur span { position: absolute; right: 0; top: 0; }
      .nom { position: absolute; left: 120px; top: 1090px; font: 600 64px/1 var(--serif); white-space: nowrap; }
      .nom em { font-style: italic; }
      .nom small { display: block; margin-top: 14px; font: 800 26px/1 var(--sans); letter-spacing: .26em; text-transform: uppercase; }

      #eclat { position: absolute; top: 0; left: -700px; width: 600px; height: 1920px; z-index: 8; mix-blend-mode: screen; opacity: 0;
               background: linear-gradient(100deg, rgba(255,248,232,0) 0%, rgba(255,248,232,.55) 50%, rgba(255,248,232,0) 100%); }
      #vignette { position: absolute; inset: 0; z-index: 9; pointer-events: none;
                  background: radial-gradient(120% 80% at 50% 45%, rgba(0,0,0,0) 55%, rgba(28,33,29,.22) 100%); }

      /* écran final */
      #fin { z-index: 10; background: var(--vert); color: var(--creme); }
      #arche { position: absolute; inset: auto; left: 280px; top: 118px; width: 520px; height: 700px; z-index: 11; object-fit: cover;
               object-position: 50% 26%; border-radius: 260px 260px 0 0; }
      #arche-cadre { position: absolute; left: 50%; top: 100px; width: 556px; height: 736px; margin-left: -278px; border: 2px solid rgba(245,240,230,.55);
                     border-radius: 278px 278px 0 0; border-bottom: 0; }
      #logo { position: absolute; left: 50%; top: 880px; width: 500px; margin-left: -250px; }
      #devise { position: absolute; left: 120px; width: 840px; top: 964px; text-align: center; font: 600 60px/1 var(--serif); }
      #prix { position: absolute; left: 120px; width: 840px; top: 1052px; text-align: center; font: 700 32px/1 var(--sans); letter-spacing: .02em; }
      #livraison { position: absolute; left: 120px; width: 840px; top: 1100px; text-align: center; font: 800 28px/1 var(--sans);
                   letter-spacing: .1em; text-transform: uppercase; color: var(--lin); }
      #bouton { position: absolute; left: 50%; top: 1152px; transform: translateX(-50%); border: 2px solid var(--creme); color: var(--creme);
                font: 900 28px/1 var(--sans); letter-spacing: .28em; text-transform: uppercase; padding: 24px 54px 23px; white-space: nowrap; }

      #grain { position: absolute; left: -128px; top: -128px; width: 1336px; height: 2176px; background: url("assets/grain.png");
               opacity: .07; mix-blend-mode: overlay; pointer-events: none; z-index: 50; }
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="$DUREE" data-width="1080" data-height="1920">
      <div id="fond-produit" class="clip" data-start="$a_s" data-duration="$AB_D"></div>
      <div id="fond-coloris" class="clip fond" data-start="$f1_s" data-duration="$F_D"></div>
$VIDEOS
      <!-- O : appartement haussmannien -->
      <div id="t-o" class="scene clip" data-start="$o_s" data-duration="$o_d">
        <div id="voile-o"></div>
        <div class="titre etroit">
          <div class="label"><i></i>Le réversible</div>
          <div class="h"><span class="ligne"><span class="in">Un</span></span><span class="ligne"><span class="in">gilet.</span></span></div>
        </div>
      </div>

      <!-- C : macro du col -->
      <div id="t-c" class="scene clip" data-start="$c_s" data-duration="$c_d">
        <div class="titre">
          <div class="label"><i></i>Col montant</div>
          <div class="h"><span class="ligne"><span class="in">Un zip.</span></span></div>
        </div>
      </div>

      <!-- A : le zip s'ouvre seul -->
      <div id="t-a" class="scene clip" data-start="$a_s" data-duration="$a_d">
        <div class="titre">
          <div class="label"><i></i>Réversible</div>
          <div class="h"><span class="ligne"><span class="in">Deux <em>faces</em>.</span></span></div>
        </div>
      </div>

      <div class="repere clip" id="r-a1" data-start="$a_s" data-duration="$a_d" style="left:$RA1X; top:$RA1Y">
        <div class="trait" style="left:-$RA1L; width:$RA1W"></div><div class="anneau"></div><div class="pt"></div>
        <div class="txt" style="left:-$RA1L">Face A<b>Kaki</b></div>
      </div>
      <div class="repere clip" id="r-a2" data-start="$a_s" data-duration="$AB_D" style="left:$RA2X; top:$RA2Y">
        <div class="trait" style="left:-$RA2L; width:$RA2W"></div><div class="anneau"></div><div class="pt"></div>
        <div class="txt" style="left:-$RA2L">Face B<b>Crème</b></div>
      </div>

      <!-- B : face crème -->
      <div id="t-b" class="scene clip" data-start="$b_s" data-duration="$b_d">
        <div class="titre">
          <div class="label"><i></i>Côté clair</div>
          <div class="h"><span class="ligne"><span class="in">Retourne-le.</span></span></div>
        </div>
      </div>

      <!-- D : il ouvre son gilet -->
      <div id="t-d" class="scene clip" data-start="$d_s" data-duration="$d_d">
        <div class="titre etroit">
          <div class="label"><i></i>Kaki &amp; crème</div>
          <div class="h"><span class="ligne"><span class="in">Deux</span></span><span class="ligne"><span class="in"><em>looks</em>.</span></span></div>
        </div>
      </div>

      <!-- E : demi-tour -->
      <div id="t-e" class="scene clip" data-start="$e_s" data-duration="$e_d">
        <div class="titre etroit">
          <div class="label"><i></i>L'ensemble</div>
          <div class="h"><span class="ligne"><span class="in">Trois</span></span><span class="ligne"><span class="in">pièces.</span></span></div>
          <div class="sous">Gilet · haut · pantalon</div>
        </div>
      </div>

      <!-- F : coloris -->
      <div id="t-f" class="scene clip" data-start="$f1_s" data-duration="$F_D">
        <div class="titre etroit">
          <div class="label"><i></i>Du S au XXL</div>
          <div class="h"><span class="ligne"><span class="in">Six</span></span><span class="ligne"><span class="in"><em>coloris</em>.</span></span></div>
        </div>
        <div class="nom" id="n1"><em>Bordeaux</em><small>&amp; crème</small></div>
        <div class="nom" id="n2"><em>Marine</em><small>&amp; crème</small></div>
        <div class="nom" id="n3"><em>Noir</em><small>&amp; crème</small></div>
        <div class="nom" id="n4"><em>Gris</em><small>&amp; gris clair</small></div>
        <div class="nom" id="n5"><em>Marron</em><small>&amp; camel</small></div>
        <div id="compteur"><span id="k1">02 / 06</span><span id="k2">03 / 06</span><span id="k3">04 / 06</span><span id="k4">05 / 06</span><span id="k5">06 / 06</span></div>
      </div>

      <img id="marque" class="clip" data-start="0" data-duration="$f1_s" src="assets/logo-encre.png" alt="Vander" />

      <!-- Fin -->
      <div id="fin" class="scene clip" data-start="$fin_s" data-duration="$fin_d">
        <div id="arche-cadre"></div>
        <img id="logo" src="assets/logo-creme.png" alt="Vander" />
        <div id="devise"><span class="ligne"><span class="in">Le gilet réversible</span></span></div>
        <div id="prix">L'ensemble 3 pièces · 119,99 €</div>
        <div id="livraison">Livraison offerte dès 60 €</div>
        <div id="bouton">Lien en bio</div>
      </div>

      <video id="arche" class="clip" data-start="$fin_s" data-duration="$fin_d" src="assets/clips/fin.mp4" muted playsinline></video>
      <div id="eclat" class="clip" data-start="0" data-duration="$DUREE"></div>
      <div id="vignette" class="clip" data-start="0" data-duration="$DUREE"></div>
      <div id="grain" class="clip" data-start="0" data-duration="$DUREE"></div>
      <audio id="musique" data-start="0" data-duration="$DUREE" data-volume="1" src="assets/musique.wav"></audio>
    </div>

    <script>
      const tl = gsap.timeline({ paused: true });
      const T = 0.6;
      function TITRE(sel, t, fin) {
        tl.fromTo(sel + " .label", { opacity: 0, x: -14 }, { opacity: 1, x: 0, duration: 0.45, ease: "power2.out" }, t + 0.05);
        tl.fromTo(sel + " .label i", { scaleX: 0 }, { scaleX: 1, duration: 0.5, ease: "power3.out" }, t + 0.05);
        tl.fromTo(sel + " .h .in", { yPercent: 115 }, { yPercent: 0, duration: 0.7, ease: "expo.out", stagger: 0.07 }, t + 0.12);
        tl.to(sel + " .titre", { opacity: 0, duration: 0.18, ease: "power1.in" }, fin - 0.2);
      }
      function REPERE(sel, t, fin) {
        tl.fromTo(sel + " .pt", { scale: 0 }, { scale: 1, duration: 0.35, ease: "back.out(3)" }, t);
        tl.fromTo(sel + " .anneau", { scale: 1, opacity: 0.9 }, { scale: 3.2, opacity: 0, duration: 0.9, ease: "power2.out", immediateRender: false }, t + 0.05);
        tl.fromTo(sel + " .trait", { scaleX: 0 }, { scaleX: 1, duration: 0.45, ease: "power3.out" }, t + 0.1);
        tl.fromTo(sel + " .txt", { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.4, ease: "power2.out" }, t + 0.3);
        tl.to(sel, { opacity: 0, duration: 0.18 }, fin - 0.2);
      }
      function ECLAT(t) {
        tl.fromTo("#eclat", { x: 0, opacity: 0.9 }, { x: 2400, opacity: 0.9, duration: 0.55, ease: "power2.inOut", immediateRender: false }, t - 0.3);
        tl.set("#eclat", { opacity: 0 }, t + 0.26);
      }
$JS
      for (let f = 0; f < Math.ceil($DUREE * 15); f++) {
        tl.set("#grain", { x: -Math.round(64 + 60 * Math.sin(f * 12.9898)), y: -Math.round(64 + 60 * Math.sin(f * 78.233)) }, f / 15);
      }
      window.__timelines = window.__timelines || {};
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
"""


def composer(rep):
    from string import Template
    tps, duree = temps()
    v = {"DUREE": duree}
    for sid, (s, d) in tps.items():
        v[f"{sid}_s"], v[f"{sid}_d"] = s, d
    v["AB_D"] = round(tps["a"][1] + tps["b"][1], 3)
    v["F_D"] = round(sum(tps[f"f{i}"][1] for i in range(1, 6)), 3)
    videos = []
    for sid, clip, ms, n, vit in SEQ:
        if sid == "fin":
            continue
        s, d = tps[sid]
        videos.append(f'      <video id="v-{sid}" class="clip plan" data-start="{s}" data-duration="{d}" '
                      f'src="assets/clips/{sid}.mp4" muted playsinline></video>')
    v["VIDEOS"] = "\n".join(videos)
    for k, val in rep.items():
        v[k] = val
    js = []
    for sid in ("o", "c", "a", "b", "d", "e"):
        s, d = tps[sid]
        js.append(f'      TITRE("#t-{sid}", {s}, {round(s + d, 3)});')
    f1 = tps["f1"][0]
    ff = round(f1 + v["F_D"], 3)
    js.append(f'      TITRE("#t-f", {f1}, {ff});')
    a_s, a_d = tps["a"]
    js.append(f'      REPERE("#r-a1", {rep["t_a1"]}, {rep["t_a2"]});')
    js.append(f'      REPERE("#r-a2", {rep["t_a2"]}, {round(a_s + a_d + tps["b"][1], 3)});')
    js.append('      tl.set("#r-a2", { opacity: 1 }, 0);')
    js.append('      tl.set("#eclat", { opacity: 0, x: 0 }, 0);')
    # au plan B (face crème dehors), le point de « Face B » glisse sur le panneau crème, la légende reste en place
    b0 = tps["b"][0]
    js.append(f'      tl.set("#r-a2", {{ left: 626 }}, 0); tl.set("#r-a2", {{ left: 330 }}, {b0});')
    js.append(f'      tl.set("#r-a2 .trait", {{ left: -506, width: 488 }}, 0); tl.set("#r-a2 .trait", {{ left: -210, width: 192 }}, {b0});')
    js.append(f'      tl.set("#r-a2 .txt", {{ left: -506 }}, 0); tl.set("#r-a2 .txt", {{ left: -210 }}, {b0});')
    for i in range(1, 6):
        s, d = tps[f"f{i}"]
        js.append(f'      tl.fromTo("#n{i}", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }}, {s});')
        js.append(f'      tl.set("#k{i}", {{ opacity: 1 }}, {s});')
        js.append(f'      tl.set("#k{i}", {{ opacity: 0 }}, 0);')
        if i < 5:
            js.append(f'      tl.set("#n{i}", {{ opacity: 0 }}, {round(s + d, 3)});')
            js.append(f'      tl.set("#k{i}", {{ opacity: 0 }}, {round(s + d, 3)});')
    for sid in rep["eclats"]:
        js.append(f'      ECLAT({tps[sid][0]});')
    fs, fd = tps["fin"]
    js += [
        f'      tl.fromTo("#fin", {{ yPercent: 100 }}, {{ yPercent: 0, duration: 0.55, ease: "power4.inOut" }}, {fs - 0.3});',
        f'      tl.fromTo("#arche", {{ clipPath: "inset(100% 0% 0% 0%)" }}, {{ clipPath: "inset(0% 0% 0% 0%)", duration: 0.9, ease: "power3.inOut" }}, {fs + 0.2});',
        f'      tl.fromTo("#arche-cadre", {{ opacity: 0, scale: 0.97 }}, {{ opacity: 1, scale: 1, duration: 0.9, ease: "power2.out" }}, {fs + 0.5});',
        f'      tl.fromTo("#logo", {{ clipPath: "inset(0% 100% 0% 0%)" }}, {{ clipPath: "inset(0% 0% 0% 0%)", duration: 0.9, ease: "power3.inOut" }}, {rep["logo"]});',
        f'      tl.fromTo("#devise .in", {{ yPercent: 115 }}, {{ yPercent: 0, duration: 0.7, ease: "expo.out" }}, {round(rep["logo"] + 0.45, 3)});',
        f'      tl.fromTo("#prix", {{ opacity: 0, y: 12 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: "power2.out" }}, {round(rep["logo"] + 0.9, 3)});',
        f'      tl.fromTo("#livraison", {{ opacity: 0, y: 12 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: "power2.out" }}, {round(rep["logo"] + 1.1, 3)});',
        f'      tl.fromTo("#bouton", {{ opacity: 0, scale: 0.9 }}, {{ opacity: 1, scale: 1, duration: 0.45, ease: "back.out(2)" }}, {round(rep["logo"] + 1.15, 3)});',
        f'      tl.to("#bouton", {{ backgroundColor: "rgba(245,240,230,.16)", duration: 0.3, yoyo: true, repeat: 1 }}, {round(rep["logo"] + 2.3, 3)});',
        f'      tl.fromTo("#marque", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.6 }}, 0.2);',
    ]
    v["JS"] = "\n".join(js)
    html = Template(GABARIT).substitute(v)
    (PROJET / "index.html").write_text(html)
    print("index.html", duree, "s")


REGLAGES = {
    # repères sur le plan A (zip qui s'ouvre) : position du point, longueur du trait, décalage texte
    "RA1X": "402px", "RA1Y": "1150px", "RA1L": "282px", "RA1W": "264px",
    "RA2X": "626px", "RA2Y": "1215px", "RA2L": "506px", "RA2W": "488px",
    "t_a1": 4.55, "t_a2": 6.4,
    "eclats": ["c", "d", "f1"],
}


def cues():
    tps, _ = temps()
    return {"drop": tps["d"][0] + 1.8, "arpege": tps["c"][0], "zip": (tps["a"][0] + 0.05, 1.45),
            "lumiere": tps["c"][0] + 0.9, "logo": round(tps["fin"][0] + 0.55, 3)}


def tout():
    couper()
    logo_encre()
    musique(A / "musique.wav", cues())
    composer(REGLAGES | {"logo": cues()["logo"]})


if __name__ == "__main__":
    {"tout": tout, "couper": couper, "composer": lambda: composer(REGLAGES | {"logo": cues()["logo"]}),
     "musique": lambda: musique(A / "musique.wav", cues())}[sys.argv[1] if len(sys.argv) > 1 else "tout"]()
