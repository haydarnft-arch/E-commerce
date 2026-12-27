---
name: recherche-produit
description: Trouver un produit à vendre (dropshipping depuis la Chine, pub Meta, clients en France). À utiliser quand l'utilisateur demande « trouve un produit », « cherche une niche », propose une idée de produit à analyser, ou dit non à un candidat. Tant qu'il dit non, relancer la recherche avec des sous-agents sur d'autres familles de produits, sans redemander la permission.
---

# Recherche produit

Toujours suivre aussi `CLAUDE.md` (origine de chaque info avec lien, mots simples, avis franc et stable).

## Les cases à cocher (un candidat doit toutes les cocher)
1. **Grosse marge** : prix de vente ≥ 100 € (sous 150 € hors TVA par colis), reste avant pub ≥ 40 €.
   Calcul complet obligatoire (corrigé le 21/12, l'ancien oubliait la moitié des coûts) :
   prix − TVA non récupérable (prix × 20/120 ; franchise de TVA, service-public F21919) − 14,3 % (cotisations 12,3 % + paiement 2 %)
   − prix fournisseur (1 $ = 0,87 €) − 5 € par type d'article (3 € de droit depuis le 01/07/2026 + 2 € de frais depuis le 01/11/2026, douane.gouv.fr)
   − transport Chine → client (≈ 10 € tant que pas de devis écrit) − 3 € de réserve casse/perte.
   Repère : une vente via une pub Meta coûte souvent 30 à 50 $ (Pas vérifié) ; sous 40 € de reste, la pub mange tout.
2. **Avis pas mauvais** : au moins une boutique française qui le vend a une vraie page Trustpilot
   (`fr.trustpilot.com/review/<domaine>`) avec une note ≥ 4,0 et ≥ 100 avis. Ne jamais croire le widget d'avis de la boutique (souvent gonflé).
   Relever les 2–3 plaintes qui reviennent (tailles, « vient de Chine », délai, qualité).
3. **Demande prouvée** : des petites boutiques françaises en vivent (plusieurs, pas une seule). La bibliothèque Meta n'est pas accessible
   (décision de l'utilisateur, 21/12) : prouver avec au moins 2 de ces signaux — avis Trustpilot reçus sur 12 mois par plusieurs boutiques,
   Google Trends France (demande stable ou en hausse, forte sur la période de lancement), forums/communautés FR actifs,
   meilleures ventes Amazon.fr/Cdiscount/Fnac, presse ou étude de marché. Vérifier aussi le timing (saison du lancement).
4. **Pas écrasé par un géant** : pas d'équivalent bien noté chez Amazon.fr, Decathlon, IKEA, Zooplus, Action… à moins de la moitié du prix.
5. **Vente autorisée et simple** : pas électronique ni batterie (sinon marquage CE + éco-organismes DEEE et batteries + identifiants uniques),
   pas de cosmétique, pas d'alimentaire, pas de promesse santé ou minceur (dispositif médical, règles Meta), pas d'équipement de protection
   (masque de ski, lunettes de soleil…), pas de jouet ou produit pour enfant, pas de vêtement à tailles. Léger et peu encombrant (expédié de Chine), un seul type d'article par colis,
   éviter lames et aimants (transport plus cher ou refusé, règles en plus).
6. **Pas déjà tenu par un leader** : si une seule boutique française capte presque tous les avis Trustpilot des 12 derniers mois
   et vend le même produit au même prix, livré plus vite depuis la France, c'est non.

7. **Personnalisable** (demande de l'utilisateur, 22/12) : le produit doit pouvoir être personnalisé (gravure, prénom, photo, initiales)
   par le fournisseur à l'unité, en dropshipping. Noter le surcoût et le délai. Rappel : pas de droit de rétractation sur un produit
   personnalisé (Code de la consommation, art. L221-28 3°), à écrire dans les CGV.
8. **L'utilisateur ne donne plus d'idées de produits** (22/12) : c'est à Claude de trouver, seul.

## Seuils tirés de boutiques qui marchent (22/12, demande de l'utilisateur : ces règles priment sur les seuils 40 € / 25 € fixés par Claude)
- Partir d'une boutique française qui vend déjà beaucoup : ≥ 300 avis Trustpilot sur 12 mois, note ≥ 4,3. Puis regarder ses produits et ses prix.
- Prix catalogue médians relevés (products.json, 22/12) : Razpoukets 39,90 €, Bracelet 39,99 €, Pépouze 47,90 €, Quickz-It 58,99 €, Emily's Pillow 79 €, Elen Loré 83,30 €.
  Ne plus lire ces fichiers par robot : les conditions de Shopify interdisent la collecte automatique sans accord (voir docs/recherches/acces-aux-donnees.md).
  Viser 50–90 € par commande, avec tailles ou options qui font monter le panier.
- Un équivalent moins cher (Shein, Amazon, Action) n'élimine pas un produit si une boutique française le vend plus cher avec beaucoup d'avis récents.
- La marge sert à choisir comment lancer (vidéos gratuites ou pub), plus à éliminer d'office. Toujours l'afficher.

## Exigence du 22/12/2026 (prime sur le reste)

- Un produit simple, tout fait, expédié à l'unité par le fournisseur. Pas de broderie, d'atelier ni de stock.
- La personnalisation n'est plus obligatoire.
- Regarder les photos de l'annonce avant de donner un lien fournisseur.

## Déroulé
1. Lire d'abord `boutique/recherche-produit/janvier-2027.md` : ne jamais reproposer un produit déjà refusé.
2. Lancer en parallèle 3 à 4 sous-agents (`general-purpose`, en arrière-plan), un par famille de produits pas encore explorée
   (ex. maison, animaux, accessoires/bijoux, cuisine/voiture/bureau, sport hors salle, voyage, jardin…).
   Leur donner les cases ci-dessus, la liste des produits refusés, et ces limites : amazon.fr répond 503 (utiliser les extraits de recherche),
   reddit.com est inaccessible. Leur demander au plus 3 candidats chacun, en français, chaque chiffre avec sa source.
3. Vérifier soi-même les meilleurs (page de la boutique, page Trustpilot, annonce Alibaba) avant d'en parler.
4. Répondre court : 1 choix principal + au plus 2 suivants, chacun avec prix de vente, prix fournisseur, marge, note Trustpilot, risque principal.
   Puis la vérification à faire par l'utilisateur dans la bibliothèque Meta (mot-clé, trier par plus anciennes, filmer 1–2 min).
5. Noter les résultats (retenus et refusés, avec la raison) dans `boutique/recherche-produit/janvier-2027.md`, puis commit et push.
6. Si l'utilisateur dit non : prendre acte sans rediscuter, ajouter le produit à la liste des refusés, relancer l'étape 2 sur d'autres familles.
   Continuer ainsi jusqu'à ce qu'il dise oui.

## Ce qu'on ne peut pas faire seul
- Lire la bibliothèque Meta : pas de clé d'accès (formulaire refusé deux fois) et la lecture automatique du site facebook.com est interdite.
  C'est l'utilisateur qui filme l'écran ; extraire les images de la vidéo avec ffmpeg et relever annonceur, date de début, texte.
- Trustpilot interdit toute lecture par robot (`docs/recherches/acces-aux-donnees.md`) : ne pas ouvrir ses pages, passer par des extraits de recherche ou des captures de l'utilisateur.
