// Fiche produit Vander : photos, choix du haut et de la taille, panier, barre qui suit.
const calme = () => window.matchMedia('(prefers-reduced-motion: reduce)').matches;

class VanderFiche extends HTMLElement {
  connectedCallback() {
    if (this.pret) return;
    this.pret = true;
    this.q = (s) => this.querySelector(s);
    this.variantes = JSON.parse(this.q('[data-variantes]').textContent);
    this.form = this.q('[data-formulaire]');
    this.photos = this.q('[data-photos]');
    this.erreur = this.q('[data-erreur]');
    this.galerie();
    this.choix();
    this.achat();
    this.suivi();
    this.onglets();
  }

  // --- Photos
  aller(i) {
    const li = this.photos.children[i];
    if (!li) return;
    this.photos.scrollTo({ left: li.offsetLeft - this.photos.offsetLeft, behavior: calme() ? 'auto' : 'smooth' });
  }

  galerie() {
    const vignettes = [...this.q('[data-vignettes]').children];
    const n = this.photos.children.length;
    this.index = 0;
    const marquer = () => {
      this.index = Math.min(n - 1, Math.round(this.photos.scrollLeft / Math.max(1, this.photos.clientWidth)));
      vignettes.forEach((v, k) => {
        if (k === this.index) v.setAttribute('aria-current', 'true');
        else v.removeAttribute('aria-current');
      });
      this.q('[data-avant]').disabled = this.index === 0;
      this.q('[data-apres]').disabled = this.index >= n - 1;
    };
    this.photos.addEventListener('scroll', () => {
      cancelAnimationFrame(this.trame);
      this.trame = requestAnimationFrame(marquer);
    }, { passive: true });
    vignettes.forEach((v, k) => v.addEventListener('click', () => this.aller(k)));
    this.q('[data-avant]').addEventListener('click', () => this.aller(this.index - 1));
    this.q('[data-apres]').addEventListener('click', () => this.aller(this.index + 1));
    marquer();
  }

  // --- Choix
  get taille() { return this.q('[name="vf-taille"]:checked')?.value; }
  get haut() { return this.q('[name="vf-haut"]:checked')?.value ?? null; }

  variante() {
    const demandee = this.q('[name="vf-taille"]') ? this.taille : this.variantes[0].taille;
    return this.variantes.find((v) => v.taille === demandee && (this.haut === null || v.haut === this.haut));
  }

  choix() {
    this.addEventListener('change', (e) => {
      if (e.target.name === 'vf-haut' && e.target.value === 'Avec le haut') {
        const li = this.q('[data-photo-haut]');
        if (li) this.aller([...this.photos.children].indexOf(li));
      } else if (e.target.name === 'vf-haut') this.aller(0);
      if (e.target.name === 'vf-haut' || e.target.name === 'vf-taille') this.maj();
    });
    const champ = this.q('[data-quantite]');
    const borner = (n) => { champ.value = String(Math.min(9, Math.max(1, n || 1))); };
    this.q('[data-moins]').addEventListener('click', () => borner(Number(champ.value) - 1));
    this.q('[data-plus]').addEventListener('click', () => borner(Number(champ.value) + 1));
    champ.addEventListener('change', () => borner(Number(champ.value)));
    this.maj();
  }

  maj() {
    const v = this.variante();
    // Sans taille choisie, on montre quand même le prix de la formule.
    const montre = v || this.variantes.find((x) => this.haut === null || x.haut === this.haut);
    if (montre) {
      this.q('[data-prix]').textContent = montre.prix;
      this.q('[data-prix-suit]').textContent = montre.prix;
      const barre = this.q('[data-barre]');
      barre.hidden = !montre.barre;
      if (montre.barre) this.q('[data-barre-texte]').textContent = montre.barre;
    }
    this.querySelectorAll('[name="vf-taille"]').forEach((t) => {
      const x = this.variantes.find((y) => y.taille === t.value && (this.haut === null || y.haut === this.haut));
      t.disabled = !x?.dispo;
    });
    const colis = this.q('[data-colis-haut]');
    if (colis) colis.hidden = this.haut !== 'Avec le haut';
    if (v) {
      this.q('[data-id]').value = String(v.id);
      this.erreur.textContent = '';
    }
  }

  // Rend la variante choisie, ou demande la taille.
  valider() {
    const v = this.variante();
    if (v?.dispo) return v;
    this.erreur.textContent = v ? 'Cette taille est épuisée.' : 'Choisissez votre taille.';
    const groupe = this.q('[data-tailles]');
    if (groupe) {
      groupe.scrollIntoView({ block: 'center', behavior: calme() ? 'auto' : 'smooth' });
      groupe.querySelector('input:not(:disabled)')?.focus({ preventScroll: true });
      if (!calme()) {
        groupe.querySelector('.vf-tailles').animate(
          [{ transform: 'translateX(0)' }, { transform: 'translateX(-6px)' }, { transform: 'translateX(5px)' }, { transform: 'translateX(0)' }],
          { duration: 300, easing: 'ease-out' }
        );
      }
    }
    return null;
  }

  // --- Panier
  async poster(v) {
    const quantity = Number(this.q('[data-quantite]').value) || 1;
    const r = await fetch(`${this.racine}cart/add.js`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
      body: JSON.stringify({ items: [{ id: v.id, quantity }] }),
    });
    if (!r.ok) {
      const x = await r.json().catch(() => ({}));
      throw new Error(x.description || x.message || "L'ajout n'a pas marché. Réessayez.");
    }
    return quantity;
  }

  achat() {
    this.racine = window.Shopify?.routes?.root ?? '/';
    const boutons = [this.q('[data-ajouter]'), this.q('[data-ajouter-suit]'), this.q('[data-acheter]')].filter(Boolean);
    const occupe = (oui) => boutons.forEach((b) => { b.disabled = oui; });

    const ajouter = async (bouton) => {
      const v = this.valider();
      if (!v) return;
      const texte = bouton.innerHTML;
      occupe(true);
      bouton.textContent = 'Ajout…';
      try {
        const quantity = await this.poster(v);
        if (!(await this.prevenir(v.id, quantity))) window.location.href = `${this.racine}cart`;
      } catch (e) {
        this.erreur.textContent = e.message;
      }
      bouton.innerHTML = texte;
      occupe(false);
    };
    this.form.addEventListener('submit', (e) => {
      e.preventDefault();
      ajouter(this.q('[data-ajouter]'));
    });
    this.q('[data-ajouter-suit]').addEventListener('click', (e) => ajouter(e.currentTarget));

    const acheter = this.q('[data-acheter]');
    acheter?.addEventListener('click', async () => {
      const v = this.valider();
      if (!v) return;
      occupe(true);
      acheter.textContent = 'Un instant…';
      try {
        await this.poster(v);
        window.location.href = `${this.racine}checkout`;
      } catch (e) {
        this.erreur.textContent = e.message;
        acheter.textContent = 'Acheter maintenant';
        occupe(false);
      }
    });
    // Retour depuis le paiement : les boutons redeviennent utilisables.
    window.addEventListener('pageshow', (e) => {
      if (!e.persisted) return;
      occupe(false);
      if (acheter) acheter.textContent = 'Acheter maintenant';
    });
  }

  async prevenir(id, quantity) {
    try {
      const { CartLinesUpdateEvent } = await import('@shopify/events');
      const attente = CartLinesUpdateEvent.createPromise();
      document.dispatchEvent(new CartLinesUpdateEvent({
        action: 'add', context: 'product', lines: [{ merchandiseId: String(id), quantity }], promise: attente.promise,
      }));
      const panier = await (await fetch(`${this.racine}cart.js`)).json();
      attente.resolve({
        cart: CartLinesUpdateEvent.createCartFromAjaxResponse(panier),
        detail: { items: panier.items, source: 'vander-fiche', itemCount: quantity },
      });
      return true;
    } catch (e) {
      return false;
    }
  }

  // --- Barre d'achat : visible quand le bouton principal est passé
  suivi() {
    const barre = this.q('[data-suit]');
    new IntersectionObserver(([x]) => {
      const montre = !x.isIntersecting && x.boundingClientRect.top < 0;
      barre.toggleAttribute('data-visible', montre);
      barre.toggleAttribute('inert', !montre);
    }).observe(this.q('[data-ajouter]'));
  }

  onglets() {
    const liens = [...this.q('[data-onglets]').children];
    const vus = new IntersectionObserver((xs) => {
      xs.filter((x) => x.isIntersecting).forEach((x) => {
        liens.forEach((l) => {
          if (l.hash === `#${x.target.id}`) l.setAttribute('aria-current', 'true');
          else l.removeAttribute('aria-current');
        });
      });
    }, { rootMargin: '-30% 0px -60% 0px' });
    this.querySelectorAll('.vf-partie').forEach((p) => vus.observe(p));
  }
}

if (!customElements.get('vander-fiche')) customElements.define('vander-fiche', VanderFiche);
