// Montre le site avant Shopify : accueil, fiche, panier et fenêtre du panier, sur téléphone et ordinateur.
//   node rendu.js <dossier boutique> <dossier des captures>
// Une seule fois, dans un dossier temporaire (jamais dans le dépôt) : npm i liquidjs @fontsource/fira-sans @tailwindcss/browser
// puis lancer depuis ce dossier. Ce n'est qu'une imitation de Shopify : le contrôle final se fait dans Shopify.
const fs = require('fs'), path = require('path');
const ici = require('module').createRequire(path.join(process.cwd(), 'x.js'));
const { Liquid } = ici('liquidjs');
const { chromium } = require('playwright');
const [, , B, S] = process.argv;
if (!B || !S) { console.error('node rendu.js <dossier boutique> <dossier des captures>'); process.exit(1); }
const T = path.resolve(B, 'theme') + '/', I = path.resolve(B, 'images') + '/', O = path.resolve(S) + '/';
fs.mkdirSync(O, { recursive: true });
const C = JSON.parse(fs.readFileSync(path.join(B, 'boutique.json'), 'utf8'));
const P = C.prefixe, lire = (f) => fs.readFileSync(T + f, 'utf8');

// Shopify a ses propres balises : on les traduit en HTML simple.
const conv = (s) => {
  const pile = [];
  s = s.replace(/\{%-?\s*doc\s*-?%\}[\s\S]*?\{%-?\s*enddoc\s*-?%\}/g, '')
    .replace(/\{%-?\s*block 'image'[\s\S]*?%\}\s*\{%-?\s*endblock\s*-?%\}/g, '<img class="size-full" src="{{ item.image.src }}">')
    .replace(/\{%-?\s*form '(product|cart)'.*?%\}/g, '<form>').replace(/\{%-?\s*endform.*?%\}/g, '</form>')
    .replace(/\{%-?\s*(end)?partial.*?%\}/g, '');
  return s.replace(/\{%-?\s*(block '(\w[\w-]*)'([\s\S]*?)|endblock\s*)-?%\}/g, (m, x, n, a) => {
    if (!n) return `</${pile.pop()}>`;
    const g = (k) => (a.match(new RegExp(`\\b${k}: '([^']*)'`)) || [])[1] || '';
    const t = n === 'button' ? 'button' : g('tag') || (n === 'text' ? 'p' : 'div');
    pile.push(t);
    return `<${t} class="${g('class')}"${g('type') ? ` type="${g('type')}"` : ''}${g('name') ? ` name="${g('name')}"` : ''}>`;
  });
};
const contenu = (f) => conv(fs.existsSync(f) ? fs.readFileSync(f, 'utf8') : '');
const e = new Liquid({ root: [T], fs: { readFileSync: contenu, readFile: async (f) => contenu(f), existsSync: () => true, exists: async () => true, resolve: (d, f) => `${T}snippets/${f}.liquid`, contains: async () => true, containsSync: () => true, sep: '/', dirname: () => T } });
const fr = JSON.parse(lire('locales/fr.json').replace(/^\/\*[\s\S]*?\*\//, ''));
const euro = (c) => (c / 100).toFixed(2).replace('.', ',');
Object.entries({
  image_url: (i) => i && i.src, money_without_currency: euro, money: (c) => `${euro(c)} €`, standard_event_data: () => '{}', asset_url: (x) => x,
  payment_type_svg_tag: () => '', handleize: String, stylesheet_tag: () => '',
  t: (k) => { const v = String(k).split('.').reduce((o, x) => o && o[x], fr); return typeof v === 'string' ? v : k; },
  inline_asset_content: (n) => (n.includes('minus') ? '−' : n.includes('plus') ? '+' : n.includes('trash') ? '×' : ''),
}).forEach(([n, f]) => e.registerFilter(n, f));

// Photo absente : un carré gris avec son nom, et elle est listée à la fin.
const manque = new Set();
const image = (n) => {
  if (fs.existsSync(I + n)) return { src: `file://${I}${n}`, width: 1500, height: 1500 };
  manque.add(n);
  return { src: `data:image/svg+xml,${encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 600"><rect width="600" height="600" fill="#d5d9e2"/><text x="300" y="300" font-size="30" text-anchor="middle" fill="#444">${n}</text></svg>`)}`, width: 1500, height: 1500 };
};
const tout = ['layout', 'templates', 'snippets'].flatMap((d) => fs.readdirSync(T + d).map((f) => lire(`${d}/${f}`))).join('\n');
const noms = [...new Set(tout.match(new RegExp(`${C.slug}-[a-z0-9-]+\\.jpg`, 'g')) || [])];
const images = Object.fromEntries([...new Set([...noms, ...(fs.existsSync(I) ? fs.readdirSync(I) : [])])].map((n) => [n, image(n)]));

const v = [{ id: 1, price: C.prix_lot, available: true, title: C.nom_lot }, { id: 2, price: C.prix_un, available: true, title: C.nom_un }];
const photos = [...new Set([`${C.slug}-duo.jpg`, ...Object.keys(images)])].filter((n) => images[n]).slice(0, 6);
const produit = (k = 0) => ({ id: 9, url: '/p', title: C.marque, variants: v, selected_or_first_available_variant: v[k], metafields: {}, media: photos.map((n) => ({ media_type: 'image', alt: n, preview_image: images[n] })) });
const reglages = JSON.parse(lire('config/settings_data.json').replace(/^\/\*[\s\S]*?\*\//, '')).current;
const rend = (texte, k = 0, cart = { items: [], item_count: 0, total_price: 0 }) => {
  const g = { product: produit(k), images, cart, settings: reglages, all_products: { [C.produit]: produit() }, routes: { cart_add_url: '/cart/add', root_url: '/' }, shop: { enabled_payment_types: [] }, request: { page_type: 'x' } };
  return e.parseAndRender(conv(texte), g, { globals: g });
};
const ligne = (k, q) => ({ variant_id: v[k].id, quantity: q, key: `k${k}`, url: '/p', product: produit(), image: images[k ? `${C.slug}-une.jpg` : `${C.slug}-duo.jpg`], variant: { title: v[k].title }, line_price: v[k].price * q, original_price: v[k].price, line_level_discount_allocations: [] });
const panier = (...i) => ({ items: i, item_count: i.reduce((a, x) => a + x.quantity, 0), total_price: i.reduce((a, x) => a + x.line_price, 0) });

(async () => {
  const L = lire('layout/theme.liquid');
  const bout = (r) => (L.match(r) || [''])[0];
  const zone = (debut, fin) => L.slice(L.indexOf(debut) + debut.length, L.indexOf(fin)).replace(/\{%- endcapture -%\}[^{]*$/, '');
  const tiroir = `${zone('{%- capture cart_drawer_content -%}', '{%- capture quand -%}')}<hr>${zone('{%- capture cart_drawer_footer -%}', '{%- capture cart_drawer_header -%}')}`;
  const date = await rend(`{% render '${P}-livraison', mode: 'complet' %}`);
  const tete = await rend(`<header class="${P}-haut"><div data-header-nav-group style="display:flex;align-items:center;justify-content:space-between;padding:8px 16px;min-height:64px;max-width:1280px;margin:auto"><a class="${P}-logo">{% render '${P}-logo' %}</a>${bout(new RegExp(`<form class="${P}-demande"[\\s\\S]*?</form>`))}<span>Panier</span></div></header>${bout(new RegExp(`<a class="${P}-livre".*?</a>`)).replace(/\{\{.*?\}\}/, date.trim())}`);
  const F = 'node_modules/@fontsource/fira-sans/', base = `file://${process.cwd()}/`;
  const page = (h) => `<!doctype html><meta charset=utf8><meta name=viewport content="width=device-width"><script src="${base}node_modules/@tailwindcss/browser/dist/index.global.js"></script><style type="text/tailwindcss">@import "tailwindcss";@theme{--color-surface:#fff;--color-on-surface:#1a2140;--color-on-surface-secondary:#5a6070;--color-surface-secondary:#e9edf7;--color-border:#d0d5dc}</style><style>:root{--font-heading:'Fira Sans';--font-body:'Fira Sans'}body{font-family:var(--font-body)}[hidden]{display:none!important}</style><link rel=stylesheet href="${base}${F}400.css"><link rel=stylesheet href="${base}${F}700.css"><link rel=stylesheet href="file://${T}assets/${C.slug}.css">${tete}<main>${h.replace(/<script type="module".*?<\/script>/g, '')}</main><script type=module>${lire(`assets/${P}-boutique.js`)}</script>`;
  const fiche = lire('templates/product.liquid'), pan = lire('templates/cart.liquid');
  const vues = [
    ['accueil-tel', await rend(lire('templates/index.liquid')), 390], ['accueil-ordi', await rend(lire('templates/index.liquid')), 1440],
    ['fiche-tel', await rend(fiche), 390], ['fiche-unite-tel', await rend(fiche, 1), 390], ['fiche-ordi', await rend(fiche), 1440],
    ['panier-lot-tel', await rend(pan, 0, panier(ligne(0, 1))), 390], ['panier-unite-tel', await rend(pan, 0, panier(ligne(1, 1))), 390],
    ['panier-vide-tel', await rend(pan), 390], ['panier-ordi', await rend(pan, 0, panier(ligne(0, 2))), 1440],
    ['fenetre-panier-tel', `<div id="cart-drawer" style="padding:16px;background:#fff">${await rend(tiroir, 0, panier(ligne(0, 1)))}</div>`, 390],
  ];
  const b = await chromium.launch();
  let rate = 0;
  await Promise.all(vues.map(async ([n, h, w]) => {
    const html = `${O}${n}.html`;
    fs.writeFileSync(html, page(h));
    const q = await b.newPage({ viewport: { width: w, height: w < 500 ? 664 : 860 } });
    q.on('pageerror', (x) => { rate++; console.log('ERREUR', n, x.message); });
    await q.goto(`file://${html}`);
    await q.evaluate(async () => { document.querySelectorAll('img').forEach((i) => { i.loading = 'eager'; }); for (let y = 0; y < document.body.scrollHeight; y += 600) { scrollTo(0, y); await new Promise((r) => setTimeout(r, 50)); } scrollTo(0, 0); });
    await q.waitForTimeout(1200);
    await q.screenshot({ path: `${O}${n}-haut.png` });
    await q.screenshot({ path: `${O}${n}.png`, fullPage: true });
    const large = await q.evaluate(() => document.documentElement.scrollWidth - innerWidth);
    const reste = await q.evaluate(() => (document.body.innerText.match(/\{\{|\{%|\[À REMPLIR\]|undefined|NaN/g) || []).length);
    if (large > 0) rate++;
    console.log(large > 0 ? 'DÉBORDE' : 'ok', n, large > 0 ? `de ${large} px` : '', reste ? `(${reste} trous à remplir)` : '');
  }));
  await b.close();
  if (manque.size) console.log(`${manque.size} photos à créer :\n- ${[...manque].join('\n- ')}`);
  process.exit(rate ? 1 : 0);
})();
