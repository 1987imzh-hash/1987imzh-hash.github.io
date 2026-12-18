/* links.json의 affiliate_url이 채워지면 쿠팡 파트너스 링크로 자동 교체됩니다. */
(function () {
  'use strict';

  var buttons = Array.prototype.slice.call(document.querySelectorAll('[data-coupang-slot]'));
  if (!buttons.length || !window.fetch) return;

  fetch('links.json', { cache: 'no-store' })
    .then(function (res) {
      if (!res.ok) throw new Error('HTTP ' + res.status);
      return res.json();
    })
    .then(function (data) {
      var slots = (data && data.slots) || {};
      var applied = 0;

      buttons.forEach(function (a) {
        var slot = a.getAttribute('data-coupang-slot');
        var entry = slots[slot];
        if (!entry) return;

        if (entry.affiliate_url) {
          a.href = entry.affiliate_url;
          a.setAttribute('rel', 'sponsored nofollow noopener');
          a.setAttribute('data-link-mode', 'affiliate');
          applied += 1;
        } else if (entry.search_url) {
          a.href = entry.search_url;
          a.setAttribute('data-link-mode', 'search');
        }
      });

      document.documentElement.setAttribute(
        'data-coupang-links',
        applied > 0 ? 'affiliate' : 'search'
      );
    })
    .catch(function () {
      /* links.json을 못 읽어도 HTML에 박힌 쿠팡 검색 링크로 그대로 동작합니다. */
    });
})();
