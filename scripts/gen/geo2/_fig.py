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


MESES = 'EFMAMJJASOND'
CLIMA = {
    'Murcia': ([10.6, 12.2, 14.3, 16.5, 20.0, 24.2, 27.2, 27.6, 24.2, 19.8, 14.6, 11.5], [27, 27, 30, 25, 28, 18, 3, 8, 32, 36, 32, 29]),
    'A Coruña': ([10.8, 11.1, 12.4, 13.0, 15.0, 17.4, 19.0, 19.6, 18.6, 16.1, 13.3, 11.5], [112, 88, 75, 88, 74, 44, 34, 35, 64, 130, 138, 131]),
    'Madrid (Retiro)': ([6.3, 7.9, 11.2, 12.9, 16.7, 22.2, 25.6, 25.1, 20.9, 15.1, 9.9, 6.9], [33, 34, 25, 45, 50, 21, 12, 10, 22, 60, 58, 51]),
}


ANUAL = {'Murcia': 297, 'A Coruña': 1014, 'Madrid (Retiro)': 421}  # totales anuales de AEMET (redondeo mensual aparte)


def climograma(nombre, T=None, P=None, w=440, h=250, label=None, pmax=None):
    """Climograma de Gaussen: barras de precipitación (escala P = 2T) y línea de temperatura."""
    if T is None:
        T, P = CLIMA[nombre]
    pmax = pmax or max(80, (int(max(P) / 20) + 1) * 20)
    tmax = pmax / 2
    x0, y0, x1, y1 = 44, h - 30, w - 44, 24
    bw = (x1 - x0) / 12
    Y = lambda v, m: y0 - v / m * (y0 - y1)
    b = ''
    for k in range(0, int(pmax) + 1, 20 if pmax <= 160 else 40):
        b += line(x0, Y(k, pmax), x1, Y(k, pmax), LN, .7) + txt(x1 + 6, Y(k, pmax) + 4, str(k), C2, 10, 'start') + txt(x0 - 6, Y(k, pmax) + 4, nf(k / 2, 0), C4, 10, 'end')
    for i in range(12):
        x = x0 + i * bw
        seco = P[i] < 2 * T[i]
        b += f'<rect x="{x + 3:.1f}" y="{Y(P[i], pmax):.1f}" width="{bw - 6:.1f}" height="{y0 - Y(P[i], pmax):.1f}" fill="{C2}" opacity="{.35 if seco else .8}"/>'
        b += txt(x + bw / 2, y0 + 14, MESES[i], FG, 10.5)
    pts = ' '.join(f'{x0 + (i + .5) * bw:.1f},{Y(T[i], tmax):.1f}' for i in range(12))
    b += f'<polyline points="{pts}" fill="none" stroke="{C4}" stroke-width="2.5"/>'
    b += line(x0, y0, x1, y0, FG, 1.2) + txt(x0 - 6, y1 - 10, 'T (°C)', C4, 10.5, 'end', True) + txt(x1 + 6, y1 - 10, 'P (mm)', C2, 10.5, 'start', True)
    tm = sum(T) / 12
    b += txt(w / 2, 14, f'{nombre} · T media {nf(tm, 1)} °C · P anual {ANUAL.get(nombre, sum(P))} mm', FG, 11.5, 'middle', True)
    return svg(w, h, b, label or f'Climograma de {nombre}')


def piramide(grupos, w=420, h=260, label='Pirámide de población', titulo=''):
    """grupos: [(etiqueta, % hombres, % mujeres)] de la base a la cima."""
    n = len(grupos)
    m = max(max(a, c) for _, a, c in grupos)
    cx, y0, y1 = w / 2, h - 26, 22
    bh = (y0 - y1) / n
    half = w / 2 - 50
    b = ''
    for i, (e, hm, mj) in enumerate(grupos):
        y = y0 - (i + 1) * bh
        b += f'<rect x="{cx - 22 - hm / m * half:.1f}" y="{y + 1:.1f}" width="{hm / m * half:.1f}" height="{bh - 2:.1f}" fill="{AC}" opacity=".75"/>'
        b += f'<rect x="{cx + 22:.1f}" y="{y + 1:.1f}" width="{mj / m * half:.1f}" height="{bh - 2:.1f}" fill="{C5}" opacity=".75"/>'
        b += txt(cx, y + bh / 2 + 3.5, e, FG, 9.5)
    b += txt(cx - 60, y0 + 16, 'Hombres (%)', AC, 11, 'middle', True) + txt(cx + 60, y0 + 16, 'Mujeres (%)', C5, 11, 'middle', True)
    if titulo:
        b += txt(cx, 14, titulo, FG, 11.5, 'middle', True)
    return svg(w, h, b, label)
