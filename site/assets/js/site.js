/* Altravex: motion layer. Progressive enhancement; content is visible without JS. */
(function () {
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // 1. Headlines: split into words that rise in turn
  document.querySelectorAll('.hero h1, .div-hero h1').forEach(function (h) {
    var k = 0;
    (function walk(node) {
      Array.prototype.slice.call(node.childNodes).forEach(function (n) {
        if (n.nodeType === 3) {
          var frag = document.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach(function (part) {
            if (!part) return;
            if (/^\s+$/.test(part)) { frag.appendChild(document.createTextNode(part)); return; }
            var w = document.createElement('span'); w.className = 'w';
            var i = document.createElement('i'); i.textContent = part; i.style.setProperty('--k', k++);
            w.appendChild(i); frag.appendChild(w);
          });
          n.parentNode.replaceChild(frag, n);
        } else if (n.nodeType === 1) { walk(n); }
      });
    })(h);
  });

  // 2. Home hero: cycle the three verbs
  var verbs = document.querySelectorAll('.verb');
  if (verbs.length) {
    var v = 0;
    setTimeout(function tick() {
      verbs.forEach(function (el, i) { el.classList.toggle('on', i === v); });
      v = (v + 1) % verbs.length; setTimeout(tick, 2200);
    }, 1400);
  }

  // 3. Floating chevrons in hero bands
  document.querySelectorAll('.hero, .div-hero').forEach(function (h) {
    ['c1', 'c2', 'c3'].forEach(function (c) { var d = document.createElement('span'); d.className = 'chev ' + c; d.setAttribute('aria-hidden', 'true'); h.appendChild(d); });
  });

  // 4. Scroll reveals
  var groups = ['.section-head', '.divisions > .division-card', '.pillars > div', '.services li', '.steps > div',
    '.sectors > div', '.split > div', '.partners > .partner', '.sec-grid > .sec-col', '.contact-list li',
    '.cta h2', '.cta .actions', '.form', '.founder-mark', '.stats .stat'];
  var els = [];
  groups.forEach(function (sel) {
    document.querySelectorAll(sel).forEach(function (el) {
      if (el.closest('.hero, .div-hero')) return;
      var i = Array.prototype.indexOf.call(el.parentNode.children, el);
      el.classList.add('reveal'); el.style.setProperty('--i', Math.min(i, 6)); els.push(el);
    });
  });
  document.querySelectorAll('.motif').forEach(function (m) { els.push(m); });

  // 4b. Puzzle: tiles of each grid fly in from outside their position and lock together
  ['.pillars', '.divisions', '.sectors', '.partners', '.sec-grid', '.steps', '.stats .wrap'].forEach(function (gs) {
    document.querySelectorAll(gs).forEach(function (grid) {
      var kids = Array.prototype.slice.call(grid.children); if (!kids.length) return;
      var gr = grid.getBoundingClientRect(), cx = gr.left + gr.width / 2, cy = gr.top + gr.height / 2;
      kids.forEach(function (el, i) {
        var r = el.getBoundingClientRect(), dx = (r.left + r.width / 2) - cx, dy = (r.top + r.height / 2) - cy;
        var mag = Math.max(Math.hypot(dx, dy), 1), push = 170;
        var px = dx / mag * push, py = dy / mag * push + 30;
        if (Math.abs(dx) < 5 && Math.abs(dy) < 5) { py = 80; }
        el.classList.add('puzzle');
        el.style.setProperty('--px', px.toFixed(0) + 'px'); el.style.setProperty('--py', py.toFixed(0) + 'px');
        el.style.setProperty('--rot', ((i % 2 ? 1 : -1) * (2 + (i % 3))) + 'deg');
        if (!el.classList.contains('reveal')) { el.classList.add('reveal'); el.style.setProperty('--i', Math.min(i, 6)); els.push(el); }
      });
    });
  });

  // 5. Count-up numbers
  function countUp(el) {
    var end = +el.getAttribute('data-count'), suf = el.getAttribute('data-suffix') || '', t0 = null, dur = 1400;
    if (reduce) { el.textContent = end + suf; return; }
    function step(t) { if (!t0) t0 = t; var p = Math.min((t - t0) / dur, 1); el.textContent = Math.round(end * (1 - Math.pow(1 - p, 3))) + suf; if (p < 1) requestAnimationFrame(step); }
    el.textContent = '0' + suf; requestAnimationFrame(step);
  }

  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        en.target.classList.add('in');
        en.target.querySelectorAll && en.target.querySelectorAll('[data-count]').forEach(countUp);
        io.unobserve(en.target);
      });
    }, { rootMargin: '0px 0px -6% 0px', threshold: 0.1 });
    els.forEach(function (e) { io.observe(e); });
  } else { els.forEach(function (e) { e.classList.add('in'); }); }

  // 6. Cursor spotlight on cards
  document.querySelectorAll('.division-card, .partner').forEach(function (c) {
    c.addEventListener('mousemove', function (e) {
      var r = c.getBoundingClientRect();
      c.style.setProperty('--mx', (e.clientX - r.left) + 'px'); c.style.setProperty('--my', (e.clientY - r.top) + 'px');
    });
  });

  // 7. Hero parallax with the mouse
  if (!reduce) {
    document.querySelectorAll('.hero, .div-hero').forEach(function (h) {
      var g = h.querySelector('.hero-geo'); if (!g) return;
      h.addEventListener('mousemove', function (e) {
        var r = h.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
        g.style.transform = 'translate(' + (x * -24) + 'px,' + (y * -16) + 'px)';
      });
    });
  }

  // 8. Header shadow on scroll
  var h = document.querySelector('.site-header');
  var onScroll = function () { h.classList.toggle('scrolled', window.scrollY > 8); };
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
})();
