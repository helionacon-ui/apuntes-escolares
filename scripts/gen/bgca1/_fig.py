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
    b += txt(x + w / 2, y + 17 if lineas else y + h / 2 + 4, titulo, c, size + .5, 'middle', True)
    for i, l in enumerate(lineas):
        b += txt(x + w / 2, y + 34 + i * 15, l, FG, size, 'middle')
    return b
