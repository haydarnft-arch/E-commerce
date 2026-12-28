# Reprendre le travail depuis un autre compte

**Tout est sur la branche `claude/sweet-wright-23wptw`** du dépôt haydarnft-arch/E-commerce. À mettre à jour à chaque étape finie.

## Message à coller dans une nouvelle session
> Reprends mon projet e-commerce. Récupère la branche claude/sweet-wright-23wptw (git fetch origin claude/sweet-wright-23wptw puis git checkout), lis docs/REPRISE.md, docs/MISSION.md et docs/FILE-DE-TRAVAIL.md, et continue la première tâche non cochée. Enregistre et pousse à chaque étape. Réponds court, en français simple.

## PAGELUNE : SITE MONTÉ (28/12, nuit), thème NON publié
Demande de l'utilisateur : thème neuf, fiche soignée, duo mis en avant. Thème « PageLune » `217351356806` dans la vraie boutique (copie de TurtleZen entièrement réécrite). Rien n'est en ligne : boutique fermée par mot de passe. Ne pas publier sans son oui.
- Produit `16862378197382` (`lampe-de-lecture-pagelune`) : le duo 44,99 € en premier, une lampe 34,99 €. Actif, nécessaire pour l'aperçu.
- 10 pages `pagelune-…`, 3 menus `pagelune-menu`, `pagelune-pied`, `pagelune-legal`. Pages, menus et produits TurtleZen intacts.
- Fichiers : `creations/lampe-lecture/boutique/theme/` (identiques au thème, md5 vérifiés), photos réduites dans `boutique/images/`, règles de design dans `theme/DESIGN.md`.
- **Piles (demande de l'utilisateur, 28/12) : aucun avertissement « non fournies » sur la fiche, l'accueil, le panier, les questions, la description.** Restent une mention neutre (« 2 piles AAA par lampe ») et la phrase des conditions de vente. Ne pas remettre d'avertissement.
- Relu par `shopify-growth` et `contradicteur`, corrections faites.
- Reste avant d'ouvrir : contacts du fabricant et du responsable européen, délai réel, SIRET et textes jaunes, moyens de paiement, nom de la boutique, essai d'achat en vrai. Anciens fichiers `tz-…` du thème : inutilisés, à supprimer dans l'éditeur de code (outil bloqué).

## NOUVELLE PRIORITÉ (27/12) : pack Ramadan
Demande de l'utilisateur : une boutique avec un pack qamis, musc, tapis, livre, prête avant le 8 février 2027. Lire `creations/pack-ramadan/DECISION.md`. Bloqué par : réponse d'un grossiste français (prix, envoi au client). Règle proposée : prix écrit de 30 € maximum avant le 5 janvier, sinon TurtleZen ouvre le 12. Pack voiture encore ouvert : 17,92 € de marge à 34,99 € si 6 € est le total livré, -7,91 € avec trois catégories de douane et le port en plus. Attend la capture du total AliExpress livré en France (sans payer, adresse cachée). Ne rien construire avant le prix. Il trouve le site TurtleZen réussi : garder ce niveau de soin. Recherche de stock en Europe : `creations/pack-voiture/RECHERCHE.md` (rien de confirmé, limite 20 € livré pour 49,99 €). Attend aussi les volumes de recherche Google de l’utilisateur. Lunettes de soleil polarisées : meilleur gros marché, test en mars, lire `creations/lunettes-soleil/DECISION.md`.

**3 PRODUITS GOOGLE ADS CHOISIS (27/12, soir)** : 1. bracelet nylon compatible Garmin ; 2. laisse chien mains libres ; 3. griffoir adhésif de canapé. Meilleurs candidats, mais PAS validés pour dépenser : manquent les recherches par mois, les annonces Google et le prix livré écrit. Tout est dans `creations/produits-google-ads/DECISION.md` (calendrier, messages fournisseurs, marges). Attendre 2 captures de l'utilisateur : outil de mots clés Google Ads et Google Shopping sur « bracelet garmin », « laisse chien main libre », « griffoir chat canapé ». TurtleZen reste prévu le 12 janvier. Agents créés : `chasseur-de-niches`, `specialiste-google-shopping`. Ne plus faire lire Trustpilot par robot.

**LAMPE : l'utilisateur veut partir sur le pack de 2 à 44,99 € (28/12, soir).** Marge par vente 16,64 € (achat livré 14,97 €, 10 % de retours, `finance.py`). Pub maximum par vente : 13,46 € affichés. Clic affiché maximum : 0,20 € à 1,5 % d'acheteurs, 0,27 € à 2 %. Modèle A8 à piles (captures du 28/12) : règle batterie levée. **Prix du clic reçu : 0,10 à 0,41 € sur « lampe de lecture », ordre de 50 000 recherches par mois : test jouable, clic maximum 0,40 € dès le premier jour (décision de l'utilisateur, 28/12), budget total inchangé.** France et annonce confirmées par l'utilisateur. Boutique commencée en brouillon : `creations/lampe-lecture/` (identité, textes, argumentaires choisis par l'utilisateur : 5, 6, 1, 4, Google Ads sans aucun mot exclu (décision de l'utilisateur), morceaux de thème à adapter ; offre et lancement : compétence `techniques-commerciales`), nom proposé « Pagelune » à vérifier. Restent : type et nombre de piles, PDF de conformité (l'utilisateur dit que c'est bon, non vu), pince à confirmer. Les piles sont écrites sous le bouton d'achat, pas dans le titre. Test conseillé : 30 € affichés par jour, 7 jours, pas plus. Détail : fin de `creations/produits-google-ads/DOSSIER.md`. Rien n'est lancé.

**Lampe de lecture à pince (proposée par l'utilisateur, 28/12) : À SURVEILLER.** Prix livré réel : 11,58 € taxes comprises (capture), soit 31,50 € de marge à 59,90 €. Manque : type de batterie et papiers CE. L'utilisateur doute qu'elle se vende cher (28/12) : 59,90 € seule n'est pas crédible, aucun vendeur vu à ce prix ; prix réaliste 25 à 35 €. Ne passe donc PAS devant le bracelet Garmin. Demande nette, mais batterie retirable obligatoire dès le 18/02/2027. Il faut une version à piles ou à batterie retirable, avec papiers et prix livré écrits. Si oui, elle passe devant la laisse. Détail : fin de `creations/produits-google-ads/DOSSIER.md`.

**Nouvelle boutique (28/12) :** compétence `.claude/skills/nouvelle-boutique/` : méthodes Vander et TurtleZen, 5 guides et `demarrer.py`, qui prépare le dossier d'une nouvelle marque (essayé hors Shopify seulement).

**Bilan du 27/12 : `docs/APPRENTISSAGES.md`.**

## ÉTAT ACTUEL (26/12, après-midi)
Produit : masseur « tortue », 69,99 €, duo 124,99 €. PDF du vendeur reçu par l'utilisateur (points à confirmer par oui/non). Boutique d'essai en création (`creations/masseur-nuque/boutique/`). Sept agents préparent le lancement selon la méthode de l'utilisateur, NON modifiable : Google Shopping/P-Max + SEO, puis Meta. Consigne et fichiers 1 à 7 : `creations/masseur-nuque/lancement/`. **Fichiers 1 à 7 finis ; plan unique à suivre : `creations/masseur-nuque/lancement/0-PLAN.md`** (total 1 450 €, ou 1 100 € si Ecologic confirme que le recyclage n'est pas à sa charge ; si le test gagne, 215 € de plus à avancer). Vidéos : style UGC, Trybe ensuite, Kling pour l'ambiance. **Marque choisie par l'utilisateur : TurtleZen** (INPI et domaine à vérifier). Boutique d'essai créée, en refonte : couleurs Carapace #17483A, Écume #DDEFE3, action Chaleur #FF8A3D, accueil animé « Allume-la ». **LANCEMENT LE 12 JANVIER 2027, avec la paye de l'utilisateur ; préparatifs seulement d'ici là. Suivre le calendrier en haut de `0-PLAN.md` ; version petit budget en secours. Ne jamais noter ici le solde de l'utilisateur.** Plan Google gardé pour plus tard : 300 € sur une semaine ; plan prêt dans `2-google-ads.md` (budget total de campagne 240 € affichés, Shopping seul, arrêt à 120 € sans vente).** Google Trends France : pic chaque décembre, chute en janvier ; masseur cervical 82, cou 52, nuque 29 (déc. 2026). Le lien de la boutique d'essai n'est pas ici : dépôt public.

**Vraie boutique TurtleZen (26/12) :** créée par l'utilisateur, reliée à Shopify à la place de Vander, essai gratuit, fermée par mot de passe. Encore appelée « Ma boutique ». Accord de l'utilisateur le 26/12 : masseur, Duo et 10 pages passés en actif, sur « Boutique en ligne » seulement (pas l'application Shop, publique), menus faits, boutique toujours fermée par mot de passe. Thème « TurtleZen » importé et NON publié (Horizon reste le thème en ligne) ; images copiées. Restent : tests au doigt (animation, choix du Duo, panier), nom de la boutique, livraison, textes à compléter (marqueurs jaunes). Ne pas enlever le mot de passe sans accord. **Avant toute écriture sans `store`, vérifier `shop { name }` : jamais Vander.** Ne rien publier sans accord.

**Site, version « univers » (26/12, soir), la bonne :** l'utilisateur voulait des photos naturelles (la tortue POSÉE SUR SES QUATRE PATTES, jamais debout), plus d'offres et une vraie raison d'acheter maintenant. Accueil : photo du soir « Elle t'attend à la maison. », « Pas que la nuque » (nuque, genou, mollet), Le Duo avec bouton d'achat direct, animation Massage/Chaleur gardée, la tortue sur sa table basse, questions. Fiche : photos à faire défiler, TurtleZen en grand, description en petit, courte description, choix Une / Duo, Ajouter au panier, volets.
- **Trio supprimé le 26/12 (avis de l'utilisateur : personne n'en prend 3 ; même marge que le Duo, un masseur de plus à avancer).** Plus de compte à rebours : le Duo n'a pas de date de fin. Ne pas remettre d'urgence sans vraie date.
- **PRIX PASSÉS EN ,99 (26/12, demande de l'utilisateur) : 69,99 € l'unité, 124,99 € le Duo.** Partout : Shopify, pages, SEO, articles en brouillon, plans. Marges presque identiques (moins de 10 centimes d'écart).
- **ESSAI VISUEL À RETIRER AVANT L'OUVERTURE : `snippets/tz-essai.liquid`** (appelé en bas de `layout/theme.liquid`). Faux avis (4,8, 312 avis), prix barrés 99,99 / 199,98 €, compteurs, « Le plus choisi », Duo choisi d'avance. Demandé par l'utilisateur pour voir le rendu dans le vrai thème, sans le mot « exemple » ; il a dit qu'il ne le publiera pas et qu'on revérifie ensemble. Sécurité : ne s'affiche pas si le thème est publié. Aucun prix barré enregistré dans Shopify. Pour l'enlever : supprimer le fichier et la ligne du layout.
- **Panier refait (26/12, d'après des captures TikTok envoyées par l'utilisateur) :** étapes de livraison avec la tortue qui avance (`snippets/tz-etapes.liquid`), total dans le bouton (« Commander, 69,90 € »), offre Duo sous l'article, gain du Duo (`snippets/tz-gain.liquid`), logos des paiements vraiment activés. Fiche : Duo encadré avec étiquette « 14,90 € de moins ». Écartés exprès : minuteur « ton panier expire », étoiles sans avis, faux prix barrés, « le plus populaire », « protection colis » payante. Envoyé au thème non publié (commit 700a543). Panier rempli vu seulement en local : à tester en ligne.
- **Nom des produits (26/12) :** « TurtleZen, masseur cou et nuque sans fil et chauffant » et « TurtleZen Duo, 2 masseurs cou et nuque sans fil et chauffants ». Le thème coupe à la première virgule : nom en grand, description dessous. Garder cette forme. Titres SEO inchangés. Google Shopping : envoyer le titre SEO sans « TurtleZen », pas le nom de la fiche (`2-google-ads.md`, « Attention au nom »). Fiche et accueil vus sur Shopify (téléphone) après ces changements : bons.
- Images : ElevenLabs, modèle Nano Banana, flow DcCczGMeGfQ5iCsWydJl, photo modèle = nœud ypZTbM1FexLaPmGGZGIr. **L'utilisateur autorise tous les crédits du forfait.** Il s'occupe lui-même de la mention sur l'origine des images : ne pas l'écrire, ne pas le lui rappeler.
- Pages mises à jour directement dans Shopify (`contenu/pages.json` est plus ancien). Reste à tester : clics du panier en ligne et paiement.
- Articles 1 et 2 du blog enregistrés en brouillon dans la vraie boutique (« Actualités »), à relire puis publier à l'ouverture.
- Installer : `theme/INSTALLER.md` ; thème TurtleZen toujours non publié.

**OUVRIR TURTLEZEN OU PAS (28/12, proposition, attend l'utilisateur) :** si NexLiving ne garantit pas par écrit les ventes après le 17 février avant le 8 janvier, ne rien dépenser pour TurtleZen et passer le budget au bracelet Garmin. En 3 semaines de pub, même 14 ventes par semaine laissent -140,44 €. Calcul : haut de `lancement/0-PLAN.md`.

**CE QUI ATTEND L'UTILISATEUR (28/12) : une seule liste, `docs/A-FAIRE-PAR-TOI.md`**, avec les messages à copier. Médiateur : piste CM2C, 48 € pour 3 ans au lieu de 150 € prévus (Pas vérifié). La tenir à jour au lieu de disperser les demandes.

**BATTERIE, À SAVOIR AVANT D'OUVRIR (27/12) :** dès le 18 février 2027, la batterie d'un appareil neuf doit être retirable. Le stock déjà en Pologne avant cette date devrait rester vendable (considérant 12, Officiel, extrait). Il faut la réponse écrite de NexLiving (message 4A, question 7, complétée) : version conforme, ou nombre de masseurs en stock avant cette date avec preuve. Sinon, « épuisé » le 17 février au soir. Détail : `lancement/7-risques-et-corrections.md`, risque 9. Les trois produits Google Ads n'ont pas de batterie.

**Notice en français (27/12, soir) :** brouillon de 3 petites pages dans `creations/masseur-nuque/lancement/notice/` (HTML et PDF). NE PAS l'envoyer : boutons, durée d'une séance, arrêt automatique, âge, nettoyage, référence et adresses manquent, en jaune. Il faut des photos de toutes les pages de la notice du fabricant (l'utilisateur en a peut-être une, ou le vendeur : message 4A, question 3).

**Mots à exclure de Google Ads (27/12, soir) :** liste de `lancement/2-google-ads.md` complétée avec les enseignes et marques que les gens tapent (relevé des suggestions Google). À recopier dans la campagne au moment de la créer.

**Méthode Google Shopping d'une vidéo (captures de l'utilisateur, 26/12) :** ajoutée en partie 4 de `lancement/2-google-ads.md`. CPC manuel, clic maximum = clic moyen + 25 %, plafonné à 0,85 / 1,30 €. Images non mises dans le dépôt (public, personne reconnaissable).

**Test « niche validée par Google Ads » (27/12) :** demande et vendeurs prouvés ; il manque la preuve que des boutiques paient Google Ads pour ce produit. Attendre 3 captures google.fr de l'utilisateur (seuil : 3 boutiques sponsorisées). Le site de transparence de Google bloque les robots : ne pas insister. Détail : haut de `lancement/2-google-ads.md`.

**Réglages vérifiés dans la vraie boutique (27/12) :** euros, français seul, France seule, livraison à 0 €. Nom encore « Ma boutique ».

**Page de rétractation (27/12), À FINIR :** `templates/page.retractation.liquid` est dans le thème non publié (md5 vérifié). Reste : (1) `pageUpdate` de la page 735402164614 avec `templateSuffix: "retractation"` et le texte sans la phrase jaune « ÉBAUCHE » ; (2) `rebase`, puis capture téléphone ; (3) envoi d'essai ; (4) accusé : réponse 15 de `8-service-client.md`, à la main le jour même. Aucune application nécessaire pour ouvrir (article D221-5 relu le 27/12 : « délai raisonnable », pas « automatique »). Les modifications Shopify attendent maintenant une autorisation à l'écran : ne pas les lancer la nuit, l'appel reste bloqué.

**Indicateurs de campagne :** compétence `.claude/skills/verdict-campagne/` (choisis avec l'utilisateur le 26/12).

**Rôles de Claude (26/12, demandés un par un par l'utilisateur) :** copywriting et CRO faits (fiche : tortue qui s'allume, 6 questions, rassurance ; panier : passage au Duo, code promo et note retirés) ; media buying : `2-google-ads.md` prêt, rien de lancé ; service client : `lancement/8-service-client.md` ; e-mails : `lancement/9-emails.md` et `lancement/emails/`, à coller à l'ouverture. **Créas : en dernier, avec l'utilisateur.**

**Taxes, à régler avec le SIRET :** Shopify compte aujourd'hui 20 % de TVA dans le prix (20,82 € sur le Duo). Si l'utilisateur est en franchise de TVA (il n'en facture pas), couper ce calcul avant l'ouverture. Le prix payé ne change pas. **Mention à écrire en 2027, si tu es en franchise :** « TVA non applicable, article 293 B du CGI ». La loi change de numérotation, mais l'ancienne mention reste acceptée jusqu'au 31/12/2027 ([service-public](https://entreprendre.service-public.gouv.fr/vosdroits/F36244?lang=en), Officiel, lu en extrait). Ne pas recopier « L. 223-3 » ou « L. 233-3 » : les blogs se contredisent (Pas vérifié). À relire avant la première facture. Cotisations 2027 : 12,3 % pour la vente et seuil de TVA à 85 000 €, inchangés d'après [LégiSocial](https://www.legisocial.fr/reperes-sociaux/cotisations-sociales-auto-entrepreneurs-2027.html) et d'autres guides (Pas vérifié, budget 2027 pas confirmé) : nos calculs de marge restent bons.

**Livraison et retours (décidé par l'utilisateur le 26/12) :** la fiche affiche « Livraison à partir du … » (vrai minimum), la fourchette complète est dans le panier et dans « Livraison et retours ». Calcul automatique : commande + 6 jours au plus tôt, + 12 au plus tard, sans dimanche ni jour férié. Source : arrivée 1-5 janvier vue au paiement le 26/12 (6 à 10 jours), plus 2 jours de marge ajoutés par Claude. Réglable dans le thème (`tz_livraison_min`, `tz_livraison_max`) : à revérifier sur l'annonce avant l'ouverture. Retour payé par le client s'il change d'avis, par nous en cas de défaut. Port réglé à 0 € dans Shopify (marché France). Pages livraison, retours, questions et conditions à jour dans Shopify : cette version fait foi sur `contenu/pages.json`.

## Où est quoi
- `creations/masseur-nuque/` : TurtleZen, le produit en cours (boutique, plan de lancement).
- `boutique/`, `creations/vander/`, `photos/`, `docs/DECISION-VANDER.md`, `docs/LANCEMENT-7-JOURS.md` : Vander. **Intouchable.**
- `systeme/`, `donnees/` : calculs et mémoire des produits.
- `docs/` : mission, reprise, file de travail, recherches utiles.
- `archives/recherche-produit/` : ancienne recherche (produits refusés, décisions dépassées). Rien n'est supprimé. Anciennes versions de ce fichier et de la file : `REPRISE-ancienne.md`, `FILE-DE-TRAVAIL-ancienne.md`.

## Conversations Claude gardées (26/12)
🐢 TurtleZen (celle-ci) ; 👔 Vander, trois conversations ; 🐱 Ronronde, en pause ; 🎬 Vidéo, trois conversations. Les 27 autres sont archivées, récupérables.

## Décisions de l'utilisateur
- **Créatifs et vidéos : c'est lui qui gère (26/12). Ne plus en parler, ne pas écrire de scripts.** Claude s'occupe du site, du SEO, de Google Ads et du reste.
- Ne jamais reproposer : pack Mariée, foulard, soie, toile ou peinture photo, sacoche, charms, bracelets duo homme, bijou à photo cachée.
- En réserve : plateforme vibrante noire, duo aimanté, galets muraux (`archives/recherche-produit/`).
- Ne pas toucher à la boutique Vander ni à ses prix barrés.
- Une seule réponse, pas des listes. Aucun achat, message à un tiers, publication ou dépense sans son accord. Lancement dans la semaine après le SIRET.

## Ce qui attend l'utilisateur
SIRET ; a-t-il encore son ancien masseur (pour filmer) ; réponse écrite d'Ecologic à garder, emballages compris ; domaine de TurtleZen ; devis assurance et médiateur ; dépôt GitHub en privé. Réglé selon lui le 26/12 : PDF conforme, recyclage de l'appareil pas à sa charge, nom libre à l'INPI. Pas de masseur de test : ne plus le demander.

## En changeant de compte
- Le nouveau compte doit avoir accès à ce dépôt GitHub (public : n'y mettre ni donnée personnelle, ni lien de la boutique d'essai).
- Le réveil de chaque heure et le point de 19 h 37 appartiennent à l'ancien compte : les recréer sur le nouveau, les couper sur l'ancien.
- Les connecteurs (Shopify, Alibaba, etc.) sont à reconnecter.
