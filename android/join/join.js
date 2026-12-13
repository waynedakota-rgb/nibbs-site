// Runs in <head> before the page shows: only Android visitors stay on this page.
// Any other device goes to the regular invite page with the same code.
(function () {
  'use strict';
  if (!/Android/i.test(navigator.userAgent || '')) {
    window.location.replace('/join/' + window.location.search + window.location.hash);
  }
})();
