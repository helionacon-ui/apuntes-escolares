from svgs import *
from ._fig import tabla


def figs():
    rows = [('go', 'went', AC), ('have', 'had', C2), ('see', 'saw', C3), ('eat', 'ate', C4), ('make', 'made', C5), ('get', 'got', C6), ('come', 'came', AC), ('swim', 'swam', C2)]
    f1 = tabla(rows, w=260, x2=100, size=16, label='Irregular verbs')
    rows2 = [('Once upon a time', 'érase una vez', AC), ('One day', 'un día', C2), ('Suddenly', 'de repente', C4), ('Then', 'luego', C3), ('In the end', 'al final', C6)]
    f2 = tabla(rows2, x2=180, size=15, label='Story words')
    return [('Learn them by heart', f1, 'Los irregulares no llevan -ed: hay que aprenderlos.'),
            ('Telling a story', f2, 'Estas expresiones ordenan los hechos de un cuento.')]


T = dict(
    n=10, id='stories', titulo='Stories: irregular verbs', bloque='Stories', saberes=['A4', 'A1', 'A2'],
    objetivo='Usar el pasado de los verbos irregulares más frecuentes, entender un cuento breve y contar una historia sencilla con conectores.',
    flash=[
        'go → went · have → had · see → saw.',
        'eat → ate · make → made · get → got.',
        'Negativa: didn’t + base (I didn’t go).',
        'Once upon a time… One day… Suddenly… In the end…',
        'Lee con imágenes: te ayudan a entender.',
    ],
    cero=[
        'Los verbos más usados suelen ser irregulares, como en español (ir → fui).',
        'Los cuentos tradicionales en inglés empiezan con «Once upon a time».',
        'No hace falta entender todas las palabras para entender un cuento.',
    ],
    fondo=[
        ('Irregular verbs', r'''<p><i>Yesterday I <b>went</b> to the park. I <b>saw</b> my friends and we <b>had</b> an ice cream.</i></p>
<p>Lista para empezar: <i>go-went, have-had, see-saw, eat-ate, make-made, get-got, come-came, swim-swam, write-wrote, read-read, buy-bought, take-took, find-found, give-gave</i>.</p>
<div class="box trap"><b>Cuidado</b> En negativa y pregunta, otra vez la forma base: <i>Did you go? I didn’t see it.</i></div>'''),
        ('Reading a story', r'''<p><i>Once upon a time, a little fisherman lived in Cabo de Palos. One day he went to the sea in his boat. Suddenly, a big storm came. He saw the light of the lighthouse and followed it. In the end, he got home safely.</i></p>
<p>Estrategias: mira las imágenes, busca palabras que se parecen al español y adivina por el contexto.</p>'''),
        ('Write your story', r'''<ol><li>Piensa en el personaje y el lugar.</li><li>Escribe qué pasó (One day…).</li><li>Añade un problema (Suddenly…).</li><li>Termina (In the end…).</li><li>Revisa los verbos en pasado.</li></ol>'''),
    ],
    reel='i5p-t10-stories', sim=('irregular', 'Irregular past', 'Practica el pasado de los verbos irregulares y escucha cómo se pronuncian.'),
    ejemplos=[
        dict(t='Pasado', enun='Complete: «We (go) to Lorca and (see) the castle».',
             sol='<p>go → went; see → saw.</p><p class="sol-ok">went / saw.</p>'),
        dict(t='Negativa', enun='Make it negative: «I ate fish».',
             sol='<p>didn’t + eat.</p><p class="sol-ok">I didn’t eat fish.</p>'),
        dict(t='Historia', enun='Write two sentences: start of a story about a cat.',
             sol='<p>Once upon a time + lugar; One day + acción.</p><p class="sol-ok">Once upon a time there was a cat in Murcia. One day it found a magic hat.</p>'),
    ],
    test=[
        dict(q='The past of «go» is…', o=[
            ('went', True, 'Irregular.'),
            ('goed', False, 'No existe.'),
            ('gone', False, 'Es el participio.'),
            ('goes', False, 'Es presente.')]),
        dict(q='I ___ a lot of photos last summer.', o=[
            ('took', True, 'take → took.'),
            ('taked', False, 'Es irregular.'),
            ('take', False, 'Falta el pasado.'),
            ('takes', False, 'Es presente.')]),
        dict(q='Did you ___ the film?', o=[
            ('see', True, 'Did + forma base.'),
            ('saw', False, 'Did ya marca el pasado.'),
            ('seen', False, 'No.'),
            ('sees', False, 'No.')]),
        dict(q='«De repente» is…', o=[
            ('Suddenly', True, 'Para la sorpresa del cuento.'),
            ('Then', False, 'Es luego.'),
            ('In the end', False, 'Es al final.'),
            ('One day', False, 'Es un día.')]),
    ],
    trucos=['Aprende los irregulares de cinco en cinco, cantándolos.', 'Haz tarjetas: presente por un lado, pasado por el otro.'],
    errores=['*goed, *eated.', '*Did you saw?', 'Mezclar presente y pasado en la misma historia.'],
    videos=[('7oVxxDkyMFg', 'Verbos regulares e irregulares: el past simple', 'Easy English Now')],
    mas=r'''<p>Escribe un cuento corto en inglés con dibujos para un compañero de 4.º. En ESO aprenderás el pasado continuo para describir escenas.</p>''',
)
