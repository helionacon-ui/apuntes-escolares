from svgs import *
from ._fig import tabla


def figs():
    b = ''
    for fila, (comp, n) in enumerate((('2/4', 2), ('3/4', 3), ('4/4', 4))):
        y = 35 + fila * 58
        b += txt(30, y + 6, comp, FG, 16, 'middle', True)
        for i in range(n):
            x = 90 + i * 80
            fuerte = i == 0
            semi = n == 4 and i == 2
            r = 18 if fuerte else 13 if semi else 10
            col = C4 if fuerte else C3 if semi else C2
            b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" opacity=".75"/>'
        b += line(80 + n * 80 - 30, y - 20, 80 + n * 80 - 30, y + 20, FG, 1.5)
    b += txt(220, 190, 'grande = fuerte · mediano = semifuerte · pequeño = débil', MU, 12)
    f1 = svg(420, 200, b, 'Tres compases')
    rows = [('Lento', 'despacio, como un paseo tranquilo', C2), ('Andante', 'al paso, caminando', AC), ('Allegro', 'rápido y alegre', C4),
            ('Accelerando', 'cada vez más rápido', C5), ('Ritardando', 'cada vez más lento', C3)]
    f2 = tabla(rows, x2=150, size=15, label='Tempo (velocidad)')
    return [('Pulsos fuertes y débiles', f1, 'El primer pulso de cada compás es el fuerte. La barra divide los compases.'),
            ('¿A qué velocidad?', f2, 'El tempo se mide en pulsos por minuto con un metrónomo.')]


T = dict(
    n=9, id='ritmo', titulo='Pulso, ritmo y compás', bloque='Creación e interpretación', saberes=['B5'],
    objetivo='Seguir el pulso de una canción, distinguir pulso y ritmo, reconocer compases de 2, 3 y 4 tiempos y conocer palabras para la velocidad (tempo).',
    flash=[
        'Pulso: el latido regular de la música.',
        'Ritmo: sonidos largos y cortos.',
        'Compás: grupos de 2, 3 o 4 pulsos.',
        'El primer pulso del compás es el fuerte.',
        'Lento, andante, allegro.',
    ],
    cero=[
        'Al andar marcas un pulso: izquierda, derecha.',
        'Un vals se cuenta «un, dos, tres».',
        'Una marcha se cuenta «un, dos».',
    ],
    fondo=[
        ('Pulso y ritmo', r'''<p>El <b>pulso</b> es como el latido de la música: regular y constante. Lo seguimos con el pie. El <b>ritmo</b> son los sonidos largos y cortos que se combinan sobre el pulso (como las sílabas de una canción).</p>'''),
        ('El compás', r'''<p>Los pulsos se agrupan en <b>compases</b> separados por una <b>barra</b>. El primero es <b>fuerte</b> y los demás, <b>débiles</b>: compás de <b>2</b> (marcha: FUER-te), de <b>3</b> (vals, parranda: FUER-te-te) y de <b>4</b> (muchas canciones).</p>'''),
        ('El tempo', r'''<p>La velocidad de la música se llama <b>tempo</b>: <b>lento</b>, <b>andante</b> (al paso) o <b>allegro</b> (rápido). El <b>metrónomo</b> marca el pulso exacto.</p>
<div class="box tip"><b>Juego</b> Camina por la clase al pulso de una canción: cuando la música se acelera, acelera tú.</div>'''),
    ],
    reel='a3p-t9-ritmo', sim=('ritmo', 'Metrónomo', 'Elige el compás y el tempo. Mira los pulsos fuertes y débiles y escucha dos compases.'),
    ejemplos=[
        dict(t='Compás', enun='Cuenta «UN-dos-tres, UN-dos-tres». ¿Qué compás es?',
             sol='<p>Grupos de tres.</p><p class="sol-ok">Compás de 3 (ternario), como el vals.</p>'),
        dict(t='Pulso o ritmo', enun='Das una palmada en cada sílaba de «Cumpleaños feliz». ¿Es pulso o ritmo?',
             sol='<p>Sílabas largas y cortas.</p><p class="sol-ok">Es el ritmo.</p>'),
        dict(t='Tempo', enun='¿Qué tempo pondrías a una canción de cuna?',
             sol='<p>Para dormir.</p><p class="sol-ok">Lento.</p>'),
    ],
    test=[
        dict(q='El latido regular de la música es…', o=[
            ('el pulso', True, 'Constante.'),
            ('el ritmo', False, 'Cambia.'),
            ('el timbre', False, 'No.'),
            ('la melodía', False, 'No.')]),
        dict(q='El vals tiene compás de…', o=[
            ('3', True, 'UN-dos-tres.'),
            ('2', False, 'Es la marcha.'),
            ('5', False, 'No.'),
            ('1', False, 'No.')]),
        dict(q='Allegro significa…', o=[
            ('rápido', True, 'Alegre y vivo.'),
            ('lento', False, 'No.'),
            ('fuerte', False, 'Eso es intensidad.'),
            ('grave', False, 'Eso es altura.')]),
        dict(q='En cada compás, el primer pulso es…', o=[
            ('fuerte', True, 'Se acentúa.'),
            ('débil', False, 'Los demás.'),
            ('silencio', False, 'No.'),
            ('agudo', False, 'No.')]),
    ],
    trucos=['Pie = pulso. Palmas en sílabas = ritmo.', 'Marcha 2, vals 3.'],
    errores=['Confundir pulso y ritmo.', 'Acelerar sin querer al tocar.', 'Confundir tempo (velocidad) con intensidad.'],
    videos=[('U6UmUzU3qHw', 'Jugamos con el pulso, el acento y el ritmo', 'Lovemusic')],
    mas=r'''<p>Pon tu canción favorita y marca el pulso con el pie y el ritmo con las palmas.</p>''',
)
