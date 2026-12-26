# T4 – Fournisseurs avec stock en Europe (pas d'import, pas de douane) – 22/12/2026

Question : si on achète à un fournisseur qui expédie depuis un entrepôt dans l'UE, la marge tient-elle mieux ?
Formule donnée : reste = prix − 14,3 % − (prix fournisseur HT × 1,2) − transport FR (5–8 €) − 2 €.

## Verdict franc
1. **Oui, le calcul est bien meilleur pour un produit cher** : la TVA perdue porte sur le prix d'achat (ex. 6 € sur 30 €),
   pas sur le prix de vente (16,50 € sur 99 € avec la Chine). Plus de 5 € de douane par article.
2. **Mais je n'ai trouvé AUCUN nouveau produit « besoin du quotidien » qui passe** (reste ≥ 25 € + demande française prouvée
   en 2026). Les catalogues UE (BigBuy, vidaXL, Spocket) vendent surtout des produits banals que les géants vendent au même prix ;
   le reste ≥ 25 € n'apparaît que si on vend ≥ 60–80 € un produit acheté ≤ 15–25 € HT, et ces produits-là n'ont pas de preuve
   de demande en France (déjà vu aux tours 3 et 4).
3. Ce que ça change vraiment : les pistes déjà trouvées qui « passaient de justesse » en Chine passent largement depuis l'UE.
   Le problème n'est plus la marge, c'est la **preuve de demande**.

## Règles TVA (Officiel)
- Micro-entrepreneur en franchise : sous **10 000 € HT d'achats dans d'autres pays de l'UE par an**, le fournisseur facture
  **la TVA de son pays** et on ne peut pas la récupérer. Au-delà (ou sur option) : numéro de TVA intracommunautaire et
  TVA française à payer soi-même sur ces achats (« autoliquidation » = on déclare et on paie la TVA à la place du fournisseur).
  Sources : [impots.gouv.fr](https://www.impots.gouv.fr/professionnel/questions/je-suis-micro-entrepreneur-ou-la-tete-dune-micro-entreprise-ai-je-des),
  [service-public F21746](https://www.service-public.gouv.fr/entreprendre/vosdroits/F21746), [BOFIP](https://bofip.impots.gouv.fr/doctrine/pgp/1079-PGP) – Officiel.
  → Avec 600 € de budget, on reste sous 10 000 € au début, mais **à ≈ 300 commandes à 30 € d'achat, on dépasse** : à surveiller.
- Correction de la formule : le « × 1,2 » ne vaut que pour un fournisseur français. **Espagne (BigBuy) = 21 %**, Allemagne = 19 %,
  Pologne = 23 % (taux espagnol : [Stripe](https://stripe.com/fr/resources/more/how-to-invoice-a-client-in-spain-from-france), Pas vérifié ;
  règle générale UE : Officiel). Différence faible (≈ 0,30 € sur 30 €).
- Entrepôt UE d'un fournisseur chinois (CJ en Allemagne/Pologne) : la facture peut être sans TVA, avec TVA allemande ou polonaise.
  **À demander par écrit avant de commander** (Pas vérifié, aucune source claire).
- Info utile (Officiel) : quand on importe soi-même un stock, la TVA à l'import se calcule sur la **valeur en douane** (prix d'achat +
  transport jusqu'en France + droits), pas sur le prix de vente : [douane.gouv.fr](https://www.douane.gouv.fr/fiche/tva-limportation-les-essentiels).
  → Importer un petit stock (ex. 30–50 pièces) puis l'envoyer depuis la France donne le même avantage que l'entrepôt UE,
  souvent moins cher. À chiffrer avec un devis transport.

## Les plateformes (tout est « Pas vérifié » sauf mention : pages officielles bloquées en 403)
| Plateforme | Où | Coût d'accès | Délai France | Remarque |
|---|---|---|---|---|
| BigBuy | Valence (Espagne) | ≈ 69–120 €/mois + frais d'inscription selon les blogs ([Minea](https://www.minea.com/fr/fournisseur-dropshipping/meilleurs-fournisseurs-dropshipping/avis-bigbuy), [Trendtrack](https://www.trendtrack.io/fr/blog-post/avis-bigbuy-est-ce-une-option-fiable-pour-votre-site-de-dropshipping)) | 2–5 jours | TVA 21 %. Catalogue de marques connues : prix proches d'Amazon → petite marge. Abonnement = 1/6 du budget par mois. |
| Spocket | fournisseurs UE/US | 39,99 $ à 99,99 $/mois ([dodropshipping](https://dodropshipping.com/spocket-pricing-plans/)) | 2–7 jours (UE) | Prix fournisseurs souvent 2–3× AliExpress. |
| CJdropshipping (stock UE) | Allemagne, Pologne (France pas confirmée) ([Spocket blog](https://www.spocket.co/fr/blogs/presentation-de-cjdropshipping)) | gratuit | 3–7 jours annoncés, retours d'acheteurs plus lents | Seulement sur les produits stockés en UE ; facture/TVA à vérifier. |
| Gelato / Printful (impression à la demande) | imprimeurs locaux, dont France ([Gelato](https://www.gelato.com/fr/products/posters-frames)) | gratuit (option payante) | 3–5 jours | Seule vraie voie « personnalisé » sans stock. Poster encadré dès 12,85 $ (petit format, hors port) ; 50×70 non trouvé. |

## Recalcul des pistes déjà connues avec la formule UE
Hypothèse (Pas vérifié) : un produit en stock UE coûte ≈ 1,4 × le prix AliExpress. Transport 7 €.

| Piste | Prix | Achat UE HT (hyp.) | Calcul | Reste | Demande FR prouvée ? |
|---|---|---|---|---|---|
| Bracelet maille cubaine (tour 2) | 99 € | 30 € | 99 − 14,16 − 36 − 7 − 2 | **39,8 €** | Oui (Make It Shine 1 887 avis/12 mois) mais **refusé par le client** |
| Hamac voiture chien brodé (t4 animaux) | 79,90 € | 15,8 € | 79,90 − 11,43 − 18,96 − 7 − 2 | **40,5 €** | Non (aucune boutique ≥ 100 avis/12 mois ; Zooplus 27–40 €) |
| Calendrier familial acrylique personnalisé (t4 maison) | 79 € | 14,6 € | 79 − 11,30 − 17,52 − 8 − 2 | **40,2 €** | Non (aucune boutique FR trouvée) |
| Poster/portrait d'animal encadré (Gelato) | 79,90 € | ≈ 30–35 € avec port (hyp.) | 79,90 − 11,43 − 36 à 42 − 2 | **≈ 25–30 €** | Faible (boutiques FR de portraits avec peu d'avis : [animo-perso](https://www.trustpilot.com/review/animo-perso.fr), [portraits-animaliers](https://fr.trustpilot.com/review/portraits-animaliers.com) ; les grosses sont étrangères) |
| Paillasson personnalisé (impression UE) | 49 € | ≈ 20 € (hyp.) | 49 − 7,01 − 24 − 7 − 2 | **≈ 9 €** | – → non |

Seuil pratique : à 59,90 € il faut acheter ≤ 14 € HT ; à 69,90 € ≤ 21 € HT ; à 79,90 € ≤ 28 € HT.
Sous 50 €, l'UE ne marche pas (achat max ≈ 7 € HT).

## Conclusion
- **0 produit validé** sur ce tour. Je ne vais pas inventer un « gagnant ».
- Le fournisseur UE est **la bonne façon d'acheter** (marge + livraison 3–5 jours, gros argument de vente contre AliExpress),
  mais il ne trouve pas le produit à notre place.
- Meilleure suite : garder le calcul UE comme nouveau calcul de référence et relancer la recherche **par la demande**
  (boutiques FR avec ≥ 100 avis Trustpilot sur 12 mois), puis seulement chercher le même produit en stock UE (CJ Allemagne,
  Spocket) ou importer un petit stock. Exiger du fournisseur : prix HT, TVA facturée, pays d'expédition, délai écrit.
