// VersoHub: small progressive enhancements. Every page works fully without this file.
(function () {
  var root = document.documentElement;
  root.classList.remove('no-js');
  root.classList.add('js');

  // Header: hairline once the page scrolls.
  var header = document.querySelector('.site-header');
  if (header) {
    var onScroll = function () { header.classList.toggle('scrolled', window.scrollY > 4); };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
  }

  // Mobile menu: toggle, close on link, Escape or outside click, and return focus to the button.
  var btn = document.querySelector('.menu-btn');
  var nav = document.getElementById('site-nav');
  if (btn && nav) {
    var setOpen = function (open, focusBtn) {
      nav.classList.toggle('open', open);
      btn.setAttribute('aria-expanded', String(open));
      btn.setAttribute('aria-label', open ? btn.dataset.closeLabel : btn.dataset.openLabel);
      if (!open && focusBtn) btn.focus();
    };
    btn.addEventListener('click', function () { setOpen(!nav.classList.contains('open')); });
    nav.addEventListener('click', function (e) { if (e.target.closest('a')) setOpen(false); });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('open')) setOpen(false, true);
    });
    document.addEventListener('click', function (e) {
      if (nav.classList.contains('open') && !nav.contains(e.target) && !btn.contains(e.target)) setOpen(false);
    });
    matchMedia('(min-width: 860px)').addEventListener('change', function (m) { if (m.matches) setOpen(false); });
  }

  // Product pages on phones: a slim download bar once the page's own download buttons are off screen.
  var bar = document.querySelector('[data-buybar]');
  var ctas = document.querySelectorAll('[data-cta]');
  if (bar && ctas.length && 'IntersectionObserver' in window) {
    document.body.classList.add('has-buybar');
    var visible = new Set();
    var update = function () {
      var past = ctas[0].getBoundingClientRect().bottom < 0;
      bar.classList.toggle('show', past && visible.size === 0);
    };
    var ctaObserver = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) visible.add(en.target); else visible.delete(en.target); });
      update();
    });
    ctas.forEach(function (el) { ctaObserver.observe(el); });
    window.addEventListener('scroll', update, { passive: true });
  }

  // Gentle reveal on scroll; skipped when the user prefers reduced motion.
  var items = document.querySelectorAll('.reveal');
  if (!('IntersectionObserver' in window) || matchMedia('(prefers-reduced-motion: reduce)').matches) {
    items.forEach(function (el) { el.classList.add('in'); });
    return;
  }
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) {
      if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
    });
  }, { rootMargin: '0px 0px -6% 0px', threshold: 0.06 });
  items.forEach(function (el) { io.observe(el); });
})();
