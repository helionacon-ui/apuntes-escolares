from svgs import *
from ._fig import tabla


def figs():
    rows = [('Corazón', 'más fuerte y eficaz', C4), ('Huesos y músculos', 'más fuertes', C3), ('Mente', 'mejor humor y atención', AC), ('Sueño', 'duermes mejor', C2), ('Amistad', 'juegas con otros', C6)]
    f1 = tabla(rows, x2=170, size=15, label='Beneficios de moverse')
    rows2 = [('Cada día', '60 minutos de juego o deporte', C6), ('3 días a la semana', 'actividades intensas y de fuerza', C4), ('Pantallas', 'menos de 2 horas de ocio', C3), ('Cada hora sentado', 'una pausa activa', AC)]
    f2 = tabla(rows2, x2=180, size=15, label='Recomendaciones para tu edad')
    return [('Para qué sirve', f1, 'El ejercicio es bueno para el cuerpo, la cabeza y las amistades.'),
            ('¿Cuánto moverse?', f2, 'Los 60 minutos pueden repartirse en varios ratos a lo largo del día.')]


T = dict(
    n=1, id='salud', titulo='Moverse es salud', bloque='Vida activa y saludable', saberes=['A1'],
    objetivo='Explicar los beneficios de la actividad física, conocer las recomendaciones diarias para tu edad y organizar una semana activa reduciendo el tiempo sentado.',
    flash=[
        'Al menos 60 minutos al día de actividad física.',
        'Actividades intensas y de fuerza, unos 3 días a la semana.',
        'Menos tiempo sentado y de pantallas.',
        'Moverse mejora el corazón, los huesos, el ánimo y el sueño.',
        'Ir andando o en bici al cole también cuenta.',
    ],
    cero=[
        'Si vas andando al cole 15 minutos y vuelves andando, ya llevas 30.',
        'Jugar al pilla-pilla en el recreo es actividad física.',
        'Después de una hora de deberes, levántate y estírate un poco.',
    ],
    fondo=[
        ('Beneficios', r'''<p>Moverse hace que el <b>corazón</b> y los <b>pulmones</b> trabajen mejor, que los <b>huesos</b> y los <b>músculos</b> se fortalezcan y que te sientas de mejor humor. También ayuda a dormir mejor y a concentrarte en clase.</p>'''),
        ('¿Cuánto?', r'''<p>Para niños y adolescentes se recomienda una media de <b>60 minutos al día</b> de actividad física moderada o intensa (que te haga respirar más deprisa), y actividades <b>intensas</b> y de <b>fuerza</b> (saltar, trepar, correr) al menos <b>3 días</b> a la semana.</p>
<p>Lo contrario es el <b>sedentarismo</b>: pasar muchas horas sentado. Por eso conviene limitar las pantallas de ocio y hacer <b>pausas activas</b>.</p>'''),
        ('Una semana activa', r'''<p>Puedes sumar minutos con el recreo, la clase de EF, ir andando o en bici al colegio, jugar en el parque o practicar un deporte. En la Región hay paseos marítimos, vías verdes y carriles bici para moverse en familia.</p>
<div class="box tip"><b>Idea</b> Apunta durante una semana tus minutos activos en un calendario y colorea los días que llegues a 60.</div>'''),
    ],
    reel='e5p-t1-salud', sim=('minutos', 'Mi semana activa', 'Escribe los minutos que te mueves cada día y las horas que pasas sentado. Mira si llegas a la recomendación.'),
    ejemplos=[
        dict(t='Sumar', enun='Lucía va andando al cole (10 min ida y 10 vuelta), juega 30 min en el recreo y 20 min en el parque. ¿Llega a 60?',
             sol='<p>10 + 10 + 30 + 20 = 70 minutos.</p><p class="sol-ok">Sí: 70 minutos, más de los 60 recomendados.</p>'),
        dict(t='Media', enun='En una semana Pablo suma 350 minutos activos. ¿Cuál es su media diaria?',
             sol='<p>350 ÷ 7 = 50.</p><p class="sol-ok">50 minutos al día: le faltan 10 diarios.</p>'),
        dict(t='Pausas', enun='Estudias 2 horas seguidas. ¿Qué haces para no estar tanto tiempo sentado?',
             sol='<p>Rompe el tiempo sentado.</p><p class="sol-ok">Una pausa activa cada hora: levantarte, estirarte, caminar un par de minutos.</p>'),
    ],
    test=[
        dict(q='¿Cuánta actividad física se recomienda al día a tu edad?', o=[
            ('una media de 60 minutos', True, 'Moderada o intensa.'),
            ('10 minutos', False, 'Es poco.'),
            ('ninguna', False, 'No.'),
            ('5 horas', False, 'No hace falta tanto.')]),
        dict(q='El sedentarismo es…', o=[
            ('pasar mucho tiempo sentado', True, 'Hay que reducirlo.'),
            ('hacer mucho deporte', False, 'Es lo contrario.'),
            ('dormir bien', False, 'No.'),
            ('comer fruta', False, 'No.')]),
        dict(q='¿Cuál cuenta como actividad física?', o=[
            ('ir al cole en bici', True, 'Y es sostenible.'),
            ('ver la tele', False, 'Es sedentario.'),
            ('jugar a la consola sentado', False, 'Es sedentario.'),
            ('ir en coche', False, 'No.')]),
        dict(q='La actividad física mejora…', o=[
            ('el corazón, los huesos y el ánimo', True, 'Y el sueño.'),
            ('solo los músculos de los brazos', False, 'Mucho más.'),
            ('nada', False, 'No.'),
            ('solo el peso', False, 'Mucho más.')]),
    ],
    trucos=['60 al día: «una hora de juego, una hora de salud».', 'Suma ratos pequeños: todos cuentan.'],
    errores=['Pensar que solo cuenta el deporte de competición.', 'Compensar un día sin moverse con un único día de mucho esfuerzo.', 'Olvidar las pausas activas.'],
    videos=[('xyPYJ0K9e2Y', 'Ejercicio físico: beneficios del deporte', 'Smile and Learn - Español')],
    mas=r'''<p>Propón a tu familia una excursión a pie o en bici el fin de semana. En ESO aprenderás a planificar tu propio programa de actividad física.</p>''',
)
