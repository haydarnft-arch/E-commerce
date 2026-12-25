# Tour 3 : un produit seul à 8/10 (25/12/2026)

Aucun pack n'atteint 8 de confiance réelle (Soirée Charms : 6). L'utilisateur veut alors un **produit seul** à 8/10.
Barème : `BRIEF.md`, avec ces précisions apprises en route :
- **Calcul obligatoire :** `python3 systeme/devis.py` (petit lot de 10 importé, port réaliste de 60 à 130 $ selon le poids) et `finance.py --mode chine_tva_vente`. Il doit rester **au moins 10 € après 25 € de pub** dans le calcul du petit lot, avec un port de lot de 100 $. En pratique : prix lu de 70 € ou plus, objet à 15 $ maximum, 400 g maximum, livrable en Colissimo.
- **Le prix de 70 € ou plus doit être payé aujourd'hui** chez deux boutiques indépendantes, avec des avis récents **sur ce produit précis**, pas sur la boutique en général. C'est ce qui a fait baisser les notes précédentes.
- Vérifier le prix bas : si le même objet se trouve à moins de 30 € chez Amazon, Temu ou Shein, retirer 2 points de confiance et le dire.
- Pas de bijou touchant la peau sans rapport nickel vu. Pas de vêtement à tailles, d'électronique, d'enfant, de santé, de cosmétique, d'alimentaire, de marque ou de copie.
- Déjà étudiés : `python3 ../../systeme/base.py liste`, `cadeaux.md`, `passions.md`, `maison-style.md`.

Donner deux notes : barème et **confiance réelle**. Ne jamais gonfler. Si rien n'atteint 8, le dire et donner le meilleur avec ce qui lui manque.
