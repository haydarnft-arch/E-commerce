"""Ensemble gilet gris : photos cohérentes avec le produit (intérieur crème).

python3 photos_gris.py            les 3 photos portées + la photo à plat
python3 photos_gris.py plat       seulement la photo à plat

Photos portées : les originaux envoyés par l'utilisateur (photos/sources/, 672 x 1454,
basse qualité) sont agrandis x4 avec un réseau de super-résolution (EDSR, OpenCV
dnn_superres : pip install "opencv-contrib-python-headless<5", modèle EDSR_x4.pb du dépôt
Saafke/EDSR_Tensorflow dans VANDER_SR_MODELE), le fond du studio est aplani (le raccord de
fond de la photo ouverte disparaît), puis cadré en 2048 x 3072 comme les autres photos.

Photo à plat : l'ancienne version (photos/anciens/) avait un t-shirt et une doublure gris
clair. Ils sont repassés en crème (couleur de la face claire du gilet gris), ombres et
fond intacts.
"""
import os, sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

P = '/home/user/E-commerce/photos'
G = f'{P}/ensemble-gilet-reversible/ensemble-gilet-reversible-gris-'
SRC = f'{P}/sources/ensemble-gilet-reversible-gris-'
MODELE = os.environ.get('VANDER_SR_MODELE', 'EDSR_x4.pb')
CREME = np.array([214., 208., 194.])   # face claire du gilet gris (photo 3-cote-clair)

# fenêtre 733 x 1100 en pixels source (2:3) : le mannequin occupe ~88 % de la hauteur
CW, CH = 733, 1100
PORTEES = {  # nom: (x0, y0) du cadre dans l'original
    '1-face': (-61, 276),    # cadré à droite : le cube blanc reste coupé par le bord
    '2-ouvert': (-79, 275),
    '4-dos': (-58, 276),
}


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
    bande, rec = 380, 16
    for y in range(0, H, bande):
        y0, y1 = max(0, y - rec), min(H, y + bande + rec)
        r = sr.upsample(bgr[y0:y1])
        h = (min(H, y + bande) - y) * 4
        out[y * 4:y * 4 + h] = r[(y - y0) * 4:(y - y0) * 4 + h]
    return out[..., ::-1].astype(float)


def rangs(m):
    """Sur chaque ligne, tout ce qui est entre le premier et le dernier pixel du sujet :
    le pull crème, presque aussi clair que le fond, n'est jamais pris pour du fond."""
    out = np.zeros_like(m)
    for y in np.where(m.any(1))[0]:
        xs = np.where(m[y])[0]
        out[y, xs[0]:xs[-1] + 1] = True
    # trous de quelques lignes (manche crème sans rien de foncé à côté) : bouchés à la verticale
    return ndimage.binary_closing(out, structure=np.ones((41, 1), bool)) | out


def remplissage(v, w, sy, sx):
    num = ndimage.gaussian_filter(v * w, (sy, sx))
    den = ndimage.gaussian_filter(w, (sy, sx))
    return num / np.maximum(den, 1e-4), den


def portee(nom):
    import cv2
    x0, y0 = PORTEES[nom]
    a = np.asarray(Image.open(f'{SRC}{nom}-original.jpg').convert('RGB')).astype(float)
    H, W = a.shape[:2]
    bords = np.concatenate([a[:15].reshape(-1, 3), a[-15:].reshape(-1, 3), a[:, :10].reshape(-1, 3)])
    uni = np.median(bords, 0)
    # fond estimé autour du mannequin (flou étiré à l'horizontale : garde le raccord net)
    sujet = np.abs(a - uni).sum(2) > 24
    if nom == '1-face':
        sujet[630:, 335:] = True                     # cube blanc et son ombre : intouchés
    sujet = ndimage.binary_dilation(rangs(ndimage.binary_opening(sujet, iterations=2)), iterations=8)
    libre = (~sujet).astype(float)
    B = np.stack([remplissage(a[..., c], libre, 2.5, 40)[0] for c in range(3)], -1)
    den = np.clip(remplissage(a[..., 0], libre, 2.5, 40)[1] * 4, 0, 1)[..., None]
    gain = np.clip(uni / np.maximum(B, 1), 0.94, 1.06) * den + (1 - den)
    c = a * gain
    # ce qui reste différent du fond (mannequin, ombres au sol) est gardé, le reste est uni
    garde = np.abs(ndimage.gaussian_filter(c, (1.5, 1.5, 0)) - uni).sum(2) > 9
    if nom == '1-face':
        garde[630:, 335:] = True
    garde = ndimage.binary_dilation(rangs(ndimage.binary_opening(garde, iterations=2)), iterations=6)
    K = ndimage.gaussian_filter(garde.astype(float), 3)
    xx = np.arange(W)[None, :]                       # fondu là où la toile prolonge l'original
    if x0 < 0:
        K = K * np.clip(xx / 24, 0, 1)
    if x0 + CW > W:
        K = K * np.clip((W - 1 - xx) / 24, 0, 1)
    # x4, puis même correction en grand
    X = agrandit(a)
    up = lambda f: cv2.resize(f.astype(np.float32), (W * 4, H * 4), interpolation=cv2.INTER_LINEAR)
    Kx = up(K)[..., None]
    res = Kx * np.clip(X * up(gain), 0, 255) + (1 - Kx) * uni
    toile = np.empty((CH * 4, CW * 4, 3))
    toile[:] = uni
    sx0, sy0, sx1, sy1 = max(0, x0), max(0, y0), min(W, x0 + CW), min(H, y0 + CH)
    toile[(sy0 - y0) * 4:(sy1 - y0) * 4, (sx0 - x0) * 4:(sx1 - x0) * 4] = res[sy0 * 4:sy1 * 4, sx0 * 4:sx1 * 4]
    im = Image.fromarray(np.clip(toile, 0, 255).round().astype(np.uint8)).resize((2048, 3072), Image.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(radius=1.2, percent=35, threshold=2))
    im.save(f'{G}{nom}.jpg', quality=92, optimize=True, progressive=True)
    print(nom, im.size)


def plat():
    from skimage.morphology import convex_hull_image
    a = np.asarray(Image.open(f'{P}/anciens/ensemble-gilet-reversible-gris-5-a-plat.jpg').convert('RGB')).astype(float)
    H, W = a.shape[:2]
    Y = a @ [0.299, 0.587, 0.114]
    sat = a.max(2) - a.min(2)
    # le tissu a du grain, l'ombre portée est lisse : c'est ce qui les sépare
    mu = ndimage.uniform_filter(Y, 7)
    grain = ndimage.gaussian_filter(np.sqrt(np.maximum(ndimage.uniform_filter(Y * Y, 7) - mu * mu, 0)), 3)
    clair = (Y >= 140) & (Y <= 236) & (sat < 16)
    lab, _ = ndimage.label(ndimage.binary_opening(clair & (grain > 2.3), iterations=2))
    xx = np.arange(W)[None, :].repeat(H, 0)
    # t-shirt (à droite de la veste)
    tee = ndimage.binary_opening((lab == lab[1150, 1640]) & (xx >= 1105), iterations=6)
    tee = ndimage.binary_fill_holes(convex_hull_image(tee) & (clair | (Y < 140)))
    # doublure du col
    ids = {lab[y, x] for y, x in [(1150, 560), (1050, 330), (1050, 870), (1000, 600)]} - {0}
    dbl = ndimage.binary_fill_holes(ndimage.binary_closing(np.isin(lab, list(ids)), iterations=4))
    dbl = ndimage.binary_dilation(dbl, iterations=14, mask=clair)
    m = tee | dbl
    Ys = ndimage.uniform_filter(Y, 3)
    for x in range(1105, 2000):                      # rien sous le pli du bas du t-shirt
        idx = np.where(Ys[1470:1585, x] < 140)[0]
        if len(idx):
            m[1470 + idx[-1] + 1:1600, x] = False
    pts = []                                         # bord gauche du t-shirt : droite ajustée
    for y in range(950, 1560):
        row = Ys[y, 1095:1165]
        i = int(np.argmin(row))
        if row[i] < 160:
            pts.append((y, 1095 + i))
    k, b = np.polyfit(*np.array(pts).T, 1)
    for y in range(650, 1600):
        m[y, 1000:int(round(k * y + b)) - 1] = False
    w = ndimage.gaussian_filter(m.astype(float), 1.5) * np.clip((Y - 90) / 40, 0, 1)
    rec = np.clip(CREME * (Y / 192.0)[..., None], 0, 255)   # garde les plis et l'ombrage
    out = a * (1 - w[..., None]) + rec * w[..., None]
    Image.fromarray(out.round().astype(np.uint8)).save(f'{G}5-a-plat.jpg', quality=92, optimize=True, progressive=True)
    print('5-a-plat')


if __name__ == '__main__':
    plat()
    if len(sys.argv) < 2 or sys.argv[1] != 'plat':
        for nom in PORTEES:
            portee(nom)
