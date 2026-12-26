# Reprendre le travail depuis un autre compte

**Tout est sur la branche `claude/sweet-wright-23wptw`** du dépôt haydarnft-arch/E-commerce. À mettre à jour à chaque étape finie.

## Message à coller dans une nouvelle session
> Reprends mon projet e-commerce. Récupère la branche claude/sweet-wright-23wptw (git fetch origin claude/sweet-wright-23wptw puis git checkout), lis docs/REPRISE.md, docs/MISSION.md et docs/FILE-DE-TRAVAIL.md, et continue la première tâche non cochée. Enregistre et pousse à chaque étape. Réponds court, en français simple.

## ÉTAT ACTUEL (26/12, après-midi)
Produit : masseur « tortue », 69,90 €, duo 124,90 €. PDF du vendeur reçu par l'utilisateur (points à confirmer par oui/non). Boutique d'essai en création (`creations/masseur-nuque/boutique/`). Sept agents préparent le lancement selon la méthode de l'utilisateur, NON modifiable : Google Shopping/P-Max + SEO, puis Meta. Consigne et fichiers 1 à 7 : `creations/masseur-nuque/lancement/`. **Fichiers 1 à 7 finis ; plan unique à suivre : `creations/masseur-nuque/lancement/0-PLAN.md`** (total 1 450 €, ou 1 100 € si Ecologic confirme que le recyclage n'est pas à sa charge ; si le test gagne, 215 € de plus à avancer). Vidéos : style UGC, Trybe ensuite, Kling pour l'ambiance. **Marque choisie par l'utilisateur : TurtleZen** (INPI et domaine à vérifier). Boutique d'essai créée, en refonte : couleurs Carapace #17483A, Écume #DDEFE3, action Chaleur #FF8A3D, accueil animé « Allume-la ». **LANCEMENT LE 12 JANVIER 2027, avec la paye de l'utilisateur ; préparatifs seulement d'ici là. Suivre le calendrier en haut de `0-PLAN.md` ; version petit budget en secours. Ne jamais noter ici le solde de l'utilisateur.** Plan Google gardé pour plus tard : 300 € sur une semaine ; plan prêt dans `2-google-ads.md` (budget total de campagne 240 € affichés, Shopping seul, arrêt à 120 € sans vente).** Google Trends France : pic chaque décembre, chute en janvier ; masseur cervical 82, cou 52, nuque 29 (déc. 2026). Le lien de la boutique d'essai n'est pas ici : dépôt public.

**Vraie boutique TurtleZen (26/12) :** créée par l'utilisateur, reliée à Shopify à la place de Vander, essai gratuit, fermée par mot de passe. Encore appelée « Ma boutique ». Accord de l'utilisateur le 26/12 : masseur, Duo et 10 pages passés en actif, sur « Boutique en ligne » seulement (pas l'application Shop, publique), menus faits, boutique toujours fermée par mot de passe. Thème « TurtleZen » importé et NON publié (Horizon reste le thème en ligne) ; images copiées. Restent : tests au doigt (animation, choix du Duo, panier), nom de la boutique, livraison, textes à compléter (marqueurs jaunes). Ne pas enlever le mot de passe sans accord. **Avant toute écriture sans `store`, vérifier `shop { name }` : jamais Vander.** Ne rien publier sans accord.

**Version simple du site (26/12, soir), à la demande de l'utilisateur :** la refonte précédente était « trop brouillon ». Accueil : animation Massage/Chaleur gardée, « Pas que la nuque » (nuque, genou, mollet), image du Duo avec « Le Duo » écrit, questions. Fiche : photos à faire défiler avec des points, « TurtleZen » en petit, titre, courte description, prix, « Ajouter au panier », détails repliés. Pas d'avis. Les récits animés décrits plus bas sont supprimés. Quatre photos créées par IA (compte ElevenLabs de l'utilisateur, 3 582 crédits du forfait, lancées sans son accord : toujours demander avant) ; mention « créées avec une intelligence artificielle » sous les photos. **À vérifier : le genou n'est annoncé nulle part dans les captures du vendeur ; lire la notice avant l'ouverture, retirer la photo si elle le déconseille.** Anciennes photos gardées dans les Fichiers Shopify.

**Refonte du site (26/12) :** l'utilisateur trouvait l'ancien accueil banal (blocs carrés, « Avis fournisseur » qui fait fuir). Seule l'animation Massage/Chaleur est gardée. Nouvel accueil : les mains ouvrent la photo, « tendu » devient « détendu », la tortue marche de 18 h 42 à 22 h 30, puis le Duo. Mouvement dans `assets/tz-recit.js`. Fiches refaites. Sections « Avis fournisseur » et photos d'acheteurs supprimées. En place dans le thème non publié, l'avis de l'utilisateur est attendu. Totaux vérifiés dans Shopify le 26/12 (calcul sans commande) : Duo 124,90 €, deux à l'unité plus un Duo 264,70 €, livraison 0 €. Panier habillé, vérifié en local seulement. Pas testé : clics du panier en ligne et paiement.

**Taxes, à régler avec le SIRET :** Shopify compte aujourd'hui 20 % de TVA dans le prix (20,82 € sur le Duo). Si l'utilisateur est en franchise de TVA (il n'en facture pas), couper ce calcul avant l'ouverture. Le prix payé ne change pas.

**Livraison et retours (décidé par l'utilisateur le 26/12) :** la fiche affiche « Livraison à partir du … » (vrai minimum), la fourchette complète est dans le panier et dans « Livraison et retours ». Calcul automatique : commande + 6 jours au plus tôt, + 12 au plus tard, sans dimanche ni jour férié. Source : arrivée 1-5 janvier vue au paiement le 26/12 (6 à 10 jours), plus 2 jours de marge ajoutés par Claude. Réglable dans le thème (`tz_livraison_min`, `tz_livraison_max`) : à revérifier sur l'annonce avant l'ouverture. Retour payé par le client s'il change d'avis, par nous en cas de défaut. Port réglé à 0 € dans Shopify (marché France). Pages livraison, retours, questions et conditions à jour dans Shopify : cette version fait foi sur `contenu/pages.json`.

## Où est quoi
- `creations/masseur-nuque/` : TurtleZen, le produit en cours (boutique, plan de lancement).
- `boutique/`, `creations/vander/`, `photos/`, `docs/DECISION-VANDER.md`, `docs/LANCEMENT-7-JOURS.md` : Vander. **Intouchable.**
- `systeme/`, `donnees/` : calculs et mémoire des produits.
- `docs/` : mission, reprise, file de travail, recherches utiles.
- `archives/recherche-produit/` : ancienne recherche (produits refusés, décisions dépassées). Rien n'est supprimé. Anciennes versions de ce fichier et de la file : `REPRISE-ancienne.md`, `FILE-DE-TRAVAIL-ancienne.md`.

## Conversations Claude gardées (26/12)
🐢 TurtleZen (celle-ci) ; 👔 Vander, trois conversations ; 🐱 Ronronde, en pause ; 🎬 Vidéo, trois conversations. Les 27 autres sont archivées, récupérables.

## Décisions de l'utilisateur
- **Créatifs et vidéos : c'est lui qui gère (26/12). Ne plus en parler, ne pas écrire de scripts.** Claude s'occupe du site, du SEO, de Google Ads et du reste.
- Ne jamais reproposer : pack Mariée, foulard, soie, toile ou peinture photo, sacoche, charms, bracelets duo homme, bijou à photo cachée.
- En réserve : plateforme vibrante noire, duo aimanté, galets muraux (`archives/recherche-produit/`).
- Ne pas toucher à la boutique Vander ni à ses prix barrés.
- Une seule réponse, pas des listes. Aucun achat, message à un tiers, publication ou dépense sans son accord. Lancement dans la semaine après le SIRET.

## Ce qui attend l'utilisateur
SIRET ; a-t-il encore son ancien masseur (pour filmer) ; réponse écrite d'Ecologic à garder, emballages compris ; domaine de TurtleZen ; devis assurance et médiateur ; dépôt GitHub en privé. Réglé selon lui le 26/12 : PDF conforme, recyclage de l'appareil pas à sa charge, nom libre à l'INPI. Pas de masseur de test : ne plus le demander.

## En changeant de compte
- Le nouveau compte doit avoir accès à ce dépôt GitHub (public : n'y mettre ni donnée personnelle, ni lien de la boutique d'essai).
- Le réveil de chaque heure et le point de 19 h 37 appartiennent à l'ancien compte : les recréer sur le nouveau, les couper sur l'ancien.
- Les connecteurs (Shopify, Alibaba, etc.) sont à reconnecter.
