/* Orynx Robotics: renders article lists from /insights/index.json or /ar/insights/index.json.
   - <ul id="articleList" data-index="..." data-lang="en|ar">   full list, newest first (Insights pages)
   - <div id="latestArticle" data-index="..." data-lang="...">  newest article only (links.html)
   Built with textContent / setAttribute only: nothing from the JSON is parsed as HTML. */
(function () {
  'use strict';

  var SAFE_PATH = /^\/[A-Za-z0-9._\/-]*$/;

  function formatDate(iso, lang) {
    var d = new Date(iso);
    if (isNaN(d)) return '';
    try {
      // Western digits in Arabic too (nu-latn), Gulf month names.
      return new Intl.DateTimeFormat(lang === 'ar' ? 'ar-OM-u-nu-latn' : 'en-GB',
        { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'Asia/Muscat' }).format(d);
    } catch (e) {
      return iso.slice(0, 10);
    }
  }

  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text) n.textContent = text;
    return n;
  }

  function card(a, lang, readLabel, tag) {
    var item = el(tag || 'li', 'insight-card');
    var link = el('a', 'insight-link');
    link.setAttribute('href', a.path);
    if (a.image && SAFE_PATH.test(a.image)) {
      var img = el('img', 'insight-img');
      img.setAttribute('src', a.image);
      img.setAttribute('alt', a.image_alt || '');
      img.setAttribute('width', '1200');
      img.setAttribute('height', '630');
      img.setAttribute('loading', 'lazy');
      img.setAttribute('decoding', 'async');
      link.appendChild(img);
    }
    var body = el('div', 'insight-body');
    var meta = el('p', 'insight-meta');
    var time = el('time', null, formatDate(a.published, lang));
    time.setAttribute('datetime', a.published);
    meta.appendChild(time);
    if (a.sample) meta.appendChild(el('span', 'badge-soon', lang === 'ar' ? 'نموذج' : 'Sample'));
    body.appendChild(meta);
    body.appendChild(el('h2', 'insight-title', a.title));
    if (a.description) body.appendChild(el('p', 'insight-desc', a.description));
    if (readLabel) body.appendChild(el('span', 'insight-more', readLabel));
    link.appendChild(body);
    item.appendChild(link);
    return item;
  }

  function load(url) {
    return fetch(url, { cache: 'no-cache' })
      .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
      .then(function (data) {
        var list = (data && Array.isArray(data.articles)) ? data.articles : [];
        return list
          .filter(function (a) { return a && a.title && typeof a.path === 'string' && SAFE_PATH.test(a.path) && a.published; })
          .sort(function (a, b) { return new Date(b.published) - new Date(a.published); });
      });
  }

  var listEl = document.getElementById('articleList');
  if (listEl) {
    var lang = listEl.getAttribute('data-lang') || 'en';
    load(listEl.getAttribute('data-index')).then(function (articles) {
      listEl.textContent = '';
      if (!articles.length) {
        listEl.appendChild(el('li', 'insight-status', listEl.getAttribute('data-empty')));
        return;
      }
      articles.forEach(function (a) {
        listEl.appendChild(card(a, lang, listEl.getAttribute('data-read')));
      });
    }).catch(function () {
      listEl.textContent = '';
      listEl.appendChild(el('li', 'insight-status', listEl.getAttribute('data-empty')));
    });
  }

  document.querySelectorAll('[data-latest-article]').forEach(function (box) {
    var lang = box.getAttribute('data-lang') || 'en';
    load(box.getAttribute('data-index')).then(function (articles) {
      if (!articles.length) return;
      box.textContent = '';
      box.appendChild(card(articles[0], lang, box.getAttribute('data-read'), 'div'));
      box.hidden = false;
      if (box.parentElement && box.parentElement.classList.contains('links-latest')) box.parentElement.hidden = false;
    }).catch(function () { /* keep the block hidden */ });
  });
})();
