#!/usr/bin/env python3
"""Pub Vander animée avec Kling (vraies photos du produit -> clips vidéo).

    python3 boutique/outils/pub_kling.py images          # fabrique les images de départ
    python3 boutique/outils/pub_kling.py lancer A D ...  # envoie les plans à Kling (1 envoi par plan)
    python3 boutique/outils/pub_kling.py suivre          # récupère les clips terminés

Les images de départ sont les photos du produit, posées sur un fond studio
sable (couleur Vander) au format 9:16. Kling ne fait que les animer : le
vêtement vient toujours d'une vraie photo, jamais d'une invention.
La clé Kling est ajoutée par le proxy de la session : rien à mettre ici.
"""
import base64
import json
import sys
import time
import urllib.request
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

RACINE = Path(__file__).resolve().parents[2]
PHOTOS = RACINE / "photos" / "ensemble-gilet-reversible"
PROJET = RACINE / "boutique" / "videos" / "pub-kling"
IMAGES = PROJET / "images-depart"
CLIPS = PROJET / "clips"
SUIVI = PROJET / "kling.json"
API = "https://api-singapore.klingai.com"

SABLE_CENTRE = np.array([236, 228, 213], np.float32)
SABLE_BORD = np.array([206, 194, 173], np.float32)


def photo(couleur, n):
    return next(PHOTOS.glob(f"ensemble-gilet-reversible-{couleur}-{n}-*.jpg"))


# ------------------------------------------------------------------ fond sable

def fond_sable(h, w, cx=0.5, cy=0.42):
    """Fond studio : sable clair derrière le sujet, plus soutenu vers les bords."""
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    r = np.sqrt(((x / w - cx) / 0.75) ** 2 + ((y / h - cy) / 0.95) ** 2)
    t = np.clip(r, 0, 1) ** 1.6
    return SABLE_CENTRE * (1 - t[..., None]) + SABLE_BORD * t[..., None]


def poser_sur_sable(im):
    """Remplace le fond gris clair d'une photo par le fond sable, ombres gardées."""
    px = im.astype(np.float32)
    lum = px.mean(axis=2)
    chroma = px.max(axis=2) - px.min(axis=2)
    candidat = ((chroma < 10) & (lum > 150)).astype(np.uint8)
    _, lab = cv2.connectedComponents(candidat)
    bord = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    fond = np.isin(lab, list(bord)).astype(np.float32)
    fond = cv2.GaussianBlur(fond, (0, 0), 1.2)

    # plaque d'éclairage du fond (sans les ombres) -> rapport = ombre seule
    h, w = lum.shape
    pas = 16
    petit = cv2.resize(lum, (w // pas, h // pas), interpolation=cv2.INTER_AREA)
    m = cv2.resize((fond > 0.99).astype(np.float32), (w // pas, h // pas), interpolation=cv2.INTER_AREA) > 0.99
    m &= petit > 225
    yy, xx = np.nonzero(m)
    X = np.stack([np.ones_like(xx), xx, yy, xx * xx, yy * yy, xx * yy], 1).astype(np.float64)
    coef, *_ = np.linalg.lstsq(X, petit[yy, xx], rcond=None)
    gy, gx = np.mgrid[0:h // pas, 0:w // pas]
    G = np.stack([np.ones_like(gx), gx, gy, gx * gx, gy * gy, gx * gy], -1) @ coef
    plaque = cv2.resize(G.astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)
    rapport = np.clip(lum / plaque / 0.975, 0.35, 1.0)
    # près des bords de la photo, pas d'ombre : raccord invisible avec la marge ajoutée
    b = 60
    rampe = np.minimum.reduce([np.arange(h)[:, None] + 0 * np.arange(w)[None, :],
                               (h - 1 - np.arange(h))[:, None] + 0 * np.arange(w)[None, :],
                               np.arange(w)[None, :] + 0 * np.arange(h)[:, None],
                               (w - 1 - np.arange(w))[None, :] + 0 * np.arange(h)[:, None]])
    t = np.clip(rampe / b, 0, 1).astype(np.float32)
    rapport = rapport * t + (1 - t)
    return px, fond, rapport


def cadre_916(chemin, largeur, haut, gauche=None, sortie_h=1920, cy=0.42):
    """Photo -> image 9:16 sur fond sable.

    largeur : largeur de la fenêtre prise dans la photo (px de la photo d'origine)
    haut    : position du haut de la fenêtre dans la photo (peut être négatif = marge)
    gauche  : bord gauche de la fenêtre (centré si None)
    """
    im = cv2.imread(str(chemin))[:, :, ::-1]
    px, fond, rapport = poser_sur_sable(im)
    H, W = fond.shape
    hauteur = round(largeur * 16 / 9)
    if gauche is None:
        gauche = (W - largeur) // 2
    # toile = fenêtre 9:16, le fond sable continue hors de la photo
    toile = fond_sable(hauteur, largeur, cy=cy)
    out = toile.copy()
    y0, x0 = max(0, haut), max(0, gauche)
    y1, x1 = min(H, haut + hauteur), min(W, gauche + largeur)
    ty0, tx0 = y0 - haut, x0 - gauche
    sl = (slice(ty0, ty0 + y1 - y0), slice(tx0, tx0 + x1 - x0))
    a = fond[y0:y1, x0:x1, None]
    sable = toile[sl] * rapport[y0:y1, x0:x1, None]
    out[sl] = px[y0:y1, x0:x1] * (1 - a) + sable * a
    out = np.clip(out, 0, 255).astype(np.uint8)
    l = round(sortie_h * 9 / 16)
    return Image.fromarray(out).resize((l, sortie_h), Image.LANCZOS)


PLANS_IMAGES = {
    # nom : (couleur, n° photo, largeur fenêtre, haut, gauche)
    "gilet-kaki": ("kaki", 6, 2048, -330, None),
    "gilet-kaki-ouvert": ("kaki", 7, 2048, -330, None),
    "gilet-creme": ("kaki", 3, 2048, -330, None),
    "col-macro": ("kaki", 7, 760, 430, 980),
    "kaki-face-buste": ("kaki", 1, 1420, -140, 190),
    "kaki-ouvert-buste": ("kaki", 2, 1420, -140, 190),
    "kaki-face": ("kaki", 1, 1900, -230, None),
    "kaki-dos": ("kaki", 4, 1900, -230, None),
    "bordeaux-ouvert": ("bordeaux", 2, 1900, -230, None),
    "marine-ouvert": ("marine", 2, 1900, -230, None),
    "noir-ouvert": ("noir", 2, 1900, -230, None),
    "gris-ouvert": ("gris", 2, 1900, -230, None),
    "marron-ouvert": ("marron", 2, 1900, -230, None),
}


def images(noms=None):
    IMAGES.mkdir(parents=True, exist_ok=True)
    for nom, (c, n, larg, haut, gauche) in PLANS_IMAGES.items():
        if noms and nom not in noms:
            continue
        im = cadre_916(photo(c, n), larg, haut, gauche)
        im.save(IMAGES / f"{nom}.jpg", "JPEG", quality=93)
        print("image", nom, im.size)


# ------------------------------------------------------------------ Kling

GARDE = ("The clothing keeps its exact colour, shape, collar, zip and fit from the image. "
         "Realistic fabric, natural physics, no morphing, no extra pockets, no text, no logo.")

PLANS = {
    # nom : (image de départ, image de fin ou None, durée, texte)
    "A": ("gilet-kaki", "gilet-kaki-ouvert", 5,
          "Luxury product film. An olive green sleeveless zip vest floats on its own, invisible wearer, "
          "on a warm sand-coloured studio backdrop. The silver zip slowly slides down by itself and the "
          "front gently opens, revealing the smooth cream lining. Camera locked, very slow push-in. "
          "Soft key light from the left, gentle shadows. " + GARDE),
    "B": ("gilet-creme", None, 5,
          "Luxury product film. A cream sleeveless zip vest floats on its own, invisible wearer, on a warm "
          "sand-coloured studio backdrop. It turns very slowly about fifteen degrees to the right while a "
          "soft band of light glides across the fabric from left to right. Camera locked. " + GARDE),
    "C": ("col-macro", None, 5,
          "Extreme macro close-up of the collar of a reversible vest: olive green outside, cream inside, "
          "a silver zip running along the edge. The camera drifts slowly upward along the zip, shallow "
          "depth of field, a soft light sweeps across the fabric weave. Calm, precise, premium. " + GARDE),
    "D": ("kaki-face-buste", "kaki-ouvert-buste", 5,
          "Fashion campaign film on a warm sand studio backdrop. The man looks down and calmly opens the "
          "left side of his olive vest with his hand, revealing the cream lining, his other hand stays "
          "in his pocket. One smooth natural motion while the camera slowly pushes in, 50mm look, "
          "soft key light, natural hands. " + GARDE),
    "E": ("kaki-face", "kaki-dos", 5,
          "Fashion campaign film on a warm sand studio backdrop. The man slowly turns around on the spot "
          "to show the back of his outfit and glances back over his shoulder at the camera. One smooth "
          "turn. Camera locked, full body, soft even light. " + GARDE),
}
for _c in ["bordeaux", "marine", "noir", "gris", "marron"]:
    PLANS[f"F-{_c}"] = (f"{_c}-ouvert", None, 3,
                        "Fashion campaign film on a warm sand studio backdrop. The man slowly raises his head "
                        "from his open vest and looks calmly into the camera. Subtle natural breathing, the "
                        "camera pushes in very slowly. Full body, soft even light. " + GARDE)


# plans « Omni » : Kling crée un décor à partir des vraies photos (références)
OMNI = {
    "O": (["kaki", 1], ["kaki", 6], 5,
          "@image_1 shows a man wearing an olive green reversible zip vest with a cream collar and lining, "
          "a cream sweater, olive trousers and white sneakers. @image_2 shows the exact same vest alone. "
          "Cinematic fashion campaign: this same man, wearing exactly this outfit, walks slowly toward the "
          "camera through a grand Parisian Haussmann apartment with tall windows, herringbone parquet and "
          "warm morning sunlight. The camera slowly tracks backward at chest height, 35mm lens, shallow "
          "depth of field, soft warm film look. The outfit stays identical to the images: olive vest with "
          "cream collar, silver zip, cream sweater, olive trousers, white sneakers. Natural walk, natural "
          "hands, no text, no logo."),
    "O2": (["kaki", 1], ["kaki", 6], 5,
           "@image_1 shows a man wearing an olive green reversible zip vest with a cream collar and lining, "
           "a cream sweater and olive trousers. @image_2 shows the exact same vest alone. Cinematic fashion "
           "campaign portrait: this same man stands beside a tall window in a grand Parisian Haussmann "
           "apartment, warm late-afternoon sunlight on his face. He slowly turns his head from the window "
           "and looks calmly into the camera. Medium shot from the waist up, the camera pushes in very "
           "slowly, 50mm lens, shallow depth of field, soft warm film look. The outfit stays identical to "
           "the images: olive vest with cream collar, silver zip, cream sweater. Natural, no text, no logo."),
}


# --- « La Maison Vander » : six hommes, six coloris, un appartement haussmannien
TENUES = {
    "kaki": "an olive green reversible zip vest with a cream collar and cream lining, a cream sweater, olive trousers",
    "bordeaux": "a burgundy reversible zip vest with a cream collar and cream lining, a cream sweater, burgundy trousers",
    "marine": "a navy blue reversible zip vest with a cream collar and cream lining, a cream sweater, navy trousers",
    "noir": "a black reversible zip vest with a cream collar and cream lining, a cream sweater, black trousers",
    "gris": "a charcoal grey reversible zip vest with a light grey lining, a light grey sweater, charcoal trousers",
    "marron": "a dark brown reversible zip vest with a camel collar and camel lining, a camel sweater, dark brown trousers",
}
STYLE = ("Shot like a luxury fashion campaign on 35mm film: natural motivated light, gentle film grain, "
         "warm restrained colour grade, shallow depth of field, calm confident pacing. ")
FIDELE = ("The outfit stays exactly identical to the reference images: same colours, same collar, same silver zip, "
          "same fit, white sneakers. Natural hands, natural walk, no text, no logo, no extra people.")


def maison(c, scene):
    return (f"@image_1 shows a man wearing {TENUES[c]} and white sneakers. @image_2 shows the exact same vest alone. "
            f"{scene} {STYLE}{FIDELE}")


OMNI.update({
    "M1": (["kaki", 1], ["kaki", 6], 5, maison("kaki",
           "Inside a grand Parisian Haussmann apartment, morning sun. Over-the-shoulder shot: this same man stands "
           "in front of a tall antique gilded mirror and slowly straightens the high collar of his vest, looking at "
           "his reflection. The camera pushes in very slowly toward the mirror, 50mm lens, the reflection sharp, "
           "his shoulder soft in the foreground.")),
    "M2": (["kaki", 1], ["kaki", 3], 5,
           "@image_1 shows a man wearing an olive green reversible zip vest, a cream sweater, olive trousers and "
           "white sneakers. @image_2 shows the same reversible vest worn inside out: cream outside with an olive "
           "collar and olive lining. Inside a grand Parisian Haussmann apartment, a tall antique gilded mirror. "
           "This same man stands facing the camera, wearing the vest inside out exactly like @image_2 (cream side "
           "out, olive collar), cream sweater, olive trousers. He slowly turns from the mirror toward the camera "
           "with a faint confident smile. Medium shot, camera static, 50mm, soft morning window light. " + STYLE +
           "Same face as @image_1. Natural hands, no text, no logo, no extra people."),
    "M3": (["bordeaux", 1], ["bordeaux", 6], 5, maison("bordeaux",
           "This same man walks slowly down a grand Parisian stone spiral staircase with a black wrought-iron "
           "railing, soft daylight falling from a skylight above. Low angle, the camera glides backward down the "
           "stairs ahead of him, 35mm lens.")),
    "M4": (["marine", 1], ["marine", 6], 5, maison("marine",
           "This same man stands on a narrow Haussmann balcony with an ornate wrought-iron railing, Paris zinc "
           "rooftops and chimneys behind him at golden hour. He rests one hand on the railing and slowly turns "
           "his head to look into the camera. The camera arcs slowly around him, 50mm, warm backlight on his "
           "shoulders.")),
    "M5": (["noir", 1], ["noir", 6], 5, maison("noir",
           "Evening in a grand Parisian salon lit by a crystal chandelier and warm table lamps, tall dark windows. "
           "This same man walks slowly through open double doors toward the camera. The camera dollies backward "
           "at chest height, 35mm, deep warm shadows, glowing highlights.")),
    "M6": (["gris", 1], ["gris", 6], 5, maison("gris",
           "A quiet Parisian private library with tall wooden bookshelves and soft north window light. This same "
           "man walks slowly along the shelves from left to right. The camera tracks sideways with him at the "
           "same speed, 50mm, books softly out of focus in the foreground.")),
    "M7": (["marron", 1], ["marron", 6], 5, maison("marron",
           "A Parisian inner courtyard with pale stone walls, ivy and wet cobblestones, soft autumn morning light, "
           "a few golden leaves on the ground. This same man walks out through a tall wooden carriage door toward "
           "the camera. The camera slowly tracks backward, 35mm, gentle mist in the air.")),
    "M8": (["kaki", 6], ["kaki", 7], 5,
           "@image_1 and @image_2 show the same olive green reversible zip vest with a cream collar and cream "
           "lining. Still-life luxury product film: this exact vest hangs on a dark wooden valet stand beside a "
           "tall window in a Parisian Haussmann apartment, slanted morning sunbeams with floating dust, herringbone "
           "parquet. The camera arcs very slowly around the vest and pushes in toward the collar and silver zip, "
           "50mm, shallow depth of field. " + STYLE + "The vest stays exactly identical to the references: same "
           "olive colour, cream collar and lining, silver zip, same shape. No person, no text, no logo."),
})

# --- Format viral « escalator » : même homme, même cadre, le coloris change à chaque temps
COULEUR_EN = {"kaki": "olive green", "bordeaux": "burgundy", "marine": "navy blue", "noir": "black",
              "gris": "charcoal grey", "marron": "dark brown"}


def escalator(c):
    return (f"@image_1 shows a man. @image_2 shows a {COULEUR_EN[c]} reversible zip vest. The man from @image_1, same face, "
            f"now wearing exactly the vest from @image_2 ({TENUES[c]}) and white sneakers, rides a long escalator up "
            "toward the camera inside a grand Parisian department store with an ornate art nouveau glass dome and "
            "golden balconies. Fixed camera at the top of the escalator, centred, eye level, 35mm, he stands still "
            "with one hand on the rail and looks straight into the lens with calm confidence. Bright soft daylight "
            "from the dome. " + STYLE + "The vest keeps exactly the colour, collar, silver zip and shape of @image_2. "
            "Natural hands, no text, no logo, no other people in the foreground.")


for _c in COULEUR_EN:
    OMNI[f"X-{_c}"] = (["kaki", 1], [_c, 6], 3, escalator(_c))

OMNI["S"] = (["kaki", 1], ["kaki", 3], 5,
             "@image_1 shows a man wearing an olive green reversible zip vest with a cream collar, a cream sweater, olive "
             "trousers and white sneakers. @image_2 shows the same vest turned inside out: cream outside with an olive "
             "collar. In a bright Parisian Haussmann apartment with herringbone parquet and tall windows, this same man "
             "faces the camera wearing the olive side, then does one fast confident 360 degree spin on the spot; when he "
             "faces the camera again the vest is now cream on the outside exactly like @image_2, olive collar, same "
             "sweater and trousers. He finishes with a slight smile. Full body, fixed camera, 35mm, motion blur during "
             "the spin. " + STYLE + "Same face, natural hands, no text, no logo.")

# --- « Livraison de nuit » (go-fast parodique) : refs = photos [couleur, n], résolution libre
NUIT = ("Cinematic night thriller look, teal and amber grade, anamorphic flares, 35mm film grain, "
        "no text, no logos, no badges, no readable license plate. ")
GOFAST = {
    "G1": ([], 5, "720p",
           "Night. A black compact sport sedan with wide arches and quad exhaust, no visible badges or logos, races "
           "along an empty European motorway. Low tracking shot from a chase car beside the rear wheel, orange "
           "sodium street lights streaking over the glossy paint, rain-wet asphalt reflections, strong motion blur, "
           "then the camera slowly rises behind the car as its red tail lights pull away. " + NUIT + "No other cars."),
    "G2": ([["kaki", 1], ["kaki", 6]], 3, "720p",
           "@image_1 shows a man. @image_2 shows an olive green reversible zip vest with a cream collar. Night, inside a "
           "dark sports car lit only by the dashboard glow and passing orange motorway lights: the man from @image_1, "
           "same face, wearing exactly the vest from @image_2 over a cream sweater, drives with both hands on the "
           "steering wheel, eyes fixed on the road, tense and focused. Medium close-up from the passenger seat, "
           "handheld, shallow depth of field, light streaks sweeping across his face. " + NUIT + "Natural hands."),
    "G3": ([["kaki", 5], ["bordeaux", 5], ["noir", 5]], 5, "1080p",
           "@image_1, @image_2 and @image_3 show folded clothing sets: an olive, a burgundy and a black reversible zip "
           "vest with a cream collar, a cream sweater and matching trousers. Underground concrete car park at night, "
           "cold fluorescent light. Close shot behind a black sport sedan with no badges: the trunk lid slowly lifts "
           "open by itself, revealing the trunk neatly packed with these exact folded clothing sets, olive, burgundy "
           "and black, stacked in tidy rows. Warm light inside the trunk glows on the fabric while the camera slowly "
           "pushes in on the clothes. The clothes keep exactly the colours, cream collars and silver zips of the "
           "references. No people, no bags, no packages, no boxes. " + NUIT),
}

# --- « Go-fast » 30 s : nouveau visage (casting), rendu naturel type caméra réelle
REEL = ("Shot on a real cinema camera at night, documentary realism, natural available light only, slight "
        "handheld micro-shake, visible film grain, real skin texture with pores and small imperfections, no "
        "beauty filter, no CGI look, nothing glossy or plastic. No text, no logos, no badges, no readable plates. ")
VISAGE = ("a 27 year old North African man, short black hair with a low skin fade, combed back, short well-groomed "
          "beard, calm and slightly closed expression, natural olive skin")
for _i, _cadre in enumerate(["standing next to a black car in a dim underground car park, cold fluorescent light",
                             "standing at night under an orange street lamp beside a black car"]):
    GOFAST[f"K{_i + 1}"] = ([["kaki", 6]], 3, "1080p",
        f"@image_1 shows an olive green reversible zip vest with a cream collar. Waist-up portrait of {VISAGE}, "
        f"wearing exactly this vest over a cream sweater, {_cadre}. He looks into the lens, breathes, barely moves. "
        "50mm lens, eye level. " + REEL)

VOITURE = ("a black compact sport hatchback with wide flared arches, large black wheels, a roof spoiler and four "
           "oval exhaust tips, no badges or logos anywhere")
SON = " Native sound only: real engine and environment sounds, no music, no voices, no dialogue."
GOFAST["C1"] = ([], 5, "1080p",
    f"Night. Low static camera at the edge of an empty motorway lit by orange sodium lamps. {VOITURE} appears far away "
    "and blasts past the camera at very high speed, headlights flaring, a gust of wind shakes the camera, its red "
    "tail lights disappear into the dark. " + REEL + SON + " Deep five-cylinder engine roar growing, doppler pass-by, "
    "wind rush.", "native")
GOFAST["C2"] = ([], 5, "1080p",
    "Night in Amsterdam: narrow street along a canal, tall gabled brick canal houses, bicycles parked on the railing, "
    f"warm windows reflecting in the black water, light drizzle. {VOITURE} rolls slowly along the canal toward the "
    "camera with headlights on, then accelerates past it. Static camera at street level. " + REEL + SON +
    " Engine burble, tyres on wet cobblestones, distant city.", "native")

F, C = "boutique/videos/pub-kling/images-depart/visage.jpg", "boutique/videos/pub-kling/images-depart/voiture.jpg"
HOMME = ("@image_1 shows the man (keep exactly his face, hair and beard). @image_2 shows the olive green reversible "
         "zip vest with a cream collar he wears over a cream sweater, with olive trousers and white sneakers. ")
AUTO = "@image_3 shows the black hatchback (same car, no badges, no readable plate). "
GOFAST.update({
    "D1": ([F, ["kaki", 6], C], 5, "1080p", HOMME + AUTO +
           "Night, inside this car on the motorway: the man drives, both hands on the wheel, focused, jaw tight. "
           "Orange motorway lights sweep across his face rhythmically, the dashboard glows softly. He glances once "
           "at the rear-view mirror, then back at the road. Medium close-up from the passenger seat. " + REEL + SON +
           " Engine hum at high speed, wind noise, tyre roar.", "native"),
    "D2": ([F, ["kaki", 6], C], 5, "1080p", HOMME + AUTO +
           "Night, the car speeds on an empty motorway. Tracking shot from a car driving alongside, at window level: "
           "we see the man in profile through the open driver window, wind in the cabin, orange lights streaking "
           "over the black bodywork and his face. " + REEL + SON + " Loud engine, wind rush.", "native"),
    "D3": ([C], 5, "1080p", AUTO.replace("@image_3", "@image_1") +
           "Night, empty motorway lit by orange lamps. Low chase shot from behind: this car accelerates hard, "
           "overtakes a slow truck in the right lane, red tail lights and exhaust heat shimmer, the gap grows. "
           + REEL + SON + " Engine downshift and roar, truck passing, wind.", "native"),
    "D4": ([C], 5, "1080p", AUTO.replace("@image_3", "@image_1") +
           "Night, the car turns off the street and drives down the curved concrete ramp of an underground car "
           "park, headlights sweeping the walls, tyres squealing slightly on the painted floor, it rolls toward the "
           "camera and stops. Static camera at the bottom of the ramp. " + REEL + SON +
           " Engine echo in the concrete, tyre squeal, then idle.", "native"),
    "D5": ([F, ["kaki", 1], C], 5, "1080p",
           "@image_1 shows the man (keep exactly his face, hair and beard). @image_2 shows the exact outfit he wears: "
           "olive green reversible zip vest with cream collar, cream sweater, olive trousers, white sneakers. "
           + AUTO + "Underground car park at night, cold fluorescent light. The driver door opens, the man steps out "
           "wearing exactly this outfit, closes the door and walks calmly toward the back of the car, glancing "
           "around once. Full body, camera static at waist height. " + REEL + SON +
           " Door opening and slam echoing, footsteps on concrete, engine ticking as it cools.", "native"),
    "D6": ([F, ["kaki", 5], ["bordeaux", 5], ["noir", 5], ["marine", 5], C], 5, "1080p",
           "@image_1 shows the man. @image_2, @image_3, @image_4 and @image_5 show folded clothing sets: olive, "
           "burgundy, black and navy reversible zip vests with cream collars, cream sweaters and matching trousers. "
           "@image_6 shows the black hatchback. Underground car park at night. Over-the-shoulder shot behind the "
           "man: he lifts the tailgate of this car; the trunk light comes on and reveals the boot neatly packed with "
           "these exact folded clothing sets, olive, burgundy, black and navy, flat and crisp, stacked in tidy rows. "
           "Camera slowly pushes in past his shoulder onto the clothes. The clothes keep exactly their colours, cream "
           "collars and silver zips, folded flat like in a shop. No bags, no boxes, no packages. " + REEL + SON +
           " Tailgate latch click, hydraulic hiss, quiet echo.", "native"),
    "D7": ([F, ["bordeaux", 6]], 5, "1080p",
           "@image_1 shows the man, wearing an olive green vest with a cream collar over a cream sweater. @image_2 "
           "shows a burgundy reversible zip vest with a cream collar. Underground car park at night, standing at the "
           "open trunk lit from inside. He takes this exact burgundy vest from the trunk, holds it up in front of "
           "him with both hands to show it, then lowers it and looks straight into the camera with a slight "
           "confident half-smile. Medium shot, eye level. " + REEL + SON + " Fabric rustle, quiet car park echo.",
           "native"),
})

GOFAST.update({
    "D5b": ([F, ["kaki", 1], C], 5, "1080p",
            "@image_1 shows the man (keep exactly his face, hair and beard). @image_2 shows the exact outfit he wears: "
            "olive green reversible zip vest with cream collar, cream sweater, olive trousers, white sneakers. "
            "@image_3 shows the car: the same small black 5-door hot hatchback. Underground car park at night, cold "
            "fluorescent light. Camera placed behind the car, rear three-quarter view, the car is parked with its "
            "back to us: the driver door opens, the man steps out wearing exactly this outfit, shuts the door and "
            "walks calmly toward the camera along the side of the car to the tailgate. Full body. No logos or badges "
            "anywhere on the car, number plate blank. " + REEL + SON +
            " Door opening and slam echoing, footsteps on concrete, engine ticking as it cools.", "native"),
    "D6b": ([F, ["kaki", 5], ["bordeaux", 5], ["noir", 5], ["marine", 5], ["gris", 5], ["marron", 5]], 5, "1080p",
            "@image_1 shows the man. @image_2 to @image_7 show folded clothing sets: reversible zip vests with "
            "contrast collars, sweaters and matching trousers in olive, burgundy, black, navy, charcoal grey and "
            "brown. Underground car park at night. Over-the-shoulder shot behind the man standing at the back of a "
            "small black hatchback: the tailgate is already rising, the trunk light comes on, and the whole boot is "
            "completely full of these folded clothing sets, many of each colour, in neat flat piles side by side "
            "like a shop shelf, vests on top showing their collars and silver zips. The camera slowly pushes in past "
            "his shoulder onto the clothes and stops. The clothes keep exactly their colours and shapes. No bags, "
            "no boxes, no packages, no logos. " + REEL + SON + " Hydraulic tailgate hiss, quiet echo.", "native"),
})

# --- Go-fast v2 : vraie voiture (même modèle partout), conducteur énervé, rythme rapide
RS3 = ("a gloss black Audi RS3 Sportback, current generation, black wheels, red brake calipers, two large oval "
       "exhaust tips, dark tinted windows")
VITE = ("Fast, aggressive, high energy: strong camera shake, motion blur, speed light streaks. ")
COLERE = ("He is angry and intense: jaw clenched, frown, eyes locked on the road ahead the whole time, he never "
          "looks at the camera, never smiles. ")
GOFAST.update({
    "E0": ([], 5, "1080p",
           f"Night, empty motorway with orange lamps. Low tracking shot from a chase car right behind and slightly to "
           f"the side of {RS3}, flat out at very high speed, the exhausts crackle, lamps strobe over the glossy "
           "bodywork, the car pulls away. " + VITE + REEL + SON + " Five-cylinder engine screaming at high revs, "
           "exhaust crackle, wind rush.", "native"),
    "E3": ([F, ["kaki", 6]], 5, "1080p",
           "@image_1 shows the man (keep exactly his face, hair and beard). @image_2 shows the olive green reversible "
           "zip vest with a cream collar he wears over a cream sweater. Night, inside a sports car at very high speed "
           "on the motorway: he drives with both hands gripping the wheel. " + COLERE + "Orange lamps strobe fast "
           "across his face. Side profile close-up from the passenger seat, the camera shakes with the speed. "
           + VITE + REEL + SON + " Loud engine at high revs, wind, tyre roar.", "native"),
    "E4": ([F, ["kaki", 6]], 3, "1080p",
           "@image_1 shows the man. @image_2 shows the olive green vest with a cream collar he wears over a cream "
           "sweater. Night, inside a sports car: extreme close-up of his hand slamming the gear paddle and gripping "
           "the steering wheel, knuckles tight, cream sleeve and olive vest edge visible, then a fast tilt up to his "
           "eyes fixed on the road, furious. " + VITE + REEL + SON + " Gear shift bang, engine revs jump.", "native"),
})

R = "boutique/videos/pub-kling/images-depart/rs3.jpg"
AUDI = "@image_1 shows the car: " + RS3 + ". Keep exactly this car. "
GOFAST.update({
    "E1": ([R], 4, "1080p", AUDI + "Night, a long motorway tunnel lined with bright lamps: this car blasts through "
           "the tunnel toward and past the camera, the lamps strobe fast over the bodywork, headlights flare into "
           "the lens. Low camera at the side of the lane. " + VITE + REEL + SON +
           " Engine roar echoing in the tunnel, doppler pass-by, exhaust crackle.", "native"),
    "E2": ([R], 3, "1080p", AUDI + "Night, motorway at very high speed: extreme low close-up tracking the front "
           "wheel of this car, black wheel spinning, red brake caliper, asphalt and lane markings streaking past in "
           "a blur, orange lamp reflections sliding over the wheel arch. " + VITE + REEL + SON +
           " Tyre roar, engine at high revs, wind.", "native"),
    "E5": ([R], 3, "1080p", AUDI + "Night, aerial drone shot from high above, looking straight down, following "
           "this car racing along an empty curved motorway, it overtakes two slower cars, its headlights and red "
           "tail lights draw light trails. " + VITE.replace("strong camera shake, ", "") + REEL + SON +
           " Distant engine roar, wind.", "native"),
    "E6": ([R], 5, "1080p", AUDI + "Night, the car dives down the ramp into a concrete underground car park fast, "
           "brakes hard, the nose dips, tyres squeal, it swings into a parking bay and stops abruptly, headlights "
           "glaring. Static camera inside the car park. " + VITE.replace("strong camera shake, motion blur, ", "")
           + REEL + SON + " Engine echo in concrete, hard braking, tyre squeal, engine cut.", "native"),
})

GOFAST.update({
    "E7": ([F, ["kaki", 1], R], 5, "1080p",
           "@image_1 shows the man (keep exactly his face, hair and beard). @image_2 shows the exact outfit he wears: "
           "olive green reversible zip vest with cream collar, cream sweater, olive trousers, white sneakers. "
           "@image_3 shows the car: " + RS3 + ", keep exactly this car. Underground car park at night, cold "
           "fluorescent light. He pushes the driver door open hard, gets out fast, slams the door and strides to "
           "the back of the car with purpose, looking around once, serious and tense, he never looks at the camera, "
           "never smiles. Handheld camera following him, full body. " + REEL + SON +
           " Door slam echoing, quick footsteps on concrete, engine ticking.", "native"),
    "E7b": ([F, ["kaki", 6]], 3, "1080p",
            "@image_1 shows the man (keep exactly his face, hair and beard, same man). @image_2 shows the olive green "
            "reversible zip vest with a cream collar he wears over a cream sweater. Underground concrete car park at "
            "night, cold fluorescent light, a black sports hatchback parked. He kicks the driver door open, gets out "
            "fast, slams the door and strides past the camera. " + COLERE.replace("on the road ahead", "straight ahead")
            + "Handheld camera, medium shot. " + REEL + SON + " Door slam echoing, fast footsteps on concrete.",
            "native"),
    "E8": ([R, ["kaki", 5], ["bordeaux", 5], ["noir", 5], ["marine", 5], ["gris", 5]], 5, "1080p",
           "@image_1 shows the car: " + RS3 + ". @image_2 to @image_6 show folded clothing sets: reversible zip vests "
           "with contrast collars, sweaters and matching trousers in olive, burgundy, black, navy and charcoal grey. "
           "Underground car park at night. A man's arm in a cream sleeve yanks the tailgate of this exact car open, "
           "the boot light comes on: the whole boot is packed full with these folded clothing sets, many of each "
           "colour, in tight flat piles, vests on top showing their collars and silver zips. Fast push-in onto the "
           "clothes. The clothes keep exactly their colours and shapes. No bags, no boxes, no packages. "
           + REEL + SON + " Tailgate latch, hydraulic hiss, quiet echo.", "native"),
})

def b64_photo(couleur, n):
    im = Image.open(photo(couleur, n)).convert("RGB")
    im.thumbnail((1400, 2100), Image.LANCZOS)
    import io
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=92)
    return base64.b64encode(buf.getvalue()).decode()


def b64_fichier(chemin):
    im = Image.open(RACINE / chemin).convert("RGB")
    im.thumbnail((1400, 2100), Image.LANCZOS)
    import io
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=93)
    return base64.b64encode(buf.getvalue()).decode()


def b64(nom):
    return base64.b64encode((IMAGES / f"{nom}.jpg").read_bytes()).decode()


def requete(methode, chemin, corps=None):
    data = json.dumps(corps).encode() if corps is not None else None
    req = urllib.request.Request(API + chemin, data=data, method=methode,
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        return json.loads(e.read() or b"{}") | {"http": e.code}


def lire_suivi():
    return json.loads(SUIVI.read_text()) if SUIVI.exists() else {}


def lancer(noms):
    suivi = lire_suivi()
    for nom in noms:
        if nom in suivi:
            print(nom, "déjà envoyé :", suivi[nom]["id"])
            continue
        if nom in GOFAST:
            refs, duree, res, texte, *son = GOFAST[nom]
            contents = [{"type": "prompt", "text": texte}] + [
                {"type": "refer_image", "url": b64_fichier(r) if isinstance(r, str) else b64_photo(*r)} for r in refs]
            reglages = {"resolution": res, "duration": duree, "audio": son[0] if son else "off", "multi_shot": False,
                        "aspect_ratio": "9:16"}
            chemin = "/omni-video/kling-3.0-omni"
        elif nom in OMNI:
            r1, r2, duree, texte = OMNI[nom]
            contents = [{"type": "prompt", "text": texte},
                        {"type": "refer_image", "url": b64_photo(*r1)},
                        {"type": "refer_image", "url": b64_photo(*r2)}]
            reglages = {"resolution": "1080p", "duration": duree, "audio": "off", "multi_shot": False,
                        "aspect_ratio": "9:16"}
            chemin = "/omni-video/kling-3.0-omni"
        else:
            debut, fin, duree, texte = PLANS[nom]
            contents = [{"type": "prompt", "text": texte}, {"type": "first_frame", "url": b64(debut)}]
            if fin:
                contents.append({"type": "last_frame", "url": b64(fin)})
            reglages = {"resolution": "1080p", "duration": duree, "audio": "off", "multi_shot": False}
            chemin = "/image-to-video/kling-3.0"
        corps = {"contents": contents, "settings": reglages, "options": {"watermark_info": {"enabled": False}}}
        rep = requete("POST", chemin, corps)
        print(nom, json.dumps({k: v for k, v in rep.items() if k != "data"}), rep.get("data", {}).get("id"))
        if rep.get("code") == 0:
            suivi[nom] = {"id": rep["data"]["id"], "statut": "submitted", "duree": duree}
            SUIVI.write_text(json.dumps(suivi, indent=1, ensure_ascii=False))
        time.sleep(1.2)


def suivre():
    suivi = lire_suivi()
    CLIPS.mkdir(parents=True, exist_ok=True)
    for nom, t in suivi.items():
        if t["statut"] in ("succeeded", "failed") and (t["statut"] == "failed" or (CLIPS / f"{nom}.mp4").exists()):
            continue
        rep = requete("GET", f"/tasks?task_ids={t['id']}")
        time.sleep(1.1)
        d = (rep.get("data") or [{}])[0]
        t["statut"] = d.get("status", t["statut"])
        if t["statut"] == "succeeded":
            url = next(o["url"] for o in d.get("outputs", []) if o.get("type") == "video")
            urllib.request.urlretrieve(url, CLIPS / f"{nom}.mp4")
            t["cout"] = d.get("billing")
        elif t["statut"] == "failed":
            t["erreur"] = d.get("status_msg") or d.get("message") or str(d)[:300]
        print(nom, t["statut"], t.get("erreur", ""))
    SUIVI.write_text(json.dumps(suivi, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    cmd, args = sys.argv[1], sys.argv[2:]
    {"images": lambda: images(args or None), "lancer": lambda: lancer(args), "suivre": suivre}[cmd]()
