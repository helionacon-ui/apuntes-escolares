from svgs import *
from ._fig import tabla


def figs():
    P = Plot(420, 230, (0, 10), (0, 30), pad=34)
    P.axes(xt=[2, 4, 6, 8, 10], yt=[10, 20, 30], xl='t (s)', yl='v (m/s)')
    P.curve(lambda t: 15, 0, 10, C2)
    P.curve(lambda t: 2.5 * t + 2, 0, 10, C4)
    P.label(9.8, 16.8, 'MRU: v constante', C2, 12, 'end', True)
    P.label(6.2, 23, 'MRUA: v = v₀ + a·t', C4, 12, 'end', True)
    f1 = P.render('Gráficas velocidad-tiempo del MRU y del MRUA')
    rows = [('MRU', 'x = x₀ + v·t', C2), ('MRUA', 'v = v₀ + a·t', C4), ('MRUA', 'x = x₀ + v₀·t + ½·a·t²', C4), ('Sin tiempo', 'v² − v₀² = 2·a·Δx', AC),
            ('Unidades', '1 m/s = 3,6 km/h', MU)]
    f2 = tabla(rows, x2=110, size=12.5, label='Ecuaciones del movimiento')
    return [('Gráficas v-t', f1, 'Pendiente = aceleración; área bajo la curva = desplazamiento.'),
            ('Ecuaciones', f2, 'Elige la ecuación que tenga solo una incógnita.')]


T = dict(
    n=6, id='cinematica', titulo='El movimiento: MRU y MRUA', bloque='La interacción', saberes=['D1', 'A1'],
    objetivo='Usar las magnitudes del movimiento con unidades del SI, resolver problemas de MRU y MRUA, e interpretar y construir gráficas posición-tiempo y velocidad-tiempo.',
    flash=[
        'Sistema de referencia, posición, desplazamiento, trayectoria.',
        'Velocidad media = desplazamiento / tiempo (m/s).',
        'MRU: v constante, x = x₀ + v·t.',
        'MRUA: a constante, v = v₀ + a·t, x = x₀ + v₀·t + ½·a·t².',
        'En la gráfica v-t, la pendiente es la aceleración.',
    ],
    cero=[
        'Un cuerpo se mueve si cambia su posición respecto a un punto de referencia.',
        'Si va siempre igual de rápido en línea recta, es un MRU.',
        'Si su velocidad cambia de forma constante, es un MRUA.',
    ],
    fondo=[
        ('Magnitudes del movimiento', r'''<p>Para describir un movimiento elegimos un <b>sistema de referencia</b>. La <b>posición</b> (x) se mide en metros; el <b>desplazamiento</b> es el cambio de posición, que puede ser distinto de la distancia recorrida. La <b>velocidad</b> (m/s) indica lo rápido que cambia la posición y la <b>aceleración</b> (m/s²), lo rápido que cambia la velocidad. Para pasar de km/h a m/s se divide entre 3,6.</p>'''),
        ('MRU y MRUA', r'''<p>En el <b>MRU</b> la velocidad es constante: la gráfica x-t es una recta y la v-t una horizontal. En el <b>MRUA</b> la aceleración es constante: la gráfica v-t es una recta inclinada y la x-t una parábola. Si un coche frena, su aceleración tiene sentido contrario a la velocidad.</p>'''),
        ('Medir y comunicar', r'''<p>Toda medida tiene una incertidumbre. Se expresa con las cifras adecuadas y su unidad. El <b>error absoluto</b> es la diferencia con el valor verdadero y el <b>relativo</b>, ese error dividido entre el valor verdadero (en %). Por ejemplo, la autovía A-30 entre Murcia y Cartagena tiene unos 50 km: a 100 km/h se tarda unos 30 minutos.</p>
<div class="box trap"><b>Cuidado</b> Antes de operar, pasa todo al SI: km/h a m/s, minutos a segundos.</div>'''),
    ],
    reel='fq2-t6-mrua', sim=('mrua', 'MRUA con gráficas', 'Elige velocidad inicial y aceleración y pulsa reproducir: el coche se mueve y a la vez se dibujan las gráficas x-t y v-t.'),
    ejemplos=[
        dict(t='MRU', enun='Un ciclista va a 18 km/h. ¿Cuánto recorre en 20 minutos?',
             sol='<p>18 km/h = 5 m/s; 20 min = 1 200 s; x = 5 · 1 200 = 6 000 m.</p><p class="sol-ok">6 km.</p>'),
        dict(t='MRUA', enun='Un coche parte del reposo con a = 2 m/s². ¿Qué velocidad lleva y cuánto ha recorrido a los 10 s?',
             sol='<p>v = 0 + 2 · 10 = 20 m/s (72 km/h). x = ½ · 2 · 10² = 100 m.</p><p class="sol-ok">20 m/s y 100 m.</p>'),
        dict(t='Frenada', enun='Un coche a 72 km/h frena con a = −5 m/s². ¿Cuánto tarda en parar y qué distancia recorre?',
             sol='<p>v₀ = 20 m/s; t = 20/5 = 4 s; Δx = 20² / (2 · 5) = 40 m.</p><p class="sol-ok">4 s y 40 m.</p>'),
    ],
    test=[
        dict(q='72 km/h en m/s son…', o=[
            ('20 m/s', True, '72 / 3,6.'),
            ('259 m/s', False, 'Has multiplicado.'),
            ('7,2 m/s', False, 'No.'),
            ('36 m/s', False, 'No.')]),
        dict(q='En la gráfica v-t de un MRU, la línea es…', o=[
            ('horizontal', True, 'v constante.'),
            ('inclinada', False, 'Eso es MRUA.'),
            ('una parábola', False, 'Es la x-t del MRUA.'),
            ('vertical', False, 'Imposible.')]),
        dict(q='La aceleración se mide en…', o=[
            ('m/s²', True, 'Cambio de velocidad por segundo.'),
            ('m/s', False, 'Velocidad.'),
            ('km/h', False, 'Velocidad.'),
            ('N', False, 'Fuerza.')]),
        dict(q='Si un coche frena, su aceleración es…', o=[
            ('de sentido contrario a la velocidad', True, 'Negativa si v es positiva.'),
            ('cero', False, 'No.'),
            ('igual a la velocidad', False, 'No.'),
            ('infinita', False, 'No.')]),
    ],
    trucos=['km/h → m/s: divide entre 3,6.', 'Pendiente de v-t = a; área de v-t = Δx.', 'Escribe datos e incógnita antes de elegir ecuación.'],
    errores=['Mezclar km/h con segundos.', 'Confundir distancia y desplazamiento.', 'Olvidar el signo de la aceleración al frenar.'],
    videos=[('5IPkxd1yoYU', 'Comparamos el MRU y el MRUA (2.º ESO)', 'AntonioProfe')],
    mas=r'''<p>Graba con el móvil una bola rodando por una rampa junto a una regla y mide su posición cada segundo: ¿es un MRU o un MRUA?</p>''',
)
