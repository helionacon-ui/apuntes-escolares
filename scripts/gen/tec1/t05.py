import math
from svgs import *
from ._fig import tabla


def rueda(cx, cy, z, m, c, rot=0):
    r = m * z / 2
    pts = []
    for k in range(z * 4):
        a = rot + 2 * math.pi * k / (z * 4)
        rr = r + m if k % 4 in (1, 2) else r - m
        pts.append(f'{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}')
    return (f'<polygon points="{" ".join(pts)}" fill="{c}" fill-opacity=".18" stroke="{c}" stroke-width="1.4"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r:.1f}" fill="none" stroke="{c}" stroke-width=".8" stroke-dasharray="3 3"/><circle cx="{cx}" cy="{cy}" r="4" fill="{c}"/>')


def engranes():
    m = 4
    z1, z2 = 12, 30
    r1, r2 = m * z1 / 2, m * z2 / 2
    cx1, cy = 140, 100
    cx2 = cx1 + r1 + r2
    b = arrow_defs() + rueda(cx1, cy, z1, m, C4) + rueda(cx2, cy, z2, m, AC, math.pi / z2)
    xl = cx1 - r1 - m - 8
    b += txt(xl, cy - 10, 'motriz', C4, 12, 'end', True) + txt(xl, cy + 6, 'z₁ = 12', C4, 12, 'end', True) + txt(xl, cy + 22, 'n₁ = 1500 rpm', C4, 11.5, 'end')
    b += txt(cx2, cy - r2 - 10, 'conducida z₂ = 30', AC, 12, 'middle', True) + txt(cx2, cy + r2 + 20, 'n₂ = 600 rpm', AC, 11.5)
    b += txt(cx2 + r2 + 14, cy - 6, 'i = z₁/z₂', FG, 12, 'start', True) + txt(cx2 + r2 + 14, cy + 12, '= 0,4', FG, 12, 'start')
    return svg(int(cx2 + r2 + 90), int(cy + r2 + 32), b, 'Pareja de engranajes')


def figs():
    rows = [('Palanca', 'F · BF = R · BR (tres géneros)', C2), ('Poleas y correa', 'n₁ · d₁ = n₂ · d₂ · ejes alejados', AC),
            ('Engranajes', 'n₁ · z₁ = n₂ · z₂ · sin deslizamiento', C4), ('Cadena y piñón', 'como engranajes, ejes alejados (bici)', C3),
            ('Tornillo sinfín', 'reduce mucho: una vuelta avanza 1 diente', C5), ('Tren compuesto', 'i = producto de las relaciones', C6)]
    return [('Engranajes', engranes(), 'La rueda pequeña da más vueltas: 1500 · 12 = 600 · 30. Una reducción de velocidad aumenta el par en la misma proporción (menos las pérdidas).'),
            ('Mecanismos de transmisión', tabla(rows, x2=150, size=12, label='Mecanismos de transmisión'), 'Todos cumplen la misma idea: lo que se gana en par se pierde en velocidad.')]


T = dict(
    n=5, id='transmision', titulo='Mecanismos de transmisión de movimiento', bloque='Sistemas mecánicos', saberes=['C1'],
    objetivo='Analizar palancas, poleas, engranajes, cadenas y trenes de mecanismos; calcular relaciones de transmisión, velocidades, pares y potencias, y escoger el mecanismo adecuado según la distancia entre ejes, la reducción necesaria y el rendimiento.',
    flash=[
        'Ley de la palanca: F · BF = R · BR.',
        'Relación de transmisión i = n₂ / n₁ = d₁ / d₂ = z₁ / z₂ (motriz / conducida).',
        'Tren compuesto: i = (z₁ · z₃ · …) / (z₂ · z₄ · …) = producto de las relaciones de cada pareja.',
        'Potencia P = M · ω, con ω = 2π n / 60 (n en rpm, ω en rad/s).',
        'Rendimiento η = P útil / P absorbida; en una reducción M₂ = M₁ · (n₁ / n₂) · η.',
    ],
    cero=[
        'Un mecanismo lleva el movimiento de un motor hasta donde hace falta.',
        'Si una rueda pequeña mueve una grande, la grande gira más despacio pero con más fuerza.',
        'Las bicicletas, los relojes y las lavadoras están llenos de estos mecanismos.',
    ],
    fondo=[
        ('Palancas', r'''<p>Una palanca es una barra que gira sobre un punto de apoyo (fulcro). Equilibrio: <b>F · BF = R · BR</b>, donde BF y BR son las distancias del apoyo a la fuerza y a la resistencia. <b>Primer género</b>: apoyo en medio (balancín, tijeras). <b>Segundo género</b>: resistencia en medio (carretilla, cascanueces): siempre ahorra fuerza. <b>Tercer género</b>: fuerza en medio (pinzas, caña de pescar, el antebrazo): pierde fuerza pero gana recorrido y rapidez.</p>'''),
        ('Poleas, correas y engranajes', r'''<p>Dos poleas unidas por una correa giran en el mismo sentido y cumplen <b>n₁ · d₁ = n₂ · d₂</b> (la correa avanza lo mismo en las dos). Permiten ejes alejados y absorben golpes, pero pueden deslizar. Los <b>engranajes</b> transmiten por contacto de dientes, sin deslizamiento: <b>n₁ · z₁ = n₂ · z₂</b>; dos ruedas en contacto giran en sentidos opuestos, y para que engranen deben tener el mismo <b>módulo</b> (m = d / z). Si la distancia entre ejes es grande se usan <b>cadena y piñones</b> (bicicleta, moto). El <b>tornillo sinfín</b> con rueda dentada consigue reducciones enormes (una vuelta del tornillo avanza un diente) y suele ser irreversible.</p>'''),
        ('Relación de transmisión y trenes', r'''<p>La <b>relación de transmisión</b> es i = n₂ / n₁ (conducida entre motriz). Si i &lt; 1 el mecanismo es <b>reductor</b> (baja la velocidad y sube el par); si i &gt; 1, <b>multiplicador</b>. Cuando una sola pareja no basta se monta un <b>tren compuesto</b>: en un mismo eje van solidarias una rueda conducida de una pareja y la motriz de la siguiente. La relación total es el <b>producto</b> de las relaciones parciales: i = (z₁ · z₃) / (z₂ · z₄). Las cajas de cambios de los coches y los reductores de los motores eléctricos son trenes de engranajes.</p>
<div class="box trap"><b>Cuidado</b> En un tren compuesto las ruedas que van en el mismo eje giran a la misma velocidad; no se aplica la fórmula entre ellas.</div>'''),
        ('Par, potencia y rendimiento', r'''<p>El <b>par</b> o momento (M, en N·m) es lo que hace girar un eje; la <b>potencia</b> es P = M · ω, con ω = 2π n / 60. Un mecanismo ideal conserva la potencia: si reduce la velocidad a la mitad, duplica el par. En la realidad hay rozamientos y la potencia útil es menor: <b>η = P útil / P absorbida</b> (una pareja de engranajes rectos ronda el 95-98 %; un sinfín puede bajar del 50 %). En un tren, el rendimiento total es el producto de los rendimientos. Así se elige el reductor de un motor: el motor gira rápido con poco par y la máquina necesita girar despacio con mucho par.</p>'''),
    ],
    reel='tec1-t5-transmision', sim=('transmision', 'Tren de engranajes', 'Ajusta los dientes de las ruedas, la velocidad y la potencia del motor: obtén la relación de transmisión, la velocidad de salida y el par.'),
    ejemplos=[
        dict(t='Pareja de engranajes', enun=r'''<p>Un motor gira a 1500 rpm con un piñón de 12 dientes que engrana con una rueda de 30. ¿Velocidad de salida y relación de transmisión?</p>''',
             sol=r'''<p>n₂ = n₁ · z₁ / z₂ = 1500 · 12 / 30 = <b>600 rpm</b>. i = 12 / 30 = <b>0,4</b>: reductor. La rueda de salida gira en sentido contrario.</p>'''),
        dict(t='Tren compuesto', enun=r'''<p>Tren: z₁ = 10 (motriz, 1200 rpm) con z₂ = 40; en el eje de z₂ va z₃ = 12, que engrana con z₄ = 36. Calcula la relación total y la velocidad final.</p>''',
             sol=r'''<p>i = (10 · 12) / (40 · 36) = 120 / 1440 = <b>1/12</b>. n₄ = 1200 / 12 = <b>100 rpm</b>. Comprobación por pasos: n₂ = n₃ = 300 rpm; n₄ = 300 · 12 / 36 = 100 rpm.</p>'''),
        dict(t='Par de salida', enun=r'''<p>Un motor de 0,75 kW a 1440 rpm acciona un reductor de i = 1/20 con rendimiento 0,85. Calcula el par del motor y el par a la salida.</p>''',
             sol=r'''<p>ω₁ = 2π · 1440 / 60 = 150,8 rad/s. M₁ = 750 / 150,8 = <b>4,97 N·m</b>. n₂ = 72 rpm; ω₂ = 7,54 rad/s. P útil = 0,85 · 750 = 637,5 W. M₂ = 637,5 / 7,54 = <b>84,5 N·m</b> (es 4,97 · 20 · 0,85).</p>'''),
    ],
    test=[
        dict(q='Una polea de 10 cm mueve otra de 30 cm. La conducida gira…', o=[
            ('Tres veces más despacio', True, 'n₂ = n₁ · 10 / 30.'),
            ('Tres veces más rápido', False, 'Al revés.'),
            ('Igual de rápido', False, 'Solo si fueran iguales.'),
            ('En sentido contrario', False, 'Con correa abierta, en el mismo sentido.')]),
        dict(q='La carretilla es una palanca de…', o=[
            ('Segundo género', True, 'La carga va entre la rueda (apoyo) y las manos.'),
            ('Primer género', False, 'El apoyo estaría en medio.'),
            ('Tercer género', False, 'La fuerza estaría en medio.'),
            ('Ningún género', False, 'Sí es una palanca.')]),
        dict(q='Si un reductor ideal divide la velocidad entre 5, el par…', o=[
            ('Se multiplica por 5', True, 'P = M · ω se conserva.'),
            ('Se divide entre 5', False, 'Al revés.'),
            ('No cambia', False, 'Cambia.'),
            ('Se multiplica por 25', False, 'No.')]),
        dict(q='Para que dos ruedas dentadas engranen deben tener igual…', o=[
            ('Módulo', True, 'Mismo tamaño de diente.'),
            ('Número de dientes', False, 'No hace falta.'),
            ('Diámetro', False, 'No.'),
            ('Velocidad', False, 'Giran a velocidades distintas.')]),
    ],
    trucos=['Comprueba que n · z es igual en las dos ruedas de cada pareja.', 'Pasa las rpm a rad/s multiplicando por 2π/60 antes de usar P = M · ω.', 'Cuenta los ejes para saber el sentido de giro: cada contacto exterior lo invierte.'],
    errores=['Aplicar la fórmula entre dos ruedas que van en el mismo eje.', 'Escribir la relación al revés (motriz/conducida en velocidades).', 'Usar rpm directamente en P = M · ω.'],
    videos=[('fIh9vtqpMy4', 'Tren de engranajes: ejercicio resuelto de relación de transmisión', 'CursoTutorial')],
    mas=r'''<p>Coge una bicicleta con cambios y cuenta los dientes de los platos y de los piñones. Calcula la relación de la marcha más corta y de la más larga, y cuántos metros avanzas por pedalada (multiplica por el perímetro de la rueda).</p>''',
)
