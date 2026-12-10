from svgs import *
from ._fig import tabla


def figs():
    rows = [('dolphin', 'can swim · can’t fly', AC), ('seagull', 'can fly · can swim', C2), ('tortoise', 'can walk · can’t run fast', C3), ('cheetah', 'can run very fast', C4), ('parrot', 'can talk (a bit!)', C5)]
    f1 = tabla(rows, x2=110, size=15, label='Animals: can and can’t')
    rows2 = [('big / small', 'grande / pequeño', AC), ('fast / slow', 'rápido / lento', C2), ('long / short', 'largo / corto', C3), ('dangerous', 'peligroso', C4), ('beautiful', 'bonito', C5)]
    f2 = tabla(rows2, x2=150, size=15, label='Describing animals')
    return [('What can they do?', f1, 'Can no cambia con he, she, it: It can swim.'),
            ('Adjectives', f2, 'El adjetivo va delante del nombre y no lleva plural: big dogs.')]


T = dict(
    n=6, id='animals', titulo='Animals and nature', bloque='The world around us', saberes=['A3', 'A4', 'A5', 'C2'],
    objetivo='Nombrar animales y sus partes, describirlos con adjetivos y hablar de lo que pueden y no pueden hacer con can y can’t.',
    flash=[
        'It can fly. It can’t swim.',
        'Can it run? — Yes, it can. / No, it can’t.',
        'Adjective + noun: a big whale, small birds.',
        'Parts: wings, legs, tail, fins, feathers, fur.',
        'Habitats: sea, forest, desert, river.',
    ],
    cero=[
        'En el Mar Menor viven caballitos de mar: seahorses.',
        'Can = poder o saber hacer algo.',
        'En inglés, los adjetivos nunca llevan -s.',
    ],
    fondo=[
        ('Animals', r'''<p><i>Pets: dog, cat, rabbit, hamster. Farm: cow, horse, sheep, hen. Wild: lion, elephant, giraffe, monkey. Sea: dolphin, whale, octopus, seahorse, turtle.</i></p>
<p>Partes: <i>wings</i> (alas), <i>feathers</i> (plumas), <i>fur</i> (pelo), <i>tail</i> (cola), <i>fins</i> (aletas), <i>shell</i> (caparazón).</p>'''),
        ('Can and can’t', r'''<p><b>Can</b> indica habilidad: <i>Birds can fly. Penguins can’t fly, but they can swim.</i></p>
<p>Es igual para todas las personas: <i>I can, she can, they can</i>. Pregunta: <i>Can you dance? — Yes, I can.</i></p>
<div class="box trap"><b>Cuidado</b> Después de can, el verbo va sin «to» y sin -s: *She can to swim, *He can swims.</div>'''),
        ('Describe an animal', r'''<p><i>The loggerhead turtle is a big sea animal. It has got a hard shell and four fins. It can swim very well, but it can’t run. It lives in the sea and lays eggs on the beach.</i></p>
<p>Recuerda: el adjetivo va <b>delante</b> del nombre (<i>a hard shell</i>) y no cambia en plural.</p>'''),
    ],
    reel='i6p-t6-animals', sim=('can', 'Can it or can’t it?', 'Lee sobre cada animal y elige si puede o no puede hacer la acción. Pulsa el altavoz para oír la frase.'),
    ejemplos=[
        dict(t='Can', enun='Write about a dolphin with can and can’t.',
             sol='<p>Una habilidad y una que no tiene.</p><p class="sol-ok">A dolphin can swim fast. It can’t walk.</p>'),
        dict(t='Pregunta', enun='Ask your friend if he can ride a horse.',
             sol='<p>Can + you + verbo.</p><p class="sol-ok">Can you ride a horse?</p>'),
        dict(t='Adjetivo', enun='Translate: «Los elefantes grandes».',
             sol='<p>Adjetivo delante y sin plural.</p><p class="sol-ok">Big elephants.</p>'),
    ],
    test=[
        dict(q='A penguin ___ fly.', o=[
            ('can’t', True, 'Los pingüinos no vuelan.'),
            ('can', False, 'No pueden volar.'),
            ('cans', False, 'Can no lleva -s.'),
            ('don’t', False, 'No con este verbo.')]),
        dict(q='She can ___ very well.', o=[
            ('sing', True, 'Verbo sin to y sin -s.'),
            ('sings', False, 'Después de can, sin -s.'),
            ('to sing', False, 'Sin to.'),
            ('singing', False, 'No.')]),
        dict(q='«Alas» in English is…', o=[
            ('wings', True, 'Los pájaros tienen wings.'),
            ('fins', False, 'Son aletas.'),
            ('legs', False, 'Son patas.'),
            ('tails', False, 'Son colas.')]),
        dict(q='Which is correct?', o=[
            ('two small cats', True, 'Adjetivo delante y sin -s.'),
            ('two cats smalls', False, 'Orden y plural incorrectos.'),
            ('two smalls cats', False, 'El adjetivo no lleva -s.'),
            ('two cats small', False, 'El adjetivo va delante.')]),
    ],
    trucos=['Can es un verbo vago: nunca cambia.', 'Haz fichas de animales con dibujo y tres frases.'],
    errores=['*She can swims.', '*I can to dance.', 'Poner plural al adjetivo.'],
    videos=[('AFhHgz6_888', 'Wild animals song: zoo animals', 'WordSong ESL')],
    mas=r'''<p>Elige un animal del Mar Menor o de Sierra Espuña y prepara una ficha en inglés. En ESO usarás could para el pasado y must para las obligaciones.</p>''',
)
