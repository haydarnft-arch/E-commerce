// TurtleZen, accueil : la tortue qui sort en bas de page et le bouton d'achat qui suit.
// Sans JavaScript ou avec « réduire les animations », tout reste lisible, posé l'un sous l'autre.
const calme = matchMedia('(prefers-reduced-motion: reduce)');
const borne = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const doux = (t) => t * t * (3 - 2 * t);

const scenes = {
  fin(el) {
    const t = el.querySelector('.tz-pointe');
    const main = t.querySelector('img');
    return () => {
      const p = borne((innerHeight - el.getBoundingClientRect().bottom + t.offsetHeight) / t.offsetHeight);
      t.style.setProperty('--m', doux(p).toFixed(4));
      main.style.transform = `rotate(${Math.sin(p * Math.PI * 3) * 14}deg)`;
    };
  },
};

if (!calme.matches) {
  const actives = new Map();
  let demande = 0;
  const peindre = () => {
    demande = 0;
    actives.forEach((jouer, el) => {
      const b = el.getBoundingClientRect();
      jouer(borne(-b.top / Math.max(1, b.height - innerHeight)));
    });
  };
  const demander = () => (demande ||= requestAnimationFrame(peindre));
  const pretes = new Map();
  const oeil = new IntersectionObserver(
    (es) => {
      es.forEach((e) => (e.isIntersecting ? actives.set(e.target, pretes.get(e.target)) : actives.delete(e.target)));
      demander();
    },
    { rootMargin: '20% 0px' }
  );
  document.querySelectorAll('[data-recit]').forEach((el) => {
    el.classList.add('anime');
    pretes.set(el, scenes[el.dataset.recit](el));
    oeil.observe(el);
  });
  addEventListener('scroll', demander, { passive: true });
  addEventListener('resize', demander);
}

// Le bouton d'achat suit la lecture, sauf quand un autre bouton d'achat est déjà à l'écran.
const suit = document.querySelector('.tz-suit');
if (suit) {
  const vus = new Set();
  const o = new IntersectionObserver((es) => {
    es.forEach((e) => (e.isIntersecting ? vus.add(e.target) : vus.delete(e.target)));
    suit.classList.toggle('la', !vus.size);
  });
  document.querySelectorAll('.tz-al-achat, .tz-duo, .tz-adieu, .tz-pied').forEach((z) => o.observe(z));
}
