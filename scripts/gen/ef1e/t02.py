from svgs import *
from ._fig import tabla


def figs():
    import math
    p = Plot(440, 240, (0, 10), (-1.6, 1.6), pad=34)
    p.seg(0, 0, 10, 0, MU, 1.5, '4 3')
    f = lambda t: -1.2 * math.sin(math.pi * t / 2) if t < 2 else (0.8 * math.sin(math.pi * (t - 2) / 4) if t < 6 else 0)
    pts = [(t / 20, f(t / 20)) for t in range(0, 201)]
    for a, b in zip(pts, pts[1:]):
        p.seg(a[0], a[1], b[0], b[1], AC, 3)
    p.label(1, -1.45, 'fatiga', C4, 12)
    p.label(4, 1.0, 'supercompensación', C6, 12)
    p.label(8.2, .25, 'sin nuevo estímulo: vuelta al nivel', MU, 11)
    p.label(0.6, .25, 'nivel inicial', MU, 11, 'start')
    f1 = p.render('Supercompensación')
    rows = [('Resistencia', 'mantener un esfuerzo durante mucho tiempo', AC), ('Fuerza', 'vencer o soportar una resistencia', C2),
            ('Velocidad', 'hacer acciones en el menor tiempo', C3), ('Flexibilidad', 'amplitud de movimiento de las articulaciones', C4),
            ('Coordinativas', 'equilibrio, coordinación, agilidad', C5), ('Principios', 'sobrecarga, progresión, continuidad, especificidad, individualidad, recuperación', C6)]
    f2 = tabla(rows, x2=120, size=12, label='Capacidades y principios')
    return [('Supercompensación', f1, 'Tras el esfuerzo, el cuerpo se recupera y supera ligeramente el nivel anterior. Si se entrena en ese momento, se progresa.'),
            ('Capacidades físicas', f2, 'Las capacidades físicas básicas se entrenan siguiendo unos principios comunes.')]


T = dict(
    n=2, id='entrenamiento', titulo='Capacidades físicas y principios del entrenamiento', bloque='Vida activa y saludable', saberes=['A2'],
    objetivo='Definir las capacidades físicas básicas y coordinativas, explicar los principios del entrenamiento y el fenómeno de la supercompensación, y aplicarlos para diseñar progresiones seguras.',
    flash=[
        'Capacidades físicas básicas: resistencia, fuerza, velocidad y flexibilidad.',
        'Capacidades coordinativas: coordinación, equilibrio, agilidad.',
        'Principios: sobrecarga, progresión, continuidad, especificidad, individualidad, recuperación.',
        'Supercompensación: tras el esfuerzo y el descanso, el cuerpo mejora.',
        'Sin descanso suficiente no hay mejora: aparece el sobreentrenamiento.',
    ],
    cero=[
        'Entrenar es aplicar un esfuerzo para que el cuerpo se adapte.',
        'El cuerpo mejora mientras descansa, no mientras entrena.',
        'Cada capacidad se mejora con un tipo de ejercicio.',
    ],
    fondo=[
        ('Capacidades físicas', r'''<p>Las <b>capacidades físicas básicas</b> son la <b>resistencia</b> (mantener un esfuerzo prolongado: aeróbica, con oxígeno suficiente, o anaeróbica, a alta intensidad y corta duración), la <b>fuerza</b> (vencer, frenar o sostener una resistencia: máxima, explosiva o de resistencia muscular), la <b>velocidad</b> (de reacción, de desplazamiento, gestual) y la <b>flexibilidad</b> (amplitud de movimiento, que depende de la movilidad articular y de la elasticidad muscular). Las <b>coordinativas</b> (coordinación, equilibrio, agilidad) permiten usar bien las anteriores.</p>'''),
        ('Principios del entrenamiento', r'''<p><b>Sobrecarga</b>: el estímulo debe superar un umbral para provocar adaptación. <b>Progresión</b>: aumentar la carga poco a poco (primero el volumen, luego la intensidad). <b>Continuidad</b>: entrenar con regularidad; si se para, se pierde lo ganado (reversibilidad). <b>Especificidad</b>: se mejora aquello que se entrena. <b>Individualidad</b>: cada persona responde de forma distinta. <b>Recuperación</b>: el descanso es parte del entrenamiento. Y el <b>principio de multilateralidad</b> recuerda que a estas edades conviene un desarrollo variado.</p>'''),
        ('Supercompensación', r'''<p>Un entrenamiento provoca <b>fatiga</b> y una bajada temporal del rendimiento. Durante la <b>recuperación</b>, el organismo no solo vuelve al nivel inicial, sino que lo supera ligeramente: es la <b>supercompensación</b>. Si el siguiente estímulo llega en ese momento, el nivel sube poco a poco. Si llega demasiado pronto, sin recuperar, la fatiga se acumula (<b>sobreentrenamiento</b>: cansancio, peor rendimiento, más lesiones). Si llega demasiado tarde, el efecto se pierde.</p>
<div class="box trap"><b>Cuidado</b> «Cuanto más, mejor» es falso: el descanso, el sueño y la alimentación forman parte del entrenamiento.</div>'''),
        ('Carga de entrenamiento', r'''<p>La <b>carga</b> combina el <b>volumen</b> (cuánto: minutos, kilómetros, repeticiones), la <b>intensidad</b> (a qué nivel de esfuerzo), la <b>densidad</b> (relación entre trabajo y pausa) y la <b>frecuencia</b> (cuántas veces por semana). Para progresar con seguridad, cambia una sola variable cada vez y en pequeñas dosis; una referencia prudente es no aumentar el volumen semanal más de un 10 % de golpe.</p>'''),
    ],
    reel='ef1e-t2-entrenamiento', sim=('supercomp', 'Supercompensación', 'Elige cada cuántos días entrenas y con qué carga: observa si tu nivel sube, se estanca o se acumula la fatiga.'),
    ejemplos=[
        dict(t='Identificar el principio', enun=r'''<p>Un nadador entrena solo en el gimnasio y no mejora sus tiempos en el agua. ¿Qué principio no respeta?</p>''',
             sol=r'''<p>El de <b>especificidad</b>: la mejora depende del tipo de esfuerzo. El gimnasio puede complementar, pero necesita entrenar en el agua, con los gestos y la intensidad de su prueba.</p>'''),
        dict(t='Progresión', enun=r'''<p>Javier corre 3 días por semana 20 min. Propón una progresión de 4 semanas.</p>''',
             sol=r'''<p>Semana 1: 3 × 20 min. Semana 2: 3 × 22 min. Semana 3: 3 × 24 min. Semana 4: 3 × 20 min (semana de descarga para recuperar). Primero se aumenta el <b>volumen</b>, poco a poco, y se alterna con descargas.</p>'''),
        dict(t='Sobreentrenamiento', enun=r'''<p>Marta entrena todos los días a tope, duerme 6 h y cada vez rinde peor. ¿Qué le pasa y qué le aconsejas?</p>''',
             sol=r'''<p>Posible <b>fatiga acumulada</b> por falta de <b>recuperación</b>. Debe incluir días de descanso o de baja intensidad, dormir más (a su edad, se recomiendan de 8 a 10 h) y cuidar la alimentación. Si persiste el cansancio, conviene consultarlo con un profesional sanitario.</p>'''),
    ],
    test=[
        dict(q='La supercompensación ocurre…', o=[
            ('Durante la recuperación tras el esfuerzo', True, 'El cuerpo supera su nivel anterior.'),
            ('Durante el esfuerzo', False, 'Durante el esfuerzo hay fatiga.'),
            ('Sin entrenar nunca', False, 'Hace falta un estímulo.'),
            ('Solo en deportistas profesionales', False, 'Ocurre en todos.')]),
        dict(q='«Se mejora aquello que se entrena» es el principio de…', o=[
            ('Especificidad', True, 'Cada estímulo produce su adaptación.'),
            ('Continuidad', False, 'No.'),
            ('Sobrecarga', False, 'No.'),
            ('Individualidad', False, 'No.')]),
        dict(q='Si se deja de entrenar, lo ganado…', o=[
            ('Se va perdiendo (reversibilidad)', True, 'Por eso importa la continuidad.'),
            ('Se mantiene para siempre', False, 'No.'),
            ('Aumenta', False, 'No.'),
            ('Se duplica', False, 'No.')]),
        dict(q='La flexibilidad depende de…', o=[
            ('La movilidad articular y la elasticidad muscular', True, 'Dos componentes.'),
            ('Solo de la fuerza', False, 'No.'),
            ('Solo de la velocidad', False, 'No.'),
            ('Del peso corporal', False, 'No.')]),
    ],
    trucos=['Recuerda los principios con la frase «Sobre Pro Con Espe In Re».', 'Primero volumen, después intensidad.', 'Planifica también los días de descanso.'],
    errores=['Entrenar siempre lo mismo y esperar mejorar en todo.', 'Saltarse el descanso.', 'Aumentar la carga de golpe.'],
    videos=[('5uPNITUDMgg', 'Principios del entrenamiento deportivo. Contenido teórico para escolares', 'EJERCICIO FÍSICO Y SALUD'), ('lgxx4JdyaUk', 'Principios (claves) del entrenamiento', 'Profesor Matias Rodriguez')],
    mas=r'''<p>Elige una capacidad que quieras mejorar y escribe en tu cuaderno un plan de seis semanas aplicando los seis principios. Revisa al final qué ha funcionado.</p>''',
)
