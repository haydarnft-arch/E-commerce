# Plan C : vestes personnalisées avec TeamPrinted (29/12/2026)

> **ROUVERT le 01/01/2027 par l'utilisateur** (voir la dernière partie). Il l'avait abandonné le 29/12/2026 : Aucune veste trouvée ne lui plaît à un prix qui laisse une marge. Fichiers retirés de `creations/vestes/`, encore dans l'historique git (commit 5089261).

**Verdict : NON avec Jul, Dragon Ball, logos de clubs et de marques. À TESTER avec des dessins à nous et le texte du client.** Rien n'est construit.

## Fournisseur (TeamPrinted, Pologne), pages lues le 29/12/2026
- Coupe-vent Roly dès 26,58 € TVA comprise, tailles S à XXL et enfant : https://www.teamprinted.eu/product/custom-windbreaker/
- Marquage lu dans les données de cette page : grand dos 3,00 €, poitrine 0 à 0,70 €, 2e emplacement 1,15 €. Total estimé : 31,43 €. À confirmer au panier.
- Pas de minimum. Fabrication 5 à 7 jours ouvrés + 2 à 5 jours de port ; clubs inscrits jusqu'à -40 % : https://www.teamprinted.eu/help/
- La fiche produit annonce d'autres délais (3 à 5 ou 7 à 10 jours ouvrés). « Delivery costs are included in the order price » : https://www.teamprinted.eu/regulamin/ . Port vers la France à confirmer.
- Commandes transmissibles par programme (API), pensée pour les clubs : https://www.teamprinted.eu/developers/ . Aucun lien Shopify trouvé. L'exemple ne montre pas d'adresse de livraison.
- Le client doit cocher « I confirm I have the rights to print this image ».
- Non trouvé : remise pour un revendeur, colis sans leur marque, qualité réelle, coloris exacts.

## Concurrent : Quartier Thailande
- Coupe-vent 79,95 €, barré 110 € : https://quartierthailande.com/products/windbreaker-v2-mint . Les 301 avis viennent d'un groupe de produits (écrit sur la page).
- Trustpilot 4,1/5, 38 avis (extrait de recherche) : https://www.trustpilot.com/review/quartierthailande.com
- TikTok : 7 558 j'aime, 1 018 enregistrements, 695 partages en 2 jours (captures de l'utilisateur). Intérêt, pas preuve de ventes.

## Marge (`systeme/finance.py`, achat 31,43 € TVA comprise, 5 % de retours)
```
== prix 69.90 achat 31.43 port 0
Reste avant pub : 22,41 €
Ventes ÷ pub à dépasser : 3.12
  pub à 15 € par vente → 7,41 €
  pub à 30 € par vente → -7,59 €
  pub à 45 € par vente → -22,59 €
== prix 79.95 achat 31.43 port 0
Reste avant pub : 30,58 €
Ventes ÷ pub à dépasser : 2.61
  pub à 15 € par vente → 15,58 €
  pub à 30 € par vente → 0,58 €
  pub à 45 € par vente → -14,42 €
== prix 79.95 achat 31.43 port 8
Reste avant pub : 22,58 €
Ventes ÷ pub à dépasser : 3.54
  pub à 15 € par vente → 7,58 €
  pub à 30 € par vente → -7,42 €
  pub à 45 € par vente → -22,42 €
== prix 89.90 achat 31.43 port 8
Reste avant pub : 30,67 €
Ventes ÷ pub à dépasser : 2.93
  pub à 15 € par vente → 15,67 €
  pub à 30 € par vente → 0,67 €
  pub à 45 € par vente → -14,33 €
```
Port 0 € = lecture optimiste des conditions ; 8 € = hypothèse.

## Droits
- Vendre sous une marque contrefaite : jusqu'à 4 ans de prison et 400 000 € d'amende (art. L716-9) ; œuvre copiée : 3 ans et 300 000 € (art. L335-2). Montants lus en extraits, à relire sur Légifrance.
- Meta interdit la promotion de contrefaçons : https://transparency.meta.com/fr-fr/policies/community-standards/intellectual-property/
- Mowgli : texte de Kipling dans le domaine public (Wikisource), dessins Disney protégés.

## Avant de construire
1. Réponse de TeamPrinted : revente, prix, port France, colis neutre.
2. Une veste test commandée, lavée, filmée.
3. Demande sur les dessins originaux : non prouvée.

## Choix de l'utilisateur (29/12/2026)
Six articles : 1 Musai Ubora, 2 haut zippé, 3 softshell (premium, 99,99 €), 4 coupe-vent et 6 legging (têtes d'affiche), 5 t-shirt technique.
Il voulait les mêmes logos que Quartier Thailande (Jul, Yamaha, Audi, OM, fédérations...). Refusé par Claude : contrefaçon, aucun droit obtenu.

Reste avant pub, port offert (optimiste), 5 % de retours, marquage dos et poitrine sauf legging nu. Seul le prix de l'article 3 vient de l'utilisateur ; 79,95 € est celui du concurrent, les autres sont des hypothèses.
| Article | Vente | Achat TTC | Reste |
|---|---|---|---|
| 1 Musai | 49,99 € | 32,53 € | 5,12 € |
| 2 Haut zippé | 59,99 € | 24,77 € | 21,01 € |
| 3 Nebraska **Kids, tailles 4 à 16 ans** | 99,99 € | 73,18 € | 5,13 € |
| 3 bis Softshell adulte S à 3XL, 46,90 € nu | 99,99 € | 51,75 € | 26,56 € |
| 4 Coupe-vent | 79,95 € | 31,43 € | 30,58 € |
| 5 T-shirt technique | 34,99 € | 15,13 € | 10,32 € |
| 6 Legging | 59,99 € | 27,92 € | 17,86 € |
Marquage des articles 1 et 2 supposé au même tarif que le coupe-vent (4,85 €).
Softshell adulte : https://www.teamprinted.eu/product/softshell-z-wasnym-nadrukiem/

## Suite du 29/12/2026 : vraie veste et 4 faces
- Prix vus par l'utilisateur : nom + numéro au dos 28,18 €, un seul petit logo 26,58 €. Impression possible : devant, dos, deux manches. Largeur maximale devant : 285 mm.
- Dos + devant + 2 manches : 30,03 à 33,03 € estimés (à confirmer au panier). Reste avant pub à 79,95 €, port offert, 5 % de retours : 28,98 à 31,98 €.
- Dessins rejetés par l'utilisateur : premiers Maroc, Palestine et Scooter. Gardés : Algérie, Quartier, Ronin. Dix nouveaux à valider.
- Photos de veste de TeamPrinted dans la maquette : demander leur accord avant de les mettre en boutique.

## Personnalisateur v4 (29/12/2026)
- 102 motifs en 6 familles, réglables face par face (motif, couleur, taille, position, rotation, 2 textes, 5 écritures, image du client).
- Sources des motifs : game-icons.net (CC BY 3.0 : vente permise, citer les auteurs), Fluent Emoji (MIT), le reste dessiné ici.
- Refusés : logo de l'équipage de Luffy et Super Saiyan (droits). Remplacés par Équipage, Capitaine, Aura, kanjis.
- Jeunes et TikTok : 13,5 millions de publications #Anime et #Manga par les jeunes adultes sur l'année, monde entier (rapport TikTok 2026, vu en extrait seulement). Aucune source trouvée sur « Mowgli » ni sur les motifs de flocage préférés.
- À faire : si un client envoie son image, vérifier les droits avant impression.

## Ce que TeamPrinted permet vraiment (lu dans leur page le 29/12/2026)
Source : https://www.teamprinted.eu/product/custom-windbreaker/ (fournisseur)
- Règle : ne proposer que leurs modèles. Une seule écriture, couleur du texte automatique (blanc sur noir, marine, bleu, rouge, vert ; noir sur rose, jaune), pas de taille, rotation ni arrondi.
- Dos : texte + grand motif 0 € ; grand motif seul 3,00 € ; nom + numéro 1,60 € ; texte 0 € ; 2 lignes 2,50 € ; numéro 1,20 €.
- Devant : 9 modèles, 0 € sauf « nom et motif côté cœur » et « initiales, numéro, motif » à 0,70 €. Manches : motif, ou texte + motif, 0 €.
- Chaque face en plus de la première : 1,15 €. Largeur maximale : 285 mm devant et dos, 90 mm manches.
- Le motif est une image envoyée : sa couleur est libre.
- Astuce : au dos, choisir « texte + grand motif » (0 €) plutôt que « grand motif » seul (3 €).

## Fiche produit Shopify (29/12/2026)
- Thème non publié 217416827270, copie du thème en ligne. Sections : `veste-portant` (choix), `veste-portee` (photos), `veste-details` (questions), modèle `product.veste`. Tout se règle dans l'éditeur : une couleur ou un flocage = un bloc.
- Images de vestes et photos portées faites par IA d'après les photos du fournisseur : à remplacer par des photos de la vraie veste test avant toute pub. L'intérieur gris de la veste ouverte est à confirmer.
- « Rien 100 Rien » : titre d'un album de Jul (Pas vérifié). Hors pub tant que la marque n'est pas vérifiée.
- La commande porte en clair : dos, texte, côté cœur, image envoyée. Elle est à recopier à la main chez TeamPrinted.
- Non testé : ajout au panier sur la vraie boutique (adresse non accessible d'ici). Testé sur une copie locale de la page.

## Symboles de pays et cité 2 (29/12/2026)
- Goût de l'utilisateur : pas de drapeaux en couleur, pas de vert. Flocage d'une seule couleur (blanc, ou noir sur rose et jaune).
- Scripts : `outils/pays.py`, `outils/cite2.py`, `outils/lettres2.py`. Un motif sans image noire est noirci par la page.
- Origine : tête d'éléphant de game-icons.net (licence CC BY 3.0, auteur à citer dans les mentions légales avant de vendre), aigle albanais de flag-icons (MIT), cartes Natural Earth (domaine public). Le reste est dessiné par nos scripts.

## Logos des maillots « Thaïlande » (29/12/2026, Pas vérifié : résumés de recherche, pages non ouvertes)
- Marques citées : Yamaha, KTM, TMAX (moto), Chang, Bank of Palestine ; faits par des marques comme Cadenza ou 90 Minute.
- Le Temps parle de contrefaçon dans son titre : https://www.letemps.ch/societe/styles/maillot-foot-thailandais-contrefacon-estivale
- Pas importés sur la fiche. Pour un essai privé, l'onglet « Mon logo » affiche n'importe quelle image sur la veste.
- Trident de Werenoi : aucune source trouvée sur le dessin ni sur les droits. Trident mis en ligne = dessin à nous, sans son nom.
- 3 singes : image ElevenLabs (674 crédits), `outils/singes.py`.

## Démontage de Quartier Thailande (29/12/2026, page lue + captures de l'utilisateur)
- Source : https://quartierthailande.com/products/windbreaker-v2-black . Coupe-vent 79,95 €, barré 110 €, 4 couleurs (noir, crème, menthe, rose), tailles XS à XL.
- Personnalisation en 5 étapes : écusson poitrine (obligatoire), sponsor, nom, numéro (3 chiffres) ou logo, 2e sponsor. En plus : code Spotify à 2,95 €.
- Applications vues dans le code : Product Personalizer (outil de personnalisation), Fast Bundle (remise : 2 articles 5 %, 3 et plus 10 %), Judge.me (avis), Crisp (messagerie), Kiwi Sizing (tailles), un outil d'alerte de stock.
- Autres leviers : carte à gratter « 5 % », livraison offerte, « Featured on » avec des noms d'artistes. Production 3 à 6 jours, livraison 7 à 10 jours annoncées.
- Avis : 301 affichés, mais la page écrit qu'ils viennent d'un groupe de produits, pas de cette veste. À ne pas imiter.
- Notre onglet « Thaïlande » (essai privé) : liste « Nom|fichier » dans le réglage `logos_test`, images hors du dépôt public.

## Remplacer la veste (29/12/2026) : Yoycol 3MPSDM02
Demande de l'utilisateur : une veste imprimée à la demande plus belle, proche de celle de Quartier Thaïlande (capuche à cordons, zips noirs, sans liseré blanc).
- **Choix à tester : Yoycol, veste coupe-vent à capuche**, 14,19 $ à l'unité, sans minimum, S à 5XL, 140 g/m², 100 % polyester, imprimée partout (la couleur de fond est donc libre) : https://www.yoycol.com/product_detail/3MPSDM02/All-Over-Print-Mens-Hooded-Zipper-Windproof-Jacket
- Différence vue sur photo : pas de couture sur la poitrine. Photos = images du fournisseur, qualité réelle inconnue.
- Port zone GB/DE/FR (calculateur du site, taille S) : 12,57 $ en 8 à 15 jours ouvrés, 16,85 $ en 5 à 8. Fabrication : 4 jours pour 90 % des commandes.
- TVA : Yoycol la facture et déclare le colis avec son numéro européen, https://www.yoycol.com/helpcenter/10/186 . Calculée sur le prix produit seul (page 179). Les droits et frais de douane 2026 n'y sont pas mentionnés : à demander.
- Reste avant pub à 79,95 €, port 10,94 €, 5 % de retours (`systeme/finance.py`) : 20,40 € (TVA sur le prix de vente, prudent), 28,47 € (TVA sur l'achat).
- Avis Yoycol : environ 4,4/5, 177 avis Trustpilot (extrait de recherche, Pas vérifié). Plaintes : délai, placement du motif, coutures.
- Écartés. Printful 615 : proche, mais 40,79 $ et envoyé de Chine. Printful 629 et bombers : États-Unis seulement. Printful 661 (Europe) : broderie poitrine seulement, pas de grand dos. TeamPrinted : aucune autre veste à capuche en toile. Source : https://api.printful.com/products
- Wordans : non retenu, photos et marquage du dos non vérifiés.
- À vérifier par une veste test noire : noir profond ou gris, couleur de l'intérieur, tailles, blanc du motif, lavage.

## Yoycol écarté, deuxième recherche (29/12/2026)
L'utilisateur trouve Yoycol bizarre (« la mise en disposition »). Recherche d'une vraie veste déjà teintée, puis marquée.
- **La plus belle : Elevate Dinlas 38329** (capuche à cordons, zips gris foncé sur la noire, doublée, XS à 3XL, noir et marine chez Wordans ; blanche à zips noirs vue en photo, disponibilité à confirmer) : https://en.wordans.fr/elevate-essentials-38329-dinlas-men-s-lightweight-jacket-538017
  - Nue, à l'unité : 36,70 € (tarif 1 à 7 pièces lu dans la page) ; 35,28 € dès 8 ; 27,23 € dès 288. Dépôt en Pologne. Marquage : devis gratuit sous 48 h.
  - Okavengo : 45,54 € HT l'unité, marquage en plus : https://www.okavengo.fr/objets-publicitaires/veste-legere-dinlas-pour-homme
  - Reste avant pub à 79,95 €, port 5 € (hypothèse), 5 % de retours : 20,31 € si le tout coûte 36,70 € ; 12,01 € à 45 €. Aucun service d'envoi à l'unité au client trouvé.
- **La plus simple : Tapstitch R00156**, 12,84 $ + 2,99 $ par face marquée (transfert DTF) : https://www.tapstitch.com/custom/1562506434174971904 . M à 2XL, 3 couleurs, 130 g/m². Plus fine, sans cordons de capuche, côtés ajourés ; seule la blanche est en photo.
  - Port France lu dans leur calculateur : 10,65 $ (7 à 9 jours) ; fabrication 1 à 3 jours ; envoi de Chine. Annonce « frais d'import à 0 $ », TVA française non précisée : https://www.tapstitch.com/help-center/notifications/detail/No-More-Import-Fees
  - Reste avant pub à 79,95 €, dos + poitrine : 18,04 € (TVA sur la vente) à 25,64 € (TVA sur l'achat).
- Écartés : Hoplix (marquage 15 x 15 cm seulement), PrintKK (imprimée partout, comme Yoycol), Malfini 538 (68,18 € l'unité).

Message à envoyer à Wordans (devis) et à TeamPrinted :
> Bonjour, je lance une boutique de vestes personnalisées. Pouvez-vous fournir la veste Elevate Dinlas homme (réf. 38329), noire, avec un marquage DTF dos 28 x 35 cm et un petit marquage poitrine 8 cm ? Merci de me donner : 1) le prix TTC tout compris pour 1, 10 et 50 pièces ; 2) si vous acceptez des commandes à l'unité, avec un motif différent à chaque fois ; 3) si vous envoyez directement à mon client en France, sans votre logo, et à quel prix ; 4) les délais ; 5) les couleurs en stock, dont la blanche ; 6) le prix d'une veste test. Merci.

## Réouverture (01/01/2027)
- L'utilisateur veut concurrencer Quartier Thailande avec un coupe-vent personnalisé (DTF) et des vidéos gratuites. Il cherche le fournisseur.
- Nouvelle piste : des vendeurs AliExpress qui annoncent la veste avec le logo du client. Prix lus par outil, à confirmer au panier, marquage peut-être en plus :
  - A : 15,49 $, 538 vendues, 4,8 : https://www.aliexpress.com/item/1005010271817554.html
  - B (vierge, la plus proche du style streetwear) : 29,99 $, 195 vendues, 4,8 : https://www.aliexpress.com/item/1005008335909026.html
  - C : 31,99 $, 481 vendues, 4,8 : https://www.aliexpress.com/item/1005009448792929.html
  - D : 18,65 $, 581 vendues, 4,9 : https://www.aliexpress.com/item/1005008735610505.html
- Hypothèse de coût : prix + 20 % de TVA + 6 € d'import, 5 % de retours, vente à 79,95 €. A : 23,38 €, X 3,42, 38,63 € avant pub. TeamPrinted reste à 31,43 €, 30,58 €.
- Les logos de marques, clubs et artistes restent refusés sans autorisation.
- Question ouverte : l'associé (flockwear78) peut-il floquer lui-même en DTF ? Alors une veste vierge suffit.

### Deuxième analyse de Quartier Thailande (01/01/2027, pages lues)
- Veste : capuche à cordons, couture horizontale sur la poitrine, zips noirs, poignets élastiques. Marquage : écusson et petit logo devant, nom et numéro au dos, sponsors en option.
- Boutique néerlandaise. Production 3 à 5 jours puis 7 à 10 jours de livraison, dans le monde entier : https://quartierthailande.com/pages/faq . Pas de remboursement sur le personnalisé. Fournisseur non indiqué. Hypothèse : usine de maillots qui imprime à l'unité.
- Les vendeurs AliExpress « your logo » ne suffisent pas pour ce niveau (coupes différentes). Veste AliExpress la plus proche de la coupe : 26,29 $, 889 vendues, https://www.aliexpress.com/item/1005007525269775.html (vierge).
- Piste retenue : usine de maillots et vestes de sport sur Alibaba, recherche par photo, minimum 1 pièce, 5 zones de marquage, envoi direct. Cible : 22,80 € livré et marqué (X 3,5 à 79,95 €) ; encore 32 € avant pub à 30 € livré.
- Flocage en France sur la veste à 26,29 $ : environ 50,50 € de coût (flocage 9 € et envoi 6 € supposés), 11,51 € avant pub. Trop juste à l'unité.

### Grossistes européens (01/01/2027, extraits de recherche)
- L'utilisateur ne croit pas trouver sur Alibaba. Autre voie : veste vierge achetée en France et floquée par l'associé (flockwear78), sans stock.
- Roly Angelo, capuche, unisexe : 18,24 € TTC l'unité (moins de 50 pièces), https://flashtextile.fr/produit/coupe-vent-a-capuche-unisexe . B&C à capuche : 35,65 €, https://www.tenuecomplete.com/90-coupe-vent . Photos non vues.
- Coût avec planche DTF A3 à 8 € (https://m8d.io/fr/imprimante-dtf/ , extrait), petit marquage 3 € et envoi 6 € (supposés), sans rémunérer l'associé, 5 % de retours, 79,95 € : Roly 35,24 € de coût, 26,77 € avant pub ; B&C 52,65 €, 9,36 €.
- Pistes : demander à l'associé ses fournisseurs ; acheter une veste Quartier Thailande pour lire l'étiquette et l'expéditeur.

### Plus d'associé : atelier qui imprime à l'unité et envoie au client (01/01/2027, extraits de recherche)
- **L'utilisateur n'a plus d'associé floqueur. Ne plus proposer cette voie.**
- RETIRÉ : Roly Angelo (60 g/m², fermeture et élastiques contrastés, https://roly.eu/fr/model_CB5088 ). Proche du style TeamPrinted que l'utilisateur trouve moche.
- **Service trouvé : Tunetoo (France).** Colis neutre, bon de livraison sans prix, commandes automatiques par Shopify ou API, production 3 à 7 jours ouvrés puis 24 à 72 h, port domicile affiché 4,99 € : https://www.tunetoo.com/print-on-demand-france.php et https://www.tunetoo.com/api-tunetoo-doc.php . Prix du grand dos et possibilité sur coupe-vent : non trouvés.
- Ses coupe-vents ne ressemblent pas à celui de Quartier Thailande : K616 et Sirocco (capuche cachée dans le col, dès 11,60 à 11,70 €), Stanley/Stella STJU819 rembourré (dès 39,40 €).
- À demander : peuvent-ils commander une autre veste chez leurs grossistes (ex. Elevate Dinlas 38329) et l'imprimer à l'unité ? Plafond : 35 € tout compris pour garder 27 €.
- Autres ateliers à contacter : imprime-ton-tshirt.fr (dropshipping, Marseille), tissus-print.com.
- Blocage : la session « Default » ne peut pas ouvrir ces sites ni voir leurs photos. L'environnement « E-commerce » a un accès réseau complet.

**Reprise dans une session « E-commerce » :** parcourir les catalogues (Tunetoo, Imprime-ton-tshirt, Tissus Print, grossistes, usines de maillots), regarder les photos, garder seulement les vestes qui ressemblent à `https://quartierthailande.com/products/windbreaker-v2-black` (capuche à cordons, couture poitrine, zips ton sur ton), imprimables à l'unité et envoyées au client, 35 € maximum.

### Recherche à 5 agents (01/01/2027) : photos regardées, prix lus, totaux calculés (pas de panier réel)
Base : 79,95 €, 5 % de retours, 1 $ = 0,935 €.
- **Yoycol 2MHPJR90, bomber délavé gris anthracite, DTF** : https://www.yoycol.com/product_detail/2MHPJR90/Mens-Fleece-Lined-Vintage-Wash-Zip-Hoodie-360GSM-DTF . 15,66 $ + dès 1,50 $ par emplacement + port 13,73 $. La photo montre 2 logos poitrine, 2 manches et le dos. Avec TVA 20 % et 3 € de douane (supposés) : 36,77 € en dos + 1 poitrine, 41,82 € en 5 emplacements. Une couleur, molleton, sans capuche.
- **Yoycol 2MJKJR29, sweat zippé à capuche délavé** : 18,60 $, 40,08 € en dos + poitrine.
- **Tapstitch RQ0019, veste football rétro** : 36 à 43 € ; **UT0298, veste à capuche** : 43 à 51 € (taxes : le site se contredit).
- PrintKK 9R3M5C, coupe-vent imprimé partout : 32,10 € en L ; même famille que le modèle rejeté.
- Écartés : Printful (environ 51 €), Printify, Gelato, Hoplix, PodPartner. Alibaba : captcha. AliExpress 1005013913018138 : belle mais vierge.
- Wordans BY151 (coupe-vent noir, belle, imprimée à l'unité) : https://www.wordans.fr/build-your-brand-by151-veste-eco-active-en-fibres-recyclees-516601 . 30,89 € + dos 15,13 € + poitrine 10,61 € + port 4,62 € = 61,25 €. Trop cher ; envoi en colis neutre non confirmé.
- B&C BC630 vierge 13,63 € : https://www.wordans.fr/b-c-bc630-coupe-vent-impermeable-662874 . Seulement avec un atelier qui imprime et expédie, non trouvé.
- **Choix proposé : bomber Yoycol 2MHPJR90.** Reste à confirmer : total au panier, taille du dos, une veste test. Accord de l'utilisateur attendu, rien commandé.

### Recherche mondiale de coupe-vent (01/01/2027) : choix PrintKK 9R3M5C
**Consigne de l'utilisateur : uniquement un coupe-vent personnalisable au même détail que Quartier Thailande. Il gère lui-même persona, angles, marketing et CRO. Bomber abandonné.**
- **Choix : https://www.printkk.com/product/info/mens-hooded-windbreaker** . Face-à-face des photos : capuche à cordons, zip central noir, poignets élastiques, ourlet droit comme Quartier Thailande. Différences : pas de couture horizontale, poches à rabat au lieu de zips noirs, intérieur et zones non imprimées blancs.
- Lu : 15,49 $ de XS à 6XL, sublimation sur toute la surface (nom, numéro, écusson, sponsors sans supplément affiché), aucun logo PrintKK dans le colis, défaut signalé sous 30 jours, pas de reprise si la taille ne va pas (https://www.printkk.com/policy/returns ). Livré en L : 32,10 € (TVA et douane estimées), 29,91 € avant pub à 79,95 €.
- Taille petit : tour de poitrine L 103 cm, XL 110,5 cm.
- Commande personnalisée : produit modèle sur Shopify, puis remplacer le dessin dans la commande et payer, à la main (https://www.printkk.com/help/products/1821347686071087132 ). API non lue.
- Conseil : crème, menthe, rose (zip noir comme eux) ; éviter le noir intégral tant qu'il n'est pas vu en vrai.
- Éliminés : TKNP (10 pièces), Meinhard Thaïlande (10 pièces), usines de Sialkot (10 à 50 pièces), HAMCO (34,99 $ à partir de 101 pièces), iqoniq Logan (28,95 € HT vierge). Pologne : impression dès 1 pièce (iShirt, Promostars 51002, 60,98 à 84,08 zł) mais envoi au client en France non trouvé.
- Reste : une veste test, pas commandée.
