from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = tabla([('Andan o corren', 'perro, caballo', AC), ('Vuelan', 'pájaros, abejas', C3), ('Nadan', 'peces, delfines', C4), ('Reptan', 'serpientes, caracoles', C6)], w=374, x2=164, size=16, label='¿Cómo se mueven?')
    f2 = tabla([('Herbívoros', 'plantas · vaca, conejo', C6), ('Carnívoros', 'otros animales · lobo, águila', C4), ('Omnívoros', 'de todo · cerdo, oso', C3)], w=405, x2=126, size=16, label='¿Qué comen?')
    return [('¿Cómo se mueven?', f1, 'Algunos animales hacen varias cosas: el pato anda, nada y vuela.'),
            ('¿Qué comen?', f2, 'Las personas también comemos de todo.')]


T = dict(
    n=3, id='animales', titulo='Los animales', bloque='Cultura científica', saberes=['A2'],
    objetivo='Conocer cómo son los animales, cómo se desplazan, qué comen y cómo nacen, y distinguir los domésticos de los salvajes.',
    flash=[
        'Domésticos: viven con las personas.',
        'Salvajes: viven libres en la naturaleza.',
        'Andan, vuelan, nadan o reptan.',
        'Herbívoros, carnívoros y omnívoros.',
        'Nacen de la madre o de un huevo.',
    ],
    cero=[
        'El perro y el gato son domésticos.',
        'En Sierra Espuña viven jabalíes y ardillas.',
        'Las gallinas ponen huevos.',
    ],
    fondo=[
        ('Domésticos y salvajes', '<p>Los animales <b>domésticos</b> viven con las personas: perro, gato, gallina, vaca. Los <b>salvajes</b> viven libres: jabalí, águila, zorro. En las sierras de la Región viven jabalíes, ardillas y águilas.</p>'),
        ('Cómo se mueven y qué comen', '<p>Unos <b>andan</b>, otros <b>vuelan</b>, <b>nadan</b> o <b>reptan</b>. Unos comen plantas (<b>herbívoros</b>), otros comen animales (<b>carnívoros</b>) y otros comen de todo (<b>omnívoros</b>).</p>'),
        ('Cómo nacen', '<p>Algunos nacen de la <b>tripa de su madre</b> y toman leche: perro, vaca, delfín. Otros nacen de un <b>huevo</b>: gallina, tortuga, pez. Las aves tienen <b>plumas</b>; los peces, <b>escamas</b>; los mamíferos, <b>pelo</b>.</p>\n<div class="box tip"><b>Respeto</b> Mira a los animales sin molestarlos y no te lleves animales salvajes a casa.</div>'),
    ],
    reel='c1p-t3-animales', sim=('animales', 'Animales', 'Responde sobre cómo son, cómo se mueven y qué comen los animales.'),
    ejemplos=[
        dict(t='Moverse', enun='¿Cómo se mueve una golondrina?',
             sol='<p>Es un ave.</p><p class="sol-ok">Vuela.</p>'),
        dict(t='Comer', enun='El conejo come zanahorias y hierba. ¿Qué es?',
             sol='<p>Come plantas.</p><p class="sol-ok">Herbívoro.</p>'),
        dict(t='Nacer', enun='¿Cómo nace una tortuga?',
             sol='<p>Las tortugas ponen huevos.</p><p class="sol-ok">De un huevo.</p>'),
    ],
    test=[
        dict(q='¿Qué animal es doméstico?', o=[
            ('el perro', True, 'Vive con nosotros.'),
            ('el zorro', False, 'Salvaje.'),
            ('el águila', False, 'Salvaje.'),
            ('el jabalí', False, 'Salvaje.')]),
        dict(q='El lobo come carne. Es…', o=[
            ('carnívoro', True, 'Come animales.'),
            ('herbívoro', False, 'No.'),
            ('omnívoro', False, 'Solo carne.'),
            ('ninguno', False, 'No.')]),
        dict(q='¿Qué animal nace de un huevo?', o=[
            ('la gallina', True, 'Ave.'),
            ('la vaca', False, 'Mamífero.'),
            ('el perro', False, 'Mamífero.'),
            ('el gato', False, 'Mamífero.')]),
        dict(q='El pez tiene el cuerpo cubierto de…', o=[
            ('escamas', True, 'Brillan.'),
            ('plumas', False, 'Aves.'),
            ('pelo', False, 'Mamíferos.'),
            ('nada', False, 'No.')]),
    ],
    trucos=['Doméstico = en casa. Salvaje = libre.', 'Plantas → herbívoro. Carne → carnívoro.'],
    errores=['Pensar que el delfín es un pez (es un mamífero).', 'Querer tener animales salvajes en casa.', 'Confundir plumas y pelo.'],
    videos=[('swoNNbF23aU', 'Los animales vertebrados e invertebrados', 'Smile and Learn - Español')],
    mas='<p>Haz una ficha de tu animal favorito: cómo es, cómo se mueve, qué come y cómo nace.</p>',
)
