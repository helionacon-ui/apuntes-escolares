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
    objetivo='Diferenciar pulso y ritmo, reconocer compases de dos, tres y cuatro tiempos, interpretar ritmos con percusión corporal e identificar el tempo de una pieza.',
    flash=[
        'Pulso: el latido regular de la música.',
        'Ritmo: la combinación de sonidos largos y cortos.',
        'Compás: grupos de pulsos; el primero es fuerte.',
        '2/4 (marcha), 3/4 (vals, parranda), 4/4 (la mayoría de canciones).',
        'Tempo: lento, andante, allegro.',
    ],
    cero=[
        'Cuando sigues una canción con el pie, marcas el pulso.',
        'Cuando aplaudes cómo va la letra, marcas el ritmo.',
        'Una marcha de banda va «UN-dos, UN-dos»: compás de 2/4.',
    ],
    fondo=[
        ('Pulso y ritmo', r'''<p>El <b>pulso</b> es regular, como el latido del corazón o un reloj. El <b>ritmo</b> son las duraciones de los sonidos de una melodía, unos largos y otros cortos, sobre ese pulso.</p>
<p>Con la <b>percusión corporal</b> (palmas, pitos, rodillas, pies) puedes tocar ritmos sin instrumentos.</p>'''),
        ('El compás', r'''<p>Los pulsos se agrupan en <b>compases</b>, separados por una <b>barra</b>. El primer pulso de cada compás es el <b>fuerte</b>. En <b>2/4</b> hay dos negras por compás (fuerte-débil: marchas y pasodobles); en <b>3/4</b>, tres (fuerte-débil-débil: valses, parrandas y jotas); en <b>4/4</b>, cuatro (fuerte-débil-semifuerte-débil).</p>'''),
        ('Tempo y carácter', r'''<p>El <b>tempo</b> es la velocidad: <b>lento</b>, <b>andante</b> (al paso) o <b>allegro</b> (rápido). La música puede acelerar (<b>accelerando</b>) o frenar (<b>ritardando</b>). Las bandas de música de la Región interpretan pasodobles en las fiestas: tempo vivo y compás de 2/4.</p>
<div class="box tip"><b>Idea</b> Cuenta en voz alta «UN-dos-tres» mientras escuchas un vals: notarás el fuerte en el UN.</div>'''),
    ],
    reel='a5p-t9-ritmo', sim=('ritmo', 'Metrónomo', 'Elige el compás y el tempo. Mira los pulsos fuertes y débiles y escucha dos compases.'),
    ejemplos=[
        dict(t='Compás', enun='Una canción se cuenta «UN-dos-tres, UN-dos-tres». ¿Qué compás tiene?',
             sol='<p>Grupos de tres pulsos con el primero fuerte.</p><p class="sol-ok">3/4, como un vals.</p>'),
        dict(t='Completar', enun='En un compás de 4/4 ya hay una blanca y una negra. ¿Qué falta?',
             sol='<p>2 + 1 = 3 tiempos; faltan 4 − 3 = 1.</p><p class="sol-ok">Una negra (o dos corcheas, o un silencio de negra).</p>'),
        dict(t='Tempo', enun='Un metrónomo marca 60 pulsos por minuto. ¿Cuánto dura cada pulso?',
             sol='<p>60 pulsos en 60 segundos.</p><p class="sol-ok">1 segundo por pulso: tempo lento-andante.</p>'),
    ],
    test=[
        dict(q='El pulso es…', o=[
            ('el latido regular de la música', True, 'Como un reloj.'),
            ('la letra', False, 'No.'),
            ('el instrumento', False, 'No.'),
            ('el volumen', False, 'Eso es intensidad.')]),
        dict(q='Un vals tiene compás de…', o=[
            ('3/4', True, 'UN-dos-tres.'),
            ('2/4', False, 'Eso es una marcha.'),
            ('4/4', False, 'No.'),
            ('1/4', False, 'No.')]),
        dict(q='«Allegro» significa…', o=[
            ('rápido', True, 'Y alegre.'),
            ('lento', False, 'No.'),
            ('fuerte', False, 'Eso es forte.'),
            ('suave', False, 'Eso es piano.')]),
        dict(q='En cada compás, el pulso fuerte es…', o=[
            ('el primero', True, 'Después de la barra.'),
            ('el último', False, 'No.'),
            ('el segundo', False, 'No.'),
            ('ninguno', False, 'Siempre hay uno.')]),
    ],
    trucos=['Pie = pulso; palmas = ritmo.', 'El número de arriba del compás dice cuántos pulsos hay.'],
    errores=['Confundir pulso y ritmo.', 'Acelerar sin querer al tocar en grupo: escucha a los demás.', 'Poner más tiempos de los que caben en un compás.'],
    videos=[('U6UmUzU3qHw', 'Jugamos con el pulso, el acento y el ritmo', 'Lovemusic')],
    mas=r'''<p>Inventa un ritmo de cuatro compases de 4/4 con percusión corporal y enséñaselo a tu familia. En ESO verás los compases compuestos, como el 6/8.</p>''',
)
