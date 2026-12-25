# Nouvelle règle de l'utilisateur (25/12/2026) : trois critères

1. **Demande prouvée** en France : deux boutiques indépendantes ou plus vendent CE produit, avec des avis récents (12 mois) sur le produit lui-même ou presque tout leur catalogue. C'est le critère principal : classer par force de la demande.
2. **Trouvable sur Alibaba** : lien, prix lu, minimum de 20 pièces ou moins, vendeur noté.
3. **x2 minimum** : prix de vente / coût rendu client, taxes, port et envoi compris (`python3 systeme/devis.py`, port de lot réaliste selon le poids ; `finance.py` pour l'envoi direct). Donner aussi ce qui reste après 15 et 25 € de pub : x2 sur un petit prix peut perdre de l'argent, donc **reste avant pub de 25 € ou plus**.

Ce qui n'élimine plus : x3, 600 g, concurrence, prix bas ailleurs (à signaler), absence de nouveauté, pack ou produit seul.
Ce qui élimine toujours : illégal ou dangereux, marque ou copie, santé, cosmétique, alimentaire, enfant, électronique (refus de l'utilisateur), vêtements à tailles sauf demande exceptionnelle.
Refus personnels de l'utilisateur, à ne jamais reproposer : foulard (même soie), pack Mariée, sacoche simple. (« Pas de créatifs » = ne pas faire de visuels de pub pour le moment ; les loisirs créatifs et la peinture restent possibles.) Regarder les raisons dans `python3 systeme/base.py liste` : un refus pour marge x3 ou concurrence peut être rouvert ; un refus « par l'utilisateur » non.

Honnêteté : preuve avec lien et étiquette, rien d'inventé, note de confiance réelle non gonflée. Jamais facebook.com, aucune protection contournée, aucun achat, message ou inscription.
