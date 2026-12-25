# Règle simple de l'utilisateur (25/12/2026, 12 h 50) : elle prime sur les autres briefs

1. Objet acheté **1 à 10 $** sur AliExpress ou Alibaba, à la pièce ou en très petite quantité, livrable au client (dropshipping, aucun stock).
2. **Très vendu sur les plateformes** : nombre de ventes ou d'avis affiché, lu, avec lien et date. C'est le critère de classement.
3. Revendu **60 à 70 €**. Il doit exister au moins une boutique, n'importe où, qui vend cet objet ou un équivalent 45 € ou plus : lien et prix lus.
4. Calcul : `python3 systeme/finance.py --prix 64.90 --achat-usd X --transport 7 --retours 0.10`. Il doit rester 15 € ou plus avant pub. Port de 7 € = supposé si non lu, le dire.
Signaler sans éliminer : prix Amazon ou Temu, concurrence.
Éliminer seulement : illégal, dangereux, marque ou copie, santé, cosmétique, alimentaire, enfant, électronique (refus de l'utilisateur), vêtements à tailles. Refusés par l'utilisateur : foulard, soie (taie, masque), mariée, sacoche simple.
Rien d'inventé. Page qui refuse = une tentative, aucun contournement. Jamais facebook.com. Aucun achat, message, inscription.

Méthode : au moins 15 objets regardés, au plus 18 recherches (ToolSearch « select:WebSearch,WebFetch »). Les listes Alibaba (« wholesale », « showroom ») sont souvent lisibles. Écrire dans `simple-<catégorie>.md`, même dossier, sans commit. Réponse en 10 lignes : 3 meilleurs, ventes affichées avec lien, achat, boutique qui le vend cher, reste avant pub, prix Amazon, risque, note de confiance franche.
