"""Le recueil offert avec le duo : 7 nouvelles libres de droits, mises en page pour téléphone.
Textes : Project Gutenberg n° 11770 (Daudet), 14790 et 11714 (Maupassant), copies GITenberg sur GitHub.
Usage : python3 faire.py DOSSIER_GITENBERG DOSSIER_NODE_MODULES SORTIE.html"""
import html, re, sys
G, N, S = sys.argv[1:4]
L, C, B = 'lettres-de-mon-moulin_11770/11770-8.txt', 'contes-du-jour-et-de-la-nuit_14790/14790-8.txt', 'contes-de-la-becasse_11714/11714-8.txt'
D, M = 'Alphonse Daudet', 'Guy de Maupassant'
HISTOIRES = [
    ('Les Étoiles', D, L, 854, 1067, 'Une nuit d’été, un berger, et la jeune fille dont il rêve.'),
    ('La Parure', M, C, 1414, 1855, 'Un collier emprunté, perdu au bal. Lisez jusqu’à la dernière ligne.'),
    ('La Mule du pape', D, L, 1243, 1612, 'Elle a gardé son coup de sabot pendant sept ans.'),
    ('La Peur', M, B, 1291, 1556, 'Deux histoires à ne pas lire seul. Gardez la lampe allumée.'),
    ('Le Secret de maître Cornille', D, L, 357, 580, 'Son moulin tourne encore. Mais personne ne lui porte de blé.'),
    ('L’Aventure de Walter Schnaffs', M, B, 4373, 4820, 'Le soldat le moins courageux de son armée rêve d’être fait prisonnier.'),
    ('Le Curé de Cucugnan', D, L, 2206, 2477, 'Il a cherché ses paroissiens au paradis. Il aurait dû regarder plus bas.'),
]
def corps(f, a, b):
    t = open(f'{G}/{f}', encoding='latin-1').read().replace('\r', '').split('\n')[a:b - 1]
    t = '\n'.join(t)
    t = re.split(r'\n\s*(?:FIN|End of (?:the )?Project|\*\*\* END)', t)[0]
    blocs = [re.sub(r'\s+', ' ', p).strip() for p in re.split(r'\n\s*\n', t)]
    sortie, notes = [], []
    for p in blocs:
        if not p or p.startswith('[Illustration'): continue
        if re.fullmatch(r"[A-ZÉÈÀÊÔÇ' .,\-]+", p) and len(p) > 4 and not re.fullmatch(r'[IVX. ]+', p): continue
        p = html.escape(p, quote=False).replace("'", '’').replace('--', '— ').replace('«', '« ').replace('»', ' »').replace('...', '…')
        p = re.sub(r'\s+([;:!?»])', '\u202f\\1', re.sub(r'« +', '«\u202f', p)); p = re.sub(r'(\w)([;:!?])(?=\s|$)', '\\1\u202f\\2', p)
        p = re.sub(r'— +', '— ', p); p = re.sub(r'_([^_]+)_', r'<i>\1</i>', p)
        p = re.sub(r'(?<=\w)\[\d+\]', '*', p)
        n = re.match(r'^\[(?:Note )?(\d+)\u202f?:?\s*(.*?)\]?$', p)
        if n: notes.append(n[2]); continue
        if re.fullmatch(r'[\s*]+|[IVX]+\.?', p): sortie.append('<p class="saut">⁂</p>'); continue
        sortie.append(f'<p>{p}</p>')
    return '\n'.join(sortie) + ''.join(f'<p class="note">* {n[0].upper() + n[1:] if n[0] != '<' else n}</p>' for n in notes)
nuits = ['Première', 'Deuxième', 'Troisième', 'Quatrième', 'Cinquième', 'Sixième', 'Septième']
police = lambda f, g, p: f"@font-face{{font-family:{f};font-weight:{g};src:url(file://{N}/@fontsource/{p})}}"
photo = 'file:///home/user/E-commerce/creations/lampe-lecture/boutique/images/'
h = f'''<!doctype html><html lang="fr"><meta charset="utf-8"><title>7 histoires pour attendre votre lampe</title><style>
{police('Lit', 400, 'literata/files/literata-latin-400-normal.woff2')}{police('Lit', 600, 'literata/files/literata-latin-600-normal.woff2')}
{police('Fira', 400, 'fira-sans/files/fira-sans-latin-400-normal.woff2')}{police('Fira', 700, 'fira-sans/files/fira-sans-latin-700-normal.woff2')}
@page{{size:105mm 170mm;margin:13mm 11mm 14mm;@bottom-center{{content:counter(page);font:400 8pt Fira;color:#5a6070}}}}
@page plein{{margin:0;@bottom-center{{content:""}}}}
*{{box-sizing:border-box}}body{{margin:0;font:400 11.2pt/1.55 Lit,Georgia,serif;color:#1A2140;hyphens:auto}}
.plein{{page:plein;position:relative;width:105mm;height:170mm;overflow:hidden;break-after:page;background:#182342;color:#E9EDF7;font-family:Fira}}
.plein img{{position:absolute;left:0;bottom:0;width:105mm;-webkit-mask-image:linear-gradient(transparent,#000 30%)}}.plein h1{{position:relative;margin:0;padding:17mm 11mm 0;font-size:31pt;line-height:1.02;letter-spacing:-.02em}}
.plein p{{position:relative;margin:4mm 11mm 0;font-size:12pt}}.plein b{{position:absolute;left:11mm;bottom:9mm;font-size:13pt}}
.table{{break-after:page;font-family:Fira;hyphens:none}}.table h2{{font-size:19pt;margin:0 0 4mm}}.table a{{display:block;color:inherit;text-decoration:none;margin:0 0 2.6mm;line-height:1.25}}.table strong{{display:block;font-size:10.8pt}}.table span{{font-size:8.8pt;color:#4a5270}}
article{{break-before:page}}header{{font-family:Fira;padding:16mm 0 9mm;hyphens:none}}header em{{font-style:normal;color:#4a5270;font-size:10.5pt}}header h2{{font-size:25pt;line-height:1.05;letter-spacing:-.02em;margin:1mm 0 2mm}}
article p{{margin:0;text-indent:5mm;text-align:justify;orphans:2;widows:2}}header+p{{text-indent:0}}p.saut{{text-align:center;text-indent:0;margin:4mm 0}}p.note{{font-size:9pt;text-indent:0;margin-top:5mm}}
.fin{{font-family:Fira;break-before:page;hyphens:none}}.fin h2{{font-size:21pt;margin:35mm 0 3mm}}.fin small{{font-size:8.5pt;color:#4a5270}}
</style>
<section class="plein"><img src="{photo}pagelune-encore-une-page.jpg"><h1>7 histoires pour attendre votre lampe</h1><p>Une par nuit. Daudet et Maupassant.</p><b>PageLune</b></section>
<nav class="table"><h2>Vos 7 nuits</h2>'''
for i, (t, a, *_, r) in enumerate(HISTOIRES): h += f'<a href="#n{i}"><strong>{nuits[i]} nuit : {t}</strong><span>{r}</span></a>'
h += '</nav>'
for i, (t, a, f, x, y, r) in enumerate(HISTOIRES): h += f'<article id="n{i}"><header><em>{nuits[i]} nuit</em><h2>{t}</h2><em>{a}</em></header>{corps(f, x, y)}</article>'
h += '''<section class="fin"><h2>Encore une page ?</h2><p>Votre lampe arrive, ou elle est déjà là. Merci de votre confiance, et bonne lecture.</p><p>PageLune</p><small>Textes du domaine public : Alphonse Daudet, Lettres de mon moulin ; Guy de Maupassant, Contes du jour et de la nuit et Contes de la bécasse. Vous pouvez les partager librement.</small></section></html>'''
open(S, 'w').write(h)
