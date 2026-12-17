"""Construit le thème Vander à partir de Horizon (mise en page proche de Glance)."""
import json, os, re, shutil, sys

SRC = '/home/user/shopify/horizon'
DST = sys.argv[1]
HEADER = '''/*
 * ------------------------------------------------------------
 * IMPORTANT: The contents of this file are auto-generated.
 *
 * This file may be updated by the Shopify admin theme editor
 * or related systems. Please exercise caution as any changes
 * made to this file may be overwritten.
 * ------------------------------------------------------------
 */
'''
IMG = 'shopify://shop_images/'

def load(path):
    s = open(path).read()
    return json.loads(re.sub(r'/\*.*?\*/', '', s, count=1, flags=re.S))

def dump(path, data):
    with open(path, 'w') as f:
        f.write(HEADER + json.dumps(data, indent=2, ensure_ascii=False) + '\n')

def norm(blocks):
    """Format modèle : chaque bloc a 'blocks' et l'ordre des blocs non fixes."""
    for b in blocks.values():
        b.setdefault('settings', {})
        b.setdefault('blocks', {})
        norm(b['blocks'])
        if b['blocks'] and 'block_order' not in b:
            b['block_order'] = [k for k, v in b['blocks'].items() if not v.get('static')]
    return blocks

def section(type_, settings, blocks=None, order=None, name=None):
    blocks = norm(blocks or {})
    s = {'type': type_, 'blocks': blocks, 'settings': settings}
    s['block_order'] = order if order is not None else [k for k, v in blocks.items() if not v.get('static')]
    if name:
        s['name'] = name
    return s

def text(html, preset='rte', align='left', width='fit-content', **kw):
    st = {'text': html, 'type_preset': preset, 'alignment': align, 'width': width,
          'max_width': 'normal', 'font': 'var(--font-body--family)', 'font_size': '',
          'line_height': 'normal', 'letter_spacing': 'normal', 'case': 'none', 'wrap': 'pretty'}
    st.update(kw)
    return {'type': 'text', 'settings': st}

def button(label, link, style='button'):
    return {'type': 'button', 'settings': {'label': label, 'link': link, 'style_class': style,
            'open_in_new_tab': False, 'width': 'fit-content', 'width_mobile': 'fit-content'}}

def group(blocks, **kw):
    st = {'content_direction': 'column', 'vertical_on_mobile': True,
          'horizontal_alignment_flex_direction_column': 'center',
          'vertical_alignment_flex_direction_column': 'center', 'gap': 12, 'height': 'fit',
          'width': 'fill', 'width_mobile': 'fill'}
    st.update(kw)
    return {'type': 'group', 'settings': st, 'blocks': blocks}

# 1. Copie de Horizon
if os.path.exists(DST):
    shutil.rmtree(DST)
shutil.copytree(SRC, DST, ignore=shutil.ignore_patterns('.git', '.github', '.gitattributes',
                                                         '.gitignore', 'release-notes.md'))

# 2. Charte Vander : fond sable (les photos sur fond blanc ressortent), vert anglais, crème.
#    Titres en Cormorant (serif chic), texte en Nunito Sans, boutons droits en capitales.
SABLE, ENCRE, VERT, CREME, LIN = '#E2D8C6', '#1C211D', '#1F3329', '#F5F0E6', '#C8B99F'
data = load(f'{SRC}/config/settings_data.json')
cur = data['current']
cur.update({
    'logo': IMG + 'vander-logo.png', 'logo_height': 24, 'logo_height_mobile': 20,
    'favicon': IMG + 'vander-favicon.png',
    'type_body_font': 'nunito_sans_n4', 'type_subheading_font': 'nunito_sans_n4',
    # Titres en Cormorant 600 et italique 600 pour le mot d'accent, texte à 16 px
    # (accueil plus vivant, 15/12 : voir theme-vander/DESIGN.md).
    'type_heading_font': 'cormorant_n6', 'type_accent_font': 'cormorant_i6',
    'type_size_paragraph': '16', 'type_line_height_paragraph': 'body-loose',
    'type_font_h1': 'heading', 'type_size_h1': '72', 'type_line_height_h1': 'display-tight',
    'type_font_h2': 'heading', 'type_size_h2': '48', 'type_line_height_h2': 'display-tight',
    'type_font_h3': 'heading', 'type_size_h3': '32', 'type_line_height_h3': 'display-normal',
    'type_font_h4': 'heading', 'type_size_h4': '24', 'type_line_height_h4': 'display-normal',
    'type_font_h5': 'subheading', 'type_size_h5': '12', 'type_case_h5': 'uppercase',
    'type_letter_spacing_h5': 'heading-loose', 'type_line_height_h5': 'display-loose',
    'type_font_h6': 'subheading', 'type_size_h6': '12', 'type_case_h6': 'uppercase',
    'type_letter_spacing_h6': 'heading-loose', 'type_line_height_h6': 'display-loose',
    'page_width': 'normal', 'card_hover_effect': 'subtle-zoom',
    'primary_button_border_width': 1, 'secondary_button_border_width': 1,
    'button_border_radius_primary': 0, 'button_border_radius_secondary': 0,
    'button_text_case_primary': 'uppercase', 'button_text_case_secondary': 'uppercase',
    'product_corner_radius': 0, 'card_corner_radius': 0, 'inputs_border_radius': 0,
    'popover_border_radius': 0, 'variant_button_radius': 0, 'badge_corner_radius': 0,
    'badge_text_transform': 'uppercase',
    'cart_type': 'drawer', 'show_add_discount_code': True,
    'quick_add': True, 'show_second_image_on_hover': True, 'product_card_carousel': True,
    'currency_code_enabled_product_pages': False, 'currency_code_enabled_product_cards': False,
    'currency_code_enabled_cart_items': False,
    'color_palette': {'background': SABLE, 'foreground': ENCRE,
                      'color1': VERT, 'color2': CREME, 'color3': LIN},
    'palette_primary_button_background': VERT, 'palette_primary_button_text': CREME,
    'palette_primary_button_border': VERT,
    'palette_secondary_button_background': SABLE, 'palette_secondary_button_text': ENCRE,
    'palette_secondary_button_border': ENCRE,
    'palette_input_background': CREME, 'palette_input_text': ENCRE, 'palette_input_border': LIN,
    'palette_variant_background': CREME, 'palette_variant_text': ENCRE, 'palette_variant_border': LIN,
    'palette_selected_variant_background': VERT, 'palette_selected_variant_text': CREME,
    'palette_selected_variant_border': VERT,
    'drawer_background_color': CREME, 'popover_background_color': CREME,
    'quick_add_background': CREME,
    'badge_sale_background_color': '#A3302A', 'badge_sale_text_color': CREME,
})
data['presets'] = {'Default': dict(cur)}
dump(f'{DST}/config/settings_data.json', data)

# 3. En-tête : bandeau vert qui défile + logo centré sur fond sable
announce = {}
# 17/12 : « Noël » retiré (commandes reçues après les fêtes, 10 à 15 jours ouvrés).
for i, t in enumerate(['Livraison offerte dès 60 € d’achat',
                       'Retours sous 14 jours',
                       'Réversible : deux looks, une seule pièce',
                       'Paiement sécurisé, en plusieurs fois avec PayPal'], 1):
    announce[f'announcement_{i}'] = {'type': '_announcement', 'settings': {
        'text': t, 'link': '', 'font': 'var(--font-subheading--family)', 'font_size': '0.75rem',
        'weight': '', 'letter_spacing': 'normal', 'case': 'uppercase'}}
hg = load(f'{SRC}/sections/header-group.json')
hg['sections'] = {
    'header_announcements': section('header-announcements', {
        'speed': 5, 'section_width': 'full-width', 'divider_width': 0, 'background_color': VERT,
        'padding-block-start': 10, 'padding-block-end': 10}, announce,
        name='t:names.announcement_bar'),
    'header_section': hg['sections']['header_section'],
}
hs = hg['sections']['header_section']['settings']
hs.update({'logo_position': 'center', 'menu_position': 'left', 'show_search': True,
           'search_position': 'right', 'show_country': False, 'show_language': False,
           'section_height': 'standard', 'enable_sticky_header': 'always',
           'enable_transparent_header_home': False,
           'background_color_top': SABLE, 'text_color_top': ENCRE,
           'background_color_bottom': SABLE, 'text_color_bottom': ENCRE,
           'border_width': 1, 'bottom_border_color': LIN,
           'bubble_background_color': VERT, 'bubble_text_color': CREME})
# Menu mobile : « Catégories » s'ouvre en liste déroulante sous son titre (demande de l'utilisateur).
hg['sections']['header_section']['blocks']['header-menu'].setdefault('settings', {})['drawer_accordion'] = True
hg['order'] = ['header_announcements', 'header_section']
dump(f'{DST}/sections/header-group.json', hg)

# 4. Page d'accueil : le gilet kaki au premier plan, puis les familles. Aucun mannequin.
idx = load(f'{SRC}/templates/index.json')
base_plist = idx['sections']['product_list_fa6P9H']

def rangee(collection, titre, layout='grid', max_products=8, columns=4, top=72, bottom=16):
    pl = json.loads(json.dumps(base_plist))
    pl['settings'].update({'collection': collection, 'layout_type': layout, 'max_products': max_products,
                           'columns': columns, 'mobile_columns': '2', 'carousel_on_mobile': True,
                           'mobile_card_size': '60cqw', 'columns_gap': 16, 'rows_gap': 32,
                           'padding-block-start': top, 'padding-block-end': bottom})
    h = pl['blocks']['static-header']['blocks']
    h['product_list_text_YFtzcL']['settings'].update({'text': f'<h2>{titre}</h2>', 'type_preset': 'h2'})
    h['product_list_button_MWeP9V']['settings']['label'] = 'Tout voir'
    pl['name'] = titre
    return pl

def surtitre(t, align='left'):
    return text(f'<p>{t}</p>', 'h6', align)

boutons = group({
    'principal': button('Découvrir', 'shopify://products/gilet-reversible-kaki'),
    'secondaire': button('Tous les gilets', 'shopify://collections/gilets', 'button-secondary'),
}, content_direction='row', vertical_on_mobile=False, horizontal_alignment='flex-start',
   vertical_alignment='center', gap=12, width='fit-content', width_mobile='fill')

hero = section('hero', {
    'media_type_1': 'image', 'image_1': IMG + 'vander-hero-gilet-kaki.jpg',
    'custom_mobile_media': True, 'media_type_1_mobile': 'image',
    'image_1_mobile': IMG + 'vander-hero-gilet-kaki-telephone.jpg',
    'content_direction': 'column', 'vertical_on_mobile': True,
    'horizontal_alignment_flex_direction_column': 'flex-start',
    'vertical_alignment_flex_direction_column': 'flex-start',  # texte en haut : le gilet reste dégagé sur téléphone
    'gap': 16, 'section_width': 'page-width', 'section_height': 'full-screen',
    'toggle_overlay': False, 'padding-block-start': 56, 'padding-block-end': 40,
}, {
    'surtitre': surtitre('Pièce signature · Réversible'),
    'titre': text('<h1>Le gilet<br>réversible.</h1>', 'h1'),
    'sous_titre': text('<p>Kaki d’un côté, crème de l’autre. Deux looks, une seule pièce.</p>',
                       'paragraph', max_width='narrow'),
    'boutons': boutons,
}, name='Le gilet kaki')

# Le gilet mis en avant, porté par le mannequin, en marine (le kaki est déjà dans la grande
# photo du haut et dans l'ensemble kaki) : pas de tailles ni de panier sur l'accueil,
# la fiche s'ouvre au clic.
gilet_phare = section('media-with-content', {
    'media_position': 'right', 'media_width': 'medium', 'media_height': '100svh',
    'section_width': 'full-width', 'extend_media': True,
}, {
    'media': {'type': '_media-without-appearance', 'static': True,
              'settings': {'media_type': 'image', 'image': IMG + 'vander-gilet-marine-porte.jpg',
                           'image_position': 'cover'}},
    'content': {'type': '_content-without-appearance', 'static': True, 'settings': {
        'horizontal_alignment_flex_direction_column': 'flex-start',
        'vertical_alignment_flex_direction_column': 'center', 'gap': 20}, 'blocks': {
        'caption': surtitre('Notre pièce signature · Gilet sans manches'),
        'heading': text('<h2>Marine dehors,<br>crème dedans.</h2>', 'h2'),
        'texte': text('<p>Le gilet réversible : le zip descend, vous le retournez, la tenue change. '
                      'Tissu au fini mat, toucher peau de pêche.</p>', 'rte', max_width='narrow'),
        'boutons': group({
            'principal': button('Découvrir le gilet', 'shopify://products/gilet-reversible-marine'),
            'secondaire': button('Voir les 6 couleurs', 'shopify://collections/gilets', 'button-secondary'),
        }, content_direction='row', vertical_on_mobile=False, horizontal_alignment='flex-start',
           vertical_alignment='center', gap=12, width='fit-content', width_mobile='fill'),
    }},
}, name='Le gilet marine')

def avantage(icon, titre, phrase):
    return group({
        'icon': {'type': 'icon', 'settings': {'icon': icon, 'width': 28, 'link': ''}},
        'textes': group({'titre': text(f'<h3>{titre}</h3>', 'h5', 'center', '100%'),
                         'phrase': text(f'<p>{phrase}</p>', 'rte', 'center', '100%')}, gap=6),
    }, gap=14)

avantages = section('section', {
    'content_direction': 'row', 'vertical_on_mobile': True, 'horizontal_alignment': 'space-between',
    'vertical_alignment': 'flex-start', 'gap': 24, 'section_width': 'page-width',
    'section_height': '', 'padding-block-start': 48, 'padding-block-end': 48,
    'background_media': 'none', 'border': 'none', 'background_color': VERT,
}, {
    'livraison': avantage('truck', 'Livraison offerte dès 60 €', 'En France, sous 10 à 15 jours ouvrés.'),
    'paiement': avantage('lock', 'Paiement sécurisé', 'Carte bancaire, Apple Pay, PayPal en plusieurs fois.'),
    'retours': avantage('return', 'Retours 14 jours', 'Vous changez d’avis ? Vous avez 14 jours.'),
    'contact': avantage('chat_bubble', 'Une question ?', 'Réponse sous 24 h.'),
}, name='Nos avantages')

cl_schema = re.search(r'{%\s*schema\s*%}(.*?){%\s*endschema\s*%}',
                      open(f'{SRC}/sections/collection-list.liquid').read(), re.S).group(1)
grid = next(p for p in json.loads(cl_schema)['presets'] if p['name'] == 't:names.collections_grid')
grid = json.loads(json.dumps(grid))
grid['blocks']['group_Lg9LkF']['blocks']['text_bc98Wh']['settings'].update(
    {'text': '<h2>Nos catégories</h2>', 'type_preset': 'h2', 'padding-block-end': 8})
card = grid['blocks']['static-collection-card']
card['settings'].update({'placement': 'below_image', 'vertical_alignment': 'flex-start'})
card['blocks']['collection-card-image']['settings']['image_ratio'] = 'portrait'
# Nom de la catégorie en grand sous la photo : on sait tout de suite où on clique
card['blocks']['collection-title']['settings'].update({'background': False, 'type_preset': 'h3',
                                                       'padding-inline-start': 0})
gs = grid['settings']
# Ensembles 2 pièces en premier (demande de l'utilisateur), donc 5 catégories sur une ligne
gs.update({'collection_list': ['ensembles-2-pieces', 'ensembles-3-pieces', 'gilets', 'vestes', 'pantalons'],
           'columns': 5, 'mobile_columns': '2', 'max_collections': 5, 'carousel_on_mobile': True, 'columns_gap': 16, 'rows_gap': 24,
           'padding-block-start': 56, 'padding-block-end': 72})
categories = section('collection-list', gs, grid['blocks'], grid['block_order'], name='Nos catégories')

gamme = section('section', {
    'content_direction': 'column', 'vertical_on_mobile': True,
    'horizontal_alignment_flex_direction_column': 'center',
    'vertical_alignment_flex_direction_column': 'center', 'gap': 16,
    'section_width': 'full-width', 'section_height': '', 'padding-block-start': 72,
    'padding-block-end': 72, 'background_media': 'none', 'border': 'none', 'background_color': CREME,
}, {
    'surtitre': surtitre('La collection', 'center'),
    'titre': text('<h2>Six couleurs. Deux faces.</h2>', 'h2', 'center'),
    'texte': text('<p>Chaque gilet se porte côté couleur ou côté clair. '
                  'Choisissez votre teinte, retournez-le selon l’envie.</p>', 'paragraph', 'center',
                  max_width='narrow'),
    'image': {'type': 'image', 'settings': {'image': IMG + 'vander-gilets-6-couleurs.jpg',
                                            'image_ratio': 'adapt', 'width': 'fill', 'width_mobile': 'fill',
                                            'height': 'fit', 'border': 'none', 'border_radius': 0}},
    'bouton': button('Choisir mon gilet', 'shopify://collections/gilets'),
}, name='Six couleurs')

reversible = section('media-with-content', {
    'media_position': 'right', 'media_width': 'medium', 'media_height': '80svh',
    'section_width': 'full-width', 'extend_media': True, 'background_color': VERT,
}, {
    'media': {'type': '_media-without-appearance', 'static': True,
              'settings': {'media_type': 'image', 'image': IMG + 'vander-reversible-kaki.jpg',
                           'image_position': 'cover'}},
    'content': {'type': '_content-without-appearance', 'static': True, 'settings': {
        'horizontal_alignment_flex_direction_column': 'flex-start',
        'vertical_alignment_flex_direction_column': 'center', 'gap': 20}, 'blocks': {
        'caption': surtitre('Réversible'),
        'heading': text('<h2>Une pièce,<br>deux looks.</h2>', 'h2'),
        'texte': text('<p>Une face couleur, une face claire. Retournez votre gilet ou votre veste '
                      'et changez de tenue en dix secondes. Deux styles pour le prix d’un.</p>',
                      'rte', max_width='narrow'),
        'bouton': button('Voir les vestes', 'shopify://collections/vestes', 'button-secondary'),
    }},
}, name='Réversible')

look_kaki = section('media-with-content', {
    'media_position': 'left', 'media_width': 'medium', 'media_height': '100svh',
    'section_width': 'full-width', 'extend_media': True, 'background_color': CREME,
}, {
    'media': {'type': '_media-without-appearance', 'static': True,
              'settings': {'media_type': 'image', 'image': IMG + 'vander-ensemble-kaki-porte.jpg',
                           'image_position': 'cover'}},
    'content': {'type': '_content-without-appearance', 'static': True, 'settings': {
        'horizontal_alignment_flex_direction_column': 'flex-start',
        'vertical_alignment_flex_direction_column': 'center', 'gap': 20}, 'blocks': {
        'caption': surtitre('Coup de cœur · Ensemble 3 pièces'),
        'heading': text('<h2>Le kaki,<br>de la tête aux pieds.</h2>', 'h2'),
        'texte': text('<p>Gilet réversible, pantalon slim et haut manches longues, taillés pour aller '
                      'ensemble. Le look complet, prêt à porter, en un seul clic.</p>',
                      'rte', max_width='narrow'),
        'bouton': button('Découvrir l’ensemble kaki', 'shopify://products/ensemble-gilet-reversible-kaki'),
        'livraison': {'type': 'vander-livraison', 'settings': {}},
    }},
}, name='L’ensemble kaki')

apropos = section('section', {
    'content_direction': 'column', 'vertical_on_mobile': True,
    'horizontal_alignment_flex_direction_column': 'center',
    'vertical_alignment_flex_direction_column': 'center', 'gap': 16,
    'section_width': 'page-width', 'section_height': '', 'padding-block-start': 80,
    'padding-block-end': 80, 'background_media': 'none', 'border': 'none',
}, {
    'surtitre': surtitre('La maison', 'center'),
    'titre': text('<h2>Le chic, sans effort.</h2>', 'h2', 'center'),
    'texte': text('<p>Vander est né d’une idée simple : s’habiller avec élégance sans se compliquer '
                  'la vie. Nos pièces réversibles vous donnent deux tenues en une, avec des coupes '
                  'classiques et des couleurs qui vont avec tout.</p>', 'rte', 'center', max_width='narrow'),
    'bouton': button('Notre histoire', 'shopify://pages/notre-histoire', 'button-secondary'),
}, name='À propos')

idx['sections'] = {
    'hero': hero,
    'categories': categories,
    'gilet_phare': gilet_phare,
    'look_kaki': look_kaki,
    'ensembles_2p': rangee('ensembles-2-pieces', 'Ensembles 2 pièces', 'grid', 8, 4),
    'ensembles': rangee('ensembles-3-pieces', 'Ensembles 3 pièces', 'grid', 8, 4),
    'gamme': gamme,
    'gilets': rangee('gilets', 'Gilets réversibles', 'carousel', 6, 4),
    'reversible': reversible,
    'vestes': rangee('vestes', 'Vestes', 'grid', 4, 4),
    'pantalons': rangee('pantalons', 'Pantalons', 'carousel', 6, 4, bottom=72),
    'apropos': apropos,
    # Avantages tout en bas, juste avant le pied de page (demande de l'utilisateur)
    'avantages': avantages,
}
idx['order'] = list(idx['sections'])
dump(f'{DST}/templates/index.json', idx)

# 5. Bas de page vert : inscription, menus « Boutique » et « Informations », paiements
fg = load(f'{SRC}/sections/footer-group.json')
foot = fg['sections']['footer']
foot['settings']['background_color'] = VERT
g = foot['blocks']['group_wErUQf']['blocks']
g['text_pF6rVi']['settings']['text'] = '<h2>Rejoignez le cercle Vander</h2>'
g['text_HafH7P']['settings']['text'] = ('<p><strong>-10 % sur votre première commande</strong> en vous inscrivant, '
                                        'puis les nouveautés en avant-première.</p>')
# Après l'inscription, le message donne le code de bienvenue (code BIENVENUE10 créé dans Shopify :
# -10 % sur toute la commande, une fois par client, sans date de fin).
g['email-signup_HafH7P']['settings'].update({
    'label': 'S’inscrire', 'input_background_color': CREME,
    'vander_succes': 'Bienvenue dans le cercle Vander. Votre code : <strong>BIENVENUE10</strong> '
                     '(-10 % sur votre première commande, à saisir au paiement).'})
foot['blocks']['menu_main']['settings'].update({'heading': 'Boutique', 'heading_preset': 'h6'})
foot['blocks']['menu_footer']['settings'].update({'heading': 'Informations', 'heading_preset': 'h6'})
foot['blocks']['paiements'] = norm({'g': group({
    'icones': {'type': 'payment-icons', 'settings': {}},
    'tva': text('<p>TVA non applicable, art. 293 B du CGI</p>', 'custom', font_size='0.75rem'),
}, gap=12, horizontal_alignment_flex_direction_column='flex-start', width='fit-content', width_mobile='fill')})['g']
foot['block_order'] = ['group_wErUQf', 'menu_main', 'menu_footer', 'paiements']

util = fg['sections']['utilities']
util['settings']['background_color'] = VERT
util['blocks']['copyright']['settings']['show_powered_by'] = False
util['blocks']['social_icons']['settings'] = {
    'facebook_url': '', 'instagram_url': '', 'youtube_url': '', 'tiktok_url': '', 'twitter_url': ''}

fg['sections'] = {'footer': foot, 'utilities': util}
fg['order'] = list(fg['sections'])
dump(f'{DST}/sections/footer-group.json', fg)
print('ok', DST)

# 6. Nom du thème dans l'admin Shopify
ss = json.load(open(f'{DST}/config/settings_schema.json'))
for g in ss:
    if g.get('name') == 'theme_info':
        g['theme_name'] = 'Vander'
json.dump(ss, open(f'{DST}/config/settings_schema.json', 'w'), indent=2, ensure_ascii=False)
print('theme_info', [g for g in ss if g.get('name') == 'theme_info'])

# 7. Textes en français et pas de mention « Taxes incluses » (TVA non applicable)
for f, reps in {
    'templates/product.json': [('<h2>You may also like </h2>', '<h2>Vous aimerez aussi</h2>'),
                               ('"show_tax_info": true', '"show_tax_info": false')],
    'templates/cart.json': [('<h2>You may also like</h2>', '<h2>Vous aimerez aussi</h2>')],
}.items():
    p = f'{DST}/{f}'; t = open(p, encoding='utf-8').read()
    for a, b in reps:
        assert a in t, (f, a)
        t = t.replace(a, b)
    open(p, 'w', encoding='utf-8').write(t)

# 8. Ajouts Vander pour convertir : date de livraison, rassurance, « Complète ton look »,
#    badge « Coup de cœur », stock bas en rouge. Les fichiers propres à Vander sont dans
#    outils/theme-vander/, les fichiers Horizon sont seulement complétés.
#    theme-vander/templates/index.json (accueil refait le 15/12 : ouverture « Deux looks »,
#    comparateur « Glissez. Retournez. », bandeau couleurs ; portant animé ajouté le 17/12 :
#    section vander-portant + assets vander-portant.css/js) remplace l'accueil généré plus
#    haut : c'est la version en ligne. L'ancienne version générée reste dans ce script.
AJOUTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'theme-vander')
for dossier, _, fichiers in os.walk(AJOUTS):
    for f in fichiers:
        src = os.path.join(dossier, f)
        dst = os.path.join(DST, os.path.relpath(src, AJOUTS))
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy(src, dst)

def complete(fichier, avant, apres):
    p = f'{DST}/{fichier}'
    s = open(p, encoding='utf-8').read()
    assert s.count(avant) == 1, (fichier, avant)
    open(p, 'w', encoding='utf-8').write(s.replace(avant, apres))

complete('layout/theme.liquid', "{%- render 'scripts' -%}",
         "{%- render 'scripts' -%}\n    {{ 'vander.css' | asset_url | stylesheet_tag }}\n"
         "    <script src=\"{{ 'vander.js' | asset_url }}\" type=\"module\"></script>")
complete('snippets/cart-summary.liquid', '<div class="cart__ctas">',
         "{% render 'vander-livraison', contexte: 'panier' %}\n<div class=\"cart__ctas\">")
complete('snippets/cart-summary.liquid', '  {% endif %}\n</div>\n\n{% stylesheet %}',
         "  {% endif %}\n</div>\n\n{% render 'vander-rassurance' %}\n\n{% stylesheet %}")
# Panier : la phrase « Frais de douane et taxes inclus… » faisait peur (demande de
# l'utilisateur) : à la place, la barre « Plus que X € pour la livraison offerte ».
complete('snippets/cart-summary.liquid',
         "    <div class=\"cart-totals__item cart-totals__tax-note cart-primary-typography\">\n"
         "      {% render 'tax-info', has_discounts_enabled: settings.show_add_discount_code %}\n"
         "    </div>\n",
         "    {% render 'vander-seuil' %}\n")
complete('snippets/cart-products.liquid', '    </form>\n  {%- endif -%}\n</div>',
         "    </form>\n    {% render 'vander-complete-look', context: context %}\n  {%- endif -%}\n</div>")
complete('blocks/_product-card-gallery.liquid',
         "{%- if product.available == false or product.compare_at_price > product.price -%}",
         "{%- liquid\n      assign coup_de_coeur = false\n      if product.tags contains 'coup-de-coeur'\n"
         "        assign coup_de_coeur = true\n      endif\n    -%}\n"
         "    {%- if product.available == false or product.compare_at_price > product.price or coup_de_coeur -%}")
complete('blocks/_product-card-gallery.liquid',
         "{% elsif product.compare_at_price > product.price %} color-custom-badge-sale{% endif %}",
         "{% elsif product.compare_at_price > product.price %} color-custom-badge-sale"
         "{% else %} vander-badge-carte{% endif %}")
complete('blocks/_product-card-gallery.liquid',
         "            {{ 'content.product_badge_sale' | t }}\n          {%- endif -%}",
         "            {{ 'content.product_badge_sale' | t }}\n          {%- else -%}\n"
         "            Coup de cœur\n          {%- endif -%}")
# Cartes produit : « Plus que 4 en stock » en badge en haut à droite de la photo (sous
# Promotion / Coup de cœur), quand toutes les tailles sont suivies et qu'il en reste 5 ou moins.
G = 'blocks/_product-card-gallery.liquid'
complete(G, "    {%- if product.available == false or product.compare_at_price > product.price or coup_de_coeur -%}",
         "    {%- capture stock_carte -%}{% render 'vander-stock-carte', product: product %}{%- endcapture -%}\n"
         "    {%- if product.available == false or product.compare_at_price > product.price or coup_de_coeur"
         " or stock_carte != blank -%}")
complete(G, 'class="product-badges product-badges--{{ settings.badge_position }}"',
         'class="product-badges product-badges--{{ settings.badge_position }} vander-badges"')
complete(G, '        <div\n          class="\n            product-badges__badge product-badges__badge--rectangle',
         '        {%- if product.available == false or product.compare_at_price > product.price or coup_de_coeur -%}\n'
         '        <div\n          class="\n            product-badges__badge product-badges__badge--rectangle')
complete(G, "            Coup de cœur\n          {%- endif -%}\n        </div>\n      </div>",
         "            Coup de cœur\n          {%- endif -%}\n        </div>\n        {%- endif -%}\n"
         "        {{ stock_carte }}\n      </div>")

# Cartes produit des ensembles 3 pièces : une seule photo, les vêtements pliés (17/12, demande
# de l'utilisateur). Sans ça, en faisant glisser la rangée sur téléphone, la carte passait à
# une autre photo (mannequin, gilet seul…).
C = 'snippets/card-gallery.liquid'
complete(C, "  assign image_sizes = '(min-width: 750px) 50vw, 100vw'\n",
         "  assign image_sizes = '(min-width: 750px) 50vw, 100vw'\n\n"
         "  # Vander : sur les ensembles 3 pièces, la carte montre une seule photo, les vêtements\n"
         "  # pliés (demande de l'utilisateur, 17/12). Sans ça, en faisant glisser la rangée sur\n"
         "  # téléphone, la carte passait à une autre photo.\n"
         "  assign vander_une_photo = false\n"
         "  if product.type == 'Ensemble'\n"
         "    assign vander_une_photo = true\n"
         "  endif\n")
complete(C, "{% if settings.show_second_image_on_hover and product.media.size > 1 %}",
         "{% if settings.show_second_image_on_hover and product.media.size > 1 and vander_une_photo == false %}")
complete(C, "{%- if product.media.size == 1 -%}", "{%- if product.media.size == 1 or vander_une_photo -%}")

# Panier : sous le nom, ce que contient l'ensemble (17/12). Les 2 et 3 pièces d'une couleur
# portent le même nom depuis le 17/12 (« Ensemble Réversible Noir »).
complete('snippets/cart-products.liquid',
         "                        mode: 'trigger'\n                      -%}\n                    </div>\n",
         "                        mode: 'trigger'\n                      -%}\n                    </div>\n"
         "                    {%- render 'vander-contenu', product: item.product, contexte: 'carte' -%}\n")

# Cartes produit : « Gilet + haut + pantalon » / « Veste + pantalon » sous le nom des ensembles
# (16/12, demande de l'utilisateur), lu sur le type du produit par snippets/vander-contenu.liquid.
complete('blocks/product-title.liquid', '  </a>\n{% endif %}',
         "  </a>\n  {%- render 'vander-contenu', product: closest.product, contexte: 'carte' -%}\n{% endif %}")

# Inscription : message après l'inscription réglable dans l'éditeur (le code de bienvenue)
E = 'blocks/email-signup.liquid'
complete(E, '''    {
      "type": "paragraph",
      "content": "t:content.email_signups_create_customer_profiles"
    },''',
         '''    {
      "type": "paragraph",
      "content": "t:content.email_signups_create_customer_profiles"
    },
    {
      "type": "inline_richtext",
      "id": "vander_succes",
      "label": "Message après l'inscription",
      "info": "Remplace le message par défaut. Vander : on y met le code de bienvenue."
    },''')
complete(E, "<p class=\"email-signup__message-text\">{{ 'blocks.email_signup.success' | t }}</p>",
         "{%- if block_settings.vander_succes != blank -%}\n"
         "          <p class=\"email-signup__message-text\">{{ block_settings.vander_succes }}</p>\n"
         "        {%- else -%}\n"
         "          <p class=\"email-signup__message-text\">{{ 'blocks.email_signup.success' | t }}</p>\n"
         "        {%- endif -%}")

# Textes du stock : « Plus que 3 en stock »
loc = json.load(open(f'{DST}/locales/fr.json', encoding='utf-8'))
loc['content']['inventory_low_stock'] = 'Bientôt épuisé'
loc['content']['inventory_low_stock_show_count'] = {k: 'Plus que {{ count }} en stock'
                                                    for k in ('one', 'other', 'many')}
json.dump(loc, open(f'{DST}/locales/fr.json', 'w', encoding='utf-8'), indent=2, ensure_ascii=False)

# Page produit : badge, stock, date de livraison et rassurance sous le bouton d'achat
pr = load(f'{DST}/templates/product.json')
det = pr['sections']['main']['blocks']['product-details']
entete = det['blocks']['group_icgrde']
entete['blocks']['badge'] = {'type': 'vander-badge', 'settings': {}}
entete['block_order'].insert(0, 'badge')
det['blocks']['stock'] = {'type': 'product-inventory',
                          'settings': {'inventory_threshold': 5, 'show_inventory_quantity': True}}
# Date de livraison : retirée de la fiche le 16/12 (« ça fait plus peur qu'autre chose »,
# demande de l'utilisateur : les délais seulement au panier). Bloc gardé, désactivé.
det['blocks']['livraison'] = {'type': 'vander-livraison', 'settings': {}, 'disabled': True}
# Sous le titre des ensembles : « Ensemble 3 pièces · Gilet + haut + pantalon » (16/12)
entete['blocks']['contenu'] = {'type': 'vander-contenu', 'settings': {}}
entete['block_order'].insert(entete['block_order'].index('badge') + 2, 'contenu')
det['blocks']['rassurance'] = {'type': 'vander-rassurance', 'settings': {}}
ordre = det['block_order']
# Guide des tailles juste sous le choix de la taille (tableaux en cm à remplir avec ceux du fournisseur)
det['blocks']['tailles'] = {'type': 'vander-guide-tailles', 'settings': {
    'aide': 'Un doute ? <a href="/pages/contact">Écrivez-nous</a> avec votre taille et votre poids, '
            'on vous conseille.',
    'padding-block-start': 0, 'padding-block-end': 4}}
ordre.insert(ordre.index('variant_picker_R3rGDr') + 1, 'tailles')
ordre.insert(ordre.index('tailles') + 1, 'stock')
i = ordre.index('buy_buttons_eYQEYi') + 1
ordre[i:i] = ['livraison', 'rassurance']
# Les deux faces de la pièce réversible, côte à côte, avant la description (17/12)
det['blocks']['faces'] = {'type': 'vander-faces', 'settings': {'padding-block-start': 8, 'padding-block-end': 8}}
ordre.insert(ordre.index('rassurance') + 1, 'faces')
# « Vous aimerez aussi » (16/12, demande de l'utilisateur) : la section Recommandations de
# Horizon restait vide (pas encore de ventes, donc pas de recommandations Shopify). Elle est
# désactivée (gardée) et remplacée par theme-vander/sections/vander-suggestions.liquid, rendue
# côté serveur : 4 autres produits de la même famille, puis le reste du catalogue.
reco = next(k for k, v in pr['sections'].items() if v['type'] == 'product-recommendations')
pr['sections'][reco]['disabled'] = True
pr['sections']['suggestions'] = {
    'type': 'vander-suggestions',
    'blocks': {
        'titre': {'type': 'text', 'settings': {'text': '<h2>Vous aimerez <em>aussi</em></h2>',
                                               'type_preset': 'h2'}},
        'static-product-card': pr['sections'][reco]['blocks']['static-product-card'],
    },
    'block_order': ['titre'],
    'settings': {'max_products': 4, 'columns': 4, 'mobile_columns': '2', 'columns_gap': 12,
                 'rows_gap': 24, 'gap': 28, 'padding-block-start': 56, 'padding-block-end': 64},
}
pr['order'] = ['main', 'suggestions', reco]
dump(f'{DST}/templates/product.json', pr)
print('ajouts vander ok')

