# Recherche à l'envers : partir du prix d'achat (relevé du 24/12/2026)

**Verdict : aucun produit ne passe. Rien à lancer, rien à commander.**
- Aucun produit trouvé ne reste positif à 30 € de pub par vente **avec 15 % de retours**, même avec un port supposé bas.
- Sans aucun retour, trois tiennent de justesse (4 à 10 € par vente), mais **leur port vers la France est inconnu**. Ton critère « port connu » n'est donc rempli par aucun.
- **Aucun grossiste européen avec un prix à 18 € HT ou moins, visible sans compte, n'a été trouvé.** C'est la limite principale de ce passage.
- Le moins mauvais : **le tablier en cuir gravé**. À garder comme idée, avec une seule question à poser au fournisseur (partie 4).

**Comment lire**
- Presque tous les sites sont fermés dans cette session. **Tous les prix ci-dessous viennent d'extraits de recherche du 24/12/2026, pages non ouvertes : « Pas vérifié ».** Certains extraits peuvent dater.
- Les prix fournisseurs sont des **prix affichés, pas des devis**. Change : 1 $ = 0,87 € (**Tes notes**, `systeme/parametres.json`).
- Je n'ai pu regarder **aucune photo de produit**. Donc aucune recommandation d'achat, même d'échantillon.
- Calculs : `systeme/finance.py`. Hors Europe : mode `chine_tva_vente` (TVA comptée sur le prix de vente, cas prudent, et 5 € de frais de douane).
- 15 % de retours : cas dur, l'objet rendu est compté comme perdu.

## 1. Le vrai seuil : le multiplicateur 4 ne suffit pas

Prix d'achat maximum (HT) pour ne pas perdre d'argent à 30 € de pub. Port de 8 ou 15 € : **hypothèse**.

| Prix de vente | Europe, port 8 €, 0 % / 15 % de retours | Chine, Inde, Maroc, port 8 €, 0 % / 15 % | Chine, Inde, Maroc, port 15 €, 0 % / 15 % |
|---|---|---|---|
| 69,90 € | 15,75 / 8,09 € | 2,25 € / impossible | impossible / impossible |
| 79,90 € | 22,90 / 14,14 € | 9,16 € / impossible | 2,16 € / impossible |
| 89,90 € | 30,04 / 20,18 € | 16,06 / 4,23 € | 9,06 € / impossible |
| 99,90 € | 37,18 / 26,23 € | 22,96 / 9,82 € | 15,96 / 2,82 € |
| 119,90 € | 51,46 / 38,32 € | 36,77 / 21,00 € | 29,77 / 14,00 € |

**Ce que ça change**
- **Sous 80 € de vente, ne plus chercher hors d'Europe.** Même un objet presque gratuit perd de l'argent avec quelques retours.
- Depuis l'Europe : 18 € HT revendu **89,90 €** passe, même avec 15 % de retours. À 69,90 €, il faut 8 € HT.
- Hors d'Europe : viser **99,90 à 119,90 €** et un port écrit de 8 € environ.

## 2. Les trois moins mauvais

| | 1. Tablier en cuir, gravé | 2. Trousse de toilette en cuir | 3. Pouf marocain en cuir, vide |
|---|---|---|---|
| Achat affiché | 14 $ pièce, soit 12,18 €, minimum 1 ([Apron Hub, Inde](https://apronhub.trustpass.alibaba.com/productgrouplist-903564319/Leather_Apron.html)) | 14 $ de 2 à 19 pièces, soit 12,18 € ([Alibaba](https://www.alibaba.com/product-detail/Genuine-Leather-Toiletry-Bag-Brown-Leather_11000003526959.html)) | 13 à 25 $, soit 11,31 à 21,75 € (annonce de Fès vue via [Destockplus](https://www.destockplus.com/acheter/c-905174-wholesale-moroccan-leather-poufs.html), page exacte à confirmer) |
| Vendu en boutique | [Brareseau 99,90 €, gravure comprise](https://www.brareseau.be/en/products/tablier-cuir-personnalisable-brasero) (**Belgique**) ; [Univers Tablier 299,90 €](https://www.univers-tablier.com/tablier-cuir-homme/) ; [Petit Tablier 54,90 €, en rupture](https://petit-tablier.com/products/tablier-cuir-barbecue-personnalise) | [La Boutique des Hommes 89,90 €](https://www.laboutiquedeshommes.com/products/trousse-de-toilette-cuir-personnalisee) (lien proche, modèle exact à confirmer) ; [Ma Trousse Parfaite 89,90 €](https://www.ma-trousse-parfaite.com/collections/trousse-de-toilette-homme-cuir) ; [Sogaïa 69,99 €](https://sogaia.com/products/trousse-de-toilette-homme-cuir-luxe) | [Marrakechdeco 107,50 €, **garni**](https://www.marrakechdeco.fr/petits-tabourets-pouf/2035-1036-e.html) ; [Mazir 75 à 99 €](https://www.mazir.fr/collections/pouf-marocain-en-cuir) ; [Artisanat-shop 59 €](https://artisanat-shop.com/products/pouf-marrakech-cuir-naturel-brode) |
| Moins cher ailleurs | Amazon : [page tabliers en cuir](https://www.amazon.fr/tablier-homme-cuir/s?k=tablier+homme+cuir) dès 47,99 € ; [Angus Stoke](https://www.amazon.fr/Angus-Stoke-Tablier-barbecue-sup%C3%A9rieure/dp/B08PDDZ6PB) 54,90 € ; [gravé, buffle](https://www.amazon.fr/Tablier-barbecue-cuir-personnaliser-Gravure/dp/B073FL57PS) 85,45 € | **Amazon 18,88 €**, cuir, 4,6/5 sur 146 avis (marque [Woodland Leathers](https://www.amazon.fr/Woodland-Leather-v%C3%A9ritable-r%C3%A9sistante-fabriqu%C3%A9e/dp/B0BN4L8FM5) : autre modèle de la marque possible, à confirmer) | Autres boutiques dès 59 € ; Amazon : inconnu |
| Action, IKEA, Temu | non trouvé | non trouvé | non trouvé |
| Multiplicateur | environ 8 | environ 7 | environ 9 avec le prix bas |
| Port vers la France | **inconnu** | **inconnu** | **inconnu** |
| Ce qui bloque | Port, qualité, et un gravé déjà à 85,45 € | Amazon à 18,88 € | Prix d'achat contradictoires, objet lourd, prix vide différent du prix garni |
| **Verdict** | **À surveiller** | **Rejet** | **Rejet** |

### Le calcul

| | Tablier à 99,90 € | Tablier à 85,45 € | Trousse à 89,90 € | Trousse à 69,99 € | Pouf à 107,50 € | Pouf à 99 € | Pouf à 79 € |
|---|---|---|---|---|---|---|---|
| Achat | 12,18 € | 12,18 € | 12,18 € | 12,18 € | 11,31 € | 11,31 € | 11,31 € |
| Port **supposé** | 15 € | 15 € | 8 € | 8 € | 15 € | 15 € | 15 € |
| Reste avant pub, 0 % de retours | 33,78 € | 23,81 € | 33,88 € | 20,14 € | 39,90 € | 34,03 € | 20,23 € |
| **Après 30 € de pub, 0 %** | **3,78 €** | **-6,19 €** | **3,88 €** | **-9,86 €** | **9,90 €** | **4,03 €** | **-9,77 €** |
| Reste avant pub, 15 % de retours | 20,64 € | 12,57 € | 22,05 € | 10,93 € | 25,76 € | 21,01 € | 9,83 € |
| **Après 30 € de pub, 15 %** | **-9,36 €** | **-17,43 €** | **-7,95 €** | **-19,07 €** | **-4,24 €** | **-8,99 €** | **-20,17 €** |
| Port maximum pour ne rien perdre à 30 € de pub, 0 % / 15 % | 18,78 / 5,64 € | 8,81 € / impossible | 11,88 / 0,05 € | impossible | 24,90 / 10,76 € | 19,03 / 6,01 € | 5,23 € / impossible |

- **Pouf à 25 $** (haut de la fourchette) : -0,54 € après 30 € de pub à 107,50 €, sans aucun retour. À 107,50 €, le concurrent fournit aussi la garniture, dont je n'ai pas compté le coût.
- Prix du port depuis la Chine : une [page commerciale](https://webmarketing-ecommerce.fr/cj-dropshipping-la-solution-de-sourcing-pour-le-e-commerce/) annonce 5 à 8 $ en standard pour un petit colis, sans poids. Rien trouvé pour l'Inde ni le Maroc.

### Pourquoi le tablier passe devant
- Taille unique, cadeau pour homme, facile à montrer en vidéo, objet à graver.
- **Un objet nettement personnalisé n'est pas repris pour simple changement d'avis** (**Officiel**, [Service-Public](https://www.service-public.gouv.fr/particuliers/vosdroits/F10485), lien déjà relevé dans `fournisseurs-europe-direct.md`). Les retours devraient donc être plus faibles que 15 %, mais **le vrai taux est inconnu**. Avec 5 % de retours et 15 € de port, il perd encore 0,60 € par vente à 30 € de pub.
- **Contre** : un seul prix vu à 99,90 €, en Belgique, et un tablier gravé à 85,45 € sur Amazon. À ce prix, il perd de l'argent. La demande par la pub Meta n'est pas prouvée.

## 3. Les fournisseurs

Inconnu pour **toutes** les lignes : port et délai vers la France, taxes comprises, remplacement en cas de défaut.

| Produit | Fournisseur | Prix affiché | Minimum | Ventes et note | Personnalisation |
|---|---|---|---|---|---|
| Tablier | [Apron Hub, Inde](https://apronhub.trustpass.alibaba.com/productgrouplist-903564319/Leather_Apron.html) | Environ 6 à 18 $ ; à l'unité : 10, 14 ou 18 $ selon le modèle | 1 ou 10 selon le modèle | 1 an sur Alibaba, aucune note vue | inconnu |
| Tablier | [Vendeur de Jaipur, buffle](https://www.indiamart.com/proddetail/buffalo-leather-large-apron-4263696673.html) | 1 500 roupies ; conversion non faite, change non relevé | inconnu | aucune note vue ; matière à confirmer | inconnu |
| Tablier | [Vendeur de Calcutta, vache](https://www.indiamart.com/proddetail/100-genuine-leather-apron-bib-barista-baker-bartender-bbq-chef-barber-uniform-taupe-20859254873.html) | 3 300 roupies | 1 | 3 étoiles, 7 avis | inconnu |
| Trousse | [Alibaba, cuir pleine fleur](https://www.alibaba.com/product-detail/Genuine-Leather-Toiletry-Bag-Brown-Leather_11000003526959.html) | 14 $ (2 à 19), 9,50 $ (100 et plus) | 2 | inconnu | annoncée |
| Trousse | [Vendeur de Canton](https://www.alibaba.com/supplier/mens-toiletry-bag-leather.html) (page de liste) | 22,50 à 26,40 $ | 1 | inconnu | inconnu |
| Trousse | [Marrant](https://www.alibaba.com/supplier/leather-toiletry-bag-for-men-supplier.html) (page de liste) | 18,55 à 20,80 $ | 5 | 4,6/5, 158 avis | inconnu |
| Pouf | [Annonce de Fès](https://www.destockplus.com/acheter/c-905174-wholesale-moroccan-leather-poufs.html) | 13 à 25 $ | inconnu | inconnu | broderie |
| Pouf | [Tourismedia, stock annoncé à Rabat](https://www.destockplus.com/acheter/c-558028-pouf-marocain-en-cuir.html) | 32 € | 1 semble-t-il | inconnu | inconnu |
| Pouf | [Simply Moroccan, grossiste](https://wholesale.simply-moroccan.com/fr/produit/pouf-en-cuir-marocain-1/?add-to-cart=6752) | **65 $ à l'unité**, 22 $ à partir de 500 | 1 | inconnu | inconnu |

Pour le pouf, 13 $ est suspect : un [guide marocain](https://les-tresors-du-maroc.fr/pouf-cuir-maroc-guide-tanneries-fes-marrakech/) dit qu'un vrai pouf en cuir ne peut pas coûter moins de 30 à 35 € livré.

## 4. Si tu veux creuser le tablier

**Papiers à réclamer** (à confirmer auprès de la DGCCRF avant toute vente)
- Rapport d'essai du cuir : chrome VI et colorants interdits (règles européennes REACH sur les produits chimiques).
- Matière exacte, animal, pays de fabrication, fabricant et responsable dans l'Union européenne pour la sécurité du produit.
- **Ne pas écrire « protège du feu » ou « des brûlures »** : le tablier pourrait alors compter comme équipement de protection, avec marquage CE obligatoire.
- Facture et preuve que les photos sont réutilisables. Aucun logo de marque.

**Question prête, NON envoyée**
> Hello. I need one genuine leather BBQ apron shipped to France, engraved with a first name. Please confirm in writing: 1) exact leather (animal, thickness) and apron weight; 2) unit price for 1, 10 and 50 pieces, engraving included; 3) shipping cost and delivery time to France for 1 piece, and whether French VAT and customs are included; 4) REACH test report for chromium VI and azo dyes, for this exact item; 5) replacement or refund if the item is defective; 6) no logo or invoice in the parcel; 7) real photos and a short video of the item, with permission to use them. Thank you.

**Ce qui ferait avancer le tablier** : achat et gravure à 14 $ maximum, port écrit de 5,60 € au plus (seul cas positif avec 15 % de retours), vente à 99,90 € vue chez plusieurs boutiques **françaises**, et pubs actives depuis 30 jours ou plus. **Le port à 5,60 € me paraît peu probable** pour un objet en cuir venant d'Inde. Jamais de lot avant un échantillon validé.

## 5. Pistes regardées et abandonnées

| Piste | Pourquoi |
|---|---|
| Tambour à langue en acier | [Instruments du Monde 69 €](https://instruments-du-monde.com/en/products/steel-tank-drum), mais [Kaufland 31,99 €](https://www.kaufland.fr/product/549725220/) (lien proche, à confirmer) et [Thomann dès 26 €](https://www.thomann.fr/thomann_tongue_drum_6_lotus_jg.htm). Prix d'achat non trouvé |
| Boîte à montres | [Rotation Horlogère 99,90 €, épuisée](https://rotation-horlogere.com/en/collections/boite-a-montre-en-bois?page=3), [ManoMano 67,99 €](https://www.manomano.fr/p/boite-de-montre-en-bois-a-12-fentes-boite-daffichage-de-montre-de-grande-capacite-rangement-de-montres-bijoux-et-autres-objets-de-valeur-94388039). Prix d'achat non cherché |
| Sac pique-nique 4 personnes | [39,80 € HT en gros](https://www.igopromo.ie/leisure-and-outdoor/garden/4-person-picnic-backpack/p20896600) : trop cher |
| Coffret d'outils de jardin | Aucun prix de gros à l'unité ; un kit à [34,90 €](https://touteslesbox.fr/cadeau/kit-doutils-de-jardinage/) au détail |
| Sac en cuir italien | [First Lady Firenze](https://italianmoda.com/storefronts/firstladyfirenze) : 10,60 à 84,79 $, mais refuse l'envoi direct au client. Autres : prix sur demande |
| Bols chantants | Aucun prix de gros exploitable |
| Sac de voyage en cuir d'Inde | [160 $ en gros](https://www.faire.com/product/p_xe7m9kqb7w) ou prix caché |

**Non couvert faute de recherches** : vélo, animaux, organisation de la maison, balcon. Les coffrets multi-pièces n'ont été vus que pour le jardin.

## 6. Sites refusés
Un essai chacun, aucun contournement : destockplus.com, italianmoda.com, alibaba.com et apronhub (lecture de page) ; aw-dropship.eu, bigbuy.eu, api.printful.com, globizindustri.fr, ancientwisdom.biz, ikea.com, action.com, thomann.de, hofman-animalcare.com, orientbazar.fr. La recherche a aussi refusé naturabuy.fr.

## 7. Suite conseillée
1. **Ne pas refaire une recherche ouverte de ce type.** Sans comptes revendeurs, les bons prix européens restent cachés.
2. Avec le SIRET : ouvrir AW Dropship et Globiz, exporter les prix, puis garder seulement 18 € HT ou moins revendu 89,90 € ou plus. C'est le seul couloir qui tient avec 15 % de retours.

**Moyens** : 25 recherches lancées sur 25 (dont une refusée). facebook.com jamais ouvert. Aucun achat, message ni inscription.
