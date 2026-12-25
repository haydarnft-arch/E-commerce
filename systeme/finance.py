#!/usr/bin/env python3
"""Calcul complet d'une vente. Exemple :
python3 systeme/finance.py --prix 119.99 --achat 42.60 --transport 20 --mode taxes_comprises
Modes : chine_tva_vente (TVA import sur le prix de vente, cas prudent), chine_tva_achat (sur achat + transport),
        taxes_comprises (le fournisseur paie TVA et douane, à prouver par écrit), entrepot_ue (achat HT + 20 % de TVA perdue)."""
import argparse, json, pathlib
P = json.loads((pathlib.Path(__file__).parent / "parametres.json").read_text())
v = lambda k: P[k]["valeur"]
MODES = ("chine_tva_vente", "chine_tva_achat", "taxes_comprises", "entrepot_ue")

def calcul(prix, achat, transport=None, mode="chine_tva_vente", port_client=0.0, retours=0.0, emballage=0.0, categories=1):
    """Montants en euros. retours = part des commandes remboursées dont le produit est perdu (0 à 1)."""
    if mode not in MODES: raise ValueError(f"mode inconnu : {mode}")
    if prix <= 0 or achat < 0 or not 0 <= retours < 1: raise ValueError("prix > 0, achat >= 0, 0 <= retours < 1")
    suppose = transport is None
    transport = v("transport_chine_defaut") if suppose else transport
    encaisse = prix + port_client
    t = v("tva_import")
    tva = {"chine_tva_vente": encaisse * t / (1 + t), "chine_tva_achat": (achat + transport + v("douane_par_article") * categories) * t,  # 3 € + 2 € dans la base sans IOSS (BOD 7712, d8-couts-reels.md)
           "taxes_comprises": 0.0, "entrepot_ue": achat * t}[mode]
    douane = v("douane_par_article") * categories if mode.startswith("chine") else 0.0
    couts = {"achat": achat, "transport": transport, "tva": tva, "douane": douane, "emballage": emballage,
             "cotisations": encaisse * v("cotisations"), "paiement": encaisse * v("paiement"),
             "reserve_casse": v("reserve_casse"),
             # une commande remboursée : l'argent encaissé repart, les cotisations aussi ; le reste est perdu
             "retours": retours * encaisse * (1 - v("cotisations"))}
    reste = encaisse - sum(couts.values())
    return {"encaisse": encaisse, "couts": couts, "cout_de_revient": sum(couts.values()), "reste_avant_pub": reste,
            "cac_max_sans_perte": max(reste, 0), "cac_max_objectif": max(reste - v("benefice_net_vise"), 0),
            "roas_rentabilite": encaisse / reste if reste > 0 else None,
            "benefice_par_cac": {c: reste - c for c in P["cac_testes"]}, "transport_suppose": suppose, "mode": mode}

def texte(r):
    e = lambda x: f"{x:.2f} €".replace(".", ",")
    L = [f"Encaissé : {e(r['encaisse'])}  (mode : {r['mode']})"]
    L += [f"  - {k} : {e(x)}" for k, x in r["couts"].items() if x]
    L += [f"Reste avant pub : {e(r['reste_avant_pub'])}", f"Pub max par vente sans perdre : {e(r['cac_max_sans_perte'])}",
          f"Pub max pour garder {e(v('benefice_net_vise'))} : {e(r['cac_max_objectif'])}",
          "Ventes ÷ pub à dépasser : " + (f"{r['roas_rentabilite']:.2f}" if r["roas_rentabilite"] else "impossible, chaque vente perd")]
    L += [f"  pub à {c} € par vente → {e(b)}" for c, b in r["benefice_par_cac"].items()]
    if r["transport_suppose"]: L.append("ATTENTION : transport supposé, pas de devis.")
    return "\n".join(L)

if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--prix", type=float, required=True); a.add_argument("--transport", type=float)
    g = a.add_mutually_exclusive_group(required=True)
    g.add_argument("--achat", type=float, help="en euros"); g.add_argument("--achat-usd", type=float)
    a.add_argument("--mode", choices=MODES, default=MODES[0]); a.add_argument("--port-client", type=float, default=0)
    a.add_argument("--retours", type=float, default=0); a.add_argument("--emballage", type=float, default=0)
    a.add_argument("--categories", type=int, default=1, help="nombre de catégories douanières dans le colis")
    x = a.parse_args()
    print(texte(calcul(x.prix, x.achat if x.achat is not None else x.achat_usd * v("usd_eur"), x.transport, x.mode, x.port_client, x.retours, x.emballage, x.categories)))
