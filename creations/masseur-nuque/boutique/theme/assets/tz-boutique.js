// TurtleZen : le temps qui reste avant la vraie fin de l'offre, et les boutons d'achat qui suivent la lecture.
const comptes = () => document.querySelectorAll('[data-fin]');
const deux = (n) => String(n).padStart(2, '0');
const battre = () => {
  const la = comptes();
  la.forEach((c) => {
    const r = Math.floor(c.dataset.fin - Date.now() / 1000);
    if (r <= 0) return void (c.textContent = 'offre terminée');
    const j = Math.floor(r / 86400);
    const texte = `${j ? `${j} j ` : ''}${deux(Math.floor(r / 3600) % 24)} h ${deux(Math.floor(r / 60) % 60)} min ${deux(r % 60)} s`;
    if (c.textContent !== texte) c.textContent = texte;
  });
  return la.length;
};
if (battre()) setInterval(battre, 1000);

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
