from svgs import *


def figs():
    b = ''
    capas = [('Arenisca', C3, 'más moderna'), ('Caliza con fósiles', C2, ''), ('Arcilla', C5, ''), ('Conglomerado', MU, 'más antigua')]
    for i, (t, c, n) in enumerate(capas):
        y = 25 + i * 38
        b += f'<rect x="40" y="{y}" width="230" height="36" fill="{c}" opacity=".28" stroke="{c}"/>' + txt(155, y + 23, t, c, 12.5, 'middle', True)
        if n:
            b += txt(285, y + 23, n, FG, 11.5, 'start')
    b += f'<rect x="232" y="25" width="22" height="152" fill="{C4}" opacity=".45"/>' + txt(243, 196, 'dique (posterior a todas)', C4, 11.5, 'middle', True)
    f1 = svg(420, 210, b, 'Principios de superposición y de intersección')
    eras = [('Precámbrico', '4600-541 Ma', 'primeras células, oxígeno', MU, 160), ('Paleozoico', '541-252 Ma', 'trilobites, helechos', AC, 130),
            ('Mesozoico', '252-66 Ma', 'dinosaurios, ammonites', C2, 120), ('Cenozoico', '66 Ma-hoy', 'mamíferos, Homo', C5, 120)]
    b2, x = '', 15
    for t, d, e, c, w in eras:
        b2 += f'<rect x="{x}" y="40" width="{w - 4}" height="40" rx="5" fill="{c}" opacity=".3" stroke="{c}"/>' + txt(x + w / 2 - 2, 65, t, c, 12.5, 'middle', True)
        b2 += txt(x + w / 2 - 2, 100, d, FG, 11.5, 'middle', True) + txt(x + w / 2 - 2, 118, e, FG, 10, 'middle')
        x += w
    b2 += txt(15, 25, 'más antiguo', MU, 11, 'start') + txt(x - 4, 25, 'actual', MU, 11, 'end')
    f2 = svg(x + 15, 135, b2, 'Eras geológicas (Ma = millones de años)')
    return [('Datación relativa', f1, 'Lo de abajo es más antiguo; lo que corta, más moderno.'),
            ('Tiempo geológico', f2, 'Casi toda la historia de la Tierra fue vida microscópica.')]


T = dict(
    n=8, id='historia-tierra', titulo='La historia de la Tierra', bloque='Geología', saberes=['B1', 'C1'],
    objetivo='Aplicar los principios de datación relativa, explicar la datación absoluta, interpretar fósiles guía y describir los grandes eones y eras con sus acontecimientos.',
    flash=[
        'Superposición: los estratos de abajo son más antiguos.',
        'Intersección: lo que corta a una roca es posterior a ella.',
        'Datación absoluta: isótopos radiactivos y su periodo de semidesintegración.',
        'Fósil guía: vivió poco tiempo y en muchos sitios (trilobites, ammonites).',
        'Eras: Paleozoico, Mesozoico (dinosaurios) y Cenozoico (mamíferos, humanos).',
    ],
    cero=[
        'La Tierra tiene unos 4 600 millones de años.',
        'Las rocas y los fósiles nos cuentan su historia.',
        'Ordenamos los acontecimientos por capas y los fechamos con relojes radiactivos.',
    ],
    fondo=[
        ('Datación relativa', r'''<p>Los <b>estratos</b> son capas de sedimentos. Por el principio de <b>superposición</b>, en una serie sin deformar, los de abajo son más antiguos. Por el de <b>intersección</b>, una falla o un dique que corta las capas es posterior a ellas. Los <b>fósiles guía</b> permiten correlacionar capas de lugares lejanos.</p>'''),
        ('Datación absoluta', r'''<p>Algunos isótopos se desintegran a ritmo constante. El <b>periodo de semidesintegración</b> es el tiempo en que se reduce a la mitad: unos 5 730 años para el carbono-14 (útil hasta unos 50 000 años) y miles de millones para el uranio-238. Midiendo la proporción que queda se calcula la edad.</p>'''),
        ('Eones y eras', r'''<p>El <b>Precámbrico</b> abarca casi el 90 % de la historia: aparecen las primeras células, la fotosíntesis y el oxígeno. En el <b>Paleozoico</b> (541-252 Ma) explota la vida marina y los seres vivos conquistan la tierra; acaba con la mayor extinción. El <b>Mesozoico</b> es la era de los dinosaurios y los ammonites; termina hace 66 Ma con el impacto de un asteroide. En el <b>Cenozoico</b> se diversifican mamíferos y aves, se forman las cordilleras Béticas —donde está la Región de Murcia— y aparece nuestro género.</p>
<div class="box trap"><b>Cuidado</b> Humanos y dinosaurios no avianos nunca convivieron: les separan más de 60 millones de años.</div>'''),
    ],
    reel='bg4-t8-historia', sim=('datacion', 'Reloj radiactivo', 'Elige un isótopo y la fracción que queda: el simulador calcula la edad de la muestra y dibuja la curva de desintegración.'),
    ejemplos=[
        dict(t='Relativa', enun='Un dique de basalto corta tres estratos y una falla corta el dique. Ordena los hechos.',
             sol='<p>1) Estratos (de abajo arriba), 2) dique, 3) falla.</p><p class="sol-ok">Lo que corta es posterior.</p>'),
        dict(t='Absoluta', enun='Un hueso conserva 1/4 de su carbono-14. ¿Qué edad tiene?',
             sol='<p>1/4 = dos periodos: 2 × 5 730 = 11 460 años.</p><p class="sol-ok">Unos 11 500 años.</p>'),
        dict(t='Fósil guía', enun='Encuentras ammonites en una caliza de Sierra Espuña. ¿De qué era es la roca?',
             sol='<p>Los ammonites son fósiles guía del Mesozoico.</p><p class="sol-ok">Mesozoico.</p>'),
    ],
    test=[
        dict(q='Según la superposición, el estrato más antiguo está…', o=[
            ('abajo', True, 'Si no hay deformación.'),
            ('arriba', False, 'Es el más moderno.'),
            ('en medio', False, 'No.'),
            ('donde hay fósiles', False, 'No.')]),
        dict(q='Los dinosaurios no avianos se extinguieron hace unos…', o=[
            ('66 millones de años', True, 'Fin del Mesozoico.'),
            ('6 600 años', False, 'No.'),
            ('252 millones de años', False, 'Fin del Paleozoico.'),
            ('4 600 millones de años', False, 'Edad de la Tierra.')]),
        dict(q='Un fósil guía debe…', o=[
            ('haber vivido poco tiempo y en muchos lugares', True, 'Así fecha bien.'),
            ('ser muy grande', False, 'No.'),
            ('ser actual', False, 'No.'),
            ('vivir solo en un lugar', False, 'No sirve para correlacionar.')]),
        dict(q='El carbono-14 sirve para fechar…', o=[
            ('restos orgánicos recientes', True, 'Hasta unos 50 000 años.'),
            ('rocas de millones de años', False, 'Se usa uranio o potasio.'),
            ('minerales sin carbono', False, 'No.'),
            ('estrellas', False, 'No.')]),
    ],
    trucos=['Abajo = antes; el que corta = después.', 'Paleo = antiguo; meso = medio; ceno = reciente.', 'Cada periodo de semidesintegración divide por dos.'],
    errores=['Pensar que humanos y dinosaurios convivieron.', 'Usar carbono-14 para rocas muy antiguas.', 'Olvidar que las capas pueden estar plegadas.'],
    videos=[('mbl6myqatMY', 'Datación relativa y absoluta (4.º ESO)', 'FJ Simarro'), ('E5OoB53Z0Y0', 'Eones, eras, periodos y épocas en 13 minutos', 'MultiChannel')],
    mas=r'''<p>Busca el Parque Regional de Sierra Espuña o los cabezos de Cartagena en un visor geológico del IGME y observa de qué época son sus rocas.</p>''',
)
