from svgs import *
from ._fig import rejilla


def figs():
    f1 = rejilla(['Rasgo', 'Útil para'], [('Grafito', ['durezas H (duro) a B (blando)', 'dibujo, sombreado']), ('Carboncillo', ['mancha negra, se difumina', 'bocetos, claroscuro']),
                                       ('Lápices de color', ['se superponen capas', 'ilustración']), ('Pastel', ['pigmento puro, se difumina', 'color intenso']), ('Rotulador', ['trazo uniforme', 'diseño, cómic'])],
                 w0=110, cw=170, rh=26, size=12, label='Técnicas secas')
    f2 = rejilla(['Rasgo', 'Se diluye con'], [('Acuarela', ['transparente', 'agua']), ('Témpera', ['opaca, mate', 'agua']), ('Acrílico', ['secado rápido, resistente', 'agua']),
                                           ('Óleo', ['secado lento, brillante', 'aguarrás o aceite']), ('Tinta', ['línea o aguada', 'agua'])],
                 w0=110, cw=170, rh=26, size=12, label='Técnicas húmedas')
    return [('Secas', f1, 'Las técnicas secas no necesitan disolvente.'),
            ('Húmedas', f2, 'Se aplican con pincel y necesitan un disolvente.')]


T = dict(
    n=3, id='tecnicas', titulo='Técnicas gráfico-plásticas: secas y húmedas', bloque='Técnicas y volumen', saberes=['B1'],
    objetivo='Conocer los materiales, soportes y procedimientos de las técnicas secas y húmedas, elegir la más adecuada para cada propósito y trabajar con limpieza y seguridad.',
    flash=[
        'Secas: grafito, carboncillo, lápices de color, pastel, ceras, rotuladores.',
        'Húmedas: acuarela, témpera, acrílico, óleo, tintas.',
        'Acuarela transparente; témpera opaca.',
        'Soporte: papel de distinto gramaje, cartón, lienzo, madera.',
        'Mixtas: combinar técnicas (acuarela + rotulador, collage + pintura).',
    ],
    cero=[
        'Cada material deja una huella distinta.',
        'No se usa igual un lápiz que un pincel.',
        'Probar materiales es parte del aprendizaje.',
    ],
    fondo=[
        ('Técnicas secas', r'''<p>El <b>grafito</b> va del duro (H, trazo fino y claro) al blando (B, trazo oscuro). El <b>carboncillo</b> da negros intensos y se difumina; hay que fijarlo. Los <b>lápices de color</b> se aplican por capas. El <b>pastel</b> es pigmento casi puro en barra. Las <b>ceras</b> permiten el esgrafiado (rascar una capa para descubrir otra).</p>'''),
        ('Técnicas húmedas', r'''<p>La <b>acuarela</b> es transparente: se pinta de claro a oscuro y el blanco es el del papel, que debe ser grueso. La <b>témpera</b> es opaca y cubre. El <b>acrílico</b> seca rápido y, una vez seco, resiste al agua. El <b>óleo</b> mezcla pigmento con aceite, seca despacio y permite fundir colores; se limpia con disolventes, por lo que hay que ventilar. Las <b>tintas</b> sirven para línea o, diluidas, para aguadas.</p>'''),
        ('Soportes y buenas prácticas', r'''<p>El <b>gramaje</b> del papel (g/m²) indica su grosor: para acuarela, más de 200 g/m². Limpia los pinceles al terminar, protege la mesa, no mezcles disolventes sin supervisión y recicla el agua sucia de forma adecuada. Las <b>técnicas mixtas</b> combinan materiales: por ejemplo, una aguada de acuarela con detalles a rotulador.</p>
<div class="box trap"><b>Cuidado</b> En acuarela no se puede «tapar» un error con blanco: planifica dónde van las luces.</div>'''),
    ],
    reel='pl3-t3-tecnicas', sim=('tecnicas', '¿Qué técnica es?', 'Lee la descripción de un procedimiento y elige la técnica gráfico-plástica a la que corresponde.'),
    ejemplos=[
        dict(t='Elegir', enun='Quieres pintar el cielo de un atardecer en el Mar Menor con transparencias. ¿Qué técnica usas?',
             sol='<p>Acuarela: sus capas transparentes y los degradados húmedos sobre húmedo son ideales para cielos.</p><p class="sol-ok">Acuarela.</p>'),
        dict(t='Grafito', enun='¿Qué lápiz eliges para un boceto suave y cuál para las sombras más oscuras?',
             sol='<p>Un H o HB para el boceto (claro, se borra fácil) y un 4B o 6B para las sombras.</p><p class="sol-ok">H claro, B oscuro.</p>'),
        dict(t='Mixta', enun='Propón una técnica mixta para una ilustración de cómic.',
             sol='<p>Lápiz para encajar, tinta o rotulador para el entintado y lápices de color o acuarela para colorear.</p><p class="sol-ok">Combinar secas y húmedas.</p>'),
    ],
    test=[
        dict(q='La acuarela se caracteriza por ser…', o=[
            ('transparente', True, 'Deja ver el papel.'),
            ('opaca', False, 'Eso la témpera.'),
            ('de secado lento', False, 'Eso el óleo.'),
            ('seca', False, 'Es húmeda.')]),
        dict(q='Un lápiz 6B es…', o=[
            ('blando y oscuro', True, 'B = black.'),
            ('duro y claro', False, 'Eso H.'),
            ('de color', False, 'No.'),
            ('una tinta', False, 'No.')]),
        dict(q='El óleo se diluye con…', o=[
            ('aguarrás o aceite', True, 'No con agua.'),
            ('agua', False, 'No.'),
            ('alcohol', False, 'No habitualmente.'),
            ('nada', False, 'No.')]),
        dict(q='El esgrafiado consiste en…', o=[
            ('rascar una capa para descubrir otra', True, 'Con ceras, por ejemplo.'),
            ('pegar papeles', False, 'Collage.'),
            ('frotar sobre relieve', False, 'Frottage.'),
            ('estampar', False, 'No.')]),
    ],
    trucos=['H duro, B blando.', 'Acuarela de claro a oscuro.', 'Papel grueso para técnicas húmedas.'],
    errores=['Usar papel fino con acuarela.', 'Tapar con blanco en acuarela.', 'Dejar los pinceles sin limpiar.'],
    videos=[('jWMtPOS6zpg', 'Técnicas y materiales de pintura: acuarela, témpera, pastel, ceras y lápices', 'Infantil Pintar con Marta')],
    mas=r'''<p>Haz una tabla de muestras: un mismo cuadrado pintado con seis técnicas distintas, y anota qué sensación da cada una.</p>''',
)
