from svgs import *


def tabla(rows, w=420, x2=150, size=12.5, label=''):
    """rows: (nombre, texto, color). Filas de color con nombre en negrita."""
    b = ''
    w = max(w, int(x2 + max(len(e) for _, e, _ in rows) * (size - .5) * .56 + 24))
    for k, (n, e, c) in enumerate(rows):
        y = 8 + k * 27
        b += f'<rect x="8" y="{y}" width="{w-16}" height="23" rx="5" fill="{c}" opacity=".1"/>' + txt(16, y + 16, n, c, size, 'start', True) + txt(x2, y + 16, e, FG, size - .5, 'start')
    return svg(w, 16 + 27 * len(rows), b, label)


def ts(t, c=None, bold=False):
    return f'<tspan fill="{c or FG}"' + (' font-weight="700"' if bold else '') + f'>{t}</tspan>'


def frase(x, y, partes, size=14, anchor='start'):
    """partes: lista de (texto, color|None, bold)."""
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}">' + ''.join(ts(*p) for p in partes) + '</text>'


def eje(eventos, a, z, w=420, label='', alto=None):
    """Línea de tiempo horizontal. eventos: (año, texto, color, fila 0..3). Etiquetas alternas arriba/abajo."""
    X = lambda v: 20 + (v - a) * (w - 40) / (z - a)
    filas = max(e[3] for e in eventos) + 1
    y0 = 30 + 30 * ((filas + 1) // 2)
    h = alto or (y0 + 30 + 30 * (filas // 2) + 10)
    b = line(14, y0, w - 10, y0, FG, 2)
    for v, t, c, f in eventos:
        x = X(v)
        arriba = f % 2 == 0
        k = f // 2
        yt = y0 - 14 - 28 * k if arriba else y0 + 24 + 28 * k
        b += f'<circle cx="{x:.1f}" cy="{y0}" r="5" fill="{c}"/>' + line(x, y0, x, yt + (4 if arriba else -14), c, 1, '2 2')
        anc = 'start' if x < 70 else ('end' if x > w - 70 else 'middle')
        b += txt(x, yt - 9, str(int(v)) if isinstance(v, float) else (f'{-v} a. C.' if v < 0 else str(v)), c, 11, anc, True) + txt(x, yt + 4, t, FG, 10.5, anc)
    return svg(w, h, b, label)


def caja(x, y, w, h, titulo, lineas=(), c=AC, size=11.5, op=.1):
    """Rectángulo de color con título en negrita y líneas de texto debajo."""
    b = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{c}" opacity="{op}"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="none" stroke="{c}" stroke-width="1.2"/>'
    b += txt(x + w / 2, y + 17, titulo, c, size + .5, 'middle', True)
    for k, s in enumerate(lineas):
        b += txt(x + w / 2, y + 34 + 15 * k, s, FG, size - 1, 'middle')
    return b



def rejilla(cab, filas, w0=70, cw=76, rh=22, size=11.5, label='', colores=None):
    """Tabla en rejilla: cab = títulos de columna; filas = (etiqueta, [celdas])."""
    colores = colores or [AC, C2, C3, C4, C5, C6, MU]
    W = w0 + cw * len(cab) + 10
    b = ''
    for j, c in enumerate(cab):
        x = w0 + j * cw
        b += f'<rect x="{x + 2}" y="4" width="{cw - 4}" height="{rh}" rx="4" fill="{colores[j % len(colores)]}" opacity=".18"/>' + txt(x + cw / 2, 4 + rh * .72, c, colores[j % len(colores)], size, 'middle', True)
    for i, (et, celdas) in enumerate(filas):
        y = 8 + rh * (i + 1)
        if i % 2 == 0:
            b += f'<rect x="4" y="{y}" width="{W - 8}" height="{rh}" fill="{LN}" opacity=".25"/>'
        b += txt(8, y + rh * .72, et, MU, size - .5, 'start', True)
        for j, c in enumerate(celdas):
            b += txt(w0 + j * cw + cw / 2, y + rh * .72, c, FG, size)
    return svg(W, 12 + rh * (len(filas) + 1), b, label)


def linea_tiempo(eventos, a, b, label, w=540, h=230):
    """Línea de tiempo horizontal: eventos [(año, texto, color)] alternando arriba y abajo."""
    from svgs import svg, txt, line, FG
    X = lambda y: 30 + (y - a) / (b - a) * (w - 60)
    s = line(20, h / 2, w - 20, h / 2, FG, 2)
    for k in range(a, b + 1, 100 if b - a > 300 else 50):
        s += line(X(k), h / 2 - 5, X(k), h / 2 + 5, FG, 1.5) + txt(X(k), h / 2 + 18, str(k), FG, 10.5, 'middle')
    for i, (y, t, c) in enumerate(eventos):
        up = i % 2 == 0
        lv = (i // 2) % 3
        yy = h / 2 - 24 - lv * 26 if up else h / 2 + 40 + lv * 26
        s += f'<circle cx="{X(y):.1f}" cy="{h / 2}" r="5" fill="{c}"/>' + line(X(y), h / 2, X(y), yy + (6 if up else -12), c, 1)
        s += txt(X(y), yy, t, c, 11.5, 'middle', True)
    return svg(w, h, s, label)


def flujo(cajas, label='', bw=100, gap=34, h=70, size=11.5, filas=1):
    """Cadena de cajas con flechas. cajas: (título, [líneas], color). Se reparten en 'filas' filas (en zigzag no: de izquierda a derecha cada fila)."""
    por = -(-len(cajas) // filas)
    W = 10 + por * bw + (por - 1) * gap + 10
    H = 10 + filas * h + (filas - 1) * 40 + 10
    b = arrow_defs()
    pos = []
    for k, (t, ls, c) in enumerate(cajas):
        f, j = divmod(k, por)
        x, y = 10 + j * (bw + gap), 10 + f * (h + 40)
        pos.append((x, y))
        b += caja(x, y, bw, h, t, ls, c, size)
    for k in range(len(cajas) - 1):
        (x1, y1), (x2, y2) = pos[k], pos[k + 1]
        if y1 == y2:
            b += line(x1 + bw + 3, y1 + h / 2, x2 - 4, y2 + h / 2, MU, 1.6, arrow=True)
        else:
            b += line(x1 + bw / 2, y1 + h + 3, x2 + bw / 2, y2 - 4, MU, 1.6, arrow=True)
    return svg(W, H, b, label)
