# Mettre le site dans Shopify

Lire d'abord `Shopify:editing-themes` et les pièges de `nouvelle-boutique/references/theme-shopify.md`.

## La base
Ce thème **ne marche pas dans Horizon**. Il lui faut les fichiers du thème de PageLune, dans sa boutique Shopify : nos fichiers ne sont que ceux qu'on a changés.
Donc : copier ce thème (`themeDuplicate`), vérifier que la copie est non publiée, lui donner le nom de la marque, puis y charger les nouveaux fichiers. Demander avant de copier. Les anciens fichiers `pl-…` et `tz-…` de la copie ne servent plus : l'outil ne peut pas les supprimer, l'utilisateur le fait dans l'éditeur de code.
Dans une autre boutique Shopify : télécharger ce thème depuis l'admin, puis l'importer. Pas encore essayé.

**Mise à jour du 30/12 :** le thème PageLune est maintenant le thème en ligne. Le copier pour un autre produit, ne jamais travailler dessus. Regarder d'abord si la nouvelle marque va dans la même boutique : le nom, le domaine et la page de paiement y sont ceux de PageLune.

## L'ordre
1. `shop { name }` : la bonne boutique ? **Jamais Vander.**
2. Photos dans Fichiers, avec les noms exacts donnés par `rendu.js`.
3. Produit : adresse exacte, le lot en première variante, statut actif, mis en vente sur la boutique en ligne (sinon page introuvable).
4. Dix pages `<marque>-…` : contact, questions, livraison, retours, rétractation, précautions, à propos, mentions légales, conditions, confidentialité. Partir de celles de PageLune dans Shopify, sans leurs coordonnées.
5. Trois menus : `<marque>-menu`, `<marque>-pied`, `<marque>-legal`.
6. Thème : commit et push, puis `themeFilesUpsert` avec l'adresse GitHub de chaque fichier. Attendre 95 à 140 secondes, comparer les empreintes md5, puis `theme_bash` avec `action: rebase`.
7. Captures dans Shopify : une à la fois, environ une par minute.
8. Vidéo : seulement avec un forfait payant, en 2e place. Le bouton « Voir la vidéo » apparaît seul.

## À vérifier en vrai
Choix du format, ajout, passage de l'unité au lot, quantité, paiement. Le panier plein ne se capture pas avec l'outil : demander une capture à l'utilisateur.
L'e-mail, l'adresse et le téléphone vont **dans Shopify seulement**, jamais dans ce dépôt public.

## Leçons (à compléter à chaque site)
- 29/12 : une classe reprise pour deux usages (`-voir`, bouton vidéo et liens de l'accueil) a transformé les liens en gros blocs bleus. **Après un changement de style, revoir toutes les pages**, pas seulement celle qu'on modifie.
- 29/12 : passer au vouvoiement allonge les textes et fait déborder les cartes étroites. Refaire les captures après toute réécriture.
- 29/12 : un titre du panier tutoyait encore. Chercher aussi les ordres (« Commande », « Choisis », « Touche »), pas seulement « tu ».
- 29/12 : vidéo envoyée dès le forfait Basic : `stagedUploadsCreate`, envoi du fichier, `productUpdate`, `productReorderMedia`. Compter environ 2 minutes de préparation.
- 29/12 : le site était fini avant de vérifier le nom, et « Pagelune » était déjà une librairie en ligne. **Vérifier le nom AVANT de construire** : adresse .fr et .com, INPI, TMview, puis recherche web du nom seul et de « nom.fr ».
- 30/12 : pour changer un thème déjà en place, `theme_bash` puis `theme_commit`, puis `theme_publish` avec un oui. Comparer ensuite les empreintes md5 avec le dépôt. Si l'outil répond « occupé », attendre 75 secondes.
- 30/12 : renommer un mot partout : chercher aussi dans les données de Shopify (nom de variante, titre du produit, menu, pages) et dans les langues du thème, pas seulement dans les fichiers.
- 30/12 : un nom de variante sert de repère au thème (« contains 'Lot de 2' »). Garder « Lot de 2 … » ou changer la condition dans `cart-line-item`.
