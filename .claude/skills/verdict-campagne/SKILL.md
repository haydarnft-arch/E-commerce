---
name: verdict-campagne
description: Juger une campagne de pub TurtleZen (Google Ads, puis Meta). À utiliser quand l'utilisateur donne des chiffres ou une capture de pub, demande si le produit ou la campagne est bon, parle de CTR, CPC, paniers, coût par vente ou remboursements, et dans le point du soir pendant une campagne.
---

# Verdict d'une campagne

Demandé par l'utilisateur le 26/12/2026 : **ces indicateurs servent à évaluer notre campagne.** Les lire dans cet ordre.
Réglages, budget et arrêts détaillés : `creations/masseur-nuque/lancement/2-google-ads.md`.

## 1. Assez de chiffres ?
- CTR : attendre environ 1 000 vues. Ventes : attendre 100 clics. En dessous, répondre « trop tôt ».
- Ne jamais inventer un chiffre manquant : écrire « inconnu ».

## 2. Les cinq indicateurs

| Indicateur | Faible | Moyen | Bien |
|---|---|---|---|
| CTR Google Shopping | moins de 0,7 % | autour de 0,9 % | plus de 1,2 % |
| CTR Meta, **clic sur le lien** (pas « tous ») | moins de 0,8 % | autour de 1 % | plus de 1,5 % |
| Ajouts au panier, sur 100 clics | moins de 4 | 4 à 6 | plus de 6 |
| Ventes, sur 100 clics | moins de 1 | autour de 2 | 3 ou plus |
| Remboursements | plus de 10 % | 10 % (compté dans la marge) | moins de 10 % |

Objectif TurtleZen sur Google : 1 % de CTR et 3 ventes sur 100 clics.
**Pas vérifié** : moyennes de CTR lues dans des extraits de recherche ([WordStream, 2019](https://www.wordstream.com/blog/ws/2019/04/01/shopping-ads-benchmarks), [Coupler, Meta 2026](https://blog.coupler.io/facebook-ads-statistics/), [Superscale, Meta 2026](https://superscale.ai/learn/meta-ads-benchmarks-by-industry.md)). Limites « faible » et « bien », paniers et ventes : supposés. Les remplacer par nos vrais chiffres dès qu'on en a.

## 3. Celui qui décide : la pub par vente
Coût **affiché dans Google Ads** à ne pas dépasser (marge ÷ 1,236, frais et TVA de Google compris) :

| | Marge avant pub | Coût affiché maximum |
|---|---|---|
| Une tortue, 69,99 € | 20,07 € | **16,24 €** |
| Le Duo, 124,99 € | 31,69 € | **25,64 €** |

| **PageLune, lot de 2 lampes, 44,99 €** | 16,64 € | **13,46 €** |
| **PageLune, une lampe, 34,99 €** | 12,34 € | **9,98 €** |

**ROAS minimum lu dans Google Ads : 3,34 pour le lot, 3,50 pour une lampe** (Google affiche la dépense sans ses frais ni sa TVA ; sur l'argent vraiment payé, c'est 2,70).
Exercice du soir de l'utilisateur (30/12) : dépense, clics, paniers, ventes, puis il dit où ça bloque avant toi. Calcul : `systeme/soir.py`.

TurtleZen, panier mélangé 80 % unités, 20 % duos : 18 €. Au-dessus, on perd de l'argent, même avec un beau CTR. Si le prix d'achat, le prix de vente ou la TVA change, refaire avec `systeme/finance.py`.

## 4. Lire le résultat

| CTR | Ventes | Verdict |
|---|---|---|
| bon | bonnes | Continuer |
| bon | faibles | L'annonce plaît ; corriger la page, le prix ou la confiance |
| faible | bonnes | Le produit est bon ; changer la photo ou le titre |
| faible | faibles | Arrêter |

- Beaucoup de paniers, peu d'achats : paiement, délai ou confiance.
- 120 € affichés et 0 vente : arrêt. 300 clics et 0 vente : arrêt et correction.
- Janvier est environ 3 fois plus calme que décembre : un échec en janvier ne condamne pas Noël.

## 5. Réponse
Un petit tableau (nos chiffres, repère, bon ou mauvais), puis **un seul verdict : continuer, corriger (une seule chose) ou arrêter**. Français simple. Ne jamais modifier la campagne ni son budget sans l'accord de l'utilisateur.
