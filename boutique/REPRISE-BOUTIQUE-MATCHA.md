# Reprise : transformer la boutique Shopify matcha en boutique Vander

La boutique Shopify existe déjà : elle a été montée avant pour une marque de matcha. On la transforme en **Vander** (ensembles réversibles homme). Tout le contenu Vander est dans ce dossier `boutique/`, sur la branche `claude/eloquent-einstein-r6up5u`.

Avec l'utilisateur : en français, en le tutoyant, des phrases simples. Choisis toi-même, ne lui présente pas le pour et le contre.

## Règle : ne rien détruire
- Produits matcha : **archiver**, ne pas supprimer.
- Ancien thème : le garder dans la bibliothèque, publier simplement Vander.
- Pages et collections matcha : les masquer ou les retirer de la boutique en ligne, ne pas les supprimer.
- Ne pas toucher : email, adresse, infos légales, paiements et domaine déjà en place. Si le domaine porte un nom matcha, le dire à l'utilisateur.

## Étapes (connecteur Shopify)
1. **État des lieux** : lis les infos de la boutique, les produits, les collections, les pages, les menus, les thèmes, les politiques et la livraison. Note tout ce qui parle de matcha.
2. **Nom de la boutique** : Vander.
3. **Produits** :
   - archive les produits matcha ;
   - crée les 9 produits de `produits-shopify.csv` avec toutes leurs données : options Ensemble et Taille, 10 variantes chacun, prix 129 € / 115 €, coûts, SKU, poids, vendeur Vander, type, tags, catégorie « Ensembles de vêtements », SEO ;
   - photos : utilise les liens `raw.githubusercontent.com` du CSV, avec leurs textes alternatifs ;
   - publie les produits sur la boutique en ligne.
4. **Collections** : retire de la boutique en ligne les collections matcha. Crée les 3 collections automatisées de l'étape 4 du guide (handles `tous-les-ensembles`, `ensembles-gilet`, `ensembles-veste`).
5. **Fichiers** : envoie les 6 images de `theme-images/` en gardant exactement leurs noms. Lien : `https://raw.githubusercontent.com/haydarnft-arch/E-commerce/claude/eloquent-einstein-r6up5u/boutique/theme-images/<nom>`.
6. **Thème** : crée le thème à partir de `https://raw.githubusercontent.com/haydarnft-arch/E-commerce/claude/eloquent-einstein-r6up5u/boutique/vander-theme.zip`, puis publie-le.
7. **Pages** : Livraison et retours, FAQ, Mentions légales, Contact (modèle contact), avec les textes du guide. Masque les pages matcha restantes.
8. **Menus** : menu principal et menu de pied de page, comme dans le guide.
9. **Livraison** : zone France seulement, tarif « Livraison offerte – 10 à 15 jours ouvrés » à 0 €. Retire les autres tarifs.
10. **Politiques** : remplace les textes matcha. La politique de remboursement reprend le texte retours du guide.
11. **Vérification** : page d'accueil, une fiche produit, le panier. Ensuite, dis à l'utilisateur ce qu'il lui reste à faire lui-même :
    - attributs produits de l'étape 3 bis, s'ils n'ont pas pu être remplis ;
    - email de confirmation (étape 9) ;
    - applications ;
    - commande test ;
    - et, si besoin : SIRET, Shopify Payments, PayPal, domaine.

Si le connecteur ne permet pas une étape (thème, fichiers, menus…) : demande une clé Admin API avec `request_credential` pour l'hôte `<boutique>.myshopify.com`, puis fais l'étape avec l'API GraphQL Admin.

## Où on en est (14/12/2026)
Fait dans la boutique (`dz9snc-bz`) :
- 9 ensembles Vander créés, actifs, photos prêtes, publiés sur la boutique en ligne.
- 3 collections automatisées créées et publiées : `tous-les-ensembles` (9), `ensembles-gilet` (6), `ensembles-veste` (3).
- 6 images du thème envoyées dans Contenu → Fichiers, avec leurs noms exacts.
- Thème « Vander » créé (`gid://shopify/OnlineStoreTheme/215189684555`), **non publié**. Accueil, fiche produit et collection vérifiés sur ordinateur et mobile.
  - Shopify refuse en silence un modèle dont un réglage sort de sa plage (ex. marge du haut > 100). Vérifier les plages avant l'envoi.

Reste à faire, **après le oui de l'utilisateur** :
- archiver les 4 produits matcha (brouillons, vendeur OMBRE) ;
- réécrire les 6 pages matcha avec les textes Vander et les publier ;
- remplacer les liens du menu principal et du menu de pied de page ;
- livraison : un seul tarif « Livraison offerte – 10 à 15 jours ouvrés » à 0 € pour la France ;
- politiques : confidentialité, remboursement, conditions ;
- publier le thème Vander (l'ancien thème OMBRE reste dans la bibliothèque).

À faire par l'utilisateur dans l'admin : nom de la boutique (Ma boutique → Vander), forfait, mot de passe de la boutique, paiements, SIRET et médiateur dans les mentions légales.
