// Phone menu, one quiet pass of signals through the CAST figure, the blog's topic filter and its copy button.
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

  // The signals run once, when the figure first comes into view, and then the figure stays still.
  const figure = document.querySelector('.cast');
  if (figure && 'IntersectionObserver' in window) {
    const seen = new IntersectionObserver(entries => {
      if (entries.some(e => e.isIntersecting)) { figure.classList.add('is-seen'); seen.disconnect(); }
    }, {threshold: .6});
    seen.observe(figure);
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
