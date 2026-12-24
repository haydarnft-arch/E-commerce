# Audit du système et plan (24/12/2026)

## Ce qui existait déjà
| Fonction demandée | Avant ce soir | Maintenant |
|---|---|---|
| Recherche chaque soir | oui, 19 h 37, 4 recherches générales | gardée, une seule tâche ; elle suit `veille-du-soir` et les 7 agents |
| Au moins 10 pistes, 3 retenues | non | écrit dans la routine, premier passage le 25/12 |
| Mémoire des produits | notes dans un long texte | base `donnees/`, 36 produits le 24/12 au soir |
| Détection d'une accélération | non | `base.py evolution` : 3 relevés sur 14 jours au moins, donc **rien à conclure avant le 7 janvier** |
| Calcul complet, 15/30/45 € | à la main | `finance.py`, testé |
| Note sur 100 | non | `base.py noter` : sans preuve datée, 0 point |
| Laboratoire pub | scripts Vander existants | agent `creative-director`, seulement sur un produit retenu |
| Audit Shopify | ponctuel | agent `shopify-growth`, premier audit ci-dessous |
| Suivi des ventes, bilan | non | `bilan-semaine`, prêt, utile à la première vente |

## Connecteurs
| Outil | État constaté | Usage |
|---|---|---|
| Shopify | connecté à « Vander », essai gratuit, 0 commande | audit et brouillons |
| Gmail, Google Drive, Agenda | connectés, non utilisés ici | plus tard, sans envoi automatique |
| ElevenLabs, Canva | connectés | vidéos et visuels ; crédits non vérifiés ce soir |
| Brandsearch | connecté mais **0 requête autorisée** | inutilisable sans abonnement |
| Meta Ads, TikTok Ads | aucun connecteur vu | chiffres à fournir en captures |

Détail des accès aux données : `recherches/acces-aux-donnees.md`.

## Ce que le système ne peut pas faire
- Voir seul les pubs Meta et TikTok, ni les courbes précises de Google Trends. Solution : captures de l'utilisateur, puis demande d'accès officiel à Meta.
- Lire Trustpilot, Alibaba et AliExpress de façon fiable : contrôle anti-robot ou refus.
- Utiliser le deuxième abonnement : une session ne voit que son propre compte.
- Garantir un gagnant ou des ventes.

## Boutique Vander : constat (lecture seule, 26 articles actifs)
Bloquant avant d'ouvrir :
1. Mentions légales : nom, SIRET, adresse ; médiateur aussi dans les CGV.
2. Forfait Shopify et mot de passe.
3. **Prix barrés** (14 articles sur 26, ex. 139,99 € → 119,99 €) alors que la boutique n'a rien vendu : risque signalé. **L'utilisateur a dit le 24/12 de ne pas y toucher : on n'y touche pas.**
4. « Préparée sur mesure » (page Livraison) : l'article est standard, risque signalé. Même décision de l'utilisateur : ne pas y toucher.
5. Composition du haut manches longues absente des ensembles 3 pièces.
À corriger ensuite :
6. **Guide des tailles vide** : la fenêtre existe dans le thème, mais aucun tableau en cm n'est rempli (thème en ligne lu le 24/12). Première cause de retour probable. Il faut les mesures du fournisseur.
7. CGV, retours et livraison existent en pages, pas dans les règles officielles de Shopify (visibles au paiement).
8. Expédition depuis la Chine non indiquée : à dire clairement, le délai l'est déjà.
9. Coûts Shopify à 62,00 € et 56,53 € : cohérents avec le devis.

## Plan
| Quand | Quoi |
|---|---|
| Fait le 24/12 | mission, agents, base, calculs, note, routine |
| 25/12 au 31/12 | veille chaque soir ; brouillons Vander ; vidéos gratuites préparées |
| Semaine du SIRET | `LANCEMENT-7-JOURS.md` |
| Dès le 7/01 | premières vraies évolutions dans la base |
| Première vente | suivi quotidien, bilan du dimanche, vrais chiffres dans `parametres.json` |
| Ensuite | accès Meta officiel, connecteur pub, décision Brandsearch seulement si la veille prouve son utilité |
