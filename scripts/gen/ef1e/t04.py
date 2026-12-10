from svgs import *
from ._fig import tabla, rejilla


def figs():
    cab = ['Repeticiones', 'Carga', 'Pausa']
    filas = [('Resistencia muscular', ['15-25', 'ligera', '30-60 s']), ('Hipertrofia (orientativo)', ['8-12', 'moderada', '1-2 min']),
             ('Fuerza explosiva', ['3-6 rápidas', 'ligera-moderada', 'completa']), ('A tu edad', ['técnica primero', 'autocargas y gomas', 'suficiente'])]
    f1 = rejilla(cab, filas, w0=140, cw=96, rh=26, size=11.5, label='Orientaciones para el trabajo de fuerza')
    rows = [('Espalda neutra', 'mantén las curvas naturales; no redondees al levantar', AC), ('Rodillas', 'alineadas con la punta de los pies en sentadillas', C2),
            ('Respiración', 'expulsa el aire en el esfuerzo; no bloquees', C3), ('Rango controlado', 'sin rebotes ni tirones', C4),
            ('Levantar del suelo', 'flexiona piernas, carga cerca del cuerpo', C5), ('Si duele', 'para: dolor agudo no es «buen entrenamiento»', C6)]
    f2 = tabla(rows, x2=130, size=12, label='Técnica segura')
    return [('Cómo dosificar', f1, 'En la adolescencia el trabajo de fuerza es seguro y beneficioso si se prioriza la técnica y se progresa con cargas moderadas.'),
            ('Técnica segura', f2, 'Una buena técnica protege la espalda y las articulaciones y mejora el resultado.')]


T = dict(
    n=4, id='fuerza', titulo='Fuerza y entrenamiento con autocargas', bloque='Vida activa y saludable', saberes=['A2', 'B2'],
    objetivo='Distinguir los tipos de fuerza y de contracción muscular, aplicar una técnica segura en los ejercicios básicos, diseñar circuitos con autocargas y relacionar la fuerza con la salud postural y la prevención de lesiones.',
    flash=[
        'Tipos: fuerza máxima, explosiva y de resistencia.',
        'Contracciones: concéntrica (acorta), excéntrica (alarga frenando), isométrica (sin movimiento).',
        'Con autocargas, gomas y balones se puede entrenar con seguridad.',
        'Técnica: espalda neutra, rodillas alineadas, respiración, movimiento controlado.',
        'Circuito: estaciones de distintos grupos musculares con pausas.',
    ],
    cero=[
        'Ser fuerte no es solo levantar mucho peso: es tener un cuerpo capaz y sin lesiones.',
        'Tu propio peso es una herramienta excelente.',
        'La técnica es más importante que la carga.',
    ],
    fondo=[
        ('Tipos de fuerza y contracción', r'''<p>La <b>fuerza máxima</b> es la mayor tensión que puede producir un músculo; la <b>explosiva</b>, la capacidad de aplicar fuerza muy rápido (un salto, un lanzamiento); la <b>fuerza-resistencia</b>, la de mantener esfuerzos repetidos (remar, subir escaleras). En la contracción <b>concéntrica</b> el músculo se acorta (subir en una sentadilla); en la <b>excéntrica</b> se alarga frenando (bajar despacio); en la <b>isométrica</b> no hay movimiento (plancha).</p>'''),
        ('Fuerza y salud', r'''<p>Entrenar la fuerza mejora la <b>postura</b>, fortalece <b>huesos</b> y tendones, protege las articulaciones y reduce el riesgo de lesiones en otros deportes. En la adolescencia, el entrenamiento de fuerza bien supervisado es <b>seguro y recomendable</b>: la OMS incluye actividades de fortalecimiento al menos tres días por semana. La clave es la <b>técnica</b> antes que la carga y progresar poco a poco. La musculatura del <b>core</b> (abdomen, lumbares, glúteos) estabiliza el tronco en casi todos los gestos.</p>
<div class="box trap"><b>Cuidado</b> Los abdominales tradicionales con tirones de cuello no son el mejor ejercicio de core: las planchas y sus variantes trabajan la estabilidad con menos riesgo.</div>'''),
        ('Ejercicios con autocargas', r'''<p>Sin material se pueden trabajar todos los grupos: <b>sentadillas</b> y <b>zancadas</b> (piernas y glúteos), <b>flexiones</b> de brazos (pecho, hombros, tríceps; con rodillas apoyadas para empezar), <b>fondos</b> en un banco estable, <b>planchas</b> frontales y laterales (core), <b>puente de glúteo</b>, <b>remo</b> con goma elástica (espalda). Para progresar: más repeticiones, más series, menos pausa, más lentitud en la fase excéntrica o variantes más difíciles.</p>'''),
        ('Diseñar un circuito', r'''<p>Un <b>circuito</b> encadena de 6 a 10 estaciones alternando grupos musculares (piernas, brazos, core…) para que unos descansen mientras otros trabajan. Se puede trabajar por <b>tiempo</b> (30 s de trabajo y 30 s de pausa) o por <b>repeticiones</b> (12-15 por estación), y repetir 2-3 vueltas. Calienta antes, controla la técnica y termina con una vuelta a la calma.</p>'''),
    ],
    reel='ef1e-t4-fuerza', sim=('circuito', 'Diseña tu circuito', 'Elige estaciones, tiempo de trabajo y de pausa y número de vueltas: el simulador calcula la duración, comprueba el equilibrio de grupos musculares y te da avisos de técnica.'),
    ejemplos=[
        dict(t='Tipos de contracción', enun=r'''<p>En una flexión de brazos, ¿qué tipo de contracción hacen los pectorales al bajar, al subir y al aguantar abajo?</p>''',
             sol=r'''<p>Al bajar frenando: <b>excéntrica</b>. Al subir: <b>concéntrica</b>. Al aguantar abajo sin moverse: <b>isométrica</b>.</p>'''),
        dict(t='Duración de un circuito', enun=r'''<p>Circuito de 8 estaciones, 30 s de trabajo y 20 s de pausa, 3 vueltas con 2 min de descanso entre vueltas. ¿Cuánto dura?</p>''',
             sol=r'''<p>Por vuelta: 8 · (30 + 20) = 400 s ≈ 6 min 40 s. Tres vueltas: 1200 s = 20 min, más 2 descansos de 2 min = <b>24 min</b> (sin contar calentamiento).</p>'''),
        dict(t='Corregir la técnica', enun=r'''<p>Un compañero hace sentadillas con las rodillas hacia dentro y la espalda curvada. ¿Qué le dices?</p>''',
             sol=r'''<p>Que <b>alinee las rodillas</b> con la punta de los pies (empujando ligeramente hacia fuera), mantenga la <b>espalda neutra</b> y el pecho arriba, baje solo hasta donde controle la postura y reduzca el ritmo. Mejor menos profundidad con buena técnica que más con mala.</p>'''),
    ],
    test=[
        dict(q='Mantener una plancha es una contracción…', o=[
            ('Isométrica', True, 'Sin movimiento.'),
            ('Concéntrica', False, 'No hay acortamiento.'),
            ('Excéntrica', False, 'No hay alargamiento.'),
            ('Pliométrica', False, 'No.')]),
        dict(q='En la adolescencia, el entrenamiento de fuerza…', o=[
            ('Es seguro y beneficioso con buena técnica y progresión', True, 'Recomendado por la OMS.'),
            ('Está prohibido', False, 'Es un mito.'),
            ('Debe hacerse siempre con cargas máximas', False, 'No.'),
            ('Solo sirve para aumentar músculo', False, 'También huesos, postura, prevención.')]),
        dict(q='Al levantar un objeto del suelo hay que…', o=[
            ('Flexionar las piernas y llevar la carga cerca del cuerpo', True, 'Protege la espalda.'),
            ('Doblar la espalda con piernas rectas', False, 'Peligroso.'),
            ('Girar el tronco a la vez', False, 'Aumenta el riesgo.'),
            ('Hacerlo de golpe', False, 'No.')]),
        dict(q='Un circuito bien diseñado alterna…', o=[
            ('Grupos musculares distintos', True, 'Unos descansan mientras otros trabajan.'),
            ('Siempre el mismo ejercicio', False, 'No.'),
            ('Solo ejercicios de piernas', False, 'No.'),
            ('Sin pausas', False, 'No.')]),
    ],
    trucos=['Primero técnica, luego repeticiones, luego carga.', 'Expulsa el aire en el esfuerzo.', 'Alterna piernas, empuje, tracción y core.'],
    errores=['Bloquear la respiración.', 'Sacrificar la técnica para hacer más repeticiones.', 'Entrenar solo los músculos que se ven en el espejo.'],
    videos=[('KgKiK_x4j2E', 'Pautas de entrenamiento de fuerza en niños y adolescentes', 'ullesportiu')],
    mas=r'''<p>Diseña un circuito de 8 estaciones que puedas hacer en casa o en un parque sin material y pruébalo con un compañero que revise tu técnica.</p>''',
)
