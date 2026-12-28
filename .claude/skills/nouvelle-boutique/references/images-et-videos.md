# Images et vidéos

L'utilisateur gère les créas (26/12) : images du site oui, vidéos et pubs seulement s'il le demande.

## Images du site (ElevenLabs, modèle `gemini-nano-banana-3`)
Méthode retenue pour TurtleZen, après un premier modèle abandonné car l'objet tenait dans une position impossible.
1. **Partir de vraies photos** du produit, avec l'accord écrit du vendeur : dessus, dessous, porté. Jamais celles d'un concurrent ou d'un client.
2. Créer un flow et y joindre les photos (`creative_attach_reference_file`).
3. Faire **une photo modèle** parfaite. Dire le rôle de chaque référence : l'une donne la matière et la couleur, l'autre la pose, l'autre l'anatomie.
4. Relier cette photo modèle à **toutes** les images suivantes (`connect_from`) : l'objet reste le même partout.
5. 2 essais par image, format 4:5, 2K. Regarder chaque image en grand et compter les pièces.
Crédits : `account_get_usage` avant ; demander le prix (`estimate_only`) avant une série. Ne jamais relancer pour « réessayer » une génération en cours : elle est payée deux fois.

Texte type, en anglais, à adapter :
> The attached reference provides the exact product and its natural resting pose: [description précise, nombre de pièces].
> Create a natural product photograph [usage : first picture of a shop page]. The product [pose vraie] on [surface], seen from [angle], it fills [60-75] percent of the width. [Lumière : daylight from a large window on the left], real contact shadows, honest unretouched colours, slight film grain, [50-80] mm lens. Keep the product exactly as in the reference. Real size about [X] cm. No text, no logo.

Série utile : fond uni pour la fiche, ambiance du soir avec un vide en haut pour le titre, porté ou utilisé (visage hors cadre ou personne inventée), détail, lot de deux.
Refuser si : pose impossible, taille fausse, pièce en trop, texte inventé, usage interdit par la notice.

Couleurs des vêtements : partir de la photo du fournisseur. Corriger la teinte, pas les plis (`boutique/outils/doublure_grise.py`, `recolor_marron.py`, `visuels.py`).

## Vidéos
**L'IA montre l'ambiance, le téléphone montre la preuve.** Un produit qui se transforme ou se démontre se filme pour de vrai.
- Trame : capter (0-3 s), séduire, convertir. Prévoir 30, 15 et 6 s.
- Clips Kling, puis montage HyperFrames. Un plan = un envoi. Prix noté dans nos fichiers : 40 unités, environ 3,90 $ (à revérifier).
- **Bloc de fidélité** à la fin de chaque texte : « The product stays exactly identical to the reference images: same colours, same parts, same proportions. Natural hands, no morphing. No text, no logo. »
- Écrire pour chaque plan « Refuser si : … ».
- Pas de musique du commerce ajoutée au montage.

Modèles : `boutique/videos/maison/CONCEPT.md`, `boutique/videos/LISEZMOI.md`, `creations/vander/briefs-video.md`, `creations/vander/storyboards.md`, `creations/masseur-nuque/lancement/4-meta.md`. Montage : `boutique/outils/montage_maison.py`, `montage_viral.py`.
Carrousels 1080 × 1350 : `creations/vander/carrousels/fabriquer.js`.
Créateurs : brief, message et contrat dans `creations/masseur-nuque/lancement/3-createurs-et-veille.md`.
