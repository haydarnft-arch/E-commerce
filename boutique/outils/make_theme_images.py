import numpy as np, os
from PIL import Image, ImageDraw, ImageFont
P = '/home/user/E-commerce/photos'; OUT = '/home/user/E-commerce/boutique/theme-images'
BG = np.array([240,240,240], np.float32); INK = (28,26,23)
FONT = '/tmp/claude-0/s/934577054897/scratchpad/fonts/CormorantGaramond.ttf'

def load(rel): return np.asarray(Image.open(f'{P}/{rel}').convert('RGB')).astype(np.float32)
def bbox(a, thr=28):
    m = np.abs(a - BG).max(axis=2) > thr
    r = np.where(m.any(1))[0]; c = np.where(m.any(0))[0]
    return r[0], r[-1], c[0], c[-1]
def cut(rel, mx=0.08):
    """Recadre le mannequin avec une marge, renvoie l'image."""
    a = load(rel)
    a = np.pad(a, ((200,200),(200,200),(0,0)), mode='edge')
    t, b, l, r = bbox(a); h, w, _ = a.shape
    pad = int((r - l) * mx) + 120
    c = a[max(0,t-120):min(h,b+130), max(0,l-pad):min(w,r+pad)]
    border = np.concatenate([c[:40].reshape(-1,3), c[:, :40].reshape(-1,3), c[:, -40:].reshape(-1,3)])
    return np.clip(c * (BG / np.median(border, axis=0)), 0, 255)
def paste(canvas, img, x, y, feather=100):
    """Colle seulement la silhouette (masque doux) : aucune couture entre mannequins."""
    from PIL import ImageFilter
    h, w, _ = img.shape
    d = np.abs(img - BG).max(axis=2)
    m = Image.fromarray((np.clip((d - 5) / 15, 0, 1) * 255).astype(np.uint8))
    m = m.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(6))
    al = np.asarray(m).astype(np.float32) / 255
    ay = np.ones(h, np.float32); ax = np.ones(w, np.float32); f = min(feather, h//4, w//4)
    ay[:f] = np.linspace(0,1,f); ay[-f:] = np.linspace(1,0,f); ax[:f] = np.linspace(0,1,f); ax[-f:] = np.linspace(1,0,f)
    al = (al * ay[:,None] * ax[None,:])[..., None]
    H, W, _ = canvas.shape
    x0, y0 = max(0,x), max(0,y); x1, y1 = min(W,x+w), min(H,y+h)
    sub = img[y0-y:y1-y, x0-x:x1-x]; a = al[y0-y:y1-y, x0-x:x1-x]
    canvas[y0:y1, x0:x1] = sub*a + canvas[y0:y1, x0:x1]*(1-a)
def resize_h(a, H):
    im = Image.fromarray(a.astype(np.uint8)); w = round(im.width * H / im.height)
    return np.asarray(im.resize((w, H), Image.LANCZOS)).astype(np.float32)
def lineup(rels, W, H, model_h, right_start, gap=-40, bottom=None, right_end=None):
    c = np.empty((H, W, 3), np.float32); c[:] = BG
    imgs = [resize_h(cut(r), model_h) for r in rels]
    total = sum(i.shape[1] for i in imgs) + gap*(len(imgs)-1)
    x = right_start if right_start is not None else (W - total)//2
    if right_end is not None: x = right_end - total
    y = (H - model_h) if bottom is None else bottom - model_h
    for im in imgs:
        paste(c, im, x, y); x += im.shape[1] + gap
    return c
def save(a, name, q=88):
    Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(f'{OUT}/{name}', quality=q, optimize=True, progressive=True)
    print(name, Image.open(f'{OUT}/{name}').size)

G = 'ensemble-gilet-reversible/ensemble-gilet-reversible-'; V = 'ensemble-veste-reversible/ensemble-veste-reversible-'
# 1. Accueil ordinateur : 3 mannequins à droite, place pour le texte à gauche
# décale vers la droite : on recompose avec un départ fixe
# mannequins dans la bande 19 %–84 % de la hauteur : têtes et pieds restent visibles même si l'écran rogne l'image
c = lineup([G+'kaki-1-face.jpg', V+'marine-1-face.jpg', G+'bordeaux-1-face.jpg'], 3840, 2160, 1400, None, gap=-243, bottom=1815, right_end=3330)
save(c, 'vander-accueil.jpg')
# 2. Accueil mobile : un mannequin en bas, place pour le texte en haut
m = np.empty((2560, 1440, 3), np.float32); m[:] = BG
# mannequin dans la moitié basse (45 %–92 %) : le titre tient au-dessus de la tête
im = resize_h(cut(V+'marine-1-face.jpg'), 1200); paste(m, im, (1440-im.shape[1])//2, 2355-1200)
save(m, 'vander-accueil-mobile.jpg')
# 3. Réversible : veste seule + côté clair, côte à côte
r = np.empty((2100, 2800, 3), np.float32); r[:] = BG
a = cut(V+'marine-6-veste-seule.jpg', 0.0); b = cut(V+'marine-3-cote-clair.jpg', 0.0)
H = 1700
while True:
    A, B = resize_h(a, H), resize_h(b, H)
    if A.shape[1] + B.shape[1] - 2*int(120*H/a.shape[0]) + 80 <= 2700: break
    H -= 50
pa, pb = int(120*H/a.shape[0]), int(120*H/b.shape[0])
used = A.shape[1] - 2*pa + B.shape[1] - 2*pb + 80
x = (2800 - used)//2 - pa; y = (2100 - H)//2 + 40
paste(r, A, x, y); paste(r, B, x + A.shape[1] - pa + 80 - pb, y)
save(r, 'vander-reversible.jpg')
# 4. Bas de page : 5 ensembles alignés, place pour le texte en haut
f = lineup([V+'gris-1-face.jpg', G+'marron-1-face.jpg', V+'noir-1-face.jpg', G+'marine-1-face.jpg', V+'marine-1-face.jpg'], 3840, 2000, 1500, None, gap=-260, bottom=1980)
save(f, 'vander-collection.jpg')
# 5. Logo et favicon
def text_img(txt, size, track, weight=b'Medium'):
    font = ImageFont.truetype(FONT, size); font.set_variation_by_name(weight)
    ws = [font.getbbox(ch)[2] - font.getbbox(ch)[0] for ch in txt]
    W = int(sum(ws) + track*(len(txt)-1)) + 40; asc, desc = font.getmetrics(); H = asc + desc + 40
    im = Image.new('RGBA', (W, H), (0,0,0,0)); d = ImageDraw.Draw(im); x = 20
    for ch, w in zip(txt, ws):
        d.text((x - font.getbbox(ch)[0], 20), ch, font=font, fill=INK+(255,)); x += w + track
    return im.crop(im.getbbox())
logo = text_img('VANDER', 300, 90); logo.save(f'{OUT}/vander-logo.png'); print('vander-logo.png', logo.size)
fav = Image.new('RGBA', (512,512), (240,240,240,255)); v = text_img('V', 420, 0)
fav.paste(v, ((512-v.width)//2, (512-v.height)//2), v); fav.save(f'{OUT}/vander-favicon.png'); print('vander-favicon.png')
