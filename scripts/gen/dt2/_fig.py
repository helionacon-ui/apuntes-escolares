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


# --- Ayudantes geométricos para Dibujo Técnico ---
import math


def circ(cx, cy, r, c=FG, w=1.8, dash=None, fill='none', op=1):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" fill-opacity="{op}" stroke="{c}" stroke-width="{w}"{d}/>'


def pt(x, y, lab='', c=FG, dx=7, dy=-7, size=12.5, r=3.5, anchor='start'):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}"/>' + (txt(x + dx, y + dy, lab, c, size, anchor, True) if lab else '')


def poly(pts, c=FG, w=1.8, fill='none', op=.15, close=True, dash=None):
    s = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    tag = 'polygon' if close else 'polyline'
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<{tag} points="{s}" fill="{fill}" fill-opacity="{op}" stroke="{c}" stroke-width="{w}"{d} stroke-linejoin="round"/>'


def recta(p, q, ext=40, c=FG, w=1.5, dash=None):
    """Segmento p-q prolongado ext píxeles por cada lado."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = math.hypot(dx, dy) or 1
    ux, uy = dx / L, dy / L
    return line(p[0] - ux * ext, p[1] - uy * ext, q[0] + ux * ext, q[1] + uy * ext, c, w, dash)


def lt(x1, x2, y, lab=True):
    """Línea de tierra del sistema diédrico con sus dos trazos."""
    b = line(x1, y, x2, y, FG, 1.6)
    b += line(x1 + 4, y + 6, x1 + 22, y + 6, FG, 1.6) + line(x2 - 22, y + 6, x2 - 4, y + 6, FG, 1.6)
    return b


def arco(cx, cy, r, a1, a2, c=FG, w=1.5, dash=None):
    """Arco de a1 a a2 (grados, sentido antihorario en pantalla con y hacia abajo invertida)."""
    x1, y1 = cx + r * math.cos(math.radians(a1)), cy - r * math.sin(math.radians(a1))
    x2, y2 = cx + r * math.cos(math.radians(a2)), cy - r * math.sin(math.radians(a2))
    large = 1 if (a2 - a1) % 360 > 180 else 0
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<path d="M{x1:.1f},{y1:.1f} A{r:.1f},{r:.1f} 0 {large} 0 {x2:.1f},{y2:.1f}" fill="none" stroke="{c}" stroke-width="{w}"{d}/>'
