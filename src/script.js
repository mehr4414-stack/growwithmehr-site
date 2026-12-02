// Grow With Mehr v2 — menu, service filter, old-anchor redirects, Fiverr click tracking
(function () {
  var btn = document.querySelector('.menu-btn'), nav = document.getElementById('nav');
  if (btn && nav) btn.addEventListener('click', function () {
    var o = nav.classList.toggle('open'); btn.setAttribute('aria-expanded', o ? 'true' : 'false');
  });

  // old /services.html#music style links -> new gig pages
  if (location.hash) {
    var t = document.getElementById(location.hash.slice(1));
    if (t && t.getAttribute('data-go')) location.replace(t.getAttribute('data-go'));
  }

  var tabs = document.querySelectorAll('.tabs button'), list = document.getElementById('gigs');
  Array.prototype.forEach.call(tabs, function (b) {
    b.addEventListener('click', function () {
      var f = b.getAttribute('data-f');
      Array.prototype.forEach.call(tabs, function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
      Array.prototype.forEach.call(list.children, function (li) {
        li.hidden = !(f === 'all' || li.getAttribute('data-cat') === f);
      });
    });
  });

  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href*="fiverr.com/mehrali155"]');
    if (a && typeof window.gtag === 'function') {
      window.gtag('event', 'fiverr_click', { gig: a.getAttribute('data-gig') || 'profile', page: location.pathname });
    }
  });
})();
