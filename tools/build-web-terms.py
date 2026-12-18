#!/usr/bin/env python3
"""Build the web Terms page, nibbs.app/web-terms/, from terms.html.

The web app (app.nibbs.app) and this website's menus link to /web-terms/. terms.html stays
as it is for older Android builds that still open it, so it says nothing about buying on
the website. The Android app and Google Play link to /android/terms/ (build-android-pages.py).

The web page is terms.html with the "Premium and ads" paragraph swapped for the web
"Plans and ads" section below. Each change must match terms.html exactly, or this stops.

Run from the repo root:  python3 tools/build-web-terms.py
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

# Web Plans section. W1, W2, W4 to W8 approved by Dakota 2026-12-12 ("Approve all").
# W3 is reworded for Stripe Managed Payments (Link sells the plan) and W9 (cancel) was held
# until Manage plan existed: both need Dakota's yes before this page is published.
WEB_PLANS = """<h2>Plans and ads</h2>
<p>Nibbs comes in three plans: Bronze, Silver and Gold.</p>
<p>Bronze is free. Silver and Gold are subscriptions, billed monthly or yearly. The Plans page shows what each one includes.</p>
<p>When you buy on the website, you pay through Link, Stripe's checkout service, which sells the plan for us. The checkout page shows the price, and any tax, before you pay. Link emails your receipt.</p>
<p>Your plan renews until you cancel.</p>
<p><strong>To cancel:</strong> open Settings, then Plans, then Manage plan. If you cancel, you keep your plan until the end of the time you paid for.</p>
<p>Plans bought on the website are not refundable, except where the law requires.</p>
<p>If you're 13 to 17, you can buy a plan too. If you use someone else's card, check with them first.</p>
<p>If you bought in Google Play, cancel in Google Play, not here. Deleting your Nibbs account doesn't cancel a Google Play subscription. Cancel it in Google Play first.</p>
<p>Website purchases are available in some countries only.</p>
<p>Nibbs on Android shows ads on Bronze. Teens only get non-personalized ads. Adults (18+) get personalized ads only if they allow them. Adults can opt out any time in Settings, Ads privacy, Do Not Sell or Share My Personal Information.</p>
"""

EDITS = [
    # (old, new): each old must appear exactly once in terms.html.
    ('<link rel="stylesheet" href="style.css">', '<link rel="stylesheet" href="/style.css">'),
    ('href="images/favicon-32.png"', 'href="/images/favicon-32.png"'),
    ('href="images/apple-touch-icon.png"', 'href="/images/apple-touch-icon.png"'),
    ('<link rel="canonical" href="https://nibbs.app/terms.html">', '<link rel="canonical" href="https://nibbs.app/web-terms/">'),
    ('<meta property="og:url" content="https://nibbs.app/terms.html">', '<meta property="og:url" content="https://nibbs.app/web-terms/">'),
    ('<a class="brand" href="./"><img src="images/nibbs-icon-96.png"', '<a class="brand" href="/"><img src="/images/nibbs-icon-96.png"'),
    ('<nav aria-label="Main"><a href="about.html">About</a><a href="support.html">Support</a></nav>',
     '<nav aria-label="Main"><a href="/about.html">About</a><a href="/support.html">Support</a></nav>'),
    ('<nav aria-label="Footer"><a href="privacy.html">Privacy</a><a href="/web-terms/">Terms</a><a href="delete-account.html">Delete account</a></nav>',
     '<nav aria-label="Footer"><a href="/privacy.html">Privacy</a><a href="/web-terms/">Terms</a><a href="/delete-account.html">Delete account</a></nav>'),
    ('<p class="updated">Last updated December 1, 2026</p>', '<p class="updated">Last updated December 16, 2026</p>'),
    ('as described in our <a href="privacy.html">Privacy policy</a>', 'as described in our <a href="/privacy.html">Privacy policy</a>'),
]


def main():
    html = (ROOT / 'terms.html').read_text()
    for old, new in EDITS:
        if html.count(old) != 1:
            sys.exit(f'terms.html: expected exactly one match for: {old[:70]}...')
        html = html.replace(old, new)
    sec = re.search(r'<h2>Premium and ads</h2>\n<p>.*?</p>\n', html, re.S)
    if not sec:
        sys.exit('terms.html: Premium and ads section not found')
    html = html.replace(sec.group(0), WEB_PLANS)
    html = html.replace('<body>\n', '<body>\n<!-- Web Terms, made by tools/build-web-terms.py from /terms.html. Do not edit by hand. -->\n', 1)
    if re.search(r'href="(?!/|https://|mailto:|#)', html):
        sys.exit('web-terms: a relative link is left; it would break under /web-terms/')
    out = ROOT / 'web-terms' / 'index.html'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html)
    print('wrote', out.relative_to(ROOT))


if __name__ == '__main__':
    main()
