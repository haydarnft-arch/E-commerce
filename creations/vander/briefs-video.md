# Briefs vidéo Vander : Kling et autres outils (24/12/2026)

**Rien n'a été lancé. Chaque génération se fait seulement avec l'accord de l'utilisateur, après affichage du coût.**

## La règle : l'IA montre une ambiance, le téléphone montre la preuve

| Kling peut faire | Kling ne doit jamais faire |
|---|---|
| Un décor, une lumière, un mouvement de caméra | Le retournement du gilet présenté comme réel |
| Une marche, un portrait, un plan de coupe | La taille, le tombé, la vraie couleur, la solidité |
| L'ouverture d'un plan de 3 à 5 s | Un faux client, un faux avis, un faux colis reçu |

Un geste inventé par l'IA ne prouve rien. Les 5 vidéos de `storyboards.md` se tournent donc **sans IA**. Les plans ci-dessous servent de décor, 3 à 5 secondes par vidéo.

**Étiquette :** activer « Contenu généré par l'IA » sur TikTok, et écrire « Images créées par IA » à l'écran sur les autres réseaux. L'Union européenne impose depuis le 2 août 2026 de signaler les contenus réalistes trompeurs créés par IA ([Officiel, Commission européenne](https://digital-strategy.ec.europa.eu/policies/guidelines-transparency-ai-generated-content), extrait vu le 24/12/2026, page non ouverte). Le cas exact d'un mannequin de pub : à confirmer. On étiquette donc toujours.

## Ce qui existe déjà

- 53 plans envoyés, **200 unités consommées** au total (Mon calcul, `boutique/videos/pub-kling/kling.json`). Solde restant : **inconnu**, à lire dans le compte.
- Coûts constatés dans ce fichier pour les plans relevés, en 1080p sans son : 4 unités pour 5 s, 2,4 unités pour 3 s. Avec le son, 5 unités pour 5 s. 40 unités ont coûté environ 3,90 $ (Tes notes, `boutique/videos/LISEZMOI.md`). Prix actuel : inconnu.
- Déjà faits, à ne pas refaire : appartement haussmannien, escalier, balcon, salon, bibliothèque, cour, valet, escalator, go-fast.
- **D'abord réutiliser les clips de `boutique/videos/pub-kling/clips/`.** Aucun nouveau plan n'est nécessaire pour les 5 premières vidéos.

## Réglages communs

- Kling 3.0 Omni, 9:16, 1080p, sans son, un seul plan. Le programme `boutique/outils/pub_kling.py` sait déjà le faire ; il faudra y ajouter ces textes.
- Images de référence : deux vraies photos de la même couleur. Ne pas mélanger gilet et veste.
- Un seul envoi par plan. On regarde le résultat avant d'envoyer le suivant.
- **Bloc de fidélité, à coller à la fin de chaque texte :**

> The outfit stays exactly identical to the reference images: same colours, same collar, same silver zip, same pockets, same fit, white sneakers. Natural hands, natural walk, realistic fabric, no morphing. The garment is never turned inside out on screen. No text, no logo, no brand, no extra people in focus.

## Cinq briefs Kling

### K1. Le reflet de la vitrine (concept émotionnel 1), 5 s
- Références : `photos/ensemble-gilet-reversible/ensemble-gilet-reversible-marine-1-face.jpg` et `photos/ensemble-gilet-reversible/ensemble-gilet-reversible-marine-6-gilet-seul.jpg`
- Texte :
> @image_1 shows a man wearing a navy blue zip vest with a cream collar, a cream sweater and navy trousers. @image_2 shows the exact same vest alone. Early evening on a quiet city street after rain. This same man slows down beside an unbranded dark shop window, sees his reflection, straightens his collar once, breathes out, then looks ahead. Medium shot from the side, his reflection soft in the glass, 50mm, locked camera with a very slow push-in, warm interior light against blue dusk.
- Refuser si : le reflet porte un autre vêtement, une enseigne est lisible.

### K2. Le dimanche soir (concept émotionnel 2), 5 s, sans personnage
- Références : `photos/ensemble-gilet-reversible/ensemble-gilet-reversible-gris-6-gilet-seul.jpg` et `photos/ensemble-gilet-reversible/ensemble-gilet-reversible-gris-5-a-plat.jpg`
- Texte :
> @image_1 shows a charcoal grey zip vest with a cream collar and lining. @image_2 shows the same vest with its matching sweater and trousers. Quiet bedroom at night, one warm bedside lamp. The full outfit hangs neatly on a single wooden hanger on a plain door, a pair of plain white sneakers on the floor below. The lamp light slowly dims. Static camera, 35mm, calm, soft shadows. No person.
- Refuser si : le nombre de pièces change.

### K3. La veste, enfin en mouvement, 5 s
- Pourquoi : les plans existants montrent surtout le gilet. Le programme n'utilise aucune photo de la veste.
- Références : `photos/ensemble-veste-reversible/ensemble-veste-reversible-marine-1-face.jpg` et `photos/ensemble-veste-reversible/ensemble-veste-reversible-marine-6-veste-seule.jpg`
- Texte :
> @image_1 shows a man wearing a navy blue zip jacket with a cream collar, long sleeves with elastic cuffs, a cream sweater and navy trousers. @image_2 shows the exact same jacket alone. Bright cold morning, empty riverside path. This same man walks toward the camera at an easy pace, one hand in his trouser pocket, breath slightly visible. Full body then medium, camera tracks backward at chest height, 35mm, natural light.
- À écrire au montage : « Haut non compris. » Refuser si les manches disparaissent.
- Le programme ne connaît que les photos du gilet par couleur : pour la veste, passer par la série `GOFAST` avec les chemins complets.

### K4. Terrasse, couleur marron, 5 s
- Références : `photos/ensemble-gilet-reversible/ensemble-gilet-reversible-marron-1-face.jpg` et `photos/ensemble-gilet-reversible/ensemble-gilet-reversible-marron-6-gilet-seul.jpg`
- Texte :
> @image_1 shows a man wearing a dark brown zip vest with a camel collar, a camel sweater and dark brown trousers. @image_2 shows the exact same vest alone. Late afternoon sun on a small unbranded cafe terrace. This same man is seated, puts down a plain white cup, stands up smoothly and walks out of frame to the right. Medium shot, fixed camera, 50mm, low golden light, empty tables behind him.
- Usage : début de « Trop, pas assez, juste ». Refuser si la tasse se déforme.

### K5. Le portant, six couleurs, 5 s, sans personnage
- Références : `boutique/theme-images/vander-gilets-6-couleurs.jpg` et `photos/ensemble-gilet-reversible/ensemble-gilet-reversible-kaki-6-gilet-seul.jpg`
- Texte :
> @image_1 shows six zip vests: navy blue, black, olive green, charcoal grey, dark brown and burgundy. @image_2 shows the exact shape of the vest. The same six vests hang in that exact order on a simple black metal rail in a bright plain room. The camera glides slowly from left to right at chest height, very slight movement of the fabric, soft daylight, shallow depth of field. Exactly six vests. No person.
- Refuser si : il y en a cinq ou sept, ou si une couleur est inventée.
- `pub_kling.py` attend une couleur et un numéro de photo dans la série `OMNI`. Cette image de thème demande la série `GOFAST`, qui accepte un chemin de fichier.

Coût prévu si les cinq sont validés un jour : 5 × 4 = **20 unités**, sur la base des coûts déjà constatés. À revérifier avant envoi.
**Ordre :** K3, puis K1. Les autres seulement si une vidéo gratuite montre que l'angle intéresse.

## Contrôle de chaque clip
- [ ] Couleurs, col, zip et poches identiques aux photos, du début à la fin
- [ ] Mains, visage et démarche naturels
- [ ] Bon nombre de pièces et de vêtements
- [ ] Aucun logo, texte ou marque visible
- [ ] Aucun retournement simulé
- [ ] Étiquette IA et délai de 10 à 15 jours ouvrés ajoutés

Un seul « non » : le clip ne sort pas.

## Briefs pour les autres outils

| Outil | À quoi il sert | Brief | Limite |
|---|---|---|---|
| **Téléphone** | Toute la preuve | Suivre `storyboards.md` | Aucun filtre de couleur |
| **CapCut** | Montage simple des 5 vidéos | 1080 × 1920, 30 i/s, coupe tous les 1,5 à 3 s, sauf la prise unique du chrono | Vérifier que la musique est permise pour un usage commercial |
| **Usine à vidéos du projet** (`boutique/outils/usine_videos.py`) | Sous-titres mot par mot avec ta voix | Déposer ta voix dans `boutique/videos/voix/`, une phrase par plan | Ajouter la phrase du délai au texte |
| **HyperFrames** | Écran de fin commun | Fond sable, logo, « Préparé à la commande. Livré en 10 à 15 jours ouvrés. », 2 s, sans animation rapide | Texte lisible sur un petit téléphone |
| **Canva** | Les 5 carrousels | 1080 × 1350, photo pleine page, une phrase par image, même police partout | Images du dépôt seulement, pas d'image payante |
| **ElevenLabs** | Voix de secours pour la vidéo 2 | Voix française homme, calme, sans ton publicitaire | Ta voix est préférable. Ne jamais faire passer cette voix pour un client. Consomme des crédits : accord avant |

**Texte de voix pour la vidéo 2, prêt à lire :**
> Tu cherches un ensemble hollandais ? Vérifie trois choses. Un : combien de pièces. Ici, gilet, haut et pantalon. Deux : l'étiquette. Le gilet, c'est du polyester. Si on ne te le dit pas, demande. Trois : les centimètres. Pas seulement S, M ou L. Le mien se retourne aussi. Et il arrive en dix à quinze jours ouvrés.

## Montage mixte conseillé (15 s)
1. 0-2 s, téléphone : le vrai gilet, première seconde du retournement.
2. 2-6 s, téléphone : le geste entier.
3. 6-9 s, Kling K1 ou clip existant, « Images créées par IA » à l'écran.
4. 9-12 s, téléphone : face claire portée.
5. 12-15 s, écran de fin avec le délai.

Commence toujours par le vrai produit. Garde l'IA minoritaire.
