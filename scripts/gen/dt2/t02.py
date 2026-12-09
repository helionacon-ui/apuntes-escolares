from svgs import *
from ._fig import circ, pt, recta, tabla, math


def figs():
    A, B, yr = (200, 140), (215, 200), 250
    # M: corte de AB con la recta r (y = yr)
    t = (yr - A[1]) / (B[1] - A[1])
    M = (A[0] + t * (B[0] - A[0]), yr)
    MA, MB = math.hypot(M[0] - A[0], M[1] - A[1]), math.hypot(M[0] - B[0], M[1] - B[1])
    mt = math.sqrt(MA * MB)
    b = line(20, yr, 420, yr, FG, 1.8) + txt(410, yr - 6, 'r', FG, 13, 'end', True)
    b += line(A[0], A[1], M[0], M[1], MU, 1.2, '4 3')
    b += circ(M[0], M[1], mt, C6, 1.2, '3 3')
    for k, sg in enumerate((-1, 1)):
        Tx = M[0] + sg * mt
        cy = (yr * yr - A[1] ** 2 - (Tx - A[0]) ** 2) / (2 * yr - 2 * A[1])
        R = yr - cy
        b += circ(Tx, cy, R, (AC, C4)[k], 2) + pt(Tx, yr, f'T{k+1}', (AC, C4)[k], -8, 16) + pt(Tx, cy, f'O{k+1}', (AC, C4)[k], 6, 4)
    b += pt(*A, 'A', FG, 7, -4) + pt(*B, 'B', FG, 7, 4) + pt(*M, 'M', C6, 4, 16)
    b += txt(220, 284, 'MT² = MA · MB  →  T₁ y T₂ a distancia √(MA·MB) de M', FG, 11.5, 'middle', True)
    f1 = svg(440, 292, b, 'Circunferencias que pasan por dos puntos A y B y son tangentes a una recta r, resueltas por potencia')
    rows = [('PPP', 'circuncentro del triángulo', AC), ('PPR', 'potencia: eje radical = recta AB', C4),
            ('PPC', 'circunferencia auxiliar y centro radical', C6), ('PRR', 'bisectriz y homotecia (o PPR)', C3),
            ('RRR', 'incentro y exincentros', C5), ('CCC y otros', 'reducción o inversión', MU)]
    f2 = tabla(rows, x2=120, size=12, label='Casos del problema de Apolonio y método habitual')
    return [('Problema PPR', f1, 'M es el corte de AB con r. Los puntos de tangencia T₁ y T₂ están sobre r a una distancia de M igual a la raíz de su potencia.'),
            ('Los diez casos de Apolonio', f2, 'P = punto, R = recta, C = circunferencia. Las letras indican los tres datos de la circunferencia buscada.')]


T = dict(
    n=2, id='tangencias', titulo='Tangencias: problemas de Apolonio por potencia', bloque='Fundamentos geométricos', saberes=['A2', 'A1'],
    objetivo='Resolver los casos más frecuentes del problema de Apolonio (PPR, PPC, PRR) mediante potencia y eje radical, justificando la construcción.',
    flash=[
        'Problema de Apolonio: trazar circunferencias tangentes o que pasan por tres elementos (puntos, rectas, circunferencias).',
        'PPR: M = AB ∩ r; MT² = MA·MB; centros en las perpendiculares a r por T₁ y T₂. Dos soluciones.',
        'PPC: una circunferencia auxiliar por A y B corta a la dada; el centro radical da M; tangentes desde M dan T₁ y T₂.',
        'PRR: el centro está en la bisectriz de las rectas; con el simétrico de P se convierte en PPR.',
        'Siempre: el punto de tangencia, el centro de la solución y (si hay) el centro de la circunferencia dada están alineados.',
    ],
    cero=[
        'Una tangencia es un contacto «de puntillas»: dos líneas se tocan en un único punto sin cortarse.',
        'Apolonio de Perge, hace 2200 años, se preguntó cómo trazar una circunferencia que toque o pase por tres cosas dadas.',
        'Con la potencia del tema anterior, los casos de examen se resuelven con regla y compás, sin probar al azar.',
    ],
    fondo=[
        ('Propiedades de la tangencia', r'''<p>Una recta es tangente a una circunferencia si es <b>perpendicular al radio</b> en el punto de contacto. Dos circunferencias son tangentes si sus centros y el punto de tangencia están <b>alineados</b>; la distancia entre centros es la suma de radios (tangentes exteriores) o la diferencia (interiores). Los centros de las circunferencias tangentes a dos rectas están en sus <b>bisectrices</b>; los de las que pasan por dos puntos, en su <b>mediatriz</b>. Estas son las propiedades que convierten un problema de tangencias en uno de lugares geométricos.</p>'''),
        ('Casos PPR y PPC', r'''<p><b>PPR</b> (pasa por A y B, tangente a r). Toda circunferencia que pasa por A y B tiene como eje radical con cualquier otra que también pase por ellos la recta AB. Si M es el corte de AB con r, M tiene la misma potencia respecto a todas ellas: MA·MB. Como la buscada es tangente a r en T, esa potencia es MT². Así, <b>MT = √(MA·MB)</b>: se halla con la media geométrica (semicircunferencia de diámetro MA + MB, o tangente desde M a cualquier circunferencia que pase por A y B). Se lleva MT sobre r a ambos lados de M y se obtienen T₁ y T₂; los centros están en las perpendiculares a r por T y en la mediatriz de AB. Si AB es paralela a r, hay una sola solución, con T en la mediatriz. <b>PPC</b> (pasa por A y B, tangente a la circunferencia c). Se traza una circunferencia auxiliar por A y B que corte a c; su eje radical con c y la recta AB se cortan en el <b>centro radical</b> M. Desde M se trazan las tangentes a c: los puntos de contacto T₁ y T₂ son los de tangencia de las soluciones, cuyos centros están en la recta que une T con el centro de c y en la mediatriz de AB.</p>'''),
        ('Caso PRR y otros', r'''<p><b>PRR</b> (pasa por P, tangente a r y s). El centro está en la <b>bisectriz</b> de r y s (la del ángulo que contiene a P). Como la bisectriz es eje de simetría, la solución también pasa por <b>P′</b>, simétrico de P respecto a ella: el problema se reduce a <b>PPR</b> con P, P′ y r. Otra vía es la homotecia: se dibuja cualquier circunferencia tangente a r y s y se amplía desde el vértice. Los casos con circunferencias (RRC, RCC, CCC) se resuelven por <b>reducción</b> (dilatar o contraer radios para convertir una circunferencia en un punto) o por <b>inversión</b> (tema 3).</p>
<div class="box trap"><b>Cuidado</b> En la PAU se valora indicar los puntos de tangencia: márcalos siempre y nómbralos (T₁, T₂).</div>'''),
    ],
    reel='d-t2-tangencias', sim=('ppr', 'Constructor PPR', 'Mueve los puntos A y B: el simulador halla M, calcula la raíz de la potencia y dibuja las dos circunferencias que pasan por A y B y son tangentes a la recta.'),
    ejemplos=[
        dict(t='Calcula', enun=r'''<p>En un problema PPR, M está a 18 mm de A y a 50 mm de B. ¿A qué distancia de M están los puntos de tangencia?</p>''',
             sol=r'''<p>MT = √(MA·MB) = √(18·50) = √900 = <b>30 mm</b>, a cada lado de M sobre la recta r.</p>'''),
        dict(t='Construye', enun=r'''<p>Describe la construcción del caso PRR cuando las dos rectas se cortan en V.</p>''',
             sol=r'''<p>1) Traza la bisectriz b del ángulo rVs que contiene a P. 2) Halla P′, simétrico de P respecto a b (perpendicular a b por P y misma distancia). 3) Resuelve PPR con P, P′ y r: M = PP′ ∩ r, MT = √(MP·MP′). 4) Por T₁ y T₂ traza perpendiculares a r; sus cortes con b son los centros O₁ y O₂. 5) Comprueba que los radios O₁T₁ y O₁P coinciden y marca los puntos de tangencia con s.</p>'''),
        dict(t='Razona', enun=r'''<p>¿Por qué en el caso PPR con AB paralela a r solo hay una solución?</p>''',
             sol=r'''<p>No existe M (AB no corta a r). Por simetría, el punto de tangencia está en la <b>mediatriz</b> de AB, que corta a r en un único punto T; la circunferencia que pasa por A, B y T es la única solución (la otra «se va al infinito»).</p>'''),
    ],
    test=[
        dict(q='En PPR, MT es…', o=[
            ('La media geométrica de MA y MB', True, '√(MA·MB).'),
            ('La media aritmética', False, 'No.'),
            ('MA + MB', False, 'No.'),
            ('La mitad de AB', False, 'No.')]),
        dict(q='Los centros de las circunferencias tangentes a dos rectas secantes están en…', o=[
            ('Las bisectrices', True, 'Equidistan de las dos rectas.'),
            ('La mediatriz', False, 'Eso es para dos puntos.'),
            ('Una paralela', False, 'No.'),
            ('Una circunferencia', False, 'No.')]),
        dict(q='En dos circunferencias tangentes, el punto de tangencia…', o=[
            ('Está alineado con los centros', True, 'Propiedad fundamental.'),
            ('Está en el eje radical y no en la línea de centros', False, 'Está en ambos.'),
            ('Es el punto medio de los centros', False, 'Solo si r₁ = r₂ y exteriores.'),
            ('No existe', False, 'No.')]),
        dict(q='El caso PPC se resuelve con…', o=[
            ('Una circunferencia auxiliar y el centro radical', True, 'M = AB ∩ eje radical.'),
            ('La bisectriz', False, 'Eso es PRR.'),
            ('El circuncentro', False, 'Eso es PPP.'),
            ('El incentro', False, 'Eso es RRR.')]),
    ],
    trucos=['Nombra los datos con letras (PPR, PPC…) antes de empezar: te dice el método.', 'Comprueba con el compás que la solución toca de verdad: en examen se nota si «casi» es tangente.', 'Para la media geométrica, usa la semicircunferencia de diámetro MA + MB y la perpendicular en el punto de unión.'],
    errores=['Llevar MT solo a un lado de M y perder la segunda solución.', 'No marcar los puntos de tangencia.', 'Usar la bisectriz equivocada en PRR (la del ángulo que no contiene al punto).'],
    videos=[('xu2zrQGD9Kw', 'Circunferencias tangentes a una recta que pasan por dos puntos (Apolonio RPP)', 'Arturo Geometría')],
    mas=r'''<p>Busca «problema de Apolonio» en <a href="https://www.geogebra.org/" rel="noopener" target="_blank">GeoGebra</a>: hay construcciones interactivas de los diez casos hechas por profesores.</p>''',
)
