"""Make every image the site serves, from the raw app screenshots and sample PDFs.

    python tools/images.py

Inputs (committed):
  src/img/shots/<lang>/{project,issue,markup,preview}.png   real app screens (1080 x 2400, emulator, demo-mode bar)
  src/pdf/sample-report-<lang>.pdf                           the sample report Keyday made from its sample project
Outputs (committed, under docs/):
  assets/img/<key>-<width>.webp + assets/img/manifest.json, sample-report PDFs, favicons, og-en.png, og-ar.png
Run it again only when an input changes; tools/build.py reads the manifest.
"""
import html
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'src')
OUT = os.path.join(ROOT, 'docs')
IMG_OUT = os.path.join(OUT, 'assets', 'img')
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import mark  # noqa: E402

CHROME = os.environ.get('CHROME', 'C:/Program Files/Google/Chrome/Application/chrome.exe')
LANGS = ('en', 'ar')
SHOT_WIDTHS = (360, 720)
PAGE_WIDTHS = (480, 960)
SHOTS = {'hero': 'project', 'how1': 'issue', 'how2': 'markup', 'how3': 'preview'}
# PDF page numbers (0-based) for each picture; set after looking at the sample reports.
PAGES = {'en': {'pdf-cover': 0, 'pdf-summary': 1, 'pdf-issues': 2},
         'ar': {'pdf-cover': 0, 'pdf-summary': 1, 'pdf-issues': 2}}
BLUE = (23, 76, 99)


def load_content():
    spec = importlib.util.spec_from_file_location('content', os.path.join(SRC, 'content.py'))
    c = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(c)
    return c


def webp_set(im, key, widths, quality, manifest):
    files = []
    for w in widths:
        h = round(im.size[1] * w / im.size[0])
        name = '%s-%d.webp' % (key, w)
        im.resize((w, h), Image.LANCZOS).save(os.path.join(IMG_OUT, name), 'WEBP', quality=quality, method=6)
        files.append([name, w])
    big_w = widths[-1]
    manifest[key] = {'w': big_w, 'h': round(im.size[1] * big_w / im.size[0]), 'files': files}


def render_pages(pdf_path, wanted):
    import pypdfium2 as pdfium
    doc = pdfium.PdfDocument(pdf_path)
    out = {}
    for key, idx in wanted.items():
        page = doc[idx]
        scale = 1920 / page.get_width()          # 1920 px wide master, before downsizing
        out[key] = page.render(scale=scale).to_pil().convert('RGB')
    return out, len(doc)


def favicons():
    open(os.path.join(OUT, 'favicon.svg'), 'w', encoding='utf-8', newline='\n').write(mark.svg_tile(radius=0.22))
    for px, name, radius in ((32, 'favicon-32.png', 0.22), (180, 'apple-touch-icon.png', 0.0)):
        big = px * 8
        a = mark.render_mask(mark.shapes(), big, (18, 18, 90, 90), ss=2)
        tile = Image.new('RGBA', (big, big), BLUE + (255,))
        tile.paste(Image.new('RGBA', (big, big), (255, 255, 255, 255)), (0, 0), a)
        if radius:
            from PIL import ImageDraw
            m = Image.new('L', (big, big), 0)
            ImageDraw.Draw(m).rounded_rectangle([0, 0, big - 1, big - 1], radius=radius * big, fill=255)
            tile.putalpha(m)
        tile.resize((px, px), Image.LANCZOS).save(os.path.join(OUT, name))


def og_images(C):
    """1200 x 630 share images, drawn by Chrome so Arabic is shaped correctly."""
    tmp = tempfile.mkdtemp(prefix='kd_og_')
    try:
        for lang in LANGS:
            rtl = lang == 'ar'
            font = 'IBM Plex Sans Arabic' if rtl else 'IBM Plex Sans'
            ff = 'IBMPlexSansArabic' if rtl else 'IBMPlexSans'
            fonts = ''.join("@font-face{font-family:'%s';src:url('%s');font-weight:%d}"
                            % (font, 'file:///' + os.path.join(SRC, 'fonts', '%s-%s.woff2' % (ff, wt)).replace('\\', '/'), n)
                            for wt, n in (('Regular', 400), ('SemiBold', 600)))
            shot = 'file:///' + os.path.join(SRC, 'img', 'shots', lang, 'project.png').replace('\\', '/')
            page = 'file:///' + os.path.join(IMG_OUT, 'pdf-issues-%s-960.webp' % lang).replace('\\', '/')
            m = mark.svg_mark('#FFFFFF').replace('<svg ', '<svg width="54" height="54" ')
            doc = ('<!doctype html><html lang="%s" dir="%s"><head><meta charset="utf-8"><style>%s'
                   'html,body{margin:0;width:1200px;height:630px;overflow:hidden}'
                   "body{background:#174C63;color:#fff;font-family:'%s';position:relative}"
                   '.txt{position:absolute;top:0;bottom:0;inset-inline-start:0;width:640px;padding:62px 70px;'
                   'box-sizing:border-box;display:flex;flex-direction:column;justify-content:space-between}'
                   '.brand{display:inline-flex;align-self:flex-start;align-items:center;gap:14px;font-size:40px;font-weight:600}'
                   'h1{margin:0;font-size:%dpx;line-height:%s;font-weight:600;letter-spacing:%s}'
                   'p{margin:0;font-size:26px;color:#DDE8EA}'
                   '.sheet{position:absolute;inset-inline-end:60px;top:70px;width:360px;border-radius:6px;'
                   'box-shadow:0 20px 50px rgba(0,0,0,.35)}'
                   '.phone{position:absolute;inset-inline-end:300px;top:40px;width:250px;background:#0E1A20;'
                   'border-radius:34px;padding:8px;box-shadow:0 24px 60px rgba(0,0,0,.4)}'
                   '.phone img{width:100%%;border-radius:27px;display:block}</style></head><body>'
                   '<img class="sheet" src="%s"><div class="phone"><img src="%s"></div>'
                   '<div class="txt"><div class="brand" dir="ltr">%s<span>Keyday</span></div><h1>%s</h1><p>%s</p>'
                   '</div></body></html>'
                   % (lang, 'rtl' if rtl else 'ltr', fonts, font, 50 if rtl else 56, '1.3' if rtl else '1.08',
                      '0' if rtl else '-.02em', page, shot, m, html.escape(C.HERO['h1'][lang]),
                      html.escape(C.META['og_line'][lang])))
            p = os.path.join(tmp, 'og-%s.html' % lang)
            open(p, 'w', encoding='utf-8').write(doc)
            out = os.path.join(OUT, 'og-%s.png' % lang)
            subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars',
                            '--force-device-scale-factor=1', '--window-size=1200,630',
                            '--allow-file-access-from-files', '--virtual-time-budget=3000',
                            '--screenshot=' + out, 'file:///' + p.replace('\\', '/')],
                           check=True, capture_output=True)
            Image.open(out).convert('RGB').save(out, optimize=True)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def input_hashes(C):
    """What every generated image depends on; tools/check.py recomputes it to catch a stale run."""
    import hashlib
    out = {}
    for sub in ('img', 'pdf'):
        for dp, dn, fn in os.walk(os.path.join(SRC, sub)):
            for f in sorted(fn):
                path = os.path.join(dp, f)
                out[os.path.relpath(path, SRC).replace(os.sep, '/')] = hashlib.sha256(open(path, 'rb').read()).hexdigest()
    text = '|'.join(C.HERO['h1'][l] + '|' + C.META['og_line'][l] for l in LANGS)
    out['og_text'] = hashlib.sha256(text.encode('utf-8')).hexdigest()
    out['launched'] = bool(C.LAUNCHED)
    return out


def main():
    C = load_content()
    os.makedirs(IMG_OUT, exist_ok=True)
    manifest = {}
    for lang in LANGS:
        for key, name in SHOTS.items():
            im = Image.open(os.path.join(SRC, 'img', 'shots', lang, name + '.png')).convert('RGB')
            webp_set(im, '%s-%s' % (key, lang), SHOT_WIDTHS, 82, manifest)
        pdf = os.path.join(SRC, 'pdf', 'sample-report-%s.pdf' % lang)
        pages, n = render_pages(pdf, PAGES[lang])
        for key, im in pages.items():
            webp_set(im, '%s-%s' % (key, lang), PAGE_WIDTHS, 80, manifest)
        dst = os.path.join(OUT, 'sample-report.pdf' if lang == 'en' else os.path.join('ar', 'sample-report.pdf'))
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copyfile(pdf, dst)
        print(lang, 'pdf pages:', n)
    if C.LAUNCHED:
        for lang in LANGS:
            badge = os.path.join(SRC, 'img', 'play-badge-%s.png' % lang)
            if not os.path.exists(badge):
                raise SystemExit("LAUNCHED is True but %s is missing: add Google's official badge" % badge)
            shutil.copyfile(os.path.join(SRC, 'img', 'play-badge-%s.png' % lang),
                            os.path.join(IMG_OUT, 'play-badge-%s.png' % lang))
    manifest['_inputs'] = input_hashes(C)
    json.dump(manifest, open(os.path.join(IMG_OUT, 'manifest.json'), 'w', encoding='utf-8', newline='\n'),
              indent=1, sort_keys=True)
    favicons()
    og_images(C)
    print('images: %d sets' % len(manifest))


if __name__ == '__main__':
    main()
