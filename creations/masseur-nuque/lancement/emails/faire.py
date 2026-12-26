"""Fabrique les e-mails TurtleZen. python3 faire.py  -> un fichier .html par e-mail, à coller dans Shopify."""
import pathlib
ICI = pathlib.Path(__file__).parent
SITE = "{{ shop.url }}"
F = "font-family:'Instrument Sans',Helvetica,Arial,sans-serif"

def p(t): return f'<p style="margin:0 0 16px;font-size:17px;line-height:1.55;color:#0E2A22;{F}">{t}</p>'
def h(t): return f'<h1 style="margin:0 0 16px;font-size:30px;line-height:1.15;letter-spacing:-.6px;color:#0E2A22;font-weight:700;{F}">{t}</h1>'
def lien(u, t): return f'<a href="{u}" style="color:#17483A;font-weight:700">{t}</a>'
def bouton(u, t, achat=True):
    fond, texte = ("#FF8A3D", "#0E2A22") if achat else ("#17483A", "#DDEFE3")
    return (f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:8px 0 24px"><tr><td align="center" bgcolor="{fond}" style="border-radius:99px">'
            f'<a href="{u}" style="display:block;padding:18px 24px;font-size:17px;font-weight:700;color:{texte};text-decoration:none;{F}">{t}</a></td></tr></table>')
def photo(nom, alt): return f'<img src="[PHOTO {nom}]" alt="{alt}" width="560" style="display:block;width:100%;height:auto;border:0">'

ARTICLES = ('<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:0 0 20px;border-top:1px solid #c5d5cb">'
  '{% for line in subtotal_line_items %}<tr><td style="padding:12px 0;border-bottom:1px solid #c5d5cb;font-size:16px;line-height:1.4;color:#0E2A22;' + F + '">{{ line.quantity }} × {{ line.title }}</td>'
  '<td align="right" style="padding:12px 0 12px 12px;border-bottom:1px solid #c5d5cb;font-size:16px;white-space:nowrap;color:#0E2A22;' + F + '">{{ line.final_line_price | money }}</td></tr>{% endfor %}'
  '<tr><td style="padding:12px 0;font-size:17px;font-weight:700;color:#0E2A22;' + F + '">Total, livraison incluse</td><td align="right" style="padding:12px 0;font-size:17px;font-weight:700;color:#0E2A22;' + F + '">{{ total_price | money }}</td></tr></table>')
SALUT = "Salut{% if customer.first_name != blank %} {{ customer.first_name }}{% endif %},"

MAILS = {
 "1-commande": dict(pub=False, objet="C'est fait, ta tortue se prépare", apercu="Commande {{ name }} confirmée. Voici la suite.", photo=None, corps=
   h("Elle fait sa valise.") + p(SALUT) + p("Ta commande {{ name }} est confirmée. Elle part de Pologne, et comme c'est une tortue, elle prend <strong>6 à 12 jours</strong> pour arriver chez toi.") + ARTICLES +
   bouton("{{ order_status_url }}", "Suivre ma commande", False) +
   p("Tu recevras un autre message dès qu'elle est en route. Un Duo ou un Trio peut arriver en plusieurs colis.") +
   p(f"Si tu changes d'avis, tu as 14 jours après la réception. {lien(SITE + '/pages/retractation', 'Renoncer au contrat ici')}. Les {lien(SITE + '/pages/conditions-de-vente', 'conditions de vente')} et les {lien(SITE + '/pages/retours', 'retours')} sont toujours là si tu en as besoin.")),
 "2-en-route": dict(pub=False, objet="Elle est en route (doucement)", apercu="Ta tortue vient de partir. Voici son suivi.", photo=None, corps=
   h("Ça y est, elle avance.") + p(SALUT) + p("Ta tortue a quitté l'entrepôt. Tu peux la suivre d'ici :") +
   '{% if fulfillment.tracking_url %}' + bouton("{{ fulfillment.tracking_url }}", "Suivre ma tortue", False) + '{% else %}' + bouton("{{ order_status_url }}", "Voir ma commande", False) + '{% endif %}' +
   p("Le suivi peut mettre un jour ou deux à se réveiller. S'il ne bouge plus pendant 5 jours ouvrés, réponds à ce message : on s'en occupe.") +
   p(f"En attendant, jette un œil aux {lien(SITE + '/pages/precautions', 'précautions')}. Deux minutes, une seule fois.")),
 "3-arrivee": dict(pub=False, objet="Ton premier soir avec elle", apercu="Trois gestes, et tu n'as plus rien à faire.", photo="tz-salon", corps=
   h("Bienvenue chez toi, la tortue.") + p(SALUT) + p("Elle doit être arrivée. Pour bien commencer :") +
   p("<strong>1. Charge-la à fond.</strong> Environ 3 heures, sur une table, pas sur le lit.") +
   p("<strong>2. Pose-la.</strong> La carapace en haut du dos, ses mains contre la nuque ou les épaules. Attache tes cheveux longs et retire ton collier.") +
   p("<strong>3. Commence tout doux.</strong> Première vitesse, chaleur basse. Tu tires sur les sangles, elle appuie plus. Tu relâches, elle se calme.") +
   p("Si c'est désagréable ou trop chaud, arrête. Et jamais en dormant ni en conduisant. La notice passe avant tout le reste.") +
   bouton(SITE + "/pages/precautions", "Lire les précautions", False) +
   p("Elle n'est pas arrivée, ou elle a un problème ? Réponds à ce message.")),
 "4-ton-avis": dict(pub=False, objet="Alors, elle se tient bien ?", apercu="Dis-nous tout, même ce qui ne va pas.", photo=None, corps=
   h("Alors, vous deux ?") + p(SALUT) + p("Ça fait quelques jours qu'elle vit chez toi. On aimerait savoir comment ça se passe, en vrai.") +
   p("Réponds à ce message avec deux phrases : ce que tu aimes, et ce qui t'agace. Les deux nous servent autant.") +
   p("On n'offre rien en échange, et on ne publiera rien sans te demander avant.") + p("Et si quelque chose ne marche pas, c'est le bon moment pour le dire. On règle ça avec toi.")),
 "5-panier-1h": dict(pub=True, objet="Elle t'attend dans ton panier", apercu="Rien n'a bougé. Elle non plus.", photo="tz-soir", corps=
   h("Tu l'as laissée en chemin.") + p(SALUT) + p("Ta tortue est toujours dans ton panier. Elle ne t'en veut pas, elle a l'habitude d'attendre.") +
   bouton("{{ abandoned_checkout.url }}", "Reprendre ma commande") + p("La livraison est incluse, et tu as 14 jours après la réception pour changer d'avis.") +
   p("Un problème au moment de payer ? Réponds à ce message, on regarde avec toi.")),
 "6-panier-lendemain": dict(pub=True, objet="Une question avant de l'adopter ?", apercu="Les trois qu'on se pose souvent.", photo="tz-nuque", corps=
   h("Tu hésites ? Normal.") + p(SALUT) + p("Voici de quoi décider tranquillement.") +
   p("<strong>Et si ça appuie trop fort ?</strong><br>C'est toi qui tiens les sangles. Tu relâches, elle se calme.") +
   p("<strong>Et si elle ne me plaît pas ?</strong><br>Tu as 14 jours après la réception. Le retour est à ta charge, le reste est remboursé.") +
   p("<strong>Et si elle tombe en panne ?</strong><br>Tu es couvert pendant 2 ans, sans rien payer.") +
   bouton("{{ abandoned_checkout.url }}", "Reprendre ma commande") + p("Si ce n'est pas pour toi, tant pis pour elle. C'est notre dernier message sur ce panier.")),
 "7-bienvenue": dict(pub=True, objet="Bienvenue dans la carapace", apercu="Une carapace, deux petites mains : les présentations.", photo="tz-face", corps=
   h("Voici la tortue.") + p(SALUT) + p("Merci de t'être inscrit. On t'écrira peu : quand on a quelque chose à te dire, pas avant.") +
   p("Elle s'appelle comme tu veux. Elle a une carapace, deux petites pattes, et deux petites mains qui pétrissent la nuque et les épaules. Sans fil, avec une chaleur douce si tu en as envie.") +
   bouton(SITE + "/products/masseur-nuque-epaules", "Faire sa connaissance") + p(f"Tu compares encore ? On a écrit un guide honnête : {lien(SITE + '/blogs/actualites/choisir-masseur-cou-nuque', '8 points à vérifier avant d’acheter')}.")),
 "8-fin-du-trio": dict(pub=True, objet="Le Trio s'arrête dimanche soir", apercu="Après le 31 janvier à minuit, c'est fini pour de vrai.", photo="tz-trio", corps=
   h("Trois tortues, encore un peu.") + p(SALUT) + p("Deux achetées, la troisième à 25 €. Le Trio est à <strong>164,80 €</strong>, livraison incluse, jusqu'au <strong>dimanche 31 janvier à minuit</strong>.") +
   bouton(SITE + "/products/masseur-nuque-epaules?variant=[NUMERO DU TRIO]", "Prendre le Trio") + p("Une seule te suffit ? Elle reste à 69,90 €, et elle ne bouge pas. Rien ne presse pour elle.")),
 "9-pour-offrir": dict(pub=True, objet="Qui te l'a déjà piquée ?", apercu="Si ce n'est pas encore fait, ça va venir.", photo="tz-duo", corps=
   h("Il t'en faudrait peut-être une autre.") + p(SALUT) + p("Un mois avec la tortue. En général, quelqu'un à la maison a fini par la prendre « juste deux minutes ».") +
   p("Si tu veux en offrir une, elle est à 69,90 €, livraison incluse. Et si vous êtes deux à en vouloir, le Duo est à 124,90 €.") +
   bouton(SITE + "/products/masseur-nuque-epaules", "En choisir une autre") + p("Sinon, garde bien la tienne.")),
}

def page(m):
    img = f'<tr><td>{photo(m["photo"], "La tortue TurtleZen")}</td></tr>' if m["photo"] else ""
    fin = "Tu reçois ce message parce que tu as accepté nos e-mails, ou parce que tu es déjà client. {{ unsubscribe_link }}" if m["pub"] else "Ce message concerne ta commande."
    return f'''<!-- Objet : {m["objet"]} | Aperçu : {m["apercu"]} -->
<!doctype html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>{m["objet"]}</title></head>
<body style="margin:0;background:#DDEFE3">
<div style="display:none;max-height:0;overflow:hidden">{m["apercu"]}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" bgcolor="#DDEFE3"><tr><td align="center" style="padding:20px 12px">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" bgcolor="#ffffff" style="max-width:560px;border-radius:16px;overflow:hidden">
<tr><td bgcolor="#17483A" style="padding:20px 28px;font-size:22px;font-weight:700;letter-spacing:-.5px;color:#DDEFE3;{F}">TurtleZen</td></tr>
{img}
<tr><td style="padding:32px 28px 12px">{m["corps"]}{p("À bientôt,<br>TurtleZen")}</td></tr>
<tr><td style="padding:16px 28px 28px;font-size:14px;line-height:1.5;color:#4d625a;{F}">Appareil de bien-être, sans usage médical.<br>[Nom, adresse et e-mail, après le SIRET]<br>{fin}</td></tr>
</table></td></tr></table></body></html>
'''

if __name__ == "__main__":
    for nom, m in MAILS.items():
        assert len(m["objet"]) <= 50, nom
        (ICI / f"{nom}.html").write_text(page(m))
    print(len(MAILS), "e-mails")
