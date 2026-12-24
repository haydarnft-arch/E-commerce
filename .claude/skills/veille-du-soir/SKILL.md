---
name: veille-du-soir
description: Routine quotidienne de recherche produit avec les 7 agents (radar, marché, CFO, sourcing, créa, Shopify, directeur). À utiliser chaque soir ou quand l'utilisateur demande « lance la veille ».
---

# Veille du soir

Références : `docs/MISSION.md` (prime sur les anciens critères de `recherche-produit`), `CLAUDE.md`, `research_notes/Veille quotidienne/BRIEF.md`.
Si un type d'agent n'est pas proposé, lancer un `general-purpose` en lui faisant lire `.claude/agents/<nom>.md`.

1. **Mémoire.** Mettre la branche à jour. `python3 systeme/base.py liste` puis `evolution`. Lire le dernier rapport.
   Si un rapport du jour existe déjà, le compléter, ne pas refaire la recherche.
2. **Radar** : au moins 10 pistes, 5 secteurs. En même temps, un `market-intelligence` remesure les 3 produits À SURVEILLER vus il y a le plus longtemps.
3. **Tri** : garder 3 pistes. Écarter : électronique, cosmétique, alimentaire, santé, prix hors 50-120 €, copie de marque, déjà refusé.
4. **Approfondir en parallèle** : `market-intelligence` et `sourcing` sur les 3 pistes, puis `cfo`.
5. **Directeur** : contrôle, note sur 100, verdict. Le n° 1 reçoit l'analyse complète.
6. **Creative director** seulement si verdict GO.
7. **Enregistrer** : chaque produit étudié, refusé compris, avec `base.py ajouter`, `observer`, `noter`, `statut`. Rapport dans `research_notes/Veille quotidienne/AAAA-MM-JJ/rapport.md`.
   Résumé daté dans `boutique/recherche-produit/janvier-2027.md`. Commit et push. Pas de pull request.
8. **Répondre court** : 3 meilleures pistes, n° 1 s'il existe, preuves de demande, preuves publicitaires (ou « non accessibles »), concurrents, prix, fournisseurs,
   calcul avec 15/30/45 €, risques, verdict, une seule action pour l'utilisateur.

Limiter à 20 recherches par agent. Si le quota ou un accès manque, s'arrêter proprement, enregistrer et le dire.
Interdits sans accord : acheter, dépenser, publier, modifier le thème en ligne, écrire à quelqu'un.
