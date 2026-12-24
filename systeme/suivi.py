"""Suivi de caisse et règles d'arrêt (docs/DECISION-VANDER.md).

Une ligne par événement dans donnees/ventes.csv : date,type,montant,couts,note
  vente  : montant encaissé ; couts = achat, port et frais de cette vente (0 si pièce déjà comptée en « frais »)
  retour : montant remboursé ; couts = frais perdus en plus
  pub    : montant dépensé
  frais  : montant dépensé (Shopify, médiateur, lot, etc.)
Usage : python3 systeme/suivi.py [--budget 600] [--fichier donnees/ventes.csv]
"""
import argparse, csv, datetime as dt, pathlib

TYPES = ("vente", "retour", "pub", "frais")


def lire(chemin):
    lignes = []
    with open(chemin, encoding="utf-8", newline="") as f:
        for i, l in enumerate(csv.DictReader(f), 2):
            if l["type"] not in TYPES:
                raise ValueError(f"ligne {i} : type inconnu « {l['type']} », attendu {', '.join(TYPES)}")
            montant, couts = float(l["montant"]), float(l["couts"] or 0)
            if montant < 0 or couts < 0:
                raise ValueError(f"ligne {i} : écrire les montants sans signe moins")
            lignes.append((dt.date.fromisoformat(l["date"]), l["type"], montant, couts))
    return lignes


def bilan(lignes, budget=600.0, aujourdhui=None):
    s = {t: sum(m for _, ty, m, _ in lignes if ty == t) for t in TYPES}
    n = {t: sum(1 for _, ty, _, _ in lignes if ty == t) for t in TYPES}
    couts = sum(c for _, _, _, c in lignes)
    resultat = s["vente"] - s["retour"] - couts - s["pub"] - s["frais"]
    ventes = [d for d, t, _, _ in lignes if t == "vente"]
    jour = ((aujourdhui or dt.date.today()) - min(ventes)).days if ventes else 0
    alertes = []
    if n["vente"] >= 10 and n["retour"] / n["vente"] > 0.2:
        alertes.append("PAUSE : plus de 2 retours sur 10 ventes")
    if s["pub"] >= 90 and n["vente"] == 0:
        alertes.append("STOP PUB : 90 € dépensés sans vente")
    if s["pub"] > 90:
        alertes.append("Pub au-dessus du plafond de 90 €")
    if budget + resultat < 90:
        alertes.append("CAISSE : moins de 90 €, ne rien racheter")
    if ventes and jour >= 30:
        v = n["vente"]
        alertes.append("Jour 30 : " + ("on continue" if v >= 8 else "gratuit seulement" if v >= 3 else "on arrête d'investir"))
    return {"ventes": n["vente"], "retours": n["retour"], "encaisse": s["vente"] - s["retour"], "pub": s["pub"],
            "resultat": round(resultat, 2), "caisse": round(budget + resultat, 2), "jour": jour, "alertes": alertes}


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--budget", type=float, default=600)
    p.add_argument("--fichier", default=pathlib.Path(__file__).parent.parent / "donnees/ventes.csv")
    a = p.parse_args()
    b = bilan(lire(a.fichier), a.budget)
    print(f"Ventes : {b['ventes']} | retours : {b['retours']} | encaissé net : {b['encaisse']:.2f} € | pub : {b['pub']:.2f} €")
    print(f"Résultat : {b['resultat']:.2f} € | caisse estimée : {b['caisse']:.2f} € (sans le délai de versement Shopify)")
    for x in b["alertes"] or ["Aucune alerte."]:
        print("-", x)
