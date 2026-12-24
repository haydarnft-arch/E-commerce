#!/usr/bin/env python3
"""Trésorerie sur 60 jours avec 600 €. Les ventes sont des HYPOTHÈSES, pas des prévisions.
python3 systeme/simulation.py                    tous les cas (résumé)
python3 systeme/simulation.py --json             tous les cas, en détail
python3 systeme/simulation.py --graine 7 --essais 100

Jour 0 = ouverture de la boutique, frais et premier achat déjà payés. « Disponible » = banque moins les cotisations
mises de côté. Les coûts par vente viennent de finance.calcul ; seules leurs dates sont ajoutées ici."""
import argparse, itertools, json, math, random, statistics
from collections import Counter
from finance import P, calcul

HYP = {  # sources et étiquettes : docs/recherches/simulation-600.md
    "budget": P["budget_total"], "jours": 60,
    "frais_obligatoires": 270.0,   # médiateur, Refashion, emballages
    "ouverture": 25.0,             # premier mois Shopify + domaine
    "shopify_mois": 1.0,           # payé au jour 30 ; 36 € sans la promotion
    "versement": 5,                # jours entre la vente et l'argent en banque
    "livraison_chine": (14, 21), "livraison_ue": (2, 5),
    "reassort": 7,                 # jours entre la commande au grossiste et le stock chez nous
    "dernier_reassort": 45,        # après ce jour, on ne rachète plus de lot
    "retour": (7, 28),             # jours entre la livraison et le remboursement
    "pub_debut": 14, "pub_jour": 15.0,
    "revente_retours": 0.0,        # part des retours remise en stock (voie B) ; 0 = tout est perdu, comme finance.py
    "tailles": False,              # True : chaque client veut une taille précise (voie B)
}
CHINE_ACHAT, CHINE_PORT = 42.60, 20.0      # tes notes
PORT_GROSSISTE, PORT_CLIENT = 5.0, 5.0     # hypothèses, par ensemble
MINIMUM_HT = 100.0                         # minimum de commande lu en extrait, Pas vérifié
LOTS = {4: ["S", "M", "L", "XL"], 5: ["S", "M", "L", "L", "XL"], 6: ["S", "M", "M", "L", "L", "XL"]}
DEMANDE = (("S", "M", "L", "XL"), (15, 35, 35, 15))

def voie_chine(prix, mode="taxes_comprises"):
    return {"voie": "A", "prix": prix, "achat": CHINE_ACHAT, "transport": CHINE_PORT, "mode": mode, "lot": None}

def voie_ue(achat, prix, lot):
    return {"voie": "B", "prix": prix, "achat": achat, "transport": PORT_GROSSISTE + PORT_CLIENT, "mode": "entrepot_ue", "lot": lot}

def couts(sc, retours=0.0):
    return calcul(sc["prix"], sc["achat"], sc["transport"], sc["mode"], retours=retours)

def cout_piece(sc):
    """Une pièce rendue chez nous : échantillon chinois, ou pièce d'un lot avec TVA et port du grossiste."""
    c = couts(sc)["couts"]
    return c["achat"] + c["transport"] if sc["lot"] is None else c["achat"] + c["tva"] + PORT_GROSSISTE

def depart(sc, h=HYP):
    """Payé avant la première vente. Une pièce sert aux vidéos et au contrôle ; elle n'est pas vendue."""
    return h["frais_obligatoires"] + h["ouverture"] + cout_piece(sc) * (sc["lot"] or 1)

def essai(sc, ventes, retours, pub, graine, h=HYP):
    r = random.Random(f"{graine}/{ventes}")   # mêmes clients pour toutes les voies : comparaison juste
    clients = sorted((r.randint(1, h["jours"]), r.random(), r.random(), r.random(), r.random(),
                      r.choices(*DEMANDE)[0]) for _ in range(ventes))
    c, chine = couts(sc)["couts"], sc["lot"] is None
    prix, piece = sc["prix"], cout_piece(sc)
    depense = c["reserve_casse"] + (c["achat"] + c["transport"] + c["tva"] + c["douane"] if chine else PORT_CLIENT)
    liv = h["livraison_chine"] if chine else h["livraison_ue"]
    tirage = lambda u, bornes: bornes[0] + int(u * (bornes[1] - bornes[0] + 1))
    dispo, manque = h["budget"] - depart(sc, h), None
    net = prix - c["paiement"] - c["cotisations"]
    versements, rembourse, arrivages = Counter(), Counter(), {}
    contenu = (LOTS[sc["lot"]] if h["tailles"] else ["U"] * sc["lot"]) if not chine else []
    stock = Counter(contenu)
    if not chine: stock["M" if h["tailles"] else "U"] -= 1
    file, attente_max, livrees, perdues, retournees, lots, pub_payee, prochain = [], 0, 0, 0, 0, 0 if chine else 1, 0.0, 0
    seuil_manque = lambda j: j if manque is None else manque
    if dispo < 0: manque = 0
    mini = dispo
    for j in range(1, h["jours"] + 150):
        dispo += versements.pop(j, 0)
        for t in arrivages.pop(j, []): stock[t] += 1
        n = rembourse.pop(j, 0)
        if n:
            dispo -= n * prix * (1 - P["cotisations"]["valeur"])
            if dispo < 0: manque = seuil_manque(j)
        actif = j <= h["jours"]
        if actif and j % 30 == 0 and j < h["jours"]: dispo -= h["shopify_mois"]
        while prochain < len(clients) and clients[prochain][0] == j:
            x = clients[prochain]; prochain += 1
            if chine: file.append(x)
            else:
                t = x[5] if h["tailles"] else "U"
                if stock[t] <= 0: perdues += 1; continue
                stock[t] -= 1; file.append(x)
            versements[j + h["versement"]] += net
        while file:   # le fournisseur ou le transporteur veut l'argent avant d'expédier
            if dispo < depense - 1e-9: manque = seuil_manque(j); break
            x = file.pop(0); dispo -= depense; livrees += 1
            attente_max = max(attente_max, j - x[0])
            if x[1] < retours:
                retournees += 1
                fin = j + tirage(x[2], liv) + tirage(x[3], h["retour"])
                rembourse[fin] += 1
                if not chine and x[4] < h["revente_retours"]:
                    arrivages.setdefault(fin + 1, []).append(x[5] if h["tailles"] else "U")
        if not chine and j <= h["dernier_reassort"] and not any(k - j <= h["reassort"] for k in arrivages):
            besoin = math.floor(prochain / max(j, 14) * h["reassort"])   # ventes attendues pendant le réassort
            if sum(stock.values()) <= besoin:
                if dispo >= piece * sc["lot"]:
                    dispo -= piece * sc["lot"]; lots += 1
                    arrivages.setdefault(j + h["reassort"], []).extend(contenu)
                else: manque = seuil_manque(j)
        if actif and j >= h["pub_debut"] and pub_payee < pub:
            d = min(h["pub_jour"], pub - pub_payee)
            if dispo >= d: dispo -= d; pub_payee += d
            else: manque = seuil_manque(j)
        mini = min(mini, dispo)
        if j == h["jours"]: j60 = dispo
        if j > h["jours"] and not (versements or rembourse or arrivages): break
    dispo -= len(file) * prix * (1 - P["cotisations"]["valeur"])   # jamais expédiées : clients remboursés
    return {"j60": j60, "resultat": dispo - h["budget"], "mini": mini, "manque": manque, "attente": attente_max,
            "livrees": livrees, "perdues": perdues, "retournees": retournees, "annulees": len(file), "lots": lots,
            "invendus": sum(stock.values()), "pub_payee": pub_payee}

def resume(sc, ventes, retours, pub, essais=200, graine=600, h=HYP):
    e = [essai(sc, ventes, retours, pub, f"{graine}-{i}", h) for i in range(essais)]
    med = lambda k: statistics.median(x[k] for x in e)
    m = [x["manque"] for x in e if x["manque"] is not None]
    res = sorted(x["resultat"] for x in e)
    return {**sc, "ventes": ventes, "retours": retours, "pub": pub, "depart": depart(sc, h), "j60": statistics.mean(x["j60"] for x in e),
            "resultat": statistics.mean(res), "resultat_mauvais_cas": res[int(0.1 * len(res))], "mini": med("mini"),
            "part_manque": len(m) / essais, "jour_manque": statistics.median(m) if m else None, "attente": med("attente"),
            **{k: statistics.mean(x[k] for x in e) for k in ("livrees", "perdues", "invendus", "lots", "annulees", "pub_payee")},
            "sous_minimum": bool(sc["lot"]) and sc["achat"] * sc["lot"] < MINIMUM_HT}

def seuil(sc, retours, pub=0.0, h=HYP):
    """Ventes nécessaires pour revenir à 600 €, stock entièrement vendu. None = chaque vente perd de l'argent."""
    reste = couts(sc, retours)["reste_avant_pub"]
    mise = h["frais_obligatoires"] + h["ouverture"] + h["shopify_mois"] + cout_piece(sc) + pub
    return math.ceil(mise / reste - 1e-9) if reste > 0 else None

def scenarios():
    A = [voie_chine(p, m) for p in (99.99, 119.99) for m in ("taxes_comprises", "chine_tva_vente")]
    return A + [voie_ue(a, p, l) for a in (20, 26, 35) for p in (79.99, 89.99) for l in (4, 5, 6)]

def tout(essais=200, graine=600, h=HYP):
    return [resume(s, v, r, p, essais, graine, h) for s, p, v, r in
            itertools.product(scenarios(), (0.0, 90.0), (3, 10, 25), (0.05, 0.15, 0.25))]

def nom(s):
    return f"A {s['prix']:.2f} {s['mode']}" if s["voie"] == "A" else f"B {s['achat']} HT {s['prix']:.2f} lot {s['lot']}"

if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--essais", type=int, default=200); a.add_argument("--graine", type=int, default=600)
    a.add_argument("--json", action="store_true"); a.add_argument("--shopify-mois", type=float, default=HYP["shopify_mois"])
    a.add_argument("--versement", type=int, default=HYP["versement"]); a.add_argument("--tailles", action="store_true")
    a.add_argument("--revente-retours", type=float, default=0.0)
    x = a.parse_args()
    h = {**HYP, "shopify_mois": x.shopify_mois, "versement": x.versement, "tailles": x.tailles, "revente_retours": x.revente_retours}
    T = tout(x.essais, x.graine, h)
    if x.json: print(json.dumps(T, ensure_ascii=False, indent=1)); raise SystemExit
    print("Seuil de ventes pour revenir à 600 € (retours 0 / 5 / 15 / 20 / 25 %), sans pub | avec 90 €")
    for s in scenarios():
        if s["lot"] in (None, 4):
            f = lambda p: " / ".join(str(seuil(s, r, p, h) or "jamais") for r in (0, .05, .15, .20, .25))
            print(f"  {nom(s).replace(' lot 4', ''):32} {f(0):>30} | {f(90)}")
    print(f"\n{'cas':32}{'pub':>4}{'vent':>5}{'ret':>5}{'départ':>8}{'dispoJ60':>9}{'final':>7}{'mauvais':>8}{'mini':>6}{'manque':>7}{'jour':>5}{'livr':>6}{'perd':>5}{'inv':>5}")
    for t in T:
        print(f"{nom(t):32}{t['pub']:4.0f}{t['ventes']:5}{t['retours']:5.0%}{t['depart']:8.0f}{t['j60']:9.0f}{t['resultat']:7.0f}{t['resultat_mauvais_cas']:8.0f}"
              f"{t['mini']:6.0f}{t['part_manque']:7.0%}{t['jour_manque'] if t['jour_manque'] is not None else '-':>5}{t['livrees']:6.1f}{t['perdues']:5.1f}{t['invendus']:5.1f}{' *' if t['sous_minimum'] else ''}")
    print("final = résultat une fois tout réglé, invendus comptés à 0. * = sous le minimum de 100 € HT (Pas vérifié).")
