from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = tabla([('Nacen', 'un pollito sale del huevo', AC), ('Crecen', 'un árbol se hace grande', C3), ('Se alimentan', 'comen y beben', C4), ('Mueren', 'su vida acaba', C6)], w=390, x2=145, size=16, label='Seres vivos')
    f2 = tabla([('Ser vivo', 'perro, pino, seta, hormiga', C6), ('No vivo', 'piedra, coche, agua, mesa', C4)], w=360, x2=106, size=16, label='¿Vivo o no?')
    return [('Seres vivos', f1, 'Todos los seres vivos hacen estas cosas.'),
            ('¿Vivo o no?', f2, 'Un coche se mueve, pero no está vivo.')]


T = dict(
    n=2, id='seres-vivos', titulo='Los seres vivos', bloque='Cultura científica', saberes=['A2', 'A1'],
    objetivo='Distinguir los seres vivos (personas, animales, plantas y hongos) de las cosas que no tienen vida, sabiendo qué hacen todos los seres vivos.',
    flash=[
        'Los seres vivos nacen, crecen, se alimentan y mueren.',
        'También tienen hijos.',
        'Animales, plantas, hongos… y personas.',
        'Las piedras y los objetos no están vivos.',
        'Cuidamos a todos los seres vivos.',
    ],
    cero=[
        'Tu gato es un ser vivo.',
        'Una piedra de la playa no es un ser vivo.',
        'Las setas del monte son seres vivos.',
    ],
    fondo=[
        ('¿Qué es estar vivo?', '<p>Los <b>seres vivos</b> <b>nacen</b>, <b>crecen</b>, se <b>alimentan</b>, tienen <b>hijos</b> y un día <b>mueren</b>. Las personas, los animales, las plantas y los hongos son seres vivos.</p>'),
        ('Las cosas sin vida', '<p>Las piedras, el agua, una mesa o un coche <b>no son seres vivos</b>: no nacen ni crecen. Algunos se mueven, como un coche, pero porque tienen un motor.</p>'),
        ('Cuidar la vida', '<p>Todos los seres vivos necesitan <b>agua</b>, <b>alimento</b> y un <b>lugar</b> donde vivir. Por eso cuidamos las plantas y los animales y no los molestamos.</p>\n<div class="box tip"><b>Paseo</b> En el parque, apunta 5 seres vivos y 5 cosas sin vida.</div>'),
    ],
    reel='c1p-t2-vivos', sim=('vivo', '¿Vivo o no?', 'Di si cada cosa es un ser vivo o no.'),
    ejemplos=[
        dict(t='Clasificar', enun='¿Una flor es un ser vivo?',
             sol='<p>¿Nace y crece?</p><p class="sol-ok">Sí, es una planta.</p>'),
        dict(t='Clasificar', enun='¿Una pelota es un ser vivo?',
             sol='<p>¿Nace y crece?</p><p class="sol-ok">No, es un objeto.</p>'),
        dict(t='Necesidades', enun='¿Qué necesita tu mascota para vivir?',
             sol='<p>Como todos los seres vivos.</p><p class="sol-ok">Agua, comida, un lugar donde vivir y cariño.</p>'),
    ],
    test=[
        dict(q='¿Cuál es un ser vivo?', o=[
            ('un árbol', True, 'Nace y crece.'),
            ('una piedra', False, 'No.'),
            ('un coche', False, 'No.'),
            ('una silla', False, 'No.')]),
        dict(q='Los seres vivos…', o=[
            ('nacen, crecen y se alimentan', True, 'Y mueren.'),
            ('no cambian nunca', False, 'No.'),
            ('son de plástico', False, 'No.'),
            ('no comen', False, 'No.')]),
        dict(q='Una seta es…', o=[
            ('un ser vivo', True, 'Es un hongo.'),
            ('una piedra', False, 'No.'),
            ('un objeto', False, 'No.'),
            ('un animal', False, 'Es un hongo.')]),
        dict(q='¿Qué NO es un ser vivo?', o=[
            ('el agua', True, 'No nace ni crece.'),
            ('un pez', False, 'Sí está vivo.'),
            ('una flor', False, 'Sí está vivo.'),
            ('una persona', False, 'Sí está viva.')]),
    ],
    trucos=['Nace, crece, se alimenta, muere: está vivo.', 'Que se mueva no significa que esté vivo.'],
    errores=['Pensar que un coche está vivo porque se mueve.', 'Pensar que las plantas no están vivas.', 'Olvidar los hongos.'],
    videos=[('NX6CwdDKzDw', 'Las funciones vitales de los seres vivos: relación, nutrición y reproducción', 'Smile and Learn - Español')],
    mas='<p>Cuida una planta en casa y apunta cómo crece cada semana.</p>',
)
