# Usine à vidéos Vander

Fabrique des vidéos TikTok / Reels (1080 × 1920, 30 i/s) façon « Mais attendez ! » à partir
d'une voix off et des photos produit. Sous-titres mot par mot calés sur la voix.

    python3 boutique/outils/usine_videos.py              # toutes les vidéos
    python3 boutique/outils/usine_videos.py kaki-probleme  # une seule

- `videos.json` : la liste des vidéos (couleur, face claire, script, texte dit, fichier voix).
- `voix/` : les voix off (mp3, wav ou m4a). Une voix enregistrée au téléphone marche aussi :
  les sous-titres se calent tout seuls dessus.
- `sortie/` : les vidéos finies, prêtes à poster. Pas de musique dedans : ajoute un son
  tendance dans TikTok / Instagram, volume bas sous la voix.
- Scripts disponibles : `probleme` (« Les gars, on a un gros problème… »),
  `surtout-pas` (« Ne prends surtout pas… »), `prix` (« 119,99 € pour un ensemble… »).
  Chaque phrase du texte = un plan ; garder le même découpage en phrases.
- Les vidéos annoncent « le 2e ensemble -20 % » et « livraison offerte » :
  la remise automatique doit être active avant de poster.

## Pub 20 s (HyperFrames)

Pub « marque » sans voix : gilet qui se retourne, mannequin, 6 coloris, ensemble 3 pièces, écran final.
Musique faite maison (aucun service payant), -14 LUFS environ.

    python3 boutique/outils/pub_vander.py        # images détourées, photos, musique -> pub-vander/assets
    cd boutique/videos/pub-vander
    npx hyperframes@0.10.46 render -q delivery -o ../sortie/vander-pub-20s.mp4

Tout le montage est dans `pub-vander/index.html` (textes, minutage, animations).

## Pub Kling « Réversible » (21,6 s)

Vidéo : `sortie/vander-pub-kling.mp4`. Les 12 plans viennent de Kling 3.0 (1080p, sans son), animés à partir des vraies photos du produit posées sur un fond studio sable.

- `outils/pub_kling.py images` : fabrique les images de départ (`pub-kling/images-depart/`).
- `outils/pub_kling.py lancer A D …` puis `suivre` : envoie les plans à Kling et télécharge les clips (`pub-kling/clips/`). Un seul envoi par plan. Le suivi est dans `pub-kling/kling.json`.
- `outils/montage_kling.py` : coupe et étalonne les clips, crée la musique, écrit `pub-kling/index.html`.
- Rendu : `cd pub-kling && npm run render`, puis compression en CRF 18.

Coût : 40 unités sur le pack de 100 (environ 3,90 $). Les clips bruts restent téléchargeables chez Kling pendant 30 jours ; ils sont gardés ici.
Sur TikTok, active l'étiquette « Contenu généré par l'IA ».

## Campagne « Deux faces » (Maison Vander) — 30 s, 15 s, 6 s

- Concept, script et storyboard : `maison/CONCEPT.md`.
- 8 nouveaux plans Kling 3.0 Omni (M1–M8, prompts dans `outils/pub_kling.py`) + plans de la pub Kling.
- Montage : `python3 boutique/outils/montage_maison.py prep` puis `… 30`, `… 15`, `… 6` (chaque version a son propre montage et sa musique), rendu HyperFrames depuis `boutique/videos/maison`.
- Fichiers : `sortie/vander-deux-faces-30s.mp4`, `-15s.mp4`, `-6s.mp4` (1080×1920, 30 i/s).
- TikTok : activer « Contenu généré par l'IA ».

## Format viral « Escalator » (15 s)

- Caméra fixe, le même homme monte l'escalator et le coloris change à chaque temps (6 coloris), puis spin : le gilet passe du kaki au crème.
- Plans Kling Omni X-{coloris} (3 s) et S (5 s) dans `outils/pub_kling.py` ; montage `python3 boutique/outils/montage_viral.py`.
- Fichier : `sortie/vander-escalator-15s.mp4`. TikTok : activer « Contenu généré par l'IA ».

## « Livraison de nuit » (14,4 s)

- Autoroute de nuit → conducteur en gilet kaki → parking, le coffre s'ouvre sur les ensembles → écran de fin.
- Plans Kling Omni G1–G3 (`outils/pub_kling.py`, dict GOFAST). G3-flou.mp4 = logo du constructeur flouté.
- Montage : `python3 boutique/outils/montage_nuit.py`. Fichier : `sortie/vander-livraison-de-nuit-14s.mp4`.

## Go-fast Vander (30 s, sans musique)

- Amsterdam de nuit → autoroute → parking à Paris → coffre plein d'ensembles → il montre le gilet bordeaux.
- Nouveau visage (casting K1, `pub-kling/images-depart/visage.jpg`), voiture de référence `voiture.jpg`.
- Plans Kling Omni avec son natif (moteur, vent, portière) : C1, C2, D1–D4, D5b, D6b, D7. Logos flous : D5b-flou.
- Montage : `python3 boutique/outils/montage_gofast.py`. Fichier : `sortie/vander-gofast-30s.mp4`.
- Pas de musique : ajouter un son tendance dans TikTok / Instagram (son d'origine à ~30 %).

## Go-fast v2 (30 s) — `sortie/vander-gofast-30s.mp4`
- Une seule voiture (RS3 noire), logos et plaques floutés (`E0-flou`, `E6-flou`, `E8-flou`).
- Conducteur énervé, regard sur la route, aucun texte à l'écran, coupes de 0,5 à 2,5 s.
- Son : uniquement les sons natifs Kling (moteur, pneus, portière, coffre) + impacts. Pas de musique.
- Refaire : `python3 boutique/outils/montage_gofast2.py` puis rendu HyperFrames dans `boutique/videos/maison`.
