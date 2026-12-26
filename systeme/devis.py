#!/usr/bin/env python3
"""Compare le devis d'un petit lot importé chez soi puis envoyé au client. Exemple (Zuoyikaili, prix affichés) :
python3 systeme/devis.py --objets-usd 13.90 --port-lot-usd 68.97 --packs 10 --prix 89.90 --limite 38
objets-usd = prix d'UN pack ; port-lot-usd = port de TOUT le lot. Taxes non comprises dans le devis."""
import argparse
from finance import calcul, v
DROIT, DOSSIER_LOT, ENVOI, CARTON, GUIDE = 0.04, 21.0, 7.90, 1.0, 0.50  # origine : archives/recherche-produit/Quete 8 sur 10/d8-couts-reels.md (dossier, carton, guide : hypothèses)

def devis(objets, port_lot, packs, prix, retours=0.05, guide=GUIDE, droit=DROIT, envoi=ENVOI):
    """Montants en euros. Droit et TVA d'import portent sur objets + port ; la TVA porte aussi sur le droit."""
    if packs < 1 or objets < 0 or port_lot < 0: raise ValueError("packs >= 1, montants >= 0")
    port = port_lot / packs
    taxe_droit = (objets + port) * droit
    tva = (objets + port + taxe_droit) * v("tva_import")
    importe = objets + guide + port + taxe_droit + tva + DOSSIER_LOT / packs
    rendu = importe + envoi + CARTON
    r = calcul(prix, rendu, 0, "taxes_comprises", retours=retours)
    return {"rendu": rendu, "lot_a_payer": importe * packs, "multiple": prix / rendu, "reste_avant_pub": r["reste_avant_pub"]}

if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for n in ("--objets-usd", "--port-lot-usd", "--prix"): a.add_argument(n, type=float, required=True)
    a.add_argument("--packs", type=int, default=10); a.add_argument("--limite", type=float, default=38.0)
    a.add_argument("--retours", type=float, default=0.05)
    a.add_argument("--droit", type=float, default=DROIT, help="droit de douane TARIC, ex. 0.12 textile, 0.085 couteau, 0.04 bijou")
    a.add_argument("--envoi", type=float, default=ENVOI, help="Colissimo : 5.79 (250 g), 7.99 (500 g), 10.09 (1 kg), 11.79 (2 kg) en 2027")
    x = a.parse_args()
    d = devis(x.objets_usd * v("usd_eur"), x.port_lot_usd * v("usd_eur"), x.packs, x.prix, x.retours, droit=x.droit, envoi=x.envoi)
    e = lambda n: f"{n:.2f} €".replace(".", ",")
    print(f"Rendu client : {e(d['rendu'])} par pack (x{d['multiple']:.1f})\nÀ payer pour le lot de {x.packs}, taxes comprises : {e(d['lot_a_payer'])}")
    print("\n".join(f"Reste après {p} € de pub : {e(d['reste_avant_pub'] - p)}" for p in (0, 15, 25)))
    print("PRIX OK, sous la limite" if d["rendu"] <= x.limite else f"TROP CHER : limite {e(x.limite)}", "(vérifier aussi les tests nickel, plomb et cadmium)")
