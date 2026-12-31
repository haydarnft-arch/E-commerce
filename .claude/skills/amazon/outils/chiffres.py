#!/usr/bin/env python3
"""Les chiffres d'un nouveau produit, avant de construire : marge, clic, ventes à atteindre, quand augmenter la pub.

    python3 chiffres.py --prix-lot 44.99 --achat-lot 14.97 --prix-un 34.99 --achat-un 11.58

Les prix d'achat sont LIVRÉS en France, taxes comprises (capture du panier fournisseur), jamais ceux de l'annonce.
"""
import argparse, math, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[4] / "systeme"))
from finance import calcul
from soir import FRAIS


def chiffres(prix_lot, achat_lot, prix_un, achat_un, clic=.40, jour=30, jours=7, retours=.10):
    if min(prix_lot, achat_lot, prix_un, achat_un, clic, jour, jours) <= 0:
        raise ValueError("tous les chiffres doivent être au-dessus de zéro")
    lot, un = (calcul(p, a, 0, "taxes_comprises", retours=retours)["reste_avant_pub"] for p, a in ((prix_lot, achat_lot), (prix_un, achat_un)))
    paye = jour * jours * FRAIS
    clics = round(jour * jours / clic)
    r = {"marge_lot": round(lot, 2), "marge_un": round(un, 2), "pub_payee": round(paye, 2), "clics": clics,
         "economie_affichee": round(2 * prix_un - prix_lot, 2), "alertes": []}
    if lot > 0:
        r["ventes_equilibre"] = math.ceil(paye / lot)
        r["sur_100"] = round(100 * r["ventes_equilibre"] / clics, 1)
        r["ventes_pour_augmenter"] = math.ceil(1.3 * paye / lot)
        r["cout_max_google"] = round(lot / FRAIS, 2)
        r["roas_minimum"] = round(prix_lot * FRAIS / lot, 2)
        r["clic_max_a_2_sur_100"] = round(.02 * lot / FRAIS, 2)
    if lot <= 0: r["alertes"].append("le lot perd de l'argent avant même la pub : ne pas construire à ces prix")
    elif lot <= un: r["alertes"].append("le lot rapporte moins que l'unité : revoir les prix")
    if r.get("sur_100", 0) > 3: r["alertes"].append("il faut plus de 3 acheteurs sur 100 pour rembourser la pub : très dur pour une boutique neuve")
    if r["economie_affichee"] <= 0: r["alertes"].append("le lot coûte autant que deux unités : pas d'économie à afficher")
    return r


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for n in ("prix-lot", "achat-lot", "prix-un", "achat-un"): a.add_argument("--" + n, type=float, required=True)
    a.add_argument("--clic", type=float, default=.40)
    a.add_argument("--jour", type=float, default=30, help="budget par jour affiché dans Google")
    a.add_argument("--jours", type=int, default=7)
    for k, x in chiffres(**vars(a.parse_args())).items():
        if k != "alertes": print(f"{k} : {x}")
        else: print(*[f"ATTENTION : {t}" for t in x], sep="\n", end="\n" if x else "")
