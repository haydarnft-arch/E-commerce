// PageLune : la lampe qu'on touche, les photos, le bouton qui suit, le passage au duo dans le panier.
const calme = matchMedia('(prefers-reduced-motion: reduce)');

// La lampe : toute la section s'éclaire avec elle.
document.querySelectorAll('[data-nuit]').forEach((n) => {
  const e = { on: false, teinte: 'chaude', force: 1 };
  const dit = n.querySelector('[data-dit]');
  const lampes = n.querySelectorAll('[data-lampe]');
  const peint = () => {
    const f = e.on ? e.force : 0;
    n.toggleAttribute('data-allumee', e.on);
    n.style.setProperty('--chaud', e.teinte === 'froide' ? 0 : f);
    n.style.setProperty('--froid', e.teinte === 'chaude' ? 0 : e.teinte === 'froide' ? f : f * 0.5);
    n.style.setProperty('--ombre', 0.5 * (1 - f));
    lampes.forEach((l) => l.setAttribute('aria-pressed', String(e.on)));
    n.querySelectorAll('[data-teinte]').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.teinte === e.teinte)));
  };
  let touche = false;
  lampes.forEach((l) => l.addEventListener('click', () => {
    touche = true;
    e.on = !e.on;
    peint();
    if (dit) dit.textContent = e.on ? 'Lampes allumées' : 'Lampes éteintes';
  }));
  n.querySelectorAll('[data-teinte]').forEach((b) => b.addEventListener('click', () => {
    touche = true;
    e.on = true;
    e.teinte = b.dataset.teinte;
    peint();
    if (dit) dit.textContent = `Lumière : ${b.textContent.trim().toLowerCase()}`;
  }));
  n.querySelector('[data-force]')?.addEventListener('input', (x) => {
    touche = true;
    e.on = true;
    e.force = x.target.value / 100;
    peint();
  });
  peint();
  // Si personne n'y touche, elle s'allume seule : on ne laisse jamais la page dans le noir.
  const attente = calme.matches ? 0 : Number(n.dataset.nuit) || 900;
  const o = new IntersectionObserver((es) => {
    if (!es.some((x) => x.isIntersecting)) return;
    o.disconnect();
    setTimeout(() => { if (!touche) { e.on = true; peint(); } }, attente);
  }, { threshold: 0.45 });
  o.observe(n.querySelector('.pl-scene'));
});

// Les photos de la fiche.
const vues = document.querySelector('[data-vues]');
if (vues) {
  const b = [...document.querySelectorAll('[data-aller]')];
  b.forEach((x) => x.addEventListener('click', () => vues.scrollTo({ left: x.dataset.aller * vues.clientWidth, behavior: calme.matches ? 'auto' : 'smooth' })));
  vues.addEventListener('scroll', () => {
    const i = Math.round(vues.scrollLeft / vues.clientWidth);
    b.forEach((x, k) => x.setAttribute('aria-current', String(k === i)));
  }, { passive: true });
}

// Le bouton qui suit, sauf quand un autre bouton d'achat est déjà à l'écran.
const suit = document.querySelector('.pl-suit');
if (suit) {
  const vus = new Set();
  const o = new IntersectionObserver((es) => {
    es.forEach((e) => (e.isIntersecting ? vus.add(e.target) : vus.delete(e.target)));
    suit.classList.toggle('la', !vus.size);
    suit.inert = !!vus.size;
  });
  document.querySelectorAll('.pl-achat-zone, .pl-pied').forEach((z) => o.observe(z));
  suit.querySelector('button')?.addEventListener('click', () => document.querySelector('[data-product-form] [name=add]')?.click());
  document.addEventListener('change', (e) => {
    const r = e.target.closest?.('input[name=Formule]');
    if (!r) return;
    suit.querySelector('[data-suit-nom]').textContent = r.dataset.nom;
    suit.querySelector('button').textContent = r.dataset.bouton;
  });
}

// Panier : on ajoute d'abord le duo, on retire ensuite les unités. Le panier n'est jamais vidé.
document.addEventListener('click', async (e) => {
  const b = e.target.closest?.('[data-mieux]');
  if (!b || b.disabled) return;
  const racine = window.Shopify?.routes?.root || '/';
  const envoie = (ou, corps) => fetch(`${racine}cart/${ou}.js`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(corps) });
  const rate = b.parentElement.querySelector('.pl-rate');
  b.disabled = true;
  rate.hidden = true;
  try {
    const r = await envoie('add', { items: [{ id: Number(b.dataset.mieux), quantity: 1 }] });
    if (!r.ok) throw new Error('ajout');
  } catch {
    b.disabled = false;
    rate.hidden = false;
    return;
  }
  const retire = await envoie('update', { updates: { [b.dataset.retire]: 0 } }).catch(() => null);
  if (!retire?.ok) {
    rate.textContent = 'Le duo est ajouté. Retire maintenant la lampe seule de ton panier.';
    rate.hidden = false;
    return;
  }
  location.assign(`${racine}cart`);
});
