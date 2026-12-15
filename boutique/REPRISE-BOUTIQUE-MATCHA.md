# Reprise : transformer la boutique Shopify matcha en boutique Vander

La boutique Shopify existe déjà : elle a été montée avant pour une marque de matcha. On la transforme en **Vander** (ensembles réversibles homme). Tout le contenu Vander est dans ce dossier `boutique/`, sur la branche `claude/eloquent-einstein-r6up5u`.

Avec l'utilisateur : en français, en le tutoyant, des phrases simples. Choisis toi-même, ne lui présente pas le pour et le contre.

## Règle : ne rien détruire
- Produits matcha : **archiver**, ne pas supprimer.
- Ancien thème : le garder dans la bibliothèque, publier simplement Vander.
- Pages et collections matcha : les masquer ou les retirer de la boutique en ligne, ne pas les supprimer.
- Ne pas toucher : email, adresse, infos légales, paiements et domaine déjà en place. Si le domaine porte un nom matcha, le dire à l'utilisateur.

## Étapes (connecteur Shopify)
1. **État des lieux** : lis les infos de la boutique, les produits, les collections, les pages, les menus, les thèmes, les politiques et la livraison. Note tout ce qui parle de matcha.
2. **Nom de la boutique** : Vander.
3. **Produits** :
   - archive les produits matcha ;
   - crée les 9 produits de `produits-shopify.csv` avec toutes leurs données : options Ensemble et Taille, 10 variantes chacun, prix 129 € / 115 €, coûts, SKU, poids, vendeur Vander, type, tags, catégorie « Ensembles de vêtements », SEO ;
   - photos : utilise les liens `raw.githubusercontent.com` du CSV, avec leurs textes alternatifs ;
   - publie les produits sur la boutique en ligne.
4. **Collections** : retire de la boutique en ligne les collections matcha. Crée les 3 collections automatisées de l'étape 4 du guide (handles `tous-les-ensembles`, `ensembles-gilet`, `ensembles-veste`).
5. **Fichiers** : envoie les 6 images de `theme-images/` en gardant exactement leurs noms. Lien : `https://raw.githubusercontent.com/haydarnft-arch/E-commerce/claude/eloquent-einstein-r6up5u/boutique/theme-images/<nom>`.
6. **Thème** : crée le thème à partir de `https://raw.githubusercontent.com/haydarnft-arch/E-commerce/claude/eloquent-einstein-r6up5u/boutique/vander-theme.zip`, puis publie-le.
7. **Pages** : Livraison et retours, FAQ, Mentions légales, Contact (modèle contact), avec les textes du guide. Masque les pages matcha restantes.
8. **Menus** : menu principal et menu de pied de page, comme dans le guide.
9. **Livraison** : zone France seulement, tarif « Livraison offerte – 10 à 15 jours ouvrés » à 0 €. Retire les autres tarifs.
10. **Politiques** : remplace les textes matcha. La politique de remboursement reprend le texte retours du guide.
11. **Vérification** : page d'accueil, une fiche produit, le panier. Ensuite, dis à l'utilisateur ce qu'il lui reste à faire lui-même :
    - attributs produits de l'étape 3 bis, s'ils n'ont pas pu être remplis ;
    - email de confirmation (étape 9) ;
    - applications ;
    - commande test ;
    - et, si besoin : SIRET, Shopify Payments, PayPal, domaine.

Si le connecteur ne permet pas une étape (thème, fichiers, menus…) : demande une clé Admin API avec `request_credential` pour l'hôte `<boutique>.myshopify.com`, puis fais l'étape avec l'API GraphQL Admin.

## Où on en est (14/12/2026)
Fait dans la boutique (`dz9snc-bz`) :
- 9 ensembles Vander créés, actifs, photos prêtes, publiés sur la boutique en ligne.
- 3 collections automatisées créées et publiées : `tous-les-ensembles` (9), `ensembles-gilet` (6), `ensembles-veste` (3).
- 6 images du thème envoyées dans Contenu → Fichiers, avec leurs noms exacts.
- Thème « Vander » créé (`gid://shopify/OnlineStoreTheme/215189684555`), **non publié**. Accueil, fiche produit et collection vérifiés sur ordinateur et mobile.
  - Shopify refuse en silence un modèle dont un réglage sort de sa plage (ex. marge du haut > 100). Vérifier les plages avant l'envoi.

Fait ensuite, avec l'accord de l'utilisateur :
- 4 produits matcha archivés.
- 6 pages réécrites en Vander et publiées (notre-histoire, livraison, retours, faq, mentions-legales, cgv). Contact garde le modèle contact.
- Menu principal : Tous les ensembles · Ensembles gilet · Ensembles veste · FAQ · Contact. Menu du bas (titre « Informations ») : Notre histoire · Livraison · Retours & remboursements · FAQ · Mentions légales · CGV · Contact.
- Livraison : la boutique utilise la livraison par marché. Le tarif « Livraison offerte – 10 à 15 jours ouvrés » à 0 € est réglé sur le marché France (`marketUpdate`) et aussi sur le profil général.
- Thème Vander publié. L'ancien thème « OMBRE (brouillon) » reste dans la bibliothèque.
- Politiques : le connecteur n'a pas le droit `write_legal_policies`. La politique de confidentialité est gérée automatiquement par Shopify. Les autres textes sont sur les pages du site.
- Collections matcha (Matcha, Coffrets & cadeaux) laissées en place : elles ne contiennent que des produits archivés et ne sont dans aucun menu.

Catalogue rangé par famille (demande de l'utilisateur) :
- 16 pièces seules créées avec `outils/make_pieces.py` et publiées : 6 gilets (marine, noir, kaki, gris, marron, bordeaux) à 55 €, 4 vestes (marine, noir, gris, marron) à 60 €, 6 pantalons slim à 55 € (45 € au départ, +10 € à la demande de l'utilisateur). Taille S à XXL.
- Prix : même coefficient que l'ensemble (129 € pour 73,99 $ livraison comprise, dont 23 $ de port). Prix fournisseur sans port : pantalon 17,99 $, gilet 21,99 $, veste 23,99 $.
- Les 9 ensembles sont passés en 3 pièces seulement (option « Ensemble » retirée), 129 €, 5 tailles.
- Collections automatisées par type de produit : `ensembles-3-pieces` (Ensemble, 9), `gilets` (Gilet, 6), `vestes` (Veste, 4), `pantalons` (Pantalon, 6). Les anciennes adresses redirigent vers les nouvelles.
- Menu principal : Ensembles 3 pièces · Gilets · Vestes · Pantalons · FAQ · Contact.
- Panne corrigée : après le changement de livraison du 14/12 au matin, tous les produits s'affichaient « Épuisé » en France. Cause : le tarif du marché France n'était rattaché à aucun entrepôt. Correction : groupe de tarif avec `originLocationsToAdd` = Emplacement de la boutique (`marketUpdate`). Pour tout nouveau tarif de marché, toujours mettre l'entrepôt.
- FAQ, Livraison et CGV mises à jour (plus de « 2 pièces », pièces vendues à l'unité).
- `produits-shopify.csv` décrit l'ancienne version (ensembles en 2 ou 3 pièces, sans pièces seules) : ne pas le réimporter, la boutique est à jour.
- Accueil (ancienne version, voir plus bas pour l'ordre actuel) : photo, Nos catégories (4 tuiles), puis une rangée par famille, avantages, Réversible, Le chic sans effort, À propos. Bas de page : inscription, colonnes « Boutique » et « Informations », paiements.

Nouvelle identité visuelle (demande de l'utilisateur : fond moins blanc, gilet kaki en avant, pas de mannequins en dehors des fiches) :
- Charte : fond sable `#E2D8C6` (les photos sur fond blanc `#F0F0F0` ressortent), vert anglais `#1F3329` (bandeau, avantages, Réversible, bas de page, boutons), crème `#F5F0E6`, encre `#1C211D`. Titres en Cormorant, texte en Nunito Sans, boutons droits en capitales.
- Visuels sans mannequins faits avec `outils/visuels.py` (pièces détourées) : `vander-hero-gilet-kaki.jpg` et `-telephone.jpg` (accueil), `vander-gilets-6-couleurs.jpg` (section « Six couleurs »), `vander-reversible-kaki.jpg`. Anciennes versions rangées dans `theme-images/anciens/`.
- Accueil : gilet kaki (visuel) → Nos catégories (tout en haut : le client se balade lui-même) → gilet marine porté (« Marine dehors, crème dedans », boutons vers la fiche et les gilets) → ensemble kaki porté → ensembles → six couleurs → gilets → Réversible → vestes → pantalons → À propos → avantages (bandeau vert tout en bas, juste avant le pied de page, demande de l'utilisateur). Pas de tailles ni de panier sur l'accueil (demande de l'utilisateur) : la fiche s'ouvre au clic.
- Ensembles : la photo « à plat » (3 pièces pliées) passe en premier, le mannequin apparaît au survol. Pour les ensembles veste gris et marine (pas de photo à plat avec le haut), la veste seule passe en premier.
- Collections : une couleur différente par catégorie (demande de l'utilisateur : pas que du kaki, on doit voir toute la gamme) : ensemble gris porté pour les ensembles (pas de photo pliée), gilet bordeaux seul pour les gilets, veste noire, pantalon marron. Avec le kaki en haut, le mannequin marine et l'ensemble kaki, les 6 couleurs sont sur l'accueil. Ancien visuel gilet kaki porté rangé dans `theme-images/anciens/`. Sur l'accueil, le nom de chaque catégorie est en grand (titre h3) sous la photo.
- Menu principal : Accueil ajouté en premier.
- Fiches : « 100 % polyester » retiré à la demande de l'utilisateur, remplacé par une description du tissu (fini mat, toucher peau de pêche) sans composition. La composition exacte (étiquette du fournisseur) reste à ajouter : elle doit être affichée avant l'achat.

Conversion (demande du 14/12 : panier, urgence, Noël). Fichiers Vander dans `outils/theme-vander/`, copiés et branchés par l'étape 8 de `build_theme.py` :
- Date de livraison estimée (`vander-livraison`) : 10 à 15 jours ouvrés, hors week-ends et jours fériés, calculée au jour de la commande (Liquid côté serveur, puis `assets/vander.js` dans le navigateur). Sur la fiche produit, la section ensemble kaki de l'accueil et le panier.
- Rassurance (`vander-rassurance`) : livraison offerte, retours 14 jours, paiement sécurisé et rapide, logos des paiements activés. Sous le bouton d'achat de la fiche et sous le bouton de commande du panier.
- Apple Pay et Google Pay : les boutons express du panier sont activés dans le thème (`show_accelerated_checkout_buttons`). Ils s'affichent dès que Shopify Payments est activé, avec Apple Pay et Google Pay cochés (aujourd'hui `supportedDigitalWallets` est vide).
- « Complète ton look » dans le panier (`vander-complete-look`) : métachamp produit `custom.complete_le_look` (référence produit). Gilets et vestes → pantalon de la même couleur, pantalons → gilet de la même couleur. 2 suggestions au plus, rien si la pièce est déjà dans le panier.
- Badge « Coup de cœur » : étiquette `coup-de-coeur` sur Ensemble Gilet Kaki, Ensemble Gilet Gris anthracite, Veste Gris anthracite. Sur les cartes et en haut des fiches.
- Stock bas : bloc stock sur la fiche, seuil 5, « Plus que X en stock » en rouge, mis à jour au changement de taille. Sur les cartes (accueil, catégories), badge en haut à droite de la photo, sous Promotion / Coup de cœur (`vander-stock-carte`, demande de l'utilisateur : sans la taille) : « Plus que 4 en stock », 4 étant le total de toutes les tailles. Il ne s'affiche que si toutes les tailles de l'article ont « Suivre la quantité » dans Shopify et qu'il en reste 5 ou moins au total (une taille non suivie se vend sans limite : l'article n'est pas rare, le badge serait faux). Le chiffre doit être le vrai stock (le sien ou celui du fournisseur) : une fausse rareté est une pratique commerciale trompeuse.
- Accueil : section « L'ensemble kaki » avec le mannequin de face (`vander-ensemble-kaki-porte.jpg`, carré fait par `visuels.py <dossier> mannequin`, avec `vander-gilet-kaki-porte.jpg` pour le gilet ouvert), juste après la section du gilet porté. Première version rangée dans `theme-images/anciens/`. Bandeau : « Noël chez Vander : livraison offerte en France », « Retours sous 14 jours ».
- Pas de faux prix barrés ni de faux stocks : en France, un prix barré doit être le prix le plus bas pratiqué dans les 30 jours avant la baisse (article L112-1-1 du Code de la consommation), et un faux « plus que 4 » est une pratique commerciale trompeuse. Le badge « Promotion » est rouge : il apparaît tout seul quand un vrai prix barré (prix avant réduction) est saisi dans Shopify.

À faire par l'utilisateur dans l'admin : nom de la boutique (Ma boutique → Vander), forfait, mot de passe de la boutique, paiements. Les mentions légales et les CGV ont encore [PRÉNOM NOM], [SIRET], [ADRESSE] et [NOM DU MÉDIATEUR] à remplir.

Livraison offerte dès 60 € (demande de l'utilisateur, 14/12) :
- Paiement Shopify : la livraison se règle dans le **marché France** (livraison pilotée par les marchés : le profil de livraison n'a plus d'effet). Tarif « Livraison suivie – 10 à 15 jours ouvrés » à 4,90 €, gratuit dès 60 € (`marketUpdate`, `freeDeliveryMinimumValue`). Le profil général a reçu les mêmes conditions, sans effet tant que les marchés pilotent la livraison.
- Panier : la phrase « Frais de douane et taxes inclus… » est retirée (elle faisait peur) et remplacée par la barre `vander-seuil` (« Plus que X € pour profiter de la livraison offerte », barre de progression). « Complète ton look » dit « Avec cette pièce, la livraison est offerte » quand la pièce fait passer le panier à 60 €. Seuil écrit en dur (6000 centimes) : changer avec le marché.
- Textes « dès 60 € » : bandeau, avantages, rassurance, descriptions et descriptions Google des 16 pièces seules (gilets, vestes, pantalons, toutes sous 60 €), pages Livraison, FAQ, CGV. Les ensembles (129 €) gardent « Livraison offerte ».

Ensemble gris : photos cohérentes (demande de l'utilisateur, 14/12). Les anciennes photos portées montraient un pull et une doublure gris clair, alors que le gilet gris a l'intérieur crème :
- Mannequin : les 3 photos envoyées par l'utilisateur (672 × 1454, basse qualité) remplacent `ensemble-gilet-reversible-gris-1-face` (appuyé sur le cube), `-2-ouvert` (gilet ouvert, intérieur crème) et `-4-dos`. Agrandies ×4 avec un réseau de super-résolution (EDSR, OpenCV `dnn_superres`), fond du studio aplani (raccord de fond supprimé sur la photo ouverte), recadrées en 2048 × 3072 comme les autres. Script : `outils/photos_gris.py`.
- Photo à plat (`-5-a-plat`) : t-shirt et doublure du col repassés en crème (couleur relevée sur la face claire du gilet gris), ombres et fond intacts.
- Anciennes versions rangées dans `photos/anciens/`, originaux de l'utilisateur dans `photos/sources/`. Sur chaque ligne, tout ce qui est entre les bords du mannequin est gardé (le pull crème est presque de la couleur du fond).
- Shopify : images remplacées sur place (`fileUpdate` + `originalSource`, même position, même lien) dans l'ensemble gilet gris, le gilet gris et le pantalon slim gris ; image de la catégorie Ensembles mise à la nouvelle photo de face.

Prix fournisseur (catalogue et devis reçus le 14/12, en dollars) et marges estimées (1 $ ≈ 0,87 €, cotisations micro-entreprise ≈ 12 %, frais de paiement ≈ 2 %, livraison fournisseur 23 $ DDP, soit ≈ 20 €, taxes d'import payées) :
- Devis échantillon ensemble veste gris : 50,99 $ + 23 $ de livraison DDP = 73,99 $. Expédition sous 48 h, livraison 10 à 15 jours en France (cohérent avec les 10 à 15 jours ouvrés affichés sur le site).
- Ensemble gilet 3 pièces manches longues (SZ6105 + SZ5402 + SZ2211) 48,99 $ → vendu 129,99 €, reste ≈ 49 € avant pub.
- Ensemble veste 3 pièces (SZ6204 + SZ5402 + SZ2211) 50,99 $ → vendu 129,00 €, reste ≈ 46 € avant pub.
- Gilet seul SZ6105 21,99 $ → ≈ 12 € ; veste seule SZ6204 23,99 $ → ≈ 11 € ; pantalon seul SZ2211 17,99 $ → ≈ 16 € ; gilet + pantalon dans un colis (110 €, livraison offerte) → ≈ 40 € (en comptant 23 $ de port par colis).
- Prix en gros (sans livraison) : 20 ensembles 1 019 $, 50 → 2 549,50 $, 100 → 5 049 $, 200 → 10 000 $. Soit 50,95 $, 50,99 $, 50,49 $ et 50 $ l'ensemble : presque aucune remise. Pas de stock : on reste en dropshipping, commande par commande. Le stock ne vaudra le coup que pour aller plus vite (livraison en 2-3 jours) quand un modèle se vendra régulièrement, et seulement ses tailles qui partent.
- Conclusion : pub sur les ensembles seulement ; les pièces seules servent d'ajout (« Complète ton look »), pas de pub dessus.
- À confirmer avec le fournisseur : envoi direct au client (colis neutre, sans facture ni prix), numéro de suivi, prix du port pour une pièce seule et pour 2 pièces dans un colis, échange en cas de défaut, guide des tailles en cm.
- Fournisseur trouvé sur Alibaba, discussion sur WhatsApp. Paiement uniquement par Alibaba (Trade Assurance), jamais en dehors : le fournisseur crée une commande Alibaba (échantillon, puis une par client, à l'adresse du client) et les conditions importantes (DDP, colis neutre, délai) sont écrites dans la commande ou dans la messagerie Alibaba, pas seulement sur WhatsApp.
- Composition (catalogue) : gilet, veste et pantalon 100 % polyester. Haut manches longues SZ5402 : à demander.

Ventes (14/12 au soir) :
- Code de bienvenue `BIENVENUE10` créé dans Shopify : -10 % sur toute la commande, une fois par client, ouvert à tous, sans date de fin, cumulable avec la livraison offerte. Le bas de page dit « -10 % sur votre première commande en vous inscrivant » et, après l'inscription, le message donne le code (réglage « Message après l'inscription » ajouté au bloc d'inscription).
- Guide des tailles (`blocks/vander-guide-tailles.liquid`) sous le choix de la taille de chaque fiche. Un ensemble montre ses 3 pièces (gilet ou veste selon l'adresse du produit, haut, pantalon). Les tableaux en cm sont des réglages du bloc (une ligne par taille, colonnes séparées par « | », première ligne = titres) : **vides tant que le fournisseur n'a pas envoyé son guide**. Sans tableau, le lien s'appelle « Trouver ma taille » et donne la façon de se mesurer et le lien vers Contact. Ne jamais inventer de mesures.
- Paiement en 4 fois : pas de texte « 4 × … € » écrit à la main (le montant et l'accord viennent de PayPal, et la pub pour un crédit a des règles). À la place : connecter PayPal dans Shopify puis activer ses messages « Paiement en 4X » dans les réglages PayPal ; c'est PayPal qui affiche la ligne sous le prix. La FAQ, les CGV et les fiches parlent déjà de PayPal et du paiement en plusieurs fois : à brancher avant l'ouverture.
- À faire par l'utilisateur dans l'admin : relance des paniers abandonnés (Marketing > Automatisations, délai 1 h), Shopify Inbox (application gratuite, chat activé dans le thème), PayPal.
- E-mail : l'adresse actuelle apparaît dans les pages Livraison, Retours (2 fois), Mentions légales et FAQ, et dans les réglages Shopify (Paramètres > Général, et e-mail d'envoi des notifications). Quand l'utilisateur a sa nouvelle adresse : la remplacer dans ces 4 pages (`pageUpdate`) ; lui changer les réglages (pas de mutation pour l'e-mail de la boutique).
- Chat Shopify Inbox (14/12) : activé dans l'application par l'utilisateur, mais l'intégration « chat » n'était pas allumée dans le thème (aucun bloc `shopify://apps/...` dans `config/settings_data.json`). Elle s'allume dans l'éditeur de thème > Intégrations d'applications ; l'identifiant du bloc vient de l'application, ne pas l'inventer. **Ne jamais remplacer `config/settings_data.json` du thème en ligne sans garder `current.blocks`** (les intégrations d'applications y sont rangées).
- E-mail et nom (14/12, soir) : l'utilisateur a renommé la boutique « Vander », mis l'e-mail de la boutique à contact.vanderparis@gmail.com et l'adresse en vander-fr.myshopify.com. Ancienne adresse remplacée dans les pages Livraison, Retours (2 fois), Mentions légales et FAQ ; vérifié : plus aucune trace dans les pages, les produits, les catégories, le thème et le dépôt. La politique de confidentialité suit l'e-mail de la boutique toute seule.
- Chat : à 23 h, `config/settings_data.json` du thème Vander n'avait toujours pas changé depuis 16 h 18 (aucune intégration d'application enregistrée). Quand il y sera, mettre le chat dans « Comment vous contacter ? » (FAQ) et dans la phrase d'aide du guide des tailles.
- 15/12, 0 h 30 : Gmail connecté à Claude sur contact.vanderparis@gmail.com (vérifié : les e-mails de Shopify y arrivent). Chat : l'interrupteur est allumé dans l'éditeur sur le téléphone de l'utilisateur, mais rien n'est enregistré (vérifié par l'API : `theme.files` de `config/settings_data.json`, mis à jour pour la dernière fois à 16 h 37 UTC, sans `current.blocks`, sur les deux thèmes). Pour vérifier l'état réel d'un fichier du thème, lire `theme { files(filenames: [...]) }` par GraphQL : la copie de `theme_bash` n'a pas toujours la dernière version.
- 15/12, 0 h 40 : chat Inbox enregistré dans le thème Vander (bloc `shopify://apps/inbox/blocks/chat/…` dans `config/settings_data.json` sur Shopify, `disabled: false`, couleurs par défaut blanc et noir). Le chat est cité dans la FAQ (taille, contact) et en haut de la page Contact (texte de la page, avec l'e-mail).
- **Attention (corrigé le 15/12, voir « Menu » plus bas)** : la copie de travail de `theme_bash` avait l'ancien `config/settings_data.json` (sans le chat, md5 650603c3…) alors que Shopify a af75b7f0…. Ne jamais commiter ce fichier depuis cette copie, et ne pas forcer une publication (`force`) qui écraserait le réglage du chat. Avant le prochain changement de thème : comparer les md5 avec `theme { files }` en GraphQL.
- À corriger au prochain changement de thème : le bouton du formulaire de la page Contact affiche « SUBMIT » en anglais (mettre « Envoyer »).

Menu (15/12, soir) :
- Menu principal : Accueil · **Catégories** · FAQ · Contact. « Catégories » contient Ensembles 3 pièces · Vestes · Gilets · Pantalons · Tout voir (`/collections/all`, les 25 vêtements en vente). Sur téléphone, « Catégories » s'ouvre en liste déroulante sous son titre (réglage « Accordéon » du menu, `drawer_accordion` du bloc `header-menu` dans `sections/header-group.json`, aussi dans `build_theme.py`). Les hauts arriveront : créer la catégorie « Hauts » et l'ajouter dans « Catégories », avant « Tout voir ».
- **Incident** : la publication du thème a renvoyé à Shopify **toute** la copie de travail de `theme_bash`, pas seulement le fichier commité. L'ancien `config/settings_data.json` (sans le chat) a donc remplacé le bon : chat Inbox effacé pendant 2 minutes. Réparé le jour même : bloc du chat remis dans `current.blocks` (mêmes réglages qu'avant), vérifié par GraphQL sur Shopify. La copie de travail a maintenant le chat. Règle : **avant chaque publication, vérifier que `config/settings_data.json` de la copie de travail a bien `current.blocks` avec le chat**, et après, relire le fichier sur Shopify.

Ensembles 2 pièces (15/12, soir, demande de l'utilisateur) :
- Nouvelle catégorie « Ensembles 2 pièces » (`ensembles-2-pieces`, règle automatique : type de produit = « Ensemble 2 pièces »), en premier dans le menu Catégories, en premier dans « Nos catégories » de l'accueil (5 catégories sur une ligne sur ordinateur, défilement horizontal sur téléphone) et en rangée « Ensembles 2 pièces » juste avant les 3 pièces. Image de la catégorie : l'ensemble noir porté de face.
- Contenu : veste réversible + pantalon assorti (le haut porté sur les photos n'est pas inclus, c'est écrit sur la fiche). Prix = veste seule 59,99 € + pantalon seul 55,99 € arrondi par l'utilisateur à **104,99 €**. Coût ≈ 56,53 € (23,99 $ + 17,99 $ + 23 $ de port DDP), reste ≈ 34 € avant pub (≈ 23 € avec `BIENVENUE10`) : moins que les 3 pièces.
- 4 produits : les anciens « ensembles veste » noir, gris anthracite et bleu marine (passés de 3 pièces à 129 € à 2 pièces à 104,99 €, SKU `VES-xxx-2P-taille`, descriptions refaites) et un nouveau marron (`ensemble-veste-reversible-marron`). Poids 1 050 g, coût 56,53 €.
- Photos : 5 nouvelles photos mannequin de l'utilisateur (noir face et ouvert, gris face et ouvert, marron ouvert), agrandies ×4 (EDSR) et recadrées en 2048 × 3072 sur fond 240 par `outils/photos_2pieces.py`. Originaux dans `photos/sources/`, résultats dans `photos/ensemble-2-pieces/`. Sur chaque ensemble : mannequins d'abord, puis veste seule, veste ouverte, côté clair, pantalon (les photos des pièces seules sont partagées, pas copiées). Anciennes photos mannequin du noir et du gris détachées (pas supprimées) : celles du gris avaient une doublure gris clair et celle « à plat » du noir montrait un t-shirt. Le bleu marine garde ses photos (pas de nouvelle). Les vestes seules noire, grise et marron ont aussi les nouvelles photos portées.
- Guide des tailles : un ensemble 2 pièces montre les tableaux veste et pantalon (`when 'ensemble 2 pièces'`). FAQ (« Que contiennent les ensembles ? ») et CGV mises à jour.
- Catégorie Ensembles 3 pièces : image = ensemble bordeaux porté de face ; catégorie Gilets : gilet kaki seul (demande de l'utilisateur).
- Intérieur de la veste grise : **gris clair chaud** (« Grey / Lt Grey » chez le fournisseur, photo envoyée par l'utilisateur), comme le côté clair de la veste (RGB 205, 201, 192). Les nouvelles photos portées le montraient crème et la photo à plat gris froid : les deux ramenées à cette teinte par `outils/doublure_grise.py` (seule la couleur change, pas les plis ni la peau ; le pull prend la même teinte). Anciennes versions dans `photos/anciens/` (`…-interieur-creme.jpg`, `…-col-gris-froid.jpg`). Images remplacées sur place dans Shopify (`fileUpdate` + `originalSource`, mêmes liens et positions). Les anciennes photos portées avec un pull gris (refusées par l'utilisateur) ne sont plus sur aucune fiche (vérifié le 15/12).

Accueil plus vivant (15/12, nuit, demande de l'utilisateur : « trop fade », carte blanche) :
- Direction écrite dans `outils/theme-vander/DESIGN.md` (aussi à la racine du thème) : vert `#1F3329` / crème / sable en alternance, titres en Cormorant 600 avec **un mot en italique** (`<em>`, police d'accent Cormorant italique 600), texte Nunito Sans 16 px, gras sur l'avantage clé de chaque paragraphe, liens « Tout voir » soulignés avec flèche, montée douce des sections au défilement (coupée si le visiteur demande moins d'animations).
- Nouvelle section `vander-ouverture` (remplace l'ancien `hero` et la section `reversible`) : panneau vert au centre « Deux looks. *Une seule pièce.* », texte, 2 boutons, promesse livraison/retours/paiement, entre deux photos portées qui mènent à leur fiche avec nom et prix lus sur le produit. Shopify n'accepte qu'un réglage « produit » par section : les deux produits sont dans une seule liste (`produits`). Première version (texte posé sur trois photos) illisible : abandonnée avant publication.
- Nouvelles sections : « Glissez. *Retournez.* » (comparateur avant/après du gilet kaki, côté kaki / côté crème, sur fond vert) et bandeau défilant des couleurs en grand Cormorant. Rangées 2 pièces / 3 pièces avec sous-titre en gras, catégories avec « Tout voir ».
- Ordre : ouverture, catégories, ensembles 2 pièces, glissez/retournez, look kaki, ensembles 3 pièces, bandeau couleurs, six couleurs, gilets, gilet marine, vestes, pantalons, à propos, avantages.
- L'accueil en ligne est gardé dans `outils/theme-vander/templates/index.json` : `build_theme.py` le copie à l'étape 8 par-dessus l'accueil qu'il génère. Polices (`cormorant_n6`, `cormorant_i6`, texte 16) reportées dans `build_theme.py`. CSS ajouté en fin de `theme-vander/assets/vander.css`.
- Publié le 15/12 ; vérifié sur Shopify après publication : chat Inbox toujours présent dans `settings_data.json`, polices et ordre de l'accueil en ligne, `vander.css`, `DESIGN.md` et la section identiques au dépôt.
- Mannequins (remarque de l'utilisateur : « met pas le même mannequin à l'accueil, c'est moche ») : toutes les photos portées n'ont que deux mannequins, l'homme noir (gilets kaki, marron, noir, ensemble 2 pièces noir, look kaki) et l'homme aux cheveux bouclés (tous les autres, coupe ou bonnet différents selon la photo). L'ouverture montre donc **un de chaque**, avec des photos qui ne sont reprises nulle part ailleurs sur l'accueil : ensemble gilet kaki 3 pièces porté de face (gauche, choix de l'utilisateur à la place du marron ; la photo du « look kaki » plus bas est une autre prise) et ensemble 2 pièces bleu marine, veste ouverte (droite). Ne jamais remettre deux fois le même homme côte à côte ni la même photo dans deux sections. Pour la même raison, l'image de la catégorie Ensembles 2 pièces est passée à l'ensemble noir **ouvert** (l'ensemble noir de face est déjà la carte produit juste en dessous).
