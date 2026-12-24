// Phone menu, the motion of the two rings, the blog's topic filter and its copy button, and the visit count.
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

  // Visit count, for the owner only. The page tells a private script that it was opened, from which website, and in
  // which time zone. No cookie is set and nothing that identifies a visitor is stored. Robots, reloads and the owner's
  // own browsers are left out.
  const COUNTER = 'https://script.google.com/macros/s/AKfycbz3xlZ99YdjaPT-Mn3oTOWlcTHLL1F8UbvrvQnbPY-qQV1rts6MSssuZPdMicBS8IdH7g/exec';
  const setting = value => { try { if (value) localStorage.setItem('leave-me-out', value); return localStorage.getItem('leave-me-out'); } catch { return null; } };
  if (location.hash === '#leave-me-out') {
    alert(setting('yes') ? 'Done. Visits from this browser are no longer counted.' : 'This browser does not keep the setting, so its visits are still counted.');
  }
  const address = document.querySelector('link[rel="canonical"]')?.href;
  const robot = navigator.webdriver || /bot|crawl|spider|slurp|preview|headless|lighthouse/i.test(navigator.userAgent);
  if (!address || new URL(address).hostname !== location.hostname || robot || setting()) return;

  const tell = what => fetch(`${COUNTER}?${new URLSearchParams(what)}`,
    {mode: 'no-cors', credentials: 'omit', cache: 'no-store', referrerPolicy: 'no-referrer', keepalive: true}).catch(() => {});
  const visit = () => {
    const page = location.pathname.replace(/(index)?\.html$/, '').replace(/^\/|\/$/g, '').replace(/\//g, '-').toLowerCase() || 'home';
    const from = document.referrer ? new URL(document.referrer).hostname.replace(/^www\./, '') : 'direct';
    // A page opened from another page of this site belongs to the same visit.
    tell(from === location.hostname ? {page} : {page, from, zone: Intl.DateTimeFormat().resolvedOptions().timeZone || ''});
  };
  // A page counts once it has been on screen for two seconds.
  const wait = () => {
    if (document.visibilityState === 'visible') setTimeout(() => document.visibilityState === 'visible' ? visit() : wait(), 2000);
    else document.addEventListener('visibilitychange', wait, {once: true});
  };
  const arrival = performance.getEntriesByType('navigation')[0]?.type;
  if (arrival !== 'reload' && arrival !== 'back_forward') wait();
  document.querySelectorAll('a[href*="_CV.pdf"]').forEach(link => link.addEventListener('click', () => tell({page: 'cv'})));
})();
