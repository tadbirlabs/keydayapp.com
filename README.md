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

Keyday is live on Google Play, so every main button leads there. Set `APP_STORE_LIVE = True` in `src/content.py`
once Keyday is publicly live on the App Store: the App Store buttons appear and the "iPhone is coming soon" lines and
email button go away. Then run the three commands (the share images change too). Update `LASTMOD` in `tools/build.py`
whenever the words change. The Google Play links carry `utm_source=keydayapp.com`, so Play Console's acquisition
reports show the installs that came from the site.
