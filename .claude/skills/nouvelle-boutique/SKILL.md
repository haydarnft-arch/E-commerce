---
name: nouvelle-boutique
description: Monter une nouvelle boutique Shopify de A à Z avec les méthodes déjà utilisées pour Vander et TurtleZen (marque, textes, page produit, thème, panier, images, vidéos, SEO, Google Ads, e-mails, service client, papiers légaux, contrôle avant ouverture). À utiliser dès que l'utilisateur dit « nouvelle boutique », « on fait le site », « monte la boutique », ou demande une seule de ces étapes pour un nouveau produit.
---

# Nouvelle boutique

Demandé par l'utilisateur le 28/12/2026 : ne pas repartir de zéro. On reprend ce qui a servi pour Vander (vêtements) et TurtleZen (un seul objet), et on change la marque.
`CLAUDE.md` prime. La méthode de l'utilisateur ne se réordonne pas : Kalodata, Trendtrack, Trybe ou SideShift, Claude (textes, page, visuels, pub, service client, e-mails), Google Shopping puis P-Max et SEO, puis Meta.

**Ce que ces méthodes ne prouvent pas :** TurtleZen n'a encore rien vendu et Vander n'a pas de résultat noté ici. Elles font gagner du temps, elles ne garantissent pas les ventes. Après les premières ventes, corriger cette compétence avec les vrais chiffres.

## Interdits
- Boutique Vander et ses fichiers : lire et copier seulement, ne jamais modifier.
- Rien de publié, dépensé, commandé ou envoyé sans un oui clair. Tout reste en brouillon, boutique fermée par mot de passe.
- Pas de faux avis, faux prix barré, faux stock ni faux compte à rebours. Pas de promesse de santé.
- Dépôt public : pas de donnée personnelle, de photo de client ni de lien d'aperçu.
- Ne pas copier les pubs, photos ou textes d'un concurrent.

## Départ en une commande
```
python3 .claude/skills/nouvelle-boutique/demarrer.py <dossier> <prefixe> [--vetement]
# exemple : python3 .claude/skills/nouvelle-boutique/demarrer.py bracelet-garmin bg
```
Crée `creations/<dossier>/` avec les morceaux de thème, les e-mails et la liste d'ouverture, au nouveau préfixe. `A-CHANGER.md` y donne chaque ligne qui parle encore de l'ancienne marque. N'écrase jamais un dossier existant.

## Les étapes, dans l'ordre
| # | Étape | Fini quand | Guide |
|---|---|---|---|
| 1 | **Le produit tient-il ?** | total livré en France écrit, marge par vente avec `systeme/finance.py`, papiers, demande prouvée | plus bas |
| 2 | **Marque** : une idée, un nom, 4 couleurs, 2 polices, un ton, 5 règles | `IDENTITE.md` tient sur une page | `references/marque-et-textes.md` |
| 3 | **Textes** : accueil, fiche, questions, pages | chaque phrase donne envie ou lève un doute | idem |
| 4 | **Images**, puis vidéos si l'utilisateur les demande | produit identique au vrai, vu sur téléphone | `references/images-et-videos.md` |
| 5 | **Thème, fiche et panier**, sur un thème non publié | captures téléphone et ordinateur propres | `references/theme-shopify.md` |
| 6 | **Google** : SEO, fiches Shopping, campagne en pause | une page = un mot principal | `references/google-emails-sav.md` |
| 7 | **E-mails et service client** | 8 e-mails et 15 réponses adaptés | idem |
| 8 | **Loi et réglages** | aucune ligne « Bloquant » à non | `references/ouverture.md` |
| 9 | **Commande d'essai, puis ouverture** | commande et remboursement réussis, oui de l'utilisateur | idem |

Les étapes 2 à 7 ne demandent pas de SIRET (numéro d'entreprise). Demander dès l'étape 1 ce qui est long : réponse du fournisseur, papiers, SIRET, médiateur (personne neutre en cas de litige).

## Étape 1 : ne pas construire avant d'avoir
1. `grep` du produit dans tout le dépôt et `python3 systeme/base.py chercher` : déjà refusé, on s'arrête.
2. Le **total payé** pour un colis livré en France, taxes comprises (capture du panier ou devis). Pas le prix de l'annonce : le port décide.
3. La marge à 10 % de retours, seul et en lot. Le lot est souvent ce qui paie la pub.
4. La question « **qui paierait ce prix, et pourquoi ?** ». Une belle marge à un prix que personne ne paie ne vaut rien (erreur du 28/12 sur la lampe).
5. Papiers : CE, batterie, peau, enfant. Un doute = réponse écrite du fournisseur d'abord.
Trouver un produit : compétence `produit-google-ads`. Offre, prix, argumentaire et lancement : compétence `techniques-commerciales`.

## Manière de travailler
- Choisir une direction et la montrer finie. L'utilisateur juge sur capture, surtout sur téléphone.
- Commit, push et `docs/REPRISE.md` à chaque étape finie. Ce qui l'attend va dans une seule liste : `docs/A-FAIRE-PAR-TOI.md`.
- Une erreur corrigée sur une boutique s'ajoute dans le guide concerné, avec sa date.
