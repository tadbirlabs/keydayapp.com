"""Gate for keydayapp.com: run before every push and on the exact head before a merge.

    python tools/check.py

Fails (exit 1) on the first class of problem, listing every instance it found.
"""
import hashlib
import html.parser
import importlib.util
import json
import os
import re
import sys
from urllib.parse import urlparse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, 'docs')
sys.path.insert(0, os.path.join(ROOT, 'tools'))

PAGES = {'/': 'index.html', '/ar/': 'ar/index.html', '/privacy/': 'privacy/index.html',
         '/ar/privacy/': 'ar/privacy/index.html', '/snagging-checklist/': 'snagging-checklist/index.html',
         '/ar/snagging-checklist/': 'ar/snagging-checklist/index.html', '/contact/': 'contact/index.html',
         '/ar/contact/': 'ar/contact/index.html', '/punch-list/': 'punch-list/index.html',
         '/ar/punch-list/': 'ar/punch-list/index.html'}
ALLOWED_LINK_HOSTS = {'play.google.com', 'support.google.com', 'policies.google.com', 'docs.github.com',
                      'tadbirlabs.net', 'apps.apple.com', 'support.apple.com', 'www.apple.com',
                      'reportaproblem.apple.com'}
BANNED = [r'KeyDay', r'no subscription', r'never uses the internet', r'unlimited', r'in-app purchase',
          r'\bnever\s+(?:need|needs)\s+(?:the\s+)?internet',
          'اشتراك', 'مشتريات داخل التطبيق', 'غير محدود', 'لا يستخدم الإنترنت', 'مسؤول']
SUPPORT = 'support@keydayapp.com'
problems = []


def fail(msg):
    problems.append(msg)


def tree_hash():
    h = {}
    for dp, dn, fn in os.walk(DOCS):
        for f in fn:
            p = os.path.join(dp, f)
            h[os.path.relpath(p, DOCS).replace('\\', '/')] = hashlib.sha256(open(p, 'rb').read()).hexdigest()
    return h


class Page(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tags, self.ids, self.text, self.heads, self.jsonld = [], set(), [], [], []
        self._in_script = None
        self._skip = 0
        self.html_attrs = {}

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        self.tags.append((tag, a))
        if tag == 'html':
            self.html_attrs = a
        if 'id' in a:
            self.ids.add(a['id'])
        if re.fullmatch(r'h[1-6]', tag):
            self.heads.append(int(tag[1]))
        if tag in ('script', 'style'):
            self._skip += 1
            self._in_script = a.get('type')

    def handle_endtag(self, tag):
        if tag in ('script', 'style'):
            self._skip -= 1

    def handle_data(self, data):
        if self._skip and self._in_script == 'application/ld+json':
            self.jsonld.append(data)
        elif not self._skip:
            self.text.append(data)


def resolve(url_path):
    path = urlparse(url_path).path
    if path.endswith('/'):
        path += 'index.html'
    return os.path.join(DOCS, path.lstrip('/'))


def lum(hx):
    c = [int(hx[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contrast(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True)
    return (la + 0.05) / (lb + 0.05)


def main():
    spec = importlib.util.spec_from_file_location('content', os.path.join(ROOT, 'src', 'content.py'))
    C = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(C)

    # 0. the launch badges exist before the build needs them
    if C.LAUNCHED:
        missing = [l for l in ('en', 'ar')
                   if not os.path.exists(os.path.join(DOCS, 'assets', 'img', 'play-badge-%s.png' % l))]
        if missing:
            raise SystemExit('check FAILED: LAUNCHED is True but docs/ has no Google Play badge (%s); add the '
                             'badges to src/img/ and run tools/images.py' % ', '.join(missing))
    # 1. docs/ is exactly what the build makes
    before = tree_hash()
    import build
    build.main()
    after = tree_hash()
    if before != after:
        changed = sorted(k for k in set(before) | set(after) if before.get(k) != after.get(k))
        fail('docs/ was not up to date with the build (rebuilt now, commit it): %s' % ', '.join(changed[:12]))

    parsed = {}
    for url, rel in PAGES.items():
        p = Page()
        p.feed(open(os.path.join(DOCS, rel), encoding='utf-8').read())
        parsed[url] = p

    for url, p in parsed.items():
        rel = PAGES[url]
        lang = p.html_attrs.get('lang')
        want = 'ar' if url.startswith('/ar/') else 'en'
        if lang != want or p.html_attrs.get('dir') != ('rtl' if want == 'ar' else 'ltr'):
            fail('%s: html lang/dir is %s/%s' % (rel, lang, p.html_attrs.get('dir')))
        # headings
        if p.heads.count(1) != 1:
            fail('%s: %d h1 elements' % (rel, p.heads.count(1)))
        for a, b in zip(p.heads, p.heads[1:]):
            if b > a + 1:
                fail('%s: heading jumps from h%d to h%d' % (rel, a, b))
        # images, links, external loads
        for tag, a in p.tags:
            if tag == 'img':
                for k in ('alt', 'width', 'height'):
                    if not a.get(k):
                        fail('%s: <img src=%s> has no %s' % (rel, a.get('src'), k))
                src = a.get('src', '')
                if urlparse(src).netloc:
                    fail('%s: image from another site: %s' % (rel, src))
                elif not os.path.exists(resolve(src)):
                    fail('%s: missing image %s' % (rel, src))
                for part in (a.get('srcset') or '').split(','):
                    s = part.strip().split(' ')[0]
                    if s and not os.path.exists(resolve(s)):
                        fail('%s: missing srcset file %s' % (rel, s))
            if tag in ('script', 'link') and (a.get('src') or (a.get('rel') in ('stylesheet', 'preload', 'icon',
                                                                                 'apple-touch-icon') and a.get('href'))):
                ref = a.get('src') or a.get('href')
                if urlparse(ref).netloc:
                    fail('%s: loads a resource from another site: %s' % (rel, ref))
                elif not os.path.exists(resolve(ref)):
                    fail('%s: missing resource %s' % (rel, ref))
            if tag == 'a':
                href = a.get('href', '')
                u = urlparse(href)
                if href.startswith('mailto:'):
                    if href[7:].split('?')[0] != SUPPORT:
                        fail('%s: mail link to %s' % (rel, href))
                elif u.netloc:
                    if u.netloc not in ALLOWED_LINK_HOSTS:
                        fail('%s: link to an unexpected site: %s' % (rel, href))
                elif href.startswith('#'):
                    if href[1:] not in p.ids:
                        fail('%s: anchor %s does not exist' % (rel, href))
                elif href:
                    target = resolve(href)
                    if not os.path.exists(target):
                        fail('%s: broken link %s' % (rel, href))
                    elif u.fragment:
                        q = Page()
                        q.feed(open(target, encoding='utf-8').read())
                        if u.fragment not in q.ids:
                            fail('%s: anchor %s missing on its page' % (rel, href))
        # head: title, description, canonical, hreflang
        title = ''.join(re.findall(r'<title>(.*?)</title>', open(os.path.join(DOCS, rel), encoding='utf-8').read()))
        desc = [a.get('content', '') for t, a in p.tags if t == 'meta' and a.get('name') == 'description']
        if want == 'en' and len(title) > 60:
            fail('%s: title is %d characters (max 60)' % (rel, len(title)))
        if not desc or len(desc[0]) > 160 or len(desc[0]) < 70:
            fail('%s: description length %s' % (rel, len(desc[0]) if desc else 'missing'))
        canon = [a['href'] for t, a in p.tags if t == 'link' and a.get('rel') == 'canonical']
        if canon != ['https://keydayapp.com' + url]:
            fail('%s: canonical %s' % (rel, canon))
        alts = {a.get('hreflang'): a.get('href') for t, a in p.tags if t == 'link' and a.get('rel') == 'alternate'}
        if set(alts) != {'en', 'ar', 'x-default'}:
            fail('%s: hreflang set %s' % (rel, sorted(alts)))
        for hl, href in alts.items():
            other = urlparse(href).path
            if other not in parsed:
                fail('%s: hreflang %s points to a page that does not exist: %s' % (rel, hl, href))
        # structured data
        for block in p.jsonld:
            data = json.loads(block)
            for node in data.get('@graph', [data]):
                if node.get('@type') == 'SoftwareApplication':
                    if node['offers']['price'] != C.PRICE_USD or node['offers']['priceCurrency'] != 'USD':
                        fail('%s: structured price %s' % (rel, node['offers']))
                    if node.get('name') != 'Keyday':
                        fail('%s: structured name %s' % (rel, node.get('name')))
        # words
        raw = re.sub(r'<style>.*?</style>', ' ', open(os.path.join(DOCS, rel), encoding='utf-8').read(),
                     flags=re.S)
        text = ' '.join(p.text)
        for pat in BANNED:
            flags = 0 if pat == r'KeyDay' else re.I      # the wrong spelling is case-sensitive
            if re.search(pat, raw, flags):
                fail('%s: banned wording /%s/' % (rel, pat))
        if 'Keyday' not in text:
            fail('%s: the name Keyday is missing' % rel)
        # size
        size = os.path.getsize(os.path.join(DOCS, rel))
        if size > 70_000:
            fail('%s: %d bytes of HTML (budget 70 KB)' % (rel, size))

    # 404 page: wording too
    raw404 = re.sub(r'<style>.*?</style>', ' ', open(os.path.join(DOCS, '404.html'), encoding='utf-8').read(),
                    flags=re.S)
    for pat in BANNED:
        if re.search(pat, raw404, 0 if pat == r'KeyDay' else re.I):
            fail('404.html: banned wording /%s/' % pat)

    # images.py output is not stale, and docs/ holds nothing unexpected
    import images
    man = json.load(open(os.path.join(DOCS, 'assets', 'img', 'manifest.json'), encoding='utf-8'))
    if man.get('_inputs') != images.input_hashes(C):
        fail('images are stale: a screenshot, sample PDF or the share-image text changed; run tools/images.py')
    expected = set(PAGES.values()) | {'404.html', 'sitemap.xml', 'robots.txt', 'CNAME', '.nojekyll',
                                      'favicon.svg', 'favicon-32.png', 'apple-touch-icon.png', 'og-en.png',
                                      'og-ar.png', 'sample-report.pdf', 'ar/sample-report.pdf',
                                      'assets/img/manifest.json'}
    expected |= {'assets/fonts/' + f for f in os.listdir(os.path.join(ROOT, 'src', 'fonts'))}
    expected |= {'assets/img/' + f for k, v in man.items() if k != '_inputs' for f, w in v['files']}
    if C.LAUNCHED:
        expected |= {'assets/img/play-badge-en.png', 'assets/img/play-badge-ar.png'}
    stray = sorted(set(after) - expected)
    missing = sorted(expected - set(after))
    if stray:
        fail('unexpected files in docs/ (delete them): %s' % ', '.join(stray[:10]))
    if missing:
        fail('missing files in docs/: %s' % ', '.join(missing[:10]))

    # sitemap
    sm = open(os.path.join(DOCS, 'sitemap.xml'), encoding='utf-8').read()
    locs = set(re.findall(r'<loc>(.*?)</loc>', sm))
    if locs != {'https://keydayapp.com' + u for u in PAGES}:
        fail('sitemap lists %s' % sorted(locs))
    if open(os.path.join(DOCS, 'CNAME'), encoding='utf-8').read().strip() != 'keydayapp.com':
        fail('CNAME is not keydayapp.com')

    # colour pairs used for text (site.css tokens)
    pairs = [('#13232B', '#F5F1E8', 'ink on paper'), ('#33454C', '#F5F1E8', 'muted on paper'),
             ('#4E6068', '#F5F1E8', 'soft on paper'), ('#33454C', '#FFFDF8', 'muted on surface'),
             ('#4E6068', '#FFFDF8', 'soft on surface'), ('#174C63', '#F5F1E8', 'blue on paper'),
             ('#174C63', '#DDE8EA', 'blue on mist'), ('#13232B', '#DDE8EA', 'ink on mist'),
             ('#FFFFFF', '#174C63', 'white on blue'), ('#CFE3EA', '#174C63', 'kicker on blue'),
             ('#FFFFFF', '#0F3646', 'white on blue hover'), ('#FFFFFF', '#13232B', 'white on ink')]
    for fg, bg, name in pairs:
        r = contrast(fg, bg)
        if r < 4.5:
            fail('contrast %s %.2f:1 (needs 4.5)' % (name, r))

    # first-view weight: page + its two preloaded fonts + hero images (largest variants)
    for url, rel in (('/', 'index.html'), ('/ar/', 'ar/index.html')):
        p = parsed[url]
        total = os.path.getsize(os.path.join(DOCS, rel))
        for t, a in p.tags:
            if t == 'link' and a.get('rel') == 'preload':
                total += os.path.getsize(resolve(a['href']))
            if t == 'img' and a.get('loading') != 'lazy':
                total += os.path.getsize(resolve(a['src']))
        if total > 600_000:
            fail('%s: first view is %d KB (budget 600 KB)' % (rel, total // 1000))
        print('%-16s first view %4d KB' % (rel, total // 1000))

    if problems:
        print('\nFAIL: %d problem(s)' % len(problems))
        for m in problems:
            print(' -', m)
        sys.exit(1)
    print('check passed: %d pages' % len(PAGES))


if __name__ == '__main__':
    main()
