# Relais entre les deux comptes Claude

L'utilisateur travaille avec deux comptes Claude sur ce dépôt. Aucun ne voit les conversations de l'autre : seul ce qui est poussé sur GitHub est partagé. `main` est la version commune.

**Au début de chaque session**
1. `git fetch origin`, puis fusionner `origin/main` dans la branche de travail.
2. Regarder si une branche `claude/...` a des commits absents de `main` (`git branch -r --no-merged origin/main`). Si oui, les fusionner aussi : c'est du travail pas encore regroupé.
3. Lire `SUIVI.md`, puis `docs/FILE-DE-TRAVAIL.md`.

**Après chaque tâche finie, sans attendre la fin** (la limite peut tomber à tout moment)
1. Mettre à jour `SUIVI.md` : fait, à faire, attend l'utilisateur, une ligne de journal datée.
2. Commit, fusionner `origin/main`, puis pousser sur la branche de travail et sur `main` (`git push origin HEAD:main`). L'utilisateur l'a autorisé le 24/12/2026.
3. Jamais de force-push sur `main`. Si le push est refusé, refaire fetch et fusion. Si l'environnement interdit `main`, pousser sur la branche et le dire.

# Règles de travail

- Avant de construire quoi que ce soit (boutique, produit, pub, achat d'outil), juger d'abord si l'idée tient :
  marge connue (prix fournisseur), demande prouvée (bibliothèque publicitaire Meta : concurrents en France avec
  des pubs actives depuis 30 jours ou plus), vente autorisée (règles Meta, cosmétique, dispositif médical, CE).
  Si une donnée clé manque, la réclamer avant de construire.
- Donner un avis franc et le garder. Ne pas changer d'avis parce que l'utilisateur doute : changer seulement
  avec des chiffres ou des faits nouveaux, et dire lesquels.
- Si c'est non, dire non clairement et donner la meilleure alternative.
- Choisir directement, pas de liste pour/contre. Réponses courtes, en français simple.
- Avant de dire qu'une info manque (prix fournisseur, livraison, marges, décisions passées), la chercher dans
  `boutique/PLAN-CASH.md`, `boutique/REPRISE-BOUTIQUE-MATCHA.md` et `boutique/videos/LISEZMOI.md`.
- Chaque information donnée porte son origine, avec le lien : « Officiel » (État, UE, Meta, Shopify, texte de loi),
  « Ton fournisseur / tes notes » (devis, chiffres du projet) ou « Pas vérifié » (blogs qui vendent un outil,
  chiffres sans méthode). Ne jamais présenter un chiffre « Pas vérifié » comme une vérité, ni en faire un conseil.
- Ne pas employer de mot technique (agent, 3PL, DDP, CPM…) sans l'expliquer en une phrase simple.

# Point de repère

- `docs/MISSION.md` est la mission donnée par l'utilisateur. Elle prime sur les anciens critères de produit. Les règles d'honnêteté et de sources ci-dessus restent valables.
- Chaque soir : compétence `veille-du-soir`. Le dimanche : `bilan-semaine`. Agents : `.claude/agents/`.
- Mémoire des produits : `systeme/base.py` (données dans `donnees/`). Calculs : `systeme/finance.py`, jamais de tête. Tests : `python3 systeme/test_systeme.py`.
- Bibliothèque publicitaire Meta : pas de lecture automatique de facebook.com. Passer par l'accès officiel ou par les captures de l'utilisateur.
