from svgs import *
from ._fig import tabla


def figs():
    b = ''
    for x, y, t, c in [(20, 20, 'Familias', C2), (300, 20, 'Empresas', C4), (160, 150, 'Sector público', C5)]:
        b += f'<rect x="{x}" y="{y}" width="120" height="40" rx="8" fill="{c}" opacity=".2" stroke="{c}"/>' + txt(x + 60, y + 25, t, c, 13, 'middle', True)
    b += line(140, 32, 300, 32, AC, 2) + txt(220, 26, 'trabajo y gasto →', AC, 11, 'middle', True)
    b += line(140, 50, 300, 50, C6, 2) + txt(220, 68, '← salarios y bienes', C6, 11, 'middle', True)
    b += line(80, 60, 180, 150, C5, 1.5) + line(360, 60, 260, 150, C5, 1.5)
    b += txt(70, 115, 'impuestos ↓', C5, 11, 'middle', True) + txt(70, 130, 'servicios ↑', C5, 11, 'middle')
    b += txt(370, 115, 'impuestos ↓', C5, 11, 'middle', True) + txt(370, 130, 'servicios ↑', C5, 11, 'middle')
    f1 = svg(440, 200, b, 'Flujo circular de la renta')
    rows = [('Necesidades', 'ilimitadas', C4), ('Recursos', 'escasos: hay que elegir', AC), ('Coste de oportunidad', 'lo mejor a lo que renuncias', C2),
            ('Bienes', 'tangibles (pan)', C5), ('Servicios', 'intangibles (clase de surf)', C6), ('Factores', 'tierra, trabajo, capital', C3)]
    f2 = tabla(rows, x2=170, size=12.5, label='Conceptos básicos')
    return [('Flujo circular', f1, 'Familias, empresas y sector público intercambian factores, bienes y dinero.'),
            ('Conceptos', f2, 'La economía estudia cómo elegimos con recursos escasos.')]


T = dict(
    n=2, id='escasez', titulo='La economía: escasez, elección y agentes', bloque='Conocimiento económico', saberes=['B1'],
    objetivo='Explicar la escasez y el coste de oportunidad, interpretar la frontera de posibilidades de producción, identificar los agentes económicos y describir el flujo circular de la renta.',
    flash=[
        'Escasez: necesidades ilimitadas y recursos limitados → hay que elegir.',
        'Coste de oportunidad: lo mejor a lo que renuncias al elegir.',
        'Factores productivos: tierra (recursos naturales), trabajo y capital.',
        'Agentes: familias, empresas y sector público.',
        'Flujo circular: factores y salarios, bienes y gasto, impuestos y servicios.',
    ],
    cero=[
        'No podemos tener todo lo que queremos: los recursos son escasos.',
        'Elegir algo siempre supone renunciar a otra cosa.',
        'Familias, empresas y Estado se relacionan comprando, vendiendo y pagando impuestos.',
    ],
    fondo=[
        ('Escasez y elección', r'''<p>La economía estudia cómo las sociedades usan <b>recursos escasos</b> para satisfacer <b>necesidades</b> que no tienen fin. Elegir implica un <b>coste de oportunidad</b>: si dedicas la tarde a trabajar en la heladería, renuncias a entrenar. El agua del trasvase o de las desaladoras en el Campo de Cartagena es un ejemplo claro de recurso escaso que obliga a elegir entre usos.</p>'''),
        ('La frontera de posibilidades', r'''<p>Con los recursos y la tecnología disponibles, una economía puede producir distintas combinaciones de dos bienes. La <b>frontera de posibilidades de producción</b> muestra las combinaciones máximas: los puntos sobre ella son eficientes; dentro, ineficientes (recursos parados); fuera, inalcanzables por ahora. La mejora tecnológica desplaza la frontera hacia fuera.</p>'''),
        ('Agentes y flujo circular', r'''<p>Las <b>familias</b> ofrecen trabajo y consumen; las <b>empresas</b> producen y pagan salarios; el <b>sector público</b> recauda impuestos y presta servicios (sanidad, educación). El <b>flujo circular de la renta</b> muestra cómo circulan bienes, factores y dinero entre ellos.</p>
<div class="box trap"><b>Cuidado</b> El coste de oportunidad no es todo lo que dejas, sino la mejor alternativa a la que renuncias.</div>'''),
    ],
    reel='ee4-t2-escasez', sim=('fpp', 'Frontera de posibilidades de producción', 'Elige un punto y mejora la tecnología: comprueba si es eficiente, ineficiente o inalcanzable y calcula el coste de oportunidad de producir una unidad más.'),
    ejemplos=[
        dict(t='Coste de oportunidad', enun='Puedes ir el sábado a un concierto (20 €), trabajar cuidando niños (ganas 30 €) o estudiar. Eliges el concierto. ¿Cuál es tu coste de oportunidad?',
             sol='<p>La mejor alternativa: los 30 € de cuidar niños (más el tiempo de estudio, si lo valoras más).</p><p class="sol-ok">La mejor opción descartada.</p>'),
        dict(t='Agentes', enun='Clasifica: una familia compra pan; el Ayuntamiento de Murcia arregla una calle; una fábrica de conservas contrata personal.',
             sol='<p>Familias (consumo), sector público (servicio), empresa (demanda trabajo).</p><p class="sol-ok">Tres agentes.</p>'),
        dict(t='Frontera', enun='Una región produce menos de lo que podría porque hay mucho paro. ¿Dónde está en la frontera?',
             sol='<p>Dentro de la frontera: es ineficiente porque hay recursos (trabajo) sin usar.</p><p class="sol-ok">Punto interior.</p>'),
    ],
    test=[
        dict(q='El problema económico básico es…', o=[
            ('la escasez', True, 'Obliga a elegir.'),
            ('la inflación', False, 'Es un problema concreto.'),
            ('el dinero', False, 'No.'),
            ('el comercio', False, 'No.')]),
        dict(q='Un punto fuera de la frontera de posibilidades es…', o=[
            ('inalcanzable hoy', True, 'Faltan recursos o tecnología.'),
            ('eficiente', False, 'Esos están sobre la frontera.'),
            ('ineficiente', False, 'Esos están dentro.'),
            ('el mejor siempre', False, 'No.')]),
        dict(q='Las familias reciben de las empresas…', o=[
            ('salarios y otras rentas', True, 'A cambio de factores.'),
            ('impuestos', False, 'No.'),
            ('subvenciones', False, 'Las da el sector público.'),
            ('nada', False, 'No.')]),
        dict(q='Una clase de surf es…', o=[
            ('un servicio', True, 'Intangible.'),
            ('un bien', False, 'No se puede tocar.'),
            ('un factor', False, 'No.'),
            ('un impuesto', False, 'No.')]),
    ],
    trucos=['Coste de oportunidad: «¿qué es lo mejor que dejo?».', 'Sobre la frontera = eficiente.', 'Dibuja el flujo circular con flechas de ida y vuelta.'],
    errores=['Sumar todas las alternativas como coste de oportunidad.', 'Pensar que el dinero es un factor productivo.', 'Olvidar al sector público.'],
    videos=[('2Kb4ufBcrkI', 'La frontera de posibilidades de producción', 'Novaschool Online')],
    mas=r'''<p>Piensa en tu última compra importante: ¿cuál fue tu coste de oportunidad? Escríbelo y compáralo con el de un compañero.</p>''',
)
