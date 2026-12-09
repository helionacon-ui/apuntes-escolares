from svgs import *
from ._fig import flujo, tabla


def figs():
    f1 = flujo([('Construir', ['prototipo', 'mínimo'], AC), ('Medir', ['probar con', 'clientes reales'], C2), ('Aprender', ['qué funciona', 'y qué no'], C5), ('Mejorar', ['o cambiar', 'de rumbo'], C6)], label='Ciclo de validación', bw=110)
    rows = [('Problema', '¿qué resolvemos?', C4), ('Solución', 'el prototipo en una imagen', AC), ('Clientes', 'a quién ayudamos', C2), ('Números', 'costes, precio, umbral', C5),
            ('Impacto', 'social y ambiental (ODS)', C6), ('Equipo', 'quiénes somos', C3)]
    f2 = tabla(rows, x2=110, size=12.5, label='Guion de una presentación (pitch)')
    return [('Validar', f1, 'Prueba pronto y barato: es mejor equivocarse pequeño.'),
            ('Presentar', f2, 'Un buen pitch cuenta una historia clara en pocos minutos.')]


T = dict(
    n=12, id='prototipo-sostenible', titulo='Prototipo, sostenibilidad y presentación', bloque='El proyecto emprendedor', saberes=['D3', 'A2'],
    objetivo='Construir y validar un prototipo con usuarios reales, evaluar el impacto social y ambiental de un proyecto con los ODS, y presentarlo de forma clara y convincente.',
    flash=[
        'Prototipo: versión sencilla para probar la idea (maqueta, dibujo, web de prueba).',
        'Validar: medir la reacción de clientes reales y aprender.',
        'Emprendimiento social y sostenible: resolver problemas sociales o ambientales.',
        'Externalidades: efectos sobre terceros que el precio no recoge.',
        'Pitch: problema, solución, clientes, números, impacto y equipo.',
    ],
    cero=[
        'Antes de invertir mucho, prueba la idea con algo sencillo.',
        'Un proyecto también debe cuidar a las personas y al planeta.',
        'Al final hay que saber contarlo bien.',
    ],
    fondo=[
        ('Prototipar y validar', r'''<p>Un <b>prototipo</b> o producto mínimo viable es la versión más sencilla que permite aprender: un dibujo, una maqueta de cartón, una encuesta, una página de reservas de prueba. Se enseña a posibles clientes, se mide su reacción y se mejora. El ciclo <b>construir-medir-aprender</b> evita gastar tiempo y dinero en algo que nadie quiere.</p>'''),
        ('Impacto social y ambiental', r'''<p>Las actividades económicas pueden generar <b>externalidades</b>: efectos sobre otros que el precio no refleja, como la contaminación (negativa) o un huerto urbano que mejora el barrio (positiva). El <b>emprendimiento social</b> busca resolver problemas sociales o ambientales; los <b>Objetivos de Desarrollo Sostenible</b> (Agenda 2030) ayudan a medir ese impacto. En la Región hay iniciativas de economía circular que reaprovechan restos agrícolas.</p>'''),
        ('Presentar el proyecto', r'''<p>Un <b>pitch</b> es una presentación breve (de 3 a 5 minutos) que cuenta el problema, la solución, los clientes, los números clave, el impacto y el equipo. Conviene apoyarse en pocas imágenes, ensayar, ajustarse al tiempo y estar preparado para preguntas. Después se recogen opiniones para mejorar.</p>
<div class="box trap"><b>Cuidado</b> Un prototipo no tiene que ser bonito: tiene que servir para aprender algo concreto.</div>'''),
    ],
    reel='ee4-t12-pitch', sim=('externalidad', 'Externalidad e impuesto corrector', 'Ajusta el daño que causa cada unidad producida y el impuesto: compara la cantidad del mercado con la socialmente óptima y la recaudación.'),
    ejemplos=[
        dict(t='Prototipo', enun='Queréis montar un servicio de reparación de bicis en el instituto. Propón un prototipo barato.',
             sol='<p>Un cartel y un formulario de reserva en papel para un recreo; ofrecer revisiones gratis una semana y contar cuántos alumnos vienen.</p><p class="sol-ok">Probar la demanda antes de invertir.</p>'),
        dict(t='Externalidad', enun='Una empresa vierte residuos a una rambla que llega al Mar Menor. ¿Qué tipo de externalidad es y cómo corregirla?',
             sol='<p>Negativa. Con normas y sanciones, impuestos ambientales o exigiendo depurar los vertidos.</p><p class="sol-ok">Externalidad negativa.</p>'),
        dict(t='ODS', enun='¿Con qué ODS se relaciona un proyecto que reduce el desperdicio de alimentos en comedores escolares?',
             sol='<p>ODS 12 (producción y consumo responsables) y ODS 2 (hambre cero).</p><p class="sol-ok">ODS 12 y 2.</p>'),
    ],
    test=[
        dict(q='Un producto mínimo viable sirve para…', o=[
            ('aprender de clientes reales con poco gasto', True, 'Validar.'),
            ('vender el producto definitivo', False, 'Aún no.'),
            ('evitar hablar con clientes', False, 'Al contrario.'),
            ('ganar un premio de diseño', False, 'No.')]),
        dict(q='La contaminación de una fábrica es una externalidad…', o=[
            ('negativa', True, 'Perjudica a terceros.'),
            ('positiva', False, 'No.'),
            ('neutral', False, 'No.'),
            ('fiscal', False, 'No.')]),
        dict(q='Los ODS forman parte de…', o=[
            ('la Agenda 2030', True, 'Naciones Unidas, 17 objetivos.'),
            ('la Constitución', False, 'No.'),
            ('el IRPF', False, 'No.'),
            ('el PIB', False, 'No.')]),
        dict(q='Un buen pitch…', o=[
            ('cuenta problema, solución y números en pocos minutos', True, 'Claro y breve.'),
            ('dura una hora', False, 'Demasiado.'),
            ('evita los números', False, 'Hay que darlos.'),
            ('lee diapositivas llenas de texto', False, 'Mejor pocas imágenes.')]),
    ],
    trucos=['Prueba barato y pronto.', 'Construir, medir, aprender.', 'Pitch: cuenta una historia.'],
    errores=['Esperar a tener el producto perfecto.', 'Ignorar el impacto ambiental.', 'Presentar sin ensayar.'],
    videos=[('T2VQmGHOz3M', 'Fallos del mercado: bienes públicos y externalidades', 'Profe de Economía')],
    mas=r'''<p>Graba un pitch de 2 minutos de tu proyecto y pide a tres personas que te digan qué entendieron. ¿Coincide con lo que querías transmitir?</p>''',
)
