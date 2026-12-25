# Contre-expertise : duo broderie diamant d'après photo, 2 toiles 50 x 70 cm, 101,90 € (25/12/2026)

## Verdict
**Non. 9/10 annoncé, 7/10 au plus, dont 6 points sous réserve. Et la marge est négative avec la bonne TVA : -1,71 € après 25 € de pub.** Ne pas lancer.

« Rouvert » = page lue par moi. « Extrait » = vu dans un résultat de recherche, page non ouverte. « Rapport » = lu par la session `d8-cadeaux-perso.md`, pas revérifié.

**Limite importante.** Le réseau de cette session bloque PrintKK, Diamond Faction, Figured'Art, BOFiP et Amazon. Une tentative chacun, rien contourné. La bibliothèque Google Ads n'a pas été tentée ensuite. Seule la liste Alibaba a été rouverte (lue avec un outil qui se présente comme un navigateur). Un blocage chez moi ne prouve pas qu'un point est faux : ces points restent, sous réserve.

## Les 10 points

| # | Avant | Après | Pourquoi |
|---|---|---|---|
| 1. Boutique n° 1 | 1 | 1, sous réserve | Rapport : 223 avis datés. Des [extraits](https://diamond-faction.com/en/products/kit-diamond-painting-personnalise) montrent 258 puis 305 avis sur le kit photo : cohérent |
| 2. Boutique n° 2 | 1 | 1, sous réserve | Rapport : 195 avis, dont 113 en français. [Extrait](https://figuredart.com/products/broderie-diamant-personnalisee-realisation-graphique-gratuite) : 340 avis sur la même fiche |
| 3. Avis récents | 1 | 1, sous réserve | Ils portent sur la toile photo seule, toutes tailles. Aucun ne prouve le 50 x 70 ni le lot de deux |
| 4. Pub | 1 | 1, sous réserve | Rapport : pub Google du 25/03 au 24/12/2026. Pas rouverte |
| 5. Demande en hausse | 1 | **0** | Voir « La hausse » |
| 6. Alibaba | 1 | 1, **rouvert** | [Liste](https://www.alibaba.com/wholesale/custom-photo-diamond-painting.html) : Pujiang Xincai 4,9, 1,50 à 3 $, dès 1 ; Shenzhen Yingsa 4,9, 2,50 $, dès 2. **Taille non dite : ces prix ne valent pas pour du 50 x 70** |
| 7. Port | 1 | 1, sous réserve | Extrait : [0,50 kg, 57 x 10 x 5](https://www.printkk.com/product/info/diy-diamond-painting-five-seven). Port France : rapport. Un seul colis pour deux toiles : pas prouvé |
| 8. Marge | 1 | **0** | Voir « La marge ». Raté dans les deux modes « Chine » |
| 9. Règles | 1 | 1, sous réserve | Textes officiels lus par le rapport. Aucun papier de fournisseur vu |
| 10. Raison d'acheter | 0 | 0 | Pire que prévu : l'aperçu validé avant paiement existe déjà chez Brodeuses.com |

## La marge

**La bonne TVA est `chine_tva_vente` : sur le prix payé par le client.**
- Avec IOSS (guichet de TVA des colis de 150 € ou moins), la TVA est encaissée sur la vente, donc sur son prix.
- Sans IOSS, la base est celle de la vente. Si la valeur déclarée est différente, par exemple le prix fournisseur, **c'est le vendeur qui doit la TVA**. Officiel, Extrait : [BOFiP du 04/03/2026](https://bofip.impots.gouv.fr/bofip/14482-PGP.html/identifiant=BOI-RES-TVA-000184-20260304).
- La TVA sur le prix d'achat vaut pour un lot importé pour ton stock ([règles](d8-couts-reels.md)), pas pour un colis envoyé de Chine au client.
- PrintKK [ajoute la TVA au paiement](https://www.printkk.com/help/billing-taxes/1777869928189001732) avec son propre IOSS (Extrait). Sa base n'est pas dite : s'il taxe son prix et non le tien, le risque est pour toi.
- Pas confirmé : l'effet d'un IOSS à ton nom sur ta franchise de TVA. À demander par écrit aux impôts.

**Deux corrections au rapport.** Il comptait 1 $ = 0,87 € ; `parametres.json` dit maintenant 0,935 € (BCE). Et les 2 € de frais entrent dans la base de TVA. Donc achat 15,48 $ = 14,47 €, port 16,73 $ = 15,64 €, soit **30,12 € hors taxes**.

Prix de vente 101,90 €, 10 % de retours sauf mention, `finance.py` :

| Mode | Valable ici ? | Avant pub | Pub 25 € | Pub 35 € | Port +50 %, pub 25 € | Retours 15 %, pub 25 € | Les trois ensemble (pub 35 €) |
|---|---|---|---|---|---|---|---|
| **TVA sur prix de vente** | **Oui** | 23,29 € | **-1,71 €** | -11,71 € | -9,53 € | -6,18 € | **-24,00 €** |
| TVA sur achat | Non | 33,25 € | 8,25 € | -1,75 € | -1,13 € | 3,78 € | -15,60 € |
| Taxes comprises | Seulement avec un devis écrit | 45,28 € | 20,28 € | 10,28 € | 12,45 € | 15,81 € | -2,01 € |
| Entrepôt UE | Non, objet fait à la commande | 42,38 € | 17,38 € | 7,38 € | 9,56 € | 12,91 € | -4,91 € |

- Livré, taxes comprises : 52,10 €, soit **x1,96**. Le x2 est raté aussi.
- Il faudrait vendre **121,33 €** pour garder 10 € après 25 € de pub.
- Si les deux toiles partent en deux colis, les 5 € de droit et frais peuvent doubler : -6,71 € après 25 €.
- Test du cours : à 1 $ = 0,88 €, +0,06 € seulement en TVA sur vente. Le cours ne change pas la réponse.
- Lot de 5 duos importé chez toi (`devis.py`, port Xinting 67,90 €, droit de 4,7 % supposé) : 51,04 € rendu, **-0,65 €** après 25 €. Et chaque toile dépend de la photo du client.

**Prix PrintKK :** dollars, probablement. Un kit, sans doute le 40 x 50, est annoncé 4,42 $ dans un article du blog PrintKK (Extrait, lien exact non relevé) ; l'autre session lisait 3,89 € sur la page française, soit un cours de 0,88. TVA et droit non compris. 7,74 $ est un prix par toile, en 50 x 70 (Rapport) ; le port est 8,46 $ + 8,27 $ : la deuxième toile ne profite presque d'aucune remise.

## La hausse
- Chez Figured'Art, la broderie photo passe de 58 à 195 avis, **x3,4**. La peinture photo de la même boutique passe de 137 à 491, **x3,6** (Rapport). Deux produits, presque la même hausse : cela ressemble à un effet de la boutique ou de sa collecte d'avis. C'est ma déduction, pas une preuve.
- Chez Diamond Faction, 32 vers 223 : ni la date de création de la fiche, ni celle de l'appli d'avis n'ont pu être lues. **Cause inconnue**, donc demande en hausse non prouvée.
- Aucune courbe Google Trends lue.
- Contrôle des avis : une mention « Verified » apparaît chez Diamond Faction (Extrait), sans méthode trouvée. Aucune page Trustpilot de cette boutique trouvée. Un vendeur doit pourtant dire s'il contrôle ses avis ([DGCCRF](https://www.economie.gouv.fr/particuliers/mes-droits-conso/bien-consommer/peut-faire-confiance-aux-avis-en-ligne), Officiel, Extrait). Rien ne prouve qu'ils sont faux.

## Les prix, le vrai tueur

| Vendeur | Une toile photo 50 x 70 | Deux |
|---|---|---|
| [GuoPi, Amazon.fr](https://www.amazon.fr/diamond-painting-50x70/s?k=diamond+painting+50x70) (Extrait) | 26,99 €, 4,4/5, 1 206 notes, livraison gratuite | **53,98 €** |
| UM UPMALL, Amazon.fr (Extrait) | 30,99 € | 61,98 € |
| DPDP, Amazon.fr (Extrait) | 32,99 € + 3,49 € de livraison | environ 66 à 73 € |
| [Brodeuses.com](https://www.brodeuses.com/products/idee-cadeau-kit-de-diamond-painting-personnalise-d-apres-photo) (Extrait) | dès 38,90 €, 50 x 70 proposé, prix de cette taille non lu | non lu |
| Diamond Faction (Rapport) | 57,90 € | 104,22 € avec son code |
| Temu | des fiches photo 50 x 70 existent, prix non lu | non lu |

- Les 1 206 notes d'Amazon peuvent mélanger plusieurs tailles.
- Figured'Art commence à 28,90 € (Extrait). Un avis ne dit pas quelle taille a été payée : **le prix réellement payé pour un 50 x 70 n'est pas prouvé**.
- **Personne ne prouve la vente d'un lot de deux à 101,90 €.** Une remise « 2 kits » est une offre, pas une vente. Aucun lot photo de deux toiles trouvé en recherche.
- Brodeuses.com fait valider la conversion avant paiement et annonce « satisfait ou remboursé » (Extrait). Notre seule différence envisagée existe donc déjà.

## Rétractation, retours, délai, papiers
- **Rétractation :** pas de reprise d'un objet nettement personnalisé (Officiel, [article L221-28](https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000053303407), Extrait). Il faut l'annoncer avant l'achat. Les juges lisent cette exception strictement ; une toile faite d'après la photo du client semble y entrer (mon avis).
- **Retours :** un défaut reste à ta charge. 29 avis sur 223 à 3 étoiles ou moins, soit 13 % (Rapport) : le cas à 15 % est réaliste. Les fiches Amazon ont les mêmes plaintes, visages sombres et couleurs fausses (Extrait).
- **Délai :** 6 à 10 jours de fabrication (Rapport) + [10 à 15 jours ouvrés](https://www.printkk.com/help/shipping-fulfillment/1777869927400472580) (Extrait), soit 3 à 4 semaines. Le Nouvel An chinois peut allonger ce délai.
- **Papiers :** faisables, mais aucun rapport phtalates ou cadmium vu, ni fabricant nommé. Emballages : 110 € par an minimum ([Citeo](https://ecd-bo.citeo.com/ecd2/medias/citeo/public/fr/guide-du-tarif-des-emballages-menagers-2026.pdf), lu par `d8-couts-reels.md`), absents du calcul.

## Pourquoi 9 d'un côté et 3 de l'autre
- **3/10 trop bas sur la demande :** cette session n'avait pas lu les fiches des boutiques. Elle a mis 0 faute de preuve, pas parce que c'était faux. Elle étudiait aussi un autre lot : 40 x 50, 79,90 à 84,90 €.
- **9/10 trop haut sur la marge :** mauvaise base de TVA et ancien cours du dollar.
- **Je tranche :** demande pour la toile seule plausible (7/10 sous réserve), marge perdante. La session à 3/10 avait raison sur l'argent. Une bonne note ne compense pas une perte à chaque vente.

## Risque numéro un et test
**Risque :** perdre de l'argent sur chaque vente, sans pouvoir monter le prix, car Amazon vend deux toiles à 53,98 €.

**Prix maximum à obtenir pour le duo livré en France : 18,40 € hors taxes, ou 40,40 € toutes taxes comprises** (TVA comptée sur 101,90 €). Aujourd'hui : 30,12 € et 52,10 €. Il manque 11,70 €. Pour tenir à 35 € de pub et 15 % de retours en gardant 10 € : 3,94 € hors taxes, irréaliste.

**Test le moins cher, 0 € :** demander à deux vendeurs Alibaba un devis écrit pour deux toiles photo 50 x 70 dans un seul colis vers la France, avec la valeur déclarée, le numéro IOSS utilisé et qui paie TVA et droit. Au-dessus de 40,40 € tout compris : on arrête, sans échantillon ni boutique. En dessous, il restera à prouver que quelqu'un paie 101,90 €.

20 recherches utilisées. Aucun achat, message ou commit.
