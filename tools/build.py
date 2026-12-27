"""Build keydayapp.com into docs/ (served by GitHub Pages from main /docs).

    python tools/build.py

Reads src/content.py (all words, English and Arabic side by side), src/site.css, src/privacy_*.html and the
images made by tools/images.py (docs/assets/img/manifest.json). Stdlib only; the output is deterministic, so
tools/check.py can prove the committed docs/ is exactly what this script makes.
"""
import html
import importlib.util
import json
import os
import re
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'src')
OUT = os.path.join(ROOT, 'docs')
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import mark  # noqa: E402

BASE = 'https://keydayapp.com'
LASTMOD = '2026-12-27'
LANGS = ('en', 'ar')


def load_content():
    spec = importlib.util.spec_from_file_location('content', os.path.join(SRC, 'content.py'))
    c = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(c)
    return c


C = load_content()


def check_pairs(node, path='content'):
    """Every {'en', 'ar'} pair must have both sides, non-empty."""
    if isinstance(node, dict):
        if set(node) == {'en', 'ar'}:
            for lang in LANGS:
                if not isinstance(node[lang], str) or not node[lang].strip():
                    raise SystemExit('missing %s text at %s' % (lang, path))
            return
        for k, v in node.items():
            check_pairs(v, '%s.%s' % (path, k))
    elif isinstance(node, (list, tuple)):
        for i, v in enumerate(node):
            check_pairs(v, '%s[%d]' % (path, i))


for name in ('META', 'UI', 'HERO', 'HOW', 'FEATURES', 'REPORTS', 'RELIABLE', 'WHO', 'PRICING', 'FAQ', 'FINAL',
             'NOT_FOUND', 'IPHONE', 'SNAG', 'PUNCH', 'COMPARE'):
    check_pairs(getattr(C, name), name)

e = html.escape


def T(x, lang):
    return x[lang]


# ---------- icons (drawn for Keyday: 24 px grid, 1.75 stroke, currentColor) ----------
ICON_PATHS = {
    'camera': '<path d="M4 8.5h3l1.8-2.5h6.4L17 8.5h3v10.5H4z"/><circle cx="12" cy="13.5" r="3.4"/>',
    'markup': '<path d="M4.5 19.5l7.2-7.2"/><path d="M11.7 16.3v-4h-4"/><circle cx="16.6" cy="7.4" r="3.6"/>',
    'report': '<path d="M7 3h7l4.5 4.5V21H7z"/><path d="M14 3v4.5h4.5"/><path d="M10 12h5.5M10 15.5h5.5M10 8.5h2"/>',
    'recheck': '<path d="M19.8 12.8A8 8 0 1 1 17.4 6"/><path d="M20 3.8v4.7h-4.7"/><path d="M8.6 12.4l2.4 2.4 4.4-4.6"/>',
    'language': '<circle cx="12" cy="12" r="8.6"/><path d="M3.4 12h17.2"/><path d="M12 3.4c2.4 2.5 3.6 5.4 3.6 8.6S14.4 18.1 12 20.6C9.6 18.1 8.4 15.2 8.4 12S9.6 5.9 12 3.4z"/>',
    'save': '<path d="M12 3l7 2.9v5.3c0 4.4-2.9 8.1-7 9.8-4.1-1.7-7-5.4-7-9.8V5.9z"/><path d="M9 12.2l2.1 2.1 4-4.2"/>',
    'lock': '<rect x="5" y="10.5" width="14" height="10" rx="2.2"/><path d="M8.5 10.5V7.8a3.5 3.5 0 0 1 7 0v2.7"/><path d="M12 14.4v2.2"/>',
    'archive': '<rect x="3.5" y="4.5" width="17" height="4.2" rx="1.2"/><path d="M5.2 8.7V19.5h13.6V8.7"/><path d="M10 12.6h4"/>',
    'sheet': '<rect x="4" y="4" width="16" height="16" rx="2.2"/><path d="M4 9.6h16M4 14.6h16M10.2 4v16"/>',
    'check': '<path d="M5 12.6l4.4 4.4L19 7.4"/>',
    'clock': '<circle cx="12" cy="12" r="8.6"/><path d="M12 7.6V12l3 2"/>',
    'timer': '<circle cx="12" cy="13.2" r="7.8"/><path d="M12 9.4v3.8l2.6 1.6M9.6 2.8h4.8"/>',
    'download': '<path d="M12 4v11"/><path d="M7.5 10.8L12 15.3l4.5-4.5"/><path d="M5 19.5h14"/>',
}


def icon(name, cls=''):
    return ('<svg%s viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" '
            'stroke-linejoin="round" aria-hidden="true" focusable="false">%s</svg>'
            % (' class="%s"' % cls if cls else '', ICON_PATHS[name]))


def mark_svg():
    """The K with an open door, Field blue, sized by CSS."""
    s = mark.svg_mark('currentColor')
    s = s.replace(' role="img" aria-label="Keyday"', ' aria-hidden="true" focusable="false"')
    return s.replace('<svg ', '<svg style="color:#174C63" ', 1)


# ---------- images ----------
MANIFEST_PATH = os.path.join(OUT, 'assets', 'img', 'manifest.json')


def images():
    if not os.path.exists(MANIFEST_PATH):
        raise SystemExit('run tools/images.py first (no %s)' % MANIFEST_PATH)
    m = json.load(open(MANIFEST_PATH, encoding='utf-8'))
    m.pop('_inputs', None)
    return m


IMG = None


def img(key, alt, sizes, lazy=True, high=False, cls=''):
    m = IMG[key]
    srcset = ', '.join('/assets/img/%s %dw' % (f, w) for f, w in m['files'])
    largest = m['files'][-1][0]
    attrs = ['src="/assets/img/%s"' % largest, 'srcset="%s"' % srcset, 'sizes="%s"' % sizes,
             'width="%d"' % m['w'], 'height="%d"' % m['h'], 'alt="%s"' % e(alt)]
    if lazy:
        attrs.append('loading="lazy"')
    attrs.append('decoding="async"')
    if high:
        attrs.append('fetchpriority="high"')
    if cls:
        attrs.append('class="%s"' % cls)
    return '<img %s>' % ' '.join(attrs)


# ---------- links ----------
def page_url(lang, page):
    prefix = '/ar' if lang == 'ar' else ''
    return prefix + {'home': '/', 'privacy': '/privacy/', 'snagging': '/snagging-checklist/',
                     'punch': '/punch-list/', 'contact': '/contact/',
                     'compare': '/site-audit-pro-alternative/'}[page]


def play_url(lang, place):
    ref = 'utm_source%%3Dkeydayapp.com%%26utm_medium%%3Dwebsite%%26utm_campaign%%3D%s' % place
    url = 'https://play.google.com/store/apps/details?id=%s&referrer=%s' % (C.PLAY_ID, ref)
    if lang == 'ar':
        url += '&hl=ar'
    return url


def app_store_url(lang):
    return 'https://apps.apple.com/app/id%s%s' % (C.APP_STORE_ID, '?l=ar' if lang == 'ar' else '')


def iphone_mailto(lang):
    from urllib.parse import quote
    return 'mailto:%s?subject=%s&body=%s' % (C.SUPPORT_EMAIL, quote(T(C.IPHONE['subject'], lang)),
                                              quote(T(C.IPHONE['body'], lang)))


def play_button(lang, place, cls=''):
    """A plain button in the site's own style; the first words can be hidden where space is short."""
    return ('<a class="btn btn-primary%s" href="%s"><span><span class="pre">%s</span>%s</span></a>'
            % (cls, e(play_url(lang, place)), e(T(C.UI['play_pre'], lang)), e(T(C.UI['play'], lang))))


def store_badges(lang, place):
    """The stores' official badges, App Store first. Apple asks for one badge per layout, at least 40 px high, with a
    quarter of its height clear around it and its artwork unchanged, so each page shows this pair once."""
    # Google's artwork carries its own clear space (41 px of 250); site.css pulls it back so both badges line up.
    return ('<div class="stores"><a href="%s"><img src="/assets/badges/app-store-%s.svg" alt="%s" width="156" '
            'height="52"></a><a class="play" href="%s"><img src="/assets/badges/google-play-%s.png" alt="%s" '
            'width="200" height="77"></a></div>'
            % (e(app_store_url(lang)), lang, e(T(C.UI['app_store_badge'], lang)),
               e(play_url(lang, place)), lang, e(T(C.UI['play_badge'], lang))))


def main_cta(lang, place, second):
    """The page's first call to action: the store badges on a line of their own, then the second button."""
    if C.APP_STORE_LIVE:
        return store_badges(lang, place) + '<div class="cta-row">%s</div>' % second
    return '<div class="cta-row">%s%s</div>' % (play_button(lang, place), second)


def get_app(lang, place):
    """The other calls to action: a plain button for each store."""
    if not C.APP_STORE_LIVE:
        return play_button(lang, place)
    return ('<a class="btn btn-primary" href="%s">%s</a>' % (e(app_store_url(lang)), e(T(C.UI['app_store'], lang)))
            + play_button(lang, place))


def iphone_note(lang, page):
    """One line under the Google Play button, for people on iPhone; empty once the App Store is live."""
    if C.APP_STORE_LIVE:
        return ''
    target = ('' if page == 'home' else page_url(lang, 'home')) + '#iphone'
    return ('<p class="ios-note">%s <a href="%s">%s</a></p>'
            % (e(T(C.IPHONE['note'], lang)), target, e(T(C.IPHONE['note_link'], lang))))


# ---------- page shell ----------
CSS = None


def minify_css(s):
    s = re.sub(r'/\*.*?\*/', '', s, flags=re.S)
    s = re.sub(r'\s+', ' ', s)
    s = re.sub(r'\s*([{};,>])\s*', r'\1', s)
    s = re.sub(r':\s+', ':', s)
    return s.replace(';}', '}').strip()


def head(lang, page, title, desc, extra=''):
    other = 'ar' if lang == 'en' else 'en'
    canonical = BASE + page_url(lang, page)
    fonts = (['IBMPlexSans-SemiBold', 'IBMPlexSans-Regular'] if lang == 'en'
             else ['IBMPlexSansArabic-SemiBold', 'IBMPlexSansArabic-Regular'])
    pre = ''.join('<link rel="preload" href="/assets/fonts/%s.woff2" as="font" type="font/woff2" crossorigin>' % f
                  for f in fonts)
    og_img = BASE + '/og-%s.png' % lang
    alt_links = ''.join('<link rel="alternate" hreflang="%s" href="%s">' % (l, BASE + page_url(l, page))
                        for l in LANGS)
    alt_links += '<link rel="alternate" hreflang="x-default" href="%s">' % (BASE + page_url('en', page))
    return ('<!doctype html>\n<html lang="%s" dir="%s">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<title>%s</title>\n<meta name="description" content="%s">\n'
            '<link rel="canonical" href="%s">%s\n'
            '<meta name="color-scheme" content="light"><meta name="theme-color" content="#F5F1E8">\n'
            '<link rel="icon" href="/favicon.svg" type="image/svg+xml">'
            '<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">'
            '<link rel="apple-touch-icon" href="/apple-touch-icon.png">\n%s\n'
            '<meta property="og:type" content="website"><meta property="og:site_name" content="Keyday">'
            '<meta property="og:title" content="%s"><meta property="og:description" content="%s">'
            '<meta property="og:url" content="%s"><meta property="og:image" content="%s">'
            '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
            '<meta property="og:image:alt" content="%s"><meta property="og:locale" content="%s">'
            '<meta property="og:locale:alternate" content="%s"><meta name="twitter:card" content="summary_large_image">\n'
            '<style>%s</style>\n%s</head>\n'
            % (lang, 'rtl' if lang == 'ar' else 'ltr', e(title), e(desc), canonical, alt_links, pre,
               e(title), e(desc), canonical, og_img, e(T(C.META['og_alt'], lang)),
               'ar_AR' if lang == 'ar' else 'en_US', 'en_US' if lang == 'ar' else 'ar_AR', CSS, extra))


def header(lang, page):
    other = 'ar' if lang == 'en' else 'en'
    u = C.UI
    home = page_url(lang, 'home')
    anchor = lambda a: (a if page == 'home' else home + a)
    links = [('#features', u['nav_features']), ('#reports', u['nav_reports']), ('#pricing', u['nav_pricing']),
             ('#faq', u['nav_faq'])]
    nav = ''.join('<a class="sec" href="%s">%s</a>' % (anchor(h), e(T(t, lang))) for h, t in links)
    nav += ('<a class="lang-link" href="%s" hreflang="%s" lang="%s" aria-label="%s">%s</a>'
            % (page_url(other, page), other, other, e(T(u['lang_other_aria'], lang)), e(T(u['lang_other'], lang))))
    if C.APP_STORE_LIVE:
        nav += '<a class="btn btn-primary btn-sm" href="%s">%s</a>' % (anchor('#pricing'), e(T(u['header_cta'], lang)))
    else:
        nav += play_button(lang, 'header', ' btn-sm')
    return ('<a class="skip" href="#main">%s</a>\n<header class="site-head"><div class="wrap">'
            '<a class="brand" href="%s" dir="ltr">%s<span>Keyday</span></a>'
            '<nav class="nav" aria-label="%s">%s</nav></div></header>\n'
            % (e(T(u['skip'], lang)), home, mark_svg(), e(T(u['nav_aria'], lang)), nav))


def footer(lang, page):
    other = 'ar' if lang == 'en' else 'en'
    u = C.UI
    t = lambda x: e(T(x, lang))
    tm = '<p class="tm">%s</p>' % t(u['footer_tm'])

    def col(key, links):
        return ('<div class="foot-col"><p class="foot-h" id="foot-%s">%s</p><ul aria-labelledby="foot-%s">%s</ul></div>'
                % (key, t(u['foot_' + key]), key, ''.join('<li><a href="%s">%s</a></li>' % (h, t(x)) for h, x in links)))
    guides = col('guides', [(page_url(lang, 'snagging'), u['footer_snagging']),
                            (page_url(lang, 'punch'), u['footer_punch']),
                            (page_url(lang, 'compare'), u['footer_compare'])])
    company = col('company', [(page_url(lang, 'contact'), u['footer_contact']),
                              (page_url(lang, 'privacy'), u['footer_privacy']),
                              ('mailto:' + C.SUPPORT_EMAIL, u['footer_support'])])
    return ('<footer class="site-foot"><div class="wrap">'
            '<div class="foot-top"><div class="foot-about"><a class="brand" href="%s" dir="ltr">%s<span>Keyday</span></a>'
            '<p>%s</p><p><a class="foot-mail" href="mailto:%s" dir="ltr">%s</a></p></div>'
            '<nav class="foot-nav" aria-label="%s">%s%s</nav></div>'
            '<div class="foot-bottom"><p dir="ltr">&copy; 2026 Tadbir Labs</p>'
            '<a class="foot-lang" href="%s" hreflang="%s" lang="%s">%s%s</a></div>%s</div></footer>\n'
            % (page_url(lang, 'home'), mark_svg(), t(u['footer_made']), C.SUPPORT_EMAIL, C.SUPPORT_EMAIL,
               t(u['foot_aria']), guides, company,
               page_url(other, page), other, other, icon('language'),
               e(T(u['lang_other'], lang)), tm))


# ---------- home ----------
def jsonld_home(lang):
    org = {'@type': 'Organization', '@id': BASE + '/#org', 'name': 'Tadbir Labs', 'url': 'https://tadbirlabs.net/',
           'email': C.SUPPORT_EMAIL}
    app = {'@type': 'SoftwareApplication', '@id': BASE + '/#app', 'name': 'Keyday',
           'operatingSystem': 'iOS, Android' if C.APP_STORE_LIVE else 'Android', 'applicationCategory': 'BusinessApplication',
           'description': T(C.META['home_desc'], lang), 'url': BASE + page_url(lang, 'home'),
           'inLanguage': ['en', 'ar'], 'publisher': {'@id': BASE + '/#org'},
           'offers': {'@type': 'Offer', 'price': C.PRICE_USD, 'priceCurrency': 'USD'},
           'image': BASE + '/og-%s.png' % lang,
           'screenshot': [BASE + '/assets/img/' + IMG[k]['files'][-1][0] for k in ('hero-' + lang, 'how1-' + lang)]}
    app['downloadUrl'] = ([app_store_url(lang)] if C.APP_STORE_LIVE else []) + [play_url(lang, 'schema')]
    site = {'@type': 'WebSite', '@id': BASE + '/#site', 'url': BASE + '/', 'name': 'Keyday',
            'inLanguage': ['en', 'ar'], 'publisher': {'@id': BASE + '/#org'}}
    data = {'@context': 'https://schema.org', '@graph': [org, site, app]}
    return '<script type="application/ld+json">%s</script>\n' % json.dumps(data, ensure_ascii=False,
                                                                           separators=(',', ':'))


def sample_pdf(lang):
    """The sample report's link and its size label, e.g. "PDF, 1.2 MB"."""
    path = '/sample-report.pdf' if lang == 'en' else '/ar/sample-report.pdf'
    size = os.path.getsize(os.path.join(OUT, path.lstrip('/'))) / 1e6
    return path, ('PDF, %.1f MB' % size) if lang == 'en' else ('PDF‏، %.1f ميغابايت' % size)


def home(lang):
    H, HW, F, R, RL, W, P, Q, FN = (C.HERO, C.HOW, C.FEATURES, C.REPORTS, C.RELIABLE, C.WHO, C.PRICING, C.FAQ,
                                    C.FINAL)
    t = lambda x: e(T(x, lang))
    out = [head(lang, 'home', T(C.META['home_title'], lang), T(C.META['home_desc'], lang), jsonld_home(lang)),
           '<body>\n', header(lang, 'home'), '<main id="main">\n']
    # hero
    trust = ''.join('<li>%s%s</li>' % (icon('check'), t(x)) for x in H['trust'])
    out.append('<section class="hero"><div class="wrap"><div class="copy">'
               '<p class="eyebrow">%s</p><h1>%s</h1><p class="lead">%s</p>'
               '%s%s'
               '<p class="price-note"><strong>%s</strong>%s</p><ul class="trust">%s</ul></div>'
               '<div class="stage"><figure class="sheet">%s</figure><div class="phone">%s</div></div>'
               '</div></section>\n'
               % (t(H['eyebrow']), t(H['h1']), t(H['lead']),
                  main_cta(lang, 'hero', '<a class="btn btn-ghost" href="#how">%s</a>' % t(C.UI['see_how'])), iphone_note(lang, 'home'),
                  t(H['price']), t(H['price_rest']), trust,
                  img('pdf-issues-' + lang, T(H['page_alt'], lang), '(max-width: 960px) 66vw, 440px', lazy=False),
                  img('hero-' + lang, T(H['shot_alt'], lang), '(max-width: 960px) 52vw, 290px', lazy=False,
                      high=True)))
    # how it works
    steps = ''.join('<li class="step"><div class="phone">%s</div><div><h3>%s</h3><p>%s</p></div></li>'
                    % (img('how%d-%s' % (i + 1, lang), T(s['alt'], lang), '(max-width: 760px) 40vw, 240px'),
                       t(s['t']), t(s['p'])) for i, s in enumerate(HW['steps']))
    out.append('<section class="band surface" id="how"><div class="wrap"><div class="head">'
               '<p class="kicker">%s</p><h2>%s</h2></div><ol class="steps">%s</ol>'
               '<p class="proof">%s<span>%s</span></p></div></section>\n'
               % (t(HW['kicker']), t(HW['h2']), steps, icon('timer'), t(HW['proof'])))
    # features
    cards = ''.join('<li class="card"><span class="ic">%s</span><h3>%s</h3><p>%s</p></li>'
                    % (icon(f['icon']), t(f['t']), t(f['p'])) for f in F['items'])
    out.append('<section class="band" id="features"><div class="wrap"><div class="head">'
               '<p class="kicker">%s</p><h2>%s</h2></div><ul class="grid">%s</ul></div></section>\n'
               % (t(F['kicker']), t(F['h2']), cards))
    # reports
    pdf, size_txt = sample_pdf(lang)
    points = ''.join('<li>%s<span>%s</span></li>' % (icon('check'), t(p)) for p in R['points'])
    out.append('<section class="band surface" id="reports"><div class="wrap split"><div>'
               '<p class="kicker">%s</p><h2>%s</h2><p class="lead" style="margin-block-start:16px">%s</p>'
               '<ul class="ticks">%s</ul><a class="btn btn-primary" href="%s" download>%s<span>%s <span class="btn-meta">(%s)</span></span></a>'
               '<p class="dl-note">%s</p></div><div class="papers">'
               '<figure class="p1">%s</figure><figure class="p2">%s</figure></div></div></section>\n'
               % (t(R['kicker']), t(R['h2']), t(R['lead']), points, pdf, icon('download'), t(R['download']),
                  e(size_txt), t(R['note']),
                  img('pdf-cover-' + lang, T(R['cover_alt'], lang), '(max-width: 860px) 60vw, 370px'),
                  img('pdf-summary-' + lang, T(R['summary_alt'], lang), '(max-width: 860px) 60vw, 370px')))
    # reliability
    rel = ''.join('<li>%s<span>%s</span></li>' % (icon('save'), t(x)) for x in RL['items'])
    out.append('<section class="band blue" id="reliability"><div class="wrap"><div class="head">'
               '<p class="kicker">%s</p><h2>%s</h2></div><ul class="rel">%s</ul></div></section>\n'
               % (t(RL['kicker']), t(RL['h2']), rel))
    # who
    out.append('<section class="band" id="who"><div class="wrap who"><h2>%s</h2><p>%s</p></div></section>\n'
               % (t(W['h2']), t(W['p'])))
    # pricing
    plist = ''.join('<li>%s<span>%s</span></li>' % (icon('check'), t(x)) for x in P['list'])
    out.append('<section class="band surface" id="pricing"><div class="wrap"><div class="head center">'
               '<p class="kicker">%s</p><h2>%s</h2></div><div class="price-card"><p class="name">%s</p>'
               '<p class="price"><b>%s</b><span>%s</span></p><p class="local">%s</p><ul class="ticks">%s</ul>'
               '<p class="line">%s</p><div class="cta-row" style="justify-content:center">%s</div>%s</div>'
               '</div></section>\n'
               % (t(P['kicker']), t(P['h2']), t(P['name']), t(P['price']), t(P['unit']), t(P['local']), plist,
                  t(P['line']), get_app(lang, 'pricing'), iphone_note(lang, 'home')))
    # iPhone users, until the App Store is live
    if not C.APP_STORE_LIVE:
        I = C.IPHONE
        out.append('<section class="band" id="iphone"><div class="wrap"><div class="app-card">'
                   '<p class="kicker">%s</p><h2>%s</h2><p class="lead">%s</p>'
                   '<a class="btn btn-ghost" href="%s">%s</a>'
                   '<p class="dl-note">%s <a href="mailto:%s" dir="ltr">%s</a></p>'
                   '<p class="fine">%s <a href="%s#launch-email">%s</a></p></div></div></section>\n'
                   % (t(I['kicker']), t(I['h2']), t(I['p']), e(iphone_mailto(lang)), t(I['cta']), t(I['direct']),
                      C.SUPPORT_EMAIL, C.SUPPORT_EMAIL, t(I['fine']), page_url(lang, 'privacy'), t(I['privacy'])))
    # faq
    refund = refund_url(lang)
    apple_refund = apple_refund_url(lang)
    qa = ''.join('<details><summary>%s</summary><p>%s</p></details>'
                 % (t(q), T(a, lang).format(refund_url=refund, apple_refund_url=apple_refund, email=C.SUPPORT_EMAIL)
                    if '<a ' in T(a, lang) else t(a)) for q, a in Q['items'])
    out.append('<section class="band" id="faq"><div class="wrap"><div class="head center">'
               '<p class="kicker">%s</p><h2>%s</h2></div><div class="faq">%s</div></div></section>\n'
               % (t(Q['kicker']), t(Q['h2']), qa))
    # final
    out.append('<section class="band surface final"><div class="wrap"><h2>%s</h2><p>%s</p>'
               '<div class="cta-row">%s</div>%s</div></section>\n'
               % (t(FN['h2']), t(FN['p']), get_app(lang, 'final'), iphone_note(lang, 'home')))
    out.append('</main>\n')
    out.append(footer(lang, 'home'))
    out.append('</body>\n</html>\n')
    return ''.join(out)


GUIDES = {'snagging': ('SNAG', 'snag', 'punch'), 'punch': ('PUNCH', 'punch', 'snagging')}


def guide(lang, page):
    """A free checklist page (UK snagging, US/AU punch list): general advice, then what Keyday does (proven lines
    only), then a link to the other checklist."""
    name, meta, other = GUIDES[page]
    S = getattr(C, name)
    t = lambda x: e(T(x, lang))

    def labelled(x):
        label, sep, rest = T(x, lang).partition(': ')
        return '<strong>%s:</strong> %s' % (e(label), e(rest)) if sep else e(label)

    out = [head(lang, page, T(C.META[meta + '_title'], lang), T(C.META[meta + '_desc'], lang)), '<body>\n',
           header(lang, page), '<main id="main" class="guide"><div class="wrap guide-wrap">\n']
    out.append('<div class="guide-head"><p class="eyebrow">%s</p><h1>%s</h1><p class="lead">%s</p></div>\n'
               % (t(S['eyebrow']), t(S['h1']), t(S['lead'])))
    out.append('<section class="guide-sec" id="before"><h2>%s</h2><ul class="ticks">%s</ul></section>\n'
               % (t(S['before_h2']), ''.join('<li>%s<span>%s</span></li>' % (icon('check'), t(x))
                                              for x in S['before'])))
    for sec in S['sections']:
        out.append('<section class="guide-sec" id="%s"><h2>%s</h2><ul class="checklist">%s</ul></section>\n'
                   % (sec['id'], t(sec['h']), ''.join('<li><span>%s</span></li>' % labelled(x)
                                                     for x in sec['items'])))
    out.append('<section class="guide-sec" id="record"><h2>%s</h2><ol class="numbered">%s</ol></section>\n'
               % (t(S['record_h2']), ''.join('<li>%s</li>' % t(x) for x in S['record'])))
    pdf, size_txt = sample_pdf(lang)
    out.append('<section class="app-card guide-app" id="keyday"><p class="kicker">%s</p><h2>%s</h2>'
               '<p class="lead">%s</p><ul class="ticks">%s</ul><p class="price-note"><strong>%s</strong></p>'
               '%s%s</section>\n'
               % (t(S['app_kicker']), t(S['app_h2']), t(S['app_p']),
                  ''.join('<li>%s<span>%s</span></li>' % (icon('check'), t(x)) for x in S['app_points']),
                  t(S['price']),
                  main_cta(lang, page, '<a class="btn btn-ghost" href="%s" download>%s<span>%s <span class="btn-meta">'
                           '(%s)</span></span></a>' % (pdf, icon('download'), t(S['sample']), e(size_txt))),
                  iphone_note(lang, page)))
    out.append('<p class="dl-note guide-note">%s</p>\n' % t(S['note']))
    out.append('<p class="guide-see">%s</p>\n' % T(S['see_also'], lang).format(url=page_url(lang, other)))
    out.append('</div></main>\n')
    out.append(footer(lang, page))
    out.append('</body>\n</html>\n')
    return ''.join(out)


def compare(lang):
    """Keyday next to Site Audit Pro: a table, who each app suits, how to move, then the sources."""
    K = C.COMPARE
    t = lambda x: e(T(x, lang))
    ticks = lambda xs: '<ul class="ticks">%s</ul>' % ''.join('<li>%s<span>%s</span></li>' % (icon('check'), t(x))
                                                             for x in xs)
    rows = ''.join('<tr><th scope="row">%s</th><td data-app="Keyday">%s</td><td data-app="Site Audit Pro">%s</td></tr>'
                   % (t(a), t(b), t(c)) for a, b, c in K['rows'])
    pdf, size_txt = sample_pdf(lang)
    sample = ('<a class="btn btn-ghost" href="%s" download>%s<span>%s <span class="btn-meta">(%s)</span></span></a>'
              % (pdf, icon('download'), t(K['sample']), e(size_txt)))
    return ''.join([
        head(lang, 'compare', T(C.META['compare_title'], lang), T(C.META['compare_desc'], lang)), '<body>\n',
        header(lang, 'compare'), '<main id="main" class="guide"><div class="wrap guide-wrap">\n',
        '<div class="guide-head"><p class="eyebrow">%s</p><h1>%s</h1><p class="lead">%s</p>'
        '<p class="guide-see">%s</p></div>\n' % (t(K['eyebrow']), t(K['h1']), t(K['lead']), t(K['maker'])),
        '<section class="guide-sec" id="compare"><h2>%s</h2><table class="versus"><thead><tr><th scope="col">%s</th>'
        '<th scope="col">Keyday</th><th scope="col">Site Audit Pro</th></tr></thead><tbody>%s</tbody></table>'
        '</section>\n' % (t(K['table_h2']), t(K['col']), rows),
        '<section class="guide-sec" id="choose-keyday"><h2>%s</h2>%s</section>\n' % (t(K['keyday_h2']),
                                                                                   ticks(K['keyday'])),
        '<section class="guide-sec" id="choose-site-audit-pro"><h2>%s</h2>%s</section>\n' % (t(K['sap_h2']),
                                                                                           ticks(K['sap'])),
        '<section class="guide-sec" id="switch"><h2>%s</h2><ol class="numbered">%s</ol></section>\n'
        % (t(K['switch_h2']), ''.join('<li>%s</li>' % t(x) for x in K['switch'])),
        '<section class="app-card guide-app" id="keyday"><p class="kicker">%s</p><h2>%s</h2><p class="lead">%s</p>'
        '<p class="price-note"><strong>%s</strong></p>%s%s</section>\n'
        % (t(K['app_kicker']), t(K['app_h2']), t(K['app_p']), t(K['price']), main_cta(lang, 'compare', sample),
           iphone_note(lang, 'compare')),
        '<section class="guide-sec" id="sources"><h2>%s</h2><p class="dl-note guide-note">%s</p><ul>%s</ul>'
        '<p class="dl-note guide-note">%s <a href="mailto:%s" dir="ltr">%s</a></p></section>\n'
        % (t(K['sources_h2']), t(K['checked']), ''.join('<li><a href="%s">%s</a></li>' % (e(u), t(x))
                                                        for x, u in K['sources']),
           t(K['tm']), C.SUPPORT_EMAIL, C.SUPPORT_EMAIL),
        '</div></main>\n', footer(lang, 'compare'), '</body>\n</html>\n'])


def refund_url(lang):
    return 'https://support.google.com/googleplay/answer/2479637' + ('?hl=ar' if lang == 'ar' else '?hl=en')


def apple_refund_url(lang):
    return 'https://support.apple.com/ar-ae/118223' if lang == 'ar' else 'https://support.apple.com/en-us/118223'


def contact(lang):
    """Contact and support: the email, what to send so we can help, refunds and privacy requests."""
    K = C.CONTACT
    t = lambda x: e(T(x, lang))
    links = dict(refund_url=refund_url(lang), apple_refund_url=apple_refund_url(lang),
                 privacy_url=page_url(lang, 'privacy'))
    body = ('<h1>%s</h1>\n<p class="lead">%s</p>\n'
            '<p class="contact-email">%s: <a href="mailto:%s" dir="ltr">%s</a></p>\n'
            '<h2>%s</h2>\n<ul>%s</ul>\n<h2>%s</h2>\n<p>%s</p>\n<p>%s</p>\n'
            % (t(K['h1']), t(K['lead']), t(K['email_label']), C.SUPPORT_EMAIL, C.SUPPORT_EMAIL,
               t(K['include_h2']), ''.join('<li>%s</li>' % t(x) for x in K['include']),
               t(K['more_h2']), T(K['refund'], lang).format(**links), T(K['privacy'], lang).format(**links)))
    return (head(lang, 'contact', T(C.META['contact_title'], lang), T(C.META['contact_desc'], lang))
            + '<body>\n' + header(lang, 'contact') + '<main id="main" class="wrap legal">\n' + body + '</main>\n'
            + footer(lang, 'contact') + '</body>\n</html>\n')


def privacy(lang):
    body = open(os.path.join(SRC, 'privacy_%s.html' % lang), encoding='utf-8').read()
    return (head(lang, 'privacy', T(C.META['privacy_title'], lang), T(C.META['privacy_desc'], lang))
            + '<body>\n' + header(lang, 'privacy') + '<main id="main" class="wrap legal">\n' + body + '</main>\n'
            + footer(lang, 'privacy') + '</body>\n</html>\n')


def not_found():
    N = C.NOT_FOUND
    parts = []
    for lang in LANGS:
        tag = 'h1' if lang == 'en' else 'h2'          # one h1 per page; the Arabic heading looks the same
        parts.append('<div lang="%s" dir="%s"><%s class="nf-h">%s</%s><p>%s</p><p><a href="%s">%s</a></p></div>'
                     % (lang, 'rtl' if lang == 'ar' else 'ltr', tag, e(T(N['h1'], lang)), tag, e(T(N['p'], lang)),
                        page_url(lang, 'home'), e(T(C.UI['back_home'], lang))))
    return ('<!doctype html>\n<html lang="en" dir="ltr">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>%s</title>\n'
            '<meta name="robots" content="noindex">\n<link rel="icon" href="/favicon.svg" type="image/svg+xml">\n'
            '<style>%s</style>\n</head>\n<body>\n<header class="site-head"><div class="wrap">'
            '<a class="brand" href="/" dir="ltr">%s<span>Keyday</span></a></div></header>\n<main id="main" class="wrap nf">%s'
            '</main>\n</body>\n</html>\n' % (e(T(N['title'], 'en')), CSS, mark_svg(), ''.join(parts)))


def sitemap():
    rows = []
    for page in ('home', 'snagging', 'punch', 'compare', 'contact', 'privacy'):
        for lang in LANGS:
            alts = ''.join('<xhtml:link rel="alternate" hreflang="%s" href="%s"/>' % (l, BASE + page_url(l, page))
                           for l in LANGS)
            alts += '<xhtml:link rel="alternate" hreflang="x-default" href="%s"/>' % (BASE + page_url('en', page))
            rows.append('<url><loc>%s</loc>%s<lastmod>%s</lastmod></url>' % (BASE + page_url(lang, page), alts,
                                                                            LASTMOD))
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n%s\n</urlset>\n' % '\n'.join(rows))


def write(rel, text):
    path = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)


def main():
    global CSS, IMG
    CSS = minify_css(open(os.path.join(SRC, 'site.css'), encoding='utf-8').read())
    IMG = images()
    # fonts (lossless WOFF2 of the app's own IBM Plex files) + licence
    fdir = os.path.join(OUT, 'assets', 'fonts')
    os.makedirs(fdir, exist_ok=True)
    for f in sorted(os.listdir(os.path.join(SRC, 'fonts'))):
        shutil.copyfile(os.path.join(SRC, 'fonts', f), os.path.join(fdir, f))
    # the stores' official badges, unchanged
    bdir = os.path.join(OUT, 'assets', 'badges')
    os.makedirs(bdir, exist_ok=True)
    for f in sorted(os.listdir(os.path.join(SRC, 'badges'))):
        shutil.copyfile(os.path.join(SRC, 'badges', f), os.path.join(bdir, f))
    for lang in LANGS:
        prefix = 'ar/' if lang == 'ar' else ''
        write(prefix + 'index.html', home(lang))
        write(prefix + 'privacy/index.html', privacy(lang))
        write(prefix + 'snagging-checklist/index.html', guide(lang, 'snagging'))
        write(prefix + 'punch-list/index.html', guide(lang, 'punch'))
        write(prefix + 'contact/index.html', contact(lang))
        write(prefix + 'site-audit-pro-alternative/index.html', compare(lang))
    write('404.html', not_found())
    write('sitemap.xml', sitemap())
    write('robots.txt', 'User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n' % BASE)
    write('CNAME', 'keydayapp.com')  # no newline: GitHub writes it this way when the domain is set in Settings
    write('.nojekyll', '')
    print('built docs/ (%s)' % ('App Store and Google Play' if C.APP_STORE_LIVE else 'Google Play'))


if __name__ == '__main__':
    main()
