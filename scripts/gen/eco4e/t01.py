from svgs import *
from ._fig import flujo, tabla


def figs():
    f1 = flujo([('Observar', ['problemas', 'cotidianos'], AC), ('Idear', ['lluvia de ideas', 'SCAMPER'], C5), ('Elegir', ['¿útil?', '¿viable?'], C2), ('Probar', ['prototipo', 'sencillo'], C6)], label='Del problema a la idea', bw=110)
    rows = [('Iniciativa', 'actuar sin esperar a que te lo pidan', AC), ('Creatividad', 'buscar soluciones nuevas', C5), ('Resiliencia', 'aprender de los errores', C4),
            ('Trabajo en equipo', 'sumar talentos distintos', C2), ('Comunicación', 'explicar y convencer', C6), ('Responsabilidad', 'cumplir y pensar en los demás', C3)]
    f2 = tabla(rows, x2=130, size=12.5, label='Competencias emprendedoras')
    return [('Proceso creativo', f1, 'Las buenas ideas nacen de problemas reales.'),
            ('Competencias', f2, 'Se aprenden y se entrenan: nadie nace emprendedor.')]


T = dict(
    n=1, id='emprendedor', titulo='La persona emprendedora y la creatividad', bloque='La persona emprendedora', saberes=['A1'],
    objetivo='Reconocer las competencias emprendedoras propias, distinguir tipos de emprendimiento y aplicar técnicas creativas para generar ideas que resuelvan problemas reales.',
    flash=[
        'Emprender = detectar una necesidad y movilizar recursos para resolverla.',
        'Tipos: por cuenta propia, intraemprendimiento (dentro de una empresa) y social.',
        'Competencias: iniciativa, creatividad, resiliencia, equipo, comunicación.',
        'Técnicas: lluvia de ideas, SCAMPER, mapas mentales, «¿y si…?».',
        'Una idea vale si resuelve un problema de alguien que la necesita.',
    ],
    cero=[
        'Emprender no es solo montar una empresa: también es organizar un proyecto en tu clase o tu barrio.',
        'La creatividad se entrena con técnicas.',
        'Empieza siempre por un problema real.',
    ],
    fondo=[
        ('Qué es emprender', r'''<p>Una persona <b>emprendedora</b> detecta una oportunidad y organiza recursos para aprovecharla asumiendo cierto riesgo. Se puede emprender creando una empresa, dentro de una organización (<b>intraemprendimiento</b>) o con fines sociales (asociaciones, proyectos de voluntariado). En la Región de Murcia hay ejemplos de cooperativas agrarias que nacieron de vecinos que se unieron para vender juntos.</p>'''),
        ('Conócete', r'''<p>Antes de emprender conviene conocer las propias <b>fortalezas</b> y <b>debilidades</b> (un análisis DAFO personal), los intereses y los valores. Las competencias emprendedoras —iniciativa, creatividad, resiliencia, trabajo en equipo, comunicación— se desarrollan con práctica, igual que un deporte.</p>'''),
        ('Generar ideas', r'''<p>La <b>lluvia de ideas</b> pide muchas ideas sin juzgarlas. <b>SCAMPER</b> propone preguntas: sustituir, combinar, adaptar, modificar, poner otro uso, eliminar y reordenar. Después se filtran las ideas: ¿resuelven un problema real?, ¿alguien pagaría por ellas?, ¿podemos hacerlas con nuestros recursos?</p>
<div class="box trap"><b>Cuidado</b> Enamorarse de una idea sin preguntar a posibles clientes es el error más común.</div>'''),
    ],
    reel='ee4-t1-emprender', sim=('scamper', 'Fábrica de ideas', 'Elige un producto o servicio y una técnica SCAMPER: verás una idea nueva y aprenderás a generar las tuyas.'),
    ejemplos=[
        dict(t='DAFO personal', enun='Haz un DAFO breve de una estudiante a la que le encanta dibujar, es tímida, vive en Cartagena y tiene acceso a una tableta gráfica.',
             sol='<p>Fortalezas: dibujo, herramienta. Debilidades: timidez. Oportunidades: comercios locales que necesitan logotipos, redes sociales. Amenazas: mucha competencia en internet.</p><p class="sol-ok">Interno: F y D; externo: O y A.</p>'),
        dict(t='SCAMPER', enun='Aplica «combinar» a una papelería de barrio.',
             sol='<p>Papelería + servicio de impresión 3D, o papelería + taller de manualidades los sábados.</p><p class="sol-ok">Une dos servicios.</p>'),
        dict(t='Tipo', enun='Un empleado de una conservera propone un envase reciclable y la empresa lo adopta. ¿Qué tipo de emprendimiento es?',
             sol='<p>Intraemprendimiento: innovar dentro de una organización.</p><p class="sol-ok">Intraemprendimiento.</p>'),
    ],
    test=[
        dict(q='Emprender consiste en…', o=[
            ('detectar una oportunidad y organizar recursos para aprovecharla', True, 'Con cierto riesgo.'),
            ('tener mucho dinero', False, 'No es imprescindible.'),
            ('trabajar solo', False, 'Se suele emprender en equipo.'),
            ('copiar empresas', False, 'No.')]),
        dict(q='En una lluvia de ideas…', o=[
            ('no se juzgan las ideas al principio', True, 'Primero cantidad.'),
            ('solo vale la primera idea', False, 'No.'),
            ('habla una persona', False, 'Participan todos.'),
            ('se critica cada idea', False, 'Eso bloquea la creatividad.')]),
        dict(q='Intraemprender es…', o=[
            ('innovar dentro de una organización', True, 'Como empleado.'),
            ('emprender en otro país', False, 'No.'),
            ('montar una ONG', False, 'Eso es social.'),
            ('cerrar una empresa', False, 'No.')]),
        dict(q='La resiliencia es…', o=[
            ('recuperarse y aprender de los fracasos', True, 'Clave para emprender.'),
            ('no equivocarse nunca', False, 'Imposible.'),
            ('ser el jefe', False, 'No.'),
            ('ahorrar dinero', False, 'No.')]),
    ],
    trucos=['Problema → idea → prueba.', 'Cantidad primero, calidad después.', 'Pregunta a clientes reales.'],
    errores=['Pensar que emprender es solo crear empresas.', 'Empezar por la solución sin conocer el problema.', 'Rendirse al primer fallo.'],
    videos=[('t-DVLKE-KhQ', 'El método SCAMPER explicado con ejemplos', 'Economia con Inma')],
    mas=r'''<p>Durante una semana apunta cada problema pequeño que veas en tu instituto o tu barrio. Elige uno y aplica SCAMPER para proponer tres soluciones.</p>''',
)
