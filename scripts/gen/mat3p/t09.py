from svgs import *
from ._fig import tabla


def figs():
    b = ''
    b += line(20, 30, 160, 30, AC, 3) + line(20, 55, 160, 55, AC, 3) + txt(90, 80, 'paralelas', AC, 13, 'middle', True)
    b += line(200, 20, 320, 80, C4, 3) + line(200, 80, 320, 20, C4, 3) + txt(260, 100, 'secantes', C4, 13, 'middle', True)
    b += line(360, 50, 460, 50, C2, 3) + line(410, 10, 410, 90, C2, 3) + f'<rect x="410" y="40" width="10" height="10" fill="none" stroke="{C2}" stroke-width="1.5"/>' + txt(410, 108, 'perpendiculares', C2, 13, 'middle', True)
    f1 = svg(480, 118, b, 'Posiciones de dos rectas')
    rows = [('Recto', 'como la esquina de un folio (90°)', AC), ('Agudo', 'menor que un recto', C2), ('Obtuso', 'mayor que un recto', C4), ('Llano', 'como una línea recta (180°)', C3)]
    f2 = tabla(rows, x2=100, size=15, label='Tipos de ángulos')
    return [('Rectas en el plano', f1, 'Las vías del tren son paralelas; las calles que se cruzan, secantes.'),
            ('Ángulos', f2, 'Un ángulo es la abertura entre dos semirrectas que salen del mismo punto (vértice).')]


T = dict(
    n=9, id='rectas-angulos', titulo='Rectas y ángulos', bloque='Geometría', saberes=['C1'],
    objetivo='Distinguir recta, semirrecta y segmento, reconocer rectas paralelas, secantes y perpendiculares e identificar ángulos rectos, agudos, obtusos y llanos.',
    flash=[
        'Recta: no tiene principio ni fin. Segmento: tiene dos extremos.',
        'Paralelas: nunca se cortan. Secantes: se cortan.',
        'Perpendiculares: se cortan formando ángulos rectos.',
        'Ángulo recto (90°), agudo (menor), obtuso (mayor), llano (180°).',
        'El vértice es el punto donde se unen los lados.',
    ],
    cero=[
        'La esquina de un folio es un ángulo recto.',
        'Las líneas de un paso de cebra son paralelas.',
        'Unas tijeras abiertas forman un ángulo.',
    ],
    fondo=[
        ('Rectas, semirrectas y segmentos', r'''<p>Una <b>recta</b> es una línea que sigue sin fin en las dos direcciones. Una <b>semirrecta</b> tiene principio pero no fin, como un rayo de luz. Un <b>segmento</b> tiene dos extremos y se puede medir.</p>
<p>Dos rectas pueden ser <b>paralelas</b> (nunca se cortan), <b>secantes</b> (se cortan) o <b>perpendiculares</b> (se cortan formando cuatro ángulos rectos).</p>'''),
        ('Los ángulos', r'''<p>Un <b>ángulo</b> está formado por dos <b>lados</b> que salen de un mismo punto, el <b>vértice</b>. Según su abertura: <b>recto</b> (como la esquina de un folio), <b>agudo</b> (más cerrado), <b>obtuso</b> (más abierto) y <b>llano</b> (los lados forman una recta). Los ángulos se miden en <b>grados</b> con el transportador: el recto mide 90°.</p>'''),
        ('Buscar ángulos', r'''<p>Las agujas del reloj forman ángulos: a las 3:00, un ángulo recto; a las 6:00, uno llano.</p>
<div class="box tip"><b>Truco</b> Usa la esquina de un folio como «medidor de rectos»: si el ángulo cabe dentro, es agudo; si sobresale, obtuso.</div>'''),
    ],
    reel='m3p-t9-angulos', sim=('angulos', 'Abre el ángulo', 'Mueve el deslizador para abrir el ángulo. Verás su medida y su tipo.'),
    ejemplos=[
        dict(t='Rectas', enun='¿Cómo son los bordes largos de una regla?',
             sol='<p>Nunca se cortan.</p><p class="sol-ok">Paralelos.</p>'),
        dict(t='Reloj', enun='¿Qué ángulo forman las agujas a las 9:00?',
             sol='<p>Una apunta al 12 y otra al 9: un cuarto de vuelta.</p><p class="sol-ok">Un ángulo recto.</p>'),
        dict(t='Clasificar', enun='Un ángulo mide 120°. ¿De qué tipo es?',
             sol='<p>Es mayor que 90° y menor que 180°.</p><p class="sol-ok">Obtuso.</p>'),
    ],
    test=[
        dict(q='Dos rectas que nunca se cortan son…', o=[
            ('paralelas', True, 'Como las vías del tren.'),
            ('secantes', False, 'Se cortan.'),
            ('perpendiculares', False, 'Se cortan en ángulo recto.'),
            ('curvas', False, 'No.')]),
        dict(q='Un ángulo recto mide…', o=[
            ('90°', True, 'Como la esquina de un folio.'),
            ('180°', False, 'Es el llano.'),
            ('45°', False, 'Es agudo.'),
            ('360°', False, 'Es una vuelta entera.')]),
        dict(q='Un ángulo más cerrado que el recto es…', o=[
            ('agudo', True, 'Menor de 90°.'),
            ('obtuso', False, 'Es más abierto.'),
            ('llano', False, 'Es 180°.'),
            ('perpendicular', False, 'No es un tipo de ángulo.')]),
        dict(q='Un segmento…', o=[
            ('tiene dos extremos', True, 'Se puede medir.'),
            ('no tiene fin', False, 'Eso es la recta.'),
            ('es curvo', False, 'No.'),
            ('tiene un solo extremo', False, 'Eso es la semirrecta.')]),
    ],
    trucos=['Esquina de folio = recto.', 'Agudo «pincha», obtuso «se abre».'],
    errores=['Pensar que un ángulo es mayor porque sus lados se dibujan más largos.', 'Confundir secantes y perpendiculares.', 'Llamar recta a un segmento.'],
    videos=[('Khvtvlqm6vc', 'Los ángulos', 'Aprende con Tía Viviana')],
    mas=r'''<p>Haz fotos de ángulos rectos, agudos y obtusos en tu calle (con permiso y sin personas) y clasifícalas.</p>''',
)
