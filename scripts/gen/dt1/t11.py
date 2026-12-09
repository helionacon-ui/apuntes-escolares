from svgs import *
from ._fig import poly, pt, tabla, math


def figs():
    s = 1.3
    alz = [(0, 0), (60, 0), (60, 20), (25, 20), (25, 50), (0, 50)]
    def tr(pts, ox, oy):
        return [(ox + x * s, oy - y * s) for x, y in pts]
    b = poly(tr(alz, 30, 120), FG, 2.2, AC, .08) + txt(30 + 30 * s, 132, 'alzado', MU, 11, 'middle', True)
    pl = [(0, 0), (60, 0), (60, 40), (0, 40)]
    b += poly(tr(pl, 30, 250), FG, 2.2, AC, .05) + line(30 + 25 * s, 250, 30 + 25 * s, 250 - 40 * s, FG, 2.2) + txt(30 + 30 * s, 262, 'planta', MU, 11, 'middle', True)
    pf = [(0, 0), (40, 0), (40, 50), (0, 50)]
    b += poly(tr(pf, 160, 120), FG, 2.2, AC, .05) + line(160, 120 - 20 * s, 160 + 40 * s, 120 - 20 * s, FG, 1.2, '5 3') + txt(160 + 20 * s, 132, 'perfil izquierdo', MU, 11, 'middle', True)
    b += line(20, 160, 260, 160, MU, .8, '6 3') + line(140, 10, 140, 270, MU, .8, '6 3')
    yc = 120 - 50 * s - 10
    b += line(30, yc, 30 + 60 * s, yc, C4, 1) + line(30, yc - 5, 30, yc + 5, C4, 1) + line(30 + 60 * s, yc - 5, 30 + 60 * s, yc + 5, C4, 1) + txt(30 + 30 * s, yc - 4, '60', C4, 11, 'middle', True)
    f1 = svg(290, 275, b, 'Vistas de una pieza en L en el sistema europeo')
    rows = [('Formatos', 'A4 (210 × 297), A3, A2… serie A', AC), ('Línea gruesa', 'aristas vistas', FG), ('Discontinua', 'aristas ocultas', C3),
            ('Trazo y punto', 'ejes de simetría', C4), ('Cotas', 'en mm, sin unidades, una sola vez', C5), ('Sistema europeo', 'planta debajo del alzado', C2)]
    f2 = tabla(rows, x2=140, size=13, label='Normas básicas de dibujo técnico')
    return [('Vistas', f1, 'Sistema europeo: el perfil izquierdo va a la derecha del alzado. En él, la arista del escalón queda oculta (discontinua).'),
            ('Normas', f2, 'Las normas UNE e ISO hacen que cualquier técnico entienda el plano.')]


T = dict(
    n=11, id='normalizacion', titulo='Normalización: vistas, acotación y escalas', bloque='Normalización y CAD', saberes=['C1'],
    objetivo='Aplicar las normas UNE e ISO de formatos, líneas, vistas en el sistema europeo, acotación y escalas, y dibujar croquis acotados de piezas sencillas.',
    flash=[
        'Normas UNE (España), EN (Europa), ISO (internacional).',
        'Formatos serie A: A0 = 1 m²; cada uno es la mitad del anterior (A4: 210 × 297 mm).',
        'Sistema europeo: planta debajo del alzado, perfil izquierdo a la derecha.',
        'Acotación: medidas en mm, sin repetir, legibles desde abajo o la derecha.',
        'Elegir el mínimo de vistas que definan la pieza.',
    ],
    cero=[
        'Un plano es un lenguaje: las normas son su gramática.',
        'Las vistas son lo que vemos de frente, desde arriba y de lado.',
        'Las cotas indican medidas reales aunque el dibujo esté a escala.',
    ],
    fondo=[
        ('Normas y formatos', r'''<p>La normalización unifica la forma de dibujar para que los planos sean universales. Formatos <b>serie A</b>: el A0 mide 1 m² y cada formato es la mitad del anterior, con la proporción \(1 : \sqrt2\); el A4 mide 210 × 297 mm. El plano lleva márgenes y <b>cajetín</b> con título, autor, escala, fecha y número.</p>'''),
        ('Líneas y vistas', r'''<p>Línea <b>gruesa continua</b>: aristas vistas. <b>Fina discontinua</b>: aristas ocultas. <b>Fina de trazo y punto</b>: ejes de simetría y centros. <b>Fina continua</b>: cotas y rayados. Las seis vistas posibles son alzado, planta, perfiles, vista inferior y posterior. En el <b>sistema europeo</b> (primer diedro), la planta va debajo del alzado y el perfil izquierdo a su derecha; en el <b>americano</b> (tercer diedro), al revés. Se eligen las mínimas vistas necesarias, con el alzado como la más representativa.</p>'''),
        ('Acotación', r'''<p>Cada cota tiene línea de cota, líneas auxiliares, flechas o trazos oblicuos y la cifra. Reglas: medidas reales en <b>milímetros</b> sin escribir la unidad; cada medida <b>una sola vez</b>; evitar acotar aristas ocultas; cifras legibles desde abajo o desde la derecha; símbolos ⌀ (diámetro), R (radio), □ (cuadrado). Acotación en serie, en paralelo o por coordenadas.</p>'''),
        ('Croquis', r'''<p>El <b>croquis</b> es un dibujo a mano alzada, proporcionado y acotado, que se hace a pie de taller o de obra. Es el primer paso antes del plano definitivo o del modelo CAD.</p>
<div class="box trap"><b>Cuidado</b> Las cotas indican la medida real, no la del dibujo: una pieza de 60 mm se acota «60» aunque esté a escala 1:2.</div>'''),
    ],
    reel='dt1-t11-normas', sim=('escala', 'Escalas y formatos', 'Elige una escala y una medida real: el simulador calcula la medida en el plano, el formato necesario y la escala gráfica.'),
    ejemplos=[
        dict(t='Formatos', enun='¿Cuánto mide un A3? ¿Y un A5?',
             sol=r'''<p class="sol-ok">A3: 297 × 420 mm. A5: 148 × 210 mm.</p>'''),
        dict(t='Vistas', enun='En el sistema europeo, ¿dónde se coloca la planta?',
             sol=r'''<p class="sol-ok">Debajo del alzado, alineada con él.</p>'''),
        dict(t='Acotación', enun='Una pieza a escala 1:2 tiene en el dibujo una arista de 35 mm. ¿Qué cota escribes?',
             sol=r'''<p class="sol-ok">70 (la medida real en milímetros).</p>'''),
    ],
    test=[
        dict(q='Las aristas ocultas se dibujan con línea…', o=[('fina discontinua', True, 'Trazos cortos.'), ('gruesa continua', False, 'Vistas.'), ('de trazo y punto', False, 'Ejes.'), ('fina continua', False, 'Cotas.')]),
        dict(q='El formato A4 mide…', o=[('210 × 297 mm', True, 'Serie A.'), ('200 × 300 mm', False, 'No.'), ('297 × 420 mm', False, 'A3.'), ('216 × 279 mm', False, 'Carta.')]),
        dict(q='En el sistema europeo, el perfil izquierdo se coloca…', o=[('a la derecha del alzado', True, 'Primer diedro.'), ('a la izquierda', False, 'Americano.'), ('encima', False, 'No.'), ('debajo', False, 'Planta.')]),
        dict(q='Las cotas se escriben…', o=[('en mm y sin unidad', True, 'Norma.'), ('en cm', False, 'No.'), ('con «mm» detrás', False, 'No hace falta.'), ('en metros', False, 'No.')]),
    ],
    trucos=['Europeo: «la planta pisa debajo».', 'Cada medida una vez.', 'Cotas reales, no del dibujo.'],
    errores=['Repetir cotas.', 'Acotar sobre aristas ocultas.', 'Colocar las vistas en sistema americano sin indicarlo.'],
    videos=[('SEuHGYSJpeE','Cómo dibujar vistas de piezas: sistema europeo','Profe A4')],
    mas=r'''<p>Haz el croquis acotado de un objeto de tu mesa (un sacapuntas, una goma) con alzado, planta y perfil.</p>''',
)
