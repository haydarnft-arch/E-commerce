# E-mails TurtleZen : écrits, 26/12/2026

Neuf e-mails prêts dans `emails/` (un fichier `.html` chacun, à coller dans Shopify). Pour changer un texte : `emails/faire.py`, puis `python3 emails/faire.py`. Rien n'est branché ni envoyé.

| N° | Quand | Objet | Rôle | Qui le reçoit |
|---|---|---|---|---|
| 1 | À l'achat | C'est fait, ta tortue se prépare | Rassurer, donner le délai et les droits | Tout acheteur |
| 2 | À l'expédition | Elle est en route (doucement) | Suivi, éviter « où est mon colis ? » | Tout acheteur |
| 3 | À la livraison | Ton premier soir avec elle | Bien l'utiliser, donc moins de retours | Tout acheteur |
| 4 | 10 jours après la livraison | Alors, elle se tient bien ? | Vrais retours, problèmes vus tôt | Tout acheteur sans litige en cours |
| 5 | 1 h après un panier laissé | Elle t'attend dans ton panier | Finir l'achat | **Seulement s'il a coché oui** |
| 6 | Le lendemain | Une question avant de l'adopter ? | Lever les doutes | Idem, s'il n'a pas acheté |
| 7 | À l'inscription | Bienvenue dans la carapace | Première visite | Inscrits |
| 8 | Vendredi 29 janvier, une fois | Le Trio s'arrête dimanche soir | Vraie fin de l'offre | Inscrits qui n'ont pas acheté |
| 9 | 30 jours après la livraison | Qui te l'a déjà piquée ? | Deuxième achat | Clients qui n'ont pas dit non |

**Règles d'envoi :** un achat arrête 5, 6, 7 et 8. Un problème ouvert au service client arrête 4 et 9. Jamais deux e-mails de vente à moins de 48 h, sauf 5 et 6.

## La loi, en trois lignes
- Vendre par e-mail à un particulier demande son accord avant, avec une case **non cochée d'avance** ([CNIL](https://www.cnil.fr/fr/communication-electronique-quelles-regles), Officiel, lu en extrait).
- Un rappel de panier est de la publicité : il faut cet accord ([CNIL, questions sur les pixels](https://www.cnil.fr/fr/faq-recommandation-pixels-courriers-electroniques), Officiel, lu en extrait). Donc 5 et 6 partent aux inscrits seulement.
- Un client peut recevoir une offre pour un produit semblable s'il a été prévenu au moment de l'achat et peut refuser à ce moment-là puis dans chaque message (même page). C'est le cas de l'e-mail 9 : **la phrase de prévention doit être visible au paiement.**

## Ce qu'on regarde
Commandes venues de chaque e-mail, désinscriptions et réponses. Pas le taux d'ouverture : il est faussé par certaines messageries. Premier essai quand il y aura assez d'envois : l'objet du n° 5, « Elle t'attend dans ton panier » contre « Tu l'as laissée en chemin ».

## À faire à l'ouverture (Claude prépare, l'utilisateur colle ou valide)
1. Créer l'adresse e-mail TurtleZen et compléter le pied de page.
2. Remplacer `[PHOTO …]` par les adresses des photos de la boutique et `[NUMERO DU TRIO]`.
3. E-mails 1 à 3 : Notifications de Shopify. 4 à 9 : automatisations et campagne de Shopify. Prix de l'outil : **à vérifier avant de l'activer**.
4. **Envoyer chaque e-mail à soi-même** : les champs automatiques (prénom, suivi, panier) ne sont pas testés avec une vraie commande.
