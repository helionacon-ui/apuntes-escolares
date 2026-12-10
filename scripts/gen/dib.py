"""Dibujos para «Desde cero»: piezas de dibujo sencillas (objetos, personas, escenas) que se combinan
en una ilustración por tema. Todo en SVG con los colores de la guía (variables CSS), así que funciona
en claro y oscuro. Cada función devuelve un trozo de SVG; lienzo() lo envuelve.

Uso en un paquete (scripts/gen/<pkg>/dibujos.py):
    from dib import *
    D = {1: ('Título', lienzo(420, 220, manzana(60, 80) + rotulo(...), 'descripción'), 'pie de figura'), ...}
"""
import math
from svgs import FG, MU, LN, AC, C2, C3, C4, C5, C6, txt, arrow_defs, ARR

AM = 'var(--c7,#c79a12)'   # amarillo
GR = 'var(--c8,#8a96a0)'   # gris
COLS = [AC, C2, C3, C4, C5, C6, AM]


def f(v):
    return f'{v:.1f}'.rstrip('0').rstrip('.')


def lienzo(w, h, cuerpo, label):
    return (f'<svg class="dib" viewBox="0 0 {w} {h}" role="img" aria-label="{label}" xmlns="http://www.w3.org/2000/svg" '
            f'font-family="Atkinson Hyperlegible Next,Verdana,sans-serif" font-size="15" stroke-linecap="round" stroke-linejoin="round">'
            f'{arrow_defs()}{cuerpo}</svg>')


# ---------- básicos ----------
def T(x, y, s, c=FG, size=15, anchor='middle', bold=False, italic=False):
    return txt(x, y, s, c, size, anchor, bold, italic)


def lineas(x, y, textos, c=FG, size=14, anchor='middle', dy=None, bold=False):
    dy = dy or size * 1.3
    return ''.join(T(x, y + k * dy, t, c, size, anchor, bold) for k, t in enumerate(textos))


def L(x1, y1, x2, y2, c=FG, w=2.2, dash=None, flecha=False):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    a = f' marker-end="url(#ar{ARR.get(c, "f")})"' if flecha else ''
    return f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke="{c}" stroke-width="{w}"{d}{a}/>'


def P(d, c=FG, w=2.2, fill='none', op=1, dash=None, flecha=False):
    fo = f' fill-opacity="{op}"' if fill != 'none' and op != 1 else ''
    da = f' stroke-dasharray="{dash}"' if dash else ''
    a = f' marker-end="url(#ar{ARR.get(c, "f")})"' if flecha else ''
    return f'<path d="{d}" fill="{fill}"{fo} stroke="{c}" stroke-width="{w}"{da}{a}/>'


def C(x, y, r, c=FG, fill='none', op=1, w=2.2, dash=None):
    fo = f' fill-opacity="{op}"' if fill != 'none' and op != 1 else ''
    da = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{fill}"{fo} stroke="{c}" stroke-width="{w}"{da}/>'


def E(x, y, rx, ry, c=FG, fill='none', op=1, w=2.2, rot=0):
    fo = f' fill-opacity="{op}"' if fill != 'none' and op != 1 else ''
    t = f' transform="rotate({rot} {f(x)} {f(y)})"' if rot else ''
    return f'<ellipse cx="{f(x)}" cy="{f(y)}" rx="{f(rx)}" ry="{f(ry)}" fill="{fill}"{fo} stroke="{c}" stroke-width="{w}"{t}/>'


def R(x, y, w, h, c=FG, fill='none', op=1, rx=4, sw=2.2, dash=None):
    fo = f' fill-opacity="{op}"' if fill != 'none' and op != 1 else ''
    da = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{rx}" fill="{fill}"{fo} stroke="{c}" stroke-width="{sw}"{da}/>'


def PG(pts, c=FG, fill='none', op=1, w=2.2):
    fo = f' fill-opacity="{op}"' if fill != 'none' and op != 1 else ''
    return f'<polygon points="{" ".join(f(a) + "," + f(b) for a, b in pts)}" fill="{fill}"{fo} stroke="{c}" stroke-width="{w}"/>'


def relleno(c, op=.18):
    return dict(fill=c, op=op)


def flecha(x1, y1, x2, y2, c=AC, w=2.4, texto=None, curva=0, size=13, lado=-1):
    """Flecha recta o curva (curva = flecha del arco en px), con texto opcional en el medio."""
    if curva:
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        dx, dy = x2 - x1, y2 - y1
        n = math.hypot(dx, dy) or 1
        cx, cy = mx - dy / n * curva, my + dx / n * curva
        s = P(f'M{f(x1)} {f(y1)}Q{f(cx)} {f(cy)} {f(x2)} {f(y2)}', c, w, flecha=True)
        tx, ty = (mx + cx) / 2, (my + cy) / 2
    else:
        s = L(x1, y1, x2, y2, c, w, flecha=True)
        tx, ty = (x1 + x2) / 2, (y1 + y2) / 2
    if texto:
        s += T(tx, ty + (lado * 8 if not curva else (-6 if curva > 0 else 16)), texto, c, size, 'middle', True)
    return s


def rotulo(x, y, tx, ty, texto, c=FG, size=13, anchor=None, bold=True):
    """Línea fina desde el punto (x, y) hasta el texto en (tx, ty)."""
    anchor = anchor or ('start' if tx >= x else 'end')
    return C(x, y, 2.6, c, c, 1, 1) + L(x, y, tx + (-4 if anchor == 'start' else 4), ty - 4, c, 1.2) + T(tx, ty, texto, c, size, anchor, bold)


def bocadillo(x, y, w, h, texto, c=AC, size=14, cola='abajo', lineas_=None):
    s = R(x, y, w, h, c, 'var(--surface,#fff)', 1, 12, 2)
    if cola == 'abajo':
        s += P(f'M{f(x + 18)} {f(y + h - 1)}l-6 14 20-14', c, 2, 'var(--surface,#fff)')
    elif cola == 'izq':
        s += P(f'M{f(x + 1)} {f(y + h - 14)}l-14 8 14-2', c, 2, 'var(--surface,#fff)')
    if lineas_:
        s += lineas(x + w / 2, y + h / 2 - (len(lineas_) - 1) * size * .65 + size * .35, lineas_, FG, size)
    else:
        s += T(x + w / 2, y + h / 2 + size * .35, texto, FG, size)
    return s


def etiqueta(x, y, texto, c=AC, size=13, anchor='middle'):
    """Texto dentro de una píldora de color."""
    w = len(str(texto)) * size * .58 + 16
    x0 = x - w / 2 if anchor == 'middle' else (x if anchor == 'start' else x - w)
    return R(x0, y - size - 3, w, size + 10, c, c, .16, 9, 1.4) + T(x0 + w / 2, y + 1, texto, c, size, 'middle', True)


def caja(x, y, w, h, titulo, textos=(), c=AC, size=14):
    s = R(x, y, w, h, c, c, .12, 10, 2) + T(x + w / 2, y + size + 6, titulo, c, size + 1, 'middle', True)
    return s + lineas(x + w / 2, y + 2 * size + 14, textos, FG, size - 1)


def cadena(x, y, titulos, c=None, bw=96, bh=46, gap=30, size=14):
    """Cajas en fila unidas por flechas: titulos = [(texto, color)] o [texto]."""
    s = ''
    for k, t in enumerate(titulos):
        tt, cc = (t if isinstance(t, tuple) else (t, c or COLS[k % len(COLS)]))
        xx = x + k * (bw + gap)
        s += R(xx, y, bw, bh, cc, cc, .14, 10, 2)
        partes = tt.split('|')
        s += lineas(xx + bw / 2, y + bh / 2 - (len(partes) - 1) * size * .62 + size * .35, partes, cc, size, bold=True)
        if k:
            s += L(xx - gap + 3, y + bh / 2, xx - 4, y + bh / 2, MU, 2, flecha=True)
    return s


# ---------- objetos ----------
def manzana(x, y, s=1, c=C5):
    return (P(f'M{f(x)} {f(y - 14 * s)}c{f(-8 * s)} {f(-8 * s)} {f(-26 * s)} {f(-6 * s)} {f(-26 * s)} {f(12 * s)}c0 {f(18 * s)} {f(14 * s)} {f(28 * s)} {f(26 * s)} {f(22 * s)}'
              f'c{f(12 * s)} {f(6 * s)} {f(26 * s)} {f(-4 * s)} {f(26 * s)} {f(-22 * s)}c0 {f(-18 * s)} {f(-18 * s)} {f(-20 * s)} {f(-26 * s)} {f(-12 * s)}z', c, 2, c, .25)
            + P(f'M{f(x)} {f(y - 14 * s)}q{f(2 * s)} {f(-8 * s)} {f(6 * s)} {f(-12 * s)}', FG, 2) + P(f'M{f(x + 3 * s)} {f(y - 22 * s)}q{f(10 * s)} {f(-6 * s)} {f(14 * s)} {f(2 * s)}q{f(-8 * s)} {f(4 * s)} {f(-14 * s)} {f(-2 * s)}z', C6, 1.6, C6, .4))


def bolas(x, y, n, c=AC, r=9, por_fila=5, gap=4, vacias=0):
    """n bolitas (canicas, fichas) en filas; vacias = cuántas de las últimas se dibujan huecas."""
    s = ''
    for k in range(n):
        i, j = divmod(k, por_fila)
        cx, cy = x + j * (2 * r + gap) + r, y + i * (2 * r + gap) + r
        s += C(cx, cy, r, c, 'none' if k >= n - vacias else c, .35, 2)
    return s


def unidad(x, y, a=12, c=C6):
    return R(x, y, a, a, c, c, .3, 2, 1.6)


def decena(x, y, a=12, c=C2):
    s = R(x, y, a, a * 10, c, c, .3, 2, 1.6)
    return s + ''.join(L(x, y + a * k, x + a, y + a * k, c, .9) for k in range(1, 10))


def centena(x, y, a=12, c=C3):
    s = R(x, y, a * 10, a * 10, c, c, .25, 2, 1.6)
    return s + ''.join(L(x + a * k, y, x + a * k, y + a * 10, c, .7) + L(x, y + a * k, x + a * 10, y + a * k, c, .7) for k in range(1, 10))


def bloques(x, y, n, a=11):
    """Número n con centenas, decenas y unidades dibujadas; devuelve (svg, ancho)."""
    c, d, u = n // 100, n // 10 % 10, n % 10
    s, xx = '', x
    for _ in range(c):
        s += centena(xx, y, a); xx += a * 10 + 8
    for _ in range(d):
        s += decena(xx, y, a); xx += a + 5
    xx += 4
    for k in range(u):
        s += unidad(xx + (k % 2) * (a + 3), y + a * 10 - (k // 2 + 1) * (a + 3), a)
    return s, xx + 2 * (a + 3) - x


def recta(x, y, w, a, b, paso=1, marcas=None, saltos=(), c=FG, size=13, puntos=()):
    """Recta numérica de a a b. saltos = [(desde, hasta, color, texto)]; puntos = [(valor, color, texto)]."""
    X = lambda v: x + (v - a) * w / (b - a)
    s = L(x - 8, y, x + w + 14, y, c, 2, flecha=True)
    v = a
    while v <= b + 1e-9:
        s += L(X(v), y - 6, X(v), y + 6, c, 1.6)
        if marcas is None or v in marcas:
            s += T(X(v), y + 24, str(v).replace('.', ','), MU, size)
        v = round(v + paso, 6)
    for (d, h, cc, t) in saltos:
        s += flecha(X(d), y - 8, X(h), y - 8, cc, 2.2, t, curva=-min(34, abs(X(h) - X(d)) * .45), size=size)
    for (v, cc, t) in puntos:
        s += C(X(v), y, 6, cc, cc, 1) + (T(X(v), y - 14, t, cc, size, 'middle', True) if t else '')
    return s


def moneda(x, y, valor, r=17, c=AM):
    return C(x, y, r, c, c, .3, 2) + C(x, y, r - 4, c, 'none', 1, 1) + T(x, y + 5, valor, FG, 13 if len(valor) < 3 else 11, 'middle', True)


def billete(x, y, valor, w=74, h=38, c=C2):
    return R(x, y, w, h, c, c, .2, 5, 2) + C(x + w - 16, y + h / 2, 9, c, 'none', 1, 1.4) + T(x + 24, y + h / 2 + 6, valor, FG, 16, 'middle', True)


def reloj(x, y, r, h, m, c=AC):
    s = C(x, y, r, c, 'var(--surface,#fff)', 1, 3)
    for k in range(12):
        a = math.radians(k * 30 - 90)
        s += T(x + (r - 13) * math.cos(a), y + (r - 13) * math.sin(a) + 5, str(k or 12), MU, max(10, r / 5)) if r >= 50 else L(x + (r - 6) * math.cos(a), y + (r - 6) * math.sin(a), x + (r - 2) * math.cos(a), y + (r - 2) * math.sin(a), MU, 2)
    ah = math.radians((h % 12 + m / 60) * 30 - 90)
    am = math.radians(m * 6 - 90)
    s += L(x, y, x + r * .5 * math.cos(ah), y + r * .5 * math.sin(ah), FG, 4) + L(x, y, x + r * .78 * math.cos(am), y + r * .78 * math.sin(am), C4, 3)
    return s + C(x, y, 3.5, FG, FG)


def regla(x, y, w, cm=10, c=AM):
    s = R(x, y, w, 30, c, c, .25, 3, 2)
    for k in range(cm + 1):
        xx = x + 8 + k * (w - 16) / cm
        s += L(xx, y, xx, y + 12, FG, 1.4) + T(xx, y + 25, str(k), FG, 10)
    return s


def balanza(x, y, izq='', der='', incl=0, c=MU, w=150):
    """Balanza de platillos; incl > 0 baja el lado izquierdo."""
    dy = incl * 14
    s = PG([(x - 16, y + 80), (x + 16, y + 80), (x, y + 60)], c, c, .3) + L(x, y + 60, x, y, c, 3)
    xl, xr, yl, yr = x - w / 2, x + w / 2, y + dy, y - dy
    s += L(xl, yl, xr, yr, c, 3) + C(x, y, 4, c, c)
    for xx, yy, t in ((xl, yl, izq), (xr, yr, der)):
        s += L(xx, yy, xx - 22, yy + 30, c, 1.4) + L(xx, yy, xx + 22, yy + 30, c, 1.4) + P(f'M{f(xx - 30)} {f(yy + 30)}h60q-6 12 -30 12t-30 -12z', c, 2, c, .2)
        if t:
            s += T(xx, yy + 24, t, FG, 14, 'middle', True)
    return s


def vaso(x, y, w=50, h=70, nivel=.6, c=C2, texto=''):
    s = P(f'M{f(x)} {f(y)}l{f(5)} {f(h)}h{f(w - 10)}l5 {f(-h)}', FG, 2)
    yn = y + h * (1 - nivel)
    s = P(f'M{f(x + 5 * (yn - y) / h)} {f(yn)}L{f(x + 5)} {f(y + h)}H{f(x + w - 5)}L{f(x + w - 5 * (yn - y) / h)} {f(yn)}z', c, 1, c, .35) + s
    return s + (T(x + w / 2, y + h + 18, texto, FG, 13) if texto else '')


def termometro(x, y, h=110, nivel=.5, c=C4, texto=''):
    s = R(x - 7, y, 14, h, FG, 'var(--surface,#fff)', 1, 7, 2) + C(x, y + h + 8, 12, FG, c, 1, 2)
    s += R(x - 3, y + h * (1 - nivel), 6, h * nivel + 6, c, c, 1, 2, 0)
    for k in range(1, 5):
        s += L(x + 8, y + h * k / 5, x + 14, y + h * k / 5, MU, 1.2)
    return s + (T(x + 18, y + h * (1 - nivel) + 5, texto, c, 13, 'start', True) if texto else '')


def persona(x, y, c=AC, s=1, brazos='abajo', pelo=None, pierna='quieto'):
    """Muñeco sencillo; (x, y) = cabeza. brazos: abajo, arriba, lado, saluda. pierna: quieto, corre."""
    k = s
    out = C(x, y, 11 * k, c, c, .2, 2.2) + L(x, y + 11 * k, x, y + 46 * k, c, 3)
    if pelo:
        out += P(f'M{f(x - 11 * k)} {f(y - 2 * k)}q{f(11 * k)} {f(-16 * k)} {f(22 * k)} 0', pelo, 3)
    b = {'abajo': ((-16, 40), (16, 40)), 'arriba': ((-16, -2), (16, -2)), 'lado': ((-24, 20), (24, 20)), 'saluda': ((-16, 40), (18, 0))}[brazos]
    for bx, by in b:
        out += L(x, y + 20 * k, x + bx * k, y + by * k, c, 3)
    if pierna == 'corre':
        out += L(x, y + 46 * k, x - 16 * k, y + 70 * k, c, 3) + L(x, y + 46 * k, x + 18 * k, y + 62 * k, c, 3) + L(x + 18 * k, y + 62 * k, x + 10 * k, y + 76 * k, c, 3)
    else:
        out += L(x, y + 46 * k, x - 12 * k, y + 76 * k, c, 3) + L(x, y + 46 * k, x + 12 * k, y + 76 * k, c, 3)
    return out


def cara(x, y, r=22, emo='feliz', c=AM):
    s = C(x, y, r, c, c, .25, 2) + C(x - r * .35, y - r * .2, 2.4, FG, FG) + C(x + r * .35, y - r * .2, 2.4, FG, FG)
    boca = {'feliz': f'M{f(x - r * .45)} {f(y + r * .25)}q{f(r * .45)} {f(r * .4)} {f(r * .9)} 0',
            'triste': f'M{f(x - r * .45)} {f(y + r * .5)}q{f(r * .45)} {f(-r * .4)} {f(r * .9)} 0',
            'serio': f'M{f(x - r * .4)} {f(y + r * .4)}h{f(r * .8)}',
            'sorpresa': ''}[emo]
    return s + (P(boca, FG, 2) if boca else C(x, y + r * .4, r * .15, FG))


def arbol(x, y, s=1, c=C6):
    return R(x - 6 * s, y, 12 * s, 40 * s, 'var(--c4,#8a5a2b)', 'var(--c4,#8a5a2b)', .35, 2, 2) + C(x, y - 18 * s, 30 * s, c, c, .3, 2) + C(x - 18 * s, y - 2 * s, 18 * s, c, c, .3, 2) + C(x + 18 * s, y - 2 * s, 18 * s, c, c, .3, 2)


def flor(x, y, s=1, c=C5):
    out = P(f'M{f(x)} {f(y)}v{f(50 * s)}', C6, 3) + P(f'M{f(x)} {f(y + 32 * s)}q{f(-18 * s)} {f(-4 * s)} {f(-22 * s)} {f(-18 * s)}q{f(16 * s)} {f(0)} {f(22 * s)} {f(18 * s)}', C6, 2, C6, .35)
    for k in range(6):
        a = math.radians(k * 60)
        out += C(x + 11 * s * math.cos(a), y + 11 * s * math.sin(a), 8 * s, c, c, .35, 1.6)
    return out + C(x, y, 6 * s, AM, AM, 1, 1.6)


def sol(x, y, r=20, c=AM):
    out = C(x, y, r, c, c, .45, 2)
    for k in range(8):
        a = math.radians(k * 45)
        out += L(x + (r + 6) * math.cos(a), y + (r + 6) * math.sin(a), x + (r + 16) * math.cos(a), y + (r + 16) * math.sin(a), c, 3)
    return out


def nube(x, y, s=1, c=GR, lluvia=False):
    out = P(f'M{f(x)} {f(y)}a{f(14 * s)} {f(14 * s)} 0 0 1 {f(10 * s)} {f(-22 * s)}a{f(20 * s)} {f(20 * s)} 0 0 1 {f(36 * s)} {f(-6 * s)}a{f(15 * s)} {f(15 * s)} 0 0 1 {f(24 * s)} {f(22 * s)}a{f(10 * s)} {f(10 * s)} 0 0 1 {f(-4 * s)} {f(18 * s)}h{f(-60 * s)}a{f(10 * s)} {f(10 * s)} 0 0 1 {f(-6 * s)} {f(-12 * s)}z', c, 2, c, .25)
    if lluvia:
        for k in range(4):
            out += L(x + (6 + k * 16) * s, y + 26 * s, x + (1 + k * 16) * s, y + 40 * s, C2, 2.4)
    return out


def gota(x, y, s=1, c=C2):
    return P(f'M{f(x)} {f(y)}c{f(-12 * s)} {f(16 * s)} {f(-14 * s)} {f(22 * s)} {f(-12 * s)} {f(28 * s)}a{f(13 * s)} {f(13 * s)} 0 0 0 {f(24 * s)} 0c{f(2 * s)} {f(-6 * s)} 0 {f(-12 * s)} {f(-12 * s)} {f(-28 * s)}z', c, 2, c, .35)


def montana(x, y, w=120, h=80, c=C6, nieve=True):
    out = PG([(x, y), (x + w / 2, y - h), (x + w, y)], c, c, .25)
    if nieve:
        out += PG([(x + w / 2 - w * .12, y - h * .76), (x + w / 2, y - h), (x + w / 2 + w * .12, y - h * .76), (x + w / 2, y - h * .7)], FG, 'var(--surface,#fff)', 1, 1.6)
    return out


def casa(x, y, w=70, h=56, c=C4):
    return R(x, y, w, h, c, c, .15, 2) + PG([(x - 8, y), (x + w / 2, y - h * .6), (x + w + 8, y)], c, c, .3) + R(x + w * .4, y + h * .45, w * .22, h * .55, c, c, .3, 2, 1.6) + R(x + w * .1, y + h * .2, w * .2, h * .22, C2, C2, .25, 2, 1.4)


def libro(x, y, w=90, h=60, c=AC):
    return (P(f'M{f(x)} {f(y + 6)}q{f(w / 4)} -10 {f(w / 2)} 0v{f(h)}q{f(-w / 4)} -10 {f(-w / 2)} 0z', c, 2, c, .15)
            + P(f'M{f(x + w / 2)} {f(y + 6)}q{f(w / 4)} -10 {f(w / 2)} 0v{f(h)}q{f(-w / 4)} -10 {f(-w / 2)} 0z', c, 2, c, .15)
            + ''.join(L(x + 8, y + 18 + k * 10, x + w / 2 - 8, y + 18 + k * 10 - 2, MU, 1.2) + L(x + w / 2 + 8, y + 16 + k * 10, x + w - 8, y + 18 + k * 10, MU, 1.2) for k in range(int((h - 16) / 10))))


def lapiz(x, y, l=110, ang=-30, c=AM):
    return (f'<g transform="rotate({ang} {f(x)} {f(y)})">' + R(x, y - 8, l, 16, FG, c, .5, 2, 2) + PG([(x, y - 8), (x - 20, y), (x, y + 8)], FG, 'var(--c4,#d9a066)', .5, 2)
            + PG([(x - 13, y - 3), (x - 20, y), (x - 13, y + 3)], FG, FG, 1, 1) + R(x + l - 14, y - 8, 14, 16, C5, C5, .5, 2, 2) + '</g>')


def bombilla(x, y, s=1, c=AM, encendida=True):
    out = P(f'M{f(x - 10 * s)} {f(y + 18 * s)}c{f(-14 * s)} {f(-10 * s)} {f(-20 * s)} {f(-24 * s)} {f(-10 * s)} {f(-40 * s)}a{f(22 * s)} {f(22 * s)} 0 0 1 {f(40 * s)} 0c{f(10 * s)} {f(16 * s)} {f(4 * s)} {f(30 * s)} {f(-10 * s)} {f(40 * s)}z', FG, 2, c, .5 if encendida else .05)
    out += R(x - 10 * s, y + 18 * s, 20 * s, 14 * s, FG, GR, .4, 2, 2)
    if encendida:
        for k in range(5):
            a = math.radians(-170 + k * 40)
            out += L(x + 30 * s * math.cos(a), y - 6 * s + 30 * s * math.sin(a), x + 40 * s * math.cos(a), y - 6 * s + 40 * s * math.sin(a), c, 2.4)
    return out


def pila(x, y, w=60, h=26):
    return R(x, y, w, h, FG, GR, .3, 4, 2) + R(x + w, y + h / 2 - 5, 6, 10, FG, FG, 1, 1, 1) + T(x + 12, y + h / 2 + 5, '−', FG, 15) + T(x + w - 12, y + h / 2 + 5, '+', FG, 15, 'middle', True)


def iman(x, y, s=1):
    return (P(f'M{f(x)} {f(y)}v{f(40 * s)}a{f(30 * s)} {f(30 * s)} 0 0 0 {f(60 * s)} 0v{f(-40 * s)}h{f(-18 * s)}v{f(40 * s)}a{f(12 * s)} {f(12 * s)} 0 0 1 {f(-24 * s)} 0v{f(-40 * s)}z', FG, 2, C4, .3)
            + R(x, y, 18 * s, 14 * s, FG, C4, .8, 0, 1.4) + R(x + 42 * s, y, 18 * s, 14 * s, FG, C2, .8, 0, 1.4) + T(x + 9 * s, y + 11 * s, 'N', '#fff', 11, 'middle', True) + T(x + 51 * s, y + 11 * s, 'S', '#fff', 11, 'middle', True))


def engranaje(x, y, R_=30, n=10, c=GR):
    pts = []
    for i in range(n):
        b, w = 2 * math.pi * i / n, math.pi / n
        for q, rr in ((-.5, R_), (-.28, R_ + 9), (.28, R_ + 9), (.5, R_)):
            pts.append((x + rr * math.cos(b + q * w), y + rr * math.sin(b + q * w)))
    return PG(pts, FG, c, .3, 2) + C(x, y, R_ * .35, FG, 'var(--surface,#fff)', 1, 2)


def atomo(x, y, r=40, c=AC):
    out = ''.join(E(x, y, r, r * .36, c, w=1.8, rot=a) for a in (0, 60, -60))
    return out + C(x, y, 8, C4, C4, .8, 1.6) + C(x + r, y, 4, c, c) + C(x - r * .5, y - r * .78, 4, c, c)


def molecula(x, y, atomos, enlaces=()):
    """atomos = [(dx, dy, r, color, letra)], enlaces = [(i, j)]."""
    out = ''.join(L(x + atomos[i][0], y + atomos[i][1], x + atomos[j][0], y + atomos[j][1], FG, 4) for i, j in enlaces)
    for dx, dy, r, c, t in atomos:
        out += C(x + dx, y + dy, r, FG, c, .8, 1.6) + T(x + dx, y + dy + 5, t, '#fff', max(11, r * .8), 'middle', True)
    return out


def onda(x, y, w, A=16, n=2, c=AC, ws=2.6, fase=0):
    pts = [(x + w * i / 80, y - A * math.sin(2 * math.pi * n * i / 80 + fase)) for i in range(81)]
    return P('M' + 'L'.join(f'{f(a)} {f(b)}' for a, b in pts), c, ws)


def corazon(x, y, s=1, c=C5):
    return P(f'M{f(x)} {f(y + 18 * s)}C{f(x - 30 * s)} {f(y - 2 * s)} {f(x - 14 * s)} {f(y - 24 * s)} {f(x)} {f(y - 10 * s)}C{f(x + 14 * s)} {f(y - 24 * s)} {f(x + 30 * s)} {f(y - 2 * s)} {f(x)} {f(y + 18 * s)}z', c, 2, c, .4)


def nota(x, y, c=AC, corchea=False):
    out = E(x, y, 8, 6, c, c, 1, 1.6, -20) + L(x + 7, y - 2, x + 7, y - 36, c, 2.4)
    return out + (P(f'M{f(x + 7)} {f(y - 36)}q12 6 10 20', c, 2.4) if corchea else '')


def pentagrama(x, y, w, gap=10, c=MU):
    return ''.join(L(x, y + k * gap, x + w, y + k * gap, c, 1.4) for k in range(5))


def balon(x, y, r=18, c=FG):
    return C(x, y, r, c, 'var(--surface,#fff)', 1, 2) + PG([(x + r * .35 * math.cos(math.radians(a)), y + r * .35 * math.sin(math.radians(a))) for a in range(-90, 270, 72)], c, c, 1, 1) + ''.join(L(x + r * .35 * math.cos(math.radians(a)), y + r * .35 * math.sin(math.radians(a)), x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a)), c, 1.4) for a in range(-90, 270, 72))


def cono(x, y, h=40, c=C4):
    return PG([(x - h * .3, y), (x, y - h), (x + h * .3, y)], c, c, .5) + L(x - h * .2, y - h * .35, x + h * .2, y - h * .35, 'var(--surface,#fff)', 4) + R(x - h * .42, y, h * .84, 6, c, c, .7, 1, 1.4)


def cronometro(x, y, r=26, c=FG):
    return C(x, y, r, c, 'var(--surface,#fff)', 1, 2.4) + R(x - 5, y - r - 9, 10, 7, c, c, 1, 1, 1) + L(x, y, x, y - r * .7, C4, 2.6) + L(x, y, x + r * .5, y + r * .2, c, 2)


def columna(x, y, h=90, w=40, c=MU):
    out = R(x - 6, y - 10, w + 12, 10, c, c, .2, 1, 2) + R(x - 6, y + h, w + 12, 10, c, c, .2, 1, 2)
    return out + R(x, y, w, h, c, c, .1, 0, 2) + ''.join(L(x + w * k / 4, y + 4, x + w * k / 4, y + h - 4, c, 1.4) for k in range(1, 4))


def arco(x, y, w=60, h=80, c=MU):
    return P(f'M{f(x)} {f(y + h)}V{f(y + w / 2)}a{f(w / 2)} {f(w / 2)} 0 0 1 {f(w)} 0V{f(y + h)}', c, 2.6) + P(f'M{f(x - 10)} {f(y + h)}V{f(y + w / 2 - 6)}a{f(w / 2 + 10)} {f(w / 2 + 10)} 0 0 1 {f(w + 20)} 0V{f(y + h)}', c, 1.6)


def castillo(x, y, w=110, h=70, c=MU):
    out = R(x, y, w, h, c, c, .15, 0, 2)
    for k in range(5):
        out += R(x + k * w / 5 + 2, y - 10, w / 10, 10, c, c, .15, 0, 1.6)
    return out + P(f'M{f(x + w / 2 - 12)} {f(y + h)}v-24a12 12 0 0 1 24 0v24', c, 2, c, .3)


def piramide(x, y, w=110, h=70, c=AM):
    return PG([(x, y), (x + w / 2, y - h), (x + w, y)], c, c, .3) + PG([(x + w / 2, y - h), (x + w, y), (x + w * .8, y + 6)], c, c, .5)


def barco(x, y, s=1, c=C4):
    return P(f'M{f(x)} {f(y)}h{f(80 * s)}l{f(-12 * s)} {f(18 * s)}h{f(-56 * s)}z', c, 2, c, .35) + L(x + 40 * s, y, x + 40 * s, y - 60 * s, FG, 2) + PG([(x + 42 * s, y - 56 * s), (x + 72 * s, y - 8 * s), (x + 42 * s, y - 8 * s)], AC, AC, .25)


def brujula(x, y, r=26, c=C4):
    return C(x, y, r, FG, 'var(--surface,#fff)', 1, 2) + PG([(x, y - r + 5), (x + 6, y), (x - 6, y)], c, c, 1, 1) + PG([(x, y + r - 5), (x + 6, y), (x - 6, y)], FG, GR, .5, 1) + T(x, y - r - 6, 'N', c, 13, 'middle', True)


def globo(x, y, r=40, c=C2):
    return C(x, y, r, c, c, .15, 2) + E(x, y, r * .4, r, c, w=1.4) + L(x - r, y, x + r, y, c, 1.4) + P(f'M{f(x - r * .9)} {f(y - r * .45)}q{f(r * .9)} {f(r * .2)} {f(r * 1.8)} 0M{f(x - r * .9)} {f(y + r * .45)}q{f(r * .9)} {f(-r * .2)} {f(r * 1.8)} 0', c, 1.4)


def celula(x, y, rx=70, ry=48, c=C6, vegetal=False):
    out = (R(x - rx, y - ry, 2 * rx, 2 * ry, c, c, .12, 14, 2.4) if vegetal else E(x, y, rx, ry, c, c, .12, 2.4))
    out += C(x + rx * .2, y, ry * .38, C3, C3, .3, 2) + C(x + rx * .2, y, ry * .12, C3, C3, .8, 1)
    out += E(x - rx * .5, y - ry * .35, 10, 5, C4, C4, .4, 1.4, 20) + E(x - rx * .45, y + ry * .45, 10, 5, C4, C4, .4, 1.4, -20)
    if vegetal:
        out += C(x - rx * .6, y + ry * .05, 7, C6, C6, .7, 1) + C(x + rx * .65, y - ry * .5, 7, C6, C6, .7, 1)
    return out


def hoja(x, y, s=1, c=C6):
    return P(f'M{f(x)} {f(y)}c{f(10 * s)} {f(-40 * s)} {f(50 * s)} {f(-50 * s)} {f(70 * s)} {f(-50 * s)}c0 {f(30 * s)} {f(-20 * s)} {f(60 * s)} {f(-70 * s)} {f(50 * s)}z', c, 2, c, .3) + P(f'M{f(x)} {f(y)}l{f(50 * s)} {f(-36 * s)}', c, 1.6)


def pez(x, y, s=1, c=C2):
    return P(f'M{f(x)} {f(y)}q{f(30 * s)} {f(-26 * s)} {f(60 * s)} 0q{f(-30 * s)} {f(26 * s)} {f(-60 * s)} 0zM{f(x + 60 * s)} {f(y)}l{f(16 * s)} {f(-12 * s)}v{f(24 * s)}z', c, 2, c, .3) + C(x + 14 * s, y - 3 * s, 2.4, FG, FG)


def pajaro(x, y, s=1, c=FG):
    return P(f'M{f(x - 14 * s)} {f(y)}q{f(7 * s)} {f(-9 * s)} {f(14 * s)} 0q{f(7 * s)} {f(-9 * s)} {f(14 * s)} 0', c, 2.2)


def coche(x, y, s=1, c=C4):
    return (P(f'M{f(x)} {f(y)}v{f(-18 * s)}l{f(14 * s)} {f(-4 * s)}l{f(14 * s)} {f(-16 * s)}h{f(40 * s)}l{f(16 * s)} {f(18 * s)}l{f(14 * s)} {f(2 * s)}v{f(18 * s)}z', c, 2, c, .25)
            + C(x + 22 * s, y, 10 * s, FG, 'var(--surface,#fff)', 1, 2.4) + C(x + 76 * s, y, 10 * s, FG, 'var(--surface,#fff)', 1, 2.4))


def ordenador(x, y, w=110, h=70, c=AC):
    return R(x, y, w, h, FG, c, .12, 6, 2.4) + R(x + 8, y + 8, w - 16, h - 16, c, c, .1, 3, 1.2) + L(x + w / 2, y + h, x + w / 2, y + h + 14, FG, 3) + L(x + w / 2 - 24, y + h + 14, x + w / 2 + 24, y + h + 14, FG, 3)


def movil(x, y, w=44, h=78, c=AC):
    return R(x, y, w, h, FG, c, .1, 8, 2.4) + R(x + 5, y + 10, w - 10, h - 22, c, c, .15, 2, 1) + C(x + w / 2, y + h - 6, 3, FG)


def monedas_pila(x, y, n=4, c=AM):
    return ''.join(E(x, y - k * 7, 22, 7, FG, c, .5, 1.6) for k in range(n))


def grafico_barras(x, y, w, h, valores, etiquetas=(), cols=None, maxv=None, size=12):
    maxv = maxv or max(valores)
    n = len(valores)
    bw = w / n * .62
    out = L(x, y + h, x + w, y + h, FG, 2) + L(x, y, x, y + h, FG, 2)
    for k, v in enumerate(valores):
        c = (cols or COLS)[k % len(cols or COLS)]
        bh = h * v / maxv
        bx = x + (k + .5) * w / n - bw / 2
        out += R(bx, y + h - bh, bw, bh, c, c, .45, 2, 1.6) + T(bx + bw / 2, y + h - bh - 5, str(v).replace('.', ','), c, size, 'middle', True)
        if k < len(etiquetas):
            out += T(bx + bw / 2, y + h + 16, etiquetas[k], MU, size)
    return out


def sector(x, y, r, a0, a1, c, op=.4):
    a0r, a1r = math.radians(a0 - 90), math.radians(a1 - 90)
    big = 1 if a1 - a0 > 180 else 0
    return P(f'M{f(x)} {f(y)}L{f(x + r * math.cos(a0r))} {f(y + r * math.sin(a0r))}A{f(r)} {f(r)} 0 {big} 1 {f(x + r * math.cos(a1r))} {f(y + r * math.sin(a1r))}z', c, 2, c, op)


def tarta(x, y, r, partes, cols=None):
    """partes = fracciones que suman 1."""
    out, a = '', 0
    for k, p in enumerate(partes):
        out += sector(x, y, r, a, a + 360 * p, (cols or COLS)[k % len(cols or COLS)])
        a += 360 * p
    return out


def fraccion_barra(x, y, w, h, n, k, c=AC):
    out = ''
    for i in range(n):
        out += R(x + i * w / n, y, w / n, h, c, c if i < k else 'none', .4, 0, 2)
    return out


def poligono(x, y, r, n, c=AC, rot=-90, op=.2):
    return PG([(x + r * math.cos(math.radians(rot + 360 * i / n)), y + r * math.sin(math.radians(rot + 360 * i / n))) for i in range(n)], c, c, op)


def cubo(x, y, a=50, c=AC):
    d = a * .45
    return (PG([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], c, c, .2) + PG([(x, y), (x + d, y - d), (x + a + d, y - d), (x + a, y)], c, c, .35)
            + PG([(x + a, y), (x + a + d, y - d), (x + a + d, y + a - d), (x + a, y + a)], c, c, .5))


def cilindro(x, y, r=26, h=60, c=C2):
    return (P(f'M{f(x - r)} {f(y)}v{f(h)}a{f(r)} {f(r * .35)} 0 0 0 {f(2 * r)} 0v{f(-h)}', c, 2.2, c, .25) + E(x, y, r, r * .35, c, c, .4, 2.2))


def esfera(x, y, r=34, c=C3):
    return C(x, y, r, c, c, .25, 2.2) + E(x, y, r, r * .3, c, w=1.2) + C(x - r * .35, y - r * .4, r * .18, 'none', '#fff', .6, 0)


def cono3d(x, y, r=28, h=64, c=C4):
    return P(f'M{f(x - r)} {f(y)}L{f(x)} {f(y - h)}L{f(x + r)} {f(y)}', c, 2.2, c, .25) + E(x, y, r, r * .32, c, c, .4, 2.2)


def piramide3d(x, y, a=64, c=AM):
    return PG([(x, y), (x + a, y), (x + a / 2 + 10, y - a * .9)], c, c, .25) + PG([(x + a, y), (x + a + 22, y - 14), (x + a / 2 + 10, y - a * .9)], c, c, .45)


def ejes(x, y, w, h, xl='x', yl='y', c=MU):
    return L(x, y + h, x + w, y + h, c, 1.8, flecha=True) + L(x, y + h, x, y, c, 1.8, flecha=True) + T(x + w - 2, y + h + 18, xl, c, 13, 'end', italic=True) + T(x - 8, y + 10, yl, c, 13, 'end', italic=True)


def curva(puntos, c=AC, w=3, dash=None):
    """Curva suave (Catmull-Rom) por los puntos."""
    if len(puntos) < 3:
        return P('M' + 'L'.join(f'{f(a)} {f(b)}' for a, b in puntos), c, w, dash=dash)
    d = f'M{f(puntos[0][0])} {f(puntos[0][1])}'
    pts = [puntos[0]] + list(puntos) + [puntos[-1]]
    for i in range(1, len(pts) - 2):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[i + 1], pts[i + 2]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f'C{f(c1[0])} {f(c1[1])} {f(c2[0])} {f(c2[1])} {f(p2[0])} {f(p2[1])}'
    return P(d, c, w, dash=dash)


def fn_curva(x, y, w, h, fx, xr, yr, c=AC, n=120, w_=3, dash=None):
    """Dibuja y = fx(t) para t en xr dentro de la caja (x, y, w, h) con el rango yr."""
    pts = []
    for i in range(n + 1):
        t = xr[0] + (xr[1] - xr[0]) * i / n
        v = fx(t)
        if v is None or not (yr[0] - 1e6 < v < yr[1] + 1e6):
            continue
        v = max(yr[0], min(yr[1], v))
        pts.append((x + (t - xr[0]) / (xr[1] - xr[0]) * w, y + h - (v - yr[0]) / (yr[1] - yr[0]) * h))
    return P('M' + 'L'.join(f'{f(a)} {f(b)}' for a, b in pts), c, w_, dash=dash)


def sobre(x, y, w=80, h=50, c=AC):
    return R(x, y, w, h, c, c, .12, 3, 2) + P(f'M{f(x)} {f(y)}l{f(w / 2)} {f(h * .55)} {f(w / 2)} {f(-h * .55)}', c, 2)


def bandera_meta(x, y, c=FG):
    out = L(x, y, x, y + 70, c, 2.4)
    for i in range(3):
        for j in range(4):
            out += R(x + j * 9, y + i * 9, 9, 9, c, c if (i + j) % 2 == 0 else 'var(--surface,#fff)', 1, 0, .6)
    return out


def paleta(x, y, c=C4):
    out = P(f'M{f(x)} {f(y)}c40 -30 100 -20 110 20c6 26 -20 26 -30 20c-12 -6 -22 4 -14 16c8 14 -10 26 -34 20c-40 -8 -60 -50 -32 -76z', c, 2, c, .15)
    for k, (dx, dy) in enumerate(((22, 8), (48, -2), (76, 6), (26, 34))):
        out += C(x + dx, y + dy, 7, COLS[k], COLS[k], .8, 1.4)
    return out


def marco(x, y, w, h, c=AM):
    return R(x, y, w, h, c, c, .25, 2, 3) + R(x + 9, y + 9, w - 18, h - 18, FG, 'var(--surface,#fff)', 1, 0, 1.4)


def tambor(x, y, r=26, c=C4):
    return cilindro(x, y, r, r * 1.1, c) + L(x - r * .6, y - r * 1.3, x - r * .1, y - r * .2, FG, 2.4) + L(x + r * .7, y - r * 1.2, x + r * .2, y - r * .2, FG, 2.4)


def guitarra(x, y, s=1, c=C4):
    return (C(x, y, 22 * s, c, c, .3, 2) + C(x, y - 26 * s, 16 * s, c, c, .3, 2) + C(x, y - 2 * s, 6 * s, FG, FG, 1, 1)
            + R(x - 4 * s, y - 96 * s, 8 * s, 62 * s, FG, 'var(--c4,#8a5a2b)', .5, 1, 1.6) + R(x - 7 * s, y - 108 * s, 14 * s, 14 * s, FG, FG, .6, 2, 1))


def flauta(x, y, l=120, c=AM):
    return R(x, y, l, 12, FG, c, .4, 6, 2) + ''.join(C(x + 30 + k * 14, y + 6, 3, FG, FG) for k in range(6))


def mapa_esp(x, y, s=1, c=C2, murcia=True):
    """Contorno muy simplificado de la península (orientativo, no a escala exacta)."""
    pts = [(0, 22), (30, 6), (70, 10), (110, 4), (150, 10), (176, 22), (168, 42), (150, 58), (146, 80), (128, 100), (110, 120), (80, 124), (56, 118), (40, 104), (22, 106), (24, 84), (14, 66), (16, 44)]
    out = PG([(x + a * s, y + b * s) for a, b in pts], c, c, .15)
    if murcia:
        out += C(x + 136 * s, y + 100 * s, 5, C4, C4, 1, 1) + T(x + 146 * s, y + 116 * s, 'Murcia', C4, 12, 'start', True)
    return out


def ondas_sonido(x, y, n=3, c=AC):
    return ''.join(P(f'M{f(x + 10 * k)} {f(y - 8 - 7 * k)}q{f(8 + 4 * k)} {f(8 + 7 * k)} 0 {f(16 + 14 * k)}', c, 2.4) for k in range(1, n + 1))


def check(x, y, ok=True):
    return C(x, y, 12, C6 if ok else C5, C6 if ok else C5, .2, 2) + (P(f'M{f(x - 6)} {f(y)}l4 5 8 -10', C6, 3) if ok else P(f'M{f(x - 5)} {f(y - 5)}l10 10m0 -10l-10 10', C5, 3))
