# Apprentissages (une entrée par dimanche)

## Semaine du 21 au 27 décembre 2026
**État :** aucune vente, aucune pub (rien d'ouvert). 53 produits en mémoire : 35 rejetés, 18 à surveiller, aucun GO noté dans la base. TurtleZen presque prêt, boutique fermée.

**Appris**
1. **Les frais fixes par colis tuent les petits prix.** Douane de 5 € par type d'objet, port, TVA : un objet à 6 € vendu 34,99 € laisse 17,92 € si tout est compris, 2,09 € sinon (port supposé). Demander d'abord le total livré en France.
2. **Un pack de types différents venu de Chine coûte 5 € de plus par type.** Préférer un seul type, un coffret d'une seule catégorie, ou un stock en Europe.
3. **Chercher d'abord dans nos notes.** Le 27/12, la housse de canapé a été re-étudiée alors qu'elle était déjà refusée deux fois. Elle n'était pas dans `base.py` : règle ci-dessous.
4. **Un exemple de calcul doit partir des chiffres de l'utilisateur.** Pack voiture chiffré avec 28 € d'objets alors qu'il pensait à 6 €.
5. **Gros marché ne veut pas dire bon produit** : les housses venues de Chine sont notées 1,3 à 3,6 sur 5.
6. **Sources fermées aux robots :** AliExpress, Google Shopping, Google Trends, transparence des pubs. Les captures de l'utilisateur vont plus vite.
7. **Mesurer deux fois.** Les signaux affichés n'ont qu'un relevé : aucune accélération ne peut être prouvée.

8. **Le port décide.** Tapis de bain et sac pour chat étaient demandés, le port les tue. Un stock en Europe vaut environ 15 € de marge par vente à prix d'achat égal.
9. **Erreur du 27/12 :** des agents ont ouvert des pages Trustpilot alors que nos notes disent que ses conditions l'interdisent aux robots. Règle ajoutée aux compétences.

**Règles**
- Avant toute recherche : `grep` du produit dans tout le dépôt, pas seulement `base.py chercher`.
- Tout produit étudié, même refusé, entre dans `base.py` le jour même.
- Après le 5 janvier, un seul projet jusqu'à la fin du test (proposé à l'utilisateur, sans réponse pour l'instant).
