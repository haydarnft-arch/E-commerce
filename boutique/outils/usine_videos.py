#!/usr/bin/env python3
"""Usine à vidéos Vander : voix off + photos produit -> vidéos TikTok/Reels 1080x1920.

Usage :
    python3 boutique/outils/usine_videos.py            # toutes les vidéos de videos.json
    python3 boutique/outils/usine_videos.py kaki-probleme marine-surtout-pas

Chaque vidéo de boutique/videos/videos.json donne :
    nom, couleur, clair (nom de la face claire), script (probleme | surtout-pas | prix),
    texte (ce que dit la voix), voix (fichier dans boutique/videos/voix/).
Les sous-titres sont calés sur la voix par reconnaissance vocale (faster-whisper),
donc une voix enregistrée au téléphone marche aussi.
Pas de musique : on ajoute un son tendance directement dans TikTok/Instagram.
"""
import json
import math
import re
import subprocess
import sys
import unicodedata
from difflib import SequenceMatcher
from multiprocessing import Pool
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

RACINE = Path(__file__).resolve().parents[2]
DOSSIER = RACINE / "boutique" / "videos"
PHOTOS = RACINE / "photos" / "ensemble-gilet-reversible"
SIX_GILETS = RACINE / "boutique" / "theme-images" / "vander-gilets-6-couleurs.jpg"
LOGO_CREME = RACINE / "boutique" / "charte" / "vander-logo-creme.png"

W, H, FPS = 1080, 1920, 30
FOND_PHOTO = (240, 240, 240)
VERT = (31, 51, 41)
CREME = (245, 240, 230)
ROUGE = (163, 48, 42)
FIN_APRES_VOIX = 1.0  # secondes d'écran de fin après la dernière syllabe

# Pour l'écran « 2e ensemble -20 % » : la couleur montrée à côté.
PARTENAIRE = {"kaki": "marine", "marine": "kaki", "noir": "bordeaux",
              "bordeaux": "noir", "gris": "marron", "marron": "gris"}

# Groupes de mots dits -> texte affiché (False = fond vert, True = fond rouge promo)
FUSIONS = [
    (["moins", "vingt", "pour", "cent"], "-20 %", True),
    (["cent", "dixneuf", "quatrevingtdixneuf"], "119,99 €", False),
    (["cent", "quatorze", "quatrevingtdixneuf"], "114,99 €", False),
    (["soixante", "euros"], "60 €", False),
    (["deuxième"], "2E", False),
]


# ---------------------------------------------------------------- texte

def norm(mot):
    mot = mot.lower().replace("’", "'")
    return re.sub(r"[^a-z0-9àâäçéèêëîïôöùûüÿœæ]", "", mot)


def jetons(texte):
    """Mots du script, la ponctuation isolée (« ? », « ! », « : ») collée au mot d'avant."""
    out = []
    for brut in texte.split():
        if not norm(brut):
            if out:
                out[-1]["brut"] += " " + brut
            continue
        out.append({"brut": brut, "n": norm(brut)})
    for j in out:
        j["fin_phrase"] = bool(re.search(r"[.!?…]\s*»?$", j["brut"]))
    return out


# ---------------------------------------------------------------- voix

def lire_audio(chemin):
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(chemin), "-f", "f32le",
                          "-ac", "1", "-ar", "16000", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(pcm, dtype=np.float32)


_modele = None


def mots_whisper(audio, texte):
    global _modele
    if _modele is None:
        from faster_whisper import WhisperModel
        _modele = WhisperModel("small", device="cpu", compute_type="int8")
    # Pas le script entier en indice : Whisper saute alors parfois la 1re phrase.
    segments, _ = _modele.transcribe(audio, language="fr", word_timestamps=True,
                                     initial_prompt="Vander, ensemble réversible.", vad_filter=False)
    mots = []
    for s in segments:
        for m in s.words:
            if norm(m.word):
                mots.append({"n": norm(m.word), "debut": m.start, "fin": m.end})
    return mots


def bornes_voix(audio, seuil=0.02):
    fort = np.flatnonzero(np.abs(audio) > seuil)
    if not len(fort):
        return 0.0, len(audio) / 16000
    return fort[0] / 16000, fort[-1] / 16000


def caler(js, mots, duree, bornes=None):
    """Donne un début/fin à chaque mot du script en le rapprochant des mots reconnus."""
    v0, v1 = bornes or (0.0, duree)
    a = [j["n"] for j in js]
    b = [m["n"] for m in mots]
    for bloc in SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(bloc.size):
            js[bloc.a + k]["debut"] = mots[bloc.b + k]["debut"]
            js[bloc.a + k]["fin"] = mots[bloc.b + k]["fin"]
    # trous : répartis au prorata du nombre de lettres entre les voisins calés
    i = 0
    while i < len(js):
        if "debut" in js[i]:
            i += 1
            continue
        k = i
        while k < len(js) and "debut" not in js[k]:
            k += 1
        t0 = js[i - 1]["fin"] if i > 0 else v0
        t1 = js[k]["debut"] if k < len(js) else v1
        if t1 < t0:
            t1 = t0
        lettres = [max(1, len(js[x]["n"])) for x in range(i, k)]
        total, t = sum(lettres), t0
        for x, l in zip(range(i, k), lettres):
            js[x]["debut"] = t
            t += (t1 - t0) * l / total
            js[x]["fin"] = t
        i = k
    return js


def sous_titres(js):
    """Groupes affichés à l'écran, mot par mot (les petits mots collés au suivant)."""
    items, i = [], 0
    while i < len(js):
        for seq, txt, promo in FUSIONS:
            if [j["n"] for j in js[i:i + len(seq)]] == seq:
                items.append({"txt": txt, "promo": promo, "debut": js[i]["debut"],
                              "idx": i, "fin_phrase": js[i + len(seq) - 1]["fin_phrase"]})
                i += len(seq)
                break
        else:
            brut = js[i]["brut"]
            txt = re.sub(r"[,.;«»…]", "", brut).strip().upper()
            items.append({"txt": txt, "promo": False, "debut": js[i]["debut"],
                          "idx": i, "fin_phrase": js[i]["fin_phrase"]})
            i += 1
    groupes = []
    for it in items:
        g = groupes[-1] if groupes else None
        court = g and len(g["dernier"]) <= 2 and not g["promo"] and not it["promo"] \
            and not g["fin_phrase"] and len(g["txt"]) + 1 + len(it["txt"]) <= 16
        if court:
            g["txt"] += " " + it["txt"]
            g["dernier"] = it["txt"]
            g["fin_phrase"] = it["fin_phrase"]
        else:
            groupes.append({"txt": it["txt"], "promo": it["promo"], "debut": it["debut"],
                            "dernier": it["txt"], "fin_phrase": it["fin_phrase"]})
    for a, b in zip(groupes, groupes[1:]):
        a["fin"] = b["debut"]
    if groupes:
        groupes[-1]["fin"] = groupes[-1]["debut"] + 1.0
    return groupes


def phrases(js):
    out, cur = [], []
    for j in js:
        cur.append(j)
        if j["fin_phrase"]:
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


# ---------------------------------------------------------------- images

def police(taille, poids=900):
    f = ImageFont.truetype(str(DOSSIER / "polices" / "NunitoSans.ttf"), taille)
    f.set_variation_by_axes([poids])
    return f


class Photo:
    """Photo prête à être recadrée en 1080x1920 avec zoom lent."""
    MARGE = 1.35

    def __init__(self, chemin, fond=FOND_PHOTO, largeur=W, hauteur=H):
        im = chemin if isinstance(chemin, Image.Image) else Image.open(chemin)
        if im.mode in ("RGBA", "LA", "P"):
            im = im.convert("RGBA")
            base = Image.new("RGBA", im.size, fond + (255,))
            im = Image.alpha_composite(base, im)
        im = im.convert("RGB")
        self.w, self.h = largeur, hauteur
        e = max(largeur * self.MARGE / im.width, hauteur * self.MARGE / im.height)
        self.im = im.resize((round(im.width * e), round(im.height * e)), Image.LANCZOS)

    def rendu(self, zoom=1.0, cx=0.5, cy=0.5):
        bw, bh = self.w * self.MARGE / zoom, self.h * self.MARGE / zoom
        x = min(max(cx * self.im.width - bw / 2, 0), self.im.width - bw)
        y = min(max(cy * self.im.height - bh / 2, 0), self.im.height - bh)
        return self.im.resize((self.w, self.h), Image.BILINEAR, box=(x, y, x + bw, y + bh))


class Detourage(Photo):
    """Gilet détouré posé sur fond photo, à la même échelle qu'un gilet seul."""

    def __init__(self, chemin):
        im = Image.open(chemin).convert("RGBA")
        toile = Image.new("RGBA", (2048, 3072), FOND_PHOTO + (255,))
        e = 2200 / im.height
        im = im.resize((round(im.width * e), 2200), Image.LANCZOS)
        toile.alpha_composite(im, ((2048 - im.width) // 2, (3072 - im.height) // 2))
        super().__init__(toile.convert("RGB"))


def doux(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


class Images:
    def __init__(self, couleur):
        self.couleur = couleur
        self.cache = {}

    def get(self, cle, couleur=None, **kw):
        couleur = couleur or self.couleur
        k = (cle, couleur, tuple(sorted(kw.items())))
        if k not in self.cache:
            if cle == "six":
                self.cache[k] = Photo(SIX_GILETS, largeur=W, hauteur=H)
            elif cle == "3-cote-clair" and not (PHOTOS / f"ensemble-gilet-reversible-{couleur}-3-cote-clair.jpg").exists():
                self.cache[k] = Detourage(DOSSIER / "images" / f"gilet-{couleur}-b.webp")
            else:
                self.cache[k] = Photo(PHOTOS / f"ensemble-gilet-reversible-{couleur}-{cle}.jpg", **kw)
        return self.cache[k]


# ---------------------------------------------------------------- scènes
# Une scène = fonction (t dans la scène, durée, contexte) -> image 1080x1920.

def zoom_lent(cle, z0=1.0, z1=1.1, cx=0.5, cy=0.45):
    def f(t, d, c):
        return c.img.get(cle).rendu(z0 + (z1 - z0) * doux(t / max(d, 0.01)), cx, cy)
    return f


def coupe_sur_mot(avant, apres, mot):
    """Montre « avant » puis coupe sur « apres » au moment où le mot est dit."""
    def f(t, d, c):
        tm = c.moment(mot)
        return (apres if tm is not None and c.t_abs >= tm else avant)(t, d, c)
    return f


def alterne(a, b, periode=0.22):
    def f(t, d, c):
        return c.img.get(a if int(t / periode) % 2 == 0 else b).rendu(1.05, 0.5, 0.45)
    return f


def retourne(a, b, mot, duree=0.45):
    """Le gilet se retourne (écrasement horizontal) au moment du mot."""
    def f(t, d, c):
        tm = c.moment(mot)
        debut = (tm - c.t0) if tm is not None else d * 0.3
        p = (t - debut) / duree
        if p <= 0:
            return c.img.get(a).rendu(1.0 + 0.04 * t, 0.5, 0.45)
        if p >= 1:
            return c.img.get(b).rendu(1.06 + 0.03 * (t - debut - duree), 0.5, 0.45)
        cle, ech = (a, math.cos(p * math.pi)) if p < 0.5 else (b, -math.cos(p * math.pi))
        src = c.img.get(cle).rendu(1.03, 0.5, 0.45)
        lw = max(2, round(W * abs(ech)))
        out = Image.new("RGB", (W, H), FOND_PHOTO)
        out.paste(src.resize((lw, H), Image.BILINEAR), ((W - lw) // 2, 0))
        return out
    return f


def panoramique(t, d, c):
    ph = c.img.get("six")
    e = H / ph.im.height * 1.0
    larg = ph.im.width * e
    x = (larg - W) * doux(t / max(d, 0.01))
    bw = W / e
    return ph.im.resize((W, H), Image.BILINEAR, box=(x / e, 0, x / e + bw, ph.im.height))


def attendez(t, d, c):
    """« Mais attendez ! » : flash, coup de zoom et petite secousse."""
    if t < 2 / FPS:
        return Image.new("RGB", (W, H), (255, 255, 255))
    z = 1.28 - 0.12 * doux(t / 0.35)
    a = 14 * math.exp(-t * 7)
    im = c.img.get("2-ouvert").rendu(z, 0.5, 0.22)
    return im.transform(im.size, Image.AFFINE, (1, 0, a * math.sin(t * 70), 0, 1, a * math.cos(t * 55)),
                        resample=Image.BILINEAR, fillcolor=FOND_PHOTO)


def duo(t, d, c):
    """« Le 2e ensemble » : deux couleurs côte à côte, la 2e arrive par la droite."""
    gauche = c.img.get("1-face", largeur=W // 2).rendu(1.0 + 0.05 * t / d, 0.5, 0.45)
    droite = c.img.get("1-face", couleur=PARTENAIRE[c.couleur], largeur=W // 2).rendu(1.0 + 0.05 * t / d, 0.5, 0.45)
    out = Image.new("RGB", (W, H), FOND_PHOTO)
    out.paste(gauche, (0, 0))
    x = round(W // 2 + (W // 2) * (1 - doux(t / 0.3)))
    out.paste(droite, (x, 0))
    ImageDraw.Draw(out).rectangle((W // 2 - 3, 0, W // 2 + 2, H), fill=CREME)
    return out


def ecran_fin(t, d, c):
    out = Image.new("RGB", (W, H), VERT)
    logo = c.logo
    out.paste(logo, ((W - logo.width) // 2, 660), logo)
    dr = ImageDraw.Draw(out)
    if c.t_abs >= (c.moment("livraison") or c.t0):
        f = police(66, 800)
        txt = "LIVRAISON OFFERTE"
        tw = dr.textlength(txt, font=f)
        dr.text(((W - tw) / 2, 930), txt, font=f, fill=CREME)
    tl = c.moment("lien")
    if tl is None or c.t_abs >= tl:
        f = police(92, 900)
        txt = "LIEN EN BIO"
        x0, y0, x1, y1 = dr.textbbox((0, 0), txt, font=f)
        bx = (W - (x1 - x0)) / 2
        dr.rectangle((bx - 48, 1080, bx + (x1 - x0) + 48, 1080 + (y1 - y0) + 64), fill=CREME)
        dr.text((bx - x0, 1080 + 32 - y0), txt, font=f, fill=VERT)
    return out


def plan(script, clair_existe=True):
    gilet_clair = "3-cote-clair"
    if script == "probleme":
        return [
            zoom_lent("1-face", 1.0, 1.14, 0.5, 0.4),
            coupe_sur_mot(zoom_lent("6-gilet-seul", 1.0, 1.05), zoom_lent(gilet_clair, 1.0, 1.05), "{clair}"),
            alterne("6-gilet-seul", gilet_clair),
            zoom_lent("7-gilet-ouvert", 1.0, 1.1),
            coupe_sur_mot(retourne("6-gilet-seul", gilet_clair, "retournes"), zoom_lent("2-ouvert", 1.08, 1.15, 0.5, 0.35), "change"),
            zoom_lent("5-a-plat", 1.0, 1.12),
            attendez, duo, ecran_fin,
        ]
    if script == "surtout-pas":
        return [
            coupe_sur_mot(zoom_lent("1-face", 1.0, 1.08, 0.5, 0.4), zoom_lent("4-dos", 1.05, 1.12, 0.5, 0.4), "porter"),
            retourne("6-gilet-seul", gilet_clair, "{clair}"),
            coupe_sur_mot(zoom_lent("5-a-plat", 1.0, 1.06), zoom_lent("2-ouvert", 1.05, 1.12, 0.5, 0.35), "looks"),
            panoramique,
            attendez, duo, ecran_fin,
        ]
    if script == "prix":
        return [
            zoom_lent("5-a-plat", 1.0, 1.14),
            retourne("6-gilet-seul", gilet_clair, "faces"),
            coupe_sur_mot(zoom_lent("1-face", 1.0, 1.06, 0.5, 0.4), zoom_lent("2-ouvert", 1.05, 1.12, 0.5, 0.35), "look"),
            attendez, duo, ecran_fin,
        ]
    raise ValueError(script)


# ---------------------------------------------------------------- sous-titres à l'écran

class Bulle:
    def __init__(self, txt, promo):
        f = police(112, 900)
        tmp = ImageDraw.Draw(Image.new("RGB", (1, 1)))
        x0, y0, x1, y1 = tmp.textbbox((0, 0), txt, font=f)
        px, py = 38, 26
        self.im = Image.new("RGBA", (x1 - x0 + 2 * px, y1 - y0 + 2 * py), (ROUGE if promo else VERT) + (255,))
        ImageDraw.Draw(self.im).text((px - x0, py - y0), txt, font=f, fill=CREME)

    def coller(self, fond, age):
        e = 0.82 + 0.18 * doux(age / 0.09)
        im = self.im if e >= 0.999 else self.im.resize((round(self.im.width * e), round(self.im.height * e)), Image.BILINEAR)
        fond.paste(im, ((W - im.width) // 2, 1180 - im.height // 2), im)


# ---------------------------------------------------------------- montage

class Contexte:
    def __init__(self, couleur, clair, js):
        self.couleur, self.clair, self.js = couleur, clair, js
        self.img = Images(couleur)
        self.t0 = self.t_abs = 0.0
        self.phrase = []
        logo = Image.open(LOGO_CREME).convert("RGBA")
        self.logo = logo.resize((800, round(logo.height * 800 / logo.width)), Image.LANCZOS)

    def moment(self, mot):
        if mot == "{clair}":
            mot = norm(self.clair.split()[0])
        for j in self.phrase:
            if j["n"].startswith(mot):
                return j["debut"]
        return None


def fabriquer(v):
    voix = DOSSIER / "voix" / v["voix"]
    sortie = DOSSIER / "sortie" / f"vander-{v['nom']}.mp4"
    sortie.parent.mkdir(exist_ok=True)
    audio = lire_audio(voix)
    duree_voix = len(audio) / 16000
    js = caler(jetons(v["texte"]), mots_whisper(audio, v["texte"]), duree_voix, bornes_voix(audio))
    groupes = sous_titres(js)
    ph = phrases(js)
    scenes = plan(v["script"])
    if len(scenes) != len(ph):
        raise SystemExit(f"{v['nom']} : {len(ph)} phrases pour {len(scenes)} plans")
    debuts = [0.0] + [p[0]["debut"] - 0.04 for p in ph[1:]]
    total = duree_voix + FIN_APRES_VOIX
    fins = debuts[1:] + [total]
    c = Contexte(v["couleur"], v.get("clair", "crème"), js)
    bulles = {}
    debut_fin = debuts[-1]

    ff = subprocess.Popen([
        "ffmpeg", "-v", "error", "-y",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-i", str(voix), "-af", "apad", "-t", f"{total:.3f}",
        "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(sortie)], stdin=subprocess.PIPE)
    n = math.ceil(total * FPS)
    for k in range(n):
        t = k / FPS
        i = max(x for x in range(len(debuts)) if debuts[x] <= t)
        c.t0, c.t_abs, c.phrase = debuts[i], t, ph[i]
        im = scenes[i](t - debuts[i], fins[i] - debuts[i], c)
        if t < debut_fin:
            for g in groupes:
                if g["debut"] <= t < g["fin"]:
                    key = (g["txt"], g["promo"])
                    if key not in bulles:
                        bulles[key] = Bulle(*key)
                    bulles[key].coller(im, t - g["debut"])
                    break
        ff.stdin.write(im.tobytes())
    ff.stdin.close()
    if ff.wait():
        raise SystemExit(f"ffmpeg a échoué pour {v['nom']}")
    (DOSSIER / "sortie" / f"vander-{v['nom']}.json").write_text(json.dumps(
        {"sous_titres": [{k: g[k] for k in ("txt", "debut", "fin")} for g in groupes],
         "duree": round(total, 2)}, ensure_ascii=False, indent=1))
    return f"{sortie.name} : {total:.1f} s, {sortie.stat().st_size / 1e6:.1f} Mo"


def main():
    videos = json.loads((DOSSIER / "videos.json").read_text())
    voulues = sys.argv[1:]
    if voulues:
        videos = [v for v in videos if v["nom"] in voulues]
    with Pool(min(4, len(videos))) as pool:
        for r in pool.imap_unordered(fabriquer, videos):
            print(r, flush=True)


if __name__ == "__main__":
    main()
