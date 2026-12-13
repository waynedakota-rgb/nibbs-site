// Android invite page: fills in the code and points the button at Nibbs, or Google Play
// if Nibbs isn't installed.
(function () {
  'use strict';
  var ALPHABET = 'BCDFGHJKLMNPQRSTVWXZ'; // same letters as src/trees/rules.ts in nibbs-app
  var PACKAGE = 'com.nibbsapp.planner';
  var PLAY = 'https://play.google.com/store/apps/details?id=' + PACKAGE +
    '&referrer=utm_source%3Dnibbs.app%26utm_medium%3Dandroid_invite%26utm_campaign%3Dtree_invite';

  function clean(raw) {
    var out = '';
    var s = String(raw || '').toUpperCase();
    for (var i = 0; i < s.length && out.length < 6; i++) {
      if (ALPHABET.indexOf(s.charAt(i)) !== -1) out += s.charAt(i);
    }
    return out.length === 6 ? out : null;
  }

  var params = new URLSearchParams(window.location.search);
  var code = clean(params.get('c') || params.get('code') || window.location.hash.replace(/^#/, ''));

  if (code) {
    var el = document.getElementById('code');
    el.textContent = code;
    el.setAttribute('aria-label', 'Join code ' + code.split('').join(' '));
    document.getElementById('has-code').hidden = false;
  } else {
    document.getElementById('no-code').hidden = false;
  }

  // Chrome on Android: open nibbs://plant-tree?code=... in the app, or fall back to Play.
  var primary = document.getElementById('primary');
  primary.href = 'intent://plant-tree' + (code ? '?code=' + code : '') +
    '#Intent;scheme=nibbs;package=' + PACKAGE +
    ';S.browser_fallback_url=' + encodeURIComponent(PLAY) + ';end';
  primary.textContent = 'Open in Nibbs';

  var alt = document.getElementById('alt');
  var a = document.createElement('a');
  a.href = PLAY;
  a.textContent = 'Get it free on Google Play';
  alt.appendChild(document.createTextNode('No Nibbs yet? '));
  alt.appendChild(a);
  alt.appendChild(document.createTextNode('.'));
})();
