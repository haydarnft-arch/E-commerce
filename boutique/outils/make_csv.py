import csv, sys, os, glob
OUT = sys.argv[1]
RAW = "https://raw.githubusercontent.com/haydarnft-arch/E-commerce/claude/eloquent-einstein-r6up5u/photos"
COLS = ["Handle","Title","Body (HTML)","Vendor","Product Category","Type","Tags","Published",
        "Option1 Name","Option1 Value","Option2 Name","Option2 Value","Option3 Name","Option3 Value",
        "Variant SKU","Variant Grams","Variant Inventory Tracker","Variant Inventory Qty","Variant Inventory Policy",
        "Variant Fulfillment Service","Variant Price","Variant Compare At Price","Variant Requires Shipping",
        "Variant Taxable","Variant Barcode","Image Src","Image Position","Image Alt Text","Gift Card",
        "SEO Title","SEO Description","Variant Image","Variant Weight Unit","Variant Tax Code","Cost per item","Status"]
COLORS = {  # code fichier -> (nom affiché, code SKU)
 'bordeaux':('Bordeaux','BOR'), 'gris':('Gris anthracite','GRI'), 'kaki':('Kaki','KAK'),
 'marine':('Bleu marine','MAR'), 'marron':('Marron','MRN'), 'noir':('Noir','NOI')}
PRODUCTS = [
 ('gilet', 'ensemble-gilet-reversible', ['bordeaux','gris','kaki','marine','marron','noir'], {'3':62.00,'2':54.00}),
 ('veste', 'ensemble-veste-reversible', ['gris','marine','noir'],                           {'3':64.00,'2':56.00}),
]
SIZES = ['S','M','L','XL','XXL']
ENS = [('3 pièces – avec haut', '3P', 129.00, 1200), ('2 pièces – sans haut', '2P', 115.00, 850)]
PHOTOS = sys.argv[2]
ALT = {'face':'porté de face', 'ouvert':'ouvert, face intérieure visible', 'cote-clair':'retourné côté clair',
       'dos':'porté de dos', 'a-plat':'à plat', 'veste-seule':'veste seule', 'veste-ouverte':'veste seule ouverte', 'gilet-seul':'gilet seul', 'gilet-ouvert':'gilet seul ouvert'}

def body(piece, color):
    P = piece.capitalize()
    extra = "<li>Poignets et bas élastiqués, coupe blouson</li>" if piece == 'veste' else "<li>Sans manches, à porter sur un haut manches longues</li>"
    return (
     f"<p>L'ensemble chic et décontracté qui se porte partout. Sa pièce maîtresse : un{'e' if piece=='veste' else ''} {piece} réversible. "
     f"Une face {color.lower()}, une face claire : deux looks avec une seule pièce.</p>"
     f"<h3>Ce que vous recevez</h3><ul>"
     f"<li><strong>3 pièces</strong> : {piece} réversible + haut manches longues + pantalon</li>"
     f"<li><strong>2 pièces</strong> : {piece} réversible + pantalon</li></ul>"
     f"<h3>Les détails</h3><ul>"
     f"<li>{P} réversible : portez-l{'a' if piece=='veste' else 'e'} côté {color.lower()} ou côté clair</li>"
     f"<li>Col montant, fermeture zippée métal argenté</li>{extra}"
     f"<li>Pantalon assorti, coupe ajustée, poches latérales</li>"
     f"<li>Tissu souple au toucher coton, qui ne se froisse pas</li>"
     f"<li>Composition : 100 % polyester</li></ul>"
     f"<h3>Taille</h3><p>Coupe ajustée : prenez votre taille habituelle. Entre deux tailles, prenez la taille au-dessus. "
     f"Un doute ? Écrivez-nous, on vous répond sous 24 h.</p>"
     f"<h3>Livraison offerte</h3><p>Chaque ensemble est préparé à la commande. Livraison en 10 à 15 jours ouvrés, avec numéro de suivi. "
     f"Paiement en plusieurs fois possible.</p>"
     f"<h3>Entretien</h3><p>Lavage en machine à 30 °C, à l'envers. Pas de sèche-linge. Repassage doux.</p>")

rows = []
for piece, folder, colors, cost in PRODUCTS:
    for c in colors:
        name, code = COLORS[c]
        handle = f"{folder}-{c}"
        title = f"Ensemble {piece.capitalize()} Réversible {name}"
        first = True
        for ens, ecode, price, grams in ENS:
            for s in SIZES:
                r = dict.fromkeys(COLS, "")
                r.update({"Handle":handle, "Option1 Value":ens, "Option2 Value":s,
                  "Variant SKU":f"{piece[:3].upper()}-{code}-{ecode}-{s}", "Variant Grams":grams,
                  "Variant Inventory Policy":"continue", "Variant Fulfillment Service":"manual",
                  "Variant Price":f"{price:.2f}", "Variant Requires Shipping":"TRUE", "Variant Taxable":"FALSE",
                  "Variant Weight Unit":"kg", "Cost per item":f"{cost[ecode[0]]:.2f}"})
                if first:
                    r.update({"Title":title, "Body (HTML)":body(piece, name), "Vendor":"Vander", "Type":"Ensemble", "Product Category":"Apparel & Accessories > Clothing > Outfit Sets",
                      "Tags":f"ensemble, {piece}, réversible, {name.lower()}", "Published":"TRUE",
                      "Option1 Name":"Ensemble", "Option2 Name":"Taille", "Gift Card":"FALSE", "Status":"active",
                      "SEO Title":f"{title} – Vander",
                      "SEO Description":f"Ensemble homme style chic : {piece} réversible {name.lower()}, pantalon assorti et haut manches longues. Livraison offerte, paiement en plusieurs fois."[:160]})
                    first = False
                rows.append(r)
        imgs = []
        for p in sorted(glob.glob(f"{PHOTOS}/{folder}/{folder}-{c}-*.jpg")):
            fn = os.path.basename(p); kind = fn[len(f"{folder}-{c}-")+2:-4]
            imgs.append((f"{folder}/{fn}", f"Ensemble {piece} réversible {name.lower()} {ALT[kind]}"))
        for p in sorted(glob.glob(f"{PHOTOS}/pantalon/pantalon-{c}-*.jpg")):  # pantalon assorti, commun aux deux ensembles
            fn = os.path.basename(p); kind = fn[len(f"pantalon-{c}-")+2:-4]
            imgs.append((f"pantalon/{fn}", f"Pantalon {name.lower()} {'de face' if kind == 'face' else 'de profil'}"))
        for i, (src, alt) in enumerate(imgs, 1):
            r = dict.fromkeys(COLS, "")
            r.update({"Handle":handle, "Image Src":f"{RAW}/{src}", "Image Position":i, "Image Alt Text":alt})
            rows.append(r)
with open(OUT, 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=COLS); w.writeheader(); w.writerows(rows)
print(len(rows), "lignes")
