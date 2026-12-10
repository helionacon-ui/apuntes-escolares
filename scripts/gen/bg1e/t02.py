from svgs import *
from ._fig import tabla


def figs():
    b = f'<circle cx="30" cy="80" r="26" fill="{C4}" opacity=".85"/>' + txt(30, 125, 'Sol', C4, 12, 'middle', True)
    pl = [('Mercurio', 0.39, 3), ('Venus', 0.72, 5), ('Tierra', 1.0, 5), ('Marte', 1.52, 4), ('Júpiter', 5.2, 12), ('Saturno', 9.5, 10), ('Urano', 19.2, 7), ('Neptuno', 30.1, 7)]
    import math
    for i, (n, d, r) in enumerate(pl):
        x = 70 + 460 * math.log10(1 + d * 3) / math.log10(1 + 30.1 * 3)
        c = [MU, C3, AC, C4, C2, C5, C6, AC][i]
        b += f'<circle cx="{x:.0f}" cy="80" r="{r}" fill="{c}"/>' + txt(x, 112 + (i % 2) * 16, n, FG, 11.5, 'middle')
    b += txt(270, 160, 'Distancias en escala logarítmica (si fuera real, Neptuno estaría 77 veces más lejos que Mercurio)', MU, 11, 'middle')
    f1 = svg(540, 172, b, 'El Sistema Solar')
    rows = [('Rotación', 'gira sobre su eje en 24 h → día y noche', AC), ('Traslación', 'vuelta al Sol en 365 días y 6 h → años bisiestos', C2), ('Eje inclinado', '23,5° + traslación → estaciones', C3),
            ('La Luna', 'satélite; sus fases duran unos 29,5 días', C4), ('Eclipses', 'solar: la Luna tapa el Sol · lunar: la Tierra hace sombra a la Luna', C5)]
    f2 = tabla(rows, x2=120, size=12, label='Movimientos de la Tierra')
    return [('Nuestro vecindario', f1, 'Cuatro planetas rocosos interiores y cuatro gigantes exteriores.'),
            ('Movimientos', f2, 'Las estaciones no se deben a la distancia al Sol, sino a la inclinación del eje.')]


T = dict(
    n=2, id='universo', titulo='La Tierra en el universo', bloque='Geología', saberes=['B1'],
    objetivo='Describir los componentes del universo y del Sistema Solar, explicar los movimientos de la Tierra y la Luna y sus consecuencias (día y noche, estaciones, fases y eclipses) y valorar por qué la Tierra permite la vida.',
    flash=[
        'Universo → galaxias → Vía Láctea → Sistema Solar.',
        'Ocho planetas: Mercurio, Venus, Tierra, Marte, Júpiter, Saturno, Urano, Neptuno.',
        'Rotación (24 h): día y noche. Traslación (365 días): año.',
        'Las estaciones se deben a la inclinación del eje (23,5°).',
        'Fases lunares y eclipses: posiciones de Sol, Tierra y Luna.',
    ],
    cero=[
        'La Tierra es un planeta pequeño de una estrella mediana.',
        'Lo que vemos en el cielo se mueve por los movimientos de la Tierra.',
        'Desde la sierra, lejos de las luces, se ve la Vía Láctea.',
    ],
    fondo=[
        ('El universo', r'''<p>El <b>universo</b> contiene miles de millones de <b>galaxias</b>, enormes agrupaciones de estrellas, gas y polvo. La nuestra es la <b>Vía Láctea</b>, una galaxia espiral. Las distancias se miden en <b>años luz</b> (lo que recorre la luz en un año, unos 9,5 billones de km). La estrella más cercana después del Sol está a algo más de 4 años luz.</p>'''),
        ('El Sistema Solar', r'''<p>Formado por el <b>Sol</b> y todo lo que gira a su alrededor: ocho <b>planetas</b> (los cuatro interiores, rocosos; los cuatro exteriores, gigantes gaseosos o helados), <b>planetas enanos</b> como Plutón, <b>satélites</b>, <b>asteroides</b> (sobre todo entre Marte y Júpiter) y <b>cometas</b>. La distancia media Tierra-Sol, unos 150 millones de km, se llama <b>unidad astronómica</b> (UA).</p>'''),
        ('Movimientos y vida', r'''<p><b>Rotación</b>: la Tierra gira sobre su eje en unas 24 horas, de oeste a este: día y noche. <b>Traslación</b>: da una vuelta al Sol en 365 días y unas 6 horas (cada cuatro años, un bisiesto). Como el eje está inclinado 23,5°, a lo largo del año los rayos llegan más o menos inclinados: <b>estaciones</b>. La Tierra tiene vida gracias a su distancia al Sol, al agua líquida, a la atmósfera y al campo magnético.</p>
<div class="box trap"><b>Cuidado</b> En verano (en el hemisferio norte) la Tierra no está más cerca del Sol: de hecho, está algo más cerca a principios de enero.</div>'''),
    ],
    reel='bg1e-t2-universo', sim=('planetas', 'Viaje por el Sistema Solar', 'Elige un planeta: verás su distancia al Sol, cuánto tarda la luz en llegar y cuánto dura su año.'),
    ejemplos=[
        dict(t='Luz', enun='La luz viaja a 300 000 km/s. ¿Cuánto tarda en llegar del Sol a la Tierra (150 millones de km)?',
             sol=r'<p>\(t=150\,000\,000/300\,000=500\) s.</p><p class="sol-ok">Unos 500 s, algo más de 8 minutos.</p>'),
        dict(t='Bisiesto', enun='¿Por qué hay años bisiestos?',
             sol='<p>La traslación no dura 365 días exactos.</p><p class="sol-ok">Porque sobran unas 6 horas cada año; cada cuatro años suman un día, el 29 de febrero.</p>'),
        dict(t='Eclipse', enun='¿Qué posición tienen Sol, Tierra y Luna en un eclipse de Luna?',
             sol='<p>La sombra la hace la Tierra.</p><p class="sol-ok">Alineados con la Tierra en medio: la Luna entra en la sombra de la Tierra (siempre en luna llena).</p>'),
    ],
    test=[
        dict(q='El día y la noche se deben a…', o=[
            ('la rotación', True, 'Gira sobre su eje.'),
            ('la traslación', False, 'Da el año.'),
            ('la Luna', False, 'No.'),
            ('la distancia al Sol', False, 'No.')]),
        dict(q='Las estaciones se producen por…', o=[
            ('la inclinación del eje terrestre', True, '23,5°.'),
            ('la cercanía al Sol en verano', False, 'Error frecuente.'),
            ('las fases de la Luna', False, 'No.'),
            ('el viento', False, 'No.')]),
        dict(q='¿Cuál es un planeta gigante gaseoso?', o=[
            ('Júpiter', True, 'El mayor.'),
            ('Marte', False, 'Rocoso.'),
            ('Venus', False, 'Rocoso.'),
            ('Mercurio', False, 'Rocoso.')]),
        dict(q='Un año luz es…', o=[
            ('una distancia', True, 'Lo que recorre la luz en un año.'),
            ('un tiempo', False, 'Aunque lleve «año».'),
            ('una velocidad', False, 'No.'),
            ('una galaxia', False, 'No.')]),
    ],
    trucos=['Rotación = día; traslación = año.', 'Mi Vieja Tía María Jamás Supo Usar Nada: orden de los planetas.', 'Año luz = distancia.'],
    errores=['Pensar que en verano estamos más cerca del Sol.', 'Llamar planeta a Plutón (es planeta enano).', 'Creer que el año luz mide tiempo.'],
    videos=[('l80lA4CCcIk', 'El sistema solar y los planetas (1.º ESO)', 'Aprende con Juan')],
    mas=r'''<p>Construye un modelo a escala del Sistema Solar en el patio: si el Sol es una pelota de 20 cm, la Tierra sería una cabeza de alfiler a 21 m. Calcula dónde irían Marte y Júpiter.</p>''',
)
