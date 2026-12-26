# Brief commun : trouver LE pack (24/12/2026)

Demande de l'utilisateur : un pack créé par nous, lié à une saison, un thème ou un moment, qui colle à ce qui marche en ce moment sur TikTok, Instagram et Facebook en France. Il veut un produit final, pas une liste.
- Vente possible : fin janvier à juin 2027 (SIRET en attente, échantillon à tester). Usines chinoises fermées autour du 06/02/2027.
- Dates : Saint-Valentin 14/02, Pâques 28/03, fête des mères 30/05, fête des pères 20/06, départs d'été.
- Prix 60 à 90 €. Objets : 10 à 14 € au total, un seul vendeur si possible, colis de moins de 1 kg, 3 à 5 objets.
- Coût rendu client multiplié par 3 minimum. Calcul : `python3 systeme/finance.py --mode taxes_comprises --retours 0.05` et aussi `--mode chine_tva_vente --categories N`.
- Le pack doit valoir plus que ses objets : un problème réglé ou un moment vécu, un avant/après filmable en 5 secondes, et un nom clair. Test : « pourquoi ne pas acheter chaque objet sur Amazon ou Temu ? »
- Exclus : électronique, piles, cosmétique, bougies et parfums, alimentaire, contact alimentaire non prouvé, santé, enfant et jouets, vêtements à tailles, marques et copies. Refusés par l'utilisateur : harnais, bracelet cubain, sac de sport femme, legging, plaid brodé. Voir `python3 systeme/base.py liste`.
- Le pack sacoche + portefeuille (`archives/recherche-produit/decisions/PRODUIT-CHOISI.md`) est le repère à battre.
- Honnêteté : lien et étiquette pour chaque chiffre (Lu sur la page / Extrait / Pas vérifié). Aucune vente ou vue inventée. Un site refusé = une tentative. Jamais facebook.com. Aucun achat, message, inscription. Pas de commit, rien dans donnees/.
- Français simple. Rapport court : tes 3 packs classés, et celui que tu défends.
