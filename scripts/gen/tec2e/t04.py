from svgs import *
from ._fig import tabla


def figs():
    b = ''
    b += f'<circle cx="90" cy="90" r="36" fill="{AC}" fill-opacity=".15" stroke="{AC}" stroke-width="2"/><circle cx="196" cy="90" r="70" fill="{C2}" fill-opacity=".15" stroke="{C2}" stroke-width="2"/>'
    b += f'<circle cx="90" cy="90" r="4" fill="{FG}"/><circle cx="196" cy="90" r="4" fill="{FG}"/>'
    b += txt(90, 145, 'z₁ = 12 (motriz)', AC, 12, 'middle', True) + txt(196, 178, 'z₂ = 24 (conducida)', C2, 12, 'middle', True)
    b += txt(330, 60, 'i = z₁ / z₂', FG, 14, 'middle', True) + txt(330, 84, '= 12 / 24 = 0,5', FG, 12.5, 'middle') + txt(330, 108, 'n₂ = n₁ · i', FG, 12.5, 'middle') + txt(330, 128, 'reductor: gira más lento', MU, 11.5, 'middle')
    f1 = svg(410, 190, b, 'Engranajes: relación de transmisión')
    rows = [('Palanca', 'F · BF = R · BR', AC), ('Poleas y correa', 'n₁ · d₁ = n₂ · d₂', C2), ('Engranajes', 'n₁ · z₁ = n₂ · z₂', C3),
            ('Piñón-cremallera', 'giro → movimiento lineal', C4), ('Biela-manivela', 'giro ↔ vaivén', C5), ('Leva', 'giro → subida y bajada', C6)]
    f2 = tabla(rows, x2=140, size=12.5, label='Mecanismos y sus fórmulas')
    return [('Engranajes', f1, 'Si la rueda motriz es la pequeña, la salida gira más despacio pero con más fuerza.'),
            ('Mecanismos', f2, 'Unos transmiten el giro; otros lo transforman en otro tipo de movimiento.')]


T = dict(
    n=4, id='mecanismos', titulo='Máquinas y mecanismos', bloque='Proceso de resolución de problemas', saberes=['A3'],
    objetivo='Aplicar la ley de la palanca, calcular la relación de transmisión de poleas y engranajes, y reconocer mecanismos que transforman el movimiento en objetos cotidianos.',
    flash=[
        'Palanca: F · BF = R · BR (fuerza por su brazo = resistencia por la suya).',
        'Poleas: n₁ · d₁ = n₂ · d₂. Engranajes: n₁ · z₁ = n₂ · z₂.',
        'Relación de transmisión i = n₂ / n₁: menor que 1, reductor; mayor que 1, multiplicador.',
        'Dos engranajes en contacto giran en sentidos contrarios.',
        'Transforman el movimiento: piñón-cremallera, biela-manivela, leva, tornillo-tuerca.',
    ],
    cero=[
        'Las máquinas nos ayudan a hacer fuerza o a mover cosas más rápido.',
        'Una bicicleta, un abrelatas o una grúa están llenos de mecanismos.',
        'Con unas pocas fórmulas sabes cuánto gira cada pieza.',
    ],
    fondo=[
        ('La palanca', r'''<p>Una barra que gira sobre un punto de apoyo (fulcro). Se cumple <b>F · BF = R · BR</b>. Si el brazo de la fuerza es más largo, se necesita menos fuerza: por eso una carretilla o un cascanueces nos facilitan el trabajo. Según dónde estén el apoyo, la fuerza y la resistencia, hay palancas de 1.º, 2.º y 3.er grado (tijeras, carretilla, pinzas).</p>'''),
        ('Transmitir el giro', r'''<p>Con <b>poleas y correa</b>: n₁ · d₁ = n₂ · d₂ (velocidad por diámetro). Con <b>engranajes</b>: n₁ · z₁ = n₂ · z₂ (z = número de dientes). La <b>relación de transmisión</b> i = n₂ / n₁ = z₁ / z₂. Si i &lt; 1, el sistema es <b>reductor</b>: gira más lento pero con más fuerza (como el plato pequeño de la bici para subir la cuesta de la muralla). Si i &gt; 1, <b>multiplicador</b>.</p>'''),
        ('Transformar el movimiento', r'''<p>El <b>piñón-cremallera</b> convierte un giro en movimiento lineal (puertas correderas). La <b>biela-manivela</b> convierte giro en vaivén y al revés (motor de coche). La <b>leva</b> convierte giro en subida y bajada (cajas de música, motores). El <b>tornillo-tuerca</b> convierte giro en avance lento con mucha fuerza (gato del coche).</p>
<div class="box trap"><b>Cuidado</b> En una cadena de engranajes, las ruedas intermedias que comparten eje giran a la misma velocidad.</div>'''),
    ],
    reel='te2-t4-mecanismos', sim=('transmision', 'Tren de engranajes', 'Cambia los dientes de cada rueda y la velocidad del motor: verás la relación de transmisión, la velocidad de salida y el sentido de giro.'),
    ejemplos=[
        dict(t='Palanca', enun='Con una barra, BF = 1,2 m y BR = 0,3 m. ¿Qué fuerza levanta una piedra de 400 N?',
             sol='<p>F · 1,2 = 400 · 0,3 → F = 120 / 1,2 = 100 N.</p><p class="sol-ok">100 N.</p>'),
        dict(t='Poleas', enun='Un motor a 1500 rpm tiene una polea de 4 cm unida a otra de 12 cm. ¿A cuánto gira la segunda?',
             sol='<p>1500 · 4 = n₂ · 12 → n₂ = 500 rpm. Reductor (i = 1/3).</p><p class="sol-ok">500 rpm.</p>'),
        dict(t='Engranajes', enun='z₁ = 15, z₂ = 45, n₁ = 900 rpm. Calcula n₂ e i.',
             sol='<p>n₂ = 900 · 15 / 45 = 300 rpm. i = 15/45 = 1/3.</p><p class="sol-ok">300 rpm, reductor.</p>'),
    ],
    test=[
        dict(q='En una palanca, si alargas el brazo de la fuerza…', o=[
            ('necesitas menos fuerza', True, 'F · BF = R · BR.'),
            ('necesitas más fuerza', False, 'Al revés.'),
            ('no cambia nada', False, 'Sí cambia.'),
            ('se rompe', False, 'No.')]),
        dict(q='Un sistema con i = 0,25 es…', o=[
            ('reductor', True, 'Gira a la cuarta parte.'),
            ('multiplicador', False, 'i > 1.'),
            ('de transformación', False, 'No.'),
            ('neutro', False, 'No.')]),
        dict(q='Dos engranajes engranados giran…', o=[
            ('en sentidos contrarios', True, 'Siempre.'),
            ('en el mismo sentido', False, 'Eso pasa con poleas y correa.'),
            ('a la misma velocidad siempre', False, 'Depende de los dientes.'),
            ('sin girar', False, 'No.')]),
        dict(q='El piñón-cremallera transforma…', o=[
            ('giro en movimiento lineal', True, 'Puertas correderas.'),
            ('lineal en calor', False, 'No.'),
            ('vaivén en luz', False, 'No.'),
            ('giro en giro', False, 'Eso es transmitir.')]),
    ],
    trucos=['Velocidad × tamaño = constante.', 'Pequeña mueve a grande: reductor.', 'Engranajes: sentido contrario.'],
    errores=['Poner los dientes al revés en la fórmula.', 'Olvidar que comparten eje en trenes compuestos.', 'Confundir transmitir con transformar.'],
    videos=[('fIh9vtqpMy4', 'Tren de engranajes: ejercicio resuelto de relación de transmisión', 'CursoTutorial')],
    mas=r'''<p>Cuenta los dientes de los platos y piñones de una bicicleta y calcula cuántas vueltas da la rueda por cada pedalada con cada combinación.</p>''',
)
