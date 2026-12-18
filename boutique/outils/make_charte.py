"""Logos de la charte Vander : mêmes lettres que le logo du site (Cormorant Garamond Medium,
fonction text_img de make_theme_images.py), en encre ou en crème, et une photo de profil
pour les réseaux (V crème sur vert Vander, lisible une fois rognée en rond)."""
import shutil
from PIL import Image, ImageDraw, ImageFont
FONT = '/tmp/claude-0/s/934577054897/scratchpad/fonts/CormorantGaramond.ttf'
IMG = '/home/user/E-commerce/boutique/theme-images'
OUT = '/home/user/E-commerce/boutique/charte'
VERT, CREME = (31, 51, 41), (245, 240, 230)

def text_img(txt, size, track, fill, weight=b'Medium'):
    font = ImageFont.truetype(FONT, size); font.set_variation_by_name(weight)
    ws = [font.getbbox(ch)[2] - font.getbbox(ch)[0] for ch in txt]
    W = int(sum(ws) + track*(len(txt)-1)) + 40; asc, desc = font.getmetrics(); H = asc + desc + 40
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = 20
    for ch, w in zip(txt, ws):
        d.text((x - font.getbbox(ch)[0], 20), ch, font=font, fill=fill + (255,)); x += w + track
    return im.crop(im.getbbox())

# 1. Logo du site (encre) et icône, copiés tels quels
shutil.copy(f'{IMG}/vander-logo.png', f'{OUT}/vander-logo.png')
shutil.copy(f'{IMG}/vander-favicon.png', f'{OUT}/vander-monogramme.png')
# 2. Logo crème pour les fonds vert Vander : même image, seule l'encre change
logo = Image.open(f'{IMG}/vander-logo.png').convert('RGBA')
creme = Image.new('RGBA', logo.size, CREME + (255,)); creme.putalpha(logo.split()[3])
creme.save(f'{OUT}/vander-logo-creme.png')
# 3. Photo de profil 1080 x 1080 : V crème sur vert, environ 45 % de la hauteur
pp = Image.new('RGB', (1080, 1080), VERT); v = text_img('V', 780, 0, CREME)
pp.paste(v, ((1080 - v.width)//2, (1080 - v.height)//2), v); pp.save(f'{OUT}/vander-photo-profil.png')
# 4. Bannière 1500 x 500 (Facebook, X) : logo crème sur vert
ban = Image.new('RGB', (1500, 500), VERT); l = text_img('VANDER', 150, 45, CREME)
ban.paste(l, ((1500 - l.width)//2, (500 - l.height)//2), l); ban.save(f'{OUT}/vander-banniere.png')
for f in ['vander-logo.png', 'vander-logo-creme.png', 'vander-monogramme.png', 'vander-photo-profil.png', 'vander-banniere.png']:
    print(f, Image.open(f'{OUT}/{f}').size)
