# À valider avant d'ouvrir la boutique (26/12/2026)

La boutique d'essai est fermée au public et n'encaisse rien. **Ne pas ouvrir tant qu'une ligne « Bloquant » est à non.**
Règles et sources officielles, avec les liens : [7-risques-et-corrections.md](../lancement/7-risques-et-corrections.md).

## Bloquant : le produit

| À faire | Fait ? |
|---|---|
| Déclaration de conformité (le document derrière le logo CE) : bon modèle, bon fabricant, date, signature | non |
| Logo CE et référence du modèle vus sur l'appareil | non |
| Rapport de sécurité de la batterie | non |
| Notice et avertissements en français | non |
| Notice reçue du vendeur : durée d'une séance, arrêt automatique, âge minimum, contenu de la boîte. Pas de masseur de test (ta décision) : rien n'est donc essayé par nous | non |
| Fabricant (« Pingyang Ouning… ») et responsable en Europe (« COOL BUYING SL ») confirmés, avec adresse et e-mail. Noms lus sur l'annonce du fournisseur : **pas vérifié** | non |

Règle : l'offre en ligne doit donner le fabricant, le responsable européen, l'image et les avertissements ([règlement 2023/988](https://eur-lex.europa.eu/eli/reg/2023/988/oj/fra), Officiel, repris du document 7).

## Bloquant : photos et avis

| À faire | Fait ? |
|---|---|
| **Photos des acheteurs du fournisseur : accord manquant, à retirer ou remplacer avant ouverture** | non |
| Accord écrit du fournisseur pour ses photos (épaule, dos, mollet). La femme de profil est reconnaissable | non |
| Usage sur le genou autorisé par la notice (photo et texte sur le site) | non |
| Section « Avis fournisseur » : supprimée le 26/12 | fait |

- **Pour masquer d'un clic :** Shopify, Boutique en ligne, Personnaliser, Paramètres du thème, « Avant l'ouverture ». Deux cases : avis et photos. Bascule testée sur l'ancienne version, pas refaite sur celle-ci. Dans le thème, la rubrique s'appelle « TurtleZen, avant l'ouverture ».
- Masquer ne suffit pas pour les fichiers : supprimer aussi `client-*.jpg` dans Contenu, Fichiers.
- Ne jamais envoyer ces avis à Google ([Google](https://support.google.com/merchants/answer/6098512?hl=en), Officiel, repris du document 7).

## Bloquant : toi et la loi

| À faire | Fait ? |
|---|---|
| SIRET, puis nom, adresse, e-mail et téléphone dans Mentions légales, À propos, Contact, CGV et Confidentialité | non |
| Nom « TurtleZen » : [INPI](https://data.inpi.fr), [TMview](https://www.tmdn.org/tmview/), nom de domaine. **Pas vérifié par nous** | non |
| Modèle peut-être protégé : chercher « massager » dans [DesignView](https://www.tmdn.org/tmdsview-web/) | non |
| **« Renoncer au contrat ici » : formulaire écrit et envoyé au thème (27/12), pas encore relié à la page ni testé ; l'accusé peut partir à la main le jour même (texte relu le 27/12, voir document 7).** Installer et tester la vraie fonction : nom, numéro de commande, e-mail, confirmation, accusé de réception ([économie.gouv](https://www.economie.gouv.fr/particuliers/vente-distance-droit-retractation), Officiel, repris du document 7) | non |
| Frais et adresse de retour décidés | non |
| Médiateur (personne neutre qui règle les litiges) signé et affiché | non |
| Numéros de recyclage : appareils électriques, piles, emballages | non |
| Bandeau cookies avec « Tout refuser » aussi visible que « Tout accepter » | non |
| CGV et confidentialité relues, encadré officiel des garanties ajouté | non |
| Politique de confidentialité automatique de Shopify : encore en anglais (`/policies/privacy-policy`), à remplacer dans Paramètres, Politiques | non |
| Assurance responsabilité civile professionnelle | non |

## Réglages Shopify

- [ ] Nom de la boutique dans Paramètres, Général : TurtleZen. La boutique d'essai y porte encore l'ancien nom provisoire (paiement et e-mails).
- [ ] Délai de livraison connu, puis marqueurs jaunes remplacés partout.
- [ ] Champ « Distributeur » des deux produits : mis à « Fabricant à confirmer ». Le remplacer par la vraie marque lue sur l'appareil, sinon la laisser non déclarée. Ne pas inventer. Google peut lire ce champ.
- [x] Livraison : vérifiée dans la vraie boutique le 27/12. Une seule zone, France, « Livraison incluse » à 0 €. Seul le marché France est actif. Reste à le voir sur la page de paiement, avec la commande d'essai.
- [ ] Le Duo existe en deux endroits : choix sur la fiche principale et fiche à part. Même prix partout ; n'en envoyer qu'un à Google.
- [ ] Langue : la vraie boutique est réglée en français, seule langue active (vérifié le 27/12). Reste à voir les e-mails et la page de paiement en vrai.
- [ ] Commande d'essai complète : unité et Duo, total, e-mail reçu. **Pas encore testée.**
- [ ] Plus aucun passage en jaune sur le site.
- [ ] **Supprimer l'essai visuel** (`snippets/tz-essai.liquid` et sa ligne dans `layout/theme.liquid`) : faux avis, prix barrés, compteurs.
- [x] Articles 1 et 2 (brouillons Shopify) : prix passé à 69,99 € (26/12).
