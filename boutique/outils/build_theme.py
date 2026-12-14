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

# 2. Réglages généraux : couleurs, police, boutons, logo
data = load(f'{SRC}/config/settings_data.json')
cur = data['current']
cur.update({
    'logo': IMG + 'vander-logo.png', 'logo_height': 22, 'logo_height_mobile': 18,
    'favicon': IMG + 'vander-favicon.png',
    'type_body_font': 'nunito_sans_n4', 'type_subheading_font': 'nunito_sans_n4',
    'type_heading_font': 'nunito_sans_n4', 'type_accent_font': 'nunito_sans_n7',
    'type_size_paragraph': '14',
    'type_size_h1': '40', 'type_size_h2': '32', 'type_size_h3': '24',
    'type_size_h4': '20', 'type_size_h5': '14', 'type_size_h6': '12',
    'type_case_h6': 'uppercase', 'type_letter_spacing_h6': 'heading-loose',
    'page_width': 'narrow', 'card_hover_effect': 'none',
    'button_border_radius_primary': 14, 'button_border_radius_secondary': 14,
    'product_corner_radius': 0, 'card_corner_radius': 4,
    'cart_type': 'drawer', 'show_add_discount_code': True,
    'quick_add': True, 'show_second_image_on_hover': True, 'product_card_carousel': True,
    'currency_code_enabled_product_pages': False, 'currency_code_enabled_product_cards': False,
    'currency_code_enabled_cart_items': False,
    'color_palette': {'background': '#F0F0F0', 'foreground': '#1C1A17',
                      'color1': '#E6E3DE', 'color2': '#E6E3DE', 'color3': '#D3CFC9'},
})
data['presets'] = {'Default': dict(cur)}
dump(f'{DST}/config/settings_data.json', data)

# 3. En-tête : bandeau d'annonces qui défile + logo centré
announce = {}
for i, t in enumerate(['Livraison offerte en France',
                       'Réversible : deux looks, une seule pièce',
                       'Paiement en plusieurs fois avec PayPal'], 1):
    announce[f'announcement_{i}'] = {'type': '_announcement', 'settings': {
        'text': t, 'link': '', 'font': 'var(--font-subheading--family)', 'font_size': '0.75rem',
        'weight': '', 'letter_spacing': 'normal', 'case': 'none'}}
hg = load(f'{SRC}/sections/header-group.json')
hg['sections'] = {
    'header_announcements': section('header-announcements', {
        'speed': 5, 'section_width': 'page-width', 'divider_width': 1,
        'padding-block-start': 10, 'padding-block-end': 10,
        'divider_color': '{{ settings.color_palette.color3 }}'}, announce,
        name='t:names.announcement_bar'),
    'header_section': hg['sections']['header_section'],
}
hs = hg['sections']['header_section']['settings']
hs.update({'logo_position': 'center', 'menu_position': 'left', 'show_search': True,
           'search_position': 'right', 'show_country': False, 'show_language': False,
           'section_height': 'compact', 'enable_sticky_header': 'always',
           'enable_transparent_header_home': False})
hg['order'] = ['header_announcements', 'header_section']
dump(f'{DST}/sections/header-group.json', hg)

# 4. Page d'accueil : photo, catégories, puis une rangée par famille (ensembles, gilets, vestes, pantalons)
idx = load(f'{SRC}/templates/index.json')
base_plist = idx['sections']['product_list_fa6P9H']

def rangee(collection, titre, layout='grid', max_products=8, columns=4, top=56, bottom=8):
    pl = json.loads(json.dumps(base_plist))
    pl['settings'].update({'collection': collection, 'layout_type': layout, 'max_products': max_products,
                           'columns': columns, 'mobile_columns': '2', 'carousel_on_mobile': layout != 'grid' or max_products <= 4,
                           'mobile_card_size': '60cqw', 'columns_gap': 12, 'rows_gap': 24,
                           'padding-block-start': top, 'padding-block-end': bottom})
    h = pl['blocks']['static-header']['blocks']
    h['product_list_text_YFtzcL']['settings'].update({'text': f'<h2>{titre}</h2>', 'type_preset': 'h3'})
    h['product_list_button_MWeP9V']['settings']['label'] = 'Tout voir'
    pl['name'] = titre
    return pl

hero = section('hero', {
    'media_type_1': 'image', 'image_1': IMG + 'vander-accueil.jpg',
    'custom_mobile_media': True, 'media_type_1_mobile': 'image',
    'image_1_mobile': IMG + 'vander-accueil-mobile.jpg',
    'content_direction': 'column', 'vertical_on_mobile': True,
    'horizontal_alignment_flex_direction_column': 'flex-start',
    'vertical_alignment_flex_direction_column': 'flex-start',
    'gap': 20, 'section_width': 'page-width', 'section_height': 'full-screen',
    'toggle_overlay': False, 'padding-block-start': 64, 'padding-block-end': 48,
}, {
    'titre': text('<h1>Deux looks.<br>Une seule pièce.</h1>', 'h1'),
    'sous_titre': text('<p>Ensembles, gilets et vestes réversibles pour homme · Livraison offerte</p>', 'paragraph'),
    'bouton': button('Découvrir les ensembles', 'shopify://collections/ensembles-3-pieces'),
}, name='Accueil')

def avantage(icon, titre, phrase):
    return group({
        'icon': {'type': 'icon', 'settings': {'icon': icon, 'width': 28, 'link': ''}},
        'textes': group({'titre': text(f'<h3>{titre}</h3>', 'h5', 'center', '100%'),
                         'phrase': text(f'<p>{phrase}</p>', 'rte', 'center', '100%')}, gap=4),
    }, gap=12)

avantages = section('section', {
    'content_direction': 'row', 'vertical_on_mobile': True, 'horizontal_alignment': 'space-between',
    'vertical_alignment': 'flex-start', 'gap': 24, 'section_width': 'page-width',
    'section_height': '', 'padding-block-start': 56, 'padding-block-end': 16,
    'background_media': 'none', 'border': 'none',
}, {
    'livraison': avantage('truck', 'Livraison offerte', 'En France, sous 10 à 15 jours ouvrés.'),
    'paiement': avantage('lock', 'Paiement sécurisé', 'Carte bancaire, Apple Pay, PayPal en plusieurs fois.'),
    'retours': avantage('return', 'Retours 14 jours', 'Vous changez d’avis ? Vous avez 14 jours.'),
    'contact': avantage('chat_bubble', 'Une question ?', 'Réponse sous 24 h.'),
}, name='Nos avantages')

reversible = section('media-with-content', {
    'media_position': 'left', 'media_width': 'medium', 'media_height': '80svh',
    'section_width': 'full-width', 'extend_media': True,
}, {
    'media': {'type': '_media-without-appearance', 'static': True,
              'settings': {'media_type': 'image', 'image': IMG + 'vander-reversible.jpg',
                           'image_position': 'cover'}},
    'content': {'type': '_content-without-appearance', 'static': True, 'settings': {
        'horizontal_alignment_flex_direction_column': 'flex-start',
        'vertical_alignment_flex_direction_column': 'center', 'gap': 20}, 'blocks': {
        'caption': text('<p>Réversible</p>', 'h6'),
        'heading': text('<h2>Une pièce, deux looks.</h2>', 'h2'),
        'texte': text('<p>Une face couleur, une face claire. Retournez votre veste ou votre gilet '
                      'et changez de tenue en dix secondes. Deux styles pour le prix d’un.</p>',
                      'rte', max_width='narrow'),
        'bouton': button('Voir les vestes', 'shopify://collections/vestes'),
    }},
}, name='Réversible')

cl_schema = re.search(r'{%\s*schema\s*%}(.*?){%\s*endschema\s*%}',
                      open(f'{SRC}/sections/collection-list.liquid').read(), re.S).group(1)
grid = next(p for p in json.loads(cl_schema)['presets'] if p['name'] == 't:names.collections_grid')
grid = json.loads(json.dumps(grid))
grid['blocks']['group_Lg9LkF']['blocks']['text_bc98Wh']['settings'].update(
    {'text': '<h2>Nos catégories</h2>', 'type_preset': 'h3', 'padding-block-end': 8})
card = grid['blocks']['static-collection-card']
card['settings'].update({'placement': 'below_image', 'vertical_alignment': 'flex-start'})
card['blocks']['collection-card-image']['settings']['image_ratio'] = 'portrait'
card['blocks']['collection-title']['settings'].update({'background': False, 'type_preset': 'h5',
                                                       'padding-inline-start': 0})
gs = grid['settings']
gs.update({'collection_list': ['ensembles-3-pieces', 'gilets', 'vestes', 'pantalons'], 'columns': 4,
           'mobile_columns': '2', 'max_collections': 4, 'columns_gap': 12, 'rows_gap': 24,
           'padding-block-start': 56, 'padding-block-end': 8})
categories = section('collection-list', gs, grid['blocks'], grid['block_order'], name='Nos catégories')

banniere_texte = section('section', {
    'content_direction': 'column', 'vertical_on_mobile': True,
    'horizontal_alignment_flex_direction_column': 'center',
    'vertical_alignment_flex_direction_column': 'center', 'gap': 12,
    'section_width': 'page-width', 'section_height': '', 'padding-block-start': 64,
    'padding-block-end': 24, 'background_media': 'none', 'border': 'none',
}, {
    'titre': text('<h2>Le chic, sans effort.</h2>', 'h2', 'center'),
    'texte': text('<p>Des pièces intemporelles, pensées pour votre quotidien.</p>', 'paragraph', 'center'),
}, name='Le chic, sans effort – texte')

banniere = section('hero', {
    'media_type_1': 'image', 'image_1': IMG + 'vander-collection.jpg',
    'content_direction': 'column', 'vertical_on_mobile': True,
    'horizontal_alignment_flex_direction_column': 'center',
    'vertical_alignment_flex_direction_column': 'center', 'gap': 12,
    'section_width': 'full-width', 'section_height': 'auto', 'toggle_overlay': False,
    'padding-block-start': 0, 'padding-block-end': 0,
}, {}, name='Le chic, sans effort – photo')

apropos = section('section', {
    'content_direction': 'column', 'vertical_on_mobile': True,
    'horizontal_alignment_flex_direction_column': 'center',
    'vertical_alignment_flex_direction_column': 'center', 'gap': 16,
    'section_width': 'page-width', 'section_height': '', 'padding-block-start': 56,
    'padding-block-end': 64, 'background_media': 'none', 'border': 'none',
}, {
    'titre': text('<h2>À propos de Vander</h2>', 'h3', 'center'),
    'texte': text('<p>Vander est né d’une idée simple : s’habiller avec élégance sans se compliquer '
                  'la vie. Nos pièces réversibles vous donnent deux tenues en une, avec des coupes '
                  'classiques et des couleurs qui vont avec tout.</p>', 'rte', 'center', max_width='narrow'),
    'bouton': button('Notre histoire', 'shopify://pages/notre-histoire', 'button-secondary'),
}, name='À propos')

idx['sections'] = {
    'hero': hero,
    'categories': categories,
    'ensembles': rangee('ensembles-3-pieces', 'Ensembles 3 pièces', 'grid', 8, 4),
    'avantages': avantages,
    'gilets': rangee('gilets', 'Gilets sans manches', 'carousel', 6, 4),
    'reversible': reversible,
    'vestes': rangee('vestes', 'Vestes', 'grid', 4, 4),
    'pantalons': rangee('pantalons', 'Pantalons', 'carousel', 6, 4),
    'banniere_texte': banniere_texte,
    'banniere': banniere,
    'apropos': apropos,
}
idx['order'] = list(idx['sections'])
dump(f'{DST}/templates/index.json', idx)

# 5. Bas de page : inscription, menus « Boutique » et « Informations », paiements
fg = load(f'{SRC}/sections/footer-group.json')
foot = fg['sections']['footer']
g = foot['blocks']['group_wErUQf']['blocks']
g['text_pF6rVi']['settings']['text'] = '<h2>Rejoignez le cercle Vander</h2>'
g['text_HafH7P']['settings']['text'] = '<p>Soyez prévenu en premier des nouveautés et des offres.</p>'
g['email-signup_HafH7P']['settings'].update({
    'label': 'S’inscrire', 'input_background_color': '{{ settings.color_palette.background }}'})
foot['blocks']['menu_main']['settings'].update({'heading': 'Boutique', 'heading_preset': 'h6'})
foot['blocks']['menu_footer']['settings'].update({'heading': 'Informations', 'heading_preset': 'h6'})
foot['blocks']['paiements'] = norm({'g': group({
    'icones': {'type': 'payment-icons', 'settings': {}},
    'tva': text('<p>TVA non applicable, art. 293 B du CGI</p>', 'custom', font_size='0.75rem'),
}, gap=12, horizontal_alignment_flex_direction_column='flex-start', width='fit-content', width_mobile='fill')})['g']
foot['block_order'] = ['group_wErUQf', 'menu_main', 'menu_footer', 'paiements']

util = fg['sections']['utilities']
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
