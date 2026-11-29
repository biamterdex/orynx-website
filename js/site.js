/* Orynx Robotics: shared behaviour for every page (menu, header on scroll). */
(function () {
  'use strict';

  var toggle = document.getElementById('navToggle');
  var menu = document.getElementById('navMenu');

  if (toggle && menu) {
    var setOpen = function (open) {
      menu.classList.toggle('active', open);
      toggle.classList.toggle('open', open);
      toggle.setAttribute('aria-expanded', String(open));
      var label = open ? toggle.getAttribute('data-label-close') : toggle.getAttribute('data-label-open');
      if (label) toggle.setAttribute('aria-label', label);
    };

    toggle.addEventListener('click', function () {
      setOpen(!menu.classList.contains('active'));
    });

    menu.querySelectorAll('a').forEach(function (link) {
      link.addEventListener('click', function () { setOpen(false); });
    });

    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && menu.classList.contains('active')) {
        setOpen(false);
        toggle.focus();
      }
    });
  }

  var header = document.querySelector('.navbar');
  if (header) {
    var onScroll = function () {
      header.classList.toggle('scrolled', window.scrollY > 50);
    };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }
})();
