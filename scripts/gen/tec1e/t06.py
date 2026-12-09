from svgs import *
from ._fig import tabla


def figs():
    rows = [('Resistencia', 'limita la corriente', AC), ('LED', 'emite luz; tiene polaridad', C4), ('Diodo', 'deja pasar la corriente en un solo sentido', C3),
            ('LDR', 'su resistencia baja con la luz', C2), ('Termistor', 'su resistencia cambia con la temperatura', C5), ('Transistor', 'interruptor o amplificador controlado', C6)]
    f1 = tabla(rows, x2=110, size=12.5, label='Componentes electrónicos')
    b = ''
    xs = [('Negro', 0, '#111'), ('Marrón', 1, '#7c2d12'), ('Rojo', 2, '#dc2626'), ('Naranja', 3, '#ea580c'), ('Amarillo', 4, '#ca8a04'), ('Verde', 5, '#16a34a'), ('Azul', 6, '#2563eb'), ('Violeta', 7, '#7c3aed'), ('Gris', 8, '#6b7280'), ('Blanco', 9, '#e5e7eb')]
    for i, (n, v, c) in enumerate(xs):
        x = 14 + i * 40
        b += f'<rect x="{x}" y="10" width="32" height="26" rx="4" fill="{c}" stroke="{MU}"/>' + txt(x + 16, 52, str(v), FG, 13, 'middle', True) + txt(x + 16, 68, n, MU, 9.5, 'middle')
    b += f'<rect x="110" y="92" width="200" height="34" rx="14" fill="#e7d3a8" stroke="{MU}"/>' + line(60, 109, 110, 109, MU, 3) + line(310, 109, 360, 109, MU, 3)
    for x, c in [(140, '#ca8a04'), (165, '#7c3aed'), (190, '#7c2d12'), (270, '#b8860b')]:
        b += f'<rect x="{x}" y="92" width="11" height="34" fill="{c}"/>'
    b += txt(210, 146, 'amarillo-violeta-marrón = 4 7 × 10 = 470 Ω · oro ±5 %', FG, 11.5, 'middle', True)
    f2 = svg(420, 155, b, 'Código de colores de las resistencias')
    return [('Componentes', f1, 'Los sensores (LDR, termistor) convierten una magnitud física en una señal eléctrica.'),
            ('Código de colores', f2, 'Dos cifras, un multiplicador (número de ceros) y la tolerancia.')]


T = dict(
    n=6, id='electronica', titulo='Electrónica: componentes y sensores', bloque='Proceso de resolución de problemas', saberes=['A4', 'C2'],
    objetivo='Identificar los componentes electrónicos básicos y su función, leer el código de colores de las resistencias, calcular la resistencia de protección de un LED y montar circuitos con sensores.',
    flash=[
        'Resistencia: limita la corriente. Código de colores: 2 cifras + ceros + tolerancia.',
        'LED y diodo: solo conducen en un sentido (ánodo +, cátodo −).',
        'Resistencia del LED: R = (V fuente − V LED) / I.',
        'Sensores: LDR (luz), termistor (temperatura), pulsador, ultrasonidos.',
        'Transistor: con poca corriente en la base controla una mayor.',
    ],
    cero=[
        'La electrónica controla la electricidad con componentes pequeños.',
        'Está en el móvil, en los semáforos y en la lavadora.',
        'Con unos pocos componentes puedes hacer una luz que se enciende sola de noche.',
    ],
    fondo=[
        ('Componentes pasivos', r'''<p>La <b>resistencia</b> limita la corriente; su valor se lee con el <b>código de colores</b>: las dos primeras bandas son cifras, la tercera el número de ceros y la cuarta la tolerancia (oro ±5 %). Una resistencia marrón-negro-rojo vale 10 y dos ceros: 1000 Ω = 1 kΩ. El <b>condensador</b> almacena carga durante un tiempo; sirve para temporizar.</p>'''),
        ('Diodos, LED y transistores', r'''<p>El <b>diodo</b> solo deja pasar la corriente en un sentido. El <b>LED</b> es un diodo que emite luz; la pata larga es el ánodo (+). Siempre necesita una <b>resistencia de protección</b>: R = (V fuente − V LED) / I. El <b>transistor</b> funciona como un interruptor controlado: una pequeña corriente en la base permite el paso de otra mucho mayor entre colector y emisor; así, un sensor débil puede encender un motor.</p>'''),
        ('Sensores', r'''<p>Convierten una magnitud física en señal eléctrica: la <b>LDR</b> baja su resistencia con la luz; el <b>termistor NTC</b> la baja con el calor; el sensor de <b>ultrasonidos</b> mide distancias; el <b>pulsador</b> y el final de carrera detectan contacto. Unidos a un transistor o a una placa programable, permiten sistemas automáticos como una farola que se enciende al anochecer.</p>
<div class="box trap"><b>Cuidado</b> Un LED conectado al revés no se enciende; sin resistencia, se quema.</div>'''),
    ],
    reel='te1-t6-electronica', sim=('led', 'Resistencia para un LED', 'Elige el color del LED, la alimentación y la corriente: calcula la resistencia, el valor comercial y la potencia que disipa.'),
    ejemplos=[
        dict(t='Colores', enun='¿Cuánto vale una resistencia rojo-rojo-naranja-oro?',
             sol='<p>2, 2 y tres ceros: 22 000 Ω = 22 kΩ, ±5 %.</p><p class="sol-ok">22 kΩ.</p>'),
        dict(t='LED', enun='Un LED rojo (2 V, 20 mA) se alimenta con 5 V. ¿Qué resistencia necesita?',
             sol='<p>R = (5 − 2) / 0,020 = 150 Ω.</p><p class="sol-ok">150 Ω.</p>'),
        dict(t='Sensor', enun='Diseña la idea de una luz de jardín que se encienda sola al anochecer.',
             sol='<p>Una LDR detecta la falta de luz; junto con otra resistencia forma un divisor de tensión que activa un transistor, y este enciende el LED.</p><p class="sol-ok">LDR + transistor + LED.</p>'),
    ],
    test=[
        dict(q='Un diodo…', o=[
            ('deja pasar la corriente en un solo sentido', True, 'Por eso tiene polaridad.'),
            ('amplifica el sonido', False, 'No.'),
            ('almacena carga', False, 'Condensador.'),
            ('mide la luz', False, 'LDR.')]),
        dict(q='La resistencia de una LDR, cuando hay más luz…', o=[
            ('disminuye', True, 'Light Dependent Resistor.'),
            ('aumenta', False, 'Al revés.'),
            ('no cambia', False, 'No.'),
            ('se hace infinita', False, 'No.')]),
        dict(q='Marrón-negro-rojo vale…', o=[
            ('1 kΩ', True, '10 y dos ceros.'),
            ('102 Ω', False, 'La tercera banda son ceros.'),
            ('10 Ω', False, 'No.'),
            ('100 kΩ', False, 'No.')]),
        dict(q='El transistor se usa como…', o=[
            ('interruptor o amplificador', True, 'Controla una corriente mayor.'),
            ('pila', False, 'No.'),
            ('cable', False, 'No.'),
            ('sensor de luz', False, 'No.')]),
    ],
    trucos=['Pata larga del LED al +.', 'Tercera banda = número de ceros.', 'R del LED: (V − V_LED) / I.'],
    errores=['Montar un LED sin resistencia.', 'Leer la tercera banda como una cifra.', 'Olvidar pasar mA a A.'],
    videos=[('ZR8cn7SMcz8', 'Resistencias: código de colores', 'Elena Zubi')],
    mas=r'''<p>Monta en un simulador de circuitos en línea sin registro una LDR que encienda un LED cuando la tapes con la mano.</p>''',
)
