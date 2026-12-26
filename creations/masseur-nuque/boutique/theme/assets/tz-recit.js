// TurtleZen, le récit : le défilement ouvre la coque, détend le mot et fait marcher la tortue.
// Sans JavaScript ou avec « réduire les animations », tout reste lisible, posé l'un sous l'autre.
const calme = matchMedia('(prefers-reduced-motion: reduce)');
const borne = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const entre = (p, a, b) => borne((p - a) / (b - a));
const doux = (t) => t * t * (3 - 2 * t);

const scenes = {
  ouvre(el) {
    const vues = [...el.querySelectorAll('[data-vue]')];
    const dits = [...el.querySelectorAll('[data-dit]')];
    const debuts = [0, 0.38, 0.68];
    return (p) => {
      el.style.setProperty('--o', doux(entre(p, 0, 0.2)).toFixed(4));
      el.classList.toggle('chaud', p > 0.66);
      vues.forEach((v, i) => {
        const e = i ? doux(entre(p, debuts[i] - 0.06, debuts[i] + 0.06)) : 1;
        v.style.clipPath = i ? `ellipse(${e * 95}% ${e * 95}% at ${i === 1 ? '18% 62%' : '55% 48%'})` : '';
        v.style.transform = `scale(${1.14 - 0.12 * entre(p, debuts[i] - 0.06, debuts[i] + 0.34)})`;
      });
      dits.forEach((d, i) => {
        const entree = i ? doux(entre(p, debuts[i] - 0.01, debuts[i] + 0.06)) : 1;
        const sortie = i < 2 ? doux(entre(p, debuts[i + 1] - 0.07, debuts[i + 1])) : 0;
        d.style.opacity = entree * (1 - sortie);
        d.style.transform = `translateY(${(1 - entree) * 40 - sortie * 40}px)`;
      });
    };
  },

  mot(el) {
    const lettres = [...el.querySelectorAll('i')];
    const de = el.querySelector('.de');
    lettres.forEach((l) =>
      l.addEventListener('pointerdown', () =>
        l.animate([{ scale: '1 1' }, { scale: '1.22 .7' }, { scale: '.92 1.1' }, { scale: '1 1' }], { duration: 620, easing: 'ease-out' })
      )
    );
    return (p) => {
      const q = doux(entre(p, 0.3, 0.72));
      const presse = Math.pow(Math.sin(entre(p, 0.06, 0.72) * Math.PI * 3), 2);
      el.style.setProperty('--presse', presse.toFixed(4));
      el.style.setProperty('--q', q.toFixed(4));
      de.style.transform = `translateY(${(1 - q) * -60}%) scale(${0.5 + 0.5 * q})`;
      de.style.opacity = entre(q, 0.15, 0.7);
      lettres.forEach((l, i) => {
        if (i < 2) return;
        const s = i % 2 ? 1 : -1;
        const r = 1 - q;
        l.style.transform = `translateY(${s * 6 * r}%) rotate(${s * 11 * r}deg) scale(${1 - 0.26 * r - 0.1 * presse * r}, ${1 + 0.16 * r - 0.16 * presse})`;
      });
    };
  },

  soir(el) {
    const tortue = el.querySelector('[data-marcheuse]');
    const zone = el.querySelector('[data-pas]');
    const main = tortue.querySelector('img');
    let points = [], larg = 0, haut = 0;
    const tracer = () => {
      if (el.offsetWidth === larg && el.offsetHeight === haut) return;
      larg = el.offsetWidth;
      haut = el.offsetHeight;
      const t = tortue.offsetWidth;
      const milieu = larg / 2;
      const ecart = Math.min(larg / 2 - t * 0.56, 470);
      // La tortue passe toujours du côté libre de chaque heure.
      const arrets = [...el.querySelectorAll('li')].map((li, i) => ({ x: milieu + (i % 2 ? -1 : 1) * ecart, y: li.offsetTop + li.offsetHeight / 2 + li.offsetParent.offsetTop * (li.offsetParent !== el) }));
      const suite = [{ x: milieu - ecart * 0.2, y: arrets[0].y - haut * 0.12 }, ...arrets];
      points = [];
      for (let i = 0; i < suite.length - 1; i++) {
        const a = suite[i], b = suite[i + 1];
        for (let k = 0; k < 40; k++) {
          const u = k / 40;
          points.push({ x: a.x + (b.x - a.x) * doux(entre(u, 0.2, 0.85)), y: a.y + (b.y - a.y) * u });
        }
      }
      points.push(suite.at(-1));
      zone.innerHTML = points
        .filter((_, i) => i % 4 === 2)
        .map((pt, i) => {
          const n = i * 4 + 2;
          const v = points[Math.min(n + 1, points.length - 1)];
          const angle = Math.atan2(v.y - pt.y, v.x - pt.x);
          const cote = i % 2 ? 1 : -1;
          return `<svg viewBox="0 0 24 24" data-n="${n}" style="left:${pt.x - Math.sin(angle) * 15 * cote}px;top:${pt.y + Math.cos(angle) * 15 * cote}px;rotate:${angle + Math.PI / 2}rad"><ellipse cx="12" cy="15" rx="6" ry="6.5"/><circle cx="4" cy="8" r="2.3"/><circle cx="9" cy="4.5" r="2.4"/><circle cx="15" cy="4.5" r="2.4"/><circle cx="20" cy="8" r="2.3"/></svg>`;
        })
        .join('');
    };
    let sens = 1;
    const place = () => {
      tracer();
      // Elle reste à hauteur des yeux : on cherche le point du chemin au milieu de l'écran.
      const cible = innerHeight * 0.56 - el.getBoundingClientRect().top;
      let n = points.findIndex((pt) => pt.y >= cible);
      if (n < 0) n = points.length - 1;
      const a = points[Math.max(n - 1, 0)], b = points[n];
      const u = b.y > a.y ? borne((cible - a.y) / (b.y - a.y)) : 0;
      const x = a.x + (b.x - a.x) * u, y = a.y + (b.y - a.y) * u;
      if (Math.abs(b.x - a.x) > 0.6) sens = b.x < a.x ? 1 : -1;
      const pas = Math.sin(y / 26);
      tortue.style.transform = `translate(${x}px, ${y}px) translate(-50%, -50%) scaleX(${sens}) rotate(${pas * 5}deg)`;
      main.style.transform = `rotate(${pas * 12}deg)`;
      zone.querySelectorAll('svg').forEach((s) => s.classList.toggle('vu', +s.dataset.n < n - 5));
    };
    return place;
  },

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

  // Les deux tortues se tapent dans la main quand elles arrivent à l'écran.
  const paire = document.querySelector('button.tz-paire');
  if (paire)
    new IntersectionObserver(([e], o) => {
      if (!e.isIntersecting) return;
      paire.classList.add('tape');
      o.disconnect();
    }, { threshold: 0.7 }).observe(paire);
}

// Le bouton d'achat suit la lecture, sauf quand un autre bouton d'achat est déjà à l'écran.
const suit = document.querySelector('.tz-suit');
if (suit) {
  const vus = new Set();
  const o = new IntersectionObserver((es) => {
    es.forEach((e) => (e.isIntersecting ? vus.add(e.target) : vus.delete(e.target)));
    suit.classList.toggle('la', !vus.size);
  });
  document.querySelectorAll('.tz-al-achat, .tz-duo-bas, .tz-adieu, .tz-pied').forEach((z) => o.observe(z));
}
