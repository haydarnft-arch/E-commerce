# Vander : direction visuelle

## La marque
Vander vend des vêtements homme réversibles au style « old money » : gilets, vestes, pantalons,
ensembles 2 et 3 pièces. Une face couleur, une face crème. Le site doit faire penser à une
maison de vêtements calme et sûre d'elle, pas à une boutique en promo.

## L'idée
**Deux faces.** Tout le site joue sur le contraste entre deux tons : le vert profond et la crème.
Dans chaque titre, un mot passe en italique : c'est « l'autre face » de la phrase
(« Deux looks. *Une seule pièce.* »).

## Couleurs
| Rôle | Nom | Hex |
| --- | --- | --- |
| Fond fort, sections signature | Vert Vander | `#1F3329` |
| Fond principal (toutes les pages) | Sable | `#E2D8C6` |
| Fond d'alternance, panier, champs | Crème | `#F5F0E6` |
| Texte, prix | Encre | `#1C211D` |
| Filets, bordures | Lin | `#C8B99F` |
| Pastilles « Promotion » seulement | Rouge | `#A3302A` |

Les sections alternent sable, crème et vert pour rythmer la page. Jamais deux sections vertes
à la suite.

## Typographie
- Titres : **Cormorant 600** (`cormorant_n6`).
- Accent : **Cormorant italique 600** (`cormorant_i6`), pour un seul mot ou groupe de mots par
  titre, écrit en `<em>` dans le texte du bloc.
- Texte : **Nunito Sans**, 16 px.
- Le gras (`<strong>`) souligne l'avantage clé d'un paragraphe (« réversibles », « livraison
  offerte »). Un ou deux passages par paragraphe, pas plus.
- Petites capitales espacées pour les surtitres et les liens « Tout voir ».

## Espacements
- Sections : 56 à 96 px en haut et en bas sur ordinateur.
- L'ouverture colle au haut de page, sans marge.
- Grilles produits : 16 px entre colonnes, 24 px entre lignes.

## Composants
- **Ouverture** (`sections/vander-ouverture.liquid`) : panneau vert au centre (titre, texte,
  boutons, promesse), entre deux photos portées qui mènent à leur produit avec nom et prix.
  Sur téléphone : le texte d'abord, puis les deux photos côte à côte.
- **Boutons** : plein crème sur fond vert, contour crème en second. Sur fond clair : plein vert.
- **Liens « Tout voir »** : majuscules, gras, soulignés, flèche qui glisse au survol.
- **Cartes produit** : nom en 600, prix en 700, couleur encre.
- **Glissez / Retournez** : comparateur avant/après du gilet kaki, côté kaki / côté crème.
- **Bandeau couleurs** : défilement des six teintes en Cormorant, grand corps.

## À faire / à éviter
- Faire : des photos portées ou à plat sur fond clair uni, recadrées haut (visage visible).
- Faire : un mot en italique par titre, pas plus.
- Éviter : le texte posé directement sur une photo (illisible) ; le mettre sur un aplat.
- Éviter : les faux prix barrés, les faux stocks bas, les faux avis.
- Éviter : écrire à la main un montant de paiement en plusieurs fois.

## Mouvement
- Courbe unique : `cubic-bezier(0.16, 1, 0.3, 1)` (`--vander-ease`).
- Ouverture : apparition en cascade du contenu au chargement (0,8 s).
- Sections suivantes : montée douce à l'entrée dans l'écran (`animation-timeline: view()`).
- Photos : léger zoom (1,03) au survol. Boutons : 0,97 à l'appui.
- Tout est coupé si le visiteur demande moins d'animations (`prefers-reduced-motion`).
