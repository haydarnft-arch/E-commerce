# Le parcours complet, du produit au verdict de la pub

Méthode suivie pour PageLune du 28 au 31/12/2026. Rien n'est encore prouvé par des ventes.

## Ce que l'utilisateur envoie
Une phrase suffit : « skill Amazon, nouveau produit : … ». Il joint le lien ou les captures de l'annonce, et la **capture du panier fournisseur livré en France pour 1 et pour 2 objets**.
Le reste, le proposer soi-même : prix, nom, phrase, photos. Tout ce qui manque se demande en un seul message, puis on avance sur ce qui n'est pas bloqué.

## Les 9 temps
| # | Temps | Fini quand |
|---|---|---|
| 1 | **Avis franc** sur le produit | il a dit oui en connaissant la marge et le risque |
| 2 | **Chiffres** (`outils/chiffres.py`) | prix du lot et de l'unité choisis par lui |
| 3 | **Nom** | libre en .fr, .com, INPI, TMview et en recherche web ; vérifié AVANT de construire |
| 4 | **Site** (`SKILL.md`, étapes 1 à 6) | captures propres |
| 5 | **Cadeau** utile, reçu par e-mail | fichier prêt, bloc collé dans l'e-mail de commande |
| 6 | **Test des 5 secondes** | une personne qui ne connaît rien dit ce que c'est, combien il y en a et le prix |
| 7 | **Ouverture** (`A-VALIDER.md`) | aucune ligne « Bloquant » à non |
| 8 | **Pub Google, 7 jours** | verdict écrit |
| 9 | **Décision** : augmenter, garder, corriger ou arrêter | il a dit oui |

Ne pas attendre le SIRET, l'échantillon ou le vendeur pour les temps 2 à 6. Demander dès le premier jour ce qui est long : papiers du vendeur, réponse écrite sur le contenu du carton, taille, poids, autonomie.

## 2. Les chiffres, une commande
```
python3 .claude/skills/amazon/outils/chiffres.py --prix-lot … --achat-lot … --prix-un … --achat-un … [--clic 0.40 --jour 30 --jours 7]
```
Donne la marge du lot et de l'unité, les ventes à atteindre, le coût maximum par vente et le ROAS minimum (ventes ÷ dépense) à lire dans Google. Une « ATTENTION » se dit avant de construire.
Repère PageLune : lot 44,99 €, marge 16,64 €, 16 ventes sur 525 clics pour rembourser la pub.

## 5. Le cadeau
- Il répond à l'attente de la livraison : le client reçoit quelque chose le jour même. Lié à l'usage de l'objet, réservé au lot.
- Contenu à nous ou libre de droits (PageLune : 7 nouvelles du domaine public, `creations/lampe-lecture/recueil/faire.py`). Fichier dans Shopify, Contenu, Fichiers.
- Dans le thème : carte dans le panier seulement (`-offre`), une ligne dans `-compte`, quelques mots sur la fiche et l'accueil. Pas de cadeau trouvé : retirer ces quatre endroits.
- E-mail : bloc sur le modèle de `creations/lampe-lecture/lancement/emails/pagelune-histoires.liquid`, avec **le numéro de la nouvelle variante « lot »**. L'utilisateur le colle dans « Confirmation de commande » avant d'ouvrir, sinon on promet un cadeau qui n'arrive pas.

## 8. La pub
Google Shopping standard, clic réglé à la main, France, créée en pause. Modèle : `creations/lampe-lecture/lancement/google-ads.md`.
- Les réglages de PageLune (0,40 € le clic, 30 € par jour, 7 jours, aucun mot exclu) sont **ses choix pour ce produit** : les proposer comme départ, il décide.
- Titre de l'annonce : « Lot de 2 … », posé dans Google Merchant Center sur la variante du lot. Pas dans le titre du produit Shopify : l'acheteur d'une seule pièce lirait « lot de 2 » au paiement.
- Photo : les deux objets se voient tout de suite en petit, sans texte dessus.
- Mettre le clic « à fond » amène plus de monde, pas plus d'argent : chaque clic doit rapporter plus qu'il ne coûte.
- Un seul produit pendant le test. Un autre objet s'ajoute plus tard, dans le panier ou par e-mail.

Chaque soir, il donne dépense, clics, paniers, ventes et dit où ça bloque, puis on compare :
```
python3 systeme/soir.py --depense … --clics … --paniers … --lots … --seules … --prix-lot … --marge-lot … --prix-un … --marge-un …
```

## 9. Après 7 jours
Avec les chiffres de `chiffres.py` :
| Ventes | On fait |
|---|---|
| sous `ventes_equilibre` | ne pas augmenter ; corriger une seule chose (`verdict-campagne` dit laquelle) |
| autour de `ventes_equilibre` | garder le même budget une semaine de plus, chercher un clic moins cher |
| `ventes_pour_augmenter` ou plus | budget par jour augmenté d'un tiers (30 à 40 €), une semaine, puis on recommence |

Augmenter le **budget par jour**, jamais le prix du clic en même temps. Garder de quoi payer le fournisseur : l'argent des ventes arrive après. Le tiers et le seuil sont une règle de prudence à nous, pas une règle de Google.
Perte acceptée : noter **avant** de lancer la somme maximum qu'il peut perdre. Arrêt si le coût par vente ne baisse pas pendant deux semaines.
À la fin, corriger ce guide avec les vrais chiffres.
