from svgs import *


def tabla(rows, w=420, x2=150, size=12.5, label=''):
    """rows: (nombre, texto, color). Filas de color con nombre en negrita."""
    b = ''
    for k, (n, e, c) in enumerate(rows):
        y = 8 + k * 27
        b += f'<rect x="8" y="{y}" width="{w-16}" height="23" rx="5" fill="{c}" opacity=".1"/>' + txt(16, y + 16, n, c, size, 'start', True) + txt(x2, y + 16, e, FG, size - .5, 'start')
    return svg(w, 16 + 27 * len(rows), b, label)


def ts(t, c=None, bold=False):
    return f'<tspan fill="{c or FG}"' + (' font-weight="700"' if bold else '') + f'>{t}</tspan>'


def frase(x, y, partes, size=14, anchor='start'):
    """partes: lista de (texto, color|None, bold)."""
    return f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}">' + ''.join(ts(*p) for p in partes) + '</text>'
