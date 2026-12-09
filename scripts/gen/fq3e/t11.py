from svgs import *
from ._fig import tabla


def figs():
    cx, cy, R = 130, 120, 80
    b = f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{MU}" stroke-dasharray="4 4"/>'
    x, y = cx + R * 0.707, cy - R * 0.707
    b += line(cx, cy, x, y, MU, 1) + f'<circle cx="{x}" cy="{y}" r="7" fill="{AC}"/>'
    b += line(x, y, x + 45, y + 45, C2, 3) + line(x, y, x - 32, y + 32, C4, 3)
    b += txt(x + 50, y + 55, 'v tangente', C2, 12, 'start', True) + txt(x - 40, y + 50, 'a hacia el centro', C4, 12, 'end', True) + txt(cx + 30, cy + 8, 'r', MU, 13, 'middle', True)
    b += txt(260, 40, 'v = ω · r', FG, 13, 'start', True) + txt(260, 64, 'ω = 2π / T', FG, 13, 'start', True) + txt(260, 88, 'a = v² / r', FG, 13, 'start', True)
    f1 = svg(400, 215, b, 'Movimiento circular uniforme')
    rows = [('Ley de gravitación', 'F = G·M·m / d²', AC), ('G', '6,67 · 10⁻¹¹ N·m²/kg²', MU), ('Peso', 'P = m·g (g = 9,8 m/s² en la Tierra)', C4),
            ('Caída libre', 'MRUA con a = g; no depende de la masa', C2), ('Órbitas', 'la gravedad hace de fuerza centrípeta', C6)]
    f2 = tabla(rows, x2=150, size=12.5, label='Gravitación y caída libre')
    return [('MCU', f1, 'Aunque la rapidez sea constante, hay aceleración porque cambia la dirección.'),
            ('Gravitación', f2, 'La misma fuerza hace caer una manzana y mantiene a la Luna en órbita.')]


T = dict(
    n=11, id='circular-gravitacion', titulo='Caída libre, movimiento circular y gravitación', bloque='La interacción', saberes=['D1', 'D3'],
    objetivo='Resolver problemas de caída libre y de movimiento circular uniforme, y aplicar la ley de gravitación universal para explicar el peso, la caída de los cuerpos y el movimiento de satélites y planetas.',
    flash=[
        'Caída libre: MRUA con a = g ≈ 9,8 m/s², igual para todos los cuerpos (sin aire).',
        'MCU: periodo T, frecuencia f = 1/T, ω = 2π/T, v = ω·r.',
        'Aceleración centrípeta a = v²/r: cambia la dirección de la velocidad.',
        'Gravitación: F = G·M·m/d²; disminuye con el cuadrado de la distancia.',
        'Peso P = m·g; la masa no cambia, el peso sí (en la Luna g ≈ 1,6 m/s²).',
    ],
    cero=[
        'Todo cae con la misma aceleración si no hay aire.',
        'Una noria gira con movimiento circular.',
        'La gravedad atrae a todos los cuerpos con masa.',
    ],
    fondo=[
        ('Caída libre', r'''<p>Galileo mostró que, sin rozamiento del aire, todos los cuerpos caen con la misma aceleración, <b>g ≈ 9,8 m/s²</b>. Se resuelve como un MRUA: v = g·t y h = ½·g·t² (desde el reposo). Si lanzamos hacia arriba, la velocidad disminuye 9,8 m/s cada segundo hasta pararse.</p>'''),
        ('Movimiento circular uniforme', r'''<p>Un cuerpo describe una circunferencia con rapidez constante. Su <b>periodo</b> T es el tiempo de una vuelta; la <b>frecuencia</b> f, las vueltas por segundo (Hz). La <b>velocidad angular</b> ω = 2π/T (rad/s) y la lineal v = ω·r. Aunque la rapidez no cambie, la dirección sí: hay una <b>aceleración centrípeta</b> a = v²/r dirigida al centro. Las aspas de un aerogenerador o un tambor de lavadora son ejemplos.</p>'''),
        ('Gravitación universal', r'''<p>Newton (1687) propuso que dos masas se atraen con una fuerza F = G·M·m/d². Esa fuerza explica el <b>peso</b> (P = m·g) y las órbitas: la Luna «cae» continuamente hacia la Tierra mientras avanza, y la gravedad actúa como fuerza centrípeta. Al duplicar la distancia, la fuerza se divide entre cuatro.</p>
<div class="box trap"><b>Cuidado</b> Masa (kg) y peso (N) no son lo mismo: en la Luna tu masa es igual y tu peso, unas seis veces menor.</div>'''),
    ],
    reel='fq3-t11-circular', sim=('mcu', 'Movimiento circular', 'Cambia el radio y las vueltas por minuto: verás el periodo, la frecuencia, la velocidad angular, la lineal y la aceleración centrípeta.'),
    ejemplos=[
        dict(t='Caída libre', enun='Una piedra cae desde un puente de 20 m. ¿Cuánto tarda y con qué velocidad llega? (g = 10 m/s²)',
             sol='<p>20 = ½ · 10 · t² → t = 2 s; v = 10 · 2 = 20 m/s.</p><p class="sol-ok">2 s y 20 m/s.</p>'),
        dict(t='MCU', enun='Una rueda de 0,3 m de radio gira a 120 rpm. Calcula ω y v.',
             sol='<p>f = 2 Hz; ω = 2π · 2 ≈ 12,6 rad/s; v = 12,6 · 0,3 ≈ 3,8 m/s.</p><p class="sol-ok">12,6 rad/s y 3,8 m/s.</p>'),
        dict(t='Peso', enun='¿Cuánto pesa en la Tierra y en la Luna una persona de 60 kg?',
             sol='<p>Tierra: 60 · 9,8 = 588 N. Luna: 60 · 1,6 = 96 N. La masa sigue siendo 60 kg.</p><p class="sol-ok">588 N y 96 N.</p>'),
    ],
    test=[
        dict(q='Sin aire, una pluma y un martillo…', o=[
            ('caen a la vez', True, 'Misma aceleración g.'),
            ('cae antes el martillo', False, 'Solo con aire.'),
            ('cae antes la pluma', False, 'No.'),
            ('no caen', False, 'No.')]),
        dict(q='En un MCU, la aceleración centrípeta apunta…', o=[
            ('hacia el centro', True, 'Cambia la dirección.'),
            ('hacia fuera', False, 'No.'),
            ('en la dirección de v', False, 'No, es perpendicular.'),
            ('no existe', False, 'Sí existe.')]),
        dict(q='Si la distancia entre dos masas se duplica, la fuerza gravitatoria…', o=[
            ('se divide entre 4', True, 'Inversa del cuadrado.'),
            ('se divide entre 2', False, 'No.'),
            ('se duplica', False, 'No.'),
            ('no cambia', False, 'No.')]),
        dict(q='El peso se mide en…', o=[
            ('newtons', True, 'Es una fuerza.'),
            ('kilogramos', False, 'Eso es la masa.'),
            ('m/s²', False, 'Aceleración.'),
            ('julios', False, 'Energía.')]),
    ],
    trucos=['rpm ÷ 60 = Hz.', 'Caída libre = MRUA con a = g.', 'Distancia al doble → fuerza a la cuarta parte.'],
    errores=['Decir que en el MCU no hay aceleración.', 'Confundir masa y peso.', 'Pensar que los objetos pesados caen antes en el vacío.'],
    videos=[('76inHue_K2E', 'Repaso de MCU (3.º ESO)', 'PAquímiCOs')],
    mas=r'''<p>Busca cuánto tarda la Estación Espacial Internacional en dar una vuelta a la Tierra y calcula su velocidad aproximada (radio de la órbita unos 6 770 km).</p>''',
)
