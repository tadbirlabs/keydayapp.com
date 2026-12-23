"""Make every image the site serves, from the raw app screenshots and sample PDFs.

    python3 tools/images.py

Inputs (committed):
  src/img/shots/<lang>/{project,issue,markup,preview}.png   real app screens (Keyday 1.0.0)
  src/pdf/sample-report-<lang>.pdf                          the sample report Keyday made from its demo project
Outputs (committed, under docs/):
  assets/img/<key>-<width>.webp + assets/img/manifest.json, sample-report PDFs, favicons, og-en.png, og-ar.png
Run it again only when an input changes; tools/build.py reads the manifest.
Works on Windows/Linux (Pillow + pypdfium2) and macOS (native PDFKit + headless Chrome WebP/PNG).
"""
import base64
import html
import importlib.util
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'src')
OUT = os.path.join(ROOT, 'docs')
IMG_OUT = os.path.join(OUT, 'assets', 'img')
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import mark  # noqa: E402

LANGS = ('en', 'ar')
SHOT_WIDTHS = (360, 720)
PAGE_WIDTHS = (480, 960)
SHOTS = {'hero': 'project', 'how1': 'issue', 'how2': 'markup', 'how3': 'preview'}
# PDF page numbers (0-based) for each picture in the 17-page Formal 1.0.0 sample reports:
#   0 = Branded Formal Cover (logo + property cover photo + details)
#   1 = Introduction + Issue #1 with marked-up crack photo, priority, assignee, due date & tags
#   7 = Issue #6 Missing grout in shower with side-by-side Before & After photos + timestamps
PAGES = {'en': {'pdf-cover': 0, 'pdf-summary': 1, 'pdf-issues': 7},
         'ar': {'pdf-cover': 0, 'pdf-summary': 1, 'pdf-issues': 7}}
BLUE = (23, 76, 99)


def find_chrome():
    env = os.environ.get('CHROME')
    if env and os.path.exists(env):
        return env
    candidates = [
        '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
        '/Applications/Chromium.app/Contents/MacOS/Chromium',
        '/Applications/Brave Browser.app/Contents/MacOS/Brave Browser',
        '/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge',
        'C:/Program Files/Google/Chrome/Application/chrome.exe',
        'C:/Program Files (x86)/Google/Chrome/Application/chrome.exe',
        shutil.which('google-chrome') or '',
        shutil.which('chromium') or '',
    ]
    for c in candidates:
        if c and os.path.exists(c):
            return c
    raise SystemExit('Chrome/Chromium not found; set CHROME env var')


def load_content():
    spec = importlib.util.spec_from_file_location('content', os.path.join(SRC, 'content.py'))
    c = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(c)
    return c


def has_pil():
    return importlib.util.find_spec('PIL') is not None


def _chrome_webp_batch(jobs, chrome):
    """Encodes a batch of (src_png_path, key, widths, quality) to WebP via headless Chrome Canvas."""
    tmp = tempfile.mkdtemp(prefix='kd_webp_')
    prof = os.path.join(tmp, 'profile')
    manifest = {}
    try:
        for src, key, widths, q in jobs:
            job = {'src': pathlib.Path(src).resolve().as_uri(), 'key': key, 'widths': list(widths), 'q': q / 100.0}
            doc = """<!doctype html><html><body><div id="done"></div><script>
const job = %s;
const im = new Image();
im.onload = () => {
  const files = [];
  for (const w of job.widths) {
    const h = Math.round(im.naturalHeight * w / im.naturalWidth);
    const c = document.createElement('canvas');
    c.width = w; c.height = h;
    const ctx = c.getContext('2d');
    ctx.imageSmoothingEnabled = true;
    ctx.imageSmoothingQuality = 'high';
    ctx.drawImage(im, 0, 0, w, h);
    files.push({name: job.key + '-' + w + '.webp', w, h, data: c.toDataURL('image/webp', job.q)});
  }
  const big = files[files.length - 1];
  document.getElementById('done').textContent = JSON.stringify({w: big.w, h: big.h, files});
};
im.src = job.src;
</script></body></html>""" % json.dumps(job)
            hp = os.path.join(tmp, key + '.html')
            open(hp, 'w', encoding='utf-8').write(doc)
            r = subprocess.run(
                [chrome, '--headless=new', '--disable-gpu', '--allow-file-access-from-files',
                 '--user-data-dir=' + prof, '--virtual-time-budget=2500', '--dump-dom',
                 pathlib.Path(hp).as_uri()],
                check=True, capture_output=True, text=True,
            )
            m = re.search(r'<div id="done">(.*?)</div>', r.stdout, flags=re.S)
            if not m or not m.group(1).strip():
                raise SystemExit('Chrome WebP encoder empty for ' + key)
            entry = json.loads(html.unescape(m.group(1)))
            fmeta = []
            for f in entry['files']:
                raw = base64.b64decode(f['data'].split(',', 1)[1])
                open(os.path.join(IMG_OUT, f['name']), 'wb').write(raw)
                fmeta.append([f['name'], f['w']])
            manifest[key] = {'w': entry['w'], 'h': entry['h'], 'files': fmeta}
            print('  webp:', key, ', '.join('%s (%d KB)' % (f['name'], os.path.getsize(os.path.join(IMG_OUT, f['name'])) // 1024) for f in entry['files']), flush=True)
        return manifest
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def _render_pdf_pages_macos(pdf_path, wanted, tmp_dir):
    """Renders specified 0-based PDF pages at 1920px wide PNGs using native macOS PDFKit via swift."""
    items_swift = ', '.join('(%s, %d)' % (json.dumps(k), int(idx)) for k, idx in wanted.items())
    swift_code = """
import Foundation
import CoreGraphics
import ImageIO
import UniformTypeIdentifiers
import PDFKit

let pdfPath = %s
let outDir = %s
let items: [(String, Int)] = [%s]
guard let doc = PDFDocument(url: URL(fileURLWithPath: pdfPath)) else {
    fputs("open failed: \\(pdfPath)\\n", stderr); exit(1)
}
print("PAGES=\\(doc.pageCount)")
for (key, idx) in items {
    guard let page = doc.page(at: idx) else { fputs("bad page \\(idx)\\n", stderr); exit(1) }
    let b = page.bounds(for: .mediaBox)
    let scale = 1920.0 / b.width
    let w = Int((b.width * scale).rounded())
    let h = Int((b.height * scale).rounded())
    let cs = CGColorSpace(name: CGColorSpace.sRGB)!
    let ctx = CGContext(data: nil, width: w, height: h, bitsPerComponent: 8, bytesPerRow: w * 4,
                        space: cs, bitmapInfo: CGImageAlphaInfo.noneSkipLast.rawValue)!
    ctx.setFillColor(red: 1, green: 1, blue: 1, alpha: 1)
    ctx.fill(CGRect(x: 0, y: 0, width: w, height: h))
    ctx.scaleBy(x: scale, y: scale)
    page.draw(with: .mediaBox, to: ctx)
    let img = ctx.makeImage()!
    let outUrl = URL(fileURLWithPath: outDir).appendingPathComponent("\\(key).png")
    let dest = CGImageDestinationCreateWithURL(outUrl as CFURL, UTType.png.identifier as CFString, 1, nil)!
    CGImageDestinationAddImage(dest, img, nil)
    CGImageDestinationFinalize(dest)
}
""" % (json.dumps(pdf_path), json.dumps(tmp_dir), items_swift)
    script_path = os.path.join(tmp_dir, '_render_pdf.swift')
    open(script_path, 'w', encoding='utf-8').write(swift_code)
    r = subprocess.run(['swift', script_path], check=True, capture_output=True, text=True)
    m = re.search(r'PAGES=(\d+)', r.stdout)
    n = int(m.group(1)) if m else 0
    return {key: os.path.join(tmp_dir, key + '.png') for key in wanted}, n


def webp_set(im, key, widths, quality, manifest):
    from PIL import Image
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


def favicons(chrome):
    open(os.path.join(OUT, 'favicon.svg'), 'w', encoding='utf-8', newline='\n').write(mark.svg_tile(radius=0.22))
    if has_pil():
        from PIL import Image, ImageDraw
        for px, name, radius in ((32, 'favicon-32.png', 0.22), (180, 'apple-touch-icon.png', 0.0)):
            big = px * 8
            a = mark.render_mask(mark.shapes(), big, (18, 18, 90, 90), ss=2)
            tile = Image.new('RGBA', (big, big), BLUE + (255,))
            tile.paste(Image.new('RGBA', (big, big), (255, 255, 255, 255)), (0, 0), a)
            if radius:
                m = Image.new('L', (big, big), 0)
                ImageDraw.Draw(m).rounded_rectangle([0, 0, big - 1, big - 1], radius=radius * big, fill=255)
                tile.putalpha(m)
            tile.resize((px, px), Image.LANCZOS).save(os.path.join(OUT, name))
    else:
        # Render crisp favicons from the exact mark SVG using headless Chrome
        tmp = tempfile.mkdtemp(prefix='kd_fav_')
        try:
            for px, name, radius in ((32, 'favicon-32.png', 0.22), (180, 'apple-touch-icon.png', 0.0)):
                svg = mark.svg_tile(radius=radius)
                hp = os.path.join(tmp, name + '.html')
                open(hp, 'w', encoding='utf-8').write(
                    '<!doctype html><html><body style="margin:0;background:transparent;width:%dpx;height:%dpx;'
                    'overflow:hidden">%s</body></html>' % (px, px, svg.replace('<svg ', '<svg width="%d" height="%d" ' % (px, px), 1))
                )
                out = os.path.join(OUT, name)
                subprocess.run([chrome, '--headless=new', '--disable-gpu', '--hide-scrollbars',
                                '--user-data-dir=' + os.path.join(tmp, 'profile'),
                                '--default-background-color=00000000', '--force-device-scale-factor=1',
                                '--window-size=%d,%d' % (px, px), '--screenshot=' + out,
                                pathlib.Path(hp).as_uri()], check=True, capture_output=True)
        finally:
            shutil.rmtree(tmp, ignore_errors=True)


def og_images(C, chrome):
    """1200 x 630 share images, drawn by Chrome so Arabic is shaped correctly."""
    tmp = tempfile.mkdtemp(prefix='kd_og_')
    try:
        for lang in LANGS:
            rtl = lang == 'ar'
            font = 'IBM Plex Sans Arabic' if rtl else 'IBM Plex Sans'
            ff = 'IBMPlexSansArabic' if rtl else 'IBMPlexSans'
            fonts = ''.join("@font-face{font-family:'%s';src:url('%s');font-weight:%d}"
                            % (font, pathlib.Path(SRC, 'fonts', '%s-%s.woff2' % (ff, wt)).resolve().as_uri(), n)
                            for wt, n in (('Regular', 400), ('SemiBold', 600)))
            shot = pathlib.Path(SRC, 'img', 'shots', lang, 'project.png').resolve().as_uri()
            page = pathlib.Path(IMG_OUT, 'pdf-issues-%s-960.webp' % lang).resolve().as_uri()
            m = mark.svg_mark('#FFFFFF').replace('<svg ', '<svg width="54" height="54" ')
            doc = ('<!doctype html><html lang="%s" dir="%s"><head><meta charset="utf-8"><style>%s'
                   'html,body{margin:0;width:1200px;height:630px;overflow:hidden}'
                   "body{background:#174C63;color:#fff;font-family:'%s';position:relative}"
                   '.txt{position:absolute;top:0;bottom:0;inset-inline-start:0;width:640px;padding:62px 70px;'
                   'box-sizing:border-box;display:flex;flex-direction:column;justify-content:space-between}'
                   '.brand{display:inline-flex;align-self:flex-start;align-items:center;gap:14px;font-size:40px;font-weight:600}'
                   'h1{margin:0;font-size:%dpx;line-height:%s;font-weight:600;letter-spacing:%s}'
                   'p{margin:0;font-size:%dpx;color:#DDE8EA;white-space:nowrap}'
                   '.sheet{position:absolute;inset-inline-end:60px;top:70px;width:360px;border-radius:6px;'
                   'box-shadow:0 20px 50px rgba(0,0,0,.35)}'
                   '.phone{position:absolute;inset-inline-end:300px;top:40px;width:250px;background:#0E1A20;'
                   'border-radius:34px;padding:8px;box-shadow:0 24px 60px rgba(0,0,0,.4)}'
                   '.phone img{width:100%%;border-radius:27px;display:block}</style></head><body>'
                   '<img class="sheet" src="%s"><div class="phone"><img src="%s"></div>'
                   '<div class="txt"><div class="brand" dir="ltr">%s<span>Keyday</span></div><h1>%s</h1><p>%s</p>'
                   '</div></body></html>'
                   % (lang, 'rtl' if rtl else 'ltr', fonts, font, 50 if rtl else 56, '1.3' if rtl else '1.08',
                      '0' if rtl else '-.02em', 25 if rtl else 22, page, shot, m, html.escape(C.HERO['h1'][lang]),
                      html.escape(C.META['og_line'][lang])))
            p = os.path.join(tmp, 'og-%s.html' % lang)
            open(p, 'w', encoding='utf-8').write(doc)
            out = os.path.join(OUT, 'og-%s.png' % lang)
            subprocess.run([chrome, '--headless=new', '--disable-gpu', '--hide-scrollbars',
                            '--user-data-dir=' + os.path.join(tmp, 'profile'),
                            '--force-device-scale-factor=1', '--window-size=1200,630',
                            '--allow-file-access-from-files', '--virtual-time-budget=3000',
                            '--screenshot=' + out, pathlib.Path(p).as_uri()],
                           check=True, capture_output=True)
            if has_pil():
                from PIL import Image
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
    chrome = find_chrome()
    os.makedirs(IMG_OUT, exist_ok=True)
    manifest = {}
    if has_pil() and importlib.util.find_spec('pypdfium2') is not None:
        from PIL import Image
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
    else:
        tmp_pdf = tempfile.mkdtemp(prefix='kd_pdf_')
        try:
            jobs = []
            for lang in LANGS:
                for key, name in SHOTS.items():
                    jobs.append((os.path.join(SRC, 'img', 'shots', lang, name + '.png'),
                                 '%s-%s' % (key, lang), SHOT_WIDTHS, 82))
                pdf = os.path.join(SRC, 'pdf', 'sample-report-%s.pdf' % lang)
                lang_dir = os.path.join(tmp_pdf, lang)
                os.makedirs(lang_dir, exist_ok=True)
                pages, n = _render_pdf_pages_macos(pdf, PAGES[lang], lang_dir)
                for key, png_path in pages.items():
                    jobs.append((png_path, '%s-%s' % (key, lang), PAGE_WIDTHS, 80))
                dst = os.path.join(OUT, 'sample-report.pdf' if lang == 'en' else os.path.join('ar', 'sample-report.pdf'))
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                shutil.copyfile(pdf, dst)
                print(lang, 'pdf pages:', n)
            manifest.update(_chrome_webp_batch(jobs, chrome))
        finally:
            shutil.rmtree(tmp_pdf, ignore_errors=True)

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
    favicons(chrome)
    og_images(C, chrome)
    print('images: %d sets' % len(manifest))


if __name__ == '__main__':
    main()
