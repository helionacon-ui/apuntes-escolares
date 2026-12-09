from svgs import *
from ._fig import rejilla


def figs():
    cx, cy = 140, 140
    capas = [(125, 'Corteza', C3), (118, 'Manto', C5), (65, 'Núcleo externo', C4), (35, 'Núcleo interno', AC)]
    b = ''
    for r, t, c in capas:
        b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}" opacity=".3" stroke="{c}"/>'
    labs = [(270, 25, 'Corteza: 5-70 km', C3), (270, 70, 'Manto: hasta 2 900 km', C5), (270, 140, 'Núcleo externo: líquido', C4), (270, 200, 'Núcleo interno: sólido', AC)]
    for x, y, t, c in labs:
        b += txt(x, y, t, c, 12.5, 'start', True)
    b += line(150, 20, 265, 22, C3, 1) + line(200, 80, 265, 67, C5, 1) + line(195, 140, 265, 137, C4, 1) + line(165, 145, 265, 197, AC, 1)
    f1 = svg(440, 285, b, 'Capas de la Tierra según su composición y estado')
    filas = [('Composición', ['corteza, manto, núcleo', 'por los materiales']), ('Dinámica', ['litosfera, astenosfera…', 'por el comportamiento']),
             ('Método', ['ondas sísmicas P y S', 'cambian de velocidad']), ('Discontinuidades', ['Mohorovičić, Gutenberg', 'límites entre capas'])]
    f2 = rejilla(['Qué indica', 'Por qué'], filas, w0=110, cw=160, rh=28, size=11.5, label='Modelos de la Tierra')
    return [('Capas', f1, 'Escala orientativa, no proporcional.'),
            ('Modelos', f2, 'Conocemos el interior gracias a los terremotos.')]


T = dict(
    n=9, id='estructura', titulo='La estructura interna de la Tierra', bloque='Geología', saberes=['B2'],
    objetivo='Explicar cómo se estudia el interior terrestre con ondas sísmicas, describir el modelo geoquímico y el dinámico, y relacionar el calor interno con la dinámica del planeta.',
    flash=[
        'El interior se estudia con ondas sísmicas: P (pasan por sólidos y líquidos) y S (solo sólidos).',
        'Modelo geoquímico: corteza, manto y núcleo.',
        'Modelo dinámico: litosfera rígida, manto con convección, núcleo externo líquido e interno sólido.',
        'Discontinuidad de Mohorovičić (corteza-manto) y de Gutenberg (manto-núcleo).',
        'El calor interno mueve el manto y, con él, las placas.',
    ],
    cero=[
        'Nadie ha viajado al centro de la Tierra: el pozo más profundo no llega a 13 km.',
        'Los terremotos producen ondas que atraviesan el planeta y nos dan pistas.',
        'Así sabemos que la Tierra tiene capas, como una cebolla.',
    ],
    fondo=[
        ('Ondas sísmicas', r'''<p>Las ondas <b>P</b> son las más rápidas y atraviesan sólidos y líquidos; las <b>S</b> son más lentas y solo atraviesan sólidos. Cuando la velocidad cambia bruscamente, hay una <b>discontinuidad</b>: un cambio de material o de estado. Como las ondas S no atraviesan el núcleo externo, sabemos que es líquido.</p>'''),
        ('Modelo geoquímico', r'''<p>La <b>corteza</b> puede ser continental (más gruesa, granítica, hasta unos 70 km) u oceánica (fina, basáltica, unos 5-10 km). El <b>manto</b>, de peridotita, llega hasta unos 2 900 km. El <b>núcleo</b> es de hierro y níquel y alcanza el centro, a unos 6 370 km.</p>'''),
        ('Modelo dinámico', r'''<p>La <b>litosfera</b> (corteza y parte superior del manto) es rígida y está dividida en placas. Debajo, el manto se mueve muy lentamente por <b>corrientes de convección</b>. El <b>núcleo externo</b> líquido genera el campo magnético, que nos protege del viento solar; el <b>interno</b> es sólido por la enorme presión.</p>
<div class="box trap"><b>Cuidado</b> El manto no es lava líquida: es roca sólida que fluye muy despacio, unos centímetros al año.</div>'''),
    ],
    reel='bg4-t9-estructura', sim=('ondas', 'Ondas que atraviesan la Tierra', 'Mueve una sonda imaginaria hacia el centro de la Tierra: verás la capa, la velocidad de las ondas P y S y si las S pueden pasar.'),
    ejemplos=[
        dict(t='Ondas', enun='¿Qué indica que las ondas S dejen de propagarse a unos 2 900 km?',
             sol='<p>Que allí empieza una capa líquida: el núcleo externo.</p><p class="sol-ok">Núcleo externo líquido.</p>'),
        dict(t='Corteza', enun='¿Por qué la corteza oceánica es más densa que la continental?',
             sol='<p>Porque es de basalto (rico en hierro y magnesio), mientras la continental es más granítica.</p><p class="sol-ok">Diferente composición.</p>'),
        dict(t='Calor', enun='¿Qué relación hay entre el calor interno y la tectónica?',
             sol='<p>El calor genera corrientes de convección en el manto que arrastran las placas litosféricas.</p><p class="sol-ok">Convección.</p>'),
    ],
    test=[
        dict(q='Las ondas S no atraviesan…', o=[
            ('los líquidos', True, 'Por eso no cruzan el núcleo externo.'),
            ('los sólidos', False, 'Sí los atraviesan.'),
            ('la corteza', False, 'Sí.'),
            ('el manto', False, 'Sí.')]),
        dict(q='La discontinuidad entre corteza y manto es la de…', o=[
            ('Mohorovičić', True, 'Moho.'),
            ('Gutenberg', False, 'Manto-núcleo.'),
            ('Lehmann', False, 'Núcleo externo-interno.'),
            ('Wegener', False, 'Era meteorólogo.')]),
        dict(q='El núcleo está formado sobre todo por…', o=[
            ('hierro y níquel', True, 'Muy denso.'),
            ('granito', False, 'Corteza continental.'),
            ('peridotita', False, 'Manto.'),
            ('agua', False, 'No.')]),
        dict(q='La litosfera es…', o=[
            ('rígida y dividida en placas', True, 'Corteza y manto superior.'),
            ('líquida', False, 'No.'),
            ('solo la corteza oceánica', False, 'No.'),
            ('el núcleo', False, 'No.')]),
    ],
    trucos=['S de sólido: solo pasan por sólidos.', 'Moho arriba, Gutenberg abajo.', 'Composición (qué es) frente a dinámica (cómo se comporta).'],
    errores=['Pensar que el manto es lava.', 'Confundir litosfera con corteza.', 'Decir que el núcleo interno es líquido.'],
    videos=[('HRQWySAtG6A', 'Estructura de la Tierra y deriva continental', 'Ángel Bardasco')],
    mas=r'''<p>Consulta en la web del Instituto Geográfico Nacional los terremotos recientes en la Región de Murcia y fíjate en su profundidad.</p>''',
)
