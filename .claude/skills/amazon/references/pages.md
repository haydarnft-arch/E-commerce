# Les pages, bloc par bloc

Noms de fichiers avec le préfixe de la nouvelle marque à la place de `pl`.

## En-tête et pied (`layout/theme.liquid`)
1. Logo, compte, panier.
2. **Champ de question** à la place de la recherche : il ouvre la bonne réponse dans la page. Sans réponse, il propose d'écrire. Les synonymes sont dans `pl-boutique.js` (`sens`, `vides`) : **les réécrire pour chaque produit**.
3. Bande « Livraison incluse, entre le … et le … », cachée dans le panier.
4. Pied : « Retour en haut », aide, infos légales.

## Accueil (`index.liquid`)
1. Trois bannières qui défilent, une phrase chacune.
2. Carte du lot : photo, prix, économie, date, bouton d'achat direct.
3. Carte « où l'utiliser » : 4 petites photos.
4. Carte du geste signature.
5. Carte cadeau.
6. « Choisissez votre lot » : le lot, deux lots, l'unité (`pl-etal`).
7. Garanties, puis 3 questions.

## Fiche (`product.liquid`), dans cet ordre
| # | Bloc | Pourquoi |
|---|---|---|
| 1 | Lien vers la marque, « Nouveau » (la note prend sa place avec de vrais avis) | qui vend |
| 2 | Titre long : marque, nombre, objet, usage, puis les détails en gris | comprendre sans lire la suite |
| 3 | « Notre choix », prix à la pièce | pousse le lot |
| 4 | Galerie : lot d'abord, puis usages avec une phrase, vidéo en 2e place | envie |
| 5 | Bulles de questions | lève les 4 premiers doutes |
| 6 | Prix, retours, somme à l'unité barrée, économie, livraison datée | décider |
| 7 | Choix du format, lot coché d'avance | |
| 8 | Disponible, quantité, « Ajouter au panier », « Acheter maintenant » | agir |
| 9 | Vendu par, garantie, paiement, envoyer le lien | rassurer |
| 10 | Onglets collés : Détails, Explorer, Avis | |
| 11 | Deux lots prêts à acheter | monter le panier |
| 12 | Volets : points forts, spécifications, marque, contenu, livraison | |
| 13 | Galerie, sécurité et contacts du fabricant | obligatoire |
| 14 | Description illustrée, 4 détails, tableau « avec ce que vous avez déjà » | envie |
| 15 | Questions et réponses, puis avis | |
| 16 | Bouton qui suit, caché quand un vrai bouton d'achat est à l'écran | |

Le tableau compare à un **objet courant**, jamais à une marque.

## Panier (`cart.liquid`) et fenêtre du panier (`layout/theme.liquid`)
1. Bandeau vert : « Bon choix : vous économisez … » (`pl-compte`, `bravo: true`).
2. Avec une seule unité : proposer de passer au lot (`pl-mieux`). Le script ajoute le lot, puis retire l'unité : le panier n'est jamais vide.
3. Détail : prix à l'unité barré, avantage du lot, livraison incluse, total, date.
4. « Passer la commande (1 article) ».
5. Dessous : photo et ce que l'objet va changer, garanties, lot à offrir, 3 questions (`pl-suite-panier`).

La fenêtre du panier montre les mêmes prix que la page.

## À ne pas casser
Garder les noms des morceaux que Shopify recharge seul : `product-form`, `product-title`, `cart-items`, `cart-drawer`, `cart-count`, `cart-drawer-count`, `cart-drawer-footer`. Sans eux, le choix du format et les quantités ne marchent plus.
