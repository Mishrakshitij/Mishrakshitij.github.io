// Phone menu, the motion of the two rings, the blog's topic filter and its copy button.
(() => {
  'use strict';
  const menu = document.querySelector('.menu-toggle');
  const nav = document.getElementById('site-nav');
  if (menu && nav) {
    const close = () => { menu.setAttribute('aria-expanded', 'false'); nav.classList.remove('is-open'); };
    menu.addEventListener('click', () => {
      const open = menu.getAttribute('aria-expanded') !== 'true';
      menu.setAttribute('aria-expanded', String(open));
      nav.classList.toggle('is-open', open);
    });
    nav.querySelectorAll('a').forEach(a => a.addEventListener('click', close));
    document.addEventListener('keydown', e => {
      if (e.key === 'Escape' && menu.getAttribute('aria-expanded') === 'true') { close(); menu.focus(); }
    });
  }

  // The two rings of the home page move while they are on screen, and a small button in each pauses both.
  // They stay still for visitors whose system asks for less motion.
  const rings = [...document.querySelectorAll('.ring')];
  if (rings.length && 'IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    const onScreen = new Set();
    let stopped = false;
    const play = () => rings.forEach(ring => ring.classList.toggle('is-paused', stopped || !onScreen.has(ring)));
    const buttons = rings.map(ring => {
      const button = document.createElement('button');
      button.type = 'button';
      button.className = 'ring-pause';
      button.addEventListener('click', () => { stopped = !stopped; label(); play(); });
      ring.after(button);
      return button;
    });
    const label = () => buttons.forEach(button => {
      button.setAttribute('aria-label', stopped ? 'Play the moving figures' : 'Pause the moving figures');
      button.title = stopped ? 'Play' : 'Pause';
      button.innerHTML = `<svg viewBox="0 0 14 14" aria-hidden="true"><path d="${stopped ? 'M3 1l9 6-9 6z' : 'M2 1h3.500v12H2zM8.500 1H12v12H8.500z'}"/></svg>`;
    });
    const watch = new IntersectionObserver(entries => {
      entries.forEach(({target, intersectionRatio}) => {
        if (intersectionRatio < .3) { onScreen.delete(target); return; }
        onScreen.add(target);
        target.classList.add('is-moving');
      });
      play();
    }, {threshold: .3});
    label();
    play();
    rings.forEach(ring => watch.observe(ring));
  }

  // Topic filter on the blog list
  const topics = [...document.querySelectorAll('.blog-tools [data-tag]')];
  topics.forEach(button => button.addEventListener('click', () => {
    topics.forEach(b => b.setAttribute('aria-pressed', String(b === button)));
    document.querySelectorAll('.post-item').forEach(item => {
      item.hidden = Boolean(button.dataset.tag) && !item.dataset.tags.split('|').includes(button.dataset.tag);
    });
  }));

  // Copy the citation of a blog post
  document.querySelectorAll('[data-copy]').forEach(button => {
    button.addEventListener('click', async () => {
      const text = document.querySelector(button.dataset.copy)?.textContent || '';
      try { await navigator.clipboard.writeText(text.trim()); button.textContent = 'Copied'; }
      catch { button.textContent = 'Select the text to copy it'; }
      setTimeout(() => { button.textContent = 'Copy'; }, 2000);
    });
  });

  const year = document.getElementById('year');
  if (year) year.textContent = String(new Date().getFullYear());
})();
