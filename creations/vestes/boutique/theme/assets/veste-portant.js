// Veste sur portant : la couleur se choisit sur la barre, le flocage se pose sur la veste.
const doux = () => !matchMedia('(prefers-reduced-motion: reduce)').matches;
const BALANCE = [0, -3.2, 2.2, -1.3, 0.7, 0].map((d) => ({ transform: `rotate(${d}deg)` }));
const url = (u) => `url("${u}")`;

class VestePortant extends HTMLElement {
  connectedCallback() {
    if (this.pret) return;
    this.pret = true;
    this.form = this.querySelector('form');
    this.cintres = [...this.querySelectorAll('.vs__cintre')];
    this.variantes = JSON.parse(this.querySelector('[data-variantes]').textContent);
    this.ombres = JSON.parse(this.querySelector('[data-ombres]').textContent);
    this.vue = 'dos';
    this.famille = this.querySelector('[name=vs-dos]:checked')?.closest('[data-panneau]').dataset.panneau || 'cite';
    this.montrerFamille(this.famille, false);
    this.lier();
    const veut = new URLSearchParams(location.search).get('variant');
    const v = this.variantes.find((x) => String(x.id) === veut);
    if (v) this.cocher('vs-couleur', v.c);
    this.tout(false);
    this.ro = new ResizeObserver(() => this.ranger());
    this.ro.observe(this.querySelector('.vs__scene'));
    // Les autres vues arrivent quand la page est calme.
    (window.requestIdleCallback || ((f) => setTimeout(f, 600)))(() => this.charger(this.cintres[this.actif]));
  }
  disconnectedCallback() { this.ro?.disconnect(); }
  q(s) { return this.querySelector(s); }
  coche(n) { return this.querySelector(`[name="${n}"]:checked`); }
  cocher(n, val) {
    const r = [...this.querySelectorAll(`[name="${n}"]`)].find((x) => x.value === val);
    if (r) r.checked = true;
    return r;
  }

  lier() {
    this.form.addEventListener('change', (e) => {
      const n = e.target.name;
      if (n === 'vs-couleur') this.tout(true);
      else if (n === 'vs-dos') { this.voir('dos'); this.floquer(); }
      else if (n === 'vs-coeur') { if (this.vue === 'dos') this.voir('face'); this.floquer(); }
      else if (e.target.type === 'file') this.image(e.target);
      else if (n === 'vs-taille') { this.dire(''); this.acheter(); }
    });
    this.q('input[data-mot]').addEventListener('input', () => { this.voir('dos'); this.floquer(); });
    this.form.addEventListener('submit', (e) => { e.preventDefault(); this.ajouter(); });
    this.querySelectorAll('.vs__vues button').forEach((b) => b.addEventListener('click', () => this.voir(b.dataset.vue)));
    this.querySelectorAll('.vs__familles button').forEach((b) => b.addEventListener('click', () => {
      this.montrerFamille(b.dataset.famille, true);
    }));
    const scene = this.q('.vs__scene');
    let x0 = null, glisse = false;
    scene.addEventListener('pointerdown', (e) => { x0 = e.clientX; glisse = false; });
    window.addEventListener('pointerup', (e) => {
      if (x0 === null) return;
      const d = e.clientX - x0; x0 = null;
      if (Math.abs(d) > 45) { glisse = true; this.pas(d < 0 ? 1 : -1); setTimeout(() => { glisse = false; }, 60); }
    });
    window.addEventListener('pointercancel', () => { x0 = null; });
    this.cintres.forEach((li, i) => li.querySelector('.vs__prendre').addEventListener('click', () => {
      if (glisse) return;
      if (i === this.actif) this.voir({ dos: 'face', face: 'ouverte', ouverte: 'dos' }[this.vue]);
      else { this.cocher('vs-couleur', li.dataset.couleur); this.tout(true); }
    }));
    // « Je veux celle-là » sous les photos portées
    document.addEventListener('veste:choisir', (e) => {
      const { couleur, motif } = e.detail;
      this.cocher('vs-couleur', couleur);
      const r = this.cocher('vs-dos', motif);
      if (r) this.montrerFamille(r.closest('[data-panneau]').dataset.panneau, false);
      this.voir('dos'); this.tout(true);
      window.scrollTo({ top: 0, behavior: doux() ? 'smooth' : 'auto' });
    });
    this.addEventListener('shopify:block:select', (e) => {
      const li = e.target.closest('.vs__cintre');
      if (li) { this.cocher('vs-couleur', li.dataset.couleur); this.tout(true); }
    });
  }

  pas(d) {
    const n = this.cintres.length;
    this.cocher('vs-couleur', this.cintres[(this.actif + d + n) % n].dataset.couleur);
    this.tout(true);
  }

  tout(bouge) {
    const c = this.coche('vs-couleur')?.value;
    const avant = this.actif;
    this.actif = Math.max(0, this.cintres.findIndex((l) => l.dataset.couleur === c));
    this.style.setProperty('--fond-tuile', getComputedStyle(this.coche('vs-couleur').parentElement).getPropertyValue('--c'));
    const petit = { clair: 'petitClair', sombre: 'petitSombre', uni: 'petitUni' }[this.cintres[this.actif].dataset.encre];
    this.querySelectorAll('[data-petit-clair]').forEach((i) => { const v = i.dataset[petit]; i.src = v || i.dataset.petitClair; i.classList.toggle('vs-noir', petit === 'petitSombre' && !v); });
    this.ranger(); this.floquer(); this.acheter();
    this.q('[data-dit=couleur]').textContent = c;
    this.charger(this.cintres[this.actif]);
    if (bouge && avant !== this.actif && doux())
      this.cintres.forEach((l, i) => l.querySelector('.vs__veste').animate(BALANCE, { duration: 1500, delay: 90 + (i % 3) * 60, easing: 'ease-in-out' }));
  }

  ranger() {
    const n = this.cintres.length, L = this.q('.vs__scene').clientWidth, J = this.cintres[0].offsetWidth;
    const petit = innerWidth < 990;
    this.cintres.forEach((li, i) => {
      let d = ((i - this.actif + n) % n); if (d > n / 2) d -= n;
      const a = Math.abs(d), s = Math.sign(d);
      const x = a ? s * (J * (petit ? 0.42 : 0.47) + (a - 1) * Math.max(J * 0.13, (L / 2 - J * 0.5) / 3)) : 0;
      li.style.transform = `translateX(${x.toFixed(1)}px) rotateY(${a ? s * -66 : 0}deg) scale(${a ? 0.94 : 1})`;
      li.style.zIndex = 10 - a;
      li.toggleAttribute('data-actif', !a);
      li.toggleAttribute('data-cache', Math.abs(x) - J * 0.25 > L / 2 || a === n / 2); // nombre pair : autant à gauche qu'à droite
    });
  }

  charger(li) {
    li.querySelectorAll('[data-src]').forEach((i) => {
      i.srcset = i.dataset.srcset; i.src = i.dataset.src; delete i.dataset.src; delete i.dataset.srcset;
    });
  }

  async voir(vue) {
    if (vue === this.vue) return;
    const tourne = (vue === 'dos') !== (this.vue === 'dos');
    this.vue = vue;
    this.querySelectorAll('.vs__vues button').forEach((b) => b.setAttribute('aria-pressed', b.dataset.vue === vue));
    const li = this.cintres[this.actif], veste = li.querySelector('.vs__veste');
    this.cintres.forEach((l) => this.charger(l));
    const change = () => this.cintres.forEach((l) => { l.dataset.vue = this.vue; });
    if (!doux()) return change();
    if (tourne) {
      // La veste pivote sur son crochet : on voit la tranche, puis l'autre côté.
      this.cintres.forEach((l) => l.classList.add('vs-net'));
      await veste.animate([{ transform: 'rotateY(0)' }, { transform: 'rotateY(88deg)' }], { duration: 190, easing: 'cubic-bezier(.5,0,.9,.6)' }).finished;
      change();
      veste.animate([{ transform: 'rotateY(-88deg)' }, { transform: 'rotateY(9deg)', offset: 0.6 }, { transform: 'rotateY(-3deg)', offset: 0.82 }, { transform: 'rotateY(0)' }], { duration: 620, easing: 'cubic-bezier(.16,1,.3,1)' });
    } else {
      change();
      veste.animate(BALANCE.slice(0, 5).concat({ transform: 'rotate(0)' }), { duration: 900, easing: 'ease-in-out' });
    }
  }

  montrerFamille(f, clic) {
    this.famille = f;
    this.querySelectorAll('.vs__familles button').forEach((b) => b.setAttribute('aria-pressed', b.dataset.famille === f));
    this.querySelectorAll('[data-panneau]').forEach((p) => { p.hidden = p.dataset.panneau !== f; });
    const fichier = this.q('[type=file]');
    fichier.disabled = f !== 'perso';
    if (clic) {
      if (f !== 'perso' && !this.q(`[data-panneau=${f}] :checked`)) this.q(`[data-panneau=${f}] input`).checked = true;
      this.dire(''); this.voir('dos'); this.floquer();
    }
  }

  image(champ) {
    const f = champ.files[0], dit = this.q('[data-fichier]:not(p)');
    if (this.perso) URL.revokeObjectURL(this.perso);
    this.perso = null;
    if (f && (!/^image\/(png|jpeg|svg\+xml)$/.test(f.type) || f.size > 20e6)) {
      champ.value = ''; dit.textContent = dit.dataset.vide; this.dire(this.q('.vs__etat').dataset.type);
    } else if (f) { this.perso = URL.createObjectURL(f); dit.textContent = f.name; this.dire(''); }
    else dit.textContent = dit.dataset.vide;
    this.voir('dos'); this.floquer();
  }

  // Quel dessin sur le dos, quel dessin sur le cœur ?
  dessins(encre) {
    // Pas d'image noire fournie : la blanche est passée en noir.
    const prend = (d, coeur) => {
      if (!d) return null;
      const u = coeur && d.coeur ? d.coeur : d[encre];
      return { u: u || d.clair, noir: encre === 'sombre' && (!!(coeur && d.coeur) || !u) };
    };
    const perso = this.famille === 'perso';
    const d = perso ? null : this.q(`[data-panneau=${this.famille}] :checked`)?.dataset;
    const image = perso && this.perso ? { u: this.perso } : null;
    const c = this.coche('vs-coeur');
    return {
      dos: perso ? image : prend(d),
      coeur: c.value === 'rien' ? null : c.value === 'meme' ? (perso ? image : prend(d, true)) : prend(c.dataset),
    };
  }

  floquer() {
    const mot = this.q('input[data-mot]').value.trim().toUpperCase();
    this.cintres.forEach((li) => {
      const { dos, coeur } = this.dessins(li.dataset.encre);
      const place = (floc, img, plis, x, y, t) => {
        const m = floc.querySelector('.vs__motif'), i = m.querySelector('img');
        m.toggleAttribute('data-plein', !!img);
        if (!img) return;
        if (i.getAttribute('src') !== img.u) i.src = img.u;
        i.classList.toggle('vs-noir', !!img.noir);
        m.style.setProperty('--forme', url(img.u));
        m.style.setProperty('--plis', url(plis));
        m.style.setProperty('--ps', `${100 / t * 100}%`);
        // position du calque de plis pour qu'il tombe pile sur ceux de la photo
        const p = (c) => `${((c - t / 2) / (100 - t)) * 100}%`;
        m.style.setProperty('--px', p(x)); m.style.setProperty('--py', p(y));
      };
      const fd = li.querySelector('.vs__floc--dos');
      fd.toggleAttribute('data-mot', !!mot);
      place(fd, dos, this.ombres.dos, 50, mot ? 53 : 49.2, mot ? 23.5 : 28.5);
      place(li.querySelector('.vs__floc--face'), coeur, this.ombres.face, 58.8, 35, 8.6);
      place(li.querySelector('.vs__floc--ouverte'), coeur, this.ombres.face, 58.8, 35, 8.2);
      const s = fd.querySelector('.vs__mot');
      s.textContent = mot;
      if (mot) s.style.fontSize = `${Math.min(6.4, 31 / (mot.length * 0.41)).toFixed(2)}cqw`;
    });
    const nomDos = this.famille === 'perso' ? this.q('[name^="properties"][type=file]').files[0]?.name || '' : this.q(`[data-panneau=${this.famille}] :checked`)?.value || '';
    const c = this.coche('vs-coeur');
    this.q('[data-dit=dos]').textContent = nomDos;
    this.q('[data-dit=coeur]').textContent = c.dataset.nom;
    this.q('[data-prop=dos]').value = nomDos;
    this.q('[data-prop=coeur]').value = c.dataset.nom;
  }

  acheter() {
    const c = this.coche('vs-couleur').value, t = this.coche('vs-taille')?.value;
    this.querySelectorAll('[name=vs-taille]').forEach((r) => {
      r.disabled = !this.variantes.some((v) => v.c === c && v.t === r.value && v.d);
    });
    this.variante = this.variantes.find((v) => v.c === c && v.t === t);
    this.q('[data-dit=taille]').textContent = t || '';
    const b = this.q('.vs__ajouter'), v = this.variante;
    b.disabled = !!v && !v.d;
    b.querySelector('[data-libelle]').textContent = v && !v.d ? b.dataset.epuise : b.dataset.texte;
    if (v) {
      this.form.elements.id.value = v.id;
      this.q('.vs__prix').textContent = v.p; b.querySelector('[data-prix]').textContent = v.p;
      if (!window.Shopify?.designMode) {
        const u = new URL(location.href); u.searchParams.set('variant', v.id); history.replaceState(history.state, '', u);
      }
    }
  }

  dire(t) { this.q('.vs__etat').textContent = t; }

  async ajouter() {
    const etat = this.q('.vs__etat'), b = this.q('.vs__ajouter');
    if (this.famille === 'perso' && !this.perso) {
      this.dire(etat.dataset.fichier); return this.q('[type=file]').focus();
    }
    if (!this.variante) {
      this.dire(etat.dataset.taille);
      const z = this.q('[data-tailles]');
      z.scrollIntoView({ block: 'center', behavior: doux() ? 'smooth' : 'auto' });
      this.q('[name=vs-taille]:not(:disabled)')?.focus({ preventScroll: true });
      return;
    }
    const donnees = new FormData(this.form);
    ['vs-dos', 'vs-coeur', 'vs-couleur', 'vs-taille'].forEach((n) => donnees.delete(n));
    [...donnees.entries()].forEach(([k, v]) => { if (k.startsWith('properties') && v === '') donnees.delete(k); });
    const racine = window.Shopify?.routes?.root ?? '/';
    b.disabled = true; b.setAttribute('aria-busy', 'true');
    b.querySelector('[data-libelle]').textContent = b.dataset.attente; this.dire('');
    try {
      const r = await fetch(`${racine}cart/add.js`, { method: 'POST', headers: { Accept: 'application/json' }, body: donnees });
      if (!r.ok) throw new Error((await r.json().catch(() => ({}))).description || '');
      if (!(await this.prevenir(this.variante.id))) location.href = `${racine}cart`;
    } catch (e) {
      this.dire(e.message || etat.dataset.echec);
    } finally {
      b.removeAttribute('aria-busy'); this.acheter();
    }
  }

  // Prévient le thème : le tiroir du panier se met à jour et s'ouvre.
  async prevenir(id) {
    try {
      const { CartLinesUpdateEvent } = await import('@shopify/events');
      const attente = CartLinesUpdateEvent.createPromise();
      document.dispatchEvent(new CartLinesUpdateEvent({ action: 'add', context: 'product', lines: [{ merchandiseId: String(id), quantity: 1 }], promise: attente.promise }));
      const panier = await (await fetch(`${window.Shopify?.routes?.root ?? '/'}cart.js`)).json();
      attente.resolve({ cart: CartLinesUpdateEvent.createCartFromAjaxResponse(panier), detail: { items: panier.items, source: 'veste-portant', itemCount: 1 } });
      return true;
    } catch (e) { return false; }
  }
}
customElements.get('veste-portant') || customElements.define('veste-portant', VestePortant);

document.addEventListener('click', (e) => {
  const b = e.target.closest('[data-choisir-couleur]');
  if (b) document.dispatchEvent(new CustomEvent('veste:choisir', { detail: { couleur: b.dataset.choisirCouleur, motif: b.dataset.choisirMotif } }));
});
