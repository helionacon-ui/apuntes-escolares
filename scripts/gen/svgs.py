"""Figuras SVG de las guías, generadas con código (sin librerías).
Los colores usan variables CSS de la guía para que funcionen en claro y oscuro."""
import math

FG = 'var(--fg,#16202a)'
MU = 'var(--muted,#53606b)'
LN = 'var(--line,#ccd)'
AC = 'var(--tc,#1f4fd1)'
C2, C3, C4, C5, C6 = 'var(--c2,#0f8a8a)', 'var(--c3,#7a4bd1)', 'var(--c4,#c2410c)', 'var(--c5,#be185d)', 'var(--c6,#17804f)'


def nf(v, d=2):
    s = f'{v:.{d}f}'.rstrip('0').rstrip('.') if d else f'{v:.0f}'
    return s.replace('-', '−').replace('.', ',')


def svg(w, h, body, label):
    return (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}" xmlns="http://www.w3.org/2000/svg" '
            f'font-family="Atkinson Hyperlegible Next,Verdana,sans-serif" font-size="15">{body}</svg>')


def txt(x, y, s, c=FG, size=15, anchor='middle', bold=False, italic=False):
    st = (' font-weight="700"' if bold else '') + (' font-style="italic"' if italic else '')
    return f'<text x="{x:.1f}" y="{y:.1f}" fill="{c}" font-size="{size}" text-anchor="{anchor}"{st}>{s}</text>'


def arrow_defs():
    out = '<defs>'
    for k, c in (('a', AC), ('b', C4), ('c', C6), ('d', C3), ('e', C5), ('f', FG), ('g', MU)):
        out += (f'<marker id="ar{k}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
                f'<path d="M0,0 L10,5 L0,10 z" fill="{c}"/></marker>')
    return out + '</defs>'


ARR = {AC: 'a', C4: 'b', C6: 'c', C3: 'd', C5: 'e', FG: 'f', MU: 'g'}


def line(x1, y1, x2, y2, c=FG, w=2, dash=None, arrow=False):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    a = f' marker-end="url(#ar{ARR.get(c, "f")})"' if arrow else ''
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"{d}{a} stroke-linecap="round"/>'


class Plot:
    """Ejes cartesianos en una caja; f(x) en coordenadas matemáticas."""

    def __init__(self, w, h, xr, yr, pad=36):
        self.w, self.h, self.xr, self.yr, self.p = w, h, xr, yr, pad
        self.parts = [arrow_defs()]

    def X(self, x):
        return self.p + (x - self.xr[0]) / (self.xr[1] - self.xr[0]) * (self.w - 2 * self.p)

    def Y(self, y):
        return self.h - self.p - (y - self.yr[0]) / (self.yr[1] - self.yr[0]) * (self.h - 2 * self.p)

    def axes(self, xt=None, yt=None, xl='x', yl='y', grid=True):
        P = self.parts
        if grid:
            for t in (xt or []):
                P.append(line(self.X(t), self.Y(self.yr[0]), self.X(t), self.Y(self.yr[1]), LN, 1))
            for t in (yt or []):
                P.append(line(self.X(self.xr[0]), self.Y(t), self.X(self.xr[1]), self.Y(t), LN, 1))
        y0 = 0 if self.yr[0] <= 0 <= self.yr[1] else self.yr[0]
        x0 = 0 if self.xr[0] <= 0 <= self.xr[1] else self.xr[0]
        P.append(line(self.X(self.xr[0]), self.Y(y0), self.X(self.xr[1]) + 8, self.Y(y0), MU, 1.6, arrow=True))
        P.append(line(self.X(x0), self.Y(self.yr[0]), self.X(x0), self.Y(self.yr[1]) - 8, MU, 1.6, arrow=True))
        P.append(txt(self.X(self.xr[1]) + 4, self.Y(y0) - 8, xl, MU, 14, 'end', italic=True))
        P.append(txt(self.X(x0) + 8, self.Y(self.yr[1]) + 4, yl, MU, 14, 'start', italic=True))
        for t in (xt or []):
            if abs(t) > 1e-9:
                P.append(txt(self.X(t), self.Y(y0) + 18, nf(t), MU, 12.5))
        for t in (yt or []):
            if abs(t) > 1e-9:
                P.append(txt(self.X(x0) - 6, self.Y(t) + 4, nf(t), MU, 12.5, 'end'))
        return self

    def curve(self, f, a=None, b=None, c=AC, w=3, n=300, dash=None):
        a = self.xr[0] if a is None else a
        b = self.xr[1] if b is None else b
        pts, segs = [], []
        for i in range(n + 1):
            x = a + (b - a) * i / n
            try:
                y = f(x)
            except (ZeroDivisionError, ValueError, OverflowError):
                y = None
            if y is None or not math.isfinite(y) or y < self.yr[0] - 5 * (self.yr[1] - self.yr[0]) or y > self.yr[1] + 5 * (self.yr[1] - self.yr[0]):
                if len(pts) > 1:
                    segs.append(pts)
                pts = []
                continue
            pts.append(f'{self.X(x):.1f},{self.Y(max(min(y, self.yr[1] + 2), self.yr[0] - 2)):.1f}')
        if len(pts) > 1:
            segs.append(pts)
        d = f' stroke-dasharray="{dash}"' if dash else ''
        cp = f'cl{abs(hash((self.w, self.h, a, b))) % 10**6}'
        self.parts.append(f'<clipPath id="{cp}"><rect x="{self.X(self.xr[0])}" y="{self.Y(self.yr[1])}" width="{self.X(self.xr[1]) - self.X(self.xr[0])}" height="{self.Y(self.yr[0]) - self.Y(self.yr[1])}"/></clipPath>')
        for s in segs:
            self.parts.append(f'<polyline clip-path="url(#{cp})" points="{" ".join(s)}" fill="none" stroke="{c}" stroke-width="{w}"{d} stroke-linejoin="round"/>')
        return self

    def shade(self, f, g, a, b, c=AC, op=.22, n=160):
        top = [f'{self.X(a + (b - a) * i / n):.1f},{self.Y(f(a + (b - a) * i / n)):.1f}' for i in range(n + 1)]
        bot = [f'{self.X(b - (b - a) * i / n):.1f},{self.Y(g(b - (b - a) * i / n)):.1f}' for i in range(n + 1)]
        self.parts.append(f'<polygon points="{" ".join(top + bot)}" fill="{c}" opacity="{op}"/>')
        return self

    def dot(self, x, y, c=AC, r=5, label=None, dx=8, dy=-8, anchor='start', size=14):
        self.parts.append(f'<circle cx="{self.X(x):.1f}" cy="{self.Y(y):.1f}" r="{r}" fill="{c}"/>')
        if label:
            self.parts.append(txt(self.X(x) + dx, self.Y(y) + dy, label, c, size, anchor, bold=True))
        return self

    def hole(self, x, y, c=AC, r=5):
        self.parts.append(f'<circle cx="{self.X(x):.1f}" cy="{self.Y(y):.1f}" r="{r}" fill="var(--surface,#fff)" stroke="{c}" stroke-width="2.4"/>')
        return self

    def label(self, x, y, s, c=FG, size=14, anchor='middle', bold=False):
        self.parts.append(txt(self.X(x), self.Y(y), s, c, size, anchor, bold))
        return self

    def seg(self, x1, y1, x2, y2, c=FG, w=2, dash=None, arrow=False):
        self.parts.append(line(self.X(x1), self.Y(y1), self.X(x2), self.Y(y2), c, w, dash, arrow))
        return self

    def rect(self, x, y, w, h, c=AC, op=.25, stroke=None):
        X0, X1, Y0, Y1 = self.X(x), self.X(x + w), self.Y(y), self.Y(y + h)
        st = f' stroke="{stroke}" stroke-width="1.2"' if stroke else ''
        self.parts.append(f'<rect x="{min(X0, X1):.1f}" y="{min(Y0, Y1):.1f}" width="{abs(X1 - X0):.1f}" height="{abs(Y1 - Y0):.1f}" fill="{c}" opacity="{op}"{st}/>')
        return self

    def raw(self, s):
        self.parts.append(s)
        return self

    def render(self, label):
        return svg(self.w, self.h, ''.join(self.parts), label)


class Iso:
    """Proyección isométrica sencilla para dibujar el espacio (x hacia el lector-izquierda, y derecha, z arriba)."""

    def __init__(self, w, h, ox, oy, s=40):
        self.w, self.h, self.ox, self.oy, self.s = w, h, ox, oy, s
        self.parts = [arrow_defs()]

    def P(self, x, y, z):
        return self.ox + (y - .55 * x) * self.s, self.oy - z * self.s + .42 * x * self.s

    def axes(self, L=4):
        for (v, lab) in (((L, 0, 0), 'x'), ((0, L, 0), 'y'), ((0, 0, L), 'z')):
            a, b = self.P(0, 0, 0), self.P(*v)
            self.parts.append(line(a[0], a[1], b[0], b[1], MU, 1.6, arrow=True))
            self.parts.append(txt(b[0] + (6 if lab != 'x' else -10), b[1] - 4, lab, MU, 14, italic=True))
        return self

    def vec(self, a, b, c=AC, label=None, w=3, dash=None):
        p, q = self.P(*a), self.P(*b)
        self.parts.append(line(p[0], p[1], q[0], q[1], c, w, dash, arrow=dash is None))
        if label:
            self.parts.append(txt((p[0] + q[0]) / 2 + 10, (p[1] + q[1]) / 2 - 8, label, c, 16, 'start', bold=True))
        return self

    def poly(self, pts, c=AC, op=.18, stroke=None):
        s = ' '.join(f'{self.P(*p)[0]:.1f},{self.P(*p)[1]:.1f}' for p in pts)
        st = f' stroke="{stroke}" stroke-width="1.5"' if stroke else ''
        self.parts.append(f'<polygon points="{s}" fill="{c}" opacity="{op}"{st}/>')
        return self

    def dot(self, p, c=AC, label=None, dx=8, dy=-8):
        x, y = self.P(*p)
        self.parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{c}"/>')
        if label:
            self.parts.append(txt(x + dx, y + dy, label, c, 15, 'start', bold=True))
        return self

    def seg(self, a, b, c=FG, w=2, dash=None):
        p, q = self.P(*a), self.P(*b)
        self.parts.append(line(p[0], p[1], q[0], q[1], c, w, dash))
        return self

    def label(self, p, s, c=FG, size=15, anchor='start', bold=True):
        x, y = self.P(*p)
        self.parts.append(txt(x, y, s, c, size, anchor, bold))
        return self

    def raw(self, s):
        self.parts.append(s)
        return self

    def render(self, label):
        return svg(self.w, self.h, ''.join(self.parts), label)


def matriz_svg(cells, x, y, cw=46, rh=34, hl=None, c=FG, size=17):
    """Matriz con corchetes. hl: dict {(i,j): color} para resaltar casillas."""
    R, C = len(cells), len(cells[0])
    w, h = C * cw, R * rh
    out = []
    for (i, j), col in (hl or {}).items():
        out.append(f'<rect x="{x + j * cw + 3}" y="{y + i * rh + 3}" width="{cw - 6}" height="{rh - 6}" rx="7" fill="{col}" opacity=".22"/>')
    out.append(f'<path d="M{x + 8},{y} H{x} V{y + h} H{x + 8} M{x + w - 8},{y} H{x + w} V{y + h} H{x + w - 8}" fill="none" stroke="{FG}" stroke-width="2.2"/>')
    for i in range(R):
        for j in range(C):
            out.append(txt(x + j * cw + cw / 2, y + i * rh + rh / 2 + 6, str(cells[i][j]), c, size))
    return ''.join(out)
