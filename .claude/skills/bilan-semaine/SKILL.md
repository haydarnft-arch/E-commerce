---
name: bilan-semaine
description: Bilan du dimanche. À utiliser le dimanche soir ou quand l'utilisateur demande un bilan : ce que la base a appris, les ventes, l'argent perdu et les 3 priorités.
---

# Bilan de la semaine

1. `python3 systeme/base.py evolution` : signaux qui accélèrent, produits à rouvrir ou à fermer.
2. Boutique (dès qu'il y a des ventes) avec `shopify-growth` : chiffre d'affaires, panier moyen, taux de conversion, ajouts au panier, débuts de paiement, achats, remboursements.
   Pub : dépense, coût par vente, ventes ÷ pub. Source : régie connectée ou chiffres donnés par l'utilisateur. Sinon « inconnu ». Verdict avec `verdict-campagne`.
3. `cfo` : bénéfice réel après pub, et remplacer les hypothèses de `systeme/parametres.json` par nos vrais chiffres (source et date).
4. Apprendre : quels motifs de rejet reviennent, quelles sources ont donné une piste utile, quelles prévisions étaient fausses. Noter dans `docs/APPRENTISSAGES.md`, et corriger la routine si une règle fait perdre du temps.
5. Répondre : ce qui a changé, où on perd de l'argent, 3 actions maximum.
