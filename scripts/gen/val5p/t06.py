from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Ciudadanía', ['vota cada', '4 años'], AC), ('Cortes Generales', ['hacen', 'las leyes'], C2), ('Gobierno', ['gobierna y', 'cumple las leyes'], C4), ('Jueces', ['juzgan', 'con las leyes'], C5)],
               label='Cómo funciona la democracia', bw=118, gap=18, h=78, size=13.5)
    rows = [('Ayuntamiento', 'alcalde y concejales', C6), ('Comunidad', 'Asamblea Regional y Gobierno regional', C3), ('España', 'Cortes y Gobierno', AC), ('Europa', 'Parlamento Europeo', C2)]
    f2 = tabla(rows, x2=140, size=15, label='Votamos en cuatro niveles')
    return [('Separar los poderes', f1, 'Separar los poderes evita que una sola persona lo controle todo.'),
            ('Del barrio a Europa', f2, 'Se puede votar a partir de los 18 años.')]


T = dict(
    n=6, id='democracia', titulo='Democracia y participación', bloque='Sociedad, justicia y democracia', saberes=['B2'],
    objetivo='Explicar qué es la democracia, conocer la Constitución de 1978 y la separación de poderes, y participar en la vida del colegio con votaciones y asambleas.',
    flash=[
        'Democracia: el poder viene de la ciudadanía, que vota.',
        'La Constitución de 1978 es la norma más importante de España.',
        'Tres poderes: legislativo, ejecutivo y judicial.',
        'Se vota en el municipio, la Región, España y Europa.',
        'En clase: asambleas, delegados y votaciones.',
    ],
    cero=[
        'Elegir delegado de clase votando es un ejemplo de democracia.',
        'En una asamblea, todos opinan y luego se decide.',
        'El 6 de diciembre es el Día de la Constitución.',
    ],
    fondo=[
        ('¿Qué es la democracia?', r'''<p>En una <b>democracia</b> el poder pertenece a la <b>ciudadanía</b>, que elige a sus representantes con el <b>voto</b> libre y secreto. También se respetan los derechos de todas las personas, aunque piensen distinto. España es una democracia desde la <b>Constitución de 1978</b>, aprobada en referéndum.</p>'''),
        ('Los tres poderes', r'''<p>El <b>poder legislativo</b> (Cortes Generales: Congreso y Senado) hace las leyes; el <b>ejecutivo</b> (Gobierno) gobierna; el <b>judicial</b> (jueces y tribunales) juzga. Están <b>separados</b> para que se controlen entre sí. En la Región de Murcia, la <b>Asamblea Regional</b> tiene su sede en Cartagena.</p>'''),
        ('Participar desde ya', r'''<p>No hace falta esperar a los 18 años: puedes participar en asambleas de clase, elegir delegados, proponer mejoras para el colegio y, en algunos municipios, en consejos de infancia.</p>
<div class="box tip"><b>Idea</b> En una votación, todas las opiniones cuentan: escucha antes de votar y respeta el resultado.</div>'''),
    ],
    reel='v5p-t6-democracia', sim=('poderes', '¿Qué poder actúa?', 'Lee cada noticia y decide qué poder del Estado actúa.'),
    ejemplos=[
        dict(t='Poder', enun='Un juez decide que una empresa debe pagar una multa. ¿Qué poder actúa?',
             sol='<p>Juzgar es tarea de los jueces.</p><p class="sol-ok">El poder judicial.</p>'),
        dict(t='Votar', enun='En clase hay 25 alumnos. Para ganar la votación de la excursión hace falta más de la mitad. ¿Cuántos votos?',
             sol='<p>La mitad de 25 es 12,5.</p><p class="sol-ok">Al menos 13 votos.</p>'),
        dict(t='Participar', enun='Queréis más papeleras en el patio. ¿Cómo lo proponéis?',
             sol='<p>Por los cauces democráticos.</p><p class="sol-ok">Debatirlo en asamblea, votar y que el delegado lo lleve al equipo directivo.</p>'),
    ],
    test=[
        dict(q='La Constitución española actual es de…', o=[
            ('1978', True, 'Aprobada en referéndum.'),
            ('1812', False, 'Esa fue la primera.'),
            ('1492', False, 'No.'),
            ('2000', False, 'No.')]),
        dict(q='Las leyes las hace el poder…', o=[
            ('legislativo', True, 'Las Cortes.'),
            ('ejecutivo', False, 'Gobierna.'),
            ('judicial', False, 'Juzga.'),
            ('municipal', False, 'No.')]),
        dict(q='En democracia el poder viene de…', o=[
            ('la ciudadanía', True, 'Que vota.'),
            ('una sola persona', False, 'No.'),
            ('los más fuertes', False, 'No.'),
            ('la televisión', False, 'No.')]),
        dict(q='La Asamblea Regional de Murcia está en…', o=[
            ('Cartagena', True, 'Su sede.'),
            ('Lorca', False, 'No.'),
            ('Madrid', False, 'No.'),
            ('Yecla', False, 'No.')]),
    ],
    trucos=['Legislativo = leyes, ejecutivo = gobierna, judicial = juzga.', 'Voto libre, secreto y para todos los mayores de edad.'],
    errores=['Pensar que democracia es solo votar.', 'No respetar el resultado de una votación.', 'Creer que los niños no pueden participar.'],
    videos=[('ofMR4HhaqBQ', 'La Constitución española para niños', 'Smile and Learn - Español')],
    mas=r'''<p>Con tu familia, visita la web de tu ayuntamiento y busca quién es el alcalde o la alcaldesa. En Conocimiento del Medio de 6.º verás las instituciones con más detalle.</p>''',
)
