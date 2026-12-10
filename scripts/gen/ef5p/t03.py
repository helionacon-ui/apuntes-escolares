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
    objetivo='Reconocer las capacidades físicas básicas, tomarse el pulso y usarlo para saber si un ejercicio es suave, moderado o intenso.',
    flash=[
        'Resistencia: aguantar un esfuerzo mucho tiempo.',
        'Fuerza: vencer una resistencia (tu peso, un balón).',
        'Velocidad: moverse o reaccionar rápido.',
        'Flexibilidad: mover las articulaciones con amplitud.',
        'Pulso: latidos en 15 segundos × 4 = pulsaciones por minuto.',
    ],
    cero=[
        'Correr 10 minutos sin parar es resistencia.',
        'Trepar por una espaldera es fuerza.',
        'Salir corriendo al oír «¡ya!» es velocidad de reacción.',
    ],
    fondo=[
        ('Las capacidades', r'''<p>La <b>resistencia</b> te permite jugar mucho rato sin cansarte. La <b>fuerza</b>, empujar, trepar o lanzar; a tu edad se trabaja con tu propio peso (saltos, trepas, planchas), nunca con pesas pesadas. La <b>velocidad</b> es hacer un movimiento en el menor tiempo y reaccionar rápido. La <b>flexibilidad</b> se pierde con los años si no se trabaja.</p>'''),
        ('Tomarse el pulso', r'''<p>Coloca los dedos índice y corazón en la <b>muñeca</b> (lado del pulgar) o en el <b>cuello</b>, sin apretar. Cuenta los latidos durante <b>15 segundos</b> y multiplica por <b>4</b>: son tus <b>pulsaciones por minuto</b>.</p>
<p>En reposo el corazón late despacio; al correr se acelera para llevar más oxígeno a los músculos. Después del ejercicio, vuelve poco a poco a su ritmo.</p>'''),
        ('¿Cómo de intenso?', r'''<p>Hay un truco sin contar: la <b>prueba del habla</b>. Si puedes hablar cómodamente, el esfuerzo es suave o moderado; si te cuesta hablar, es intenso.</p>
<div class="box trap"><b>Cuidado</b> Si te mareas, notas dolor en el pecho o te falta mucho el aire, para y avisa al profesor.</div>'''),
    ],
    reel='e5p-t3-capacidades', sim=('pulso', 'Mis pulsaciones', 'Mueve los deslizadores con los latidos que cuentas en 15 segundos, en reposo y después de correr.'),
    ejemplos=[
        dict(t='Pulso', enun='Cuentas 22 latidos en 15 segundos. ¿Cuántas pulsaciones por minuto son?',
             sol='<p>22 × 4.</p><p class="sol-ok">88 pulsaciones por minuto.</p>'),
        dict(t='Capacidad', enun='¿Qué capacidad trabajas al mantener una plancha 20 segundos?',
             sol='<p>Sostienes tu peso con los brazos y el abdomen.</p><p class="sol-ok">Fuerza (del tronco y los brazos).</p>'),
        dict(t='Intensidad', enun='Tras correr, puedes cantar una canción sin problema. ¿Cómo ha sido el esfuerzo?',
             sol='<p>Prueba del habla.</p><p class="sol-ok">Suave: puedes subir un poco el ritmo.</p>'),
    ],
    test=[
        dict(q='Aguantar corriendo 12 minutos es…', o=[
            ('resistencia', True, 'Esfuerzo largo.'),
            ('velocidad', False, 'Es esfuerzo corto.'),
            ('flexibilidad', False, 'No.'),
            ('equilibrio', False, 'No.')]),
        dict(q='Para calcular las pulsaciones por minuto, cuento 15 s y…', o=[
            ('multiplico por 4', True, '15 × 4 = 60 segundos.'),
            ('divido entre 4', False, 'No.'),
            ('sumo 15', False, 'No.'),
            ('multiplico por 15', False, 'No.')]),
        dict(q='Al hacer ejercicio, el corazón…', o=[
            ('late más deprisa', True, 'Lleva más oxígeno.'),
            ('se para', False, 'No.'),
            ('late más despacio', False, 'Eso pasa en reposo.'),
            ('no cambia', False, 'Sí cambia.')]),
        dict(q='A tu edad, la fuerza se trabaja con…', o=[
            ('tu propio peso', True, 'Saltos, trepas, planchas.'),
            ('pesas muy pesadas', False, 'No es recomendable.'),
            ('suplementos', False, 'No hacen falta.'),
            ('nada', False, 'Sí se trabaja.')]),
    ],
    trucos=['Pulso: 15 segundos × 4.', 'Prueba del habla: si no puedes hablar, es intenso.'],
    errores=['Tomar el pulso con el pulgar (tiene su propio latido).', 'Apretar demasiado el cuello.', 'Pensar que la flexibilidad no importa.'],
    videos=[('gzIHU242R1M', 'Frecuencia cardiaca o pulsaciones', 'Enrique Perales')],
    mas=r'''<p>Tómate el pulso al despertar, después de subir escaleras y tras jugar en el recreo, y haz una gráfica. En ESO calcularás tus zonas de entrenamiento.</p>''',
)
