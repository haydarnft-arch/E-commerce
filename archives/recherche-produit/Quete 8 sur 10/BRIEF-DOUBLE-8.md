# Tour 4 : le double 8/10 (25/12/2026)

L'utilisateur veut UN produit à 8/10 au barème **et** 8/10 de confiance. Pourquoi les tours précédents plafonnaient à 6 : aucune pub vue, port supposé, avis de boutique et pas de produit. Ce tour va donc chercher ces preuves-là, pas d'autres idées en vrac.

## Règles du produit
Demande prouvée en France, trouvable sur Alibaba, x2 minimum tout compris (`python3 systeme/devis.py`, `finance.py`), 25 € ou plus avant pub, 10 € ou plus après 25 € de pub, premier lot de 300 € ou moins.
**Refusés par l'utilisateur, ne jamais reproposer :** foulard, coffret ou taie en soie, pack Mariée, sacoche simple, électronique. Voir aussi `python3 systeme/base.py liste`.
**Éliminés :** illégal, dangereux, marque, copie, santé, cosmétique, alimentaire, enfant, vêtements à tailles.

## Grille de confiance : 1 point par preuve LUE, avec lien (0 si supposé)
1. Boutique indépendante n° 1 en France : 100 avis ou plus sur 12 mois, produit vendu = ce produit.
2. Boutique n° 2, même preuve, autre société.
3. Des avis récents citent CE produit : 20 ou plus, lus.
4. Une pub vue, active 30 jours ou plus, pour ce type de produit, en France. Sources : Centre de transparence publicitaire Google (adstransparency.google.com), TikTok Creative Center et bibliothèque commerciale TikTok (library.tiktok.com). Jamais facebook.com ni instagram.com.
5. Demande stable ou en hausse : Google Trends France, 12 mois ou plus, ou avis en hausse d'une année sur l'autre.
6. Prix lu chez deux vendeurs Alibaba notés 4,6 ou plus, 10 pièces ou moins.
7. **Port vers la France lu, pas supposé** (Alibaba, AliExpress ou grossiste, avec le poids).
8. Marge : x2 et 10 € après 25 € de pub, avec ce port réel et 10 % de retours.
9. Règles vérifiées sur source officielle : aucun papier impossible à obtenir pour un débutant.
10. Une raison claire de l'acheter chez nous malgré les prix bas d'Amazon ou Temu, visible dans les plaintes des clients des concurrents.

8 ou plus = double 8. **Ne jamais arrondir ni donner un point « presque ».** Si une source refuse la lecture : une tentative, le dire, 0 point. Aucun contournement, achat, message à un tiers ou inscription.
Un 8 sur cette grille reste une confiance avant échantillon : le dire.

## Précision (25/12, 12 h 11)
- Point 4 : une capture de la bibliothèque Meta envoyée par l'utilisateur compte. Point 5 : une capture Google Trends aussi.
- Session port réel : Google Ads 429, TikTok 403 ou anti-robot, Google Trends 429. Si les autres sessions sont bloquées pareil, ces deux points ne peuvent venir que de l'utilisateur ; un produit à 6 ou plus sur les huit autres points mérite alors ses captures.
- **Outils corrigés (25/12, 12 h 20) :** 1 $ = 0,935 € (BCE), `devis.py --droit --envoi`. Tous les calculs antérieurs en dollars sont trop optimistes d'environ 7,5 % sur l'achat et le port. Droits, port et papiers : `d8-couts-reels.md`.
