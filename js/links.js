/* links.html: switch between the English and Arabic panels.
   Without JavaScript both panels are shown, one after the other.
   Opens in Arabic for /links.html#ar or when the browser's first language is Arabic. */
(function () {
  'use strict';
  var panels = { en: document.getElementById('links-en'), ar: document.getElementById('links-ar') };
  var buttons = document.querySelectorAll('.links-lang-btn');
  if (!panels.en || !panels.ar || !buttons.length) return;

  function show(lang) {
    Object.keys(panels).forEach(function (k) { panels[k].hidden = k !== lang; });
    buttons.forEach(function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-lang') === lang)); });
    document.documentElement.lang = lang;
    document.documentElement.dir = lang === 'ar' ? 'rtl' : 'ltr';
  }

  buttons.forEach(function (b) {
    b.addEventListener('click', function () {
      var lang = b.getAttribute('data-lang');
      show(lang);
      history.replaceState(null, '', lang === 'ar' ? '#ar' : '#en');
    });
  });

  var start = location.hash === '#ar' ? 'ar'
    : location.hash === '#en' ? 'en'
    : ((navigator.language || '').toLowerCase().indexOf('ar') === 0 ? 'ar' : 'en');
  show(start);
})();
