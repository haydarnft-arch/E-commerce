---
name: produit-google-ads
description: Trouver un produit très recherché toute l'année, à vendre par Google Ads (Shopping). À utiliser quand l'utilisateur demande un produit à gros volume, un produit pour Google Ads, un gros TAM ou une niche où il y a de la concurrence.
---

# Produit pour Google Ads

Décidé par l'utilisateur le 27/12/2026. Prime sur les anciens critères de produit. Les règles d'honnêteté et de sources de `CLAUDE.md` restent.

## Ce qui compte, dans cet ordre
1. **Très recherché** sur Google France, par le nom de l'objet.
2. **Constant toute l'année**, ou en hausse de janvier à décembre. Un pic est accepté si le creux reste solide.
3. **Vendu par Google Ads** : des boutiques y paient déjà.
4. **De la concurrence** : c'est une preuve, pas un défaut.
Le prix des concurrents ne compte pas. La marge est calculée et affichée, elle sert à fixer l'offre et le clic maximum.

## Note sur 100
| Critère | Points | Preuve demandée |
|---|---|---|
| Recherches | 30 | `systeme/suggestions.py` + volume publié ou capture de l'outil Google |
| Régularité | 20 | courbe ou source datée sur 12 mois |
| Google Ads | 20 | études de cas, boutiques spécialisées, annonceurs |
| Petites boutiques qui en vivent | 10 | au moins 3, avis récents |
| Vendable sans stock | 10 | un vendeur, un colis, une catégorie de douane, papiers |
| Place précise à prendre | 10 | un public ou une variante, 5 mots-clés longs |

**Portes, un seul « non » élimine :** interdit ou papiers impossibles ; déjà refusé par l'utilisateur ; stock obligatoire ; marque copiée ; perte à chaque vente même au prix visé.

## Déroulé
1. `grep` de chaque piste dans tout le dépôt, puis `base.py liste`.
2. Liste large (80 objets ou plus), mesurée avec `suggestions.py mesurer --fichier`.
3. En parallèle : `chasseur-de-niches`, `specialiste-google-shopping`, `market-intelligence`, `radar`.
4. Garder 8 finalistes. `sourcing` puis `cfo`.
5. `contradicteur` attaque les finalistes, `expert-ecommerce` choisit, `directeur` contrôle les preuves.
6. Rendre 3 produits, dans l'ordre, avec ce qui n'est pas prouvé. Enregistrer dans `base.py`, commit, push.

## Limites connues
- Le nombre exact de recherches par mois n'est lisible que par l'utilisateur (outil de mots clés de Google Ads). Ne jamais l'inventer.
- Google Trends, Google Shopping et AliExpress bloquent souvent les robots : captures de l'utilisateur, jamais de contournement.
- Trustpilot interdit toute lecture par robot (`docs/recherches/acces-aux-donnees.md`) : ne pas ouvrir ses pages, passer par des extraits de recherche ou des captures de l'utilisateur.
- « Suggestions » et « longues recherches » comparent les objets, elles ne prouvent pas un volume. Sans volume, sans annonces vues et sans prix livré écrit, un produit reste « À SURVEILLER ».
