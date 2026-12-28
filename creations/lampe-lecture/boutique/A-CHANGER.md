# Lignes qui parlent encore de l'ancienne marque

À réécrire, pas seulement à remplacer mot à mot. Relire aussi les autres lignes : cette liste repère des mots, pas le sens.
À régler aussi : adresse du produit dans les morceaux du panier, délai de livraison, jours fériés mobiles (écrits jusqu'en 2028).

## boutique/theme/snippets/pl-etapes.liquid

- [ ] ligne 2 : `Les étapes de la livraison, avec la tortue qui avance sur le chemin. Dates estimées, calculées par pl-livraison.`
- [ ] ligne 12 : `<li><span class="pl-e-rond pl-e-tortue" aria-hidden="true"><svg viewBox="0 6.5 64 64" fill="currentColor"><mask id="pl-marche-{{ id }}"><pat`

## boutique/theme/snippets/pl-mieux.liquid

- [ ] ligne 2 : `Dans le panier : propose le lot quand il revient moins cher que les tortues déjà choisies, ou le Duo quand il n'y en a qu'une.`
- [ ] ligne 9 : `assign tortue = all_products['masseur-nuque-epaules']`
- [ ] ligne 10 : `assign v_un = tortue.variants[0]`
- [ ] ligne 11 : `assign v_duo = tortue.variants[1]`
- [ ] ligne 32 : `<img src="{{ 'pl-duo.jpg' | asset_url }}" alt="" width="96" height="96" loading="lazy">`
- [ ] ligne 37 : `<p><strong>{{ unites }} tortues ? Prends le lot.</strong> C'est pareil, avec {{ ecart | money_without_currency }} € de moins.</p>`
- [ ] ligne 39 : `<button type="button" class="pl-btn" data-mieux="{{ lot.id }}" data-retire="{{ v_un.id }}">Passer au Duo, {{ lot.price | money_without_curre`

## boutique/theme/snippets/pl-gain.liquid

- [ ] ligne 2 : `Dans le panier : ce que le Duo fait gagner par rapport à deux tortues à l'unité. Calculé avec les vrais prix.`
- [ ] ligne 8 : `assign tortue = all_products['masseur-nuque-epaules']`
- [ ] ligne 9 : `assign v_un = tortue.variants[0]`
- [ ] ligne 10 : `assign v_duo = tortue.variants[1]`
- [ ] ligne 13 : `if ligne.variant_id == v_duo.id or ligne.product.handle == 'duo-masseur-nuque-epaules'`
- [ ] ligne 19 : `{%- if gain > 0 -%}<p class="pl-gain">Avec le Duo, tu gardes <strong>{{ gain | money_without_currency }} €</strong>.</p>{%- endif -%}`

## boutique/theme/assets/pl-boutique.js

- [ ] ligne 1 : `// TurtleZen : le bouton d'achat qui suit la lecture, et le passage au Duo dans le panier.`
- [ ] ligne 15 : `// Panier : remplace les tortues à l'unité par le lot. On ajoute d'abord, on retire ensuite : le panier n'est jamais vidé.`

## boutique/theme/assets/pl.css

- [ ] ligne 1 : `/* TurtleZen. Carapace (principale), Écume (secondaire), Chaleur (achat et chaleur seulement). */`
- [ ] ligne 2 : `:root{--carapace:#17483A;--ecume:#DDEFE3;--chaleur:#FF8A3D;--nuit:#0E2A22;--fond:#fff;--jaune:#FFD84D;`
- [ ] ligne 9 : `.pl-nuit{background:var(--carapace);color:var(--ecume)}`
- [ ] ligne 17 : `.pl-btn.pl-btn{display:inline-flex;align-items:center;justify-content:center;min-height:56px;padding:14px 28px;border:0;border-radius:99px;f`
- [ ] ligne 31 : `.pl-haut{--color-on-surface:var(--ecume);--color-interactive:var(--ecume);--color-interactive-text:var(--nuit);background:var(--carapace);co`
- [ ] ligne 32 : `.pl-haut dialog{--color-on-surface:var(--nuit);--color-interactive:var(--carapace);--color-interactive-text:#fff;color:var(--nuit)}`
- [ ] ligne 38 : `.pl-allume{display:block;position:relative;overflow:hidden;overflow:clip;background:var(--carapace);color:var(--ecume);isolation:isolate}`
- [ ] ligne 74 : `.pl-cmd{display:flex;align-items:center;gap:9px;min-height:56px;padding:7px 8px 7px 12px;border:2px solid var(--ecume);border-radius:18px;ba`
- [ ] ligne 90 : `.pl-dernier details{border-bottom:3px solid var(--carapace)}`
- [ ] ligne 93 : `.pl-dernier summary:after{content:"";position:absolute;right:6px;top:50%;width:13px;height:13px;border:solid var(--carapace);border-width:0 `
- [ ] ligne 109 : `:is(.pl-faq,.richtext,.pl-plis) summary:after{content:"";position:absolute;right:6px;top:50%;width:11px;height:11px;border:solid var(--carap`
- [ ] ligne 122 : `.richtext a{color:var(--carapace);text-decoration:underline;text-underline-offset:3px;font-weight:700}`
- [ ] ligne 148 : `.pl-offre.duo{background:#e9965a}`
- [ ] ligne 189 : `.pl-formule:has(input:checked){border-color:var(--carapace);box-shadow:inset 0 0 0 1.5px var(--carapace);background:#f1f8f3}`
- [ ] ligne 202 : `.pl-pied{--color-on-surface:var(--ecume);background:var(--carapace);color:var(--ecume);padding-block:48px 36px}`
- [ ] ligne 220 : `.pl-offre.duo{display:grid;grid-template-columns:1fr 1fr;align-items:center}`
- [ ] ligne 257 : `/* petits écrans : la tortue garde sa place sous le titre */`
- [ ] ligne 273 : `/* étapes de livraison : la tortue avance sur le chemin */`
- [ ] ligne 277 : `.pl-etapes li+li:before{content:"";position:absolute;top:22px;right:calc(50% + 26px);left:calc(-50% + 26px);border-top:3px dotted var(--cara`
- [ ] ligne 279 : `.pl-etapes .pl-e-rond{position:relative;z-index:1;width:46px;height:46px;margin:0 auto 8px;border-radius:99px;display:grid;place-items:cente`
- [ ] ligne 281 : `.pl-etapes .pl-e-tortue{background:var(--chaleur);color:var(--nuit)}`
- [ ] ligne 282 : `.pl-e-tortue svg{width:32px;height:32px;transform:rotate(90deg)}`
- [ ] ligne 283 : `@media (prefers-reduced-motion:no-preference){.pl-e-tortue{animation:pl-marche 1.8s .25s cubic-bezier(.3,.1,.3,1) backwards}.pl-e-tortue svg`
- [ ] ligne 295 : `/* fiche : le Duo ressort */`
- [ ] ligne 296 : `.pl-f-duo{margin-top:14px;padding-block:14px 10px;border-color:var(--carapace)}`
- [ ] ligne 297 : `.pl-f-duo img{width:76px;height:76px}`
- [ ] ligne 299 : `@media (max-width:359px){.pl-f-duo .pl-f-nom span{display:none}}`

## lancement/emails/faire.py

- [ ] ligne 1 : `"""Fabrique les e-mails TurtleZen. python3 faire.py  -> un fichier .html par e-mail, à coller dans Shopify."""`
- [ ] ligne 7 : `def p(t): return f'<p style="margin:0 0 16px;font-size:17px;line-height:1.55;color:#0E2A22;{F}">{t}</p>'`
- [ ] ligne 8 : `def h(t): return f'<h1 style="margin:0 0 16px;font-size:30px;line-height:1.15;letter-spacing:-.6px;color:#0E2A22;font-weight:700;{F}">{t}</h`
- [ ] ligne 9 : `def lien(u, t): return f'<a href="{u}" style="color:#17483A;font-weight:700">{t}</a>'`
- [ ] ligne 11 : `fond, texte = ("#FF8A3D", "#0E2A22") if achat else ("#17483A", "#DDEFE3")`
- [ ] ligne 17 : `'{% for line in subtotal_line_items %}<tr><td style="padding:12px 0;border-bottom:1px solid #c5d5cb;font-size:16px;line-height:1.4;color:#0E`
- [ ] ligne 18 : `'<td align="right" style="padding:12px 0 12px 12px;border-bottom:1px solid #c5d5cb;font-size:16px;white-space:nowrap;color:#0E2A22;' + F + '`
- [ ] ligne 19 : `'<tr><td style="padding:12px 0;font-size:17px;font-weight:700;color:#0E2A22;' + F + '">Total, livraison incluse</td><td align="right" style=`
- [ ] ligne 23 : `"1-commande": dict(pub=False, objet="C'est fait, ta tortue se prépare", apercu="Commande {{ name }} confirmée. Voici la suite.", photo=None,`
- [ ] ligne 24 : `h("Elle fait sa valise.") + p(SALUT) + p("Ta commande {{ name }} est confirmée. Elle part de Pologne, et comme c'est une tortue, elle prend `
- [ ] ligne 26 : `p("Tu recevras un autre message dès qu'elle est en route. Un Duo peut arriver en plusieurs colis.") +`
- [ ] ligne 28 : `"2-en-route": dict(pub=False, objet="Elle est en route (doucement)", apercu="Ta tortue vient de partir. Voici son suivi.", photo=None, corps`
- [ ] ligne 29 : `h("Ça y est, elle avance.") + p(SALUT) + p("Ta tortue a quitté l'entrepôt. Tu peux la suivre d'ici :") +`
- [ ] ligne 30 : `'{% if fulfillment.tracking_url %}' + bouton("{{ fulfillment.tracking_url }}", "Suivre ma tortue", False) + '{% else %}' + bouton("{{ order_`
- [ ] ligne 34 : `h("Bienvenue chez toi, la tortue.") + p(SALUT) + p("Elle doit être arrivée. Pour bien commencer :") +`
- [ ] ligne 36 : `p("<strong>2. Pose-la.</strong> La carapace en haut du dos, ses mains contre la nuque ou les épaules. Attache tes cheveux longs et retire to`
- [ ] ligne 46 : `h("Tu l'as laissée en chemin.") + p(SALUT) + p("Ta tortue est toujours dans ton panier. Elle ne t'en veut pas, elle a l'habitude d'attendre.`
- [ ] ligne 49 : `"6-panier-lendemain": dict(pub=True, objet="Une question avant de l'adopter ?", apercu="Les trois qu'on se pose souvent.", photo="pl-nuque",`
- [ ] ligne 55 : `"7-bienvenue": dict(pub=True, objet="Bienvenue dans la carapace", apercu="Une carapace, deux petites mains : les présentations.", photo="pl-`
- [ ] ligne 56 : `h("Voici la tortue.") + p(SALUT) + p("Merci de t'être inscrit. On t'écrira peu : quand on a quelque chose à te dire, pas avant.") +`
- [ ] ligne 57 : `p("Elle s'appelle comme tu veux. Elle a une carapace, deux petites pattes, et deux petites mains qui pétrissent la nuque et les épaules. San`
- [ ] ligne 58 : `bouton(SITE + "/products/masseur-nuque-epaules", "Faire sa connaissance") + p(f"Tu compares encore ? On a écrit un guide honnête : {lien(SIT`
- [ ] ligne 59 : `"8-pour-offrir": dict(pub=True, objet="Qui te l'a déjà piquée ?", apercu="Si ce n'est pas encore fait, ça va venir.", photo="pl-duo", corps=`
- [ ] ligne 60 : `h("Il t'en faudrait peut-être une autre.") + p(SALUT) + p("Un mois avec la tortue. En général, quelqu'un à la maison a fini par la prendre «`
- [ ] ligne 61 : `p("Si tu veux en offrir une, elle est à 69,99 €, livraison incluse. Et si vous êtes deux à en vouloir, le Duo est à 124,99 €.") +`
- [ ] ligne 62 : `bouton(SITE + "/products/masseur-nuque-epaules", "En choisir une autre") + p("Sinon, garde bien la tienne.")),`
- [ ] ligne 66 : `img = f'<tr><td>{photo(m["photo"], "La tortue TurtleZen")}</td></tr>' if m["photo"] else ""`
- [ ] ligne 71 : `<body style="margin:0;background:#DDEFE3">`
- [ ] ligne 73 : `<table role="presentation" width="100%" cellpadding="0" cellspacing="0" bgcolor="#DDEFE3"><tr><td align="center" style="padding:20px 12px">`
- [ ] ligne 75 : `<tr><td bgcolor="#17483A" style="padding:20px 28px;font-size:22px;font-weight:700;letter-spacing:-.5px;color:#DDEFE3;{F}">TurtleZen</td></tr`
- [ ] ligne 77 : `<tr><td style="padding:32px 28px 12px">{m["corps"]}{p("À bientôt,<br>TurtleZen")}</td></tr>`
