from svgs import *
from ._fig import tabla, flujo


def figs():
    rows = [('Rotación', 'gira sobre sí misma · 24 h · día y noche', AC), ('Traslación', 'gira alrededor del Sol · 1 año · estaciones', C2), ('Luna', 'satélite · gira alrededor de la Tierra', C4)]
    f1 = tabla(rows, x2=110, size=15, label='Los movimientos de la Tierra')
    f2 = flujo([('Evaporación', ['el Sol calienta', 'el agua'], AC), ('Condensación', ['se forman', 'las nubes'], C2), ('Precipitación', ['llueve', 'o nieva'], C3), ('Escorrentía', ['ríos y', 'mar'], C6)], label='El ciclo del agua', bw=112, gap=20, h=78, size=13.5)
    return [('La Tierra se mueve', f1, 'El Sol es una estrella; la Tierra, uno de sus ocho planetas.'),
            ('El agua viaja', f2, 'El agua del planeta es siempre la misma: da vueltas sin parar.')]


T = dict(
    n=10, id='tierra', titulo='El universo, la Tierra y el tiempo atmosférico', bloque='Sociedades y territorios', saberes=['C1'],
    objetivo='Describir el Sistema Solar, explicar los movimientos de la Tierra y sus consecuencias, conocer las capas de la Tierra, el ciclo del agua y medir el tiempo atmosférico con instrumentos sencillos.',
    flash=[
        'El Sol es una estrella con 8 planetas.',
        'Rotación: día y noche. Traslación: año y estaciones.',
        'Atmósfera (aire), hidrosfera (agua), geosfera (rocas).',
        'Ciclo del agua: evaporación, condensación, precipitación.',
        'Termómetro, pluviómetro, veleta.',
    ],
    cero=[
        'En la Región llueve poco: muchas zonas reciben menos de 300 litros por metro cuadrado al año.',
        'Cuando aquí es de día, en Australia es de noche.',
        'Las nubes son gotitas de agua muy pequeñas.',
    ],
    fondo=[
        ('El Sistema Solar', r'''<p>El <b>Sol</b> es una estrella. A su alrededor giran ocho <b>planetas</b>: Mercurio, Venus, Tierra, Marte, Júpiter, Saturno, Urano y Neptuno. La <b>Luna</b> es el satélite de la Tierra. La Tierra hace dos movimientos: <b>rotación</b> (24 horas, día y noche) y <b>traslación</b> (un año, estaciones).</p>'''),
        ('Las capas de la Tierra', r'''<p>La <b>atmósfera</b> es la capa de aire; la <b>hidrosfera</b>, el agua de mares, ríos y hielos; la <b>geosfera</b>, las rocas y el suelo. El agua se mueve en el <b>ciclo del agua</b>: se evapora, se condensa en nubes, cae como lluvia y vuelve al mar por los ríos.</p>'''),
        ('El tiempo atmosférico', r'''<p>El <b>tiempo</b> es cómo está la atmósfera un día concreto. Lo medimos con el <b>termómetro</b> (temperatura), el <b>pluviómetro</b> (lluvia), la <b>veleta</b> (dirección del viento) y el <b>anemómetro</b> (velocidad del viento). El <b>clima</b> es el tiempo habitual de un lugar durante muchos años: el de la Región es mediterráneo, seco y cálido.</p>
<div class="box tip"><b>Haz un pluviómetro</b> Corta una botella, ponle una regla y anota cuánta agua recoge cuando llueve.</div>'''),
    ],
    reel='c4p-t10-tierra', sim=('universo', 'La Tierra y el cielo', 'Responde sobre el Sistema Solar, los movimientos de la Tierra, el ciclo del agua y el tiempo.'),
    ejemplos=[
        dict(t='Movimiento', enun='¿Por qué hay día y noche?',
             sol='<p>La Tierra gira.</p><p class="sol-ok">Por la rotación: la mitad que mira al Sol tiene día.</p>'),
        dict(t='Ciclo', enun='¿De dónde viene la lluvia?',
             sol='<p>Sigue el agua.</p><p class="sol-ok">Del agua que se evaporó y se condensó en las nubes.</p>'),
        dict(t='Instrumento', enun='¿Qué instrumento usarías para saber cuánto ha llovido?',
             sol='<p>Mide lluvia.</p><p class="sol-ok">El pluviómetro.</p>'),
    ],
    test=[
        dict(q='El Sol es…', o=[
            ('una estrella', True, 'Da luz y calor.'),
            ('un planeta', False, 'No.'),
            ('un satélite', False, 'Eso es la Luna.'),
            ('un cometa', False, 'No.')]),
        dict(q='Las estaciones se deben a…', o=[
            ('la traslación', True, 'La vuelta al Sol con el eje inclinado.'),
            ('la rotación', False, 'Produce el día y la noche.'),
            ('la Luna', False, 'No.'),
            ('las nubes', False, 'No.')]),
        dict(q='La capa de aire de la Tierra es…', o=[
            ('la atmósfera', True, 'La respiramos.'),
            ('la hidrosfera', False, 'Es el agua.'),
            ('la geosfera', False, 'Son las rocas.'),
            ('el núcleo', False, 'Está en el centro.')]),
        dict(q='La veleta indica…', o=[
            ('la dirección del viento', True, 'Hacia dónde sopla.'),
            ('la temperatura', False, 'Termómetro.'),
            ('la lluvia', False, 'Pluviómetro.'),
            ('la hora', False, 'Reloj.')]),
    ],
    trucos=['Rotación = ruleta (día y noche). Traslación = viaje (año).', 'Tiempo = hoy. Clima = siempre.'],
    errores=['Confundir tiempo y clima.', 'Pensar que el Sol gira alrededor de la Tierra.', 'Decir que la Luna tiene luz propia.'],
    videos=[('cnHqYcLDTQ4', 'El sistema solar: los planetas y el Sol', 'radiocfg')],
    mas=r'''<p>Durante dos semanas, anota cada día la temperatura y si llueve, y haz un gráfico del tiempo.</p>''',
)
