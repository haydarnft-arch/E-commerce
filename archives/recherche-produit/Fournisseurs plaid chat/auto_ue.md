# Automatisation côté UE : broderie du prénom + Shopify (22/12/2026)

« Lu » = lu sur la page du vendeur. « Pas vérifié » = extrait de recherche ou hypothèse. Personne contacté, aucun compte créé.

## Verdict
1. **Aucun service UE « sans stock » prouvé** ne brode un prénom sur un plaid sherpa épais. Les 7 pistes ouvertes sont tranchées plus bas.
2. **N'importe quel atelier peut devenir automatique pour toi** : l'application Shopify **Order Automator** (10 $/mois) lui envoie la commande avec le prénom et l'adresse. L'atelier colle le numéro de suivi dans un lien, et Shopify prévient le client.
3. **Dokeraa (Angers) est la meilleure piste tout-en-un** : stocke tes plaids nus, brode à l'unité dans ses locaux, expédie, se relie à Shopify. Prix, minimum mensuel et passage du prénom : à demander.
4. **Le blocage n'est plus la technique** : c'est le prix de la broderie, et le plaid épais acheté à moins de 300 €.

## Les 3 options

### Option 1 : atelier classique + Order Automator (la seule chiffrable)
- Application : https://apps.shopify.com/order-automator — lu : offre Core 10 $/mois (environ 8,70 €), essai 14 jours, 4,8/5 sur 119 avis ; e-mails aux fournisseurs et saisie du suivi par le fournisseur compris.
- **Prénom : prouvé.** Le guide officiel donne `{properties}` = ce que le client a écrit en ajoutant au panier, et `{shipping_address}`. https://support.orderautomator.com/article/39-notification-variables
- **Suivi : prouvé.** L'atelier clique sur le lien reçu, tape le numéro, sans compte Shopify ; la commande passe en « expédiée » et le client est prévenu. https://automatorapps.dev/blog/send-shopify-orders-to-dropship-suppliers
- Reste manuel : l'atelier recopie le prénom sur sa machine et saisit le suivi. **Toi : rien par commande.** L'essai est à faire avec une vraie commande test.
- Atelier au prix connu : Brode Stick (Saint-Priest), brode ton plaid : 13 € en lettres de 6 cm, 10 € en 5 cm, logo dès 7 €, + 4 € si support difficile (lu). https://brodestick.fr/broderie-personnalisee-sur-vos-articles/
- À obtenir de lui : garder 10 à 20 plaids, expédier au client en colis neutre, facturer au mois. Rien de cela n'est écrit.
- Variante : WeBrod (Tourcoing), se présente comme sous-traitant des marques, dès 1 pièce pour un prénom, textile fourni accepté, expédition ou navette (lu) ; 15 € au prix public, tarif pro sur devis. https://www.webrod.fr/nos-prestations-sous-traitance-broderie-xsl-411_493.html

### Option 2 : Dokeraa, logisticien e-commerce qui brode (Angers)
- Broderie à l'unité ou en série ; 3 à 5 jours ouvrés en moyenne après accord sur devis et prototype (lu) ; produits nus stockés d'avance (extrait). Linge de maison et flanelle de coton cités ; sherpa et plaid non cités. https://dokeraa.com/solutions/services-a-valeur-ajoutee/personnalisation-broderie-2/
- Shopify nommé, liaison par simple clé ; numéros de suivi dans leurs données (lu). Retour automatique du suivi **dans Shopify** et lecture du prénom : non écrits. https://dokeraa.com/solutions/solutions-informatiques/
- Prix et minimum : non publiés. Risque : beaucoup de logisticiens demandent 200 à 500 commandes par mois ou 300 à 800 € (Pas vérifié, blog Logily : https://logily.fr/tarif-logistique-ecommerce-2026/).

### Option 3 : GDLogistique (Ferrières-en-Gâtinais)
- Machines à broder 10 couleurs (lu : https://www.gdlogistique.fr/personnalisation) ; **pas d'engagement de durée** (lu : https://www.gdlogistique.fr/atouts).
- Son formulaire de devis commence à « 0 à 250 envois » par mois : bon signe pour un petit vendeur, pas une preuve d'accord (lu). https://www.gdlogistique.fr/tarifs
- Liaison par API (connexion directe entre logiciels) à « tous les e-shop », personnalisation prévue dans leur logiciel ; Shopify pas nommé (lu). https://www.gdlogistique.fr/logecom
- Expédition sous 48 h : extrait seulement. Prix, plaid, prénom automatique, retour du suivi : à demander.

Réserves : **Berry Services** (Indre), prénom brodé sur tes articles, envoi direct au plus tard le lendemain (lu), Shopify et prix non dits, https://www.berryservices.fr/finition-conditionnement/personnalisation ; **Logtex** (Saint-Chamond), broderie à l'unité dans un atelier sur un de ses sites (lu), clients de taille Le Slip Français, donc sans doute trop gros pour nous, https://www.logtex.fr/personnalisation-produits/ ; **VDS** (Allemagne), voir plus bas.

## Calcul, option 1 (stock UE, avant publicité)
Reste = prix − 14,3 % − plaid rendu − broderie − préparation − transport − 2 €.
Hypothèses : préparation offerte par l'atelier (à demander) ; Colissimo domicile 10,09 € jusqu'à 1 kg, 11,79 € jusqu'à 2 kg (tarif repris de brodeurs.md). Non comptés : application (8,70 € par mois, soit 0,29 € par commande à 30 commandes), envoi des plaids à l'atelier, frais uniques du logo, supplément « support difficile » de 4 €.

| Plaid | Plaid rendu | Broderie | Transport | Reste, prénom seul | Reste, prénom + logo à 7 € |
|---|---|---|---|---|---|
| Petit 70×100 à 54,90 €, stock Chine D&H | 11,04 € (hypothèse) | 10 € | 10,09 € | **13,92 €** | 6,92 € |
| Grand 150×200 à 74,90 €, stock Chine D&H | 17,76 € (hypothèse) | 13 € | 11,79 € | **19,64 €** | 12,64 € |
| Grand 150×200, miko (Allemagne, 430 g/m²) | 28,83 € + port | 13 € | 11,79 € | **8,57 €** moins le port | 1,57 € moins le port |

- D&H annonce 200-300 g/m² : **probablement trop fin** face à Les Razpoukets. miko est épais, mais couleurs à vérifier et marge trop faible.
- 20 grands D&H = 355 € : au-dessus de la limite de 300 € ; 16 pièces = environ 284 €, si le prix et le transport supposés tiennent.
- **Le logo doit être brodé à l'usine** (ou remplacé par une étiquette cousue) : l'atelier français ne fait que le prénom. Surcoût d'usine à ajouter.
- Options 2 et 3 : non calculables sans devis. Pour garder 20 € avant pub sur le grand D&H : broderie + préparation ≤ **12,64 €** ; sur le petit D&H, ≤ **13,92 € pour garder 10 €**.

## Services UE à la demande : ce qui était resté ouvert
| Service | Décision | Preuve |
|---|---|---|
| VDS Fulfillment | **Possible, pas prouvé pour un petit** | Lu : brode des plaids et des prénoms, commandes importées par API, état renvoyé à Shopify. Prénom Shopify, stockage de tes plaids, minimum, prix : non dits. https://vds-fulfillment.com/loesungen/personalisierung/ |
| Popcustoms | **Non, sauf preuve écrite** | Vend un plaid **coton** enfant 80×100 à prénom brodé (extrait ; page en erreur 503), pas du sherpa. Usine en Espagne annoncée, mais aucun plaid brodé rattaché à elle. https://apps.shopify.com/popcustoms |
| Printful (Riga) | **Non** | Plaids faits à Riga = imprimés (lu : https://www.printful.com/de/fotodecke-gestalten). Le sherpa brodé coûte 46,82 $ et un client allemand dit qu'il part des USA. Le prénom demanderait en plus une saisie à la main (extrait de l'aide Printful). |
| Printify | **Non** | Plusieurs plaids brodés avec prénom possible, mais aucun atelier UE trouvé pour eux. |
| Gelato | **Non d'après les sources lues** | Broderie sur vêtements, bonnets, casquettes, sacs ; plaid jamais cité. Son site bloque (403). Source secondaire : https://hackceleration.com/de/labs/funktion/print-on-demand-stickerei |
| Shirtee | **Non** | Deux plaids 100×150, affichés sans broderie, alors que les articles brodés le disent dans leur nom (lu sur la plus grande partie de la page). https://shirtee.cloud/print-on-demand-products/ |
| Spreadconnect | **Non d'après les extraits** | Un « Fleece Blanket » a existé ; aide sur une impression désactivée. Aucun plaid brodé trouvé ; aide bloquée (403). |
| TPOP | **Non trouvé** | Ni plaid ni broderie dans les extraits ; catalogue inaccessible (404). Non prouvé à 100 %. |
| Brandsky (Allemagne) | À écarter pour l'instant | Broderie dès 1 pièce et suivi automatique vers Shopify (lu), mais aucun plaid cité. https://brandsky.io/shopify |

## Applications Shopify comparées (prix lus sur l'App Store ou l'aide Shopify)
| Outil | Prix | Envoi auto | Prénom | Suivi revient seul |
|---|---|---|---|---|
| **Order Automator** | 10 $/mois | Oui | **Oui, écrit dans le guide** | **Oui, l'atelier remplit un lien** |
| [SupplySync](https://apps.shopify.com/supplier-portal) | Gratuit 1 atelier, sans e-mail ; 5 $ avec e-mail | Oui, portail atelier | Pas dit | Oui ; 5/5 sur 6 avis seulement |
| [VendorSplit](https://apps.shopify.com/vendorsplit) | Gratuit 15/mois ; 19 $ | Oui | Pas dit | Oui en payant ; aucun avis |
| [Smart Notifications](https://apps.shopify.com/smart-notifications) | 19 $ ; fichier CSV dès 29 $ | Oui | Pas dit clairement | Non indiqué |
| [Order Trigger](https://apps.shopify.com/order-trigger) | 20 $ pour 100 e-mails | Oui | Pas dit | Non indiqué |
| [Dropday](https://apps.shopify.com/dropday-io) | 45 $ | Oui (e-mail, FTP, API) | Pas dit | Pas dit |
| [Fulfilleo](https://apps.shopify.com/fulfilleo) | 9 $ pour 100 envois | Non, retour seulement | Sans objet | Oui, depuis un fichier de l'atelier |
| [Order Printer Pro](https://apps.shopify.com/order-printer-pro) | Gratuit jusqu'à 50 commandes/mois | Envoi à un atelier pas dit | Pas dit | Non |
| [Shopify Flow](https://help.shopify.com/en/manual/shopify-flow) (Officiel) | Gratuit dès Basic | Oui, e-mail à adresse fixe, [prévu surtout pour l'équipe](https://help.shopify.com/en/manual/shopify-flow/reference/actions/send-email) | Possible selon un marchand, à tester | Non |
| [Service d'expédition personnalisé Shopify](https://help.shopify.com/en/manual/fulfillment/fulfilling-orders/custom-fulfillment) (Officiel) | Pas de prix indiqué | Oui si l'option automatique est activée | Prévu, mais un marchand signale qu'il ne s'affiche pas | **Non, saisie par toi** ; commande marquée expédiée trop tôt |

Écarté : Order2Supplier n'est plus sur l'App Store. L'ancienne application Shopify Order Printer n'est plus à l'adresse testée.
Ces outils envoient nom et adresse du client à l'atelier : à écrire dans la politique de confidentialité.

## Recommandation unique
**Order Automator + un atelier français qui garde 10 à 16 plaids au logo déjà posé.** Ne rien acheter avant l'accord écrit de l'atelier (stockage, colis neutre, prix) et un échantillon de plaid épais.
Envoyer la même demande de devis à Dokeraa et GDLogistique : si l'un accepte sans gros minimum, le préférer.

## À demander aux ateliers
1. Gardez-vous 10 à 20 plaids à nous ? Prix par mois ? Minimum de commandes ou de facturation ?
2. Prix tout compris : prénom différent sur plaid flanelle + sherpa, préparation, colis sans votre marque, envoi 1 et 2 kg à domicile et en relais ?
3. Supplément « support difficile » ? Frais de fichier par prénom ?
4. Dokeraa, GDLogistique, VDS : le texte écrit par le client dans Shopify (« line item property ») arrive-t-il seul ? Le suivi remonte-t-il seul ?
5. Atelier classique : d'accord pour recevoir chaque commande par e-mail et saisir le suivi dans un lien ? Délai en novembre-décembre ? Qui paie une erreur de prénom ?
