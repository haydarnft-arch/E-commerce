# Règles de travail

- Avant de construire quoi que ce soit (boutique, produit, pub, achat d'outil), juger d'abord si l'idée tient :
  marge connue (prix fournisseur), demande prouvée (bibliothèque publicitaire Meta : concurrents en France avec
  des pubs actives depuis 30 jours ou plus), vente autorisée (règles Meta, cosmétique, dispositif médical, CE).
  Si une donnée clé manque, la réclamer avant de construire.
- Donner un avis franc et le garder. Ne pas changer d'avis parce que l'utilisateur doute : changer seulement
  avec des chiffres ou des faits nouveaux, et dire lesquels.
- Si c'est non, dire non clairement et donner la meilleure alternative.
- Choisir directement, pas de liste pour/contre. Réponses courtes, en français simple.
- Avant de dire qu'une info manque (prix fournisseur, livraison, marges, décisions passées), la chercher dans
  `boutique/PLAN-CASH.md`, `boutique/REPRISE-BOUTIQUE-MATCHA.md` et `boutique/videos/LISEZMOI.md`.
- Chaque information donnée porte son origine, avec le lien : « Officiel » (État, UE, Meta, Shopify, texte de loi),
  « Ton fournisseur / tes notes » (devis, chiffres du projet) ou « Pas vérifié » (blogs qui vendent un outil,
  chiffres sans méthode). Ne jamais présenter un chiffre « Pas vérifié » comme une vérité, ni en faire un conseil.
- Ne pas employer de mot technique (agent, 3PL, DDP, CPM…) sans l'expliquer en une phrase simple.

# Choix d'un produit (décisions de l'utilisateur, 25/12/2026)

- Dropshipping : aucun stock. Objet à 1-10 $, très vendu sur AliExpress ou Alibaba, revendu 60-70 €.
- Le prix des concurrents ne sert pas à éliminer un produit ni à baisser sa note. La concurrence sert seulement à prouver la demande. L'utilisateur se charge de vendre et de faire monter la valeur, par des moyens honnêtes.

- Dans les réponses, ne pas parler de pub sauf si l'utilisateur en parle ou si une dépense de pub est en jeu. Donner la « marge par vente » : après objet, port, TVA, douane et retours.

# Point de repère

- `docs/MISSION.md` est la mission donnée par l'utilisateur. Elle prime sur les anciens critères de produit. Les règles d'honnêteté et de sources ci-dessus restent valables.
- Chaque soir : compétence `veille-du-soir`. Le dimanche : `bilan-semaine`. Agents : `.claude/agents/`.
- Juger une campagne de pub (CTR, CPC, paniers, ventes, coût par vente) : compétence `verdict-campagne`. Ce sont les indicateurs retenus par l'utilisateur (26/12/2026).
- Mémoire des produits : `systeme/base.py` (données dans `donnees/`). Calculs : `systeme/finance.py`, jamais de tête. Tests : `python3 systeme/test_systeme.py`.
- Bibliothèque publicitaire Meta : pas de lecture automatique de facebook.com. Passer par l'accès officiel ou par les captures de l'utilisateur.
- Reprise depuis un autre compte : lire `docs/REPRISE.md`. Le mettre à jour, puis commit et push, à chaque étape finie (demande de l'utilisateur, 24/12/2026).
- Trouver un produit à vendre par Google Ads (très recherché, toute l'année) : compétence `produit-google-ads` (décision de l'utilisateur, 27/12/2026). Comparer les recherches : `systeme/suggestions.py`.
- Monter une nouvelle boutique, ou une seule de ses étapes (marque, textes, thème, images, SEO, e-mails, ouverture) : compétence `nouvelle-boutique`, qui reprend les méthodes de Vander et TurtleZen (demande de l'utilisateur, 28/12/2026). Y ajouter chaque leçon apprise.
- Faire un site « style Amazon » comme PageLune pour un nouveau produit : compétence `amazon` (demande de l'utilisateur, 29/12/2026). C'est le modèle par défaut quand il demande un site pour un seul objet.
- Vendre, construire une offre ou un prix, animer (promotions, temps forts), lancer un produit : compétence `techniques-commerciales` (demande de l'utilisateur, 28/12/2026).
- Accompagner, ne pas imposer (demande de l'utilisateur, 28/12/2026) : sur ses choix commerciaux (budget, clic, mots-clés, prix), donner l'avis une fois, puis appliquer sa décision sans refaire la leçon. Google Ads de la lampe : aucun mot exclu sans son accord.
