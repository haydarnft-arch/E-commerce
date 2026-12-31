#!/usr/bin/env python3
"""Prépare un nouveau site « style Amazon » à partir du thème PageLune.

    python3 demarrer.py <dossier> <Marque> <adresse-du-produit> [--prefixe xx]
    exemple : python3 demarrer.py stylos-effacables Griboui stylos-effacables-griboui

Copie seulement : le thème PageLune ne change pas. Refuse d'écraser une boutique existante.
"""
import argparse, json, pathlib, re, sys, unicodedata

RACINE = pathlib.Path(__file__).resolve().parents[4]
MODELE = RACINE / "creations/lampe-lecture/boutique/theme"
OUVERTURE = RACINE / ".claude/skills/nouvelle-boutique/references/ouverture.md"
INUTILES = {"pl-gestes.liquid", "pl-pourquoi-deux.liquid", "pl-fin.liquid"}
ANCIEN = re.compile(r"\blampes?\b(?!\.|\s*=)|lumi[eè]re|teintes?\b|\blire\b|\blit\b|\blisez\b|lecture|lect(?:eur|rice)s?|\blivres?\b|chapitre|\bpages? éclair|encore une page|\bdort\b|pince|\bcol\b|\bpiles?\b|chevet|\bLED\b|\bABS\b|allum|éteint|éclair|gilet|\bnuits?\b|enfants|histoires?\b|recueil|Daudet|Maupassant|chambre|réveill", re.I)
LOT = re.compile(r"times: 2\b|divided_by: 2\b|\bduos?\b|les deux|lots? de 2|\b2 lampes|les 2\b", re.I)
VIDE = "[À REMPLIR]"


def principal():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("dossier")
    a.add_argument("marque")
    a.add_argument("produit", help="fin de l'adresse du produit dans Shopify")
    a.add_argument("--prefixe", help="2 à 4 lettres ; par défaut, tiré de la marque")
    a.add_argument("--dans", type=pathlib.Path, default=RACINE / "creations", help=argparse.SUPPRESS)
    o = a.parse_args()
    slug = re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", o.marque.lower()))
    prefixe = o.prefixe or slug[:2]
    for nom, valeur, regle in (("Dossier", o.dossier, r"[a-z0-9][a-z0-9-]*"), ("Adresse du produit", o.produit, r"[a-z0-9][a-z0-9-]*"), ("Marque", slug, r"[a-z][a-z0-9]{2,}"), ("Préfixe", prefixe, r"[a-z][a-z0-9]{1,3}")):
        if not re.fullmatch(regle, valeur):
            sys.exit(f"{nom} impossible : « {valeur} ».")
    if prefixe in {"pl", "tz", "s"}:
        sys.exit(f"Préfixe « {prefixe} » déjà pris : en donner un autre avec --prefixe.")
    if re.search(r"[<>\"'{}&]", o.marque):
        sys.exit("Marque : pas de guillemet, d'apostrophe ni de signe < > { } &.")
    sortie = o.dans / o.dossier / "boutique"
    if sortie.exists():
        sys.exit(f"{sortie} existe déjà : rien n'est écrasé.")
    if not MODELE.is_dir() or not OUVERTURE.is_file():
        sys.exit("Thème modèle ou guide d'ouverture introuvable : rien n'est créé.")

    def renomme(t):
        t = t.replace("lampe-de-lecture-pagelune", o.produit)
        t = re.sub(r"(?<![A-Za-z0-9])pl(?=[-_])", prefixe, t)
        return t.replace("PageLune", o.marque).replace("Pagelune", o.marque).replace("pagelune", slug)

    def vide_les_faits(t):
        """Les données légales et techniques de la lampe ne doivent jamais arriver chez un autre produit."""
        for bloc in (r'<dl class="pl-contacts">.*?</dl>', r"<summary>Spécifications du produit</summary><div><dl>.*?</dl>"):
            t = re.sub(bloc, lambda m: re.sub(r"<dd>(?!PageLune).*?</dd>", f"<dd>{VIDE}</dd>", m[0], flags=re.S), t, flags=re.S)
        return t

    mots, lots, n = [], [], 0
    for source in sorted(MODELE.rglob("*")):
        if not source.is_file() or source.name in INUTILES | {"DESIGN.md"}:
            continue
        cible = renomme(str(source.relative_to(MODELE)))
        texte = renomme(vide_les_faits(source.read_text(encoding="utf-8")))
        fichier = sortie / "theme" / cible
        fichier.parent.mkdir(parents=True, exist_ok=True)
        fichier.write_text(texte, encoding="utf-8")
        n += 1
        if source.suffix == ".css":
            continue  # noms de classes seulement ; les couleurs : references/design.md
        for liste, motif in ((mots, ANCIEN), (lots, LOT)):
            t = [f"- [ ] ligne {i} : `{l.strip()[:150].replace('`', chr(39))}`" for i, l in enumerate(texte.splitlines(), 1) if motif.search(l) or (liste is mots and VIDE in l)]
            if t:
                liste += [f"\n### {cible}\n"] + t
    (sortie / "images").mkdir()
    (sortie / "boutique.json").write_text(json.dumps({"marque": o.marque, "slug": slug, "prefixe": prefixe, "produit": o.produit, "prix_lot": 4499, "prix_un": 3499, "nom_lot": "Lot de 2", "nom_un": "Un seul"}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    (sortie / "A-VALIDER.md").write_text(OUVERTURE.read_text(encoding="utf-8"), encoding="utf-8")
    (sortie / "A-CHANGER.md").write_text(
        "# Ce qui parle encore de la lampe\n\nÀ réécrire pour le nouvel objet, pas à remplacer mot à mot. Cette liste repère des mots, pas le sens : relire aussi le reste.\n"
        f"« {VIDE} » : papiers du nouveau vendeur seulement. Ne jamais reprendre ceux de la lampe.\n\n"
        "## 1. Textes et faits\n" + "\n".join(mots) +
        "\n\n## 2. Le lot (le thème compte 2 objets par lot)\n\nSi le lot n'est pas de 2, changer chaque calcul de cette liste.\n" + "\n".join(lots) + "\n", encoding="utf-8")
    print(f"{n} fichiers de thème dans {sortie}, préfixe « {prefixe} ».\nEnsuite : prix dans boutique.json, photos dans images/, puis A-CHANGER.md.")


if __name__ == "__main__":
    principal()
