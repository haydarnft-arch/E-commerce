// Vander : date de livraison au jour du client et bouton « Ajouter » de « Complète ton look ».

const JOURS = ['dimanche', 'lundi', 'mardi', 'mercredi', 'jeudi', 'vendredi', 'samedi'];
const MOIS = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août',
  'septembre', 'octobre', 'novembre', 'décembre'];
const FIXES = ['01-01', '05-01', '05-08', '07-14', '08-15', '11-01', '11-11', '12-25'];

function paques(annee) {
  const a = annee % 19, b = Math.floor(annee / 100), c = annee % 100;
  const d = Math.floor(b / 4), e = b % 4, f = Math.floor((b + 8) / 25);
  const g = Math.floor((b - f + 1) / 3), h = (19 * a + b - d - g + 15) % 30;
  const i = Math.floor(c / 4), k = c % 4, l = (32 + 2 * e + 2 * i - h - k) % 7;
  const m = Math.floor((a + 11 * h + 22 * l) / 451);
  const mois = Math.floor((h + l - 7 * m + 114) / 31), jour = ((h + l - 7 * m + 114) % 31) + 1;
  return new Date(annee, mois - 1, jour);
}

const deux = (n) => String(n).padStart(2, '0');
const cle = (d) => `${deux(d.getMonth() + 1)}-${deux(d.getDate())}`;

function estFerie(d) {
  if (FIXES.includes(cle(d))) return true;
  const p = paques(d.getFullYear());
  return [1, 39, 50].some((n) => {
    const x = new Date(p);
    x.setDate(p.getDate() + n);
    return x.toDateString() === d.toDateString();
  });
}

function joursOuvres(depart, n) {
  const d = new Date(depart);
  let compte = 0;
  while (compte < n) {
    d.setDate(d.getDate() + 1);
    const j = d.getDay();
    if (j === 0) continue;
    if (j === 6) continue;
    if (estFerie(d)) continue;
    compte += 1;
  }
  return d;
}

const texte = (d) => `${JOURS[d.getDay()]} ${d.getDate()} ${MOIS[d.getMonth()]}`;

const AUJOURDHUI = new Date();
const DU = texte(joursOuvres(AUJOURDHUI, 10));
const AU = texte(joursOuvres(AUJOURDHUI, 15));

function majLivraison(racine = document) {
  const du = DU;
  const au = AU;
  racine.querySelectorAll('[data-vander-livraison]').forEach((el) => {
    const a = el.querySelector('[data-du]');
    const b = el.querySelector('[data-au]');
    if (a && a.textContent !== du) a.textContent = du;
    if (b && b.textContent !== au) b.textContent = au;
  });
}

majLivraison();
// Le panier se redessine après chaque ajout : on remet la date du jour du client.
new MutationObserver(() => majLivraison()).observe(document.body, { childList: true, subtree: true });

class VanderLook extends HTMLElement {
  connectedCallback() {
    const bouton = this.querySelector('.vander-look__ajouter');
    if (!bouton) return;
    if (bouton.dataset.pret) return;
    bouton.dataset.pret = '1';
    bouton.addEventListener('click', () => this.ajouter(bouton));
  }

  async ajouter(bouton) {
    const choix = this.querySelector('.vander-look__taille');
    const id = Number(choix?.value);
    if (!id) return;
    bouton.disabled = true;
    bouton.textContent = 'Ajout…';
    const racine = window.Shopify?.routes?.root ?? '/';
    try {
      const reponse = await fetch(`${racine}cart/add.js`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify({ items: [{ id, quantity: 1 }] }),
      });
      if (!reponse.ok) throw new Error('ajout refusé');
    } catch (e) {
      window.location.href = `${racine}cart`;
      return;
    }

    // Prévient le thème pour qu'il redessine le panier sans recharger la page.
    let prevenu = false;
    try {
      const { CartLinesUpdateEvent } = await import('@shopify/events');
      const attente = CartLinesUpdateEvent.createPromise();
      document.dispatchEvent(new CartLinesUpdateEvent({
        action: 'add',
        context: 'product',
        lines: [{ merchandiseId: String(id), quantity: 1 }],
        promise: attente.promise,
      }));
      const panier = await (await fetch(`${racine}cart.js`)).json();
      attente.resolve({
        cart: CartLinesUpdateEvent.createCartFromAjaxResponse(panier),
        detail: { items: panier.items, source: 'vander-look', itemCount: 1 },
      });
      prevenu = true;
    } catch (e) {
      prevenu = false;
    }
    // Si le panier ne s'est pas redessiné, on recharge simplement la page.
    setTimeout(() => {
      if (this.isConnected) window.location.reload();
    }, prevenu ? 3000 : 0);
  }
}

// Remplace la ligne « Sans le haut » par la même taille « Avec le haut ».
class VanderHaut extends HTMLElement {
  connectedCallback() {
    const bouton = this.querySelector('button');
    if (!bouton || bouton.dataset.pret) return;
    bouton.dataset.pret = '1';
    bouton.addEventListener('click', () => this.changer(bouton));
  }

  async changer(bouton) {
    bouton.disabled = true;
    bouton.textContent = 'Ajout…';
    const racine = window.Shopify?.routes?.root ?? '/';
    const id = Number(this.dataset.variante);
    const quantity = Number(this.dataset.quantite) || 1;
    const envoyer = async (route, corps) => {
      const r = await fetch(`${racine}cart/${route}.js`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify(corps),
      });
      if (!r.ok) throw new Error(route);
    };
    try {
      await envoyer('add', { items: [{ id, quantity }] });
      await envoyer('change', { id: this.dataset.ligne, quantity: 0 });
      const { CartLinesUpdateEvent } = await import('@shopify/events');
      const attente = CartLinesUpdateEvent.createPromise();
      document.dispatchEvent(new CartLinesUpdateEvent({
        action: 'add', context: 'product', lines: [{ merchandiseId: String(id), quantity }], promise: attente.promise,
      }));
      const panier = await (await fetch(`${racine}cart.js`)).json();
      attente.resolve({
        cart: CartLinesUpdateEvent.createCartFromAjaxResponse(panier),
        detail: { items: panier.items, source: 'vander-haut', itemCount: quantity },
      });
      setTimeout(() => { if (this.isConnected) window.location.reload(); }, 3000);
    } catch (e) {
      window.location.href = `${racine}cart`;
    }
  }
}
if (!customElements.get('vander-haut')) customElements.define('vander-haut', VanderHaut);

if (!customElements.get('vander-look')) customElements.define('vander-look', VanderLook);

// Guide des tailles : le lien ouvre la fenêtre, un clic à côté la ferme.
document.addEventListener('click', (e) => {
  const lien = e.target.closest('[data-vander-fenetre]');
  if (lien) {
    document.getElementById(lien.dataset.vanderFenetre)?.showModal();
    return;
  }
  if (e.target instanceof HTMLDialogElement && e.target.classList.contains('vander-tailles__fenetre')) {
    e.target.close();
  }
});
