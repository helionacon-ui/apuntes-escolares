from svgs import *
from ._fig import tabla


def figs():
    rows = [('dolphin', 'delfín', AC), ('seagull', 'gaviota', C2), ('tortoise', 'tortuga', C3), ('rabbit', 'conejo', C4), ('horse', 'caballo', C5), ('seahorse', 'caballito de mar', C6)]
    f1 = tabla(rows, x2=120, size=15, label='Animals')
    rows2 = [('can', 'A bird can fly.', AC), ('can’t', 'A fish can’t walk.', C4), ('Can…?', 'Can it swim? — Yes, it can.', C6)]
    f2 = tabla(rows2, x2=90, size=15, label='Can / can’t')
    return [('Animals near us', f1, 'En el Mar Menor vive el caballito de mar.'),
            ('What can it do?', f2, 'Después de can, el verbo va sin to y sin -s.')]


T = dict(
    n=8, id='animals', titulo='Animals: what can they do?', bloque='The world around us', saberes=['A3', 'A4', 'A5', 'C2'],
    objetivo='Nombrar animales de granja, salvajes y del mar, describirlos y decir lo que pueden o no pueden hacer con can y can’t.',
    flash=[
        'farm animals: cow, pig, sheep, horse, hen.',
        'wild animals: lion, elephant, monkey, snake.',
        'sea animals: fish, dolphin, octopus, seahorse.',
        'A dolphin can swim. It can’t walk.',
        'Can you ride a bike? — Yes, I can.',
    ],
    cero=[
        'Las gaviotas (seagulls) del puerto de Cartagena can fly.',
        'A penguin can’t fly, but it can swim.',
        'Can I…? también sirve para pedir permiso.',
    ],
    fondo=[
        ('Animals', r'''<p>De granja: <i>cow, pig, sheep, goat, horse, hen, duck</i>. Salvajes: <i>lion, tiger, elephant, giraffe, monkey, snake, bear</i>. Del mar: <i>fish, dolphin, octopus, crab, turtle, seahorse</i>.</p>
<p>Para describir: <i>An elephant is big and grey. It’s got a long trunk.</i></p>'''),
        ('Can and can’t', r'''<p><b>Can</b> expresa habilidad: <i>A monkey can climb trees.</i> Negativa: <b>can’t</b>: <i>A snake can’t walk.</i> Es igual para todas las personas: <i>I can, he can, they can</i>.</p>'''),
        ('Questions', r'''<p><i>Can a frog jump? — Yes, it can.</i> <i>Can you swim? — Yes, I can. / No, I can’t.</i></p>
<div class="box tip"><b>Respeto</b> Los animales salvajes viven mejor en su hábitat: obsérvalos sin molestarlos.</div>'''),
    ],
    reel='i3p-t8-animals', sim=('can', 'Can it or can’t it?', 'Lee sobre cada animal y elige si puede o no puede hacerlo. Escucha la frase.'),
    ejemplos=[
        dict(t='Can', enun='Write what a bird can do and can’t do.',
             sol='<p>can + verbo / can’t + verbo.</p><p class="sol-ok">A bird can fly. It can’t swim.</p>'),
        dict(t='Describe', enun='Describe a giraffe.',
             sol='<p>is + adjetivo, has got + parte.</p><p class="sol-ok">A giraffe is tall. It’s got a long neck.</p>'),
        dict(t='Question', enun='Ask a friend if he or she can dance.',
             sol='<p>Can + you + verbo?</p><p class="sol-ok">Can you dance?</p>'),
    ],
    test=[
        dict(q='A fish ___ swim.', o=[
            ('can', True, 'Sabe nadar.'),
            ('can’t', False, 'Sí puede.'),
            ('cans', False, 'Can no lleva -s.'),
            ('is', False, 'No.')]),
        dict(q='She can ___.', o=[
            ('run', True, 'Verbo sin -s.'),
            ('runs', False, 'Tras can no hay -s.'),
            ('to run', False, 'Sin to.'),
            ('running', False, 'No.')]),
        dict(q='«Pulpo» is…', o=[
            ('octopus', True, 'Ocho brazos.'),
            ('crab', False, 'Cangrejo.'),
            ('dolphin', False, 'Delfín.'),
            ('fish', False, 'Pez.')]),
        dict(q='Can a penguin fly? — No, it ___.', o=[
            ('can’t', True, 'No puede volar.'),
            ('can', False, 'Al revés.'),
            ('isn’t', False, 'No.'),
            ('doesn’t', False, 'No.')]),
    ],
    trucos=['Can no cambia nunca: I can, she can.', 'Can + verbo sin to.'],
    errores=['Decir *He cans swim.', 'Decir *I can to swim.', 'Olvidar el artículo: *Dolphin can swim.'],
    videos=[('AFhHgz6_888', 'Wild animals song: zoo animals', 'WordSong ESL')],
    mas=r'''<p>Haz una ficha de tu animal favorito en inglés: dónde vive, cómo es y qué puede hacer.</p>''',
)
