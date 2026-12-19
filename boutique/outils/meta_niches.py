#!/usr/bin/env python3
"""Cherche les produits qui marchent en pub Meta en France, avec l'API officielle de la bibliothèque publicitaire.

    python3 boutique/outils/meta_niches.py test        # 1 requête pour vérifier l'accès
    python3 boutique/outils/meta_niches.py             # scan complet -> boutique/recherche-produit/rapport.md

La clé d'accès Meta n'est jamais dans le code : le proxy de l'environnement l'ajoute aux requêtes vers
graph.facebook.com (secret réseau). Doc : https://developers.facebook.com/docs/graph-api/reference/ads_archive/

Ce qu'on mesure pour chaque recherche (pubs actives, ayant touché la France) :
- nombre de pubs et d'annonceurs ;
- pubs qui tournent depuis 30 jours ou plus : l'annonceur continue de payer, c'est le signal le plus fort ;
- portée totale en Europe (eu_total_reach, donnée officielle Meta pour les pubs diffusées dans l'UE).
"""
import datetime as dt
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import defaultdict
from pathlib import Path

API = "https://graph.facebook.com/v27.0/ads_archive"
SORTIE = Path(__file__).resolve().parents[1] / "recherche-produit"
CHAMPS = ",".join([
    "id", "page_id", "page_name", "ad_delivery_start_time", "eu_total_reach", "ad_creative_link_titles",
    "ad_creative_link_captions", "ad_creative_bodies", "ad_snapshot_url", "publisher_platforms",
])

# 1) Phrases typiques des boutiques en ligne qui vendent un produit en pub : servent à découvrir les produits.
# 2) Familles de produits qui passent le filtre 1 (pas de cosmétique, pas de santé, pas de minceur, pas de jouet).
RECHERCHES = {
    "découverte": ["livraison offerte", "livraison gratuite", "stock limité", "paiement en 3 fois", "-50%",
                   "satisfait ou remboursé", "offre spéciale", "idée cadeau"],
    "maison": ["rangement", "organisateur", "veilleuse", "plaid", "coussin", "tapis", "rideau occultant",
               "étagère"],
    "animaux": ["chien", "chat", "harnais", "griffoir", "panier chien", "gamelle"],
    "voiture": ["accessoire voiture", "organisateur voiture", "support téléphone voiture", "housse siège"],
    "loisirs": ["sac à dos", "tapis de yoga", "pêche", "camping", "randonnée", "vélo"],
    "cadeau": ["cadeau homme", "cadeau femme", "cadeau papa", "cadeau maman", "cadeau personnalisé"],
    "maison+": ["jardin", "outil", "bureau", "voyage", "valise", "portefeuille"],
}


def appel(url, params=None, essais=4):
    if params:
        url = url + "?" + urllib.parse.urlencode(params)
    for i in range(essais):
        try:
            with urllib.request.urlopen(urllib.request.Request(url), timeout=60) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            corps = e.read().decode("utf-8", "replace")
            if '"code":613' in corps.replace(" ", "") and i < essais - 1:  # trop de requêtes : on attend
                time.sleep(60 * (i + 1))
                continue
            raise SystemExit(f"Erreur Meta {e.code} : {corps[:400]}")
    raise SystemExit("Erreur Meta : trop de refus d'affilée")


def annonces(terme, pages=4):
    params = {"search_terms": terme, "ad_reached_countries": '["FR"]', "ad_type": "ALL",
              "ad_active_status": "ACTIVE", "fields": CHAMPS, "limit": 100}
    out, r = [], appel(API, params)
    for _ in range(pages):
        out += r.get("data", [])
        suivant = r.get("paging", {}).get("next")
        if not suivant or not r.get("data"):
            break
        time.sleep(1)
        r = appel(suivant)
    return out


def mesure(terme, pubs, aujourdhui):
    limite = aujourdhui - dt.timedelta(days=30)
    par_page = defaultdict(lambda: {"nom": "", "pubs": 0, "anciennes": 0, "portee": 0, "debut": None,
                                    "titres": set(), "domaines": set(), "exemple": ""})
    for a in pubs:
        p = par_page[a.get("page_id")]
        p["nom"] = a.get("page_name", "")
        p["pubs"] += 1
        p["portee"] += int(a.get("eu_total_reach") or 0)
        debut = dt.date.fromisoformat((a.get("ad_delivery_start_time") or "")[:10] or aujourdhui.isoformat())
        if debut <= limite:
            p["anciennes"] += 1
        p["debut"] = min(p["debut"] or debut, debut)
        p["titres"].update(t for t in (a.get("ad_creative_link_titles") or [])[:2] if t)
        p["domaines"].update(c.lower() for c in (a.get("ad_creative_link_captions") or [])[:2] if c)
        p["exemple"] = p["exemple"] or a.get("ad_snapshot_url", "")
    pages = sorted(par_page.values(), key=lambda p: (p["anciennes"], p["portee"]), reverse=True)
    return {
        "terme": terme, "pubs": len(pubs), "annonceurs": len(pages),
        "pubs_30j": sum(p["anciennes"] for p in pages),
        "annonceurs_30j": sum(1 for p in pages if p["anciennes"]),
        "portee": sum(p["portee"] for p in pages),
        "top": [{**p, "debut": p["debut"].isoformat(), "titres": sorted(p["titres"])[:4],
                 "domaines": sorted(p["domaines"])[:2]} for p in pages[:8]],
    }


def rapport(resultats, aujourdhui):
    l = [f"# Recherche produit : bibliothèque publicitaire Meta (France), {aujourdhui.isoformat()}", "",
         "Source : API officielle de la bibliothèque publicitaire Meta (pubs actives ayant touché la France).",
         "« 30 j+ » = pubs lancées il y a 30 jours ou plus et toujours actives. « Portée » = personnes touchées "
         "en Europe selon Meta.", "",
         "| Recherche | Pubs | Annonceurs | Pubs 30 j+ | Annonceurs 30 j+ | Portée Europe |",
         "|---|---|---|---|---|---|"]
    for r in sorted(resultats, key=lambda r: (r["annonceurs_30j"], r["portee"]), reverse=True):
        l.append(f"| {r['terme']} | {r['pubs']} | {r['annonceurs']} | {r['pubs_30j']} | {r['annonceurs_30j']} "
                 f"| {r['portee']:,} |".replace(",", " "))
    for r in resultats:
        l += ["", f"## {r['terme']}", ""]
        for p in r["top"]:
            l.append(f"- **{p['nom']}** : {p['pubs']} pubs, {p['anciennes']} à 30 j+, depuis le {p['debut']}, "
                     f"portée {p['portee']:,}".replace(",", " ")
                     + (f", site {', '.join(p['domaines'])}" if p["domaines"] else "")
                     + (f" — « {' / '.join(p['titres'])} »" if p["titres"] else "")
                     + (f" — [voir]({p['exemple']})" if p["exemple"] else ""))
    return "\n".join(l) + "\n"


def main():
    aujourdhui = dt.date.today()
    if sys.argv[1:] == ["test"]:
        r = appel(API, {"search_terms": "cadeau", "ad_reached_countries": '["FR"]', "ad_type": "ALL",
                        "ad_active_status": "ACTIVE", "fields": CHAMPS, "limit": 3})
        print(json.dumps(r, ensure_ascii=False, indent=1)[:1500])
        return
    (SORTIE / "brut").mkdir(parents=True, exist_ok=True)
    resultats = []
    for famille, termes in RECHERCHES.items():
        for terme in termes:
            pubs = annonces(terme)
            slug = re.sub(r"[^a-z0-9]+", "-", terme.lower()).strip("-") or "x"
            (SORTIE / "brut" / f"{slug}.json").write_text(json.dumps(pubs, ensure_ascii=False))
            m = mesure(terme, pubs, aujourdhui)
            resultats.append(m)
            print(f"{famille:10} {terme:28} pubs {m['pubs']:4}  annonceurs {m['annonceurs']:4}  "
                  f"30j+ {m['annonceurs_30j']:4}  portée {m['portee']:>12,}")
            time.sleep(1)
    (SORTIE / "rapport.md").write_text(rapport(resultats, aujourdhui))
    (SORTIE / "resultats.json").write_text(json.dumps(resultats, ensure_ascii=False, indent=1))
    print("rapport :", SORTIE / "rapport.md")


if __name__ == "__main__":
    main()
