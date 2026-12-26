# Installer TurtleZen sur la vraie boutique

Le code est écrit pour le thème « Base » de la boutique d'essai (sans dossier `sections`). **Il ne marche pas tel quel dans Horizon.**
Deux chemins :

- **A, le plus sûr : ajouter le thème complet.** Le fichier `captures/turtlezen-theme-complet.zip` (hors de git) contient les 111 fichiers. L'ajouter comme nouveau thème, sans le publier, puis regarder. Import pas encore essayé. Il n'embarque que les langues français et anglais ; `en.default.json` contient déjà les textes français.
- **B : garder Horizon.** Reprendre les morceaux indépendants, refaire les pages en sections.

## Ordre

1. Envoyer dans Contenu, Fichiers les images de `img/` listées plus bas, **avec exactement ces noms** : le thème les appelle par leur nom.
2. Créer les produits (`contenu/produits.json`), adresses à garder. « À l'unité » doit rester la première variante, « Le Duo » la deuxième : la page lit les prix dans cet ordre.
3. Créer les pages (`contenu/pages.json`), puis les menus `main-menu`, `footer` et `infos-legales` (`contenu/menus.json`). Contact et Renoncer au contrat ici utilisent le modèle `page.contact`.
4. Installer le thème, vérifier, puis seulement publier.
5. Nom de la boutique : TurtleZen (Paramètres, Général).
6. Tester l'ajout au panier de l'unité et du Duo, et le total.

## Fichiers créés

| Fichier | Dépend de Base ? |
|---|---|
| `assets/turtlezen.css` | non, sauf `--font-heading` et `--font-body` (polices) et `--color-*` dans l'en-tête |
| `assets/tz-allume.js`, `assets/favicon.svg` | non |
| `snippets/tz-allume.liquid`, `tz-logo.liquid`, `tz-partout.liquid` | non. `tz-allume` attend le titre et la phrase en paramètres |
| `logo/*.svg`, `contenu/*.json` | non |

## Fichiers de Base modifiés

| Fichier | Changement | Dépend de Base ? |
|---|---|---|
| `templates/index.liquid`, `product.liquid`, `page.liquid`, `404.liquid` | réécrits | oui : balises `{% block %}` et `{% partial %}` |
| `templates/product.liquid` | choix de la formule | oui : `s-variant-picker.js`, `s-product-form.js`, `s-view-event` |
| `templates/cart.liquid` | textes et prix en euros | oui |
| `layout/theme.liquid` | bandeau, en-tête, pied, prix du panier | oui |
| `snippets/meta-tags.liquid` | titre et description Google de l'accueil, icône, nom affiché | à recopier à la main dans Horizon |
| `snippets/theme-styles.liquid` | police du texte en gras | oui |
| `snippets/lcp-preload.liquid` | préchargement coupé sur accueil et fiches | oui |
| `blocks/logo.liquid`, `footer.liquid`, `gift-card.liquid`, `templates/password.liquid` | nom affiché | oui |
| `config/settings_schema.json`, `settings_data.json` | couleurs, polices, nom affiché, cases avis et photos | rubrique « TurtleZen, avant l'ouverture » à recopier dans Horizon |
| `locales/fr.json`, `en.default.json` | textes français | oui |
| `assets/styles.min.css` | recalculé par Shopify | oui |

## Images appelées

- Accueil animé : `tz-corps`, `tz-paume`, `tz-doigt1` à `tz-doigt4`, `tz-pouce`, `tz-haut`, `tz-bas` (.webp)
- Duo : `tz-mini-corps`, `tz-mini-main` (.webp)
- Produit (dans `assets/`) : `tz-face.jpg`, `tz-nuque.jpg`, `tz-genou.jpg`, `tz-mollet.jpg`, `tz-duo.jpg`
- Masquables, accord manquant : `client-duo`, `client-mains`, `client-boite`, `client-charge`, `client-jardin`, `client-main` (.jpg)

Fichiers ajoutés le 26/12 au soir : `assets/tz-boutique.js` (compte à rebours, bouton qui suit), `snippets/tz-lancement.liquid` (date de fin de l'offre), photos `tz-soir`, `tz-salon`, `tz-trio`.
