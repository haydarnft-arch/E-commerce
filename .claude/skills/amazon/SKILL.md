---
name: amazon
description: Monter un site Shopify « style Amazon » pour un seul objet vendu en lot, exactement comme PageLune (police, couleurs, fiche produit, lot mis en avant, prix barré, panier, bouton qui suit, questions, livraison datée). À utiliser dès que l'utilisateur dit « skill Amazon », « style Amazon », « le même site que PageLune », « fais-moi un site » pour un nouveau produit, ou veut refaire une fiche ou un panier de cette façon.
---

# Site style Amazon

Demandé par l'utilisateur le 29/12/2026 : le site PageLune lui plaît (« il est trop bien »), il veut le même pour chaque nouveau produit sans tout réexpliquer. `CLAUDE.md` prime.
**Ce n'est pas prouvé par des ventes** : PageLune n'a encore rien vendu. Après les 7 jours de pub, corriger ce guide avec les vrais chiffres.

## Quand il change de produit
Il dit seulement « skill Amazon » et le nouveau produit (31/12/2026 : « j'ai juste à te dire ça pour que tu construises »). Suivre `references/parcours.md` du début à la fin, sans lui faire réexpliquer la méthode. **Avis franc et chiffres d'abord**, puis construire tout de suite s'il dit oui.
Il ne décide que : produit, prix, nom, argumentaires, dépense, ouverture. Tout le reste se choisit seul et se montre fini.
Publier : ce qu'il demande de changer se publie directement après contrôle (règle du 30/12, donnée pour PageLune ; la confirmer une fois pour la nouvelle boutique). Les idées de Claude restent en brouillon.

## Les réponses qu'on a déjà : ne pas reposer ces questions
- Tout le site dans ce style, pas seulement la fiche. Boutons jaune et orange gardés (décision du 29/12).
- **Vouvoiement partout**, sans exception.
- **Le lot est choisi d'avance** et mis en avant partout. L'unité reste en vente, plus chère à la pièce.
- Livraison incluse, France métropolitaine, date calculée. Retours 30 jours à la charge du client, réponse sous 48 h.
- « Vous économisez X € » à côté de la somme des prix à l'unité, barrée.
- Vidéo : bouton « Voir la vidéo » sous la photo, jamais dessus (30/12).
- **Aucun avis repris du fournisseur**, même annoncé comme tel (décision du 29/12 : ça tuerait la crédibilité). Les vrais avis s'affichent seuls quand ils existent.
- Rien qui fasse fuir sur la fiche (exemple : « piles non fournies »). Ce qui manque est dit une fois, simplement, dans les conditions de vente.

## Ce qu'il faut avoir avant
Appliquer l'étape 1 de `nouvelle-boutique` : prix livré, papiers, demande. Marge du lot et de l'unité, ventes à atteindre : `outils/chiffres.py`. Puis demander **en un seul message** ce qui manque : lien et captures de l'annonce, notice, photos permises, prix du lot et de l'unité. **Chercher d'abord dans le dépôt et dans les captures déjà reçues.**

## Les étapes du site (temps 4 du parcours)
1. **Préparer** (une commande, le modèle n'est pas touché) :
   ```
   python3 .claude/skills/amazon/outils/demarrer.py <dossier> <Marque> <adresse-du-produit>
   ```
   Crée `creations/<dossier>/boutique/` avec tout le thème au nouveau nom, `A-CHANGER.md` (chaque ligne qui parle encore de la lampe) et `A-VALIDER.md` (ouverture).
2. **Marque** : nom vérifié par l'utilisateur d'abord (adresse .fr et .com, INPI, TMview), puis 4 couleurs, logo → `references/design.md`.
3. **Textes et lot** : `references/vente.md`, puis vider `A-CHANGER.md` ligne par ligne.
4. **Page par page** : `references/pages.md`. Vérifier que chaque bloc a sa raison d'être pour CE produit.
5. **Photos** : l'outil de l'étape 6 donne la liste exacte. Méthode : `nouvelle-boutique/references/images-et-videos.md`.
6. **Voir le résultat avant Shopify** : prix et noms dans `boutique.json`, puis
   ```
   cd <dossier temporaire> && npm i liquidjs @fontsource/fira-sans @tailwindcss/browser
   node /home/user/E-commerce/.claude/skills/amazon/outils/rendu.js <dossier boutique> <dossier des captures>
   ```
   10 captures : accueil, fiche, panier et fenêtre du panier. **Les regarder toutes**, l'outil ne voit que les débordements, les trous et les erreurs.
7. **Shopify**, sur un thème non publié → `references/installer.md`.
8. Cadeau, pub, soirs et décision : `references/parcours.md`. E-mails, loi, ouverture : `nouvelle-boutique`.

Après une modification des outils : `python3 .claude/skills/amazon/outils/test_amazon.py`.

## Fini quand
- [ ] `A-CHANGER.md` vide, plus un mot de la lampe, plus un « [À REMPLIR] ».
- [ ] Les 10 captures sont propres, puis les mêmes pages dans Shopify, téléphone et ordinateur.
- [ ] En 3 secondes sur téléphone : ce que c'est, combien, comment l'acheter.
- [ ] Prix identiques sur l'accueil, la fiche, le lot, le panier et la fenêtre du panier.
- [ ] Aucun tutoiement, y compris les titres du panier et les messages du script.
- [ ] Rien de faux (liste dans `references/vente.md`).
- [ ] L'utilisateur l'a vu sur son téléphone. Rien n'est publié sans son oui clair.

## Ordre et offre, appris sur PageLune (30/12/2026)
Repérés en relisant le parcours, pas encore mesurés avec de vrais visiteurs.
- Première ligne de la fiche : ce que ça change pour le client (« Lisez sans allumer la chambre. »), puis le nom de l'objet. Phrase assez large pour tous ceux qui cherchent l'objet ; le public précis (le couple) vient dans les images plus bas.
- Après l'achat : images et usage, puis lots, détails, questions. Adresse de l'usine et sécurité tout en bas, mais toujours présentes.
- La carte du cadeau (`pl-offre`) va dans le panier seulement ; la fiche reste légère, le cadeau y tient en quelques mots. Un cadeau numérique utile, reçu le jour même, répond à l'attente de la livraison. Jamais de valeur en euros inventée, et l'envoi doit être en place avant d'ouvrir.
- **Rien de posé sur la photo principale** : les boutons vont dessous (l'utilisateur ne voyait plus le produit).
- Un lot se dit « lot de 2 [objets] » partout où le prix apparaît : titre, prix, bouton, barre du bas, panier. **Jamais « duo »**. Un premier visiteur n'avait pas compris que le prix valait pour deux.
- Pas d'onglet qui mène à une partie vide.
- Une animation ou un jeu qui ne répond à aucune question du client ne sert à rien. Refusés : lampe 3D, « Essayer dans le noir », « Le pacte du lit partagé ». Ne pas les recréer pour un autre objet.

## Le risque à connaître
Copier l'allure d'un site connu peut être reproché en France (parasitisme : profiter de la réputation d'un autre). L'utilisateur le sait et garde ce style. **Ne pas lui refaire la leçon**, mais ne jamais ajouter : le nom ou le logo d'Amazon, « Prime », « Choix d'Amazon », leur police, leurs textes ou leurs images. Si Amazon écrit un jour : lui dire de montrer le message, et corriger tout de suite.
