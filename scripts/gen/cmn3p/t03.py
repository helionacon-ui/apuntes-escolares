from svgs import *
from ._fig import tabla, flujo


def figs():
    rows = [('Raíz', 'sujeta y absorbe agua', AC), ('Tallo', 'sostiene y lleva la savia', C3), ('Hojas', 'fabrican el alimento', C6), ('Flor', 'forma las semillas', C4), ('Fruto', 'protege las semillas', C2)]
    f1 = tabla(rows, x2=100, size=15, label='Partes de la planta')
    f2 = flujo([('Entra', ['luz, agua,', 'aire (CO₂)'], AC), ('Hoja', ['fabrica', 'su alimento'], C6), ('Sale', ['oxígeno', '(lo respiramos)'], C2)], label='La fotosíntesis', bw=120, gap=30, h=78, size=14)
    return [('Cada parte, una función', f1, 'Un limonero de la huerta tiene raíz, tallo, hojas, flores (azahar) y frutos.'),
            ('Las plantas fabrican su alimento', f2, 'Por eso decimos que las plantas son productoras.')]


T = dict(
    n=3, id='plantas', titulo='Las plantas', bloque='Cultura científica', saberes=['A2'],
    objetivo='Reconocer las partes de una planta y su función, explicar de forma sencilla la fotosíntesis, distinguir árboles, arbustos y hierbas y conocer cómo se reproducen las plantas.',
    flash=[
        'Raíz, tallo, hojas, flor y fruto.',
        'Las hojas hacen la fotosíntesis con la luz.',
        'Las plantas producen el oxígeno que respiramos.',
        'Árbol, arbusto y hierba.',
        'Flor → fruto → semilla → nueva planta.',
    ],
    cero=[
        'El azahar es la flor del naranjo y del limonero.',
        'El romero y el tomillo del monte son arbustos.',
        'Una alubia en un algodón húmedo germina en pocos días.',
    ],
    fondo=[
        ('Partes de la planta', r'''<p>La <b>raíz</b> sujeta la planta y absorbe agua y sales del suelo. El <b>tallo</b> la sostiene y transporta la <b>savia</b>. Las <b>hojas</b> fabrican el alimento. La <b>flor</b> sirve para reproducirse y se convierte en <b>fruto</b>, que guarda las <b>semillas</b>.</p>'''),
        ('La fotosíntesis', r'''<p>Las plantas fabrican su propio alimento en las hojas. Para ello necesitan <b>luz del Sol</b>, <b>agua</b>, sales minerales y un gas del aire, el <b>dióxido de carbono</b>. Al hacerlo, expulsan <b>oxígeno</b>. Por eso los bosques son tan importantes.</p>'''),
        ('Tipos y reproducción', r'''<p>Hay <b>árboles</b> (un tronco leñoso alto, como el pino), <b>arbustos</b> (varios tallos leñosos, como el romero) y <b>hierbas</b> (tallo blando, como la lechuga). La mayoría se reproducen por <b>semillas</b>; los insectos como las abejas llevan el polen de flor en flor.</p>
<div class="box tip"><b>Experimento</b> Pon un clavel blanco en agua con colorante y mira cómo el tallo sube el agua hasta los pétalos.</div>'''),
    ],
    reel='c3p-t3-plantas', sim=('planta', 'Preguntas de plantas', 'Responde sobre las partes de la planta, la fotosíntesis y los tipos de plantas.'),
    ejemplos=[
        dict(t='Función', enun='¿Qué pasaría si arrancamos las raíces de una planta?',
             sol='<p>Piensa en lo que hacen.</p><p class="sol-ok">No podría absorber agua ni sujetarse, y se secaría.</p>'),
        dict(t='Fotosíntesis', enun='¿Por qué una planta encerrada en un armario oscuro se pone amarilla?',
             sol='<p>Le falta algo.</p><p class="sol-ok">Sin luz no puede hacer la fotosíntesis ni fabricar alimento.</p>'),
        dict(t='Tipos', enun='Clasifica: olivo, tomillo, perejil.',
             sol='<p>Tallo y tamaño.</p><p class="sol-ok">Olivo: árbol. Tomillo: arbusto. Perejil: hierba.</p>'),
    ],
    test=[
        dict(q='¿Qué parte fabrica el alimento?', o=[
            ('las hojas', True, 'Con la fotosíntesis.'),
            ('la raíz', False, 'Absorbe agua.'),
            ('el fruto', False, 'Protege semillas.'),
            ('la flor', False, 'Sirve para reproducirse.')]),
        dict(q='Las plantas expulsan…', o=[
            ('oxígeno', True, 'Lo respiramos.'),
            ('humo', False, 'No.'),
            ('arena', False, 'No.'),
            ('sal', False, 'No.')]),
        dict(q='Un arbusto tiene…', o=[
            ('varios tallos leñosos desde el suelo', True, 'Como el romero.'),
            ('un tronco alto', False, 'Eso es un árbol.'),
            ('un tallo blando', False, 'Eso es una hierba.'),
            ('no tiene tallo', False, 'Sí tiene.')]),
        dict(q='Las semillas están en…', o=[
            ('el fruto', True, 'Las protege.'),
            ('la raíz', False, 'No.'),
            ('el tallo', False, 'No.'),
            ('las hojas', False, 'No.')]),
    ],
    trucos=['Raíz bebe, hoja cocina, flor y fruto hacen semillas.', 'Luz + agua + aire = alimento + oxígeno.'],
    errores=['Pensar que las plantas «comen» tierra.', 'Creer que todas las plantas tienen flores grandes.', 'Regar en exceso: también daña la raíz.'],
    videos=[('wBjaQuyMr18', 'La planta y sus partes', 'Smile and Learn - Español')],
    mas=r'''<p>Siembra en clase o en casa una semilla de tomate o de judía y dibuja cada semana cómo crece.</p>''',
)
