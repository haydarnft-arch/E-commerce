#!/usr/bin/env python3
"""Prépare le dossier d'une nouvelle boutique à partir des morceaux TurtleZen et Vander.

    python3 demarrer.py <dossier> <prefixe> [--vetement]

Copie seulement : les fichiers d'origine ne changent pas. Refuse d'écraser un dossier existant.
"""
import argparse, pathlib, re, sys

RACINE = pathlib.Path(__file__).resolve().parents[3]
TZ = RACINE / "creations/masseur-nuque"
VA = RACINE / "boutique/outils/theme-vander"

THEME_TZ = ["snippets/tz-livraison.liquid", "snippets/tz-etapes.liquid", "snippets/tz-mieux.liquid", "snippets/tz-gain.liquid",
            "templates/page.retractation.liquid", "assets/tz-boutique.js", "assets/turtlezen.css"]
THEME_VA = ["snippets/vander-seuil.liquid", "snippets/vander-complete-look.liquid", "snippets/vander-rassurance.liquid",
            "snippets/vander-stock-carte.liquid", "blocks/vander-guide-tailles.liquid", "blocks/vander-rassurance.liquid",
            "assets/vander.css", "assets/vander.js"]
ANCIEN = re.compile(r"turtle|tortue|carapace|masseur|massage|nuque|pologne|vander|matcha|gilet|kaki|\bduo\b|pétri|\bpattes?\b|#17483A|#DDEFE3|#FF8A3D|#0E2A22|#1F3329", re.I)


def renomme(texte, prefixe):
    texte = re.sub(r"(?<![A-Za-z0-9])tz(?=[-_])", prefixe, texte)
    texte = re.sub(r"(?<![A-Za-z0-9])vander(?=[-_])", prefixe, texte)
    return texte.replace("turtlezen.css", f"{prefixe}.css").replace("vander.css", f"{prefixe}-vetement.css").replace("vander.js", f"{prefixe}-vetement.js")


def principal():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("dossier")
    a.add_argument("prefixe")
    a.add_argument("--vetement", action="store_true", help="ajoute guide des tailles, livraison offerte, article assorti (Vander)")
    a.add_argument("--dans", type=pathlib.Path, default=RACINE / "creations", help=argparse.SUPPRESS)
    o = a.parse_args()
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", o.dossier):
        sys.exit("Dossier : minuscules, chiffres et tirets seulement.")
    if not re.fullmatch(r"[a-z][a-z0-9]{1,5}", o.prefixe) or o.prefixe == "tz":
        sys.exit("Préfixe : 2 à 6 lettres ou chiffres, commence par une lettre, pas « tz ».")
    sortie = o.dans / o.dossier
    if (sortie / "boutique").exists() or (sortie / "lancement").exists():
        sys.exit(f"{sortie} contient déjà une boutique : rien n'est écrasé.")

    copies = [(TZ / "boutique/theme" / f, f"boutique/theme/{f}") for f in THEME_TZ]
    copies.append((TZ / "lancement/emails/faire.py", "lancement/emails/faire.py"))
    if o.vetement:
        copies += [(VA / f, f"boutique/theme/{f}") for f in THEME_VA]
    manquants = [str(s) for s, _ in copies if not s.is_file()]
    if manquants:
        sys.exit("Fichiers d'origine introuvables, rien n'est créé :\n" + "\n".join(manquants))

    lignes = []
    for source, cible in copies:
        cible = renomme(cible, o.prefixe)
        texte = renomme(source.read_text(encoding="utf-8"), o.prefixe)
        fichier = sortie / cible
        fichier.parent.mkdir(parents=True, exist_ok=True)
        fichier.write_text(texte, encoding="utf-8")
        trouves = [f"- [ ] ligne {n} : `{l.strip()[:140].replace('`', chr(39))}`" for n, l in enumerate(texte.splitlines(), 1) if ANCIEN.search(l)]
        if trouves:
            lignes += [f"\n## {cible}\n"] + trouves

    ouverture = (pathlib.Path(__file__).parent / "references/ouverture.md").read_text(encoding="utf-8")
    (sortie / "boutique/A-VALIDER.md").write_text(ouverture, encoding="utf-8")
    (sortie / "boutique/IDENTITE.md").write_text(
        "# Identité\n\n**L'idée :** [une phrase qui vient de l'objet]\n\n## Couleurs\n\n| Nom | Code | Où |\n|---|---|---|\n"
        "| Principale | [#] | grands fonds |\n| Claire | [#] | fonds clairs |\n| Action | [#] | boutons d'achat, rien d'autre |\n| Texte | [#] | texte courant |\n\n"
        "## Polices\n\n- Titres : [ ]\n- Texte : [ ]\n\n## Ton\n\n[tu ou vous, deux phrases d'exemple]\n\n## Les 5 règles\n\n1. [ ]\n", encoding="utf-8")
    (sortie / "boutique/A-CHANGER.md").write_text(
        "# Lignes qui parlent encore de l'ancienne marque\n\nÀ réécrire, pas seulement à remplacer mot à mot. Relire aussi les autres lignes : cette liste repère des mots, pas le sens.\n"
        "À régler aussi : adresse du produit dans les morceaux du panier, délai de livraison, jours fériés mobiles (écrits jusqu'en 2028).\n"
        + "\n".join(lignes) + "\n", encoding="utf-8")
    print(f"{len(copies) + 3} fichiers dans {sortie}. Ensuite : boutique/IDENTITE.md, puis boutique/A-CHANGER.md.")


if __name__ == "__main__":
    principal()
