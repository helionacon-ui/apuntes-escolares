from svgs import *
from ._fig import circ, pt, recta, arco, tabla, math


def _path_arc(c, r, p1, p2, col, w=2.4):
    return f'<path d="M{p1[0]:.1f},{p1[1]:.1f} A{r:.1f},{r:.1f} 0 0 1 {p2[0]:.1f},{p2[1]:.1f}" fill="none" stroke="{col}" stroke-width="{w}"/>'


def figs():
    cx, cy, r = 180, 130, 50
    s2 = math.sqrt(2)
    Cc, Dd = (cx, cy - r), (cx, cy + r)
    O1, O2 = (cx - r, cy), (cx + r, cy)
    T1 = (cx - s2 * r, cy + s2 * r - r)
    T2 = (cx + s2 * r, cy + s2 * r - r)
    T3 = (cx - s2 * r, cy - s2 * r + r)
    T4 = (cx + s2 * r, cy - s2 * r + r)
    b = line(cx, cy - 2.4 * r, cx, cy + 2.4 * r, MU, 1, '6 3') + line(cx - 2.6 * r, cy, cx + 2.6 * r, cy, MU, 1, '6 3')
    for a, p in [(Cc, T1), (Cc, T2), (Dd, T3), (Dd, T4)]:
        b += line(*a, *p, C4, 1, '3 3')
    b += _path_arc(Cc, 2 * r, T2, T1, AC) + _path_arc(Dd, 2 * r, T3, T4, AC)
    rs = r * (2 - s2)
    b += _path_arc(O1, rs, T1, T3, AC) + _path_arc(O2, rs, T4, T2, AC)
    b += pt(*Cc, 'C', FG, 6, -6) + pt(*Dd, 'D', FG, 6, 16) + pt(*O1, 'O₁', C4, -12, 18) + pt(*O2, 'O₂', C4, 4, 18)
    f1 = svg(360, 270, b, 'Óvalo conocido el eje menor CD')
    rows = [('Óvalo', 'cuatro arcos, dos ejes de simetría', AC), ('Ovoide', 'un solo eje de simetría (huevo)', C3), ('Espiral', 'arcos con centros en un polígono', C4),
            ('Elipse', 'suma de distancias a los focos constante', C5), ('Parábola', 'equidista de foco y directriz', C2), ('Hipérbola', 'diferencia de distancias constante', C6)]
    f2 = tabla(rows, x2=110, size=13, label='Curvas técnicas y cónicas')
    return [('Óvalo', f1, 'Arcos de centros C, D, O₁ y O₂ enlazados en los puntos de tangencia.'),
            ('Curvas', f2, 'Óvalos y espirales son curvas técnicas: arcos de circunferencia enlazados.')]


T = dict(
    n=6, id='curvas', titulo='Curvas técnicas y cónicas', bloque='Fundamentos geométricos', saberes=['A4'],
    objetivo='Construir óvalos, ovoides y espirales como enlaces de arcos y comprender la elipse, la parábola y la hipérbola como lugares geométricos.',
    flash=[
        'Curvas técnicas: formadas por arcos de circunferencia enlazados.',
        'Óvalo: dos ejes de simetría. Ovoide: uno.',
        'Espiral de dos, tres o más centros.',
        'Elipse: PF + PF′ = 2a. Parábola: PF = distancia a la directriz.',
        'Hipérbola: |PF − PF′| = 2a.',
    ],
    cero=[
        'Un óvalo parece una elipse, pero está hecho con cuatro arcos de compás.',
        'Las cónicas aparecen al cortar un cono con un plano.',
        'Los jardineros trazan elipses con una cuerda y dos estacas.',
    ],
    fondo=[
        ('Óvalos y ovoides', r'''<p>El <b>óvalo</b> es una curva cerrada formada por cuatro arcos tangentes, con dos ejes de simetría. Se construye conocido el eje mayor, el menor o ambos. Conocido el <b>eje menor CD</b>: la circunferencia de diámetro CD corta al eje mayor en O₁ y O₂; desde C y D se trazan arcos de radio CD entre las rectas CO₁, CO₂, DO₁ y DO₂; se cierran con arcos de centros O₁ y O₂. El <b>ovoide</b> tiene un solo eje de simetría.</p>'''),
        ('Espirales', r'''<p>Las <b>espirales</b> técnicas se trazan con arcos cuyos centros son los vértices de un segmento o de un polígono, aumentando el radio en cada vuelta. La espiral de Arquímedes avanza el mismo paso en cada vuelta; la espiral logarítmica (concha del nautilus) crece en proporción.</p>'''),
        ('Cónicas', r'''<p>Al cortar una superficie cónica con un plano se obtienen: <b>elipse</b> (el plano corta todas las generatrices), <b>parábola</b> (paralelo a una generatriz) e <b>hipérbola</b> (paralelo a dos generatrices). Como lugares geométricos: elipse, suma de distancias a los focos constante (2a); hipérbola, diferencia constante; parábola, igual distancia a un foco y a una recta directriz.</p>'''),
        ('Aplicaciones', r'''<p>Óvalos en arcos rebajados y plazas (la plaza de San Pedro en Roma es una elipse aproximada por arcos); parábolas en antenas y faros (el foco concentra los rayos); elipses en órbitas planetarias. En arquitectura se prefieren los óvalos porque se replantean con radios.</p>
<div class="box trap"><b>Cuidado</b> El óvalo no es una elipse: se le parece, pero está formado por arcos de circunferencia.</div>'''),
    ],
    reel='dt1-t6-curvas', sim=('elipse', 'El método del jardinero', 'Fija los focos y la longitud de la cuerda: el simulador traza la elipse y comprueba que la suma de distancias es constante.'),
    ejemplos=[
        dict(t='Elipse', enun='Una elipse tiene eje mayor 10 cm y distancia focal 6 cm. ¿Cuánto mide el semieje menor?',
             sol=r'''<p>\(a = 5\), \(c = 3\), \(b = \sqrt{a^2 - c^2} = 4\).</p><p class="sol-ok">4 cm (eje menor 8 cm).</p>'''),
        dict(t='Parábola', enun='¿Por qué las antenas parabólicas tienen el receptor en el foco?',
             sol=r'''<p class="sol-ok">Porque todos los rayos paralelos al eje que llegan a la parábola se reflejan hacia el foco.</p>'''),
        dict(t='Óvalo', enun='En el óvalo de la figura, ¿cuál es el radio de los arcos pequeños si el eje menor mide 10 cm?',
             sol=r'''<p>\(r = 5(2 - \sqrt2) \approx 2{,}93\) cm.</p><p class="sol-ok">Unos 2,9 cm.</p>'''),
    ],
    test=[
        dict(q='En la elipse es constante…', o=[('la suma de distancias a los focos', True, '2a.'), ('la diferencia', False, 'Hipérbola.'), ('la distancia a la directriz', False, 'Parábola.'), ('el radio', False, 'Circunferencia.')]),
        dict(q='El ovoide tiene…', o=[('un eje de simetría', True, 'Forma de huevo.'), ('dos ejes', False, 'Óvalo.'), ('ninguno', False, 'No.'), ('infinitos', False, 'Circunferencia.')]),
        dict(q='La parábola se obtiene con un plano…', o=[('paralelo a una generatriz', True, 'Una rama abierta.'), ('perpendicular al eje', False, 'Circunferencia.'), ('paralelo a dos generatrices', False, 'Hipérbola.'), ('que corta todas', False, 'Elipse.')]),
        dict(q='Un óvalo está formado por…', o=[('arcos de circunferencia enlazados', True, 'Curva técnica.'), ('una elipse exacta', False, 'No.'), ('segmentos', False, 'No.'), ('una parábola', False, 'No.')]),
    ],
    trucos=['Óvalo = 4 arcos; marca los puntos de tangencia en las rectas de centros.', 'Elipse: a² = b² + c².', 'Cónicas: piensa en el ángulo del plano.'],
    errores=['Dibujar el óvalo a mano alzada.', 'Confundir óvalo y elipse.', 'Olvidar que la hipérbola tiene dos ramas.'],
    videos=[('WY570x9duoQ','Óvalo conocido el eje menor','María de las Mercedes Orbaneja Fernández')],
    mas=r'''<p>Traza una elipse en el patio con dos picas y una cuerda (método del jardinero) y mide sus ejes.</p>''',
)
