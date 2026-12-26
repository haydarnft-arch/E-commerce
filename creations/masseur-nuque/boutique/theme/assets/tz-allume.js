// TurtleZen, « Allume-la » : les deux boutons du masseur commandent la photo.
// Les mains pétrissent (3 vitesses), la chaleur monte (42 puis 45 °C), le doigt la fait pencher.
// Sans JavaScript, la tortue reste une image fixe et le bouton d'achat marche quand même.

const CYCLE = 2600; // un pétrissage complet, en millisecondes
const RYTHMES = [0, 1, 1.5, 2.1];
const DEGRES = [0, 42, 45];
const reduit = window.matchMedia('(prefers-reduced-motion: reduce)');

// Chaque calque : sa position fermée, et le moment où il serre (0 à 1). Départ et fin au repos.
const GESTES = {
  main: ['rotate(-3deg)', 0.46],
  doigt1: ['rotate(-7deg) scaleX(.96)', 0.4],
  doigt2: ['rotate(-4deg) scaleX(.94)', 0.44],
  doigt3: ['rotate(5deg) scaleX(.94)', 0.48],
  doigt4: ['rotate(9deg) scaleX(.96)', 0.52],
  pouce: ['rotate(-5deg)', 0.6],
  haut: ['rotate(4deg)', 0.34],
  bas: ['rotate(-5deg)', 0.68],
  souffle: ['translateY(-.7%) rotate(-.5deg)', 0.5],
};

class TzAllume extends HTMLElement {
  connectedCallback() {
    if (this.pret) return;
    this.pret = true;
    this.vitesse = 0;
    this.chaleur = 0;
    this.visible = true;
    this.scene = this.querySelector('[data-scene]');
    this.pivot = this.querySelector('[data-pivot]');
    this.arrivee = this.querySelector('[data-arrivee]');
    this.voix = this.querySelector('[data-voix]');
    this.anims = [];
    this.fin = new AbortController();
    const o = { signal: this.fin.signal };

    this.querySelectorAll('[data-cmd]').forEach((b) =>
      b.addEventListener('click', () => {
        if (this.aGlisse) return;
        this.touchee = true;
        if (b.dataset.cmd === 'marche') this.regler((this.vitesse + 1) % 4);
        else this.chauffer((this.chaleur + 1) % 3);
      }, o)
    );

    this.lierGlisse(o);
    this.oeil = new IntersectionObserver(([e]) => {
      this.visible = e.isIntersecting;
      this.anims.forEach((a) => {
        if (!this.visible) a.playState === 'running' && a.pause();
        else if (a.playState === 'paused' && !reduit.matches) a.play();
      });
    });
    this.oeil.observe(this.scene);

    // Elle arrive une fois, puis presse deux fois : on comprend qu'elle s'allume.
    const demo = () => {
      if (this.touchee || reduit.matches) return;
      this.dataset.demo = '';
      this.preparer(2);
      this.anims[0]?.finished.then(() => delete this.dataset.demo).catch(() => {});
    };
    const arrive = this.arrivee.getAnimations()[0];
    if (arrive && arrive.playState !== 'finished') arrive.finished.then(demo).catch(() => {});
    else demo();
  }

  disconnectedCallback() {
    this.fin?.abort();
    this.oeil?.disconnect();
    this.anims.forEach((a) => a.cancel());
    cancelAnimationFrame(this.image);
    this.pret = false;
  }

  preparer(tours) {
    if (!this.anims.length) {
      this.anims = [...this.querySelectorAll('[data-geste]')].map((el) => {
        const [ferme, quand] = GESTES[el.dataset.geste];
        const ouvert = ferme.replace(/scaleX\([^)]*\)/, 'scaleX(1)').replace(/-?[\d.]+(deg|%)/g, '0$1');
        return el.animate(
          [
            { transform: ouvert, easing: 'cubic-bezier(.45,0,.3,1)' },
            { transform: ferme, offset: quand, easing: 'linear' },
            { transform: ferme, offset: quand + 0.08, easing: 'cubic-bezier(.5,0,.4,1)' },
            { transform: ouvert },
          ],
          { duration: CYCLE, iterations: tours }
        );
      });
    } else {
      this.anims.forEach((a) => {
        a.effect.updateTiming({ iterations: tours });
        a.play();
      });
    }
    if (reduit.matches)
      this.anims.forEach((a) => {
        a.pause();
        a.currentTime = CYCLE * 0.5;
      });
    else if (!this.visible) this.anims.forEach((a) => a.pause());
  }

  regler(v) {
    this.vitesse = v;
    this.dataset.vitesse = v;
    delete this.dataset.demo;
    if (v) {
      if (v === 1 || !this.anims.length) this.preparer(Infinity);
      this.anims.forEach((a) => a.updatePlaybackRate(RYTHMES[v]));
    } else if (reduit.matches) {
      this.anims.forEach((a) => a.cancel());
      this.anims = [];
    } else {
      // Elle finit son geste avant de s'arrêter.
      this.anims.forEach((a) => {
        const t = a.effect.getComputedTiming();
        a.effect.updateTiming({ iterations: (t.currentIteration ?? 0) + 1 });
      });
    }
    this.afficher('marche', v, v ? `Vitesse ${v}` : 'Allume-la', v ? `Massage, vitesse ${v} sur 3` : 'Massage arrêté');
  }

  chauffer(n) {
    this.chaleur = n;
    this.dataset.chaleur = n;
    this.afficher('chaleur', n, n ? `${DEGRES[n]} °C` : 'Réchauffe-la', n ? `Chaleur, ${DEGRES[n]} degrés` : 'Chaleur arrêtée');
  }

  afficher(nom, niveau, texte, dit) {
    const b = this.querySelector(`button[data-cmd="${nom}"]`);
    b.setAttribute('aria-pressed', String(niveau > 0));
    b.dataset.niveau = niveau;
    b.querySelector('[data-etat]').textContent = texte;
    this.voix.textContent = dit;
  }

  lierGlisse(o) {
    let x0 = 0, prise = false, x = 0, v = 0, cible = 0;
    const pas = () => {
      v = (v + (cible - x) * 0.07) * 0.87;
      x += v;
      const fini = !prise && Math.abs(x) < 0.1 && Math.abs(v) < 0.1;
      if (fini) x = v = 0;
      this.pivot.style.transform = fini ? '' : `translateX(${x * 0.35}px) rotateY(${x * 0.22}deg) rotate(${x * 0.09}deg)`;
      this.image = fini ? 0 : requestAnimationFrame(pas);
    };
    this.scene.addEventListener('pointerdown', (e) => {
      if (e.button) return;
      prise = true;
      this.aGlisse = false;
      x0 = e.clientX;
    }, o);
    window.addEventListener('pointermove', (e) => {
      if (!prise) return;
      const d = e.clientX - x0;
      if (Math.abs(d) < 6 && !this.aGlisse) return;
      this.aGlisse = true;
      cible = Math.max(-80, Math.min(80, d * 0.5));
      if (reduit.matches) return;
      if (!this.image) this.image = requestAnimationFrame(pas);
    }, o);
    const lacher = () => {
      if (!prise) return;
      prise = false;
      cible = 0;
      setTimeout(() => (this.aGlisse = false), 0);
    };
    window.addEventListener('pointerup', lacher, o);
    window.addEventListener('pointercancel', lacher, o);
  }
}
customElements.get('tz-allume') || customElements.define('tz-allume', TzAllume);

// Le Duo à l'accueil : on touche les deux tortues, elles se tapent dans la main.
document.addEventListener('click', (e) => {
  const p = e.target.closest?.('button.tz-paire');
  if (!p) return;
  p.classList.remove('tape');
  void p.offsetWidth;
  p.classList.add('tape');
});
