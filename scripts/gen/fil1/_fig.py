from svgs import *


def tabla(rows, w=420, x2=150, size=12.5, label=''):
    """rows: (nombre, texto, color). Filas de color con nombre en negrita."""
    b = ''
    x2 = max(x2, int(max(len(r[0]) for r in rows) * size * .6 + 20))  # que quepa la columna de nombres
    w = max(w, int(x2 + max(len(r[1]) for r in rows) * size * .53 + 16))  # y la de textos
    for k, (n, e, c) in enumerate(rows):
        y = 8 + k * 27
        b += f'<rect x="8" y="{y}" width="{w-16}" height="23" rx="5" fill="{c}" opacity=".1"/>' + txt(16, y + 16, n, c, size, 'start', True) + txt(x2, y + 16, e, FG, size - .5, 'start')
    return svg(w, 16 + 27 * len(rows), b, label)


def ts(t, c=None, bold=False):
    return f'<tspan fill="{c or FG}"' + (' font-weight="700"' if bold else '') + f'>{t}</tspan>'


def frase(x, y, partes, size=14, anchor='start'):
    """partes: lista de (texto, color|None, bold)."""
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}">' + ''.join(ts(*p) for p in partes) + '</text>'


def caja(x, y, w, h, titulo, lineas=(), c=AC, size=11.5, op=.1):
    """Rectángulo de color con título en negrita y líneas de texto debajo."""
    b = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{c}" opacity="{op}"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="none" stroke="{c}" stroke-width="1.2"/>'
    b += txt(x + w / 2, y + 17 if lineas else y + h / 2 + 4, titulo, c, size + .5, 'middle', True)
    for i, l in enumerate(lineas):
        b += txt(x + w / 2, y + 34 + i * 15, l, FG, size, 'middle')
    return b
