# TurtleZen : l'identité

**L'idée :** le produit est l'interface. On allume la tortue, elle pétrit. Tout le reste est calme.

## Couleurs

| Nom | Code | Où |
|---|---|---|
| Carapace (principale) | #17483A | grands fonds, titres sur clair, boutons ordinaires |
| Écume (secondaire) | #DDEFE3 | fonds clairs, texte sur Carapace |
| Chaleur (action) | #FF8A3D, texte #0E2A22 | boutons d'achat et chaleur de la tortue, rien d'autre |
| Nuit (texte) | #0E2A22 | texte courant, sur blanc ou Écume |

Contrastes calculés (minimum visé 4,5) : Écume sur Carapace 8,66 ; Nuit sur Chaleur 6,52 ; Carapace sur blanc 10,37 ; Nuit sur Écume 12,77.
Le jaune #FFD84D ne sert qu'aux passages à compléter. Il disparaît à l'ouverture.

## Polices (bibliothèque Shopify, pas de Google Fonts)

- **Titres : Unbounded 700.** Large, ronde, lente.
- **Texte : Instrument Sans 400 et 700.** 17 px sur téléphone, jamais sous 14 px, sauf « Animation d'illustration » (12 px).

## Logo

Une carapace vue de dos, deux petites mains, puis TurtleZen en un mot. Fichiers dans `theme/logo/` :
`logo-carapace.svg` (fond clair), `logo-ecume.svg` (fond sombre), `signe.svg`, `favicon.svg` (icône d'onglet).
Hauteur minimum : 24 px. Pas d'ombre, pas de contour, jamais en orange.

## Ton

Tutoiement, phrases courtes, humour lent. On se moque de la vitesse, jamais du client. Pas de promesse de santé.
« Rien ne presse. Sauf ses mains. » / « Rien ne sert de courir. »

## Les 5 règles

1. L'orange veut dire « acheter » ou « ça chauffe ». Ailleurs, il est interdit.
2. Une seule grande animation par page : la tortue. Le reste ne bouge que si on le touche.
3. Le vrai masseur en photo, jamais une tortue dessinée à sa place.
4. Le prix et le bouton d'achat se lisent sans attendre l'animation.
5. Une blague par section, puis l'information claire.
