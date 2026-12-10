from svgs import *
from ._fig import tabla


def figs():
    P = Plot(440, 270, (0, 100), (1000, 1500), pad=42)
    P.axes(xt=[20, 40, 60, 80], yt=[1100, 1200, 1300, 1400], xl='% Ni', yl='T (°C)')
    P.curve(lambda x: 1085 + 3.7 * x + 0.03 * x * (100 - x), 0, 100, c=C4)
    P.curve(lambda x: 1085 + 3.7 * x - 0.03 * x * (100 - x), 0, 100, c=AC)
    P.label(20, 1420, 'líquido', C4, 13)
    P.label(82, 1150, 'sólido (α)', AC, 13)
    P.label(45, 1265, 'L + α', FG, 13)
    P.seg(60, 1000, 60, 1500, MU, 1.5, '4 4')
    P.label(60, 1015, 'C₀ = 60 %', MU, 12)
    T0 = 1250
    import math
    xl = (6.7 - math.sqrt(6.7 ** 2 - 0.12 * (T0 - 1085))) / 0.06
    xs = (-0.7 + math.sqrt(0.49 + 0.12 * (T0 - 1085))) / 0.06
    P.seg(xl, T0, xs, T0, C6, 2.5)
    P.dot(xl, T0, C4, 4, label=f'{nf(xl, 0)} %', dx=-30, dy=-8, size=12)
    P.dot(xs, T0, AC, 4, label=f'{nf(xs, 0)} %', dx=6, dy=16, size=12)
    f1 = P.render('Diagrama de fases de solubilidad total (tipo Cu-Ni)')
    rows = [('Recocido', 'calentar y enfriar muy lento: ablanda, elimina tensiones', AC), ('Normalizado', 'enfriar al aire: grano fino y uniforme', C2),
            ('Temple', 'enfriar rápido (agua, aceite): martensita, muy duro y frágil', C3), ('Revenido', 'recalentar tras el temple: reduce la fragilidad', C4),
            ('Cementación', 'añadir carbono a la superficie: exterior duro, interior tenaz', C5), ('Nitruración', 'añadir nitrógeno: superficie muy dura', C6)]
    f2 = tabla(rows, x2=110, size=12, label='Tratamientos')
    return [('Regla de la palanca', f1, 'A una temperatura en la zona bifásica, la horizontal corta las líneas de líquido y de sólido: esas son las composiciones de cada fase.'),
            ('Tratamientos térmicos y termoquímicos', f2, 'El temple y el revenido son casi siempre una pareja: primero dureza, luego tenacidad.')]


T = dict(
    n=3, id='fases', titulo='Diagramas de fases y tratamientos térmicos', bloque='Materiales', saberes=['B2'],
    objetivo='Leer diagramas de equilibrio de aleaciones binarias, aplicar la regla de la palanca para calcular la composición y la proporción de cada fase, conocer el diagrama hierro-carbono y explicar los tratamientos térmicos y termoquímicos del acero.',
    flash=[
        'Línea de líquidus (por encima, todo líquido) y de sólidus (por debajo, todo sólido).',
        'Regla de la palanca: %L = (Cα − C₀)/(Cα − CL)·100; %α = (C₀ − CL)/(Cα − CL)·100.',
        'Fe-C: eutectoide 0,77 % C a 727 °C (perlita); eutéctico 4,3 % C a 1148 °C (ledeburita).',
        'Fases del acero: ferrita (α, BCC, blanda), austenita (γ, FCC), cementita (Fe₃C, dura y frágil).',
        'Temple → martensita (dura y frágil); revenido → menos fragilidad; recocido → blando.',
    ],
    cero=[
        'Una aleación no funde a una temperatura fija: entre dos temperaturas conviven líquido y sólido.',
        'El diagrama de fases es un mapa: dada la composición y la temperatura, dice qué hay.',
        'El acero se puede endurecer o ablandar con calor: eso son los tratamientos térmicos.',
    ],
    fondo=[
        ('Diagramas de equilibrio', r'''<p>Un diagrama de fases representa, para una aleación de dos componentes, qué fases están presentes en equilibrio según la <b>temperatura</b> (eje vertical) y la <b>composición</b> (eje horizontal, en % en masa). En los de <b>solubilidad total</b> en estado sólido (Cu-Ni) hay tres zonas: líquido, líquido + sólido y sólido, separadas por las curvas de <b>líquidus</b> y <b>sólidus</b>. Si la solubilidad es parcial aparece un <b>eutéctico</b>: una composición que funde a temperatura fija y menor que la de los metales puros (Pb-Sn, base de las soldaduras blandas). La curva de enfriamiento de un metal puro tiene un tramo horizontal; la de una aleación, un cambio de pendiente.</p>'''),
        ('La regla de la palanca', r'''<p>En una zona de dos fases se traza la horizontal (isoterma) por el punto de la aleación. Sus cortes con las curvas dan la composición del líquido (CL) y del sólido (Cα). La proporción de cada fase se calcula como en una palanca: la fase que está <b>más lejos</b> del punto es la que menos hay. %L = (Cα − C₀)/(Cα − CL)·100 y %α = (C₀ − CL)/(Cα − CL)·100. Con las masas: m<sub>L</sub> = %L · m<sub>total</sub>.</p>'''),
        ('El diagrama hierro-carbono', r'''<p>Hasta 2,11 % de carbono hablamos de aceros; por encima, de fundiciones. Fases: <b>ferrita</b> (Fe α, BCC, muy poco carbono, blanda y dúctil), <b>austenita</b> (Fe γ, FCC, admite más carbono, estable a alta temperatura), <b>cementita</b> (Fe₃C, 6,67 % C, muy dura y frágil). Puntos clave: <b>eutectoide</b> a 727 °C y 0,77 % C, donde la austenita se transforma en <b>perlita</b> (láminas de ferrita y cementita); <b>eutéctico</b> a 1148 °C y 4,3 % C (ledeburita). Los aceros con menos de 0,77 % C son hipoeutectoides (ferrita + perlita) y los de más, hipereutectoides (perlita + cementita).</p>'''),
        ('Tratamientos', r'''<p><b>Térmicos</b> (solo calor): <b>recocido</b> (calentar y enfriar lentamente en el horno: ablanda y elimina tensiones), <b>normalizado</b> (enfriar al aire: afina el grano), <b>temple</b> (calentar hasta austenita y enfriar muy rápido en agua o aceite: se forma <b>martensita</b>, muy dura y frágil), <b>revenido</b> (calentar por debajo de 727 °C tras el temple para ganar tenacidad). <b>Termoquímicos</b> (calor y cambio de composición en la superficie): <b>cementación</b> (carbono), <b>nitruración</b> (nitrógeno), <b>cianuración</b> (carbono y nitrógeno). <b>Superficiales</b>: temple por inducción o por llama. <b>Mecánicos</b>: forja, laminado en frío (acritud).</p>
<div class="box trap"><b>Cuidado</b> En la regla de la palanca, el numerador de cada fase es el segmento opuesto: la fracción de líquido se mide desde el punto hasta el sólido.</div>'''),
    ],
    reel='t-t3-fases', sim=('palanca', 'Regla de la palanca', 'Mueve la composición y la temperatura en un diagrama tipo Cu-Ni y observa qué fases hay y en qué proporción.'),
    ejemplos=[
        dict(t='Regla de la palanca', enun=r'''<p>Una aleación Cu-Ni con 35 % Ni está a una temperatura en la que el líquido tiene 32 % Ni y el sólido 43 % Ni. Calcula la proporción de cada fase.</p>''',
             sol=r'''<p>%L = (43 − 35)/(43 − 32)·100 = 8/11·100 = <b>72,7 %</b>. %α = (35 − 32)/(43 − 32)·100 = 3/11·100 = <b>27,3 %</b>. Para 2 kg de aleación: 1,45 kg de líquido y 0,55 kg de sólido.</p>'''),
        dict(t='Acero eutectoide', enun=r'''<p>Calcula las proporciones de ferrita (0,02 % C) y cementita (6,67 % C) en la perlita (0,77 % C) a 726 °C.</p>''',
             sol=r'''<p>%Fe₃C = (0,77 − 0,02)/(6,67 − 0,02)·100 = 0,75/6,65·100 = <b>11,3 %</b>. %α = (6,67 − 0,77)/6,65·100 = <b>88,7 %</b>. La perlita es casi toda ferrita, con láminas finas de cementita.</p>'''),
        dict(t='Elegir tratamiento', enun=r'''<p>Un engranaje de una cosechadora necesita dientes muy duros y núcleo tenaz que no rompa con los golpes. ¿Qué tratamiento propones?</p>''',
             sol=r'''<p>Un tratamiento <b>termoquímico superficial</b>: cementación (enriquecer en carbono la superficie de un acero de bajo carbono) seguida de temple y revenido; o nitruración. Se obtiene una capa exterior dura que resiste el desgaste y un núcleo blando y tenaz.</p>'''),
    ],
    test=[
        dict(q='Por encima de la línea de líquidus hay…', o=[
            ('Solo líquido', True, 'Toda la aleación fundida.'),
            ('Solo sólido', False, 'Eso es bajo el sólidus.'),
            ('Líquido y sólido', False, 'Entre las dos curvas.'),
            ('Vapor', False, 'No se representa.')]),
        dict(q='La perlita es…', o=[
            ('Ferrita + cementita en láminas', True, 'Producto eutectoide a 727 °C.'),
            ('Austenita pura', False, 'No.'),
            ('Martensita', False, 'Se forma en el temple.'),
            ('Grafito', False, 'En fundiciones grises.')]),
        dict(q='El temple produce…', o=[
            ('Martensita, dura y frágil', True, 'Enfriamiento rápido.'),
            ('Un acero más blando', False, 'Eso hace el recocido.'),
            ('Más ductilidad', False, 'No.'),
            ('Cambio en la composición', False, 'Eso es termoquímico.')]),
        dict(q='La cementación añade a la superficie…', o=[
            ('Carbono', True, 'Luego se templa.'),
            ('Nitrógeno', False, 'Nitruración.'),
            ('Cromo', False, 'No.'),
            ('Cinc', False, 'Galvanizado.')]),
    ],
    trucos=['Dibuja siempre la isoterma y marca CL, C₀ y Cα.', 'Comprueba que %L + %α = 100.', 'Temple + revenido = bonificado.'],
    errores=['Poner en el numerador el segmento del mismo lado.', 'Confundir eutéctico (líquido → 2 sólidos) y eutectoide (sólido → 2 sólidos).', 'Pensar que el temple aumenta la tenacidad.'],
    videos=[('lABq26BapwA', 'Tratamientos térmicos del acero: recocido, normalizado, temple y revenido', 'Juan Manuel Vallejos')],
    mas=r'''<p>Explora diagramas de fases interactivos en <a href="https://www.doitpoms.ac.uk/tlplib/index.php" rel="noopener" target="_blank">DoITPoMS</a> (busca «phase diagrams», en inglés).</p>''',
)
