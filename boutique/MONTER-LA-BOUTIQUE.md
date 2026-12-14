# Monter la boutique Vander sur Shopify, étape par étape

Tout ce qui est entre [crochets] est à remplacer (email, SIRET…).

---

## 1. Créer la boutique
1. Va sur shopify.com/fr et crée le compte, avec l'offre de départ (souvent 1 €/mois les premiers mois).
2. Pays : **France**. Devise : **Euro**.
3. Nom de la boutique : **Vander**.

## 2. Réglages de base (Paramètres, en bas à gauche)
- **Détails de la boutique** : nom, email de contact, fuseau horaire Paris.
- **Taxes et droits** : désactive la collecte de TVA pour la France. Tu es en franchise de TVA, donc tu ne factures pas de TVA.
- **Langues** : français.
- **Informations légales** : il faut un numéro de SIRET. La micro-entreprise se crée gratuitement sur autoentrepreneur.urssaf.fr. Demande l'ACRE en même temps.
- **Médiateur de la consommation** : il est obligatoire quand on vend à des particuliers. Exemples : CNPM Médiation Consommation, Médicys. Adhère à l'un d'eux et note son nom pour les mentions légales.

## 3. Importer les produits (5 minutes)
1. **Produits → Importer**.
2. Choisis le fichier `produits-shopify.csv`.
3. Clique sur **Importer les produits**. Shopify récupère les photos tout seul.
4. Vérifie le résultat :
   - **9 produits** : gilet en 6 coloris, veste en 3 coloris ;
   - deux choix sur chaque fiche :
     - **Ensemble** : « 3 pièces – avec haut » à **129 €**, « 2 pièces – sans haut » à **115 €** ;
     - **Taille** : S, M, L, XL, XXL.
   - **Coût par article** : renseigné pour que Shopify calcule ta marge. Ce sont des estimations à 1 $ ≈ 0,86 €.

Quand ChatGPT aura refait des photos, ouvre le produit concerné, supprime l'ancienne photo et glisse la nouvelle à la même place.

## 3 bis. Catégorie et attributs (déjà réglé dans le fichier, à compléter)
La **catégorie** est déjà remplie à l'import pour les 9 produits : **Vêtements et accessoires > Vêtements > Ensembles de vêtements**. Elle sert à Google Shopping, aux filtres de la boutique et aux réglages de taxes.

Sous la catégorie, Shopify affiche des **attributs**. Ouvre chaque produit et remplis ceux-ci (environ 1 minute par produit) :

| Attribut | À mettre |
|---|---|
| Couleur | la couleur du produit **+ Beige** (pour le gris : + Gris) |
| Taille | S, M, L, XL, XXL |
| Sexe cible | Homme |
| Tranche d'âge | Adultes |
| Tissu | Polyester |
| Motif | Uni |

Laisse tous les autres attributs vides.

## 4. Collections (Produits → Collections → Créer une collection)
Choisis le type **Automatisée** et la condition « Balise du produit est égal à… ». Écris les noms exactement comme dans le tableau : le thème retrouve les collections par leur nom.

| Collection | Balise |
|---|---|
| Ensembles gilet | `gilet` |
| Ensembles veste | `veste` |
| Tous les ensembles | `ensemble` |

**Filtres** : installe l'application gratuite **Search & Discovery** de Shopify. Dans **Filtres**, ajoute **Couleur**, **Taille** et **Prix**. Le filtre Couleur fonctionne grâce à l'attribut Couleur rempli à l'étape 3 bis.

## 5. Livraison (Paramètres → Expédition et livraison)
1. Dans **Expédition générale**, garde uniquement la zone **France**.
2. **Ajouter un tarif** :
   - Nom : **Livraison suivie – 10 à 15 jours ouvrés** ;
   - Prix : **4,90 €**, avec **livraison gratuite dès 60 €** (c'est ce qui donne envie d'ajouter une pièce : la barre du panier affiche « Plus que X € pour la livraison offerte »).
3. Supprime les autres tarifs.
4. Sur cette boutique, la livraison du paiement se règle dans le **marché France** (Paramètres → Marchés → France → Livraison). Le seuil de 60 € est aussi écrit dans le thème (`snippets/vander-seuil.liquid`) : changer les deux ensemble.

## 6. Paiements (Paramètres → Paiements)
- **Shopify Payments** : carte bancaire, Apple Pay, Google Pay.
- **PayPal** : ajoute-le. Il inclut le paiement en 4 fois pour le client, sans frais en plus pour toi.

## 7. Pages
### Pages à créer (Boutique en ligne → Pages)
Les textes sont plus bas.
- **Livraison et retours**
- **FAQ**
- **Mentions légales**
- **Contact** : choisis le modèle « contact » à droite.

### Politiques (Paramètres → Politiques)
1. Clique sur **Créer à partir d'un modèle** pour la politique de remboursement, la politique de confidentialité et les conditions d'utilisation.
2. Dans la politique de remboursement, mets le même texte de retours que la page « Livraison et retours ».

## 8. Thème Vander (même présentation que Glance)
Le thème est prêt : `vander-theme.zip`. Il part d'Horizon, le thème gratuit de Shopify utilisé par Glance. Couleurs, police, logo et textes sont déjà réglés.

1. **Contenu → Fichiers → Importer des fichiers** : envoie les 6 images du dossier `theme-images` **sans changer leur nom** :
   - `vander-accueil.jpg`, `vander-accueil-mobile.jpg`
   - `vander-reversible.jpg`, `vander-collection.jpg`
   - `vander-logo.png`, `vander-favicon.png`
2. **Boutique en ligne → Thèmes → Ajouter un thème → Importer un fichier zip** : choisis `vander-theme.zip`.
3. Sur le thème **Vander**, clique **⋯ → Publier**.
4. Clique **Personnaliser** pour vérifier. Si une image manque, clique sur la section, puis **Image → Sélectionner** et choisis-la.

Ce que tu obtiens :
- **Bandeau du haut**, 3 messages qui défilent : livraison offerte dès 60 €, réversible, paiement en plusieurs fois.
- **En-tête** : logo Vander au centre, menu à gauche, recherche et panier à droite.
- **Accueil** :
  1. grande photo avec « Deux looks. Une seule pièce. » ;
  2. les ensembles ;
  3. les 4 avantages ;
  4. le bloc Réversible ;
  5. « Acheter par catégorie ».
- **Bas de toutes les pages** :
  - photo des 5 ensembles « Le chic, sans effort. » ;
  - « À propos de Vander » ;
  - inscription email, moyens de paiement et mention TVA.

**Réseaux sociaux** : quand tu as tes comptes, va dans **Personnaliser → bas de page → Liens sociaux** et colle tes liens Instagram, TikTok et Snapchat.

### Menus (Boutique en ligne → Navigation)
- **Menu principal** : Tous les ensembles · Ensembles gilet · Ensembles veste · FAQ · Contact
- **Menu de pied de page** : Livraison et retours · FAQ · Mentions légales · Conditions · Confidentialité · Contact

## 9. Email de confirmation (Paramètres → Notifications → Confirmation de commande)
Ajoute cette phrase sous le message de remerciement :

> Votre ensemble est préparé spécialement pour vous. Il vous sera livré sous 10 à 15 jours ouvrés. Vous recevrez votre numéro de suivi par email dès l'expédition.

## 10. Applications (Boutique d'applications Shopify)
- **ParcelPanel** : page de suivi de colis.
- **TikTok** et **Facebook & Instagram** : installe les pixels dès maintenant, même sans pub. Ils apprennent dès les premières visites.
- **DSers** : on le branche quand le fournisseur aura confirmé le dropshipping.

## 11. Commande test
1. **Paramètres → Paiements** : active le **mode test**.
2. Passe une commande complète.
3. Vérifie que tu reçois bien l'email de confirmation.
4. Désactive le mode test.

## 12. Nom de domaine
**Paramètres → Domaines → Acheter un domaine** (environ 15 €/an). Shopify indique lesquels sont libres. Prends le premier disponible dans cet ordre : `vander.fr`, `vanderwear.com`, `wearvander.com`, `vander-paris.com`.

---

# Textes des pages (à copier-coller)

## Livraison et retours

**Livraison offerte dès 60 € d’achat en France métropolitaine** (4,90 € en dessous).
Chaque ensemble est préparé à la commande. Vous le recevez sous **10 à 15 jours ouvrés**. Votre numéro de suivi vous est envoyé par email dès l'expédition.

**Retours**
Vous disposez de **14 jours** à compter de la réception pour nous retourner un article, sans avoir à vous justifier (article L221-18 du Code de la consommation).
1. Écrivez-nous à [email] avec votre numéro de commande.
2. Renvoyez l'article non porté, avec ses étiquettes, à l'adresse que nous vous indiquons. Les frais de retour sont à votre charge.
3. Vous êtes remboursé sous 14 jours après réception du colis, sur le moyen de paiement utilisé.

**Article abîmé ou erreur de taille de notre part ?** Écrivez-nous avec une photo, on s'occupe de tout à nos frais.

## FAQ

**Quand vais-je recevoir ma commande ?**
Sous 10 à 15 jours ouvrés. Chaque ensemble est préparé à la commande. Vous recevez votre numéro de suivi par email dès l'expédition.

**La livraison est-elle payante ?**
Elle est offerte dès 60 € d’achat en France métropolitaine. En dessous de 60 €, elle coûte 4,90 €.

**Comment choisir ma taille ?**
La coupe est ajustée : prenez votre taille habituelle. Entre deux tailles, prenez la taille au-dessus. Un doute ? Écrivez-nous, on vous conseille.

**Comment fonctionne le réversible ?**
La veste et le gilet ont deux faces : une face couleur et une face claire. Il suffit de les retourner pour changer de look.

**Quelle est la différence entre 2 et 3 pièces ?**
L'ensemble 2 pièces comprend la veste ou le gilet et le pantalon. L'ensemble 3 pièces ajoute le haut manches longues assorti.

**Puis-je payer en plusieurs fois ?**
Oui, en choisissant PayPal au moment du paiement.

**Puis-je retourner un article ?**
Oui, sous 14 jours après réception. Voir la page Livraison et retours.

**Comment vous contacter ?**
Par email à [email] ou via la page Contact. Réponse sous 24 h.

## Mentions légales

**Éditeur du site**
[Prénom Nom], entrepreneur individuel (micro-entreprise)
SIRET : [numéro]
Adresse : [adresse]
Email : [email]
TVA non applicable, art. 293 B du CGI.
Directeur de la publication : [Prénom Nom]

**Hébergement**
Shopify International Limited, Victoria Buildings, 2e étage, 1-2 Haddington Road, Dublin 4, D04 XN32, Irlande.

**Médiation de la consommation**
En cas de litige, vous pouvez recourir gratuitement au médiateur : [nom du médiateur], [site du médiateur].
