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
