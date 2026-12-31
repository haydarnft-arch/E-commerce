# Vendre : le lot, la page, les mots

Méthodes et études : `techniques-commerciales`. Ici, ce qu'on applique sur ce site.

## Le lot
- **Variante 1 = le lot, variante 2 = l'unité.** Tout le thème compte dessus.
- **Chaque pièce a un rôle** : une pour vous, une pour l'autre côté du lit. Sans deuxième usage évident, chercher un autre lot (recharges, tailles, cadeau) plutôt que « x2 ».
- L'unité est vraiment en vente à son prix. Le prix barré est la somme des unités, **calculée par le thème**, avec « à l'unité » écrit à côté. Changer un prix dans Shopify change tout le site.
- Repère PageLune : unité 34,99 €, lot de 2 à 44,99 €. Marge par vente : 12,34 € et 16,64 € (`finance.py`, 10 % de retours). Le lot doit laisser plus d'argent que l'unité, sinon revoir les prix.
- Ne pas écrire « la 2e pour 10 € de plus » (refusé par l'utilisateur).
- Un cadeau réservé au lot, reçu le jour même par e-mail : `parcours.md`, partie 5.
- **Lot de 3, 10 ou 20** : le thème multiplie par 2 à plusieurs endroits. Suivre la partie 2 de `A-CHANGER.md`.

## Sur la page
1. Le premier écran du téléphone dit quoi, combien et comment acheter.
2. Une réponse près du bouton pour chaque frein : prix, délai, retour, sérieux.
3. Une vraie date de livraison plutôt qu'un nombre de jours. Réglages `_livraison_min` et `_livraison_max`, d'après la capture du panier fournisseur.
4. Toujours un bouton d'achat à portée, jamais deux fois le même à l'écran.
5. Deux façons d'acheter : panier, ou paiement direct.
6. Le panier rassure et félicite, il ne presse pas.

## Les mots
- **Bénéfice d'abord, détail ensuite** : « Lisez sans allumer la chambre. » puis comment ça marche.
- Une scène que le client a vécue : « Il dort. Vous, vous en êtes au chapitre 12. » Trouver la scène du nouveau produit et la reprendre partout.
- Phrases courtes, un peu de complicité, vouvoiement.
- Écrire 20 argumentaires, l'utilisateur en choisit 3 ou 4. Modèle : `creations/lampe-lecture/lancement/argumentaires.md`.
- Les 4 bulles de questions viennent des vrais doutes : avis des acheteurs chez le fournisseur (à lire, pas à recopier), questions des annonces.

## Jamais
Faux avis ou étoiles, avis du fournisseur, « X achetés », « Choix d'Amazon », faux stock, compte à rebours, prix barré inventé, promesse de santé, caractéristique non écrite par le vendeur, « CE » sans le document, vidéo d'ambiance présentée comme celle d'un client.
Ce que le vendeur ne donne pas (taille, poids, autonomie) ne s'écrit pas : le lui demander.
