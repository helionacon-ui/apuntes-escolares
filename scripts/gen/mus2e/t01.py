from svgs import *
from ._fig import tabla


def figs():
    b = ''
    fuentes = [(0, 'umbral de audición'), (35, 'biblioteca'), (60, 'conversación'), (85, 'tráfico intenso'), (100, 'auriculares al máximo'), (120, 'umbral de dolor')]
    b += f'<rect x="30" y="20" width="24" height="240" rx="8" fill="{C6}" fill-opacity=".25"/><rect x="30" y="20" width="24" height="{240 - 85 / 130 * 240}" rx="8" fill="{C4}" fill-opacity=".35"/>'
    for v, t in fuentes:
        y = 260 - v / 130 * 240
        b += line(54, y, 74, y, FG, 1.4) + txt(80, y + 4, f'{v} dB · {t}', FG, 12, 'start', v in (85, 120))
    f1 = svg(330, 274, b, 'Escala de decibelios')
    rows = [('Altura', 'frecuencia (Hz): grave ↔ agudo · oído: 20-20 000 Hz', AC), ('Intensidad', 'amplitud, se mide en decibelios (dB)', C4), ('Duración', 'tiempo que dura la vibración', C2),
            ('Timbre', 'forma de onda, armónicos', C3), ('Riesgo', 'más de 85 dB de forma prolongada', C5), ('Prevención', 'volumen < 60 %, descansos, tapones', C6)]
    f2 = tabla(rows, x2=110, size=12, label='Cualidades del sonido y salud')
    return [('Decibelios', f1, 'La zona marrón, desde 85 dB, es la de riesgo. Cada 10 dB más, el sonido transporta diez veces más energía.'),
            ('Cualidades', f2, 'El sonido es una vibración que se propaga por un medio, como el aire.')]


T = dict(
    n=1, id='sonido', titulo='El sonido y la salud auditiva', bloque='Contextos y culturas', saberes=['C1'],
    objetivo='Relacionar las cualidades del sonido con sus magnitudes físicas, interpretar la escala de decibelios y adoptar hábitos de cuidado auditivo frente a la contaminación acústica.',
    flash=[
        'Sonido: vibración que se propaga por un medio (no en el vacío).',
        'Altura ↔ frecuencia (Hz); intensidad ↔ amplitud (dB).',
        'Oído humano: unos 20 a 20 000 Hz.',
        'Más de 85 dB durante mucho tiempo daña el oído.',
        'Dos fuentes iguales suman solo 3 dB.',
    ],
    cero=[
        'El sonido es aire que vibra y llega a nuestros oídos.',
        'Unos sonidos son graves y otros agudos; unos fuertes y otros débiles.',
        'El oído no se regenera: hay que cuidarlo.',
    ],
    fondo=[
        ('Física del sonido', r'''<p>Un cuerpo que vibra empuja el aire y crea ondas de presión. La <b>frecuencia</b> (vibraciones por segundo, Hz) determina la <b>altura</b>: el La de afinar vibra a 440 Hz. La <b>amplitud</b> determina la <b>intensidad</b>, que se mide en <b>decibelios</b>. El sonido viaja por el aire a unos 340 m/s; en el agua, más rápido; en el vacío no se propaga.</p>'''),
        ('La escala de decibelios', r'''<p>Es <b>logarítmica</b>: cada 10 dB, la intensidad se multiplica por 10. Por eso dos motos iguales no suenan el doble de fuerte, sino solo 3 dB más. A partir de unos <b>85 dB</b> la exposición prolongada puede causar daños; un concierto o unos auriculares al máximo superan los 100 dB, y entonces bastan pocos minutos.</p>'''),
        ('Cuidar el oído', r'''<p>Las células del oído interno no se regeneran: la pérdida auditiva es permanente y puede venir con <b>acúfenos</b> (pitidos). Consejos: auriculares por debajo del 60 % del volumen y no más de una hora seguida, alejarse de los altavoces, usar tapones en conciertos y respetar el descanso de los vecinos. El <b>ruido</b> urbano también es contaminación y afecta a la salud.</p>
<div class="box trap"><b>Cuidado</b> Si después de un concierto oyes pitidos o los sonidos parecen apagados, tu oído ha sufrido: dale descanso.</div>'''),
    ],
    reel='mu2-t1-sonido', sim=('decibelios', 'Decibelios y exposición', 'Elige una fuente de sonido y cuántas hay a la vez: calcula el nivel total y el tiempo de exposición diaria sin riesgo.'),
    ejemplos=[
        dict(t='Sumar', enun='Una moto produce 90 dB. ¿Cuánto producen dos iguales?',
             sol='<p>90 + 10·log₁₀(2) ≈ 93 dB.</p><p class="sol-ok">93 dB, no 180.</p>'),
        dict(t='Exposición', enun='Si 85 dB se toleran 8 h, ¿cuánto se toleran 94 dB?',
             sol='<p>94 − 85 = 9 dB = 3 veces 3 dB → 8 / 2 / 2 / 2 = 1 h.</p><p class="sol-ok">1 hora.</p>'),
        dict(t='Altura', enun='Una cuerda vibra a 220 Hz y otra a 440 Hz. ¿Qué relación hay entre sus sonidos?',
             sol='<p>La segunda es una octava más aguda (frecuencia doble): es la misma nota, La, más aguda.</p><p class="sol-ok">Octava.</p>'),
    ],
    test=[
        dict(q='La altura de un sonido depende de…', o=[
            ('la frecuencia', True, 'Hz.'),
            ('la amplitud', False, 'Eso la intensidad.'),
            ('el timbre', False, 'No.'),
            ('la duración', False, 'No.')]),
        dict(q='El sonido no se propaga en…', o=[
            ('el vacío', True, 'Necesita un medio.'),
            ('el agua', False, 'Sí se propaga.'),
            ('el aire', False, 'Sí.'),
            ('la madera', False, 'Sí.')]),
        dict(q='El nivel a partir del cual la exposición prolongada es peligrosa es…', o=[
            ('unos 85 dB', True, 'Criterio habitual.'),
            ('30 dB', False, 'Muy bajo.'),
            ('150 dB', False, 'Mucho antes hay riesgo.'),
            ('60 dB', False, 'Conversación.')]),
        dict(q='Dos fuentes iguales de 80 dB suman…', o=[
            ('83 dB', True, '+3 dB.'),
            ('160 dB', False, 'La escala es logarítmica.'),
            ('80 dB', False, 'Algo más.'),
            ('90 dB', False, 'Sería con 10 fuentes.')]),
    ],
    trucos=['Doble de fuentes = +3 dB.', 'Cada +3 dB, mitad de tiempo.', 'Auriculares al 60 %.'],
    errores=['Sumar decibelios directamente.', 'Confundir altura con volumen.', 'Pensar que el oído se recupera siempre.'],
    videos=[('vviXL9u_2V4', 'Cualidades del sonido explicadas paso a paso', 'Canal domisol - Música Fácil y Divertida')],
    mas=r'''<p>Con una aplicación de sonómetro sin registro, mide el ruido del patio, de la biblioteca y de una calle con tráfico de tu localidad y compáralos.</p>''',
)
