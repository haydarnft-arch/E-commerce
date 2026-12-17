// Vander : le portant. Les pièces pendent sur une barre courbe et tournent comme un carrousel ;
// « Retourner » fait descendre l'autre face comme un rideau ; la pièce du milieu ouvre sa fiche
// produit ; « Choisir ma taille » ouvre une fenêtre (toutes les photos, taille, ajout au panier
// sans quitter la page).

const ANGLE = 64; // rotation des pièces de côté, en degrés
const ECHELLES = [1, 0.84, 0.74, 0.66, 0.6, 0.56, 0.52, 0.5];
const EASE = 'cubic-bezier(0.32, 0.72, 0, 1)';
const mod = (a, n) => ((a % n) + n) % n;
const reduit = () => window.matchMedia('(prefers-reduced-motion: reduce)').matches;

function cache(texte) {
  const s = document.createElement('span');
  s.className = 'visually-hidden';
  s.textContent = texte;
  return s;
}

class VanderPortant extends HTMLElement {
  connectedCallback() {
    if (this.pret) return;
    this.scene = this.querySelector('.vp__scene');
    this.mesure = this.querySelector('.vp__mesure');
    this.pieces = [...this.querySelectorAll('.vp__piece')];
    this.n = this.pieces.length;
    if (!this.scene || !this.n) return;
    this.pret = true;

    this.donnees = this.pieces.map((li) => {
      try {
        return JSON.parse(li.querySelector('[data-vp-donnees]').textContent);
      } catch (e) {
        return { titre: '', url: '#', prix: '', tailles: [] };
      }
    });
    this.ratios = this.pieces.map((li) => parseFloat(li.style.getPropertyValue('--ratio')) || 0.65);
    this.echelles = this.pieces.map((li) => parseFloat(li.style.getPropertyValue('--echelle')) || 1);
    this.faces = this.pieces.map(() => 'a');
    this.decalages = this.pieces.map(() => null);
    this.actif = Math.min(Math.max(Number(this.dataset.depart) || 0, 0), this.n - 1);
    this.touche = false;
    this.glisse = false;
    this.ouverte = -1;
    this.photo = 0;
    this.fenetre = this.querySelector('.vp-fenetre');

    this.lier();
    this.disposer(false);
    this.majInfos(false);

    this.ro = new ResizeObserver(() => this.disposer(false));
    this.ro.observe(this.scene);
    this.observer();
  }

  disconnectedCallback() {
    this.ro?.disconnect();
    this.io?.disconnect();
    this.prechargeur?.disconnect();
    clearTimeout(this.minuteur);
    if (this.fenetre?.open) this.fenetre.close();
  }

  q(selecteur) {
    return this.querySelector(selecteur);
  }

  lier() {
    this.q('[data-vp-avant]')?.addEventListener('click', () => this.agir(() => this.aller(this.actif - 1)));
    this.q('[data-vp-apres]')?.addEventListener('click', () => this.agir(() => this.aller(this.actif + 1)));
    this.q('[data-vp-retourner]')?.addEventListener('click', () => this.agir(() => this.retourner(this.actif)));
    this.q('[data-vp-ouvrir]')?.addEventListener('click', () => this.agir(() => this.ouvrir()));

    this.pieces.forEach((li, i) => {
      // La pièce du milieu est un lien vers sa fiche ; une pièce de côté vient au milieu.
      li.querySelector('.vp__accroche')?.addEventListener('click', (e) => {
        if (this.glisse || i !== this.actif) e.preventDefault();
        if (this.glisse) return;
        this.agir(() => {
          if (i !== this.actif) this.aller(i);
        });
      });
    });

    this.scene.addEventListener('keydown', (e) => {
      if (e.key !== 'ArrowLeft' && e.key !== 'ArrowRight') return;
      e.preventDefault();
      this.agir(() => this.aller(this.actif + (e.key === 'ArrowRight' ? 1 : -1)));
      this.pieces[this.actif].querySelector('.vp__accroche')?.focus({ preventScroll: true });
    });

    this.scene.addEventListener('pointerdown', (e) => this.debutGlisse(e));

    // Éditeur de thème : choisir un bloc amène sa pièce au milieu.
    this.addEventListener('shopify:block:select', (e) => {
      const i = this.pieces.indexOf(e.target.closest?.('.vp__piece'));
      if (i >= 0) this.aller(i);
    });

    const f = this.fenetre;
    if (!f) return;
    f.querySelector('[data-vp-fermer]')?.addEventListener('click', () => f.close());
    f.addEventListener('click', (e) => {
      if (e.target === f) f.close();
    });
    f.addEventListener('close', () => {
      document.documentElement.style.removeProperty('overflow');
      this.ouverte = -1;
    });
    f.querySelector('[data-vp-f-ajouter]')?.addEventListener('click', () => this.ajouter());

    // La galerie de photos : flèches, glisser du doigt, et les points suivent.
    f.querySelector('[data-vp-g-avant]')?.addEventListener('click', () => this.allerPhoto(this.photo - 1));
    f.querySelector('[data-vp-g-apres]')?.addEventListener('click', () => this.allerPhoto(this.photo + 1));
    f.querySelector('[data-vp-g-liste]')?.addEventListener(
      'scroll',
      () => {
        if (this.imagePhoto) return;
        this.imagePhoto = requestAnimationFrame(() => {
          this.imagePhoto = 0;
          this.majPhoto();
        });
      },
      { passive: true }
    );
  }

  agir(action) {
    this.touche = true;
    clearTimeout(this.minuteur);
    action();
  }

  // Glisser du doigt ou de la souris : un geste = une à trois pièces.
  debutGlisse(e) {
    if (e.button !== 0) return;
    const x0 = e.clientX;
    const y0 = e.clientY;
    this.glisse = false;
    const bouge = (ev) => {
      const dx = ev.clientX - x0;
      if (!this.glisse && Math.abs(dx) > 12 && Math.abs(dx) > Math.abs(ev.clientY - y0)) this.glisse = true;
    };
    const fin = (ev) => {
      window.removeEventListener('pointermove', bouge);
      window.removeEventListener('pointerup', fin);
      window.removeEventListener('pointercancel', fin);
      if (this.glisse && ev.type === 'pointerup') {
        const dx = ev.clientX - x0;
        const pas = Math.max(1, Math.min(3, Math.round(Math.abs(dx) / 150)));
        this.agir(() => this.aller(this.actif + (dx < 0 ? pas : -pas)));
      }
      setTimeout(() => {
        this.glisse = false;
      }, 0);
    };
    window.addEventListener('pointermove', bouge, { passive: true });
    window.addEventListener('pointerup', fin);
    window.addEventListener('pointercancel', fin);
  }

  aller(cible) {
    const nouveau = mod(cible, this.n);
    if (nouveau === this.actif) return;
    const moitie = Math.floor(this.n / 2);
    const sens = Math.sign(mod(nouveau - this.actif + moitie, this.n) - moitie) || 1;
    this.actif = nouveau;
    this.disposer(true);
    this.balancer(sens);
    this.majInfos(true);
  }

  // Place chaque pièce sur la barre : au milieu de face, sur les côtés tournée et plus petite.
  disposer(anime) {
    const W = this.scene.clientWidth;
    if (!W) return;
    const H = this.mesure?.offsetHeight || 300;
    const mobile = W < 750;
    const visibles = mobile ? 2 : 3;
    const ecart = H * (mobile ? 0.05 : 0.07);
    const cos = Math.cos((ANGLE * Math.PI) / 180) + 0.1;
    const echelle = (k) => ECHELLES[Math.min(k, ECHELLES.length - 1)];
    const largeur = (i) => H * this.echelles[i] * this.ratios[i];
    const vue = (i, k) => (k === 0 ? largeur(i) : largeur(i) * echelle(k) * cos);

    const moitie = Math.floor(this.n / 2);
    const pos = this.pieces.map(() => ({ d: 0, x: 0 }));
    for (const s of [-1, 1]) {
      let bord = largeur(this.actif) / 2;
      for (let k = 1; k < this.n; k += 1) {
        const i = mod(this.actif + s * k, this.n);
        const d = mod(i - this.actif + moitie, this.n) - moitie;
        if (Math.sign(d) !== s) break;
        const w = vue(i, k);
        const x = bord + ecart * (k === 1 ? 1.3 : 0.7) + w / 2;
        bord = x + w / 2;
        pos[i] = { d, x: s * x };
      }
    }

    // La barre : une courbe qui descend au milieu (le portant est rond, vu de face).
    const fleche = mobile ? 16 : Math.min(36, W * 0.024);
    const y0 = 12;
    const demi = W / 2 + 24;
    const hauteur = (x) => y0 + fleche * (1 - Math.min(1, (x / demi) ** 2));
    const chemin = `M ${-24} ${y0} Q ${W / 2} ${y0 + 2 * fleche} ${W + 24} ${y0}`;
    this.querySelectorAll('.vp__barre path').forEach((p) => p.setAttribute('d', chemin));

    const fige = !anime || reduit();
    this.pieces.forEach((li, i) => {
      const { d, x } = pos[i];
      const k = Math.abs(d);
      const ancien = this.decalages[i];
      const saut = ancien !== null && Math.abs(ancien - d) > 1;
      li.classList.toggle('vp-fige', fige || saut);
      const rot = d === 0 ? 0 : Math.sign(d) * ANGLE;
      const y = hauteur(x) - 4;
      li.style.transform = `translate3d(${x.toFixed(1)}px, ${y.toFixed(1)}px, 0) rotateY(${rot}deg) scale(${echelle(k)})`;
      li.style.zIndex = String(50 - k);
      const hors = k > visibles;
      li.toggleAttribute('data-cache', hors);
      li.toggleAttribute('data-actif', d === 0);
      li.inert = hors;
      const bouton = li.querySelector('.vp__accroche');
      if (bouton) bouton.tabIndex = d === 0 ? 0 : -1;
      this.decalages[i] = d;
    });
    void this.scene.offsetWidth;
    this.pieces.forEach((li) => li.classList.remove('vp-fige'));
    if (!this.hasAttribute('data-pret')) this.setAttribute('data-pret', '');
  }

  // Les cintres se balancent un peu quand le portant tourne.
  balancer(sens, force = 1) {
    if (reduit()) return;
    this.pieces.forEach((li, i) => {
      const k = Math.abs(this.decalages[i]);
      if (k > 3) return;
      const a = -sens * force * (k === 0 ? 5 : 4);
      li.querySelector('.vp__balance')?.animate(
        [
          { transform: 'rotate(0deg)' },
          { transform: `rotate(${a}deg)`, offset: 0.2 },
          { transform: `rotate(${-a * 0.55}deg)`, offset: 0.45 },
          { transform: `rotate(${a * 0.28}deg)`, offset: 0.66 },
          { transform: `rotate(${-a * 0.1}deg)`, offset: 0.84 },
          { transform: 'rotate(0deg)' },
        ],
        { duration: 1600, easing: 'ease-out', delay: k * 50 }
      );
    });
  }

  // Montre l'autre face : elle descend du haut vers le bas, la pièce pivote à peine.
  retourner(i, face) {
    const nouvelle = face || (this.faces[i] === 'a' ? 'b' : 'a');
    if (nouvelle === this.faces[i]) return;
    this.faces[i] = nouvelle;
    this.basculer(this.pieces[i].querySelector('.vp__habit'), nouvelle);
    if (i === this.actif) this.majFace();
  }

  // La nouvelle face repart de sous la pièce sans animation, puis les deux faces glissent
  // ensemble : la nouvelle apparaît au-dessus du rideau, l'ancienne s'efface au même endroit.
  basculer(habit, face) {
    if (!habit) return;
    habit.dataset.face = face;
    const entrant = habit.querySelector(face === 'b' ? '.vp__face--b' : '.vp__face--a');
    const sortant = habit.querySelector(face === 'b' ? '.vp__face--a' : '.vp__face--b');
    if (!entrant || !sortant) return;
    entrant.dataset.etat = 'attente';
    void entrant.offsetWidth;
    entrant.dataset.etat = 'vue';
    sortant.dataset.etat = 'partie';
    if (reduit()) return;
    habit.animate(
      [
        { transform: 'perspective(1000px) rotateY(0deg) scale(1)' },
        { transform: 'perspective(1000px) rotateY(-12deg) scale(0.97)', offset: 0.45 },
        { transform: 'perspective(1000px) rotateY(0deg) scale(1)' },
      ],
      { duration: 1100, easing: 'cubic-bezier(0.65, 0, 0.35, 1)' }
    );
  }

  remplirPrix(el, d) {
    if (!el) return;
    el.replaceChildren();
    const actuel = document.createElement('span');
    if (d.barre) actuel.append(cache('Prix promotionnel '));
    actuel.append(d.prix || '');
    el.append(actuel);
    if (d.barre) {
      const s = document.createElement('s');
      s.append(cache('Prix habituel '), d.barre);
      const badge = document.createElement('span');
      badge.className = 'vp-promo';
      badge.textContent = this.dataset.promo || 'Promotion';
      el.append(s, badge);
    }
  }

  nomFace(d, face) {
    return (face === 'b' ? d.faceB : d.faceA) || '';
  }

  majInfos(anime) {
    const d = this.donnees[this.actif];
    const type = this.q('[data-vp-type]');
    if (type) type.textContent = d.type || '';
    const lien = this.q('[data-vp-lien]');
    if (lien) {
      lien.textContent = d.titre || '';
      lien.href = d.url || '#';
    }
    this.remplirPrix(this.q('[data-vp-prix]'), d);
    const numero = this.q('[data-vp-numero]');
    if (numero) numero.textContent = String(this.actif + 1);
    const total = this.q('[data-vp-total]');
    if (total) total.textContent = String(this.n);
    this.majFace();
    if (anime) {
      const annonce = this.q('[data-vp-annonce]');
      if (annonce) annonce.textContent = `${d.titre}, ${d.prix}`;
      if (!reduit()) {
        this.q('.vp__infos')?.animate(
          [{ opacity: 0, transform: 'translateY(6px)' }, { opacity: 1, transform: 'none' }],
          { duration: 320, easing: 'cubic-bezier(0.16, 1, 0.3, 1)' }
        );
      }
    }
  }

  majFace() {
    const d = this.donnees[this.actif];
    const f = this.faces[this.actif];
    const nom = this.nomFace(d, f);
    const autre = this.nomFace(d, f === 'a' ? 'b' : 'a');
    const texte = this.q('[data-vp-face]');
    if (texte) texte.textContent = `Face ${nom.toLocaleLowerCase('fr')}`;
    this.q('[data-vp-pastille]')?.style.setProperty('--c', f === 'b' ? d.couleurB : d.couleurA);
    const bouton = this.q('[data-vp-retourner]');
    if (bouton) {
      bouton.toggleAttribute('data-tourne', f === 'b');
      if (autre) bouton.setAttribute('aria-label', `Retourner : voir la face ${autre.toLocaleLowerCase('fr')}`);
    }
  }

  // Galerie : amène la photo k au milieu.
  allerPhoto(k, doux = true) {
    const liste = this.fenetre?.querySelector('[data-vp-g-liste]');
    const photos = liste ? liste.children : [];
    if (!photos.length) return;
    const cible = photos[Math.max(0, Math.min(photos.length - 1, k))];
    const gauche = cible.offsetLeft - (liste.clientWidth - cible.offsetWidth) / 2;
    liste.scrollTo({ left: gauche, behavior: doux && !reduit() ? 'smooth' : 'auto' });
    if (!doux || reduit()) this.majPhoto();
  }

  // Galerie : la photo la plus proche du milieu devient la photo vue.
  majPhoto() {
    const f = this.fenetre;
    const liste = f?.querySelector('[data-vp-g-liste]');
    if (!liste) return;
    const photos = [...liste.children];
    const centre = liste.scrollLeft + liste.clientWidth / 2;
    let vue = 0;
    let ecart = Infinity;
    photos.forEach((ph, k) => {
      const d = Math.abs(ph.offsetLeft + ph.offsetWidth / 2 - centre);
      if (d < ecart) {
        ecart = d;
        vue = k;
      }
    });
    this.photo = vue;
    f.querySelectorAll('[data-vp-g-points] span').forEach((p, k) => p.toggleAttribute('data-actif', k === vue));
    const avant = f.querySelector('[data-vp-g-avant]');
    const apres = f.querySelector('[data-vp-g-apres]');
    if (avant) avant.disabled = vue === 0;
    if (apres) apres.disabled = vue >= photos.length - 1;
  }

  // La fenêtre « Choisir ma taille » de la pièce du milieu.
  ouvrir() {
    const f = this.fenetre;
    if (!f) return;
    const i = this.actif;
    const d = this.donnees[i];
    this.ouverte = i;

    f.querySelector('[data-vp-f-type]').textContent = d.type || '';
    f.querySelector('[data-vp-f-titre]').textContent = d.titre || '';
    this.remplirPrix(f.querySelector('[data-vp-f-prix]'), d);
    f.querySelector('[data-vp-f-fiche]').href = d.url || '#';

    // Toutes les photos du produit (à défaut, les deux faces détourées).
    let photos = Array.isArray(d.photos) ? d.photos.filter((ph) => ph && ph.src) : [];
    if (!photos.length) {
      photos = [...this.pieces[i].querySelectorAll('.vp__face')].map((img) => ({
        src: img.currentSrc || img.src,
        srcset: img.srcset,
        ratio: this.ratios[i],
        alt: '',
      }));
    }
    const liste = f.querySelector('[data-vp-g-liste]');
    const points = f.querySelector('[data-vp-g-points]');
    liste.replaceChildren();
    points.replaceChildren();
    photos.forEach((ph, k) => {
      const li = document.createElement('li');
      li.className = 'vp-galerie__photo';
      li.style.setProperty('--r', String(ph.ratio || 0.6667));
      const img = document.createElement('img');
      img.alt = ph.alt || d.titre || '';
      img.decoding = 'async';
      img.draggable = false;
      img.loading = k < 2 ? 'eager' : 'lazy';
      if (ph.srcset) {
        img.sizes = '(min-width: 750px) 380px, 66vw';
        img.srcset = ph.srcset;
      }
      img.src = ph.src;
      li.append(img);
      liste.append(li);
      if (photos.length > 1) points.append(document.createElement('span'));
    });
    f.querySelector('.vp-galerie')?.classList.toggle('vp-galerie--seule', photos.length < 2);
    // Si la pièce est retournée, la galerie commence sur la photo du côté clair.
    let depart = 0;
    if (this.faces[i] === 'b') {
      depart = Math.max(0, photos.findIndex((ph) => /c[ôo]t[ée] clair/i.test(ph.alt || '')));
    }

    ['a', 'b'].forEach((face) => {
      f.querySelector(`[data-vp-f-rond="${face}"]`)?.style.setProperty('--c', face === 'b' ? d.couleurB : d.couleurA);
      const nom = f.querySelector(`[data-vp-f-nom="${face}"]`);
      if (nom) nom.textContent = this.nomFace(d, face);
    });

    const boite = f.querySelector('[data-vp-f-tailles]');
    boite.replaceChildren();
    const tailles = d.tailles || [];
    const groupe = boite.closest('fieldset');
    tailles.forEach((t) => {
      const label = document.createElement('label');
      label.className = 'vp-taille';
      const input = document.createElement('input');
      input.type = 'radio';
      input.name = `vp-taille-${this.q('.vp-fenetre__titre')?.id || 'portant'}`;
      input.value = String(t.id);
      input.disabled = !t.dispo;
      if (tailles.length === 1 && t.dispo) input.checked = true;
      const span = document.createElement('span');
      span.textContent = t.nom;
      if (!t.dispo) span.append(cache(' (épuisée)'));
      label.append(input, span);
      boite.append(label);
    });
    if (groupe) groupe.hidden = tailles.length <= 1;

    const ensemble = f.querySelector('[data-vp-f-ensemble]');
    if (ensemble) {
      ensemble.hidden = !d.ensemble;
      if (d.ensemble) {
        const lien = ensemble.querySelector('[data-vp-f-ensemble-lien]');
        lien.href = d.ensemble.url;
        lien.textContent = `${d.ensemble.titre}, ${d.ensemble.prix}`;
      }
    }
    f.querySelector('[data-vp-f-etat]').textContent = '';
    const bouton = f.querySelector('[data-vp-f-ajouter]');
    bouton.disabled = false;
    bouton.removeAttribute('aria-busy');
    bouton.textContent = 'Ajouter au panier';

    document.documentElement.style.overflow = 'hidden';
    f.showModal();
    liste.scrollLeft = 0;
    this.allerPhoto(depart, false);
  }

  async ajouter() {
    const f = this.fenetre;
    const etat = f.querySelector('[data-vp-f-etat]');
    const bouton = f.querySelector('[data-vp-f-ajouter]');
    const choix = f.querySelector('[data-vp-f-tailles] input:checked');
    if (!choix) {
      etat.textContent = 'Choisissez votre taille.';
      const premiere = f.querySelector('[data-vp-f-tailles] input:not(:disabled)');
      premiere?.focus();
      if (!reduit()) {
        f.querySelector('[data-vp-f-tailles]')?.animate(
          [{ transform: 'translateX(0)' }, { transform: 'translateX(-5px)' }, { transform: 'translateX(4px)' },
            { transform: 'translateX(-2px)' }, { transform: 'translateX(0)' }],
          { duration: 320, easing: 'ease-out' }
        );
      }
      return;
    }
    const id = Number(choix.value);
    bouton.disabled = true;
    bouton.setAttribute('aria-busy', 'true');
    bouton.textContent = 'Ajout…';
    etat.textContent = '';
    const racine = window.Shopify?.routes?.root ?? '/';
    try {
      const reponse = await fetch(`${racine}cart/add.js`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify({ items: [{ id, quantity: 1 }] }),
      });
      if (!reponse.ok) {
        const erreur = await reponse.json().catch(() => ({}));
        throw new Error(erreur.description || erreur.message || '');
      }
    } catch (e) {
      etat.textContent = e.message || "L'ajout n'a pas marché. Réessayez.";
      bouton.disabled = false;
      bouton.removeAttribute('aria-busy');
      bouton.textContent = 'Ajouter au panier';
      return;
    }

    // Ferme la fenêtre, puis prévient le thème : son tiroir panier se met à jour et s'ouvre.
    f.close();
    const prevenu = await this.prevenir(id);
    if (!prevenu) window.location.href = `${racine}cart`;
  }

  async prevenir(id) {
    const racine = window.Shopify?.routes?.root ?? '/';
    try {
      const { CartLinesUpdateEvent } = await import('@shopify/events');
      const attente = CartLinesUpdateEvent.createPromise();
      document.dispatchEvent(
        new CartLinesUpdateEvent({
          action: 'add',
          context: 'product',
          lines: [{ merchandiseId: String(id), quantity: 1 }],
          promise: attente.promise,
        })
      );
      const panier = await (await fetch(`${racine}cart.js`)).json();
      attente.resolve({
        cart: CartLinesUpdateEvent.createCartFromAjaxResponse(panier),
        detail: { items: panier.items, source: 'vander-portant', itemCount: 1 },
      });
      return true;
    } catch (e) {
      return false;
    }
  }

  observer() {
    if (!('IntersectionObserver' in window)) return;
    // Charge toutes les photos un peu avant que le portant arrive à l'écran.
    this.prechargeur = new IntersectionObserver(
      (entrees) => {
        if (!entrees.some((e) => e.isIntersecting)) return;
        this.prechargeur.disconnect();
        this.querySelectorAll('.vp__piece img[loading="lazy"]').forEach((img) => {
          img.loading = 'eager';
        });
      },
      { rootMargin: '800px 0px' }
    );
    this.prechargeur.observe(this);

    // À la première apparition : les cintres bougent, la pièce du milieu se retourne puis revient.
    this.io = new IntersectionObserver(
      (entrees) => {
        if (!entrees.some((e) => e.isIntersecting)) return;
        this.io.disconnect();
        if (reduit() || this.touche) return;
        this.balancer(1, 0.7);
        this.minuteur = setTimeout(() => {
          if (this.touche) return;
          this.retourner(this.actif);
          this.minuteur = setTimeout(() => {
            if (!this.touche) this.retourner(this.actif);
          }, 2600);
        }, 1200);
      },
      { threshold: 0.6 }
    );
    this.io.observe(this.scene);
  }
}

if (!customElements.get('vander-portant')) customElements.define('vander-portant', VanderPortant);
