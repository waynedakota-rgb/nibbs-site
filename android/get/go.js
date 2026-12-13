// Runs in <head> before the page shows: only Android visitors stay on this page.
// Any other device goes to the home page.
(function () {
  'use strict';
  if (!/Android/i.test(navigator.userAgent || '')) {
    window.location.replace('/');
  }
})();
