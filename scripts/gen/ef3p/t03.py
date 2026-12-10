from svgs import *
from ._fig import tabla


def figs():
    rows = [('Resistencia', 'aguantar mucho tiempo', C4), ('Fuerza', 'vencer un peso o empujar', C3), ('Velocidad', 'hacer algo en poco tiempo', AC), ('Flexibilidad', 'amplitud de movimiento', C6)]
    f1 = tabla(rows, x2=150, size=15, label='Capacidades físicas básicas')
    b = ''
    b += f'<path d="M60 70 C60 40 100 40 100 70 C100 40 140 40 140 70 C140 100 100 120 100 140 C100 120 60 100 60 70 Z" fill="{C4}" opacity=".7"/>'
    b += txt(100, 165, '15 segundos × 4', FG, 14, 'middle', True)
    for i, (t, v, c) in enumerate((('reposo', '≈ 80', C6), ('corriendo', '≈ 150', C3), ('muy intenso', '≈ 190', C4))):
        y = 50 + i * 42
        b += txt(200, y, t, FG, 14, 'start') + txt(330, y, v, c, 15, 'start', True)
    b += txt(260, 170, 'pulsaciones por minuto', MU, 12)
    f2 = svg(400, 185, b, 'Tomarse el pulso')
    return [('Cuatro capacidades', f1, 'Se mejoran jugando: un pilla-pilla trabaja velocidad y resistencia.'),
            ('El corazón como medidor', f2, 'Valores orientativos: cada persona tiene los suyos.')]


T = dict(
    n=3, id='capacidades', titulo='Capacidades físicas y pulsaciones', bloque='Vida activa y saludable', saberes=['A2'],
    objetivo='Conocer la resistencia, la fuerza, la velocidad y la flexibilidad, mejorarlas jugando y notar cómo el corazón late más deprisa al hacer ejercicio.',
    flash=[
        'Resistencia: aguantar mucho tiempo.',
        'Fuerza: empujar, tirar, levantar.',
        'Velocidad: hacer algo rápido.',
        'Flexibilidad: estirarse bien.',
        'Con el ejercicio, el corazón late más rápido.',
    ],
    cero=[
        'Correr suave mucho rato trabaja la resistencia.',
        'Una carrera de 20 metros trabaja la velocidad.',
        'Pon la mano en el pecho después de correr: ¡bum, bum!',
    ],
    fondo=[
        ('Cuatro capacidades', '<p><b>Resistencia</b>: aguantar un esfuerzo mucho tiempo (correr suave, nadar). <b>Fuerza</b>: empujar, tirar o levantar (trepar, juegos de tirar de la cuerda). <b>Velocidad</b>: moverse rápido (carreras cortas, pillar). <b>Flexibilidad</b>: moverse con amplitud (estiramientos).</p>'),
        ('Las pulsaciones', '<p>El corazón late más deprisa cuando nos movemos, para llevar más sangre a los músculos. Para contar las <b>pulsaciones</b>, pon dos dedos en el cuello o en la muñeca y cuenta los latidos en 15 segundos; luego multiplica por 4.</p>'),
        ('Jugar para mejorar', '<p>A tu edad, las capacidades se mejoran <b>jugando</b>, sin pesas ni esfuerzos excesivos. Escucha a tu cuerpo: si te mareas o duele algo, para y avisa.</p>\n<div class="box tip"><b>Experimento</b> Cuenta tus pulsaciones sentado y después de saltar a la comba un minuto.</div>'),
    ],
    reel='e3p-t3-capacidades', sim=('pulso', 'Mis pulsaciones', 'Mueve los deslizadores con los latidos que cuentas en 15 segundos, en reposo y después de correr.'),
    ejemplos=[
        dict(t='Capacidad', enun='¿Qué capacidad usas al tirar de una cuerda?',
             sol='<p>Vencer una resistencia.</p><p class="sol-ok">La fuerza.</p>'),
        dict(t='Pulso', enun='Cuentas 20 latidos en 15 segundos. ¿Cuántos son en un minuto?',
             sol='<p>Multiplica por 4.</p><p class="sol-ok">80 pulsaciones por minuto.</p>'),
        dict(t='Juego', enun='Propón un juego para mejorar la velocidad.',
             sol='<p>Carreras cortas.</p><p class="sol-ok">Pilla-pilla o carreras de relevos cortas.</p>'),
    ],
    test=[
        dict(q='Aguantar corriendo suave mucho tiempo es…', o=[
            ('resistencia', True, 'Esfuerzo largo.'),
            ('velocidad', False, 'Es rapidez.'),
            ('flexibilidad', False, 'Es estirarse.'),
            ('fuerza', False, 'Es empujar.')]),
        dict(q='Tocarse los pies con las piernas estiradas trabaja…', o=[
            ('la flexibilidad', True, 'Amplitud.'),
            ('la fuerza', False, 'No.'),
            ('la velocidad', False, 'No.'),
            ('la resistencia', False, 'No.')]),
        dict(q='Al correr, el corazón…', o=[
            ('late más deprisa', True, 'Lleva más sangre a los músculos.'),
            ('se para', False, 'No.'),
            ('late más despacio', False, 'Al revés.'),
            ('no cambia', False, 'Sí cambia.')]),
        dict(q='Para contar las pulsaciones de un minuto, cuentas 15 segundos y…', o=[
            ('multiplicas por 4', True, '15 × 4 = 60 segundos.'),
            ('sumas 4', False, 'No.'),
            ('divides entre 4', False, 'No.'),
            ('restas 15', False, 'No.')]),
    ],
    trucos=['R-F-V-F: resistencia, fuerza, velocidad, flexibilidad.', 'Pulso en 15 s × 4.'],
    errores=['Hacer estiramientos con rebotes.', 'Seguir si te mareas.', 'Hacer fuerza con pesos de adultos.'],
    videos=[('gzIHU242R1M', 'Frecuencia cardiaca o pulsaciones', 'Enrique Perales')],
    mas='<p>Haz con tu familia una tabla de juegos: uno para cada capacidad física.</p>',
)
