from svgs import *
from ._fig import circ, pt, recta, math


def _corte_recta_circ(p, u, o, r):
    """Puntos de corte de la recta p + t·u con la circunferencia (o, r). Devuelve t1 <= t2."""
    fx, fy = p[0] - o[0], p[1] - o[1]
    b = 2 * (u[0] * fx + u[1] * fy)
    c = fx * fx + fy * fy - r * r
    a = u[0] ** 2 + u[1] ** 2
    D = math.sqrt(b * b - 4 * a * c)
    return (-b - D) / (2 * a), (-b + D) / (2 * a)


def figs():
    O, r, P = (280, 120), 70, (60, 170)
    u = (1, -0.28)
    t1, t2 = _corte_recta_circ(P, u, O, r)
    A = (P[0] + t1 * u[0], P[1] + t1 * u[1])
    B = (P[0] + t2 * u[0], P[1] + t2 * u[1])
    d = math.hypot(O[0] - P[0], O[1] - P[1])
    tl = math.sqrt(d * d - r * r)
    ang = math.atan2(O[1] - P[1], O[0] - P[0]) + math.asin(r / d)
    T = (P[0] + tl * math.cos(ang), P[1] + tl * math.sin(ang))
    b = circ(*O, r, AC) + pt(*O, 'O', AC, 6, 16)
    b += line(P[0], P[1], B[0] + 20, B[1] - 20 * .28, C4, 1.6) + line(P[0], P[1], T[0], T[1], C6, 2)
    b += line(O[0], O[1], T[0], T[1], MU, 1.2, '4 3')
    b += pt(*P, 'P', FG, -14, -6) + pt(*A, 'A', C4, -4, -9) + pt(*B, 'B', C4, 6, -8) + pt(*T, 'T', C6, 6, 14)
    b += txt(220, 230, 'Pot(P) = PA · PB = PT² = d² − r²', FG, 13, 'middle', True)
    f1 = svg(380, 245, b, 'Potencia de un punto P respecto a una circunferencia: secante PA·PB y tangente PT')

    O1, r1, O2, r2 = (100, 115), 55, (330, 115), 40
    xe = ((O2[0] ** 2 - O1[0] ** 2) - (r2 ** 2 - r1 ** 2)) / (2 * (O2[0] - O1[0]))
    Q = (xe, 30)
    b = circ(*O1, r1, AC) + circ(*O2, r2, C4) + pt(*O1, 'O₁', AC, -6, 18) + pt(*O2, 'O₂', C4, -6, 18)
    b += line(O1[0], O1[1], O2[0], O2[1], MU, 1, '4 3')
    b += line(xe, 10, xe, 220, C6, 2.2) + txt(xe + 6, 214, 'eje radical', C6, 12, 'start', True)
    for o, rr, c in ((O1, r1, AC), (O2, r2, C4)):
        dd = math.hypot(o[0] - Q[0], o[1] - Q[1])
        tl = math.sqrt(dd * dd - rr * rr)
        sgn = -1 if o is O1 else 1
        ang = math.atan2(o[1] - Q[1], o[0] - Q[0]) + sgn * math.asin(rr / dd)
        Tt = (Q[0] + tl * math.cos(ang), Q[1] + tl * math.sin(ang))
        b += line(Q[0], Q[1], Tt[0], Tt[1], c, 1.6) + pt(*Tt, '', c)
    b += pt(*Q, 'Q', C6, 7, 4)
    b += txt(215, 236, 'Q tiene la misma potencia respecto a las dos: tangentes iguales', MU, 11, 'middle')
    f2 = svg(430, 245, b, 'Eje radical de dos circunferencias exteriores')
    return [('Potencia de un punto', f1, 'Desde P, el producto PA·PB es el mismo para cualquier secante y vale el cuadrado de la tangente.'),
            ('Eje radical', f2, 'Lugar de los puntos con igual potencia respecto a dos circunferencias: una recta perpendicular a la línea de centros.')]


T = dict(
    n=1, id='potencia', titulo='Potencia, eje radical y centro radical', bloque='Fundamentos geométricos', saberes=['A1'],
    objetivo='Calcular y construir la potencia de un punto respecto a una circunferencia, trazar el eje radical de dos circunferencias en cualquier posición y el centro radical de tres.',
    flash=[
        'Potencia de P respecto a una circunferencia (O, r): Pot = PA · PB = d² − r², con d = PO.',
        'Signo: positiva si P es exterior (vale PT²), nula si está en la circunferencia, negativa si es interior.',
        'Eje radical de dos circunferencias: puntos con igual potencia; recta perpendicular a O₁O₂.',
        'Si se cortan, el eje pasa por los dos puntos de corte; si son tangentes, es la tangente común en el punto de contacto.',
        'Centro radical de tres circunferencias: intersección de los tres ejes radicales (si los centros no están alineados).',
    ],
    cero=[
        'Imagina que desde un punto lanzas rectas que atraviesan una circunferencia. Cada recta la corta en dos puntos A y B.',
        'Lo sorprendente es que el producto de las dos distancias PA · PB siempre da lo mismo, sea cual sea la recta. Ese número es la potencia del punto.',
        'Con esta idea se resuelven muchas tangencias de examen sin tanteos: es la herramienta clave del bloque de geometría.',
    ],
    fondo=[
        ('Potencia de un punto', r'''<p>Dados un punto <b>P</b> y una circunferencia de centro <b>O</b> y radio <b>r</b>, cualquier recta que pase por P y corte a la circunferencia en A y B cumple que el producto <b>PA · PB</b> es constante. Ese valor es la <b>potencia</b> de P. Se demuestra por semejanza de triángulos (los triángulos PAC y PDB formados con otra secante PCD son semejantes porque los ángulos inscritos que abarcan el mismo arco son iguales). Tomando la secante que pasa por el centro, PA = d − r y PB = d + r, así que <b>Pot = d² − r²</b>. Si P es exterior, la secante límite es la <b>tangente</b> y Pot = <b>PT²</b>. Si P es interior, A y B quedan a lados opuestos y, con segmentos orientados, la potencia es negativa: −(r² − d²).</p>
<div class="box"><b>Construcción de la potencia</b> Para un punto exterior, traza la circunferencia de diámetro PO: corta a la dada en los puntos de tangencia T. PT es la raíz de la potencia (el ángulo PTO es recto).</div>'''),
        ('Eje radical', r'''<p>El <b>eje radical</b> de dos circunferencias no concéntricas es el lugar geométrico de los puntos del plano que tienen la <b>misma potencia</b> respecto a ambas. Es siempre una <b>recta perpendicular</b> a la línea de centros. Construcción según la posición: <b>secantes</b>, la recta que une los dos puntos de corte; <b>tangentes</b>, la tangente común en el punto de contacto; <b>exteriores o interiores</b>, se traza una circunferencia auxiliar que corte a las dos; los ejes radicales de la auxiliar con cada una (rectas por los puntos de corte) se cortan en un punto del eje radical buscado, y por él se traza la perpendicular a O₁O₂. Si las circunferencias son <b>concéntricas</b> no hay eje radical. Desde cualquier punto exterior del eje, las <b>tangentes</b> a las dos circunferencias miden lo mismo, y por eso la circunferencia centrada en él con ese radio corta a las dos <b>ortogonalmente</b>.</p>'''),
        ('Centro radical y aplicaciones', r'''<p>Con tres circunferencias de centros no alineados, los tres ejes radicales tomados dos a dos se cortan en un mismo punto, el <b>centro radical</b>, que tiene igual potencia respecto a las tres. Si los centros están alineados, los ejes son paralelos y no hay centro radical. Aplicaciones típicas de examen: trazar las circunferencias que pasan por dos puntos y son tangentes a una recta o a una circunferencia (problemas de Apolonio PPR y PPC), hallar la circunferencia ortogonal a tres dadas (centro en el centro radical, radio = raíz de la potencia), o determinar puntos desde los que se ven dos circunferencias con tangentes iguales.</p>
<div class="box trap"><b>Cuidado</b> El eje radical no pasa por el punto medio de O₁O₂ salvo que los radios sean iguales: está más cerca de la circunferencia pequeña.</div>'''),
    ],
    reel='d-t1-potencia', sim=('potencia', 'Laboratorio de potencia', 'Mueve el punto P y la dirección de la secante: el simulador mide PA, PB y su producto y comprueba que coincide con d² − r² y con el cuadrado de la tangente.'),
    ejemplos=[
        dict(t='Calcula', enun=r'''<p>Una circunferencia tiene r = 30 mm y un punto P está a 50 mm de su centro. Calcula la potencia y la longitud de la tangente desde P.</p>''',
             sol=r'''<p>Pot = d² − r² = 50² − 30² = 2500 − 900 = <b>1600 mm²</b>. Tangente: PT = √1600 = <b>40 mm</b>. Comprueba: el triángulo PTO es rectángulo en T con lados 30, 40, 50.</p>'''),
        dict(t='Calcula', enun=r'''<p>Dos circunferencias tienen centros separados 100 mm y radios 40 mm y 20 mm. ¿A qué distancia de O₁ está el eje radical?</p>''',
             sol=r'''<p>Sea x la distancia desde O₁ sobre la línea de centros. Igual potencia: x² − 40² = (100 − x)² − 20². x² − 1600 = 10000 − 200x + x² − 400 → 200x = 11200 → <b>x = 56 mm</b> de O₁ (44 mm de O₂): más cerca de la pequeña.</p>'''),
        dict(t='Construye', enun=r'''<p>Describe cómo trazar el eje radical de dos circunferencias exteriores.</p>''',
             sol=r'''<p>1) Traza una circunferencia auxiliar cualquiera que corte a las dos. 2) Une sus puntos de corte con la primera (eje radical e₁) y con la segunda (eje e₂). 3) e₁ y e₂ se cortan en un punto <b>R</b>, que es el centro radical de las tres y tiene igual potencia respecto a las dos dadas. 4) Por R traza la <b>perpendicular</b> a la línea de centros O₁O₂: es el eje radical. Para más precisión, repite con otra auxiliar y obtendrás un segundo punto.</p>'''),
    ],
    test=[
        dict(q='Si P está dentro de la circunferencia, su potencia es…', o=[
            ('Negativa', True, 'd < r, así que d² − r² < 0.'),
            ('Positiva', False, 'Eso ocurre si es exterior.'),
            ('Cero', False, 'Solo si está sobre la circunferencia.'),
            ('Infinita', False, 'No.')]),
        dict(q='El eje radical de dos circunferencias es…', o=[
            ('Perpendicular a la línea de centros', True, 'Siempre.'),
            ('Paralelo a la línea de centros', False, 'No.'),
            ('La mediatriz de O₁O₂', False, 'Solo si los radios son iguales.'),
            ('Una circunferencia', False, 'Es una recta.')]),
        dict(q='Dos circunferencias secantes: su eje radical…', o=[
            ('Pasa por sus dos puntos de corte', True, 'Allí la potencia es 0 para ambas.'),
            ('Es tangente a ambas', False, 'No.'),
            ('No existe', False, 'Solo no existe si son concéntricas.'),
            ('Pasa por los centros', False, 'No.')]),
        dict(q='El centro radical de tres circunferencias con centros alineados…', o=[
            ('No existe (ejes paralelos)', True, 'Los tres ejes son perpendiculares a la misma recta.'),
            ('Es el punto medio', False, 'No.'),
            ('Es el centro de la mayor', False, 'No.'),
            ('Coincide con el baricentro', False, 'No.')]),
    ],
    trucos=['Recuerda la fórmula d² − r²: permite comprobar con números cualquier construcción.', 'Circunferencia auxiliar para el eje radical: elige una grande que corte claramente a las dos.', 'La circunferencia de diámetro PO da los puntos de tangencia desde P: úsala siempre.'],
    errores=['Situar el eje radical en el punto medio de los centros con radios distintos.', 'Olvidar trazar la perpendicular a O₁O₂ tras hallar un punto del eje.', 'Confundir el centro radical con el baricentro de los centros.'],
    videos=[('4Ts7HyV18-g', 'Eje radical de dos circunferencias secantes', 'Di.Técnico')],
    mas=r'''<p>Practica con <a href="https://www.geogebra.org/geometry" rel="noopener" target="_blank">GeoGebra Geometría</a>: dibuja dos circunferencias, un punto y mide PA·PB mientras lo mueves. Es gratuito y funciona en el navegador.</p>''',
)
