from svgs import *
from ._fig import tabla


def figs():
    rows = [('Mamíferos', 'pelo, maman · zorro', AC), ('Aves', 'plumas, pico · gaviota', C2), ('Peces', 'escamas, aletas · fartet', C3), ('Reptiles', 'escamas, ponen huevos · tortuga mora', C4), ('Anfibios', 'piel húmeda · sapo', C6)]
    f1 = tabla(rows, x2=120, size=15, label='Vertebrados')
    rows2 = [('Insectos', '6 patas · abeja', AC), ('Arácnidos', '8 patas · araña', C2), ('Moluscos', 'cuerpo blando · caracol', C3), ('Crustáceos', 'caparazón · langostino', C4), ('Gusanos', 'cuerpo alargado · lombriz', C6)]
    f2 = tabla(rows2, x2=120, size=15, label='Invertebrados')
    return [('Con columna vertebral', f1, 'Los vertebrados tienen esqueleto interno de huesos.'),
            ('Sin columna vertebral', f2, 'La mayoría de los animales del planeta son invertebrados.')]


T = dict(
    n=2, id='animales', titulo='Los animales', bloque='Cultura científica', saberes=['A2'],
    objetivo='Clasificar los animales en vertebrados e invertebrados, conocer los cinco grupos de vertebrados y algunos grupos de invertebrados, y explicar cómo se alimentan, se desplazan y se reproducen.',
    flash=[
        'Vertebrados: tienen columna vertebral.',
        'Mamíferos, aves, peces, reptiles y anfibios.',
        'Invertebrados: insectos, arácnidos, moluscos…',
        'Herbívoros, carnívoros y omnívoros.',
        'Vivíparos (nacen de la madre) y ovíparos (de huevos).',
    ],
    cero=[
        'El fartet es un pez pequeño que solo vive en nuestras costas.',
        'La tortuga mora vive en las sierras del sur de la Región.',
        'Una abeja tiene 6 patas; una araña, 8.',
    ],
    fondo=[
        ('Vertebrados', r'''<p>Tienen <b>columna vertebral</b> y esqueleto de huesos. <b>Mamíferos</b>: pelo, la mayoría son vivíparos y maman. <b>Aves</b>: plumas, pico y alas; ovíparas. <b>Peces</b>: escamas, aletas y branquias. <b>Reptiles</b>: escamas secas, ovíparos. <b>Anfibios</b>: piel húmeda; de pequeños viven en el agua (renacuajos).</p>'''),
        ('Invertebrados', r'''<p>No tienen columna vertebral. <b>Insectos</b> (6 patas, muchos con alas), <b>arácnidos</b> (8 patas), <b>crustáceos</b> (caparazón duro, como el langostino), <b>moluscos</b> (cuerpo blando, a veces con concha, como el caracol o el pulpo), <b>gusanos</b> y <b>medusas</b>.</p>'''),
        ('Cómo viven', r'''<p>Según lo que comen son <b>herbívoros</b> (plantas), <b>carnívoros</b> (otros animales) u <b>omnívoros</b> (de todo). Según cómo nacen, <b>vivíparos</b> u <b>ovíparos</b>.</p>
<div class="box tip"><b>Idea</b> En una excursión al campo, cuenta las patas de los bichos que veas (¡sin tocarlos!).</div>'''),
    ],
    reel='c4p-t2-animales', sim=('clave', 'Clave de animales', 'Piensa en un animal de la Región y responde sí o no hasta descubrir a qué grupo pertenece.'),
    ejemplos=[
        dict(t='Clasificar', enun='¿Qué grupo es? Delfín, águila, lagartija.',
             sol='<p>Mira sus características.</p><p class="sol-ok">Delfín: mamífero. Águila: ave. Lagartija: reptil.</p>'),
        dict(t='Invertebrado', enun='Un animal tiene 8 patas y teje telas. ¿Qué es?',
             sol='<p>8 patas.</p><p class="sol-ok">Un arácnido (una araña).</p>'),
        dict(t='Alimentación', enun='El conejo come hierba. ¿Qué tipo de animal es?',
             sol='<p>Plantas.</p><p class="sol-ok">Herbívoro.</p>'),
    ],
    test=[
        dict(q='¿Cuál es un vertebrado?', o=[
            ('la gaviota', True, 'Es un ave.'),
            ('la abeja', False, 'Insecto.'),
            ('el caracol', False, 'Molusco.'),
            ('la lombriz', False, 'Gusano.')]),
        dict(q='Los insectos tienen…', o=[
            ('6 patas', True, 'Tres pares.'),
            ('8 patas', False, 'Son los arácnidos.'),
            ('4 patas', False, 'No.'),
            ('ninguna pata', False, 'No.')]),
        dict(q='El delfín es…', o=[
            ('un mamífero', True, 'Respira aire y sus crías maman.'),
            ('un pez', False, 'Vive en el agua, pero no es pez.'),
            ('un anfibio', False, 'No.'),
            ('un reptil', False, 'No.')]),
        dict(q='Un animal que nace de un huevo es…', o=[
            ('ovíparo', True, 'Como las aves.'),
            ('vivíparo', False, 'Nace del vientre de la madre.'),
            ('herbívoro', False, 'Eso es lo que come.'),
            ('invertebrado', False, 'No tiene que ver.')]),
    ],
    trucos=['Insecto 6, araña 8.', 'Pelo → mamífero; plumas → ave.'],
    errores=['Pensar que el delfín o la ballena son peces.', 'Pensar que la araña es un insecto.', 'Molestar a los animales en su hábitat.'],
    videos=[('swoNNbF23aU', 'Los animales vertebrados e invertebrados', 'Smile and Learn - Español')],
    mas=r'''<p>Haz una ficha de un animal protegido de la Región (fartet, tortuga mora o águila perdicera) con su grupo, su alimentación y dónde vive.</p>''',
)
