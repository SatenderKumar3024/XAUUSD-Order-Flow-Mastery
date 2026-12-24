"""Small SVG helpers. Every diagram is drawn on a 706 x 264 canvas."""
import html, math
NAVY, GOLD, IVORY, SLATE, INK, RULE = '#081426', '#D4AF37', '#F8F6F0', '#475569', '#172033', '#DDD6C4'
UP, DOWN, WAIT, KEY = '#15803D', '#B91C1C', '#2563EB', '#8A6A10'   # buyers, sellers, waiting orders, key levels
FONT = "Manrope, Inter, 'Segoe UI', Arial, sans-serif"


def T(x, y, s, z=13, c=INK, a='middle', w=700):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FONT}" font-size="{z}" font-weight="{w}" fill="{c}" text-anchor="{a}">{html.escape(str(s))}</text>'


def R(x, y, w, h, f='none', s='none', sw=1, r=0, op=1):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}"' + (f' fill-opacity="{op}"' if op != 1 else '') + '/>'


def C(x, y, r, f='none', s='none', sw=1): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>'


def L(x0, y0, x1, y1, c=SLATE, w=1.4, dash='', arrow=False):
    s = f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{c}" stroke-width="{w}"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
    if arrow:
        a = math.atan2(y1-y0, x1-x0); p = [(x1, y1)] + [(x1-10*math.cos(a+t), y1-10*math.sin(a+t)) for t in (.45, -.45)]
        s += f'<polygon points="{" ".join(f"{u:.1f},{v:.1f}" for u, v in p)}" fill="{c}"/>'
    return s


def D(x0, x1, y, c, w=1.8): return L(x0, y, x1, y, c, w, '6 4')
def P(pts, c=NAVY, w=2.6): return f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
def dots(pts): return ''.join(C(x, y, 5, GOLD, NAVY, 1.4) for x, y in pts)
def panel(x, w, title, c=INK, h=206, y=22): return R(x, y, w, h, IVORY, RULE, 1, 5) + T(x+w/2, y+h+24, title, 14, c)


def box(x, y, w, h, fill, a, b='', tc='#fff', stroke='none'):
    s = R(x, y, w, h, fill, stroke, 1.6, 6)
    return s + (T(x+w/2, y+h/2-3, a, 14, tc) + T(x+w/2, y+h/2+16, b, 12, tc, w=600) if b else T(x+w/2, y+h/2+5, a, 14, tc))


def candles(x0, step, data, y0, y1, w=20):
    """data = [(open, high, low, close)], prices 0 to 100. Returns the SVG and the price-to-y function."""
    Y = lambda p: y1-(y1-y0)*p/100
    s = ''
    for i, (o, h, l, c) in enumerate(data):
        x = x0+i*step; q = UP if c >= o else DOWN
        s += L(x, Y(h), x, Y(l), q, 1.8) + R(x-w/2, Y(max(o, c)), w, max(abs(Y(o)-Y(c)), 2), q)
    return s, Y
