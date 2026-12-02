// Study tree invite: nibbs.app/join/?c=CODE (or /join/CODE through 404.html).
// Android opens the installed app, or Google Play if it isn't installed.
// iPhone, iPad and computers open the Nibbs web app with the code filled in.
(function () {
  'use strict';
  var ALPHABET = 'BCDFGHJKLMNPQRSTVWXZ'; // same letters as src/trees/rules.ts in nibbs-app
  var WEB_APP = 'https://app.nibbs.app';
  var PACKAGE = 'com.nibbsapp.planner';
  var PLAY = 'https://play.google.com/store/apps/details?id=' + PACKAGE +
    '&referrer=utm_source%3Dnibbs.app%26utm_medium%3Dinvite%26utm_campaign%3Dtree_invite';

  function clean(raw) {
    var out = '';
    var s = String(raw || '').toUpperCase();
    for (var i = 0; i < s.length && out.length < 6; i++) {
      if (ALPHABET.indexOf(s.charAt(i)) !== -1) out += s.charAt(i);
    }
    return out.length === 6 ? out : null;
  }

  function readCode() {
    var q = new URLSearchParams(window.location.search).get('c');
    if (q) return clean(q);
    var h = window.location.hash.replace(/^#/, '');
    return h ? clean(h) : null;
  }

  var code = readCode();
  var ua = navigator.userAgent || '';
  var android = /Android/i.test(ua);

  var webUrl = WEB_APP + '/plant-tree' + (code ? '?code=' + code : '');
  // Chrome on Android: open nibbs://plant-tree?code=… in the app, or fall back to Play.
  var intentUrl = 'intent://plant-tree' + (code ? '?code=' + code : '') +
    '#Intent;scheme=nibbs;package=' + PACKAGE +
    ';S.browser_fallback_url=' + encodeURIComponent(PLAY) + ';end';

  var primary = document.getElementById('primary');
  var alt = document.getElementById('alt');

  if (code) {
    document.getElementById('code').textContent = code;
    document.getElementById('code').setAttribute('aria-label', 'Join code ' + code.split('').join(' '));
    document.getElementById('has-code').hidden = false;
  } else {
    document.getElementById('no-code').hidden = false;
  }

  function link(href, text) {
    var a = document.createElement('a');
    a.href = href;
    a.textContent = text;
    return a;
  }

  if (android) {
    primary.href = intentUrl;
    primary.textContent = 'Open in Nibbs';
    alt.appendChild(document.createTextNode('No Nibbs yet? '));
    alt.appendChild(link(PLAY, 'Get it on Google Play'));
    alt.appendChild(document.createTextNode('. Or '));
    alt.appendChild(link(webUrl, 'use Nibbs in your browser'));
    alt.appendChild(document.createTextNode('.'));
  } else {
    primary.href = webUrl;
    primary.textContent = 'Open Nibbs';
    alt.appendChild(document.createTextNode('Nibbs runs in your browser on iPhone, iPad and computers. On Android? '));
    alt.appendChild(link(PLAY, 'Get it on Google Play'));
    alt.appendChild(document.createTextNode('.'));
  }
})();
