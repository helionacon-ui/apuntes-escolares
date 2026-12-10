from svgs import *
from ._fig import tabla


def figs():
    b = ''
    cx, cy, r = 150, 110, 90
    b += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{C3}" opacity=".12" stroke="{C3}" stroke-width="2"/>'
    for la in (-60, -30, 0, 30, 60):
        import math
        y = cy - r * math.sin(math.radians(la)); w = r * math.cos(math.radians(la))
        b += f'<ellipse cx="{cx}" cy="{y:.1f}" rx="{w:.1f}" ry="{w * .15:.1f}" fill="none" stroke="{AC if la == 0 else MU}" stroke-width="{2 if la == 0 else 1}"/>'
    b += f'<ellipse cx="{cx}" cy="{cy}" rx="18" ry="{r}" fill="none" stroke="{C4}" stroke-width="2"/>'
    b += txt(cx + r + 8, cy + 4, 'Ecuador (0°)', AC, 12.5, 'start', True) + txt(cx, cy - r - 8, 'meridiano de Greenwich (0°)', C4, 12.5, 'middle', True)
    b += txt(320, 70, 'Latitud: 0° a 90° N o S', FG, 13, 'start') + txt(320, 95, 'Longitud: 0° a 180° E u O', FG, 13, 'start') + txt(320, 135, 'Murcia ≈ 38° N, 1° O', C2, 13, 'start', True)
    f1 = svg(540, 220, b, 'Paralelos y meridianos')
    rows = [('Escala 1:50 000', '1 cm del mapa = 500 m reales', AC), ('Escala grande', 'mucho detalle, poco territorio: planos', C2), ('Escala pequeña', 'poco detalle, mucho territorio: mapamundi', C3),
            ('Mapa físico', 'relieve, ríos, costas', C4), ('Mapa político', 'países, provincias, capitales', C5), ('SIG y GPS', 'mapas digitales y localización por satélite', C6)]
    f2 = tabla(rows, x2=135, size=12.5, label='Mapas y escalas')
    return [('Coordenadas', f1, 'Cada punto de la Tierra tiene una latitud y una longitud únicas.'),
            ('Mapas', f2, 'La escala dice cuántas veces se ha reducido la realidad.')]


T = dict(
    n=1, id='mapas', titulo='La Tierra y su representación', bloque='Medio físico', saberes=['A2', 'A1'],
    objetivo='Localizar lugares con coordenadas geográficas, calcular distancias reales con la escala, distinguir tipos de mapas y proyecciones y usar herramientas digitales de información geográfica.',
    flash=[
        'Paralelos: círculos paralelos al Ecuador → latitud (N/S).',
        'Meridianos: de polo a polo; Greenwich = 0° → longitud (E/O).',
        'Escala 1:100 000 → 1 cm = 1 km.',
        'Mapas físicos, políticos y temáticos.',
        'Husos horarios: 24 zonas de 15° cada una.',
    ],
    cero=[
        'Un mapa es una representación reducida y simplificada de la Tierra.',
        'Para encontrar un lugar hacen falta dos números.',
        'El GPS del móvil usa estas mismas coordenadas.',
    ],
    fondo=[
        ('Coordenadas geográficas', r'''<p>La Tierra se divide con líneas imaginarias. Los <b>paralelos</b> son círculos paralelos al <b>Ecuador</b>; miden la <b>latitud</b>, de 0° a 90° norte o sur. Destacan los trópicos de Cáncer y Capricornio y los círculos polares. Los <b>meridianos</b> van de polo a polo; el de <b>Greenwich</b> es el 0° y miden la <b>longitud</b>, de 0° a 180° este u oeste. Murcia está aproximadamente a 38° N y 1° O.</p>'''),
        ('Mapas y escalas', r'''<p>Un <b>mapa</b> representa la superficie terrestre en un plano. Como la Tierra es casi esférica, toda <b>proyección</b> deforma algo (en la de Mercator, Groenlandia parece tan grande como África). La <b>escala</b> indica la reducción: en 1:50 000, 1 cm del mapa equivale a 50 000 cm = 500 m. Puede ser numérica o gráfica. Tipos: <b>físicos</b>, <b>políticos</b> y <b>temáticos</b> (clima, población…).</p>'''),
        ('Husos horarios y SIG', r'''<p>La Tierra gira 360° en 24 h: 15° por hora. Por eso hay 24 <b>husos horarios</b>. España peninsular usa la hora de Europa central, aunque por longitud le correspondería la de Greenwich. Los <b>Sistemas de Información Geográfica</b> (SIG) combinan mapas y datos; visores públicos como el del Instituto Geográfico Nacional se pueden usar sin cuenta.</p>
<div class="box trap"><b>Cuidado</b> En una escala, cuanto mayor es el denominador, más pequeña es la escala (menos detalle).</div>'''),
    ],
    reel='gh1e-t1-mapas', sim=('escala', 'Calcula con la escala', 'Elige una escala y mide en el mapa: verás la distancia real y si la escala es grande o pequeña.'),
    ejemplos=[
        dict(t='Escala', enun='En un mapa 1:200 000, Murcia y Cartagena están a 25 cm. ¿Distancia real?',
             sol=r'<p>\(25\cdot200\,000=5\,000\,000\) cm.</p><p class="sol-ok">50 km en línea recta.</p>'),
        dict(t='Coordenadas', enun='Un punto está a 0° de latitud y 0° de longitud. ¿Dónde está?',
             sol='<p>Cruce del Ecuador y Greenwich.</p><p class="sol-ok">En el golfo de Guinea, en el océano Atlántico, frente a África.</p>'),
        dict(t='Husos', enun='Si en Londres son las 12:00, ¿qué hora es en un lugar 45° al este?',
             sol=r'<p>\(45/15=3\) husos.</p><p class="sol-ok">Las 15:00 (sin contar horarios oficiales especiales).</p>'),
    ],
    test=[
        dict(q='La latitud se mide desde…', o=[
            ('el Ecuador', True, '0° a 90° N o S.'),
            ('Greenwich', False, 'Eso es la longitud.'),
            ('el polo norte', False, 'No.'),
            ('el trópico', False, 'No.')]),
        dict(q='Escala 1:100 000: 3 cm en el mapa son…', o=[
            ('3 km', True, '1 cm = 1 km.'),
            ('300 m', False, 'No.'),
            ('30 km', False, 'No.'),
            ('100 km', False, 'No.')]),
        dict(q='Un mapa que muestra países y capitales es…', o=[
            ('político', True, 'Divisiones administrativas.'),
            ('físico', False, 'Muestra relieve y ríos.'),
            ('del tiempo', False, 'No.'),
            ('topográfico', False, 'Relieve detallado.')]),
        dict(q='¿Cuántos grados abarca cada huso horario?', o=[
            ('15°', True, '360 / 24.'),
            ('30°', False, 'No.'),
            ('10°', False, 'No.'),
            ('24°', False, 'No.')]),
    ],
    trucos=['Latitud: escalera (sube y baja). Longitud: larga, de polo a polo.', '1:100 000 → 1 cm = 1 km.', '15° = 1 hora.'],
    errores=['Confundir latitud y longitud.', 'Pensar que 1:1 000 000 es una escala grande.', 'Olvidar N/S o E/O.'],
    videos=[('voRJFbtKkwI', 'Coordenadas geográficas: cómo localizar un lugar en el mapa', 'Profa. Kempis')],
    mas=r'''<p>Con un visor de mapas público (sin crear cuenta), busca tu instituto y anota su latitud y longitud. Mide la distancia hasta la costa más cercana.</p>''',
)
