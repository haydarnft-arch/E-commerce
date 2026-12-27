#!/usr/bin/env python3
"""Compare des produits avec les suggestions de Google France (ce que Google complète quand on tape).
  python3 systeme/suggestions.py mesurer "gourde" "arbre à chat"     (ou --fichier liste.txt, --csv sortie.csv)
  python3 systeme/suggestions.py approfondir "arbre à chat"          (toutes les suites de a à z : mots-clés pour la fiche et la pub)
Ce que ça mesure :
  lettres  = nombre de lettres à taper avant que Google propose le produit. Moins il en faut, plus il est demandé.
  achat    = suggestions qui montrent une envie d'acheter (prix, pas cher, avis, magasin...).
Ce que ça ne mesure PAS : le nombre de recherches par mois (outil de mots clés de Google Ads, à lire par l'utilisateur).
Limite : un début de mot rare avantage un produit. On compare des ordres de grandeur, pas des places exactes.
Politesse : une demande toutes les 1,2 s, réponses gardées en mémoire, arrêt net si Google refuse (jamais de contournement)."""
import argparse, csv, json, pathlib, re, subprocess, sys, time, unicodedata, urllib.parse
MEMOIRE = pathlib.Path(__file__).parent / ".suggestions.json"
ACHAT = ("prix", "pas cher", "avis", "acheter", "achat", "promo", "solde", "comparatif", "meilleur", "test", "livraison", "occasion",
         "amazon", "action", "ikea", "leroy merlin", "decathlon", "leclerc", "lidl", "carrefour", "gifi", "castorama", "temu", "shein",
         "fnac", "darty", "boulanger", "auchan", "maxi zoo", "norauto", "conforama", "la redoute", "cdiscount", "magasin", "boutique", "marque")
PETITS = {"de", "du", "des", "a", "la", "le", "en", "pour", "d", "l", "et"}

class Refus(RuntimeError):
    """Google refuse : on s'arrête."""

def norme(t):
    t = unicodedata.normalize("NFD", t.lower()); t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9 ]+", " ", t).strip()

def mots(t):
    return [m.rstrip("sx") if len(m) > 3 else m for m in norme(t).split() if m not in PETITS]

def contient(suggestion, produit):
    """Vrai si la suggestion parle du produit : elle commence par les mêmes mots, sans compter pluriels et petits mots."""
    s, p = mots(suggestion), mots(produit)
    return bool(p) and s[:len(p)] == p

def intention(suggestions):
    return sum(any(re.search(rf"\b{re.escape(a)}", norme(s)) for a in ACHAT) for s in suggestions)

class Google:
    def __init__(self, pause=1.2):
        self.pause, self.demandes = pause, 0
        self.memoire = json.loads(MEMOIRE.read_text()) if MEMOIRE.exists() else {}
    def __call__(self, debut):
        cle = debut.lower()
        if cle not in self.memoire:
            url = "https://www.google.com/complete/search?" + urllib.parse.urlencode({"client": "chrome", "hl": "fr", "gl": "fr", "q": debut})
            time.sleep(self.pause); self.demandes += 1
            r = subprocess.run(["curl", "-s", "-m", "20", "-w", "\n%{http_code}", url], capture_output=True)
            corps, _, code = r.stdout.decode("utf-8", "replace").rpartition("\n")
            if code != "200" or not corps.startswith("["): raise Refus(f"Google répond {code or 'rien'} : arrêt")
            self.memoire[cle] = json.loads(corps)[1]
            MEMOIRE.write_text(json.dumps(self.memoire, ensure_ascii=False))
        return [s for s in self.memoire[cle] if not s.startswith("http")]

def mesurer(produit, demander):
    """Cherche le plus petit début (3 lettres ou plus) qui fait apparaître le produit."""
    n, rang = None, None
    for i in range(3, len(produit) + 1):
        if produit[i - 1] == " ": continue
        s = demander(produit[:i]); r = next((k for k, x in enumerate(s, 1) if contient(x, produit)), None)
        if r: n, rang = i, r; break
    tout = [x for x in demander(produit) if contient(x, produit)]
    plus = [x for x in demander(produit + " ") if contient(x, produit)]
    uniques = list(dict.fromkeys(tout + plus))
    return {"produit": produit, "lettres": n, "longueur": len(produit), "part_tapee": round(n / len(produit), 2) if n else None,
            "rang": rang, "suggestions": len(uniques), "achat": intention(uniques), "exemples": " ; ".join(uniques[:12])}

def approfondir(produit, demander):
    tout = {}
    for c in [""] + list("abcdefghijklmnopqrstuvwxyz"):
        for s in demander(f"{produit} {c}".rstrip() if not c else f"{produit} {c}"):
            if contient(s, produit): tout.setdefault(s, None)
    return list(tout)

if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("action", choices=("mesurer", "approfondir")); a.add_argument("produits", nargs="*")
    a.add_argument("--fichier"); a.add_argument("--csv")
    x = a.parse_args(); g = Google()
    produits = x.produits + ([l.strip() for l in open(x.fichier) if l.strip() and l[0] != "#"] if x.fichier else [])
    if not produits: a.error("donner au moins un produit")
    lignes = []
    try:
        for p in produits:
            if x.action == "approfondir":
                r = approfondir(p, g); print(f"{p} : {len(r)} recherches différentes, {intention(r)} avec envie d'achat"); print("  " + "\n  ".join(r)); continue
            m = mesurer(p, g); lignes.append(m)
            print(f"{p} | lettres {m['lettres']}/{m['longueur']} | rang {m['rang']} | suggestions {m['suggestions']} | achat {m['achat']}", flush=True)
    except Refus as e: print(e, file=sys.stderr)
    if x.csv and lignes:
        with open(x.csv, "w", newline="") as f: w = csv.DictWriter(f, lignes[0]); w.writeheader(); w.writerows(lignes)
