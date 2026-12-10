from svgs import *
from ._fig import rejilla


def figs():
    f1 = rejilla(['Present simple', 'Present continuous'],
                 [('Uso', ['rutinas y hechos', 'ahora mismo, temporal']), ('Forma', ['I play / she plays', 'I’m / she’s playing']), ('Pistas', ['every day, usually', 'now, at the moment, look!']),
                  ('Ejemplo', ['I walk to school.', 'Today I’m going by bus.'])],
                 w0=80, cw=170, rh=30, size=12.5, label='Simple or continuous?')
    f2 = rejilla(['Regla', 'Ejemplo'],
                 [('Normal', ['+ing', 'play → playing']), ('-e final', ['quita la e', 'make → making']), ('CVC tónica', ['dobla la consonante', 'swim → swimming']), ('-ie', ['→ y + ing', 'lie → lying'])],
                 w0=96, cw=150, rh=30, size=12.5, label='Spelling of -ing')
    return [('Dos presentes', f1, 'El simple es la foto de la costumbre; el continuo, el vídeo de ahora.'),
            ('Ortografía', f2, 'CVC: consonante, vocal, consonante: run → running, sit → sitting.')]


T = dict(
    n=3, id='present-continuous', titulo='Present continuous', bloque='Grammar', saberes=['A4', 'A3'],
    objetivo='Formar el present continuous, distinguirlo del present simple y usarlo para describir lo que pasa en este momento, por ejemplo en una foto.',
    flash=[
        'am / is / are + verbo-ing.',
        'Acciones de ahora (now, at the moment, Look!).',
        'Situaciones temporales: This week I’m staying with my aunt.',
        'Ortografía: make → making; swim → swimming.',
        'Like, love, want, know: normalmente no van en -ing.',
    ],
    cero=[
        'Está lloviendo = It’s raining.',
        'Sirve para describir fotos e imágenes.',
        'Mira las pistas de tiempo de la frase.',
    ],
    fondo=[
        ('Forma', r'''<p>Afirmativa: <i>I’m reading. She’s playing. They’re running.</i> Negativa: <i>He isn’t listening.</i> Pregunta: <i>Are you doing your homework? — Yes, I am. What are you eating?</i></p>'''),
        ('Uso', r'''<p>Para lo que ocurre <b>en este momento</b> (<i>Shh! The baby is sleeping</i>) y para situaciones <b>temporales</b> (<i>I’m learning to surf this summer</i>). Es muy útil para <b>describir una foto</b>: <i>In this photo, my friends are swimming in the Mar Menor and my dad is cooking.</i></p>'''),
        ('Simple o continuo', r'''<p>Compara: <i>My mum <b>works</b> in a hospital</i> (siempre) / <i>Today she <b>is working</b> from home</i> (hoy). Algunos verbos de estado no suelen ir en continuo: <i>like, love, hate, want, need, know, understand</i>: <i>I <b>want</b> a pizza</i> (no *I’m wanting).</p>
<div class="box trap"><b>Cuidado</b> No olvides el verbo be: <i>She <b>is</b> dancing</i>, no *She dancing.</div>'''),
    ],
    reel='i1e-t3-continuous', sim=('now', 'Simple or continuous?', 'Lee la frase, fíjate en la pista de tiempo y elige el presente correcto.'),
    ejemplos=[
        dict(t='Foto', enun='Describe the picture: a beach, two children building a sandcastle, a dog running.',
             sol='<p>Present continuous para describir.</p><p class="sol-ok">Two children are building a sandcastle and a dog is running on the beach.</p>'),
        dict(t='Elegir', enun='Complete: «I usually ___ (take) the bus, but today I ___ (walk).»',
             sol='<p>usually → simple; today → continuous.</p><p class="sol-ok">take / ’m walking.</p>'),
        dict(t='Ortografía', enun='Write the -ing form: dance, sit, write, stop, play.',
             sol='<p>Aplica las reglas.</p><p class="sol-ok">dancing, sitting, writing, stopping, playing.</p>'),
    ],
    test=[
        dict(q='Look! It ___.', o=[
            ('’s snowing', True, '«Look!»: ahora.'),
            ('snows', False, 'No es una costumbre.'),
            ('snow', False, 'No.'),
            ('is snow', False, 'Falta -ing.')]),
        dict(q='What ___ you doing?', o=[
            ('are', True, 'you are.'),
            ('do', False, 'Con -ing, be.'),
            ('is', False, 'No.'),
            ('does', False, 'No.')]),
        dict(q='The -ing form of «run» is…', o=[
            ('running', True, 'Se dobla la n.'),
            ('runing', False, 'CVC: doble consonante.'),
            ('runeing', False, 'No.'),
            ('runs', False, 'No.')]),
        dict(q='I ___ this song!', o=[
            ('love', True, 'Verbo de estado.'),
            ('’m loving', False, 'No suele ir en continuo.'),
            ('loving', False, 'No.'),
            ('am love', False, 'No.')]),
    ],
    trucos=['Now / Look! / Listen! → continuous.', 'Siempre tres piezas: sujeto + be + -ing.', 'Describir una foto = continuous.'],
    errores=['*She dancing.', '*I’m wanting.', '*swiming.'],
    videos=[('rTehLEHMruc', 'El presente continuo en inglés explicado en español', 'The English Grid - inglés sencillo')],
    mas=r'''<p>Busca una foto de una fiesta popular de la Región (Bando de la Huerta, Carthagineses y Romanos) y describe en cinco frases qué está haciendo la gente.</p>''',
)
