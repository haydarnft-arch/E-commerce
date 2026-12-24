#!/usr/bin/env python3
"""Mémoire des produits. Fichiers : donnees/produits.json et donnees/observations.csv (on ajoute, on n'efface jamais).
  base.py ajouter ID "Nom" --categorie X --statut A_SURVEILLER --raison "..."
  base.py observer ID SIGNAL VALEUR --url URL --etiquette "Lu sur la page" [--date AAAA-MM-JJ]
  base.py noter ID fichier.json      (note sur 100, une preuve par critère)
  base.py statut ID GO|A_SURVEILLER|REJET --raison "..."
  base.py evolution [ID]             (compare les relevés dans le temps)
  base.py chercher MOT | liste
SIGNAL : un nom stable, avec le concurrent si besoin. Ex. avis_12mois:sac-cabine.com, prix:celims.com, trends_fr:gilet reversible"""
import argparse, csv, datetime as dt, json, pathlib, unicodedata
D = pathlib.Path(__file__).resolve().parent.parent / "donnees"
CH = ["date", "produit", "signal", "valeur", "url", "etiquette", "note"]
STATUTS = ("GO", "A_SURVEILLER", "REJET")
ETIQ = ("Officiel", "Lu sur la page", "Extrait de recherche", "Ton fournisseur / tes notes", "Pas vérifié")
BAREME = {"demande_acceleration": 20, "signaux_publicitaires": 15, "opportunite_concurrentielle": 15, "rentabilite": 20,
          "potentiel_creatif": 10, "sourcing_logistique": 10, "differenciation_marque": 10}
SEUIL = 75

def lire(): f = D / "produits.json"; return json.loads(f.read_text()) if f.exists() else {}
def ecrire(b): D.mkdir(exist_ok=True); (D / "produits.json").write_text(json.dumps(b, ensure_ascii=False, indent=1, sort_keys=True) + "\n")
def observations():
    f = D / "observations.csv"
    return list(csv.DictReader(f.open(newline=""))) if f.exists() else []

def noter(points):
    """points = {critere: {"points": n, "preuve": url, "date": AAAA-MM-JJ, "etiquette": ...}}. Sans preuve datée, 0 point."""
    inconnus = set(points) - set(BAREME)
    if inconnus: raise ValueError(f"critères inconnus : {inconnus}")
    total, solides, detail = 0, 0, {}
    for c, m in BAREME.items():
        p = points.get(c, {}); n = p.get("points", 0)
        if not 0 <= n <= m: raise ValueError(f"{c} : {n} hors de 0 à {m}")
        if p.get("etiquette") and p["etiquette"] not in ETIQ: raise ValueError(f"étiquette inconnue : {p['etiquette']}")
        ok = bool(p.get("preuve") and p.get("date"))
        total += n if ok else 0
        if ok and p.get("etiquette") in ETIQ[:2] + ETIQ[3:4]: solides += m
        detail[c] = {**p, "points": n if ok else 0, "retenu": ok}
    confiance = "forte" if solides >= 75 else "moyenne" if solides >= 45 else "faible"
    return {"total": total, "confiance": confiance, "prioritaire": total >= SEUIL and confiance != "faible", "detail": detail}

def evolution(obs):
    """Une accélération demande au moins 3 relevés sur 14 jours, et un rythme récent plus fort que l'ancien."""
    groupes = {}
    for o in obs:
        try: val = float(str(o["valeur"]).replace(",", "."))
        except ValueError: continue
        groupes.setdefault((o["produit"], o["signal"]), {})[o["date"]] = val
    R = []
    for (p, s), j in sorted(groupes.items()):
        s_ = sorted((dt.date.fromisoformat(d), x) for d, x in j.items())
        (d0, a), (d1, b) = s_[0], s_[-1]; jours = (d1 - d0).days
        if len(s_) < 3 or jours < 14: verdict = "trop tôt pour conclure"
        else:
            m = min(s_[1:-1], key=lambda x: abs((x[0] - d0).days - jours / 2))
            r1, r2 = (m[1] - a) / (m[0] - d0).days, (b - m[1]) / (d1 - m[0]).days
            verdict = "accélère" if r2 > 0 and r2 > r1 * 1.2 else "monte" if b > a else "baisse" if b < a else "stable"
        R.append({"produit": p, "signal": s, "releves": len(s_), "jours": jours, "debut": a, "fin": b, "verdict": verdict})
    return R

def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    S = a.add_subparsers(dest="c", required=True)
    q = S.add_parser("ajouter"); q.add_argument("id"); q.add_argument("nom"); q.add_argument("--categorie", required=True)
    q.add_argument("--statut", choices=STATUTS, default="A_SURVEILLER"); q.add_argument("--raison", required=True); q.add_argument("--date")
    q = S.add_parser("observer"); q.add_argument("id"); q.add_argument("signal"); q.add_argument("valeur")
    q.add_argument("--url", required=True); q.add_argument("--etiquette", choices=ETIQ, required=True); q.add_argument("--note", default=""); q.add_argument("--date")
    q = S.add_parser("noter"); q.add_argument("id"); q.add_argument("fichier")
    q = S.add_parser("statut"); q.add_argument("id"); q.add_argument("statut", choices=STATUTS); q.add_argument("--raison", required=True)
    q = S.add_parser("evolution"); q.add_argument("id", nargs="?")
    q = S.add_parser("chercher"); q.add_argument("mot"); S.add_parser("liste")
    x = a.parse_args(); b = lire(); jour = dt.date.today().isoformat()
    date = getattr(x, "date", None) or jour; dt.date.fromisoformat(date)
    if x.c in ("observer", "noter", "statut") and x.id not in b: a.error(f"produit inconnu : {x.id} (utiliser « ajouter »)")
    if x.c == "ajouter":
        if x.id in b: a.error(f"{x.id} existe déjà : utiliser « observer » ou « statut »")
        b[x.id] = {"nom": x.nom, "categorie": x.categorie, "premiere_detection": date, "derniere_observation": date, "statut": x.statut,
                   "historique": [{"date": date, "statut": x.statut, "raison": x.raison}], "concurrents": [], "fournisseurs": [], "note": None}
        ecrire(b)
    elif x.c == "observer":
        f = D / "observations.csv"; neuf = not f.exists()
        with f.open("a", newline="") as h:
            w = csv.writer(h, lineterminator="\n")
            if neuf: w.writerow(CH)
            w.writerow([date, x.id, x.signal, x.valeur, x.url, x.etiquette, x.note])
        b[x.id]["derniere_observation"] = max(date, b[x.id]["derniere_observation"]); ecrire(b)
    elif x.c == "noter":
        n = noter(json.loads(pathlib.Path(x.fichier).read_text())); b[x.id]["note"] = {"date": jour, **n}; ecrire(b)
        print(f"{b[x.id]['nom']} : {n['total']}/100, confiance {n['confiance']}, prioritaire : {'oui' if n['prioritaire'] else 'non'}")
    elif x.c == "statut":
        b[x.id]["statut"] = x.statut; b[x.id]["historique"].append({"date": jour, "statut": x.statut, "raison": x.raison}); ecrire(b)
    elif x.c == "evolution":
        for r in evolution([o for o in observations() if not x.id or o["produit"] == x.id]):
            print(f"{r['produit']} | {r['signal']} | {r['debut']:g} → {r['fin']:g} | {r['releves']} relevés, {r['jours']} j | {r['verdict']}")
    else:
        plat = lambda t: unicodedata.normalize("NFD", t.lower()).encode("ascii", "ignore").decode()
        for i, p in sorted(b.items()):
            if x.c == "liste" or plat(x.mot) in plat(i + " " + p["nom"] + " " + p["categorie"]):
                print(f"{i} | {p['nom']} | {p['statut']} | {p['derniere_observation']} | {p['historique'][-1]['raison']}")
if __name__ == "__main__": main()
