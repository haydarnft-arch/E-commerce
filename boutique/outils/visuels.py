"""Visuels Vander : pièces détourées sur les couleurs de la marque, et le mannequin kaki.

python3 visuels.py <dossier_sortie>            tous les visuels
python3 visuels.py <dossier_sortie> mannequin  seulement le mannequin kaki
"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy import ndimage

P = '/home/user/E-commerce/photos'
OUT = sys.argv[1] if len(sys.argv) > 1 else '/home/user/E-commerce/boutique/theme-images'
FONT = os.environ.get('VANDER_FONT', '/tmp/claude-0/s/934577054897/scratchpad/fonts/CormorantGaramond.ttf')
G = 'ensemble-gilet-reversible/ensemble-gilet-reversible-'
V = 'ensemble-veste-reversible/ensemble-veste-reversible-'

# Charte Vander
SABLE = (226, 216, 198)      # fond des pages
CREME = (245, 240, 230)      # surfaces claires
VERT = (31, 51, 41)          # vert anglais
ENCRE = (27, 31, 27)
LAITON = (168, 132, 75)


def detoure(rel):
    """Renvoie (RGB float, alpha float 0-1) recadrés sur la pièce. Fond studio #F0F0F0."""
    a = np.asarray(Image.open(f'{P}/{rel}').convert('RGB')).astype(np.float32)
    border = np.concatenate([a[:20].reshape(-1, 3), a[-20:].reshape(-1, 3),
                             a[:, :20].reshape(-1, 3), a[:, -20:].reshape(-1, 3)])
    bg = np.median(border, axis=0)
    d = np.abs(a - bg).max(axis=2)
    # ombre du studio sous la pièce : gris neutre clair, à ne pas garder
    neutre = (a.max(axis=2) - a.min(axis=2)) < 9
    ombre = neutre & (a.mean(axis=2) > 200)
    dur = (d > 14) & ~ombre
    dur = ndimage.binary_opening(dur, iterations=2)
    lab, n = ndimage.label(dur)
    if n:
        tailles = ndimage.sum(dur, lab, range(1, n + 1))
        garde = [i + 1 for i, t in enumerate(tailles) if t > tailles.max() * 0.02]
        dur = np.isin(lab, garde)
    plein = ndimage.binary_fill_holes(dur)
    # bord doux : alpha = distance à la couleur du fond, seulement au contour
    bord = plein & ~ndimage.binary_erosion(plein, iterations=3)
    alpha = plein.astype(np.float32)
    alpha[bord] = np.clip((d[bord] - 4) / 22, 0, 1)
    alpha = np.asarray(Image.fromarray((alpha * 255).astype(np.uint8)).filter(
        ImageFilter.GaussianBlur(0.8))).astype(np.float32) / 255
    alpha[ndimage.binary_erosion(plein, iterations=4)] = 1
    # retire le halo clair du fond dans les pixels du bord
    a_ = np.maximum(alpha, 0.05)[..., None]
    rgb = np.clip((a - (1 - a_) * bg) / a_, 0, 255)
    ys, xs = np.where(alpha > 0.02)
    t, b, l, r = ys.min(), ys.max(), xs.min(), xs.max()
    return rgb[t:b + 1, l:r + 1], alpha[t:b + 1, l:r + 1]


def taille(piece, h):
    rgb, al = piece
    w = round(rgb.shape[1] * h / rgb.shape[0])
    im = Image.fromarray(rgb.astype(np.uint8)).resize((w, h), Image.LANCZOS)
    m = Image.fromarray((al * 255).astype(np.uint8)).resize((w, h), Image.LANCZOS)
    return np.asarray(im).astype(np.float32), np.asarray(m).astype(np.float32) / 255


def fond(W, H, c1, c2=None, lumiere=(0.62, 0.42), force=0.10):
    """Fond uni avec une lumière douce (dégradé radial), comme un studio."""
    c1 = np.array(c1, np.float32)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    dx = (xx / W - lumiere[0]) * (W / H)
    dy = yy / H - lumiere[1]
    r = np.sqrt(dx * dx + dy * dy)
    k = np.clip(1 - r / 1.1, 0, 1)[..., None]
    c = c1 * (1 - force) + c1 * force * 2 * k  # plus clair au centre de la lumière
    if c2 is not None:
        c2 = np.array(c2, np.float32)
        c = c * k + c2 * (1 - k) * 0 + c * (1 - k)
    return np.clip(c, 0, 255)


def colle(canvas, piece, x, y, ombre=True, ombre_force=0.35):
    rgb, al = piece
    h, w = al.shape
    H, W, _ = canvas.shape
    if ombre:
        # ombre portée douce, décalée vers le bas à droite
        m = Image.fromarray((al * 255).astype(np.uint8))
        pad = 120
        big = Image.new('L', (w + 2 * pad, h + 2 * pad), 0)
        big.paste(m, (pad, pad))
        big = big.filter(ImageFilter.GaussianBlur(38))
        sh = np.asarray(big).astype(np.float32) / 255 * ombre_force
        ox, oy = x - pad + 26, y - pad + 34
        x0, y0, x1, y1 = max(0, ox), max(0, oy), min(W, ox + w + 2 * pad), min(H, oy + h + 2 * pad)
        s = sh[y0 - oy:y1 - oy, x0 - ox:x1 - ox][..., None]
        canvas[y0:y1, x0:x1] *= (1 - s * 0.55)
    x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    a = al[y0 - y:y1 - y, x0 - x:x1 - x][..., None]
    canvas[y0:y1, x0:x1] = rgb[y0 - y:y1 - y, x0 - x:x1 - x] * a + canvas[y0:y1, x0:x1] * (1 - a)


def enregistre(a, nom, q=88):
    Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(
        f'{OUT}/{nom}', quality=q, optimize=True, progressive=True)
    print(nom, Image.open(f'{OUT}/{nom}').size)


def mannequin(source, nom):
    """Un mannequin entier, sur un carré au fond du studio.

    Carré 3000 x 3000 : la section de l'accueil recadre selon l'écran (ordinateur ou
    téléphone) sans jamais couper la tête ni les pieds. Le léger vignettage du studio est
    aplani, puis le fond est prolongé en couleur unie : aucun raccord visible.
    """
    photo = Image.open(f'{P}/{source}').convert('RGB')
    C, h, haut = 3000, 2400, 300
    w = round(photo.width * h / photo.height)
    a = np.asarray(photo.resize((w, h), Image.LANCZOS)).astype(float)
    bords = np.concatenate([a[:30].reshape(-1, 3), a[-30:].reshape(-1, 3),
                            a[:, :30].reshape(-1, 3), a[:, -30:].reshape(-1, 3)])
    uni = np.median(bords, 0)
    # tout ce qui n'est pas le fond (mannequin, ombre au sol), avec une marge
    sujet = np.abs(a - uni).sum(2) > 24
    sujet = ndimage.binary_dilation(sujet, iterations=30)
    libre = (~sujet).astype(float)
    # fond du studio estimé sous le mannequin, puis aplani à la couleur unie
    poids = ndimage.gaussian_filter(libre, 250)
    fond_photo = np.stack([ndimage.gaussian_filter(a[..., c] * libre, 250) for c in range(3)], -1)
    fond_photo = fond_photo / np.maximum(poids, 1e-3)[..., None]
    gain = np.clip(uni / np.maximum(fond_photo, 1), 0.95, 1.05)
    a = np.clip(a * gain, 0, 255)
    toile = Image.new('RGB', (C, C), tuple(int(round(x)) for x in uni))
    masque = Image.new('L', (w, h), 0)
    ImageDraw.Draw(masque).rectangle((80, 80, w - 80, h - 80), fill=255)
    masque = masque.filter(ImageFilter.GaussianBlur(50))
    toile.paste(Image.fromarray(a.astype(np.uint8)), ((C - w) // 2, haut), masque)
    toile.save(f'{OUT}/{nom}', quality=88, optimize=True, progressive=True)
    print(nom, toile.size)


def mannequins():
    """Les deux visuels portés de l'accueil, de couleurs différentes (le kaki est déjà
    dans la grande photo du haut) : le gilet marine porté de face et l'ensemble 3 pièces
    kaki de face. L'ancien gilet kaki porté est rangé dans theme-images/anciens/."""
    mannequin(G + 'marine-1-face.jpg', 'vander-gilet-marine-porte.jpg')
    mannequin(G + 'kaki-1-face.jpg', 'vander-ensemble-kaki-porte.jpg')


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    if len(sys.argv) > 2 and sys.argv[2] == 'mannequin':
        mannequins()
        sys.exit()
    kaki = detoure(G + 'kaki-6-gilet-seul.jpg')
    kaki_clair = detoure(G + 'kaki-3-cote-clair.jpg')

    # 1. Accueil ordinateur (3840 × 2160) : le gilet kaki en grand à droite, son côté clair derrière.
    #    Texte à gauche (posé par le thème).
    c = fond(3840, 2160, SABLE, lumiere=(0.68, 0.45), force=0.12)
    # pièces entre 20 % et 80 % de la hauteur : rien n'est coupé, quel que soit l'écran
    arriere = taille(kaki_clair, 1120)
    avant = taille(kaki, 1300)
    colle(c, arriere, 2020, 470, ombre_force=0.30)
    colle(c, avant, 2390, 430, ombre_force=0.42)
    enregistre(c, 'vander-hero-gilet-kaki.jpg')

    # 2. Accueil téléphone (1440 × 2560) : texte en haut, gilet en bas.
    m = fond(1440, 2560, SABLE, lumiere=(0.55, 0.70), force=0.12)
    # pièces entre 53 % et 94 % de la hauteur : le texte tient au-dessus
    arriere = taille(kaki_clair, 880)
    avant = taille(kaki, 1040)
    colle(m, arriere, 200, 1400, ombre_force=0.30)
    colle(m, avant, 1440 - avant[0].shape[1] - 180, 1360, ombre_force=0.42)
    enregistre(m, 'vander-hero-gilet-kaki-telephone.jpg')

    # 3. La gamme : les six gilets côte à côte (sans mannequin), sur le vert de la marque.
    couleurs = ['marine', 'noir', 'kaki', 'gris', 'marron', 'bordeaux']
    W, H = 3840, 1700
    g = fond(W, H, CREME, force=0)  # uni : se fond dans la section crème du thème
    pieces = [taille(detoure(G + f'{col}-6-gilet-seul.jpg'), 900) for col in couleurs]
    larg = sum(p[0].shape[1] for p in pieces)
    gap = (W - 2 * 230 - larg) / (len(pieces) - 1)
    x = 230
    for p in pieces:
        colle(g, p, int(x), H - 900 - 330, ombre_force=0.38)
        x += p[0].shape[1] + gap
    enregistre(g, 'vander-gilets-6-couleurs.jpg')

    # 4. Réversible : le gilet kaki ouvert (deux faces visibles), sur crème.
    r = fond(2800, 2100, CREME, lumiere=(0.5, 0.45), force=0.06)
    a = taille(detoure(G + 'kaki-6-gilet-seul.jpg'), 1640)
    b = taille(detoure(G + 'kaki-3-cote-clair.jpg'), 1640)
    gap = 120
    x = (2800 - a[0].shape[1] - b[0].shape[1] - gap) // 2
    colle(r, a, x, 230, ombre_force=0.4)
    colle(r, b, x + a[0].shape[1] + gap, 230, ombre_force=0.4)
    enregistre(r, 'vander-reversible-kaki.jpg')

    # 5. Les mannequins de l'accueil : gilet marine porté, ensemble kaki.
    mannequins()
