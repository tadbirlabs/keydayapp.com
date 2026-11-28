"""Keyday mark (K with an open door): one source of geometry for the logo, favicons and app icon.

Units: dp on the 108 x 108 adaptive-icon canvas, y down; visible area 18..90. Same geometry as the app icon
candidate chosen by Sayed on 2026-11-28 (D:/fieldnote-tools/icon-k-door)."""
import math

H = W = 44.0
S = W / 3.0           # stem
G = 2.3               # every cut line (door gaps, gap before the arms)
JAMB = 3.2
KNOB_R = 1.7
T = 0.25 * H          # arm thickness (perpendicular)
M_TOP, M_BOT = 0.56, 0.50
NECK = 0.30 * H
YJ_R = 0.48


def chevron(xl, y0, y1, x1, t, yj, neck):
    """'<' arms: flat vertex (height neck) at x = xl, centred on yj; terminals cut flat on y0 and y1 at x1.
    t is the perpendicular arm thickness."""
    def solve(dy):
        xa = x1 - t * 1.4
        for _ in range(60):
            th = math.atan2(dy, xa - xl)
            xa = x1 - t / math.sin(th)
        return xa
    yu, yl = yj - neck / 2, yj + neck / 2
    xa = solve(yu - y0)
    xb = solve(y1 - yl)
    # inner edges: through (x1, y0) parallel to (xl, yu)->(xa, y0); through (x1, y1) parallel to (xl, yl)->(xb, y1)
    d1 = (xa - xl, y0 - yu)
    d2 = (xb - xl, y1 - yl)
    vi = intersect((x1, y0), d1, (x1, y1), d2)
    return [(xl, yu), (xa, y0), (x1, y0), vi, (x1, y1), (xb, y1), (xl, yl)]


def intersect(p, d, q, e):
    den = d[0] * e[1] - d[1] * e[0]
    s = ((q[0] - p[0]) * e[1] - (q[1] - p[1]) * e[0]) / den
    return (p[0] + s * d[0], p[1] + s * d[1])


def polygons():
    x0 = 54 - W / 2
    x1 = x0 + W
    y0, y1 = 54 - H / 2, 54 + H / 2
    xs = x0 + S
    lx = x0 + JAMB + G
    lw = xs - lx
    ytl = y0 + 0.536 * H
    top = lambda x: ytl - M_TOP * (x - lx)
    ub = lambda x: top(x) - G * math.sqrt(1 + M_TOP ** 2)
    cx = S * 0.5
    upper = [(x0, y0 + cx * M_TOP), (x0 + cx, y0), (xs, y0), (xs, ub(xs)), (x0 + JAMB, ub(x0 + JAMB)),
             (x0 + JAMB, y1), (x0, y1)]
    leaf = [(lx, top(lx)), (xs, top(xs)), (xs, y1 - M_BOT * lw), (lx, y1)]
    knob = (lx + 0.30 * lw, y0 + 0.725 * H, KNOB_R)
    arms = chevron(xs + G, y0, y1, x1, T, y0 + YJ_R * H, NECK)
    return upper, leaf, knob, arms


def _path(poly, ox, oy, k):
    return 'M' + ' L'.join('%.3f %.3f' % ((x - ox) * k, (y - oy) * k) for x, y in poly) + ' Z'


def _knob_path(c, ox, oy, k):
    """Circle as two arcs, drawn counter to the leaf so evenodd/nonzero both cut it."""
    x, y, r = (c[0] - ox) * k, (c[1] - oy) * k, c[2] * k
    return 'M%.3f %.3f a%.3f %.3f 0 1 0 %.3f 0 a%.3f %.3f 0 1 0 %.3f 0 Z' % (x - r, y, r, r, 2 * r, r, r, -2 * r)


def svg_mark(color='#174C63', pad=0.0):
    """The mark alone on a transparent background, viewBox tight to the glyph (+pad dp)."""
    upper, leaf, knob, arms = polygons()
    ox, oy = 54 - W / 2 - pad, 54 - H / 2 - pad
    k = 1.0
    w = W + 2 * pad
    d_body = _path(upper, ox, oy, k) + ' ' + _path(arms, ox, oy, k)
    d_leaf = _path(leaf, ox, oy, k) + ' ' + _knob_path(knob, ox, oy, k)
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %.3f %.3f" role="img" aria-label="Keyday">'
            '<path fill="%s" d="%s"/><path fill="%s" fill-rule="evenodd" d="%s"/></svg>'
            % (w, H + 2 * pad, color, d_body, color, d_leaf))


def svg_tile(bg='#174C63', fg='#FFFFFF', radius=0.0):
    """App-icon tile: the visible 72 dp square, glyph as on the launcher. radius as a fraction of the side."""
    upper, leaf, knob, arms = polygons()
    ox = oy = 18.0
    k = 1.0
    r = 72 * radius
    d_body = _path(upper, ox, oy, k) + ' ' + _path(arms, ox, oy, k)
    d_leaf = _path(leaf, ox, oy, k) + ' ' + _knob_path(knob, ox, oy, k)
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 72 72" role="img" aria-label="Keyday">'
            '<rect width="72" height="72" rx="%.3f" fill="%s"/><path fill="%s" d="%s"/>'
            '<path fill="%s" fill-rule="evenodd" d="%s"/></svg>' % (r, bg, fg, d_body, fg, d_leaf))


def render_mask(shapes, px, view=(0, 0, 108, 108), ss=8):
    from PIL import Image, ImageDraw
    """Coverage mask (L) of the shapes at px x px for the given view box (dp)."""
    big = px * ss
    m = Image.new('L', (big, big), 0)
    d = ImageDraw.Draw(m)
    vx, vy, vw = view[0], view[1], view[2] - view[0]
    k = big / vw
    tr = lambda p: ((p[0] - vx) * k, (p[1] - vy) * k)
    for mode, kind, data in shapes:
        fill = 255 if mode else 0
        if kind == 'poly':
            d.polygon([tr(p) for p in data], fill=fill)
        elif kind == 'circle':
            cx, cy, r = data
            (a, b) = tr((cx - r, cy - r))
            (c, e) = tr((cx + r, cy + r))
            d.ellipse([a, b, c, e], fill=fill)
    return m.resize((px, px), Image.BOX)


def shapes():
    upper, leaf, knob, arms = polygons()
    return [(1, 'poly', upper), (1, 'poly', leaf), (0, 'circle', knob), (1, 'poly', arms)]
