"""Ensembles 2 pièces (veste + pantalon) : photos portées envoyées par l'utilisateur le 15/12.

python3 photos_2pieces.py

Originaux dans photos/sources/ensemble-2-pieces-<couleur>-<vue>-original.jpg
(864 x 1152 en 3:4, ou 832 x 1248 en 2:3). Chaque photo est :
- recadrée en 2:3 autour du mannequin (les 3:4 perdent seulement du fond sur les côtés) ;
- agrandie x4 avec le réseau de super-résolution EDSR (OpenCV dnn_superres, modèle EDSR_x4.pb
  dans VANDER_SR_MODELE, voir photos_gris.py) ;
- fond ramené au même gris clair que les autres photos (≈ 240), sans teinte ;
- mise en 2048 x 3072 comme toutes les photos produit.
Résultat dans photos/ensemble-2-pieces/ensemble-2-pieces-<couleur>-<vue>.jpg
"""
import glob, os
import numpy as np
from PIL import Image, ImageFilter

P = '/home/user/E-commerce/photos'
MODELE = os.environ.get('VANDER_SR_MODELE', 'EDSR_x4.pb')
FOND = 240.0


def agrandit(a):
    """x4 par bandes (mémoire raisonnable), avec recouvrement."""
    import cv2
    cv2.setNumThreads(os.cpu_count() or 4)
    sr = cv2.dnn_superres.DnnSuperResImpl_create()
    sr.readModel(MODELE)
    sr.setModel('edsr', 4)
    bgr = np.ascontiguousarray(a[..., ::-1].astype(np.uint8))
    H, W = bgr.shape[:2]
    out = np.zeros((H * 4, W * 4, 3), np.uint8)
    bande, rec = 300, 16
    for y in range(0, H, bande):
        y0, y1 = max(0, y - rec), min(H, y + bande + rec)
        r = sr.upsample(bgr[y0:y1])
        h = (min(H, y + bande) - y) * 4
        out[y * 4:y * 4 + h] = r[(y - y0) * 4:(y - y0) * 4 + h]
    return out[..., ::-1]


def traite(src):
    nom = os.path.basename(src).replace('-original.jpg', '')
    a = np.asarray(Image.open(src).convert('RGB')).astype(float)
    H, W = a.shape[:2]
    bords = np.concatenate([a[:10].reshape(-1, 3), a[:, :10].reshape(-1, 3), a[:, -10:].reshape(-1, 3)])
    uni = np.median(bords, 0)
    # cadre 2:3 centré sur le mannequin
    cw = int(round(H * 2 / 3))
    if cw < W:
        m = np.abs(a - uni).sum(2) > 40
        xs = np.where(m.sum(0) > 3)[0]
        cx = (xs.min() + xs.max()) / 2
        x0 = int(round(min(max(cx - cw / 2, 0), W - cw)))
        a = a[:, x0:x0 + cw]
    # fond au gris des autres photos, sans teinte (gain par canal, plafonné)
    a = np.clip(a * (FOND / uni), 0, 255)
    X = agrandit(a.round().astype(np.uint8))
    im = Image.fromarray(X).resize((2048, 3072), Image.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(radius=1.2, percent=30, threshold=2))
    os.makedirs(f'{P}/ensemble-2-pieces', exist_ok=True)
    out = f'{P}/ensemble-2-pieces/{nom}.jpg'
    im.save(out, quality=92, optimize=True, progressive=True)
    print(out, im.size)


if __name__ == '__main__':
    for src in sorted(glob.glob(f'{P}/sources/ensemble-2-pieces-*-original.jpg')):
        traite(src)
