# Design : police, couleurs, formes

Tout est dans `theme/assets/<marque>.css`. La partie « Style grande place de marché », vers la fin, l'emporte sur le début du fichier : changer là d'abord.

## Police
- **Fira Sans** partout, titres et texte (`fira_sans_n4` dans `config/settings_data.json`). C'est la plus proche de celle d'Amazon, qui n'est pas libre.
- Deux graisses seulement : 400 et 700. Titres 700. Titre long de la fiche, prix et boutons : 400, c'est ce qui donne l'allure « place de marché ».

| Texte | Taille |
|---|---|
| Courant | 16 px |
| Petit | 15 px |
| Titre long de la fiche | 17 px au téléphone, un peu plus sur ordinateur |
| Titre de bloc | 22 px |
| Titre de carte sur l'accueil | 21 px |
| Prix | 44 px, centimes en petit et en haut (`-prix`) |

## Couleurs
| Rôle | PageLune | Pour une autre marque |
|---|---|---|
| En-tête et pied | #182342 | la couleur foncée de la marque |
| Bande de livraison | #2b3a66 | la même, un cran plus claire |
| Fond du site | #e3e6e9 | garder |
| Cartes | blanc | garder |
| Texte | #0f1111 et #1A2140 | garder |
| Liens | #1f5fa0 | garder un bleu |
| Ajouter au panier | #ffd42e | garder (choix de l'utilisateur) |
| Acheter maintenant | #ffa41c | garder (choix de l'utilisateur) |
| Économie | texte #12310a sur #a8e08e | garder |
| Disponible | #137333 | garder |

Le jaune sert à acheter, et rien d'autre. Texte lisible : contraste de 4,5 au moins.
À changer aussi : `config/settings_data.json` (palette), `assets/favicon.svg`, `snippets/<préfixe>-logo.liquid` (le dessin est une lune sur un livre) et les couleurs écrites dans `password.liquid`.

## Formes
- Boutons en pilule (`border-radius:99px`), 48 à 50 px de haut, pleine largeur sur téléphone.
- Cartes blanches presque carrées (4 px) sur fond gris. Page dense, peu de vide : c'est voulu.
- Questions en bulles bleu pâle, sur deux lignes qui défilent.
- Zone à toucher : 44 px au moins.
- Pas de petit titre au-dessus des titres, pas de majuscules partout, pas de dégradé décoratif.
- Un seul grand mouvement sur le site, coupé si le visiteur demande moins d'animations.

## Le geste signature
Sur PageLune, on touche la lampe et la page s'éclaire (`-scene`, `-bulles`, bouton « Allumer la lampe »). **C'est propre à une lampe.** Pour un autre objet, trouver son propre geste avec trois photos alignées au pixel (fermé, ouvert, utilisé ; avant, pendant, après) ou l'enlever proprement :
- fiche : `-bulles`, le bouton `data-montre` et le bloc `-essaie` avec `-teinte-texte` ;
- accueil : la carte « Choisissez votre lumière » et `url_teintes` ;
- script : le premier bloc et `data-montre`.
