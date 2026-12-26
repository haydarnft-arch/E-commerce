# Quête : un pack à 8/10 de confiance (24/12/2026)

L'utilisateur veut UN pack à vendre en ligne en France, noté au moins 8/10 par l'expert. La concurrence n'est **pas** un motif de rejet : elle sert à prouver la demande. Ce qui tue un pack, c'est la marge, le poids, la loi, ou l'absence de demande.

## Barème sur 10 (un point par ligne, preuve avec lien obligatoire, sinon 0)
1. Au moins une boutique indépendante vendant en France ce type de produit a 100 avis ou plus sur 12 mois.
2. Une deuxième boutique indépendante en vit aussi (100 avis ou plus au total, avis récents).
3. Des clients paient déjà 60 € ou plus pour ce pack, ou pour ses objets réunis.
4. Désir ou problème fort, compris en 5 secondes, lié à un moment, un thème ou une passion.
5. Achetable de février à juin 2027, sans dépendre d'un seul jour.
6. Objets à 14 € maximum, prix lus sur des pages fournisseurs, petites quantités.
7. Colis de 600 g maximum, poids lu ou calculé objet par objet.
8. Rendu client x3 minimum, et bénéfice positif après 25 € de pub avec `finance.py --mode taxes_comprises --retours 0.05`, port réaliste (au moins 10 € pour 600 g, sauf tarif lu).
9. Autorisé et simple : pas d'électronique, cosmétique, alimentaire, santé, enfant ou jouet, tailles, marque, copie, contact alimentaire non prouvé.
10. Notre pack ajoute quelque chose que les vendeurs actuels n'ont pas (contenu, guide, assortiment).

Un point non vérifiable = 0, et on le dit. Ne jamais gonfler une note. Les pubs Meta actives sont un bonus que seul l'utilisateur peut vérifier.

## Leçons
- Un colis d'un kilo coûte trop cher en port : chercher **léger et plat**.
- Partir des **boutiques qui vendent déjà** (avis récents, meilleures ventes), pas des idées.
- Déjà refusés : `python3 systeme/base.py liste` et `archives/recherche-produit/decisions/DECISION-EXPERT.md`. Un refus motivé seulement par la concurrence peut être rouvert, sauf refus de l'utilisateur.

## Règles
Une tentative par site qui refuse, aucun contournement. Trustpilot, Meta, Alibaba : si la page se ferme au robot, passer aux résultats de recherche. Jamais facebook.com. Pas de lecture de `products.json`. Aucun achat, message à un tiers, inscription, changement de boutique. Étiquettes : Lu sur la page / Extrait / Pas vérifié.

## Ajout de l'utilisateur (24/12)
Si aucun pack n'atteint 8, un **produit seul** convient, avec le même barème. Noter donc aussi les produits seuls prometteurs croisés en route (60 € ou plus, 600 g maximum).
