/* ==========================================================================
   ARS UK Ltd — site behaviour
   Vanilla JS, no dependencies beyond the Bootstrap bundle already on the page.
   Every feature degrades gracefully: without JS the site is still readable,
   navigable and the contact form still submits.
   ========================================================================== */
(function () {
  'use strict';

  var reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---------------------------------------------------------------- theme -- */
  var THEME_KEY = 'ars-theme';

  function storedTheme() {
    try { return localStorage.getItem(THEME_KEY); } catch (e) { return null; }
  }

  function applyTheme(theme) {
    document.documentElement.setAttribute('data-bs-theme', theme);
    document.querySelectorAll('[data-theme-toggle]').forEach(function (btn) {
      var isDark = theme === 'dark';
      btn.setAttribute('aria-pressed', String(isDark));
      btn.setAttribute('title', isDark ? 'Switch to light theme' : 'Switch to dark theme');
      var icon = btn.querySelector('i');
      if (icon) icon.className = isDark ? 'bi bi-sun-fill' : 'bi bi-moon-stars-fill';
    });
  }

  function applyInitialTheme() {
    var saved = storedTheme();
    var system = window.matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
    applyTheme(saved || system);
  }

  function initThemeToggles() {
    applyInitialTheme(); // re-run so the toggle icons pick up the current state
    document.querySelectorAll('[data-theme-toggle]').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var next = document.documentElement.getAttribute('data-bs-theme') === 'dark' ? 'light' : 'dark';
        applyTheme(next);
        try { localStorage.setItem(THEME_KEY, next); } catch (e) { /* private mode */ }
      });
    });

    // Follow the OS while the visitor has not made an explicit choice.
    window.matchMedia('(prefers-color-scheme: dark)').addEventListener('change', function (e) {
      if (!storedTheme()) applyTheme(e.matches ? 'dark' : 'light');
    });
  }

  /* --------------------------------------------------------------- header -- */
  function initHeader() {
    var header = document.querySelector('.site-header');
    if (!header) return;

    var onScroll = function () {
      header.classList.toggle('is-stuck', window.scrollY > 8);
    };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });

    // Close the mobile menu after tapping a link.
    var collapse = document.getElementById('mainNav');
    if (collapse) {
      collapse.querySelectorAll('.nav-link:not(.dropdown-toggle), .dropdown-item').forEach(function (link) {
        link.addEventListener('click', function () {
          if (collapse.classList.contains('show') && window.bootstrap) {
            bootstrap.Collapse.getOrCreateInstance(collapse).hide();
          }
        });
      });
    }
  }

  /* --------------------------------------------------------- scroll reveal -- */
  function initReveal() {
    var items = document.querySelectorAll('.reveal');
    if (!items.length) return;

    if (reduceMotion || !('IntersectionObserver' in window)) {
      items.forEach(function (el) { el.classList.add('is-visible'); });
      return;
    }

    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        var el = entry.target;
        var delay = parseInt(el.dataset.revealDelay || '0', 10);
        setTimeout(function () { el.classList.add('is-visible'); }, delay);
        observer.unobserve(el);
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.12 });

    items.forEach(function (el) { observer.observe(el); });
  }

  /* -------------------------------------------------------------- counters -- */
  function initCounters() {
    var counters = document.querySelectorAll('[data-count-to]');
    if (!counters.length) return;

    var run = function (el) {
      var target = parseFloat(el.dataset.countTo);
      var suffix = el.dataset.countSuffix || '';
      var prefix = el.dataset.countPrefix || '';
      if (reduceMotion) { el.textContent = prefix + target + suffix; return; }

      var start = performance.now();
      var duration = 1400;
      var tick = function (now) {
        var p = Math.min((now - start) / duration, 1);
        var eased = 1 - Math.pow(1 - p, 3);
        el.textContent = prefix + Math.round(target * eased) + suffix;
        if (p < 1) requestAnimationFrame(tick);
      };
      requestAnimationFrame(tick);
    };

    if (!('IntersectionObserver' in window)) {
      counters.forEach(run);
      return;
    }
    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        run(entry.target);
        observer.unobserve(entry.target);
      });
    }, { threshold: 0.5 });
    counters.forEach(function (el) { observer.observe(el); });
  }

  /* ------------------------------------------------------ portfolio filter -- */
  function initPortfolio() {
    var bar = document.querySelector('[data-filter-bar]');
    var cards = document.querySelectorAll('[data-category]');
    if (!bar || !cards.length) return;

    var count = document.querySelector('[data-filter-count]');

    var setFilter = function (value) {
      var shown = 0;
      cards.forEach(function (card) {
        var match = value === 'all' || card.dataset.category === value;
        card.classList.toggle('is-hidden', !match);
        if (match) shown++;
      });
      if (count) {
        count.textContent = shown + (shown === 1 ? ' project' : ' projects');
      }
    };

    bar.addEventListener('click', function (event) {
      var btn = event.target.closest('.filter-btn');
      if (!btn) return;
      bar.querySelectorAll('.filter-btn').forEach(function (b) {
        b.classList.toggle('is-active', b === btn);
        b.setAttribute('aria-pressed', String(b === btn));
      });
      setFilter(btn.dataset.filter);
    });

    setFilter('all');

    // Lightbox — reuses one Bootstrap modal for every card.
    var modalEl = document.getElementById('projectModal');
    if (!modalEl || !window.bootstrap) return;
    var modal = new bootstrap.Modal(modalEl);

    document.querySelectorAll('[data-project-open]').forEach(function (trigger) {
      var card = trigger.closest('.project-card') || trigger;
      trigger.addEventListener('click', function () {
        var img = card.querySelector('img');
        modalEl.querySelector('[data-modal-img]').src = img ? img.src : '';
        modalEl.querySelector('[data-modal-img]').alt = img ? img.alt : '';
        modalEl.querySelector('[data-modal-title]').textContent = trigger.dataset.title || '';
        modalEl.querySelector('[data-modal-cat]').textContent = trigger.dataset.catLabel || '';
        modalEl.querySelector('[data-modal-desc]').textContent = trigger.dataset.desc || '';
        modalEl.querySelector('[data-modal-scope]').textContent = trigger.dataset.scope || '';
        modal.show();
      });
    });
  }

  /* ------------------------------------------------------------------ form -- */
  function initForms() {
    document.querySelectorAll('.needs-validation').forEach(function (form) {
      form.addEventListener('submit', function (event) {
        if (!form.checkValidity()) {
          event.preventDefault();
          event.stopPropagation();
          var firstInvalid = form.querySelector(':invalid');
          if (firstInvalid) firstInvalid.focus();
        } else if (form.dataset.demo === 'true') {
          // No backend is wired up yet — show a confirmation instead of a 405.
          event.preventDefault();
          var note = form.querySelector('[data-form-success]');
          if (note) {
            note.classList.remove('d-none');
            note.focus();
            note.scrollIntoView({ behavior: reduceMotion ? 'auto' : 'smooth', block: 'center' });
          }
          form.reset();
          form.classList.remove('was-validated');
          return;
        }
        form.classList.add('was-validated');
      });
    });
  }

  /* -------------------------------------------------------------- to top --- */
  function initToTop() {
    var btn = document.querySelector('.to-top');
    if (!btn) return;
    var onScroll = function () {
      btn.classList.toggle('is-visible', window.scrollY > 600);
    };
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
    btn.addEventListener('click', function () {
      window.scrollTo({ top: 0, behavior: reduceMotion ? 'auto' : 'smooth' });
    });
  }

  /* ------------------------------------------------------------ misc bits --- */
  function initYear() {
    document.querySelectorAll('[data-year]').forEach(function (el) {
      el.textContent = String(new Date().getFullYear());
    });
  }

  document.addEventListener('DOMContentLoaded', function () {
    initThemeToggles();
    initHeader();
    initReveal();
    initCounters();
    initPortfolio();
    initForms();
    initToTop();
    initYear();
  });

  // Paint the theme as early as possible to avoid a light flash on dark screens.
  applyInitialTheme();
})();
