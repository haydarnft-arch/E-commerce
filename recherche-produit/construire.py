#!/usr/bin/env python3
"""Fabrique tableau-recherche-produit.xlsx. ATTENTION : relancer ce script écrase les saisies faites dans le fichier."""
from urllib.parse import quote, quote_plus
from datetime import date
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule
N, M = 60, 800          # lignes prévues : produits, pubs
W = Workbook(); P = W.active; P.title = "Products"
U, F, R, Z, G = (W.create_sheet(x) for x in ("Pubs", "Fournisseurs", "Réglages", "Modèle Zecom", "Mode d'emploi"))
fill = lambda c: PatternFill("solid", fgColor=c)
def put(ws, ref, v, bold=False, color="000000", bg=None, fmt=None, al=None, size=10):
    c = ws[ref]; c.value = v; c.font = Font(name="Arial", size=size, bold=bold, color=color)
    if bg: c.fill = fill(bg)
    if fmt: c.number_format = fmt
    c.alignment = Alignment(horizontal=al, vertical="center", wrap_text=(al == "wrap")) if al != "wrap" else Alignment(vertical="center", wrap_text=True)
    return c
BLEU, NOIR, VERT, GRIS, SAISIE = "1F4E9E", "222222", "38761D", "7F7F7F", "FFF9DB"
EUR = '#,##0.00 "€"'; LIEN = "1155CC"
RECU = "relevé le 01/01/2027"
ZC = "Produit de la capture Zecom. "
# nom, pays, niche, prix concurrent, source du prix, lien concurrent, notre prix, id AliExpress, $, vendus, note, port €, mot-clé Meta, concurrent, recherche Alibaba, bloquant, commentaire
D = [
("Blender portable","Pays-Bas","Cuisine",30,"Capture Zecom (CrushGo)",None,39.90,3256809687969440,7.15,"20K+",4.9,10,"blender portable","CrushGo","portable blender usb","Oui",ZC+"Zecom : 5 pubs, X 4,29. Batterie : CE et éco-organismes obligatoires, contraire à ta règle « pas d'électronique »."),
("Ceinture automatique homme","Italie","Homme",39.95,"Capture Zecom (Buckley)",None,39.95,3256806823079936,6.39,"6K+",4.7,7,"ceinture automatique homme","Buckley Belts","automatic ratchet belt men genuine leather","Non",ZC+"Zecom : 15 pubs, X 5,12, commentaire « sept+, oct++, nov+++ » : produit de fin d'année. Vérifier le vrai cuir et la taille."),
("Coussin à mémoire de forme","Allemagne","Santé",99.90,"Page Blackroll, lue le 01/01/2027","https://blackroll.com/eu/en/products/blackroll-recovery-pillow",69.90,3256806811356460,22.25,"40K+",4.9,10,"oreiller ergonomique","Blackroll","cervical memory foam pillow","Non",ZC+"Zecom : 15 pubs, 1re à 10 M+. Volumineux, port à confirmer. Aucune promesse santé (cervicales, douleur)."),
("Set de couteaux de cuisine","Allemagne","Cuisine",119.99,"Comparateur check24 (extrait de recherche)","https://preisvergleich.check24.de/ul/hersteller/kuechenkompane/",89.90,3256807353710391,16.42,"10K+",4.9,10,"set couteaux japonais","Küchenkompane","damascus kitchen knife set","Oui",ZC+"Zecom : 15 pubs, X 4,39. Motif damas gravé au laser, pas du vrai damas. Transport de lames souvent refusé ; le couteau damas est déjà écarté dans tes notes."),
("Selle de vélo confort","Allemagne","Sport",49.97,"Test eMTB-News (extrait de recherche)","https://www.emtb-news.de/news/alpensattel-3-0-sport-mtb-sattel-test/",49.95,3256807112811406,8.79,"10K+",4.8,10,"selle vélo confort","Alpensattel","comfortable bike saddle","Non",ZC+"Zecom : 14 pubs, X 3,12. Saison : lancement à préparer pour mars. Ne pas promettre « fini les douleurs »."),
("Cache-tétons silicone","US","Beauté/Mode",39.05,"Capture Zecom (Nipcomfort)",None,34.90,3256809252065415,3.33,"3K+",4.7,5,"cache tétons","Nipcomfort","silicone nipple covers","Non",ZC+"Zecom : 8 pubs, X 4,54. Lindex en vend à 7,99 €. Meta est strict sur la nudité. Contact peau : demander les tests."),
("Bracelet nylon compatible Garmin","France","Sport",58.99,"Tes notes : prix médian du catalogue Quickz-It, pas ce bracelet précis","https://fr.trustpilot.com/review/quickz-it.fr",49.90,3256808644359954,4.45,"4K+",4.9,5,"bracelet garmin","Quickz-It","garmin quickfit nylon watch strap","Non","N° 1 de ton dossier Google Ads du 27/12. Écrire « compatible avec ». Erreurs de modèle possibles."),
("Laisse chien mains libres","France","Animaux",30.59,"Zooplus, UAMLY (extrait de recherche)","https://www.zooplus.fr/shop/chiens/laisses_colliers_chien/laisse/9980051566",49.90,3256806825337907,5.69,"1K+",4.9,7,"laisse mains libres","Inooko","hands free dog leash waist bag","Non","N° 2 de ton dossier Google Ads. Vendue avec sacoche de taille. Mousqueton à tester : une rupture peut causer un accident."),
("Griffoir adhésif protège-canapé","France","Animaux",38.59,"Zooplus, ZooVenture 40 x 200 cm (extrait de recherche)","https://www.zooplus.fr/shop/chats/hamac_griffoir_chat/jouet_sisal_chat/9980058368",39.90,3256811467767289,4.39,"10K+",4.9,7,"griffoir canapé chat","Les Razpoukets","cat scratch sofa protector mat","Non","N° 3 de ton dossier Google Ads. Comparer à taille égale. Colle à tester sur échantillon."),
("Oreiller de voyage en U","France","Voyage",43.99,"Trtl Original en promo, autre forme (extrait de recherche)","https://eu.trtltravel.com/fr/products/pillow-original",49.90,3256809274177003,15.29,"3K+",4.9,9,"oreiller de voyage","Trtl","memory foam travel neck pillow","Non","Forme en U seulement : la forme escargot est un modèle déposé selon tes notes. Remplaçant mesuré le 25/12."),
("Lunettes de soleil polarisées","France","Mode",None,None,None,59.90,3256807313051575,4.45,"20K+",4.7,7,"lunettes polarisées","","polarized sunglasses uv400","Oui","Bloqué tant que le fournisseur n'a pas donné les papiers CE et un test UV. Saison : test en mars."),
("Cubes de compression valise","France","Voyage",44.95,"Thule Belgique, lot de 2 (extrait de recherche)","https://www.thule.com/fr-be/organizers/packing-cubes-and-folders/thule-compression-cube-set-_-3205112",39.90,3256809322521899,9.29,"4K+",4.9,7,"cubes de compression valise","CabinZero","compression packing cubes set","Non","Nouvelle piste. Léger, sans taille, sans électronique. Un lot générique se vend 37,78 € chez Fruugo."),
("Sac à dos chat extensible","France","Animaux",60.59,"Zooplus, ZooVenture (extrait de recherche)","https://www.zooplus.fr/shop/chats/accessoires_voyage_chat/9980058582",89.90,3256813741272695,33.79,"389",4.9,10,"sac à dos chat","","expandable cat backpack carrier","Non","Trop cher sur AliExpress : tes notes citent 8,88 à 9,95 $ chez un autre fournisseur, à redemander."),
("Canapé pour chat en peluche","France","Animaux",59.90,"Tes notes : Les Razpoukets, lu le 22/12","https://fr.trustpilot.com/review/lesrazpoukets.com",64.90,3256806808347616,23.99,"836",4.9,10,"canapé pour chat","Les Razpoukets","cat sofa bed plush","Non","Projet Ronronde. Même annonce que dans tes notes : 25,69 $ le 22/12, 23,99 $ aujourd'hui. Port vers la France non vérifié."),
("Poncho de pluie vélo","France","Sport",69,"Upway, People's Poncho 3.0 (extrait de recherche)","https://upway.fr/products/the-peoples-poncho-30-bleu-navy",59.90,3256809322537930,6.33,"1K+",4.9,7,"poncho pluie vélo","Flotte","cycling rain poncho","Non","Decathlon Pro à 24,99 €. Le modèle AliExpress est un poncho simple, pas un vrai modèle vélo : chercher mieux. PFAS à vérifier."),
("Sacoche vélo imperméable","France","Sport",None,None,None,69.90,3256807911603576,16.85,"2K+",4.9,10,"sacoche vélo imperméable","Badawin","waterproof bicycle pannier bag","Non","1 pub Google lue, 56 jours entre la 1re et la dernière date vue. Prix de Badawin à relever."),
("Bracelet photo cachée (projection)","France","Bijoux",41.95,"Tes notes : ifshe.fr, 41,95 à 79,95 €, lu le 25/12","https://www.ifshe.fr/collections/bracelet-projection-photo",62.95,3256806739630424,7.22,"1K+",4.9,5.38,"bracelet projection photo","IfShe","custom photo projection bracelet","Non","Pub Google vue de 07/2023 à 12/2026. À vérifier : équivalent européen du brevet US11528971B2, test nickel. Produit « photo » : tu as refusé la toile photo, dis-moi si celui-ci te va."),
("Sac à dos cabine sous vide","France","Voyage",None,None,None,109,3256810042253710,40.49,"2K+",4.9,10,"sac à dos sous vide","Airback","vacuum compression travel backpack","Non","Airback : 559 avis en 12 mois (tes notes). Action vers 19 €. Achat trop cher sur AliExpress ; Alibaba 14,85 à 16,15 $ dans tes notes. Pompe avec batterie : à exclure."),
]
# pubs réellement lues (Google, notes du 24-25/12/2026) : produit, lien, plateforme, annonceur, spend, début, dernière vue, active, pays, note
GA = "https://adstransparency.google.com/advertiser/"
S, B, C_ = "Sacoche vélo imperméable", "Bracelet photo cachée (projection)", "Sac à dos cabine sous vide"
PUBS = [
(S, GA+"AR16579943556479713281/creative/CR05932645103423193089?region=FR","Google","Badawin",None,date(2026,10,29),date(2026,12,24),"À vérifier","FR","Sacs de vélo imperméables. Lu le 25/12."),
(B, GA+"AR02703570484200472577/creative/CR00922144493656866817?region=FR","Google","bijouxphotofr.com",None,date(2023,7,29),date(2026,12,24),"À vérifier","FR","« Bracelet photo personnalisé », 50 000 à 60 000 affichages. Ne dit pas si la photo est cachée ou gravée."),
(B, GA+"AR12175030535130710017/creative/CR13092171795614662657?region=FR","Google","Pétale Paris",None,date(2026,4,16),date(2026,12,25),"À vérifier","FR","« Bijoux Photo Personnalisés, Projection Photo », 1 000 à 2 000 affichages."),
(B, GA+"AR12175030535130710017/creative/CR03730862073685475329?region=FR","Google","Pétale Paris",None,date(2026,10,21),date(2026,12,25),"À vérifier","FR","Collier, pas un bracelet."),
(C_, GA+"AR00121056513685979137/creative/CR15586787250371821569?region=FR","Google","Airback",None,date(2025,7,22),date(2026,12,23),"À vérifier","FR","Lu le 25/12."),
]
trait = Side(style="thin", color="D9D9D9"); epais = Side(style="medium", color="222222")

# ---------- Réglages
put(R,"A1","Réglages (cases jaunes modifiables)",True,size=13)
REG = [("1 dollar en euros",0.935,"0.000","BCE, 24/12/2026 (Officiel, relevé dans tes notes). À revoir chaque semaine."),
("TVA",0.20,"0%","Officiel. Calcul prudent : TVA sur le prix de vente."),
("Cotisations + frais de paiement",0.143,"0.0%","12,3 % (Officiel, service-public F36232) + 2 % (estimation)."),
("Douane et frais par colis (€)",5,EUR,"3 € + 2 € par type d'article (Officiel, douane.gouv.fr)."),
("Réserve casse (€)",3,EUR,"Hypothèse de tes notes."),
("Commandes remboursées",0.10,"0%","Hypothèse. Mettre 15 % pour un vêtement."),
("X minimum (produit cashflow)",3.5,"0.0","Ta règle du 01/01/2027 : 3,5 minimum."),
("Marge avant pub minimum (€)",0,EUR,"Ta règle est le X. Ce second filtre est coupé à 0, remets un montant pour l'activer."),
("Pubs Meta actives pour « À tester »",3,"0","CLAUDE.md / guide des captures : 3 ou plus."),
("Pubs Meta actives pour « URGENT »",10,"0","Choix de départ, à ajuster.")]
for j,h in enumerate(("Réglage","Valeur","Origine")): put(R,f"{'ABC'[j]}3",h,True,"FFFFFF",NOIR)
for i,(a,b,f,o) in enumerate(REG,4):
    put(R,f"A{i}",a); put(R,f"B{i}",b,color="0000FF",bg=SAISIE,fmt=f); put(R,f"C{i}",o,al="wrap")
for c,w in zip("ABC",(42,14,80)): R.column_dimensions[c].width=w
K = {k:f"Réglages!$B${i}" for i,k in enumerate("usd tva frais douane casse retours xmin margemin tester urgent".split(),4)}

# ---------- Fournisseurs
T = ["Produit","Annonce AliExpress","Prix affiché ($)","Vendus","Note","Port estimé (€)","COGS (€)","Chercher sur Alibaba","Prix Alibaba ($)","Lien Alibaba","COGS retenu (€)","Date"]
for j,h in enumerate(T,1): put(F,f"{L(j)}1",h,True,"FFFFFF",VERT,al="center")
for i,d in enumerate(D,2):
    put(F,f"A{i}",d[0]); c=put(F,f"B{i}","Ouvrir l'annonce",color=LIEN); c.hyperlink=f"https://www.aliexpress.com/item/{d[7]-2**51}.html"
    put(F,f"C{i}",d[8],color="0000FF",fmt='"$"0.00'); put(F,f"D{i}",d[9],al="right"); put(F,f"E{i}",d[10],fmt="0.0")
    put(F,f"F{i}",d[11],color="0000FF",bg=SAISIE,fmt=EUR)
    c=put(F,f"H{i}","Ouvrir la recherche",color=LIEN); c.hyperlink="https://www.alibaba.com/trade/search?SearchText="+quote_plus(d[14])
    put(F,f"L{i}",RECU)
for i in range(2,N+2):
    put(F,f"G{i}",f'=IF(C{i}="","",C{i}*{K["usd"]}+F{i})',fmt=EUR)
    for c in "IJ": put(F,f"{c}{i}",F[f"{c}{i}"].value,color="0000FF",bg=SAISIE)
    F[f"I{i}"].number_format='"$"0.00'
    put(F,f"K{i}",f'=IF(I{i}<>"",I{i}*{K["usd"]}+F{i},G{i})',fmt=EUR,bold=True)
for j,w in enumerate((34,18,14,10,8,14,12,20,14,24,15,22),1): F.column_dimensions[L(j)].width=w
F.freeze_panes="B2"

# ---------- Pubs
T = ["Produit","Lien de la pub","Plateforme","Annonceur","Spend (ou portée)","Date 1 (début)","Date 2 (dernière vue)","Active ?","Pays","Note","Jours","Rang","Clé"]
for j,h in enumerate(T,1): put(U,f"{L(j)}1",h,True,"FFFFFF",BLEU if j<11 else GRIS,al="center")
for i,p in enumerate(PUBS,2):
    for j,v in enumerate(p): put(U,f"{L(j+1)}{i}",v,color=LIEN if j==1 else "000000")
    U[f"B{i}"].hyperlink=p[1]
for i in range(2,M+2):
    U[f"E{i}"].number_format="#,##0"; U[f"F{i}"].number_format=U[f"G{i}"].number_format="dd/mm/yyyy"
    put(U,f"K{i}",f'=IF(OR(F{i}="",G{i}=""),"",G{i}-F{i})',color=GRIS,fmt="0")
    # classement : Meta d'abord, puis la plus grosse dépense, puis l'ordre de saisie
    put(U,f"L{i}",f'=IF(OR(A{i}="",B{i}=""),"",COUNTIFS(A$2:A${M+1},A{i},B$2:B${M+1},"?*",C$2:C${M+1},"Meta")*(C{i}<>"Meta")'
        f'+IF(C{i}="Meta",COUNTIFS(A$2:A${M+1},A{i},B$2:B${M+1},"?*",C$2:C${M+1},"Meta",E$2:E${M+1},">"&N(E{i})),COUNTIFS(A$2:A${M+1},A{i},B$2:B${M+1},"?*",C$2:C${M+1},"<>Meta",E$2:E${M+1},">"&N(E{i})))'
        f'+IF(C{i}="Meta",COUNTIFS(A$2:A{i},A{i},B$2:B{i},"?*",C$2:C{i},"Meta",E$2:E{i},E{i}&""),COUNTIFS(A$2:A{i},A{i},B$2:B{i},"?*",C$2:C{i},"<>Meta",E$2:E{i},E{i}&"")))',color=GRIS)
    put(U,f"M{i}",f'=IF(L{i}="","",A{i}&"|"&L{i})',color=GRIS)
for j,w in enumerate((34,44,12,22,18,15,20,12,8,60,8,8,36),1): U.column_dimensions[L(j)].width=w
U.freeze_panes="C2"; U.auto_filter.ref=f"A1:M{M+1}"

# ---------- Products : mêmes colonnes A à BS que le modèle
H = ["Nom du Produit","URL","Pays","Niche","Ads","Priorité","TrendTrack","COGS","Prix","X"]
for j,h in enumerate(H,1): put(P,f"{L(j)}1",h,True,"FFFFFF" if j<3 or j==7 else "000000",NOIR if j==1 else VERT if j==2 else "6A3FC8" if j==7 else "F3F3F3",al="center")
for a in range(15):
    for k,h in enumerate((f"AD{a+1}","Spend","Date 1","Date 2")): put(P,f"{L(11+4*a+k)}1",h,True,"FFFFFF",BLEU if k==0 else GRIS,al="center")
E_ = [("BS","Commentaire",70),("BT","Notre prix",12),("BU","Marge avant pub",17),("BV","Meta : chercher le produit",26),("BW","Meta : chercher le concurrent",28),("BX","Bloquant ?",12),("BY","Source du prix concurrent",50)]
for c,h,w in E_: put(P,f"{c}1",h,True,"FFFFFF" if c!="BS" else "000000","B45F06" if c!="BS" else "F3F3F3",al="center"); P.column_dimensions[c].width=w
meta=lambda q:"https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=ALL&media_type=all&search_type=keyword_unordered&q="+quote(q)
for i,d in enumerate(D,2):
    put(P,f"A{i}",d[0])
    if d[5]: c=put(P,f"B{i}",d[5].split("/")[2].replace("www.",""),color=LIEN); c.hyperlink=d[5]
    put(P,f"C{i}",d[1],al="center"); put(P,f"D{i}",d[2],al="center"); put(P,f"I{i}",d[3],color="0000FF",fmt=EUR)
    put(P,f"BS{i}",d[16]); put(P,f"BT{i}",d[6],color="0000FF",fmt=EUR); put(P,f"BX{i}",d[15],al="center"); put(P,f"BY{i}",d[4] or "À relever sur Meta")
    c=put(P,f"BV{i}",d[12],color=LIEN); c.hyperlink=meta(d[12])
    if d[13]: c=put(P,f"BW{i}",d[13],color=LIEN); c.hyperlink=meta(d[13])
pub=f"Pubs!$M$2:$M${M+1}"
for i in range(2,N+2):
    ok=f'$A{i}=""'
    put(P,f"E{i}",f'=IF({ok},"",IF(COUNTIFS(Pubs!$A$2:$A${M+1},$A{i},Pubs!$C$2:$C${M+1},"Meta")=0,"?",COUNTIFS(Pubs!$A$2:$A${M+1},$A{i},Pubs!$C$2:$C${M+1},"Meta",Pubs!$H$2:$H${M+1},"Oui")))',al="center",bold=True)
    put(P,f"F{i}",f'=IF({ok},"",IF(BX{i}="Oui","STOP",IF(OR(J{i}="",BU{i}=""),"Prix à compléter",IF(ROUND(J{i},2)<{K["xmin"]},"X trop bas",IF(NOT(ISNUMBER(E{i})),"Pubs à vérifier",IF(AND(E{i}>={K["urgent"]},J{i}>={K["xmin"]},BU{i}>={K["margemin"]}),"URGENT : à lancer",IF(AND(E{i}>={K["tester"]},J{i}>={K["xmin"]},BU{i}>={K["margemin"]}),"À tester","À surveiller")))))))',al="center",bold=True)
    put(P,f"G{i}",P[f"G{i}"].value,color=LIEN,bg=SAISIE)
    put(P,f"H{i}",f'=IF({ok},"",IFERROR(INDEX(Fournisseurs!$K$2:$K${N+1},MATCH($A{i},Fournisseurs!$A$2:$A${N+1},0)),""))',fmt=EUR)
    put(P,f"J{i}",f'=IF(OR({ok},H{i}="",AND(BT{i}="",I{i}="")),"",IF(BT{i}<>"",BT{i},I{i})/H{i})',fmt="0.00",al="center",bold=True)
    for c in ("I","BT"): P[f"{c}{i}"].number_format=EUR
    put(P,f"BU{i}",f'=IF(OR({ok},H{i}="",BT{i}=""),"",BT{i}-BT{i}*{K["tva"]}/(1+{K["tva"]})-BT{i}*{K["frais"]}-{K["douane"]}-{K["casse"]}-H{i}-BT{i}*{K["retours"]}*(1-0.123))',fmt=EUR,bold=True)
    for a in range(15):
        m=f'MATCH($A{i}&"|{a+1}",{pub},0)'; g=lambda col:f'INDEX(Pubs!${col}$2:${col}${M+1},{m})'
        c0=[L(11+4*a+k) for k in range(4)]
        put(P,f"{c0[0]}{i}",f'=IF({ok},"",IFERROR(HYPERLINK({g("B")},{g("C")}&" : "&{g("D")}),""))',color=LIEN)
        v=g("E")
        put(P,f"{c0[1]}{i}",f'=IF({c0[0]}{i}="","",IF({v}="","?",IF({v}>=10000000,"10 M +",IF({v}>=7000000,"7 - 10 M",IF({v}>=3000000,"3 - 7 M",IF({v}>=1000000,"1 - 3 M",IF({v}>=500000,"500k - 1 M","< 500k")))))))',al="center")
        for k,col in ((2,"F"),(3,"G")): put(P,f"{c0[k]}{i}",f'=IF({c0[0]}{i}="","",IF({g(col)}="","?",{g(col)}))',fmt="mmm yy",al="center",bold=True)
    for j in range(1,78): P.cell(i,j).border=Border(bottom=trait,right=epais if j==10 or (j>10 and j<71 and (j-10)%4==0) else trait)
for c,w in zip("ABCDEFGHIJ",(34,24,13,14,8,20,16,11,11,8)): P.column_dimensions[c].width=w
for a in range(15):
    for k,w in enumerate((24,12,10,10)): P.column_dimensions[L(11+4*a+k)].width=w
P.freeze_panes="B2"; P.auto_filter.ref=f"A1:BY{N+1}"; P.row_dimensions[1].height=30
def liste(ws,ref,vals,strict=True):
    v=DataValidation(type="list",formula1='"'+",".join(vals)+'"' if isinstance(vals,(list,tuple)) else vals,allow_blank=True,showErrorMessage=strict); ws.add_data_validation(v); v.add(ref)
PAYS=[("France","3C78D8","FFFFFF"),("Allemagne","434343","FFFFFF"),("Italie","274E13","FFFFFF"),("US","990000","FFFFFF"),("Pays-Bas","F9CB9C","000000"),("Espagne","F1C232","000000"),("UK","674EA7","FFFFFF"),("Belgique","FFE599","000000")]
NIC=[("Beauté/Mode","F4CCCC"),("Homme","9FC5E8"),("Santé","B6D7A8"),("Cuisine","D9C7A5"),("Sport","F9CB9C"),("Animaux","D9EAD3"),("Voyage","CFE2F3"),("Maison","EAD1DC"),("Bijoux","FFF2CC"),("Mode","D9D2E9")]
liste(P,f"C2:C{N+1}",[p[0] for p in PAYS],False); liste(P,f"D2:D{N+1}",[n[0] for n in NIC],False); liste(P,f"BX2:BX{N+1}",["Oui","Non"])
liste(U,f"A2:A{M+1}",f"Products!$A$2:$A${N+1}"); liste(U,f"C2:C{M+1}",["Meta","Google","TikTok"]); liste(U,f"H2:H{M+1}",["Oui","Non","À vérifier"])
def regle(ws,ref,f,bg,fg="000000"): ws.conditional_formatting.add(ref,FormulaRule(formula=[f],fill=PatternFill("solid",bgColor=bg),font=Font(color=fg)))
for n,bg,fg in PAYS: regle(P,f"C2:C{N+1}",f'$C2="{n}"',bg,fg)
for n,bg in NIC: regle(P,f"D2:D{N+1}",f'$D2="{n}"',bg)
for n,bg,fg in (("URGENT : à lancer","CC0000","FFFFFF"),("À tester","38761D","FFFFFF"),("À surveiller","F6B26B","000000"),("Pubs à vérifier","CFE2F3","000000"),("Prix à compléter","FFF2CC","000000"),("X trop bas","F4CCCC","990000"),("STOP","434343","FFFFFF")): regle(P,f"F2:F{N+1}",f'$F2="{n}"',bg,fg)
regle(P,f"J2:J{N+1}",'AND(ISNUMBER($J2),$J2>=4.5)',"00E000"); regle(P,f"J2:J{N+1}",'AND(ISNUMBER($J2),$J2>=3)',"93C47D"); regle(P,f"J2:J{N+1}",'ISNUMBER($J2)',"F6B26B")
regle(P,f"BU2:BU{N+1}",'AND(ISNUMBER($BU2),$BU2<Réglages!$B$11)',"F4CCCC"); regle(P,f"BU2:BU{N+1}",'ISNUMBER($BU2)',"D9EAD3")
for a in range(15):
    c=L(12+4*a)
    for n,bg,fg in (("10 M +","990000","FFFFFF"),("7 - 10 M","B6D7A8","000000"),("3 - 7 M","D9D2E9","000000"),("1 - 3 M","9FC5E8","000000"),("500k - 1 M","F4CCCC","000000"),("< 500k","EEEEEE","000000")): regle(P,f"{c}2:{c}{N+1}",f'{c}2="{n}"',bg,fg)

# ---------- Modèle Zecom, recopié des deux captures
put(Z,"A1","Ce que montrent tes deux captures (Zecom Academy), recopié tel quel",True,size=13)
put(Z,"A2","Les liens y sont coupés et les pubs 2 à 13 ne sont pas visibles. Chiffres de la formation, non vérifiés. L'ordre des dates n'est pas toujours logique : sens exact inconnu.",color=GRIS)
T=["Produit","URL (coupée)","Pays","Niche","Ads","COGS","Prix","X","AD1 Spend","Date 1","Date 2","AD14 Spend","Date 1","Date 2","AD15 Spend","Date 1","Date 2","Commentaire"]
for j,h in enumerate(T,1): put(Z,f"{L(j)}4",h,True,"FFFFFF",NOIR,al="center")
ZR=[("Blender","crushgo-blend…","Pays-Bas","Beauté/…",5,7,30,"7 - 10 M","Mar 23","Aug 24",*[None]*6,"a lancé mars"),
("Ceinture pour homme","www.buckleyb…","Italie","Homme",15,7.8,39.95,"10 M +","Aug 25","Aug 25","500k - 1 M","Oct 25","Feb 25","500k - 1 M","Sep 25","Jan 25","sept+, oct++, nov+++"),
("Coussin à mémoire de forme","blackroll.com/p…","Allemagne","Santé",15,None,None,"10 M +","Jul 25","Apr 25","1 - 3 M","Dec 25","May 25","1 - 3 M","Feb 25","Mar 25",None),
("Set de couteaux de cuisine","kuechenkomp…","Allemagne","Cuisine",15,27.35,120,"7 - 10 M","Nov 25","Jan 25","500k - 1 M","Apr 25","May 25","500k - 1 M","May 25","Jun 25",None),
("Selle de vélo","www.alpensatt…","Allemagne","Sport",14,16,49.95,"10 M +","Jul 25","Feb 25","1 - 3 M","Mar 25","Apr 25",None,None,None,None),
("Cache-tétons","nipcomfort.com…","US","Beauté/…",8,8.6,39.05,"3 - 7 M","Dec 25","May 25",*[None]*7)]
for i,r in enumerate(ZR,5):
    r=list(r[:7])+[f'=IF(F{i}="","",G{i}/F{i})' if r[5] else None]+list(r[7:])
    for j,v in enumerate(r,1): put(Z,f"{L(j)}{i}",v,fmt=EUR if j in(6,7) else "0.00" if j==8 else None,al=None if j<3 or j==18 else "center")
for j,w in enumerate([30,20,12,12,7,11,11,7]+[13,10,10]*3+[26],1): Z.column_dimensions[L(j)].width=w
Z.freeze_panes="B5"

# ---------- Mode d'emploi
TX=[("Mode d'emploi",1),("Ajouter une pub (onglet Pubs)",1),("1. Dans Products, clique sur le lien Meta du produit ou du concurrent (colonnes BV et BW).",0),
("2. Ouvre la pub dans la bibliothèque, copie son lien, puis ajoute une ligne dans Pubs : produit, lien, Meta, annonceur, dates, Active = Oui.",0),
("3. Mets le spend (ou la portée) lu dans TrendTrack, en chiffre : 7500000 et pas 7,5 M.",0),
("4. La pub se range seule dans Products, de AD1 à AD15. Meta passe en premier, puis la plus grosse dépense.",0),
("Exemple : Selle de vélo confort | https://www.facebook.com/ads/library/?id=… | Meta | Alpensattel | 1500000 | 01/11/2026 | 30/12/2026 | Oui | DE",0),
("Ajouter un produit",1),("Écris son nom dans Products (A) et exactement le même nom dans Fournisseurs (A). Ajoute le prix AliExpress ou Alibaba : COGS, X et marge se calculent.",0),
("Lire le tableau",1),("Cases jaunes et chiffres bleus : à remplir ou modifier. Le reste est calculé, ne pas écrire dessus.",0),
("Ads : pubs Meta actives saisies dans Pubs. « ? » veut dire que rien n'a encore été vérifié.",0),
("X : notre prix divisé par le COGS. Sans notre prix, c'est le prix du concurrent.",0),
("COGS : prix affiché sur AliExpress + port estimé. Le port n'est pas un devis et le prix peut changer selon la variante ou le pays.",0),
("Marge avant pub : après TVA, cotisations, paiement, douane, casse et retours. La pub n'est pas encore payée.",0),
("Priorité : STOP si bloquant, « X trop bas » sous 3,5, sinon selon les pubs Meta. Les seuils se changent dans Réglages.",0),
("« ? » dans une colonne Spend : donnée non lue, jamais inventée.",0)]
for i,(t,b) in enumerate(TX,1): put(G,f"A{i}",t,bool(b),size=13 if i==1 else 10,al="wrap")
G.column_dimensions["A"].width=130
for ws in W: ws.sheet_view.showGridLines = ws is P
W.save("tableau-recherche-produit.xlsx"); print(len(D),"produits,",len(PUBS),"pubs")
