---
name: recherche-produit
description: Trouver un produit à vendre (dropshipping depuis la Chine, pub Meta, clients en France). À utiliser quand l'utilisateur demande « trouve un produit », « cherche une niche », propose une idée de produit à analyser, ou dit non à un candidat. Tant qu'il dit non, relancer la recherche avec des sous-agents sur d'autres familles de produits, sans redemander la permission.
---

# Recherche produit

Toujours suivre aussi `CLAUDE.md` (origine de chaque info avec lien, mots simples, avis franc et stable).

## Les cases à cocher (un candidat doit toutes les cocher)
1. **Grosse marge** : prix fournisseur (annonce Alibaba) ≤ 25 % du prix de vente en France ; prix de vente ≥ 35 € (mieux : 45 €+).
   Calcul affiché : prix de vente − prix fournisseur − 3 € de douane UE (colis < 150 €, depuis le 01/07/2026) ; la livraison depuis la Chine reste à demander au fournisseur.
2. **Avis pas mauvais** : au moins une boutique française qui le vend a une vraie page Trustpilot
   (`fr.trustpilot.com/review/<domaine>`) avec une note ≥ 4,0 et ≥ 100 avis. Ne jamais croire le widget d'avis de la boutique (souvent gonflé).
   Relever les 2–3 plaintes qui reviennent (tailles, « vient de Chine », délai, qualité).
3. **Demande prouvée** : des petites boutiques françaises en vivent (plusieurs, pas une seule) ; preuve finale = bibliothèque publicitaire Meta,
   au moins 3 boutiques avec une pub active commencée il y a 30 jours ou plus.
4. **Pas écrasé par un géant** : pas d'équivalent bien noté chez Amazon.fr, Decathlon, IKEA, Zooplus, Action… à moins de la moitié du prix.
5. **Vente autorisée et simple** : pas électronique ni batterie (sinon marquage CE + éco-organismes DEEE et batteries + identifiants uniques),
   pas de cosmétique, pas d'alimentaire, pas de promesse santé ou minceur (dispositif médical, règles Meta), pas d'équipement de protection
   (masque de ski, lunettes de soleil…), pas de jouet ou produit pour enfant, pas de vêtement à tailles. Léger et peu encombrant (expédié de Chine).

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
