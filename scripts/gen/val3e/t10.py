from svgs import *
from ._fig import tabla, rejilla


def figs():
    f1 = rejilla(['Qué es', 'Ejemplo'],
                 [('Igualdad', ['a todos lo mismo', 'un libro por alumno']), ('Equidad', ['a cada uno lo que necesita', 'becas, apoyos']),
                  ('Justicia distributiva', ['repartir bienes y cargas', 'impuestos progresivos']), ('Bien común', ['lo que nos beneficia a todos', 'parques, sanidad'])],
                 w0=130, cw=150, rh=30, size=12.5, label='Ideas de justicia')
    rows = [('Directos', 'según la renta o el patrimonio (IRPF)', AC), ('Indirectos', 'al consumir (IVA)', C2), ('Progresivo', 'quien más tiene, paga un porcentaje mayor', C3),
            ('Fraude fiscal', 'no pagar lo que corresponde: lo pagamos entre todos', C4), ('Servicios', 'educación, sanidad, pensiones, carreteras', C6), ('Pobreza', 'carencia de recursos para una vida digna', C5)]
    f2 = tabla(rows, x2=110, size=12.5, label='Impuestos y Estado del bienestar')
    return [('Igualdad y equidad', f1, 'Tratar igual a quien está en situación desigual puede ser injusto.'),
            ('Para qué sirven los impuestos', f2, 'El Estado del bienestar se financia con los impuestos de todos.')]


T = dict(
    n=10, id='justicia', titulo='Justicia, pobreza y bien común', bloque='Sociedad, justicia y democracia', saberes=['B6'],
    objetivo='Distinguir igualdad y equidad, explicar qué es la justicia social y el Estado del bienestar, comprender la función de los impuestos y analizar las causas de la pobreza y las respuestas solidarias.',
    flash=[
        'Justicia: dar a cada uno lo que le corresponde.',
        'Equidad: apoyar más a quien más lo necesita.',
        'Estado del bienestar: educación, sanidad, pensiones y servicios sociales públicos.',
        'Impuestos directos (IRPF) e indirectos (IVA); progresividad.',
        'Pobreza absoluta y relativa; cooperación al desarrollo y comercio justo.',
    ],
    cero=[
        'El instituto, el centro de salud o la carretera se pagan entre todos.',
        'No todos parten de la misma línea de salida.',
        'La pobreza no es solo cosa de países lejanos.',
    ],
    fondo=[
        ('Ideas de justicia', r'''<p>Desde la Antigüedad se entiende la justicia como «dar a cada uno lo suyo». La <b>igualdad</b> da a todos lo mismo; la <b>equidad</b> tiene en cuenta las diferencias y da más a quien más lo necesita (becas, apoyo escolar). El filósofo John Rawls propuso imaginar las normas sin saber qué lugar ocuparíamos en la sociedad: así elegiríamos reglas justas para todos.</p>'''),
        ('Impuestos y Estado del bienestar', r'''<p>Con los <b>impuestos</b> se pagan la educación y la sanidad públicas, las pensiones, las becas, las ayudas por desempleo o la dependencia. Los <b>directos</b> (como el IRPF) dependen de lo que ganas; los <b>indirectos</b> (como el IVA), de lo que compras. Un sistema es <b>progresivo</b> si quien más tiene aporta proporcionalmente más. El <b>fraude fiscal</b> y la economía sumergida reducen los recursos de todos.</p>'''),
        ('Pobreza y solidaridad', r'''<p>La <b>pobreza absoluta</b> es no poder cubrir necesidades básicas (comida, agua, vivienda); la <b>relativa</b>, tener muchos menos ingresos que la mayoría del propio país. Hay pobreza infantil también en España. Las causas son económicas, políticas (guerras, corrupción) y ambientales. Responden los servicios sociales, la cooperación internacional, las ONG (Cáritas, Cruz Roja, bancos de alimentos) y el <b>comercio justo</b>.</p>
<div class="box trap"><b>Cuidado</b> Solidaridad no es caridad puntual: es reconocer que la dignidad de todos nos compromete.</div>'''),
    ],
    reel='val3-t10-justicia', sim=('reparto', 'Reparte con justicia', 'Reparte 100 € de ayudas entre tres familias con necesidades distintas y compara el reparto igualitario con el equitativo.'),
    ejemplos=[
        dict(t='Equidad', enun='En un examen, un alumno con dislexia tiene más tiempo. ¿Es injusto para los demás?',
             sol='<p>Igualdad frente a equidad.</p><p class="sol-ok">No: es equidad. Compensa una dificultad para que todos puedan demostrar lo que saben en igualdad de oportunidades.</p>'),
        dict(t='Impuestos', enun='Al comprar una camiseta de 12,10 € pagas IVA. ¿Es un impuesto directo o indirecto?',
             sol='<p>¿Depende de la renta o del consumo?</p><p class="sol-ok">Indirecto: lo pagan igual quien gana mucho y quien gana poco.</p>'),
        dict(t='Bien común', enun='¿Por qué el fraude fiscal perjudica también a quien no lo comete?',
             sol='<p>Menos recursos públicos.</p><p class="sol-ok">Porque hay menos dinero para hospitales, institutos o becas, o los demás tienen que pagar más.</p>'),
    ],
    test=[
        dict(q='La equidad consiste en…', o=[
            ('dar más a quien más lo necesita', True, 'Compensa desigualdades.'),
            ('dar a todos exactamente lo mismo', False, 'Eso es igualdad.'),
            ('no dar nada', False, 'No.'),
            ('premiar al mejor', False, 'No.')]),
        dict(q='El IVA es un impuesto…', o=[
            ('indirecto', True, 'Grava el consumo.'),
            ('directo', False, 'No.'),
            ('progresivo', False, 'No.'),
            ('voluntario', False, 'No.')]),
        dict(q='Un impuesto progresivo…', o=[
            ('aplica un porcentaje mayor a quien más gana', True, 'Como el IRPF.'),
            ('cobra a todos la misma cantidad', False, 'No.'),
            ('solo lo pagan las empresas', False, 'No.'),
            ('cambia cada año', False, 'No.')]),
        dict(q='La pobreza relativa se mide…', o=[
            ('comparando con los ingresos de la mayoría del país', True, 'Por ejemplo, menos del 60 % de la renta mediana.'),
            ('solo en países pobres', False, 'No.'),
            ('por el número de hijos', False, 'No.'),
            ('por el clima', False, 'No.')]),
    ],
    trucos=['Igualdad: lo mismo. Equidad: lo necesario.', 'Directo = renta; indirecto = consumo.', 'Impuestos = servicios de todos.'],
    errores=['Pensar que lo justo siempre es repartir a partes iguales.', 'Creer que los impuestos «desaparecen».', 'Confundir solidaridad con dar limosna.'],
    videos=[('MCKH5xk8X-g', 'Los Objetivos de Desarrollo Sostenible: qué son y cómo alcanzarlos', 'UNESCO en español')],
    mas=r'''<p>Haz una lista de los servicios públicos que usas en una semana (instituto, centro de salud, autobús, biblioteca, parque) y busca cuánto cuesta aproximadamente una plaza escolar al año en la escuela pública.</p>''',
)
