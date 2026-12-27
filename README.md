# keydayapp.com

The website of **Keyday**, the iPhone and Android app for property inspection, snag list and punch list reports, made by
Tadbir Labs. English and Arabic, static, no JavaScript, no cookies, no third-party requests. Served by GitHub
Pages from `main` → `/docs` on the custom domain keydayapp.com.

## Pages

| URL | Source |
| --- | --- |
| `/` and `/ar/` | `src/content.py` (every string in English and Arabic) + `tools/build.py` |
| `/privacy/` and `/ar/privacy/` | `src/privacy_en.html`, `src/privacy_ar.html` (the Keyday privacy policy for App Store & Google Play) |
| `/contact/` and `/ar/contact/` | `src/content.py` (`CONTACT`) |
| `/snagging-checklist/`, `/punch-list/` (and `/ar/...`) | `src/content.py` (`SNAG`, `PUNCH`) |
| `/site-audit-pro-alternative/` (and `/ar/...`) | `src/content.py` (`COMPARE`): re-read its two sources before any edit |
| `/404.html` | `tools/build.py` |
| `/sample-report.pdf`, `/ar/sample-report.pdf` | `src/pdf/` (made in Keyday from its sample project) |

## Commands

```
python tools/images.py   # only when a screenshot or sample PDF in src/ changes (needs Pillow, pypdfium2, Chrome)
python tools/build.py    # writes docs/ from src/
python tools/check.py    # the gate: rebuilds, then checks links, headings, images, hreflang, price, contrast, size
```

`docs/` is committed. `tools/check.py` fails if it differs from a fresh build.

## Stores

Keyday is live on the App Store (iPhone) and Google Play (Android). Each page shows the two official badges once
(Apple's rule: one badge per layout, App Store first, artwork unchanged); other buttons are plain text. The badge files
in `src/badges/` are the stores' own artwork: replace them only with newer files from Apple or Google.
`APP_STORE_LIVE = False` in `src/content.py` would bring back the Google Play only site; run the three commands after a
change (the share images change too). Update `LASTMOD` in `tools/build.py` whenever the words change. The Google Play
links carry `utm_source=keydayapp.com`, so Play Console's acquisition reports show the installs that came from the site.
