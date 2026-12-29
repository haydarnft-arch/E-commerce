# Thème, fiche et panier

Lire d'abord la compétence `Shopify:editing-themes`.

## Choisir la base
- **Plusieurs produits, vêtements** : base Horizon + morceaux Vander (`boutique/outils/theme-vander/`, assemblés par `boutique/outils/build_theme.py`).
- **Un seul objet, vendu en lot** : compétence `amazon` (site PageLune, choix par défaut de l'utilisateur depuis le 29/12/2026).
- **Un seul objet, autre style** : base du thème TurtleZen (`creations/masseur-nuque/boutique/theme/`). Ordre et dépendances : `INSTALLER.md` du même dossier. **Ce code ne marche pas tel quel dans Horizon.**

## Morceaux réutilisables
| Besoin | TurtleZen (`theme/`) | Vander (`theme-vander/`) |
|---|---|---|
| Date de livraison calculée, sans dimanche ni férié | `snippets/tz-livraison.liquid` | `snippets/vander-livraison.liquid` |
| Étapes de livraison dans le panier | `snippets/tz-etapes.liquid` | |
| Passer de l'unité au lot dans le panier | `snippets/tz-mieux.liquid` + `assets/tz-boutique.js` | |
| Gain du lot en euros | `snippets/tz-gain.liquid` | |
| Bouton d'achat qui suit | `assets/tz-boutique.js` | |
| Formulaire de rétractation | `templates/page.retractation.liquid` | |
| Barre « livraison offerte dès X € » | | `snippets/vander-seuil.liquid` |
| Article assorti dans le panier | | `snippets/vander-complete-look.liquid` |
| Rassurance sous le bouton | | `snippets/vander-rassurance.liquid` |
| Guide des tailles | | `blocks/vander-guide-tailles.liquid` |
| Vrai stock bas | | `snippets/vander-stock-carte.liquid` |

`demarrer.py` copie les morceaux TurtleZen, et ceux de Vander avec `--vetement`. Les morceaux Vander s'appuient sur des fichiers d'Horizon (icônes) : les essayer avant de compter dessus dans un autre thème.
**Ne jamais reprendre `tz-essai.liquid`** : faux avis et prix barrés, essai privé seulement.

## Avant d'écrire dans Shopify
1. `shop { name }` : est-ce la bonne boutique ? La liaison a déjà pointé vers Vander.
2. Travailler sur un thème **non publié**. Jamais `theme_publish` sans un oui.
3. Les écritures demandent un accord à l'écran : ne pas les lancer quand l'utilisateur dort.

## Ordre d'installation
Images dans Fichiers (noms exacts) → produits (unité = première variante, lot = deuxième) → pages → menus → thème → captures → réglages.

## Pièges déjà payés
- **La publication renvoie toute la copie de travail.** Le 15/12, un ancien `config/settings_data.json` a effacé le chat. Comparer ce fichier avec celui de Shopify avant, le relire après, garder `current.blocks`.
- **Tout affiché « Épuisé »** : le tarif de livraison du marché n'était rattaché à aucun entrepôt (`originLocationsToAdd` dans `marketUpdate`).
- La livraison se règle dans le **marché France**. Le seuil « offerte dès » est écrit aussi dans le thème : changer les deux.
- Shopify refuse en silence un modèle dont un réglage sort de sa plage.
- Une section n'accepte qu'un réglage « produit » : en mettre plusieurs dans une liste.
- Le lot existe à deux endroits (variante et fiche) : même prix partout, un seul envoyé à Google.
- Vérifier l'anglais oublié : bouton « Submit », e-mails, politique de confidentialité.
- Dans le panier : ajouter le lot d'abord, retirer l'unité ensuite. Il n'est jamais vide.

## Qualité
- Un seul grand mouvement par page, coupé si le visiteur demande moins d'animations (`prefers-reduced-motion`).
- Éviter le style « tout fait » : cartes identiques partout, dégradés, petits titres en majuscules au-dessus de chaque section.
- Capture téléphone **et** ordinateur de l'accueil, de la fiche et du panier **rempli**. Puis clics réels : choix, ajout, passage au lot, paiement.

## Leçons de PageLune (28/12/2026)
- Charger un thème vite : pousser les fichiers sur GitHub, puis `themeFilesUpsert` avec `body: {type: URL, value: <adresse raw du commit>}`. Attendre `job.done`, comparer les `checksumMd5`, puis `theme_bash` avec `action: rebase` avant toute capture.
- `{% block %}` est refusé dans un snippet, sans message d'erreur : le fichier manque simplement. Écrire du HTML simple.
- `productSet` ne met pas le produit en boutique : `publishablePublish`, sinon page 404.
- `{%- capture` au milieu d'une phrase mange l'espace d'avant : calculer plus haut, puis `{{ quand }}`.
- Bouton qui suit : surveiller le vrai bouton, pas toute la zone d'achat.
- Un bouton « Prendre les deux » ajoute vraiment les deux au panier, il ne remonte pas la page.
- Photos sur téléphone : la phrase va en bas, sinon elle cache le produit.
- Photo en trois états (éteinte, chaude, froide) alignés au pixel : la page s'éclaire au toucher, et seule après quelques secondes.
- Captures Shopify limitées : une à la fois, environ une par minute.
- Panier plein : impossible à capturer avec l'outil. Le rendre en local (liquidjs + `@tailwindcss/browser`), puis demander à l'utilisateur d'ajouter un article sur son téléphone.
- Prix barré d'un lot : la somme des vrais prix à l'unité, calculée par le thème, avec « à l'unité » écrit à côté. Le montrer sur la fiche, dans le panier et dans la fenêtre du panier.
- `pageUpdate` : le corps de page se déclare `String!`, pas `HTML!`. Un texte caché en position absolue dans une bande qui défile élargit la page : mettre `position:relative` sur son bloc.
- Vidéo de produit : refusée par Shopify pendant l'essai gratuit, il faut un forfait. Kling 3 Pro dans ElevenLabs : environ 3 400 crédits les 5 s en 1080p, image de départ = photo du site. Regarder chaque plan image par image et couper les déformations au montage.
- **Vouvoyer le client partout** (utilisateur, 29/12/2026 : « impossible de tutoyer »). Thème, pages, fiche, référencement, traductions, messages du script, e-mails.
