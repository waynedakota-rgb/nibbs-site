#!/usr/bin/env python3
"""Check the Android pages under android/: the Android app and the Play listing link only here.

Fails if a page has a site menu or footer, links anywhere on nibbs.app outside /android/,
links to the web app, or says anything about the web app, a browser, a computer,
buying on the website, or typed prices. Exit 1 on any problem.
android/join/ (tree invites) and android/get/ (download link) are written by hand; the other
pages come from tools/build-android-pages.py.
Run from the repo root: python3 tools/check-android-pages.py
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
BANNED_TEXT = [
    (r'app\.nibbs\.app', 'web app address'),
    (r'\bweb\s*app\b|\bwebsite purchase|\bon the website\b|\bon the web\b', 'web app or web buying'),
    (r'\bbrowser\b', 'browser'),
    (r'\bcomputers?\b', 'computer'),
    (r'\bstripe\b|\bcheckout\b', 'web payment words'),
    (r'\$\s?\d', 'typed price'),
    (r'\biphone\b|\bhome screen\b|\bsafari\b', 'iPhone web app'),
]
# Exact phrases that are fine on an Android page: they describe this website's own visit
# counts and past iPhone test sign-ins, not the web app or buying on the web.
ALLOWED_PHRASES = [
    'the site you came from, your browser and device type',
    'A few early iPhone testers signed in with Apple',
    'Sign in with Apple during our iPhone test',
]
ALLOWED_EXTERNAL = ('mailto:', 'https://policies.google.com/', 'https://play.google.com/', 'https://myaccount.google.com/permissions', 'https://developers.google.com/terms/api-services-user-data-policy')
problems = []
pages = sorted((ROOT / 'android').glob('**/*.html'))
if not pages:
    sys.exit('no pages under android/')
for p in pages:
    rel = p.relative_to(ROOT)
    html = p.read_text()
    text = re.sub(r'<!--.*?-->', ' ', html, flags=re.S)
    if re.search(r'<nav\b', text): problems.append(f'{rel}: has a site menu (<nav>)')
    if re.search(r'<footer\b', text): problems.append(f'{rel}: has a footer')
    for href in re.findall(r'<a\b[^>]*href="([^"]+)"', text):
        if href.startswith(ALLOWED_EXTERNAL):
            continue
        if href.startswith('https://nibbs.app/android/') or href.startswith('/android/') or href.startswith('../'):
            target = href if not href.startswith('../') else '/android/' + href[3:]
            if not target.startswith('/android/') and not target.startswith('https://nibbs.app/android/'):
                problems.append(f'{rel}: links outside /android/: {href}')
            continue
        problems.append(f'{rel}: links outside /android/: {href}')
    visible = re.sub(r'<script.*?</script>|<head>.*?</head>', ' ', text, flags=re.S)
    visible = re.sub(r'<[^>]+>', ' ', visible)
    for ok in ALLOWED_PHRASES:
        visible = visible.replace(ok, ' ')
    for rx, why in BANNED_TEXT:
        for m in re.finditer(rx, visible, re.I):
            problems.append(f'{rel}: {why}: "{visible[max(0,m.start()-40):m.end()+40].strip()}"')
# Scripts on the Android pages (invite and download pages) must not send anyone to the web app.
for js in sorted((ROOT / 'android').glob('**/*.js')):
    if re.search(r'app\.nibbs\.app', js.read_text()):
        problems.append(f'{js.relative_to(ROOT)}: web app address in a script')
for line in problems:
    print('PROBLEM', line)
print(f'{"FAIL" if problems else "PASS"}: {len(pages)} pages, {len(problems)} problems')
sys.exit(1 if problems else 0)
