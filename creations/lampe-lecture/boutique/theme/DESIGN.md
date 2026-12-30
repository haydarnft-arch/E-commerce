# PageLune

Une petite boutique, un seul objet : le duo de lampes de lecture à pince. « Encore une page. »

- Couleurs : Nuit #182342 et Nuit bleue #23305C, Drap #E9EDF7, blanc, texte Encre #1A2140. Jaune Lampe #F6C945 : acheter, ou la lampe allumée. Rien d'autre.
- Police : Fira Sans 400 et 700 partout, 16 px (la plus proche d'Amazon Ember, qui n'est pas libre).
- Un seul grand mouvement : la section sombre qui s'éclaire quand on touche la lampe (`pl-scene`). Si personne n'y touche, elle s'allume seule.
- Les photos de nuit se fondent dans le fond Nuit, le texte se pose dans le mur sombre au-dessus.
- Pas de petit titre au-dessus des titres, pas de mot en italique ou coloré, pas de majuscules.
- Le duo est toujours choisi en premier. Prix et bouton lisibles sans attendre l'animation.
- Jamais : avis inventé, prix barré, faux stock, compte à rebours, « rechargeable », promesse sur les yeux ou le sommeil.

## Fiche produit (28/12/2026)
Structure d'une fiche Amazon, demandée par l'utilisateur : dense, fond blanc, liens bleus, deux boutons arrondis (jaune : panier, orange : achat direct), onglets collés en haut. Nos couleurs, nos photos et nos textes. Ne pas revenir aux grandes sections plein écran au-dessus des détails.

## Tout le site façon place de marché (28/12/2026, demande de l'utilisateur)
En-tête : logo, champ de question jaune, bande de livraison datée. Accueil : bannières qui défilent, cartes blanches sur gris, lots à faire défiler. Panier : bandeau vert de l'économie, prix à l'unité barré (69,98 €, soit 2 × 34,99 €), récapitulatif, photo, garanties, duo à offrir, questions. Pied : « Retour en haut ». Le prix barré n'est juste que si la lampe seule se vend vraiment 34,99 € : si ce prix change, il se recalcule seul. Extraits `pl-gestes`, `pl-pourquoi-deux` et `pl-fin` : plus utilisés.
- Vouvoiement partout, sans exception (utilisateur, 29/12/2026).

## Essayer dans le noir et pacte (30/12/2026)
- `pl-noir` : la seule fenêtre plein écran. Tout bouton `data-noir="chaude|froide|deux"` l'ouvre, le lien `#noir` aussi. Garder « Simulation » et le bouton « Éteindre » en plus du cordon. « Tu éteins ? » est une parole entre deux personnes, pas une adresse au client.
- `pl-pacte` : bonus gratuit. Aucun prénom envoyé ni enregistré, la carte est donnée sans achat.
- `pl-offre` : ce que contient la commande, une seule carte, juste au-dessus du bouton. Le cadeau est réservé au duo. Ne jamais lui inventer une valeur en euros.
- Photo principale de la fiche : rien dessus. Les boutons « Essayer dans le noir » et « Voir la vidéo » sont dessous (`pl-deux-boutons`).
