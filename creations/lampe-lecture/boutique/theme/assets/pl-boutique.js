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
    n.parentElement.querySelectorAll('[data-texte]').forEach((t) => { t.hidden = t.dataset.texte !== e.teinte; });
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
  b.forEach((x) => x.addEventListener('click', () => {
    vues.scrollTo({ left: x.dataset.aller * vues.clientWidth, behavior: 'instant' });
    if (!x.closest('.pl-vignettes')) vues.scrollIntoView({ block: 'center' });
  }));
  vues.addEventListener('scroll', () => {
    const i = Math.round(vues.scrollLeft / vues.clientWidth);
    vues.parentElement.toggleAttribute('data-suite', i > 0);
    document.querySelectorAll('.pl-vignettes [data-aller]').forEach((x) => x.setAttribute('aria-current', String(Number(x.dataset.aller) === i)));
  }, { passive: true });
}

// La vidéo de la galerie : sans son, elle joue seulement quand on la voit.
document.querySelectorAll('.pl-film video').forEach((v) => {
  v.muted = true;
  document.querySelectorAll('[data-film]').forEach((x) => x.addEventListener('click', () => v.play().catch(() => {})));
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  let stop = false;
  let moi = false;
  v.addEventListener('pause', () => { if (!moi) stop = true; moi = false; });
  v.addEventListener('play', () => { stop = false; });
  new IntersectionObserver((es) => {
    const vue = es[es.length - 1].isIntersecting;
    if (vue && !stop) v.play().catch(() => {});
    else if (!vue && !v.paused) { moi = true; v.pause(); }
  }, { threshold: 0.6 }).observe(v);
});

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
    suit.querySelector('[data-suit-sous]').textContent = r.dataset.sous;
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
    rate.textContent = 'Le duo est ajouté. Retirez maintenant la lampe seule de votre panier.';
    rate.hidden = false;
    return;
  }
  location.assign(`${racine}cart`);
});

// Depuis la photo : on descend jusqu'à la lampe et elle s'allume dans la teinte choisie.
document.querySelectorAll('[data-montre]').forEach((b) => b.addEventListener('click', () => {
  document.querySelector('.pl-essaie')?.scrollIntoView({ block: 'center' });
  document.querySelector(`.pl-essaie [data-teinte="${b.dataset.montre}"]`)?.click();
}));

// Une question touchée s'ouvre.
const ouvre = (d) => {
  if (!d) return;
  d.open = true;
  d.scrollIntoView({ block: 'center' });
  d.querySelector('summary').focus({ preventScroll: true });
};
document.querySelectorAll('a[href^="#q-"]').forEach((a) => a.addEventListener('click', (e) => {
  e.preventDefault();
  ouvre(document.querySelector(a.hash));
}));

// Le champ « Posez une question » cherche la réponse dans la page.
const demande = document.querySelector('[data-demande]');
if (demande) {
  const net = (t) => t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');
  const vides = new Set('les des une est elle que qui quoi pour dans avec sur est-ce quel quelle quelles comment combien peut lampe lampes'.split(' '));
  const sens = { rechargeable: 'alimente', batterie: 'alimente', usb: 'alimente', recharge: 'alimente', charge: 'alimente', autonomie: 'alimente', pile: 'alimente', piles: 'alimente', lourde: 'legere', poids: 'legere', delai: 'livraison', recevoir: 'livraison', arrive: 'livraison', rembourse: 'retour', couleur: 'teinte', conjoint: 'gener', dort: 'gener', casse: 'defaut' };
  const dit = demande.querySelector('[role=status]');
  const reponses = document.querySelectorAll('.pl-plis-a > details, .richtext details');
  const cherche = () => {
    const mots = net(demande.q.value).split(/[^a-z0-9]+/).filter((m) => m.length > 2 && !vides.has(m)).flatMap((m) => [m, ...(sens[m] || '').split(' ')]).filter(Boolean).map((m) => m.slice(0, 6));
    let mieux = null;
    let max = 0;
    reponses.forEach((d) => {
      const titre = net(d.querySelector('summary').textContent);
      const texte = net(d.textContent);
      const n = mots.reduce((s, m) => s + (titre.includes(m) ? 3 : texte.includes(m) ? 1 : 0), 0);
      if (n > max) { max = n; mieux = d; }
    });
    dit.hidden = !!mieux;
    if (mieux) ouvre(mieux);
    else dit.innerHTML = 'Pas de réponse ici. <a href="/pages/pagelune-contact">Écrivez-nous</a>, on vous répond.';
  };
  // Sur une page sans questions, le formulaire part vers la page Questions, qui cherche en arrivant.
  demande.addEventListener('submit', (e) => { if (reponses.length) { e.preventDefault(); cherche(); } });
  const deja = new URLSearchParams(location.search).get('q');
  if (deja && reponses.length) { demande.q.value = deja; cherche(); }
}

// Envoyer le lien de la page.
document.querySelectorAll('[data-partage]').forEach((b) => b.addEventListener('click', async () => {
  const lien = { title: document.title, url: location.href };
  try {
    if (navigator.share) return await navigator.share(lien);
    await navigator.clipboard.writeText(lien.url);
    if (b.textContent.trim()) b.textContent = 'Lien copié';
    b.setAttribute('aria-label', 'Lien copié');
  } catch { /* partage annulé */ }
}));

// Les onglets suivent la lecture.
const onglets = [...document.querySelectorAll('.pl-onglets a:not(.haut)')];
if (onglets.length) {
  const suis = () => {
    const ici = onglets.filter((a) => document.querySelector(a.hash).getBoundingClientRect().top < innerHeight * 0.4).pop() || onglets[0];
    onglets.forEach((a) => (a === ici ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current')));
  };
  addEventListener('scroll', suis, { passive: true });
  suis();
}

// Les bannières de l'accueil passent seules, tant que personne n'y touche.
const ban = document.querySelector('[data-bannieres]');
if (ban && !calme.matches) {
  const tour = setInterval(() => {
    if (document.hidden || ban.matches(':hover')) return;
    const i = Math.round(ban.scrollLeft / ban.clientWidth) + 1;
    ban.scrollTo({ left: (i % ban.children.length) * ban.clientWidth, behavior: 'smooth' });
  }, 5500);
  ['pointerdown', 'wheel', 'focusin', 'touchstart'].forEach((t) => ban.addEventListener(t, () => clearInterval(tour), { passive: true, once: true }));
}

// Essayer dans le noir : on tire le cordon, la grande lumière s'éteint, la page reste éclairée.
const noir = document.getElementById('noir');
if (noir) {
  const cordon = noir.querySelector('[data-cordon]');
  const teinte = (t) => {
    noir.dataset.teinteNoir = t;
    noir.querySelectorAll('[data-t]').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.t === t)));
  };
  const phase = (p) => {
    noir.dataset.phase = p;
    delete noir.dataset.regle;
    cordon.setAttribute('aria-pressed', String(p === 'nuit'));
    noir.querySelectorAll('[data-quand]').forEach((x) => { x.inert = x.dataset.quand !== p; });
  };
  const ouvreNoir = (t) => { phase('jour'); teinte(t); noir.showModal(); };
  const bascule = () => {
    phase(noir.dataset.phase === 'jour' ? 'nuit' : 'jour');
    noir.querySelector('[data-dit-noir]').textContent = noir.dataset.phase === 'nuit' ? "La grande lumière est éteinte. Vous lisez, l'autre dort." : 'La grande lumière est allumée.';
  };
  document.querySelectorAll('[data-noir]').forEach((b) => b.addEventListener('click', () => ouvreNoir(b.dataset.noir)));
  if (location.hash === '#noir') ouvreNoir('chaude');
  let y = null;
  cordon.addEventListener('pointerdown', (e) => { y = e.clientY; cordon.setPointerCapture(e.pointerId); cordon.dataset.tenu = ''; });
  cordon.addEventListener('pointermove', (e) => { if (y !== null) cordon.style.setProperty('--tire', Math.max(0, Math.min(70, e.clientY - y))); });
  ['pointerup', 'pointercancel'].forEach((t) => cordon.addEventListener(t, () => { y = null; delete cordon.dataset.tenu; cordon.style.setProperty('--tire', 0); }));
  cordon.addEventListener('click', bascule);
  noir.querySelector('[data-eteint]').addEventListener('click', () => { bascule(); cordon.focus({ preventScroll: true }); });
  noir.querySelectorAll('[data-t]').forEach((b) => b.addEventListener('click', () => teinte(b.dataset.t)));
  noir.querySelector('[data-f]').addEventListener('input', (e) => { noir.dataset.regle = ''; noir.style.setProperty('--f', e.target.value / 100); });
  noir.querySelector('[data-fermer]').addEventListener('click', () => noir.close());
}

// Le pacte du lit partagé : la carte se dessine ici, aucun prénom n'est envoyé.
const pacte = document.querySelector('[data-pacte]');
if (pacte) {
  const toile = pacte.querySelector('canvas');
  const c = toile.getContext('2d');
  const [lit, dort] = pacte.querySelectorAll('input');
  const police = getComputedStyle(document.body).fontFamily;
  const nom = (i) => i.value.trim() || i.placeholder;
  const ecrit = (texte, x, yy, taille, gras, large, main) => {
    let t = taille;
    do { c.font = `${gras} ${t}px ${main || police}`; t -= 2; } while (c.measureText(texte).width > large && t > 20);
    c.fillText(texte, x, yy);
  };
  const dessine = () => {
    const a = nom(lit);
    const b = nom(dort);
    c.fillStyle = '#23305C'; c.fillRect(0, 0, 1080, 1350);
    c.fillStyle = '#fff'; c.beginPath(); c.roundRect(60, 60, 960, 1230, 24); c.fill();
    c.fillStyle = '#FFD42E'; c.beginPath(); c.arc(890, 190, 62, 0, 7); c.fill();
    c.fillStyle = '#fff'; c.beginPath(); c.arc(862, 172, 56, 0, 7); c.fill();
    c.fillStyle = '#1A2140'; c.textAlign = 'left';
    ecrit('Le pacte', 130, 210, 92, 700, 620);
    ecrit('du lit partagé', 130, 310, 92, 700, 820);
    [[`${a} n'allume plus`, 'la grande lumière.'], [`${b} ne dit plus`, '« Tu éteins ? »'], ['« Encore une page » veut dire', 'une page. Environ.']].forEach((l, i) => {
      const yy = 440 + i * 190;
      c.fillStyle = '#FFD42E'; c.beginPath(); c.arc(156, yy - 14, 26, 0, 7); c.fill();
      c.fillStyle = '#1A2140'; c.textAlign = 'center'; ecrit(String(i + 1), 156, yy + 1, 36, 700, 50);
      c.textAlign = 'left'; ecrit(l[0], 220, yy, 48, 700, 730); ecrit(l[1], 220, yy + 62, 48, 400, 730);
    });
    c.fillStyle = '#5a6070'; ecrit(`Fait au lit, le ${new Date().toLocaleDateString('fr-FR', { day: 'numeric', month: 'long', year: 'numeric' })}`, 130, 1010, 34, 400, 800);
    c.fillStyle = '#23305C';
    const main = '"Snell Roundhand","Segoe Script","Dancing Script",cursive';
    ecrit(a, 130, 1120, 76, 400, 370, main); ecrit(b, 570, 1120, 76, 400, 370, main);
    c.fillRect(130, 1145, 370, 3); c.fillRect(570, 1145, 370, 3);
    c.fillStyle = '#5a6070'; ecrit('lit', 130, 1190, 30, 400, 300); ecrit('dort', 570, 1190, 30, 400, 300);
    c.fillStyle = '#23305C'; ecrit('PageLune', 130, 1254, 36, 700, 300);
    toile.setAttribute('aria-label', `Le pacte du lit partagé. ${a} n'allume plus la grande lumière. ${b} ne dit plus « Tu éteins ? ». « Encore une page » veut dire une page, environ.`);
  };
  dessine();
  document.fonts?.ready.then(dessine);
  pacte.addEventListener('input', dessine);
  pacte.querySelector('[data-garder]').addEventListener('click', () => toile.toBlob(async (blob) => {
    const f = new File([blob], 'pacte-du-lit-partage.png', { type: 'image/png' });
    try {
      if (matchMedia('(pointer: coarse)').matches && navigator.canShare?.({ files: [f] })) await navigator.share({ files: [f] });
      else {
        const l = document.createElement('a');
        l.href = URL.createObjectURL(blob);
        l.download = f.name;
        l.click();
        setTimeout(() => URL.revokeObjectURL(l.href), 4000);
      }
    } catch { return; }
    pacte.querySelector('[data-apres]').hidden = false;
  }));
}
