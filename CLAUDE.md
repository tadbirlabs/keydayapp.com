# keydayapp.com — rules for Claude Code

The marketing site and privacy policy of Keyday (app repo: visualsayed/fieldnote, its CLAUDE.md and SPEC.md rule
the product facts). Owner: Sayed (Tadbir Labs). Buyers: mainly United States, United Kingdom, Australia; Arabic is a
complete second language, never a lesser copy.

## Non-negotiables
- Every claim must be true of the shipped app and provable: SPEC.md, the approved Play copy (fieldnote
  store/STORE.md) and test-backed lines only. Never promise "no subscription ever", "no in-app purchases" or
  "never uses the internet" (a paid cloud add-on may come later). The name is "Keyday", never "KeyDay".
- English and Arabic stay in step: every string lives in `src/content.py` as `L(en, ar)`; the privacy pages are
  edited together (same sections, same facts, same date and version). Arabic spelling: always `مسئول` / `مسئولة` / `المسئولية`, never `مسؤول`.
- Privacy: no cookies, analytics, trackers, third-party fonts, scripts, embeds or images. Fonts are the app's own
  IBM Plex files (SIL OFL 1.1, lossless WOFF2, never subset: "Plex" is a Reserved Font Name).
- The privacy policy is the App Store and Play Store policy URL (https://keydayapp.com/privacy/). A change to it means a new
  version line and date in both languages.
- Accessibility: WCAG 2.2 AA (contrast 4.5:1 for text, headings in order, alt text, visible focus, reduced motion).

## Workflow
- Branch + pull request for every change; never push to `main`. Before a push and on the exact head before a merge:
  `python tools/check.py` passes. Merge with `gh pr merge --squash --delete-branch`.
- Look at the result: render the changed pages in Chrome at 1440 px and 390 px, English and Arabic.
- Screenshots of the app come from a real build on the emulator (never a phone with personal data); demo-mode status
  bar; US/UK/AU-style sample content; no real people's names.
