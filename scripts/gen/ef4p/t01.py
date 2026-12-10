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
    objetivo='Explicar por qué moverse cada día es bueno para el cuerpo y la mente, conocer cuánto conviene moverse a tu edad y reducir el tiempo sentado.',
    flash=[
        'Moverse cada día: al menos una hora.',
        'Jugar, andar, ir en bici: todo cuenta.',
        'Menos tiempo sentado frente a pantallas.',
        'El ejercicio fortalece corazón, huesos y músculos.',
        'Moverse también pone de buen humor.',
    ],
    cero=[
        'Ir andando al cole ya es actividad física.',
        'Un rato de pilla-pilla en el recreo hace latir más rápido el corazón.',
        'Después de jugar al aire libre se duerme mejor.',
    ],
    fondo=[
        ('¿Por qué movernos?', '<p>La actividad física hace más fuertes el <b>corazón</b>, los <b>pulmones</b>, los <b>huesos</b> y los <b>músculos</b>. También ayuda a estar <b>contento</b>, a dormir mejor, a concentrarse y a hacer amigos.</p>'),
        ('¿Cuánto?', '<p>A tu edad se recomienda moverse <b>al menos 60 minutos cada día</b>, sumando todos los ratos: el recreo, ir andando, jugar en el parque, la clase de Educación Física o un deporte.</p>'),
        ('Menos sofá', '<p>Pasar muchas horas <b>sentado</b> o con pantallas no es bueno. Cada rato, levántate, estírate y muévete. Mejor jugar fuera que estar con el móvil.</p>\n<div class="box tip"><b>Reto</b> Apunta durante una semana cuántos minutos te mueves cada día.</div>'),
    ],
    reel='e4p-t1-salud', sim=('minutos', 'Mi semana activa', 'Escribe los minutos que te mueves cada día y las horas que pasas sentado. Mira si llegas a la recomendación.'),
    ejemplos=[
        dict(t='Sumar', enun='Hoy has andado 20 minutos, jugado 30 en el recreo y 15 en el parque. ¿Llegas a la hora?',
             sol='<p>20 + 30 + 15.</p><p class="sol-ok">Sí: 65 minutos.</p>'),
        dict(t='Beneficios', enun='Di dos cosas buenas de moverse.',
             sol='<p>Cuerpo y mente.</p><p class="sol-ok">Corazón más fuerte y mejor humor.</p>'),
        dict(t='Cambiar', enun='Propón una forma de moverte más en casa.',
             sol='<p>Pequeños cambios.</p><p class="sol-ok">Subir por las escaleras y ayudar a tender la ropa.</p>'),
    ],
    test=[
        dict(q='¿Cuánto conviene moverse cada día a tu edad?', o=[
            ('al menos 60 minutos', True, 'Sumando ratos.'),
            ('5 minutos', False, 'Muy poco.'),
            ('nada', False, 'No.'),
            ('solo los domingos', False, 'Cada día.')]),
        dict(q='¿Qué cuenta como actividad física?', o=[
            ('ir andando al cole', True, 'Todo movimiento cuenta.'),
            ('ver la tele', False, 'Es estar sentado.'),
            ('jugar a la consola sentado', False, 'No.'),
            ('dormir', False, 'No.')]),
        dict(q='Moverse ayuda a…', o=[
            ('estar de buen humor', True, 'Y dormir mejor.'),
            ('estar más cansado siempre', False, 'No.'),
            ('comer más dulces', False, 'No.'),
            ('no tener amigos', False, 'Al revés.')]),
        dict(q='Pasar muchas horas sentado es…', o=[
            ('poco saludable', True, 'Hay que levantarse.'),
            ('lo mejor', False, 'No.'),
            ('ejercicio', False, 'No.'),
            ('obligatorio', False, 'No.')]),
    ],
    trucos=['Una hora al día, sumando ratos.', 'Cada rato sentado, levántate y estírate.'],
    errores=['Pensar que solo cuenta el deporte de equipo.', 'Pasar la tarde con pantallas.', 'Moverse solo el fin de semana.'],
    videos=[('xyPYJ0K9e2Y', 'Ejercicio físico: beneficios del deporte', 'Smile and Learn - Español')],
    mas='<p>Organiza con tu familia una salida a pie o en bici el fin de semana por tu barrio o un parque.</p>',
)
