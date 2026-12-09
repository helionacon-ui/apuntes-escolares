from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('1. Activación', ['trote suave', '3-5 min'], C3), ('2. Movilidad', ['articulaciones', 'de arriba abajo'], C2), ('3. Dinámicos', ['skipping, talones,', 'balanceos'], AC),
                ('4. Específico', ['gestos del deporte', 'progresivos'], C5), ('5. Intensidad', ['aceleraciones', 'cortas'], C4), ('Vuelta a la calma', ['caminar, estáticos', 'respiración'], C6)],
               label='Calentamiento y vuelta a la calma', bw=104, gap=22, h=66, size=11, filas=2)
    rows = [('Estático', 'mantener 20-30 s sin rebotes; mejor después del ejercicio', AC), ('Dinámico', 'movimientos controlados en todo el rango; ideal en el calentamiento', C2),
            ('Asistido', 'con ayuda de un compañero, con mucha comunicación', C3), ('Sensación', 'tensión agradable, nunca dolor', C4),
            ('Respiración', 'lenta y profunda para relajar el músculo', C5), ('Frecuencia', 'varias veces por semana para mejorar', C6)]
    f2 = tabla(rows, x2=110, size=12, label='Tipos de estiramiento')
    return [('Calentamiento', f1, 'Un buen calentamiento eleva la temperatura muscular, prepara las articulaciones y la mente, y dura unos 10-15 minutos.'),
            ('Estiramientos', f2, 'Antes de un esfuerzo explosivo, mejor estiramientos dinámicos; los estáticos largos, en la vuelta a la calma o en sesiones aparte.')]


T = dict(
    n=5, id='flexibilidad', titulo='Flexibilidad, calentamiento y vuelta a la calma', bloque='Organización de la actividad', saberes=['A2', 'B1', 'B2'],
    objetivo='Diseñar calentamientos generales y específicos y vueltas a la calma adecuadas, distinguir los métodos de estiramiento y aplicar ejercicios de flexibilidad y movilidad de forma segura y progresiva.',
    flash=[
        'Calentamiento: general (activación y movilidad) y específico (gestos del deporte).',
        'Dura unos 10-15 min y va de menos a más intensidad.',
        'Estiramientos dinámicos en el calentamiento; estáticos (20-30 s) al final o en sesiones propias.',
        'Vuelta a la calma: bajar pulsaciones, estirar, respirar.',
        'La flexibilidad se pierde con la edad si no se trabaja.',
    ],
    cero=[
        'Calentar prepara al cuerpo para el esfuerzo y reduce lesiones.',
        'Estirar mejora la movilidad, pero sin dolor.',
        'Terminar despacio ayuda a recuperarse.',
    ],
    fondo=[
        ('Para qué sirve calentar', r'''<p>El <b>calentamiento</b> aumenta la temperatura del músculo, la frecuencia cardiaca y respiratoria, la lubricación de las articulaciones y la velocidad de los impulsos nerviosos. Además concentra la atención. Se divide en una parte <b>general</b> (activación cardiovascular con trote suave, movilidad articular de arriba abajo o al revés, ejercicios dinámicos como skipping o talones al glúteo) y una parte <b>específica</b> con gestos del deporte que se va a practicar, a intensidad creciente. Debe durar unos <b>10-15 minutos</b> y terminar cerca de la intensidad de la actividad principal.</p>'''),
        ('La flexibilidad', r'''<p>Depende de la <b>movilidad articular</b> (la forma de la articulación) y de la <b>elasticidad muscular</b>. Mejora con trabajo regular y se pierde con el sedentarismo y la edad. Se entrena con estiramientos <b>estáticos</b> (mantener la posición de tensión suave 20-30 s, sin rebotes), <b>dinámicos</b> (movimientos amplios y controlados), o <b>asistidos</b> por un compañero. La sensación correcta es una <b>tensión</b> agradable, nunca dolor.</p>
<div class="box trap"><b>Cuidado</b> Los rebotes (balanceos bruscos para llegar más lejos) pueden provocar microlesiones: estira con control.</div>'''),
        ('Vuelta a la calma', r'''<p>Al acabar, no te pares en seco: <b>camina o trota suave</b> unos minutos para que la frecuencia cardiaca baje progresivamente, haz estiramientos suaves de los músculos más trabajados y respira lenta y profundamente. Es el momento de hidratarte y de comentar con el grupo cómo ha ido la sesión. Detenerse bruscamente tras un esfuerzo intenso puede producir mareo.</p>'''),
        ('Diseñar un calentamiento', r'''<p>Piensa en el <b>deporte</b> (qué músculos y gestos usa), en las <b>condiciones</b> (con frío, más largo) y en el <b>nivel</b> del grupo. Ejemplo para baloncesto: 3 min de trote con cambios de dirección; movilidad de tobillos, rodillas, caderas, hombros y muñecas; skipping, desplazamientos laterales y saltos suaves; pases y botes en movimiento; y para terminar, dos aceleraciones cortas y unos tiros.</p>'''),
    ],
    reel='ef1e-t5-flexibilidad', sim=('calentamiento', 'Ordena el calentamiento', 'Pulsa las fases del calentamiento y de la vuelta a la calma en el orden correcto, de la menos a la más intensa y luego bajando.'),
    ejemplos=[
        dict(t='Ordenar', enun=r'''<p>Ordena: sprints cortos, movilidad articular, trote suave, pases con balón, estiramientos dinámicos.</p>''',
             sol=r'''<p>1) Trote suave. 2) Movilidad articular. 3) Estiramientos dinámicos. 4) Pases con balón (específico). 5) Sprints cortos. De <b>menos a más</b> intensidad y de lo <b>general a lo específico</b>.</p>'''),
        dict(t='Estático o dinámico', enun=r'''<p>Antes de una prueba de salto de longitud, ¿haces estiramientos estáticos largos o dinámicos?</p>''',
             sol=r'''<p><b>Dinámicos</b>: preparan el músculo sin reducir su capacidad de producir fuerza rápida. Los estáticos largos justo antes de un esfuerzo explosivo pueden restar algo de potencia; se dejan para la vuelta a la calma o para sesiones de flexibilidad.</p>'''),
        dict(t='Con frío', enun=r'''<p>Un día de enero a primera hora, ¿cómo adaptarías el calentamiento?</p>''',
             sol=r'''<p>Más <b>largo</b> (15 min o más), empezando más suave, con ropa de abrigo que se quita poco a poco y más tiempo de activación cardiovascular antes de los ejercicios intensos.</p>'''),
    ],
    test=[
        dict(q='Un estiramiento estático se mantiene aproximadamente…', o=[
            ('20-30 s sin rebotes', True, 'Tensión suave.'),
            ('2 s con rebotes', False, 'Los rebotes no se recomiendan.'),
            ('5 minutos', False, 'Demasiado.'),
            ('Hasta que duela', False, 'Nunca hasta el dolor.')]),
        dict(q='El calentamiento debe ir…', o=[
            ('De menos a más intensidad', True, 'Progresivo.'),
            ('De más a menos', False, 'Eso es la vuelta a la calma.'),
            ('Siempre al máximo', False, 'No.'),
            ('Sin orden', False, 'No.')]),
        dict(q='La vuelta a la calma sirve para…', o=[
            ('Bajar progresivamente la intensidad y recuperarse', True, 'Caminar, estirar, respirar.'),
            ('Aumentar la frecuencia cardiaca', False, 'Al contrario.'),
            ('Sustituir el calentamiento', False, 'No.'),
            ('Nada', False, 'Es importante.')]),
        dict(q='La parte específica del calentamiento incluye…', o=[
            ('Gestos del deporte que se va a practicar', True, 'Pases, tiros, desplazamientos.'),
            ('Solo trote', False, 'Eso es general.'),
            ('Estiramientos estáticos largos', False, 'No.'),
            ('Dormir', False, 'No.')]),
    ],
    trucos=['Calentar: general → específico, suave → intenso.', 'Estirar: tensión sí, dolor no.', 'Al final, camina antes de parar.'],
    errores=['Calentar solo estirando.', 'Hacer rebotes para llegar más lejos.', 'Parar en seco tras un esfuerzo intenso.'],
    videos=[('XtR8tTCMCTg', 'El calentamiento (definición, objetivos y fases)', 'Javi Cas')],
    mas=r'''<p>Diseña por escrito un calentamiento específico para tu deporte favorito y dirígelo en clase. Pide a tus compañeros que valoren si ha sido progresivo y completo.</p>''',
)
