# Quelle façon de vendre donne les premières ventes en 30 jours ?

Recherche du 24/12/2026, 25 recherches. **Limite importante : aucune page n'a été lue en entier.** Les deux sites essayés (Vinted, Superads) étaient bloqués par le réseau ; tout le reste vient des extraits du moteur de recherche. Même un lien « Officiel » est donc à rouvrir avant de décider.

**Mise à jour du 24/12 au soir.** Les parties « Le plan à 600 € », « Calendrier », « Règles d'arrêt » et « Décision au jour 30 » ci-dessous (240 € de pub, 215 € de réserve) sont **remplacées** par `docs/DECISION-VANDER.md` et `docs/LANCEMENT-7-JOURS.md` : les frais obligatoires d'environ 270 € n'y étaient pas comptés.

Étiquettes : **Officiel** (État, UE, règle de la plateforme) · **Tes notes** (devis et chiffres du projet) · **Pas vérifié** (blogs, vendeurs d'outils, chiffres sans méthode) · **Mon calcul** · **Mon avis**.

## La réponse

**Garder Vander. Vidéos gratuites tous les jours, plus vente directe autour de toi des ensembles que tu as en main. Pub Meta (Facebook et Instagram) : 0 € au départ, 90 € maximum ensuite.**

- La pub achète des visites tout de suite : c'est la voie la plus sûre pour avoir **une première vente**. Ce n'est pas la plus sûre pour **gagner de l'argent**.
- Au coût moyen trouvé, une vente par pub coûte à peu près toute la marge de Vander. Le test sert à savoir si tes vidéos font mieux que la moyenne. Si non, on arrête.
- Les vidéos et la vente directe ne coûtent presque rien par vente : c'est là que la marge reste.
- La demande française pour Vander n'est toujours pas prouvée (tes notes, `janvier-2027.md`). C'est donc un test, pas un pari sûr.

## Les trois choses qui changent les calculs

### 1. Les retours mangent la marge

Repères trouvés, tous **Pas vérifié** : environ 24 % de retours tous produits en France (Fevad citée par d'autres), 30 % dans la mode en ligne ([LSA](https://www.lsa-conso.fr/e-commerce-les-retours-gratuits-en-sursis,439161)). D'autres études vont de 19 % ([Wisepim](https://wisepim.com/fr/ecommerce-return-rate-statistics), données américaines) à 46 %.

**Mon calcul**, avec tes chiffres (37,23 € avant pub, 62,60 € de coût livré), refait avec `systeme/finance.py`. Une commande retournée coûte environ 68 € si la pièce n'est pas revendue : 62,60 € de produit, 2,40 € de frais de paiement et 3 € de réserve casse.

| Retours | Reste moyen par commande, avant pub |
|---|---|
| 0 % | 37 € |
| 10 % | ≈ 27 € |
| 20 % | ≈ 16 € |
| 30 % | ≈ 6 € |

C'est le cas défavorable : un ensemble revenu en bon état peut être revendu. Mais la règle « pub à 30 € maximum » est trop large. **Reste sous 21 €** (seuil à 15 % de retours, `simulation-600.md`). Le guide des tailles en centimètres est obligatoire avant la pub.

### 2. Un risque de TVA à vérifier avant la première vente

- La franchise de TVA (tu ne factures pas de TVA) **ne dispense pas de la TVA à l'importation** : [Officiel, BOFiP](https://bofip.impots.gouv.fr/bofip/1079-PGP.html/identifiant=BOI-TVA-DECLA-40-10-20-20260701) (extrait).
- Pour le dropshipping sans guichet IOSS (guichet européen de TVA pour les colis jusqu'à 150 €), si la valeur déclarée en douane n'est pas celle payée par ton client, c'est le vendeur, donc toi, qui devient redevable : [Officiel, BOFiP](https://bofip.impots.gouv.fr/bofip/14482-PGP.html/identifiant=BOI-RES-TVA-000184-20260304) (extrait).
- Ton fournisseur livre « taxes payées », mais sans doute sur son prix (≈ 44 €), pas sur 119,99 €. **Mon calcul** : jusqu'à environ 11 € de TVA en plus par ensemble (20 € moins 9 €). Il resterait 26 € au lieu de 37 €, avant retours.
- À faire : demander au fournisseur quelle valeur il déclare et sous quel régime, puis poser la question par écrit au service des impôts des entreprises. Je ne tranche pas ce point.

Droits de douane : 3 € par catégorie d'article dans les colis de 150 € ou moins depuis le 1er juillet 2026 ([Officiel, info.gouv](https://www.info.gouv.fr/actualite/taxe-sur-les-petits-colis-ce-qui-change)), et des frais de traitement de 2 € depuis le 1er novembre 2026 ([Officiel, Douane](https://www.douane.gouv.fr/petits-colis-ce-qui-change-pour-vos-achats-en-ligne)). Un ensemble gilet + haut + pantalon peut compter 3 catégories, donc 15 € (9 € de droits et 6 € de traitement). Fais écrire que les 23 $ de port les comprennent.

### 3. Le Nouvel An chinois tombe pendant le test

Il est le 6 février 2027 (tes notes). Les usines ferment autour de cette date. Un échantillon parti le 28 décembre arrive vers le 11 au 18 janvier (10 à 15 jours ouvrés). La fenêtre est courte. **Demande aujourd'hui la date du dernier envoi et celle de la reprise.** Pas de pub si le colis du client ne peut pas partir.

## Les chiffres de base

| Donnée | Chiffre | Origine |
|---|---|---|
| Coût d'une vente sur Meta, France, tous secteurs | ≈ 34,90 € en moyenne sur 12 mois ; 17,68 € en janvier 2026, 51,62 € en mai | Pas vérifié, [Superads](https://www.superads.ai/facebook-ads-costs/cost-per-purchase/france) |
| Coût d'une vente sur Meta, vêtements, monde | 36,76 $ | Pas vérifié, [Influee](https://influee.co/fr/blog/average-cpa-facebook-ads) |
| Coût d'une vente sur Meta, monde | 38,99 $ ; 15,06 $ pour 1 000 affichages | Pas vérifié, [Triple Whale](https://www.triplewhale.com/blog/facebook-ads-benchmarks) |
| **Coût d'une vente, mode homme, France** | **Rien trouvé** | — |
| Visiteurs qui achètent, mode | 1,53 % en mai 2026 (IRP Commerce) | Pas vérifié, cité dans des extraits ([Blend Commerce](https://blendcommerce.com/blogs/shopify/ecommerce-conversion-rate-benchmarks-2026) et autres) |
| Visiteurs qui achètent, Shopify | 1,4 % en moyenne (Littledata) | Pas vérifié, ancien |
| Nouveaux visiteurs qui achètent | 1,7 % | Pas vérifié, [Contentsquare](https://contentsquare.com/fr-fr/blog/taux-conversion-ecommerce/) |
| Panier moyen en France, 2e trimestre 2026 | 59,70 € | Fevad (fédération du secteur) via [Ecommerce Nation](https://www.ecommerce-nation.fr/ecommerce-france-t2-2026-fevad-panier-moyen/) |

Ton panier est donc **deux fois plus cher que le panier moyen** : attends-toi plutôt à 1 visiteur acheteur sur 100, ou moins, au début (mon avis).

**Mon calcul pour 240 € de pub** : environ 7 ventes à 35 € l'une, 3 à 4 ventes si une vente te coûte le double (fréquent pour une boutique sans avis, mon avis).

## Comparaison des façons de vendre

Classement selon **la chance d'avoir une vente en 30 jours, pour toi, avec 600 €**. Les chances sont **mon avis**, pas une statistique. Les délais comptent à partir du SIRET reçu et de la boutique ouverte.

| Rang | Façon de vendre | Coût de départ | Première vente | Difficulté | Chance en 30 jours |
|---|---|---|---|---|---|
| 1 | Dropshipping Chine + pub Meta | 200 à 400 € | 3 à 14 jours de pub | Moyenne | Bonne, mais souvent sans bénéfice |
| 2 | Vente directe et locale (2 ensembles en main) | 65 € l'ensemble | 1 à 14 jours après réception | Facile, il faut oser | Bonne, petit volume |
| 3 | Dropshipping + vidéos gratuites | 65 € (échantillon) | 2 à 8 semaines, très variable | Moyenne, régularité | Moyenne |
| 4 | Créateurs payés à la commission | 65 € par ensemble offert | 4 à 7 semaines | Moyenne | Moyenne à faible |
| 5 | Stock court en France + TikTok Shop | 300 à 600 € | 2 à 6 semaines | Moyenne | Moyenne, à faire au mois 2 |
| 6 | Vinted Pro, Leboncoin | Stock | 1 à 3 semaines | Facile | Moyenne pour du pas cher, faible à 119,99 € |
| 7 | Marchés | Carte 30 €, place, stock | Le jour même | Physique | Bonne avec du stock à 10-30 €, mauvaise pour Vander |
| 8 | Google Shopping gratuit | 0 € | 1 à 3 mois | Facile | Faible |
| 9 | Entrepôt européen | 70 à 120 € par mois | 2 à 6 semaines | Moyenne | Faible (produits banals) |
| 10 | Amazon, Cdiscount | ≈ 40 € HT par mois + stock | 3 à 8 semaines | Difficile | Faible |
| 11 | Impression à la demande, Etsy | 0 à 50 € | 1 à 3 mois | Il faut un vrai style | Faible |
| 12 | Précommande | 0 € | Inconnu | Difficile sans public | Très faible |

### 1. Dropshipping Chine + pub Meta

- **Échec** : pub plus chère que la marge, vidéos moyennes, livraison longue, retours, aucun avis client.
- **Règles** : tu es le vendeur, tu dois livrer à la date annoncée et informer sur le droit de changer d'avis. Amende possible jusqu'à 3 000 € pour une personne si l'information manque ([Officiel, DGCCRF](https://www.economie.gouv.fr/dgccrf/Publications/Vie-pratique/Fiches-pratiques/le-dropshipping)). Sans date annoncée : 30 jours maximum.
- **Rétractation** : 14 jours, remboursement sous 14 jours. Depuis le 19 juin 2026, le site doit offrir une **fonction de rétractation en ligne** gratuite ([Bpifrance](https://bpifrance-creation.fr/encyclopedie/droit-retractation-ligne-delais-conditions-regles-applicables), [CCI Paris](https://www.entreprises.cci-paris-idf.fr/actualites/e-commerce-et-droit-de-retractation-une-nouvelle-obligation-pour-les-professionnels)). **À vérifier sur Vander avant d'ouvrir.**

### 2. Vente directe et locale

- Tu montres les ensembles à 20 personnes, tu les fais essayer, tu vends en main propre. Aucune pub : tu gardes environ 37 €, et tu apprends ce que les gens pensent du prix, de la matière et de la taille.
- **Échec** : ne pas oser demander, vendre à prix cassé par gentillesse.
- **Règles** : micro-entreprise ouverte, vente déclarée.

### 3. Vidéos gratuites TikTok et Reels

- Aucun chiffre fiable « tant de vidéos = une vente ». Un vendeur raconte 15 000 vues et 10 commandes en un jour, après environ deux mois d'attente ([forum Shopify](https://community.shopify.com/t/no-paid-ads/639772), Pas vérifié). C'est moins d'une commande pour 1 000 vues, et c'est un bon cas.
- **Échec** : arrêter après 5 vidéos, ou plafonner à quelques centaines de vues.

### 4. Créateurs à la commission

- Un ensemble offert, puis une commission par vente avec un code promo à son nom. Avec 10 € de commission et le code de 10 %, il te reste environ 18 à 20 € (mon calcul).
- **Échec** : les bons créateurs demandent un paiement fixe ; le colis met 2 à 3 semaines, puis il faut attendre la vidéo.
- **Règles** : mention « Publicité » ou « Collaboration commerciale » ; contrat écrit au-delà de 1 000 € ([Officiel, economie.gouv.fr](https://economie.gouv.fr/influenceurs-quels-sont-mes-devoirs), déjà dans `PLAN-CASH.md`).

### 5. Stock court en France et TikTok Shop

- Le fournisseur ne baisse presque pas son prix : ≈ 50 $ l'ensemble de 20 à 200 pièces (tes notes). Le stock achète de la vitesse, pas de la marge. 600 € = 9 ensembles, en 3 ou 4 tailles : trop peu, et tout l'argent est bloqué.
- TikTok Shop France : SIRET exigé, inscription gratuite, commission de 9 %, ou 4 % pendant 60 jours pour les nouveaux ([Ecommerce Nation](https://www.ecommerce-nation.fr/?p=125237), [Speed-ecom](https://speed-ecom.eu/blog/tiktok-shop-france-2026-guide-complet-vendre/), Pas vérifié). Un seul guide parle d'un SIRET actif depuis 30 jours.
- Envoi sous 2 à 3 jours ouvrés selon les blogs : impossible depuis la Chine. Je n'ai pas trouvé la règle officielle française.
- **Décision** : au mois 2, seulement avec les tailles qui se sont déjà vendues.

### 6. Vinted Pro, Leboncoin

- Vinted Pro : pas de commission vendeur selon les guides ; compte Pro obligatoire pour un professionnel ([Officiel, Vinted](https://vinted.fr/pro-guide), extrait). Dropshipping : sources contradictoires, [FashionUnited](https://fashionunited.fr/actualite/business/vinted-quand-le-dropshipping-brouille-la-promesse-de-la-circularite/2026020640667) dit qu'il n'est pas interdit, d'autres disent que si. **N'y mets que ce que tu as chez toi.**
- Leboncoin Pro sans abonnement : 14 % en mode via le paiement sécurisé ([Margeo](https://margeoapp.com/blog/frais-leboncoin-2026-vendeur-particulier-pro), Pas vérifié). Environ 17 € sur un ensemble : il reste 21 €.
- **Échec** : on y cherche des petits prix. À 62,60 € de coût livré, vendre Vander 70 € fait perdre de l'argent après cotisations.

### 7. Marchés

- Carte de commerçant ambulant à 30 €, valable 4 ans ; pas nécessaire si tu vends seulement dans ta commune ([CCI Paris](https://www.entreprises.cci-paris-idf.fr/fiches-pratiques/qui-doit-demander-une-carte-de-commercant-ambulant), [Abby](https://abby.fr/guide/micro-entreprise/carte-commercant-ambulant)). Il faut aussi l'accord de la mairie. À Paris : 4,80 € HT par mètre et par jour pour les abonnés, sur les marchés découverts ([Officiel, paris.fr](https://www.paris.fr/pages/exercer-sur-les-marches-alimentaires-3508)).
- **Échec** : pas assez de stock, météo, attente d'une place. Un ensemble à 119,99 € n'est pas un achat de marché (mon avis).

### 8. Google Shopping gratuit

- Fiches gratuites ouvertes en France, sans garantie d'être affiché ([Officiel, Google](https://support.google.com/merchants/answer/9826670/?hl=fr)). À brancher parce que c'est gratuit, sans en attendre de ventes en janvier : peu de gens cherchent « ensemble réversible homme » (mon avis).

### 9. Entrepôt européen

- BigBuy : 69 à 120 € par mois et environ 90 € d'entrée ; marges nettes de 10 à 20 % ; avis récents durs sur le service client ([Trendtrack](https://www.trendtrack.io/fr/blog-post/avis-bigbuy-est-ce-une-option-fiable-pour-votre-site-de-dropshipping), [Copyfy](https://www.copyfy.io/blog/avis-bigbuy), Pas vérifié).
- **Échec** : tout le monde vend les mêmes produits, l'abonnement court même sans vente. Livraison rapide, mais rien à raconter.

### 10. Amazon, Cdiscount

- Amazon : 0,99 € HT par article vendu ou 39 € HT par mois, plus 8 à 15 % ([La Fabrique du Net](https://www.lafabriquedunet.fr/creation-site-ecommerce/articles/pourquoi-vendre-produits-marketplace-cdiscount/), Pas vérifié). Le nom d'un autre fournisseur sur le colis ou la facture est interdit : risque de suspension ([forum officiel des vendeurs](https://sellercentral-europe.amazon.com/seller-forums/discussions/t/f16c7a0f-5bfe-43ac-807e-59a5e5fbbc9c)).
- Cdiscount : 39,99 € HT par mois, plus 5 à 20 % ([La Fabrique du Net](https://www.lafabriquedunet.fr/logiciel/cdiscount-marketplace), Pas vérifié).
- **Échec** : guerre des prix, aucun avis au départ. À 15 % de commission, il reste environ 20 € par ensemble, avant toute pub.

### 11. Impression à la demande, Etsy

- Etsy interdit la revente et le dropshipping, sauf exceptions ([Officiel, Etsy](https://www.etsy.com/fr/legal/sellers/)). **Vander et le canapé pour chat n'y ont pas leur place.** L'impression de tes propres dessins semble acceptée (Pas vérifié).
- T-shirt : environ 10 $ d'achat et 4 $ de port (Pas vérifié). Vendu 25 €, il reste à peu près 7 à 9 € : trop peu pour payer une pub.

### 12. Précommande

- Il faut annoncer une date de livraison et la tenir ([Shopify](https://www.shopify.com/fr/blog/precommande)). Sans public ni avis, personne ne paie d'avance une marque inconnue (mon avis). En cas de retard, tu rembourses tout.

## Témoignages : ce qu'ils valent

- « Karim », 26 ans : mois 1, 450 € de ventes, 200 € de pub, **50 € de perte** ; mois 3, 620 € de bénéfice ([Business or Not](https://www.businessornot.fr/creation-entreprise/karim-26-ans-gagne-4200-euros-mois-dropshipping-300-euros-depart)). Un seul cas, non prouvé.
- Un formateur, qui a intérêt à vendre du rêve, donne lui-même entre -200 et +200 € net pour les mois 1 à 3 ([I. Kamara](https://ibrahimkamara.com/blog/combien-rapporte-boutique-dropshipping)).
- Aucune statistique sérieuse trouvée sur les débutants français. Les « 50 à 60 % de réussite » des blogs n'ont pas de méthode : à ignorer.
- **À retenir** : même ceux qui vendent la méthode annoncent un premier mois proche de zéro. Le but des 30 jours est d'apprendre, pas de gagner un salaire.

## Le plan à 600 € (remplacé, gardé pour mémoire)

| Poste | Montant |
|---|---|
| Ouverture : forfait à 1 € et domaine | 15 € |
| 2 ensembles 3 pièces : vidéos, essayages, puis vente directe | 130 € |
| Pub Meta, en 3 étapes | 240 € maximum |
| **Réserve bloquée** : payer le fournisseur avant de recevoir l'argent du client, rembourser un client, frais oubliés | 215 € |
| **Total** | **600 €** |

Perte maximale sans aucune vente : 385 €, avec 2 ensembles encore à vendre.

**Changement par rapport au plan du 18/12** (400 € de pub, 120 € de réserve) : moins de pub, plus de réserve. Raison : une commande retournée coûte environ 65 €, un remboursement 120 €, et la TVA à l'importation peut enlever 11 € par ensemble.

### Avant de payer la moindre pub

1. SIRET reçu, paiement testé, mentions légales complètes, fonction de rétractation en ligne présente.
2. Réponses écrites du fournisseur : dates de fermeture, droits et TVA compris, valeur déclarée, tailles en centimètres.
3. Ensemble reçu, essayé, lavé une fois. S'il est décevant : **on arrête Vander, sans pub.**
4. Au moins 10 vidéos gratuites publiées. Les 3 meilleures deviennent les pubs.

### Calendrier

- **Semaine 1** : questions au fournisseur, commande des 2 ensembles, une publication par jour avec les photos.
- **Semaines 2 et 3** : réception, tournage de 10 à 15 vidéos, ensembles montrés à 20 personnes.
- **Semaines 3 et 4** : pub, 20 € par jour, France, hommes, ensembles 3 pièces seulement.
- **Jour 30** : décision.

Si le fournisseur ne peut plus expédier fin janvier, on garde les vidéos et la vente directe, et **la pub attend la reprise**.

### Règles d'arrêt (remplacées)

| Moment | On continue si | Sinon |
|---|---|---|
| 60 € de pub | Au moins 2 ajouts au panier | Pause, nouvelles vidéos ou fiche corrigée |
| Une vidéo à 45 € | Au moins 1 vente | On coupe cette vidéo |
| 90 € de pub | Au moins 1 vente | **Arrêt de la pub.** Si une vente coûtait vraiment 30 €, il n'y aurait que 5 % de chances d'être à zéro |
| 150 € de pub | Au moins 6 ventes (25 € l'une) | **Arrêt de la pub** |
| 240 € de pub | Au moins 10 ventes (24 € l'une) | **Arrêt**, retour au gratuit |
| 10 premières commandes livrées | 2 retours au plus | Pub en pause, tailles et photos corrigées |
| 20 vidéos gratuites | Une à plus de 1 000 vues, ou une vente | On change d'angle, pas de rythme |
| À tout moment | Au moins 215 € en réserve, hors avance fournisseur en cours | Plus aucune dépense |

Si la TVA à l'importation est confirmée à ta charge, le plafond passe de 25 à **15 € par vente**, ou le prix doit monter.

### Décision au jour 30 (remplacée)

- **0 à 2 ventes** : on arrête d'investir dans Vander. La réserve sert au produit suivant.
- **3 à 9 ventes** : ça intéresse, mais ce n'est pas rentable en pub. Vidéos, vente directe et 2 créateurs. Pas un euro de pub en plus.
- **10 ventes ou plus, à 25 € ou moins de pub par vente** : on continue avec l'argent gagné, on stocke 3 à 5 ensembles dans les tailles vendues, on ouvre TikTok Shop.

## Ce que je n'ai pas pu vérifier

- Le coût d'une vente pour la **mode homme en France** : aucun chiffre trouvé.
- Le contenu complet des pages citées, y compris officielles.
- La TVA à l'importation dans ton cas précis (franchise de TVA, colis « taxes payées », valeur déclarée).
- Les règles officielles de TikTok Shop France : délai d'envoi, ancienneté du SIRET, commission mode (un guide dit 6 %, les autres 9 %).
- La position exacte de Vinted sur le dropshipping et le tarif officiel de Leboncoin Pro.
- Le taux de retour réel de la mode en France en 2026.
- Les témoignages : aucun n'a de preuve de ventes. Aucun retour d'expérience trouvé sur un vêtement homme à 120 €.
- La fermeture de ton fournisseur, et si l'échantillon a déjà été commandé.
