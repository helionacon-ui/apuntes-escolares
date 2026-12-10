from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Observo', ['miro bien'], AC), ('Pregunto', ['¿por qué?'], C2), ('Pruebo', ['experimento'], C3), ('Cuento', ['lo que pasó'], C6)], label='Los pasos del científico', bw=100, gap=20, h=64, size=14)
    f2 = tabla([('Lupa', 'ver cosas pequeñas', AC), ('Regla', 'medir', C3), ('Termómetro', 'ver si hace calor o frío', C4), ('Cuaderno', 'apuntar y dibujar', C6)], w=362, x2=126, size=16, label='Herramientas')
    return [('Los pasos del científico', f1, 'Así investigan también los científicos de verdad.'),
            ('Herramientas', f2, 'Usa siempre las herramientas con cuidado.')]


T = dict(
    n=1, id='cientificos', titulo='Pequeños científicos', bloque='Cultura científica', saberes=['A1'],
    objetivo='Observar con atención, hacerse preguntas, imaginar qué pasará, probarlo con un experimento sencillo y contar lo que ha pasado.',
    flash=[
        'Observo con los sentidos.',
        'Me pregunto: ¿por qué?',
        'Pienso qué pasará.',
        'Lo pruebo.',
        'Cuento lo que ha pasado.',
    ],
    cero=[
        'Mirar hormigas con una lupa en el patio.',
        'Plantar una semilla y ver cómo crece.',
        'Probar qué cosas flotan en el agua.',
    ],
    fondo=[
        ('Observar y preguntar', '<p>Los científicos <b>observan</b> con mucha atención y se hacen <b>preguntas</b>: ¿por qué flota un barco?, ¿por qué crecen las plantas? Tú también puedes.</p>'),
        ('Predecir y probar', '<p>Antes de probar, pensamos qué va a pasar: es una <b>predicción</b>. Después hacemos un <b>experimento</b> y miramos si acertamos. Si no acertamos, ¡también aprendemos!</p>'),
        ('Contar lo que pasó', '<p>Apuntamos o dibujamos en el <b>cuaderno</b> lo que ha pasado y se lo contamos a los demás. Siempre experimentamos con un <b>adulto</b> y con cuidado.</p>\n<div class="box tip"><b>Experimento</b> Llena un barreño de agua y prueba qué objetos de casa flotan.</div>'),
    ],
    reel='c1p-t1-ciencia', sim=('flota', '¿Flota o se hunde?', 'Elige un objeto, di qué crees que pasará y pruébalo.'),
    ejemplos=[
        dict(t='Predicción', enun='Vas a echar un corcho al agua. ¿Qué crees que pasará?',
             sol='<p>Piensa antes de probar.</p><p class="sol-ok">Que flotará, porque es muy ligero.</p>'),
        dict(t='Herramienta', enun='¿Con qué mirarías las patas de una hormiga?',
             sol='<p>Es muy pequeña.</p><p class="sol-ok">Con una lupa.</p>'),
        dict(t='Contar', enun='Plantas una semilla. ¿Cómo recuerdas lo que pasa cada día?',
             sol='<p>Apuntar.</p><p class="sol-ok">Lo dibujo y lo apunto en un cuaderno.</p>'),
    ],
    test=[
        dict(q='Lo primero que hace un científico es…', o=[
            ('observar', True, 'Mirar con atención.'),
            ('rendirse', False, 'No.'),
            ('adivinar sin mirar', False, 'No.'),
            ('romper cosas', False, 'No.')]),
        dict(q='Para ver cosas muy pequeñas usamos…', o=[
            ('una lupa', True, 'Lo hace más grande.'),
            ('una regla', False, 'Mide.'),
            ('un termómetro', False, 'Temperatura.'),
            ('un cubo', False, 'No.')]),
        dict(q='Pensar antes qué va a pasar es…', o=[
            ('una predicción', True, 'Luego lo comprobamos.'),
            ('un error', False, 'No.'),
            ('una trampa', False, 'No.'),
            ('un dibujo', False, 'No.')]),
        dict(q='Los experimentos los hacemos…', o=[
            ('con un adulto y con cuidado', True, 'Seguridad.'),
            ('solos con fuego', False, 'No.'),
            ('sin mirar', False, 'No.'),
            ('a escondidas', False, 'No.')]),
    ],
    trucos=['Observo, pregunto, pruebo, cuento.', 'Si fallas, también aprendes.'],
    errores=['Probar sin pensar antes qué pasará.', 'No apuntar lo que pasa.', 'Experimentar sin un adulto.'],
    videos=[('IbGtpup-1rE', 'El método científico: un experimento con chocolate', 'Smile and Learn - Español')],
    mas='<p>Haz un diario de científico: cada día apunta algo que has observado.</p>',
)
