# 6. Fournisseur et commandes (26/12/2026)

BROUILLON. Rien n'est commandé, envoyé ni installé. Toutes les sources ont été relevées le 26/12/2026.
**Étiquettes.** « Lu » = page de liste AliExpress ouverte ici. « Extrait » = lu par le moteur de recherche, pas la page entière (sites bloqués ici) : à relire avant de payer. Texte de loi et État = Officiel. DSers et AliExpress = leur propre aide.

**L'essentiel**
1. DSers (l'appli qui passe la commande chez AliExpress) suffit en gratuit pour démarrer. Compter sur **50 commandes par mois**, pas plus.
2. Le duo part en **un seul exemplaire** si on oublie de régler la quantité sur 2 dans DSers. À tester avant d'ouvrir.
3. Un vendeur de secours ne se branche **pas** en automatique : autre annonce = papiers, photos et notice à revérifier.
4. Le recyclage est **sans doute à ta charge** par défaut. Un numéro du vendeur ne suffit que si Ecologic le confirme par écrit.

---

## 1. DSers pas à pas

### Ce que donne le gratuit
| Point | Ce qui est écrit | Source |
|---|---|---|
| Prix | 0 € (offre « Basic ») ; offre au-dessus : 19,90 $ par mois | [Fiche Shopify](https://apps.shopify.com/dsers), extrait |
| Boutiques et produits | 3 boutiques, 3 000 produits | [Aide DSers](https://help.dsers.com/dsers-plans-and-billing-a-complete-overview/), extrait |
| Commandes | **50 par mois** selon une [page d'aide](https://www.dsers.com/help/what-is-dsers-a-quick-overview-for-beginners/) ; « sans limite » selon la [fiche Shopify](https://apps.shopify.com/dsers). **Contradictoire : retenir 50** et lire le chiffre dans le compte | Extraits |
| Prix et stock mis à jour tout seuls | Réservé au payant selon l'[aide](https://help.dsers.com/dsers-plans-and-billing-a-complete-overview/), mais un [article DSers](https://www.dsers.com/blog/dsers-settings-guide-with-comparison-sheets-free-vs-paid-plans/) dit le contraire. **Contrôler le prix à la main avant chaque paiement** | Extraits |

### Installer
1. Dans Shopify, installer « DSers » depuis l'App Store. Vérifier dans DSers : **Settings > Application Management > Sales channel**, état « Connected » ([aide](https://help.dsers.com/binding-get-started-in-3-minutes-connect-dsers-to-shopify-store-2/), extrait).
2. Relier le compte AliExpress : **Settings > Application Management > AliExpress > Add Accounts**, puis « Authorize » ([DSers](https://www.dsers.com/blog/how-to-connect-your-store-and-aliexpress-account-to-dsers/), extrait).
3. **Import List** : coller `https://www.aliexpress.com/item/1005011801009700.html`.
4. Garder une seule variante : **verte, « Ships from » = Poland**. Supprimer les autres couleurs et tout départ Chine. Marquer 69,90 €.
5. Envoyer vers Shopify (« Push »). Option « brouillon » : **non confirmée**. Contrôler tout de suite dans Shopify que le produit est en « Draft ».
   - Si la fiche existe déjà dans la boutique, ne pas la réimporter : la relier dans **My Products > Mapping**.
   - Le titre et le texte du vendeur parlent de douleur : ne rien en garder.

### Forcer le départ Pologne
6. **My Products > Mapping > Advanced Mapping** : choisir Poland dans « Ships From », puis ajouter la destination France avec « + » ([aide](https://help.dsers.com/advanced-mapping-route-orders-to-the-right-supplier-by-country), extrait). Si la Pologne manque, DSers ne change pas tout seul de pays : tant mieux, **ne jamais mettre la Chine en remplacement**.
7. **Settings > Supplier Setting > Shipping > « Add Global shipping method based on product »** : le masseur, France, la livraison gratuite affichée ([aide](https://help.dsers.com/set-shipping-method-for-specific-products/), extrait).
8. Dans Shopify : zone de livraison = France seule au départ.

### Régler le duo
9. Créer le duo comme **fiche séparée** à 124,90 €.
10. **Mapping > Bundle** (ou BOGO) : même masseur vert de Pologne, **Quantity = 2**. Par défaut, c'est 1 ([aide](https://help.dsers.com/bogo-bundle-mapping-sell-more-with-product-combinations/), extrait).
    - Présent dans l'offre gratuite : **non confirmé**. Sinon, pour chaque duo, commander 2 pièces à la main sur AliExpress et coller le numéro de suivi dans Shopify.
    - Le stock d'un lot réglé sur 2 ne se met pas à jour seul (même page).

### Régler le Trio (ajouté le 26/12)
Même réglage que le Duo, sur la formule « Le Trio » du masseur : même masseur vert de Pologne, **Quantity = 3**. Sans ce réglage, le client paie 164,80 € et reçoit un seul masseur.
- À avancer par vente : 3 × 30,70 € = **92,10 €** (tes notes). La règle « 2 masseurs avancés au plus » du plan petit budget ne permet donc pas de Trio : prévoir cette somme, sinon cacher l'offre.
- Avant d'ouvrir, vérifier dans DSers sur une commande d'essai non payée : unité = 1, Duo = 2, Trio = 3.
- Le 1er février : supprimer la formule Le Trio, ou la passer à 209,70 €.

### Message automatique au vendeur
11. **Settings > Order Settings** : DSers n'envoie rien si on ne règle rien ([aide](https://help.dsers.com/how-to-sync-messages-to-suppliers-in-dsers/), extrait). Coller :
> Dropshipping order. Ship from Poland only. Please put no price, no invoice and no flyers in the parcel. Keep the CE marking, the manufacturer label and the French manual. If quantity is 2, please send both units together.

### Chaque jour
12. Vérifier l'adresse et le paiement reçu dans Shopify.
13. Ouvrir l'annonce : départ Pologne, stock, prix. **Prix de référence : 30,70 €** ([relu le 26/12](https://www.aliexpress.com/w/wholesale-4D-neck-massager-bionic-hand-kneading-green.html?shipFromCountry=PL), Lu). Au-dessus de 33 € (seuil que je propose), s'arrêter et refaire le calcul.
14. DSers : **Place Order**, puis payer sur AliExpress ([aide](https://help.dsers.com/fulfilling-customer-orders-how-to-place-pay-for-supplier-orders/), extrait). Tu avances l'argent.
15. Le suivi remonte seul vers Shopify, avec cinq synchronisations par jour selon l'aide DSers ([aide](https://help.dsers.com/order-status-automatic-syncing-introduction-for-shopify/), extrait). Rien après 3 jours : écrire au vendeur.

**Essai avant d'ouvrir, dans cet ordre :** 1) un seul masseur livré chez toi, testé 7 jours ; 2) si tout est bon, un duo, pour voir s'il arrive bien deux appareils, en un ou deux colis. Le duo d'essai ajoute environ 61,40 € (2 × 30,70 €, supposé), prévus seulement dans le budget conseillé de `5-budget.md`. Avec 600 €, vérifier au moins « quantité 2 » sur l'écran de paiement AliExpress, puis quitter sans payer.

---

## 2. Vendeurs, départ Pologne
Prix **affichés** pour la France, pas des devis. Livraison gratuite et « sans frais d'importation » affichées pour tous. Lu le 26/12 : [liste 1](https://www.aliexpress.com/w/wholesale-4D-neck-massager-bionic-hand-kneading-green.html?shipFromCountry=PL), [liste 2](https://www.aliexpress.com/w/wholesale-shiatsu-neck-massager-cordless.html?shipFromCountry=PL). Marges : `finance.py`, taxes comprises, 10 % de retours, sans Acre, avant pub.

| | Annonce | Prix | Vendus | Note | Marge unité / duo |
|---|---|---|---|---|---|
| **Principal** | [NexLiving 1005011801009700](https://www.aliexpress.com/item/1005011801009700.html) | 30,70 € | 1 000+ | 4,8 | 20,07 / 31,69 € |
| **Secours 1** | [1005012916229984](https://www.aliexpress.com/item/1005012916229984.html) | 32,63 € | 598 | 4,7 | 18,14 / 27,83 € |
| **Secours 2** | [1005012452372187](https://www.aliexpress.com/item/1005012452372187.html) | 30,34 € | 121 | 4,7 | 20,43 / 32,41 € |
| Piste 3 | [« N7 », 1005012711602996](https://www.aliexpress.com/item/1005012711602996.html), vue sur la [liste N7](https://www.aliexpress.com/w/wholesale-N7-neck-shoulder-massager.html?shipFromCountry=PL) | 35,52 € | 12 | inconnue | 15,25 / 22,05 € |

**Même masseur ? Non prouvé.** Les images AliExpress sont bloquées ici, je ne les ai pas vues. D'après les titres, les deux secours imitent des doigts qui pétrissent. **Regarder les photos avant de les retenir** : vert, quatre bras, deux mains, deux boutons autour de la prise. Sinon, ce n'est pas un secours.
- Les deux secours utilisent en partie **les mêmes fichiers photo** : peut-être le même vendeur ou la même usine. Une panne de stock ou de papiers peut donc toucher les deux.
- La notice visible sur `../boutique/img/client-boite.jpg` porte « N7 ». D'où la piste 3, malgré peu de ventes.
- Inconnu pour les trois : nom du vendeur, délai exact, remplacement en cas de panne, CE, notice, numéros de recyclage, personnalisation. Achat à l'unité : prix affiché pour une pièce.
- L'annonce 1005013164444785 (31,63 €) reste **éliminée** : pas de CE.

**Alibaba et grossistes français : non cherchés ici**, la mission porte sur l'envoi à l'unité depuis l'Europe. Pas de grosse commande ni de logo : le vendre sous ta marque peut faire de toi le « fabricant » ([règlement 2023/988, art. 13](https://eur-lex.europa.eu/eli/reg/2023/988/oj?locale=fr), Officiel, extrait).

**Règle de bascule :** préparer secours 1 maintenant (message 4B). Ne l'activer dans DSers qu'après papiers reçus, un appareil testé, photos et fiche refaites.

---

## 3. Quand ça se passe mal

### Adresse de retour
- **Ton adresse en France**, ou une adresse professionnelle, affichée avant l'achat. Jamais la Pologne ni la Chine pour le client.
- **Moins cher si ça passe :** pour un article « Retour gratuit », AliExpress fournit une étiquette GLS pour la France. Il faut : demande dans les 15 jours après réception, appareil **non utilisé**, emballage d'origine, étiquette prise sous 5 jours après accord, **une seule fois par commande** ([aide AliExpress](https://service.aliexpress.com/page/knowledge?pageId=37&category=1000038344&knowledge=1060254660&language=fr), extrait). Vérifier le badge « Retour gratuit » sur l'annonce NexLiving : **non vu ici**. Ne pas la promettre au client.

### Qui fait quoi, qui paie
| Cas | Ce que tu dois au client | Ce que tu fais côté AliExpress | Qui paie |
|---|---|---|---|
| **Rupture** | Le prévenir le jour même : attendre ou être remboursé. Jamais un autre modèle sans son accord. Commande annulée : remboursée sous 14 jours ([L216-7](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000044139707/)) | Annuler, mettre la fiche en rupture dans Shopify | Toi, puis AliExpress te rembourse si tu avais payé |
| **Colis en retard ou perdu** | C'est **toi** le responsable, pas le transporteur ([DGCCRF](https://www.economie.gouv.fr/dgccrf/les-fiches-pratiques/e-commerce-les-regles-entre-professionnels-et-consommateurs)). S'il est « livré » mais non reçu, c'est à toi de le prouver ([économie.gouv](https://www.economie.gouv.fr/particuliers/mes-droits-conso/bien-consommer/livraison-quels-sont-vos-droits)) | Ouvrir un litige : au plus tard 15 jours après la fin de la commande, **un seul par commande** ([AliExpress](https://www.aliexpress.com/p/buyerprotection/index.html)) | Toi d'abord. Récupérable si le litige est gagné |
| **Panne** | Garantie légale de 2 ans : réparer ou remplacer **sous 30 jours, sans frais** ([Légifrance](https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006069565/LEGISCTA000032221271/)) | Vidéo du défaut, litige tout de suite s'il reste du temps | Toi, port retour compris. **Après la fenêtre AliExpress, tout reste à ta charge** : 30,70 € le remplacement |
| **Changement d'avis** | 14 jours. Rembourser tout, livraison standard comprise, sous 14 jours ; tu peux attendre l'appareil ou la preuve d'envoi ([Légifrance](https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006069565/LEGISCTA000032221365/)) | Demander l'étiquette le jour même si l'appareil n'a pas servi | Retour payé par le client **si c'est écrit avant l'achat**, sinon par toi |

(Tous : Officiel ou AliExpress, extraits.)

**Mon choix :** changement d'avis = retour payé par le client ; défaut, erreur ou casse = retour payé par toi. Montant du port retour : inconnu.
**Le piège :** le client a 14 jours pour prévenir, **puis** du temps pour renvoyer. La fenêtre AliExpress peut être finie. Ne pas compter sur elle dans les calculs.
**Batterie gonflée, brûlante ou qui sent :** ne pas la faire renvoyer par la poste. Demander une photo, rembourser ou remplacer, **arrêter les ventes** et prévenir le vendeur et le responsable européen.

### Six réponses prêtes (remplacer les crochets)

**1. « Où est mon colis ? »**
> Bonjour [Prénom], merci pour votre message. Votre commande [n°] a été expédiée le [date]. Voici son suivi : [lien]. La livraison était annoncée pour le [date]. Le dernier passage indiqué est : [étape], le [date]. Si le suivi n'a pas bougé d'ici le [date], je contacte le transporteur et je vous réécris le jour même. Bonne journée, [Signature], TurtleZen

**2. Colis perdu, ou indiqué « livré » mais non reçu**
> Bonjour [Prénom], je suis désolé, ce n'est pas normal. C'est à nous de régler ce problème avec le transporteur, pas à vous. Pouvez-vous me confirmer votre adresse, et me dire si un voisin ou un point relais a pu le recevoir ? Vous pouvez choisir : un nouvel envoi sans frais, ou le remboursement complet. Si vous préférez le remboursement, il sera lancé au plus tard le [date]. [Signature], TurtleZen

**3. Rupture de stock**
> Bonjour [Prénom], je préfère vous le dire tout de suite : le masseur commandé le [date] n'est plus disponible chez notre fournisseur. Vous avez le choix : attendre le nouveau stock, prévu le [date confirmée, ou « date encore inconnue »], ou être remboursé de [montant] €. Sans réponse de votre part avant le [date], je vous rembourse. Toutes mes excuses pour ce contretemps. [Signature], TurtleZen

**4. Appareil en panne**
> Bonjour [Prénom], je suis désolé que votre masseur ne fonctionne pas. Merci de ne plus l'utiliser. Pouvez-vous m'envoyer une photo de l'étiquette et une courte vidéo du problème ? Votre appareil est couvert par la garantie légale de conformité pendant 2 ans. Nous le réparons ou le remplaçons sans frais, au plus tard 30 jours après votre demande. Si un retour est nécessaire, il est à notre charge : attendez mes instructions avant d'envoyer quoi que ce soit. [Signature], TurtleZen

**5. Le client change d'avis** (seulement si les frais de retour étaient annoncés avant l'achat)
> Bonjour [Prénom], votre demande du [date] pour la commande [n°] est bien enregistrée. Vous avez 14 jours à partir d'aujourd'hui pour renvoyer le masseur, avec ses accessoires, à : [adresse de retour en France]. Comme indiqué avant l'achat, les frais de retour sont à votre charge. Gardez la preuve d'envoi. Je vous rembourse [montant] €, livraison standard comprise, dans les 14 jours suivant votre demande, ou dès que je reçois l'appareil ou votre preuve d'envoi. [Signature], TurtleZen

**6. Trop chaud, odeur ou batterie qui gonfle : répondre en premier**
> Bonjour [Prénom], arrêtez tout de suite d'utiliser et de charger l'appareil. S'il est froid et que vous pouvez le faire sans danger, éloignez-le de ce qui peut brûler. Ne l'ouvrez pas et ne le renvoyez pas par la poste. En cas de fumée ou de feu, éloignez-vous et appelez le 18 ou le 112. Si vous êtes blessé, contactez un médecin ou le 15. Dites-moi ce qui s'est passé et envoyez une photo si c'est sans danger. Nous prenons en charge le remplacement ou le remboursement, à votre choix. [Signature], TurtleZen

---

## 4. Colis et notice

| Sujet | Ce que la loi demande | Source (Officiel, extraits) |
|---|---|---|
| Colis sans prix ni pub | **Aucun texte trouvé qui l'exige.** C'est un choix commercial, à obtenir du vendeur par écrit | - |
| Facture | **Obligatoire en vente à distance, même à un particulier.** C'est la tienne, à 69,90 ou 124,90 €, par e-mail. Celle d'AliExpress ne la remplace pas | [service-public](https://entreprendre.service-public.gouv.fr/vosdroits/F23208) |
| Notice | **En français, y compris pour un produit importé** | [DGCCRF](https://www.economie.gouv.fr/dgccrf/les-fiches-pratiques/lemploi-de-la-langue-francaise), [réponse ministérielle](https://www.assemblee-nationale.fr/dyn/14/questions/QANR5L14QE7610.pdf) |
| Étiquette | Nom et adresse du responsable européen sur l'appareil, la boîte, le colis ou un document joint. **« Colis neutre » ne veut pas dire les retirer** | [Règlement 2019/1020, art. 4](https://eur-lex.europa.eu/legal-content/FR/TXT/?uri=CELEX%3A32019R1020) |
| Sécurité | Le revendeur vérifie que le fabricant a mis référence, coordonnées et consignes | [Règlement 2023/988, art. 12](https://eur-lex.europa.eu/eli/reg/2023/988/oj?locale=fr) |

La notice vue sur la photo est en anglais (`../boutique/img/client-boite.jpg`). **Exiger une version papier en français.** Un PDF envoyé par e-mail est un bon complément ; je n'ai pas de source officielle disant qu'il suffit pour cet appareil. Pas de notice en français = pas d'ouverture.

### 4A. À envoyer à NexLiving (par toi, deux messages dans la messagerie)
Le PDF CE n'est pas redemandé.

> Hello, thank you for the document you sent. I plan to sell your green neck and shoulder massager (item 1005011801009700) in France, one parcel per customer, shipped from Poland. Before I order a sample, please confirm:
> 1. All my orders will ship from your Poland stock, never from China. How many green units are in stock?
> 2. No price, no invoice and no advertising in the parcel. Please keep the CE marking and the manufacturer and EU responsible person labels.
> 3. A printed French user manual is in every box. If not, can you add one? Please send me the file.
> 4. If a customer orders 2 units, do they ship together in one parcel?
> 5. What is the exact model number on the device, the box and the manual? Is it N7?
> 6. After how many minutes does it switch off automatically?
> 7. Please send the battery test report. From 18 February 2027, will the battery be user-removable (EU 2023/1542, article 11)?
> Thank you.

> Hello, a few more points, please:
> 1. If a unit is faulty or broken, do you send a free replacement? For how many months? Who pays the return?
> 2. What is the return address in Europe? Is "Free return" available on this item, even if the box was opened?
> 3. Will you tell me before the price changes or the stock runs out?
> 4. Please send your French EPR numbers (IDU), or the producer's: electronics (EEE), batteries, and packaging. Which company name are they registered under? Do they cover this exact item when I resell it on my own website?
> 5. Do you own the product photos? May I use them on my website and in ads in France?
> Thank you.

### 4B. À envoyer aux vendeurs de secours
> Hello, I am looking for a supplier for this massager, one parcel per customer, shipped from Poland to France. Please send: a real photo of the green version, the box and the label; the exact model number and manufacturer; the EU declaration of conformity and battery test report for this model; the French manual; your French EPR numbers (electronics, batteries, packaging); your current stock in Poland; and your policy for faulty units. No price, invoice or advertising in the parcel. I will order one sample first. Thank you.

---

## 5. Numéros de recyclage

Un **IDU** est le numéro que l'ADEME (agence publique) donne à celui qui finance le recyclage. « EPR » est le mot anglais. **Un numéro par filière**, ici trois : appareils électriques, batteries, emballages ([ADEME](https://filieres-rep.ademe.fr/en/identifiant-unique), Officiel, extrait).

**Qui paie ?**
- **Par défaut, sans doute toi.** La loi vise notamment celui qui est établi en France et y met sur le marché un appareil venant d'un autre pays de l'UE ou d'ailleurs, même à distance ([R543-174, point c](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000042962321), repris par l'[ADEME](https://filieres-rep.ademe.fr/en/filieres-REP/filiere-EEE), Officiel, extraits). C'est **ma lecture** : aucun texte trouvé ne nomme la vente sans stock depuis la Pologne, et la version en vigueur aujourd'hui reste à relire sur Légifrance.
- **Le vendeur étranger**, quand **lui** vend directement aux ménages en France (même article, point d). Sur ta boutique, le client t'achète à toi. Ses numéros AliExpress ne couvrent donc pas forcément tes ventes.
- **Un autre producteur déjà inscrit** peut avoir payé pour ce produit. Dans ce cas, tu obtiens ses numéros et tu les donnes au client qui les demande ([L541-10-10](https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006074220/LEGISCTA000041554940/), Officiel, extrait).

**Coût si c'est toi, appareils :** minimum 200 € HT par an chez Ecologic en 2026 ([barème](https://www.ecologic-france.com/images/medias/document/28556/Ecologic-Bareme-EEE-Menager-2026-FR-VF.pdf), organisme agréé, extrait), soit 240 € TTC. Batteries et emballages : voir `../test-budget-noms.md`.

**À faire**
1. Demander au vendeur les trois numéros et le nom de la société inscrite (message 4A).
2. Vérifier gratuitement chaque numéro : bon nom, bonne filière, [recherche ADEME](https://filieres-rep.ademe.fr/en/recherche-producteurs).
3. Envoyer ce message à Ecologic, par leur site. Poser la même question à un organisme pour les batteries et à un autre pour les emballages :
> Bonjour, je prépare une boutique en ligne en France, en micro-entreprise. Je vendrai à des particuliers un masseur électrique à batterie. J'achète chaque appareil à un vendeur AliExpress, qui l'expédie depuis la Pologne directement à mon client. Je n'ai pas de stock et je n'appose pas ma marque. Suis-je le « producteur » au sens de l'article R543-174 ? Si le vendeur ou le fabricant a déjà un IDU pour ces appareils, ses déclarations peuvent-elles couvrir mes ventes, et quelle preuve dois-je garder ? Sinon, quel serait mon coût total la première année pour moins de 100 appareils ? Merci de votre réponse écrite.
4. **Ne pas recopier les numéros du vendeur comme s'ils étaient les tiens.** Avec accord écrit, indiquer à quel producteur ils appartiennent.

---

## Avant la première vente
- [ ] Réponses écrites du vendeur : Pologne, colis neutre, notice en français, pannes, recyclage.
- [ ] Masseur de test reçu de Pologne et validé 7 jours ; étiquette et modèle identiques aux papiers.
- [ ] Quantité 2 contrôlée pour le duo.
- [ ] Adresse et frais de retour affichés avant l'achat.
- [ ] Facture envoyée automatiquement au client.
- [ ] Réponse écrite sur le recyclage, ou inscription faite.
- [ ] Argent disponible pour avancer 30,70 € par vente et 61,40 € par duo.
