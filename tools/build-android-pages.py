#!/usr/bin/env python3
"""Build the Android copies of the Nibbs legal and help pages.

The Android app and the Google Play listing link only to pages under nibbs.app/android/.
Those pages have no site menu and no footer links, and they don't mention the web app or
buying on the website. They are made from the main pages (privacy.html, terms.html, ...)
so the two copies stay in step: each change below must match the main page exactly, or
this script stops.

Run from the repo root:  python3 tools/build-android-pages.py
  Add --selling only in the release that starts selling Silver and Gold: it swaps today's
  "Premium and ads" paragraph for the Android "Plans and ads" section below.
Then check:               python3 tools/check-android-pages.py
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

# Android Plans section. Wording approved by Dakota 2026-12-12 ("Approve all"). Goes live only with --selling.
ANDROID_PLANS = """<h2>Plans and ads</h2>
<p>Nibbs comes in three plans: Bronze, Silver and Gold.</p>
<p>Bronze is free and shows ads. If you're 13 to 17, you can turn ads off any time in Settings, Show ads. Teens only get non-personalized ads. Adults (18+) get personalized ads only if they allow them. Adults can opt out any time in Settings, Ads privacy, Do Not Sell or Share My Personal Information.</p>
<p>Silver turns ads off. Gold turns ads off and adds more features. The Plans page in the app lists them.</p>
<p>Silver and Gold are subscriptions. You buy them in the app through Google Play. Google Play shows the price and any free trial before you buy. They renew until you cancel in Google Play.</p>
<p><strong>To cancel:</strong> open Settings, then Plans, then Manage in Google Play. You can also cancel any time in Google Play. If you cancel, you keep your plan until the end of the time you paid for.</p>
<p>Refunds follow Google Play's rules.</p>
<p>If you're 13 to 17, you can buy a plan too. If you use someone else's card, check with them first.</p>
<p>Deleting your Nibbs account doesn't cancel a Google Play subscription. Cancel it in Google Play first.</p>
"""

PAGES = {
    # slug: (source file, title, description, [(old, new), ...])
    'privacy': ('privacy.html', 'Privacy policy | Nibbs',
        'What the Nibbs: Homework Planner Android app collects, why, who sees it, and how to delete it.', [
        ('It covers the Nibbs app. Today Nibbs is on Android, through Google Play, and in your web browser at app.nibbs.app (the web app). If anything',
         'It covers the Nibbs Android app from Google Play. If anything'),
        ('These stay on your phone or in your browser</td>', 'These stay on your phone</td>'),
        ('Collected by Google AdMob when an ad shows, in the Android app only. The web app shows no ads today. A teen',
         'Collected by Google AdMob when an ad shows. A teen'),
        # Notifications row: the web copy covers web reminders and browser push; Android keeps its own text.
        ("On a phone, your everyday reminders are scheduled on the phone itself and don't leave it. In the web app, the reminders you turn on are saved with your account so we can send them on time: when each one is due and the words it shows, such as a homework name. Each one is deleted within a day after it's sent. If you're signed in and notifications are on, a push address for that phone or browser (a random address for sending a notification there) is saved with your account, along with what kind of phone it is. We use it to send your reminders, the alerts a parent turned on for a linked student (for example, a weekly summary or overdue work), and one reminder before an inactive account is deleted. Browser notifications are delivered by your browser's push service (for example, Google's for Chrome). Signing out removes that push address from your account</td>",
         "Your everyday reminders are scheduled on the phone itself and don't leave it. If you're signed in and notifications are on, your phone's push token (a random address for sending a notification to that phone) is saved with your account, along with what kind of phone it is. We use it to send the alerts a parent turned on for a linked student (for example, a weekly summary or overdue work) and one reminder before an inactive account is deleted. Signing out removes it from your account.</td>"),
        ("This website (nibbs.app) and the web app (app.nibbs.app). It hosts the web app, so it handles your browser's requests to load it, including your IP address. This visit counter doesn't count visits to the web app. When you open",
         'This website (nibbs.app). When you open'),
        (" If it was a typo, ask support. In the web app, Nibbs tells you it's for ages 13 and up, saves nothing from that answer, and doesn't open.</li>",
         ' If it was a typo, ask support.</li>'),
        ('and where you bought it. For plans bought on the website, also a customer number from Link</td><td>Google Play, or Link on the website, when you buy or your plan changes</td>',
         'and that you bought it in Google Play</td><td>Google Play, when you buy or your plan changes</td>'),
        ('the purchase details Google Play or Link send it</td>', 'the purchase details Google Play sends it</td>'),
        ("<tr><td>Link, Stripe's checkout service</td><td>Website purchases only: your account email and account ID. At checkout you give Link your payment details directly. We don't see your full card number</td><td>Sells website plans for us, takes the payment and emails receipts. Link's use is covered by its own privacy policy</td></tr>\n", ''),
        # Web Classroom lines (approved by Dakota 2026-12-16, mockup 7) are left out of the Android copy.
        ('Google Classroom, read on your phone or in your browser, saved when you tap Add',
         'Google Classroom, read on your phone, saved when you tap Add'),
        ('<p>Gold members can choose to connect Google Classroom in the Android app or the web app.',
         '<p>Gold members can choose to connect Google Classroom.'),
        ('<p>This reading happens on your phone or in your browser. In the Android app, your Google permission and the name of the Google account you connected stay on your phone. In the web app, Google\'s permission is kept only in that browser tab, for about an hour, and isn\'t saved. Neither is sent to our servers. New assignments wait in "New from school" on that phone or browser. When you tap Add,',
         '<p>This reading happens on your phone. Your Google permission and the name of the Google account you connected stay on your phone and aren\'t sent to our servers. New assignments wait in "New from school" on your phone. When you tap Add,'),
        ('Descriptions and links stay on that phone or browser.</p>', 'Descriptions and links stay on your phone.</p>'),
        # Parent alert email fallback (DRAFT, Dec 31): Android copy names only the phone.
        ('If a parent has no phone or browser set up for alerts,', 'If a parent has no phone set up for alerts,'),
        ("and a parent's alerts when no phone or browser is set up for them</td>", "and a parent's alerts when no phone is set up for them</td>"),
        ('Nibbs hands the permission back to Google and deletes it from that phone or browser. Signing out or deleting your account does the same. In the web app, if the permission has already run out in that tab, remove Nibbs at <a href="https://myaccount.google.com/permissions">myaccount.google.com/permissions</a> to end it. You can also remove',
         'Nibbs hands the permission back to Google and deletes it from your phone. Signing out or deleting your account does the same. You can also remove'),
        # Screenshot import (Android only, Gold). Wording approved by Dakota 2026-12-16 (mockup 8, "Yes").
        ("as listed under 'Who we share it with' below.</p>",
         "as listed under 'Who we share it with' below.</p>\n<p><strong>From a screenshot (Gold):</strong> if you pick or share a screenshot of your assignments, your phone reads the text on it. The screenshot isn't uploaded to us and Nibbs doesn't keep a copy. The assignments you choose to add are saved like homework you type in, and back up to your account when you're signed in.</p>"),
        ('is the only outside ad company in Nibbs.</li>',
         'is the only outside ad company in Nibbs. The Google text reader used for screenshots sends Google its own usage and error data, listed under Who we share it with.</li>'),
        ('<tr><td>Google</td><td>Sign-in only: Google confirms who you are</td><td>Google sign-in</td></tr>\n',
         '<tr><td>Google</td><td>Sign-in only: Google confirms who you are</td><td>Google sign-in</td></tr>\n'
         '<tr><td>Google Play services text reader</td><td>Only if you use From a screenshot: device and app information, a device identifier, performance and error data, and the picture\'s size and format. Not the picture or its text</td><td>Reads the text on your screenshot on your phone. Google uses this data to find problems and see how the reader is used</td></tr>\n'),
        # Tagged-link counting is for web app visits only (Dakota 2026-12-17); the Android copy leaves it out.
        ("<tr><td>How you found us</td><td>Only if you opened the web app from one of our own tagged links, such as a Nibbs post on Facebook or Instagram: the site and the post the link was for, and when you opened it. Your browser keeps this until you sign in, then it's saved once with your account. We don't save the page you came from, your IP address or anything about your device. Nothing is saved for anyone under 13</td><td>The link you opened</td></tr>\n", ''),
        ('<li>Count how many times a day each of our tagged links is opened, and how many new accounts each post brings. We look at totals only, not at who opened a link.</li>\n', ''),
        ('<a href="delete-account.html">', '<a href="../delete-account/">'),
    ]),
    'terms': ('terms.html', 'Terms of use | Nibbs',
        'The terms of use for the Nibbs: Homework Planner Android app, made by Vectrix LLC.', [
        ('<a href="privacy.html">', '<a href="../privacy/">'),
        ('when you use Nibbs: Homework Planner on any device.', 'when you use Nibbs: Homework Planner.'),
        ('section:premium', ANDROID_PLANS),
    ]),
    'support': ('support.html', 'Support | Nibbs',
        'How to get help with the Nibbs: Homework Planner Android app.', [
        ('<a href="delete-account.html">', '<a href="../delete-account/">'),
    ]),
    'delete-account': ('delete-account.html', 'Delete your account | Nibbs',
        'How to delete your Nibbs: Homework Planner account and data, in the app or by email.', []),
    'child-safety': ('child-safety.html', 'Child safety standards | Nibbs',
        'Child safety standards for Nibbs: Homework Planner on Google Play.', []),
}

TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex">
<link rel="stylesheet" href="/style.css">
<link rel="icon" type="image/png" sizes="32x32" href="/images/favicon-32.png">
<link rel="apple-touch-icon" href="/images/apple-touch-icon.png">
<meta name="theme-color" content="#F5F7F4" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#121A18" media="(prefers-color-scheme: dark)">
</head>
<body>
<!-- Android copy, made by tools/build-android-pages.py from /{src}. Do not edit by hand.
     The Android app and the Play listing link here. No site menu, no footer links,
     nothing about the web app (python3 tools/check-android-pages.py). -->
<header><div class="bar"><span class="brand"><img src="/images/nibbs-icon-96.png" alt="" width="36" height="36">Nibbs</span></div></header>
{main}
<!-- Cloudflare Web Analytics: cookieless visit counts -->
<script defer src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "269d220787624fdca90721e46e804940"}}'></script>
</body>
</html>
"""

SELLING = '--selling' in sys.argv

def add_labels(body):
    """Copy each table's header words onto its cells as data-label, so style.css can stack rows as labelled cards on phones."""
    def one(m):
        t = m.group(0)
        heads = re.findall(r'<th>(.*?)</th>', t)
        def row(r):
            i = [0]
            def cell(_):
                lab = heads[i[0]] if i[0] < len(heads) else ''
                i[0] += 1
                return '<td data-label="%s">' % lab
            return re.sub(r'<td>', cell, r.group(0))
        return re.sub(r'<tr><td>.*', row, t)
    return re.sub(r'<div class="table"><table>.*?</table>', one, body, flags=re.S)

def main():
    for slug, (src, title, desc, edits) in PAGES.items():
        html = (ROOT / src).read_text()
        m = re.search(r'<main[^>]*>.*?</main>', html, re.S)
        if not m:
            sys.exit(f'{src}: no <main>')
        body = m.group(0).replace('<main id="main">', '<main>', 1)  # skip-link target is for the website only
        body = re.sub(r' data-label="[^"]*"', '', body)  # edits below match plain <td>
        for old, new in edits:
            if old == 'section:premium':
                if not SELLING:
                    continue  # keep today's words: Silver and Gold aren't for sale yet
                sec = re.search(r'<h2>Premium and ads</h2>\n<p>.*?</p>\n', body, re.S)
                if not sec:
                    sys.exit(f'{src}: Premium and ads section not found')
                body = body.replace(sec.group(0), new)
                continue
            if body.count(old) != 1:
                sys.exit(f'{src}: expected exactly one match for: {old[:70]}...')
            body = body.replace(old, new)
        body = add_labels(body)
        out = ROOT / 'android' / slug / 'index.html'
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(TEMPLATE.format(title=title, desc=desc, src=src, main=body))
        print('wrote', out.relative_to(ROOT))

if __name__ == '__main__':
    main()
