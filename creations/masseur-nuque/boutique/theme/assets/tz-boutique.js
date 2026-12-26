// TurtleZen : le bouton d'achat qui suit la lecture, et le passage au Duo dans le panier.
// Le bouton suit la lecture, sauf quand un autre bouton d'achat est déjà à l'écran.
const suit = document.querySelector('.tz-suit');
if (suit) {
  const vus = new Set();
  const o = new IntersectionObserver((es) => {
    es.forEach((e) => (e.isIntersecting ? vus.add(e.target) : vus.delete(e.target)));
    suit.classList.toggle('la', !vus.size);
  });
  document.querySelectorAll('.tz-accueil-achat, .tz-al-achat, .tz-offre-achat, .tz-adieu, .tz-achat-zone, .tz-pied').forEach((z) => o.observe(z));
  // Sur la fiche, il ajoute au panier la formule choisie.
  suit.querySelector('button')?.addEventListener('click', () => document.querySelector('.tz-achat-zone [name=add]')?.click());
}

// Panier : remplace les tortues à l'unité par le lot. On ajoute d'abord, on retire ensuite : le panier n'est jamais vidé.
document.addEventListener('click', async (e) => {
  const b = e.target.closest?.('[data-mieux]');
  if (!b || b.disabled) return;
  const racine = window.Shopify?.routes?.root || '/';
  const envoie = (ou, corps) => fetch(`${racine}cart/${ou}.js`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(corps) });
  const rate = b.parentElement.querySelector('.tz-mieux-rate');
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
  await envoie('update', { updates: { [b.dataset.retire]: 0 } }).catch(() => {});
  location.assign(`${racine}cart`);
});
