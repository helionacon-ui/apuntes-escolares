from svgs import *
from ._fig import tabla


def figs():
    rows = [('Palanca', 'balancín, tijeras', AC), ('Polea', 'pozo, grúa', C2), ('Rueda y eje', 'carretilla, coche', C3), ('Plano inclinado', 'rampa, tobogán', C4)]
    f1 = tabla(rows, x2=140, size=15, label='Máquinas simples')
    rows2 = [('Empujar o tirar', 'pone en movimiento', AC), ('Frenar', 'para lo que se mueve', C3), ('Deformar', 'cambia la forma (plastilina)', C4), ('Imán', 'atrae el hierro a distancia', C6)]
    f2 = tabla(rows2, x2=150, size=15, label='Las fuerzas')
    return [('Hacer menos esfuerzo', f1, 'Una bicicleta es una máquina compuesta: une varias máquinas simples.'),
            ('Qué hace una fuerza', f2, 'La gravedad es la fuerza que nos atrae hacia el suelo.')]


T = dict(
    n=8, id='maquinas', titulo='Fuerzas y máquinas', bloque='Cultura científica', saberes=['A5'],
    objetivo='Reconocer los efectos de las fuerzas, el comportamiento de los imanes y las máquinas simples (palanca, polea, rueda y plano inclinado) y compuestas, y usarlas con seguridad.',
    flash=[
        'Una fuerza puede mover, frenar o deformar.',
        'La gravedad nos atrae hacia la Tierra.',
        'Los imanes atraen el hierro.',
        'Máquinas simples: palanca, polea, rueda, plano inclinado.',
        'Máquinas compuestas: bicicleta, grúa.',
    ],
    cero=[
        'Al chutar un balón, le aplicas una fuerza.',
        'Las grúas del puerto de Cartagena usan poleas y cables.',
        'Un imán de la nevera se pega porque la puerta es de hierro.',
    ],
    fondo=[
        ('Las fuerzas', r'''<p>Una <b>fuerza</b> es un empuje o un tirón. Puede <b>poner en movimiento</b> un objeto, <b>pararlo</b>, <b>cambiar su dirección</b> o <b>deformarlo</b>. La <b>gravedad</b> hace que las cosas caigan. Los <b>imanes</b> atraen objetos de hierro sin tocarlos; sus polos iguales se repelen y los distintos se atraen.</p>'''),
        ('Máquinas simples', r'''<p>Las <b>máquinas</b> nos ayudan a hacer trabajos con menos esfuerzo. Las <b>simples</b> tienen pocas piezas: <b>palanca</b> (una barra que gira sobre un punto de apoyo), <b>polea</b> (rueda con una cuerda), <b>rueda y eje</b> y <b>plano inclinado</b> (rampa).</p>'''),
        ('Máquinas compuestas', r'''<p>Las <b>compuestas</b> unen varias máquinas simples: una bicicleta tiene ruedas, palancas (pedales y frenos) y engranajes. Muchas funcionan con un <b>motor</b> y electricidad. Úsalas siempre con cuidado y con supervisión.</p>
<div class="box tip"><b>Experimento</b> Sube un libro con una cuerda directamente y luego por una rampa: ¿cuándo cuesta menos?</div>'''),
    ],
    reel='c4p-t8-maquinas', sim=('maquinas', 'Fuerzas y máquinas', 'Identifica qué máquina simple es cada objeto y qué hace cada fuerza.'),
    ejemplos=[
        dict(t='Efecto', enun='Aprietas una bola de plastilina. ¿Qué efecto tiene la fuerza?',
             sol='<p>Cambia la forma.</p><p class="sol-ok">La deforma.</p>'),
        dict(t='Máquina', enun='¿Qué máquina simple es un abrebotellas?',
             sol='<p>Gira sobre un punto.</p><p class="sol-ok">Una palanca.</p>'),
        dict(t='Imán', enun='¿Atrae un imán una cuchara de plástico? ¿Y un clip?',
             sol='<p>Solo el hierro.</p><p class="sol-ok">La cuchara no; el clip sí, porque es de acero (con hierro).</p>'),
    ],
    test=[
        dict(q='Un tobogán es…', o=[
            ('un plano inclinado', True, 'Una rampa.'),
            ('una polea', False, 'No.'),
            ('una palanca', False, 'No.'),
            ('un imán', False, 'No.')]),
        dict(q='La fuerza que hace caer las cosas es…', o=[
            ('la gravedad', True, 'Atrae hacia la Tierra.'),
            ('el magnetismo', False, 'Es de los imanes.'),
            ('el viento', False, 'No siempre.'),
            ('la electricidad', False, 'No.')]),
        dict(q='Dos polos iguales de dos imanes…', o=[
            ('se repelen', True, 'Se empujan.'),
            ('se atraen', False, 'Eso pasa con polos distintos.'),
            ('se funden', False, 'No.'),
            ('no hacen nada', False, 'Sí se notan.')]),
        dict(q='Una bicicleta es una máquina…', o=[
            ('compuesta', True, 'Une varias simples.'),
            ('simple', False, 'Tiene muchas piezas.'),
            ('eléctrica siempre', False, 'No.'),
            ('natural', False, 'No.')]),
    ],
    trucos=['Mover, frenar, deformar.', 'Imán + hierro = se pegan.'],
    errores=['Pensar que los imanes atraen cualquier metal.', 'Usar herramientas sin un adulto.', 'Confundir fuerza con energía.'],
    videos=[('aR6NfRBz7ME', 'Las máquinas simples y compuestas', 'Smile and Learn - Español')],
    mas=r'''<p>Busca en el parque máquinas simples (balancín, tobogán, columpio) y dibújalas con sus nombres.</p>''',
)
