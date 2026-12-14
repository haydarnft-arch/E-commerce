"""Produits « pièces seules » de Vander : gilets, vestes, pantalons.

Prix : même coefficient que l'ensemble 3 pièces (129 € pour 73,99 $ livré).
Le prix fournisseur d'une pièce est sans livraison, donc on applique la même part
de livraison que sur l'ensemble (73,99 / 50,99) avant le coefficient.

Usage : python3 make_pieces.py <sha-git> > pieces.json
"""
import json, os, sys

SHA = sys.argv[1]
RAW = f'https://raw.githubusercontent.com/haydarnft-arch/E-commerce/{SHA}/photos/'
PHOTOS = os.path.join(os.path.dirname(__file__), '..', '..', 'photos')

USD_EUR = 0.87
LIVRAISON = 73.99 / 50.99          # part de livraison de l'ensemble
PIECES = {
    # famille : (prix fournisseur $, prix de vente €, poids g)
    'gilet':    (21.99, '55.00', 450),
    'veste':    (23.99, '60.00', 600),
    'pantalon': (17.99, '45.00', 450),
}
TAILLES = ['S', 'M', 'L', 'XL', 'XXL']
COULEURS = {
    'bordeaux': ('Bordeaux', 'bordeaux', 'BOR'),
    'gris': ('Gris anthracite', 'gris anthracite', 'GRI'),
    'kaki': ('Kaki', 'kaki', 'KAK'),
    'marine': ('Bleu marine', 'bleu marine', 'MAR'),
    'marron': ('Marron', 'marron', 'MRN'),
    'noir': ('Noir', 'noir', 'NOI'),
}
COMMUN = ('<h3>Taille</h3><p>Coupe ajustée : prenez votre taille habituelle. Entre deux tailles, '
          'prenez la taille au-dessus. Un doute ? Écrivez-nous, on vous répond sous 24 h.</p>'
          '<h3>Livraison offerte</h3><p>Chaque pièce est préparée à la commande. Livraison en 10 à 15 '
          'jours ouvrés, avec numéro de suivi. Paiement en plusieurs fois possible.</p>'
          '<h3>Entretien</h3><p>Lavage en machine à 30 °C, à l\'envers. Pas de sèche-linge. Repassage doux.</p>')


def cout(famille):
    return f'{PIECES[famille][0] * LIVRAISON * USD_EUR:.2f}'


def images(liste):
    out = []
    for rel, alt in liste:
        if os.path.exists(os.path.join(PHOTOS, rel)):
            out.append({'originalSource': RAW + rel, 'alt': alt, 'contentType': 'IMAGE'})
    return out


def produit(famille, c, titre, handle, desc, type_, categorie, tags, seo_desc, imgs, code):
    prix_fournisseur, prix, poids = PIECES[famille]
    return {
        'title': titre, 'handle': handle, 'descriptionHtml': desc + COMMUN,
        'vendor': 'Vander', 'productType': type_, 'tags': tags, 'category': categorie,
        'status': 'ACTIVE',
        'seo': {'title': f'{titre} – Vander', 'description': seo_desc},
        'productOptions': [{'name': 'Taille', 'values': [{'name': t} for t in TAILLES]}],
        'variants': [{
            'optionValues': [{'optionName': 'Taille', 'name': t}],
            'price': prix, 'sku': f'{code}-{COULEURS[c][2]}-{t}', 'taxable': False,
            'inventoryPolicy': 'CONTINUE',
            'inventoryItem': {'cost': cout(famille), 'tracked': False, 'requiresShipping': True,
                              'measurement': {'weight': {'unit': 'GRAMS', 'value': float(poids)}}},
        } for t in TAILLES],
        'files': imgs,
    }


out = []
G = 'ensemble-gilet-reversible/ensemble-gilet-reversible-'
V = 'ensemble-veste-reversible/ensemble-veste-reversible-'
for c in ['marine', 'noir', 'kaki', 'gris', 'marron', 'bordeaux']:
    nom, bas, _ = COULEURS[c]
    fem = 'noire' if c == 'noir' else bas
    out.append(produit(
        'gilet', c, f'Gilet Réversible {nom}', f'gilet-reversible-{c}',
        f'<p>Le gilet sans manches qui habille une tenue en un geste. Il est réversible : une face {fem}, '
        f'une face claire. Deux looks avec une seule pièce.</p><h3>Les détails</h3><ul>'
        f'<li>Réversible : portez-le côté {bas} ou côté clair</li>'
        '<li>Col montant, fermeture zippée métal argenté</li>'
        '<li>Sans manches, poches latérales, bas élastiqué</li>'
        '<li>Tissu souple au toucher coton, qui ne se froisse pas</li>'
        '<li>Composition : 100 % polyester</li></ul>'
        '<p>Assorti au pantalon de la même couleur. Le look complet existe en ensemble 3 pièces.</p>',
        'Gilet', 'gid://shopify/TaxonomyCategory/aa-1-10-6', ['gilet', 'réversible', c],
        f'Gilet sans manches réversible {bas} pour homme, col montant zippé. Livraison offerte, paiement en plusieurs fois.',
        images([(f'{G}{c}-6-gilet-seul.jpg', f'Gilet réversible {bas}'),
                (f'{G}{c}-3-cote-clair.jpg', f'Gilet réversible {bas}, retourné côté clair'),
                (f'{G}{c}-7-gilet-ouvert.jpg', f'Gilet réversible {bas} ouvert, face claire visible'),
                (f'{G}{c}-1-face.jpg', f'Gilet réversible {bas} porté'),
                (f'{G}{c}-2-ouvert.jpg', f'Gilet réversible {bas} porté ouvert'),
                (f'{G}{c}-4-dos.jpg', f'Gilet réversible {bas} porté, vue de dos')]),
        'GIL'))
for c in ['marine', 'noir', 'gris', 'marron']:
    nom, bas, _ = COULEURS[c]
    fem = 'noire' if c == 'noir' else bas
    out.append(produit(
        'veste', c, f'Veste Réversible {"Noire" if c == "noir" else nom}', f'veste-reversible-{c}',
        f'<p>La veste à manches longues qui se porte partout. Elle est réversible : une face {fem}, '
        f'une face claire. Deux looks avec une seule pièce.</p><h3>Les détails</h3><ul>'
        f'<li>Réversible : portez-la côté {bas} ou côté clair</li>'
        '<li>Col montant, fermeture zippée métal argenté</li>'
        '<li>Coupe blouson, poignets et bas élastiqués</li>'
        '<li>Tissu souple au toucher coton, qui ne se froisse pas</li>'
        '<li>Composition : 100 % polyester</li></ul>'
        '<p>Assortie au pantalon de la même couleur. Le look complet existe en ensemble 3 pièces.</p>',
        'Veste', 'gid://shopify/TaxonomyCategory/aa-1-10-2-2', ['veste', 'réversible', c],
        f'Veste réversible {fem} pour homme, coupe blouson, col montant zippé. Livraison offerte, paiement en plusieurs fois.',
        images([(f'{V}{c}-6-veste-seule.jpg', f'Veste réversible {fem}'),
                (f'{V}{c}-3-cote-clair.jpg', f'Veste réversible {fem}, retournée côté clair'),
                (f'{V}{c}-7-veste-ouverte.jpg', f'Veste réversible {fem} ouverte, face claire visible'),
                (f'{V}{c}-1-face.jpg', f'Veste réversible {fem} portée'),
                (f'{V}{c}-2-ouvert.jpg', f'Veste réversible {fem} portée ouverte'),
                (f'{V}{c}-4-dos.jpg', f'Veste réversible {fem} portée, vue de dos')]),
        'VES'))
for c in ['marine', 'noir', 'kaki', 'gris', 'marron', 'bordeaux']:
    nom, bas, _ = COULEURS[c]
    out.append(produit(
        'pantalon', c, f'Pantalon Slim {nom}', f'pantalon-slim-{c}',
        f'<p>Le pantalon chic de tous les jours, en {bas}. Coupe ajustée, jambe droite : il se porte '
        'avec nos gilets et nos vestes, ou seul avec un pull.</p><h3>Les détails</h3><ul>'
        '<li>Coupe slim, jambe droite</li>'
        '<li>Fermeture zip et bouton, passants de ceinture</li>'
        '<li>Poches latérales et poche arrière</li>'
        '<li>Tissu souple au toucher coton, qui ne se froisse pas</li>'
        '<li>Composition : 100 % polyester</li></ul>'
        '<p>Assorti au gilet et à la veste de la même couleur.</p>',
        'Pantalon', 'gid://shopify/TaxonomyCategory/aa-1-12-3', ['pantalon', c],
        f'Pantalon slim {bas} pour homme, coupe ajustée jambe droite. Livraison offerte, paiement en plusieurs fois.',
        images([(f'pantalon/pantalon-{c}-1-face.jpg', f'Pantalon slim {bas}'),
                (f'pantalon/pantalon-{c}-2-profil.jpg', f'Pantalon slim {bas}, vue de profil'),
                (f'{G}{c}-1-face.jpg', f'Pantalon slim {bas} porté avec le gilet assorti'),
                (f'{G}{c}-4-dos.jpg', f'Pantalon slim {bas} porté, vue de dos')]),
        'PAN'))
json.dump(out, sys.stdout, ensure_ascii=False)
