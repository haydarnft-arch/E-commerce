#!/usr/bin/env python3
"""Lecture du soir, PageLune sur Google Ads. Chiffres cumulés depuis le début, dépense telle qu'affichée par Google :
python3 systeme/soir.py --depense 90 --clics 225 --paniers 12 --lots 3 --seules 0"""
import argparse
FRAIS = 1.236  # payé / affiché : frais et TVA de Google (creations/lampe-lecture/lancement/google-ads.md)
LOT, SEULE = (44.99, 16.64), (34.99, 12.34)  # prix, marge avant pub (systeme/finance.py, 10 % de retours)


def lecture(depense, clics, paniers, lots, seules=0):
    if min(depense, clics, paniers, lots, seules) < 0: raise ValueError("pas de chiffre négatif")
    ventes, paye = lots + seules, depense * FRAIS
    ca, marge = lots * LOT[0] + seules * SEULE[0], lots * LOT[1] + seules * SEULE[1]
    if clics < 100: bloque = "trop tôt : attendre 100 clics"
    elif paniers / clics < .04: bloque = "la fiche, le prix ou l'offre : peu de paniers"
    elif ventes / clics < .01: bloque = "le paiement, le délai ou la confiance : des paniers, peu de ventes"
    elif marge < paye: bloque = "la pub par vente est trop chère"
    else: bloque = "rien : la pub est remboursée"
    return {"ventes": ventes, "pub_payee": round(paye, 2), "resultat": round(marge - paye, 2), "bloque": bloque,
            "pub_par_vente": round(paye / ventes, 2) if ventes else None, "roas_google": round(ca / depense, 2) if depense else None,
            "roas_minimum": round(ca / (marge / FRAIS), 2) if ventes else round(LOT[0] * FRAIS / LOT[1], 2)}


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--depense", type=float, required=True)
    for n in ("clics", "paniers", "lots"): a.add_argument("--" + n, type=int, required=True)
    a.add_argument("--seules", type=int, default=0)
    for k, x in lecture(**vars(a.parse_args())).items(): print(f"{k} : {'inconnu' if x is None else x}")
