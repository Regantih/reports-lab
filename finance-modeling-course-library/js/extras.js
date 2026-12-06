/* extras.js — Finance Modeling Course Library
   1. Free resources: fills <section id="free-resources" data-chapter="slug">
      from ../data/resources.json. Renders nothing when the file is absent,
      unreadable, or has no items for the chapter.
      Accepted shapes:
        { "<slug>": [ item, ... ], ... }
        [ { "chapter": "<slug>", ...item }, ... ]
        { "chapters": { "<slug>": [ ... ] } }   or   { "resources": [ ... ] }
      Item fields: title, url, source, type (video|article|course), minutes,
      why (or why_it_helps / whyItHelps).
   2. Visuals: sizes animation iframes ([data-autoheight]) to their content.
*/
(function () {
  'use strict';

  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function safeUrl(u) {
    u = String(u || '');
    return /^https?:\/\//i.test(u) ? u : '';
  }
  function itemsFor(data, slug) {
    if (!data) return [];
    if (Array.isArray(data)) return data.filter(function (r) { return r && (r.chapter === slug || r.slug === slug || r.key === slug); });
    if (data.chapters && typeof data.chapters === 'object') return itemsFor(data.chapters, slug);
    if (Array.isArray(data.resources)) return itemsFor(data.resources, slug);
    var v = data[slug];
    return Array.isArray(v) ? v : [];
  }

  var host = document.getElementById('free-resources');
  if (host) {
    var slug = host.getAttribute('data-chapter') || '';
    var key = host.getAttribute('data-key') || '';
    var base = host.getAttribute('data-base') || '../';
    if (slug && window.fetch) {
      fetch(base + 'data/resources.json', { cache: 'no-cache' })
        .then(function (r) { if (!r.ok) throw new Error('none'); return r.json(); })
        .then(function (data) {
          var items = itemsFor(data, slug);
          if (!items.length && key) items = itemsFor(data, key);
          if (!items.length) return;
          var rows = items.map(function (it) {
            var url = safeUrl(it.url || it.link);
            var title = esc(it.title || 'Untitled');
            var type = esc(it.type || '');
            var mins = it.minutes ? esc(it.minutes) + ' min' : '';
            var why = esc(it.why || it.why_it_helps || it.whyItHelps || '');
            var meta = [esc(it.source || ''), type, mins].filter(Boolean).join(' · ');
            return '<li class="free-res__item" data-type="' + type + '">' +
              '<div class="free-res__title">' + (url ? '<a href="' + esc(url) + '" target="_blank" rel="noopener">' + title + ' ↗</a>' : title) + '</div>' +
              (meta ? '<div class="free-res__meta">' + meta + '</div>' : '') +
              (why ? '<p class="free-res__why">' + why + '</p>' : '') +
              '</li>';
          }).join('');
          host.innerHTML = '<div class="learn__eyebrow">Free resources</div>' +
            '<h2 class="learn__title">Watch or read next</h2>' +
            '<ul class="free-res__list">' + rows + '</ul>';
          host.classList.add('free-res', 'learn');
        })
        .catch(function () { /* no resources file: render nothing */ });
    }
  }

  function fit(frame) {
    try {
      var d = frame.contentDocument || (frame.contentWindow && frame.contentWindow.document);
      if (!d || !d.documentElement) return;
      var h = Math.max(d.documentElement.scrollHeight, d.body ? d.body.scrollHeight : 0);
      if (h > 0) frame.style.height = (h + 8) + 'px';
    } catch (e) { /* cross-origin: keep the default height */ }
  }
  document.querySelectorAll('iframe[data-autoheight]').forEach(function (f) {
    fit(f);
    f.addEventListener('load', function () {
      fit(f);
      setTimeout(function () { fit(f); }, 600);
      setTimeout(function () { fit(f); }, 2000);
    });
  });
  window.addEventListener('resize', function () {
    document.querySelectorAll('iframe[data-autoheight]').forEach(fit);
  });
})();
