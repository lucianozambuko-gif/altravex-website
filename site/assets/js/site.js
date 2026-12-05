/* Altravex: scroll reveals and header state. Pure progressive enhancement. */
(function () {
  var groups = ['.section-head', '.divisions > .division-card', '.pillars > div', '.services li', '.steps > div',
    '.sectors > div', '.split > div', '.partners > .partner', '.sec-grid > .sec-col', '.contact-list li',
    '.cta h2', '.cta .actions', '.form', '.founder-mark'];
  var els = [];
  groups.forEach(function (sel) {
    document.querySelectorAll(sel).forEach(function (el) {
      if (el.closest('.hero, .div-hero')) return;
      var i = Array.prototype.indexOf.call(el.parentNode.children, el);
      el.classList.add('reveal'); el.style.setProperty('--i', Math.min(i, 6)); els.push(el);
    });
  });
  document.querySelectorAll('.motif').forEach(function (m) { els.push(m); });
  if (!('IntersectionObserver' in window)) { els.forEach(function (e) { e.classList.add('in'); }); return; }
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.12 });
  els.forEach(function (e) { io.observe(e); });

  var h = document.querySelector('.site-header');
  var onScroll = function () { h.classList.toggle('scrolled', window.scrollY > 8); };
  window.addEventListener('scroll', onScroll, { passive: true }); onScroll();
})();
