"""Veste grise : intérieur ramené à sa vraie couleur, le gris clair chaud du fournisseur
(« Grey / Lt Grey »), mesuré sur la photo de la veste retournée côté clair :
RGB (205, 201, 192), soit en Lab a* ≈ 0, b* ≈ 5.

- Photos mannequin des ensembles 2 pièces gris (face, ouvert) : l'intérieur et le pull étaient
  crème (b* ≈ 11). Le jaune est ramené à b* ≈ 5 ; la clarté (plis, ombres) ne bouge pas. Le pull
  prend la même teinte, celle du haut gris clair du fournisseur. La peau (bien plus rouge par
  rapport à son jaune) n'est pas touchée.
- Photo à plat de l'ensemble veste gris : col gris froid (b* ≈ -2) ramené à la même teinte.

Les versions d'avant sont rangées dans photos/anciens/.
Usage : python3 doublure_grise.py <dossier photos>
"""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage
from skimage.color import rgb2lab, lab2rgb

A_CIBLE, B_CIBLE = 0.0, 5.5


def charge(f):
    return np.asarray(Image.open(f).convert('RGB')).astype(float) / 255.0


def enregistre(lab, f):
    rgb = np.clip(lab2rgb(lab) * 255.0, 0, 255).round().astype(np.uint8)
    Image.fromarray(rgb).save(f, quality=92, optimize=True, progressive=True)


def mannequin(f):
    lab = rgb2lab(charge(f))
    L, a, b = lab[..., 0], lab[..., 1], lab[..., 2]
    # tissu crème : jaune net, peu de rouge par rapport au jaune (a*/b* ≈ 0,4 ; la peau est
    # à 0,8-1,2), assez clair
    rapport = a / np.maximum(b, 1e-3)
    w = (np.clip((b - B_CIBLE) / 2.0, 0, 1) * np.clip((0.6 - rapport) / 0.15, 0, 1)
         * np.clip((12.0 - a) / 3.0, 0, 1) * np.clip((L - 35.0) / 10.0, 0, 1))
    w = ndimage.gaussian_filter(w, 1.0)
    lab[..., 2] = b - w * (b - B_CIBLE)
    lab[..., 1] = a - w * np.clip(a - A_CIBLE, 0, None)
    enregistre(lab, f)
    return float(np.median(b[w > 0.9])), int((w > 0.5).sum())


def plat(f):
    lab = rgb2lab(charge(f))
    L, a, b = lab[..., 0], lab[..., 1], lab[..., 2]
    H, W = L.shape
    # col : gris clair froid, entouré par la veste foncée, en haut de la veste pliée
    gris = (L > 50) & (L < 92) & (np.abs(a) < 4) & (b < 3.5)
    zone = np.zeros_like(gris)
    zone[int(H * 0.12):int(H * 0.34), int(W * 0.18):int(W * 0.58)] = True
    lbl, _ = ndimage.label(ndimage.binary_opening(gris & zone, iterations=2))
    tailles = ndimage.sum(np.ones_like(L), lbl, range(1, lbl.max() + 1))
    col = np.isin(lbl, 1 + np.flatnonzero(tailles > 3000))
    col = ndimage.binary_fill_holes(ndimage.binary_closing(col, iterations=3))
    col = ndimage.binary_dilation(col, iterations=4, mask=gris)
    w = ndimage.gaussian_filter(col.astype(float), 1.5)
    lab[..., 2] = b + w * (B_CIBLE - b)
    lab[..., 1] = a * (1 - w)
    enregistre(lab, f)
    return float(np.median(b[col])), int(col.sum())


if __name__ == '__main__':
    P = sys.argv[1].rstrip('/')
    for nom in ('1-face', '2-ouvert'):
        f = f'{P}/ensemble-2-pieces/ensemble-2-pieces-gris-{nom}.jpg'
        print(f, mannequin(f))
    f = f'{P}/ensemble-veste-reversible/ensemble-veste-reversible-gris-5-a-plat.jpg'
    print(f, plat(f))
