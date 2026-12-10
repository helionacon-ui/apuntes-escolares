from svgs import *
from ._fig import tabla


def figs():
    rows = [('I / He / She / It', 'was', AC), ('You / We / They', 'were', C2), ('Negativa', 'wasn’t · weren’t', C4), ('Pregunta', 'Was it fun? — Yes, it was.', C3)]
    f1 = tabla(rows, x2=170, size=15, label='Was and were')
    rows2 = [('play', 'played', AC), ('watch', 'watched', C2), ('dance', 'danced', C3), ('study', 'studied', C4), ('stop', 'stopped', C5)]
    f2 = tabla(rows2, w=300, x2=110, size=16, label='Regular verbs: -ed')
    return [('The past of be', f1, 'Yesterday I was at home. We were at the beach.'),
            ('Add -ed', f2, 'En pasado el verbo es igual para todas las personas: I played, she played.')]


T = dict(
    n=9, id='past', titulo='Last weekend: was, were and -ed', bloque='Stories', saberes=['A4', 'A3', 'A6'],
    objetivo='Contar lo que hiciste el fin de semana usando was y were y el pasado de los verbos regulares, con expresiones de tiempo pasado.',
    flash=[
        'I / he / she / it was · you / we / they were.',
        'Regular verbs: + -ed (played, watched).',
        'Igual para todas las personas.',
        'yesterday, last weekend, last summer, two days ago.',
        'Negativa: I didn’t play. Pregunta: Did you play?',
    ],
    cero=[
        'El pasado sirve para lo que ya terminó.',
        'Yesterday = ayer. Last weekend = el fin de semana pasado.',
        'La -ed suena distinto según el verbo: /t/, /d/ o /ɪd/.',
    ],
    fondo=[
        ('Was and were', r'''<p><i>Last Saturday I was in Cartagena with my family. The weather was sunny. The museums were open.</i></p>
<p>Negativa: <i>It wasn’t cold. They weren’t at school.</i> Pregunta: <i>Were you tired? — Yes, I was.</i></p>'''),
        ('Regular verbs', r'''<p>Se añade <b>-ed</b>: <i>walk → walked, visit → visited</i>. Si acaba en <b>e</b>, solo <b>-d</b>: <i>dance → danced</i>. Consonante + y → <b>-ied</b>: <i>study → studied</i>. Vocal + consonante corta → se dobla: <i>stop → stopped</i>.</p>
<p>Negativa y pregunta con <b>did</b>: <i>I didn’t watch TV. Did you visit the castle?</i> (el verbo vuelve a su forma base).</p>
<div class="box trap"><b>Cuidado</b> *I didn’t played → <i>I didn’t play</i>.</div>'''),
        ('My weekend', r'''<p><i>Last weekend was great! On Saturday morning I played football. In the afternoon we visited the Roman Theatre Museum. On Sunday I stayed at home and watched a film.</i></p>'''),
    ],
    reel='i5p-t9-weekend', sim=('ed', 'Add -ed', 'Elige un verbo regular, mira cómo se escribe en pasado y escucha cómo suena su -ed.'),
    ejemplos=[
        dict(t='Was/were', enun='Complete: «My friends ___ at the party, but I ___ ill».',
             sol='<p>friends → were; I → was.</p><p class="sol-ok">were / was.</p>'),
        dict(t='-ed', enun='Write the past: play, like, carry.',
             sol='<p>+ed; +d; y → ied.</p><p class="sol-ok">played, liked, carried.</p>'),
        dict(t='Pregunta', enun='Ask: «¿Visitaste a tu abuela?».',
             sol='<p>Did + you + verbo base.</p><p class="sol-ok">Did you visit your granny?</p>'),
    ],
    test=[
        dict(q='We ___ at the beach yesterday.', o=[
            ('were', True, 'we → were.'),
            ('was', False, 'Con we es were.'),
            ('are', False, 'Es presente.'),
            ('did', False, 'No.')]),
        dict(q='study → ___', o=[
            ('studied', True, 'y → ied.'),
            ('studyed', False, 'Consonante + y → ied.'),
            ('studed', False, 'No.'),
            ('studies', False, 'Eso es presente.')]),
        dict(q='She didn’t ___ TV.', o=[
            ('watch', True, 'Después de didn’t, forma base.'),
            ('watched', False, 'El pasado ya lo indica did.'),
            ('watches', False, 'No.'),
            ('watching', False, 'No.')]),
        dict(q='«Ayer» is…', o=[
            ('yesterday', True, 'Correcto.'),
            ('tomorrow', False, 'Es mañana.'),
            ('today', False, 'Es hoy.'),
            ('ago', False, 'Significa «hace» (two days ago).')]),
    ],
    trucos=['Haz un diario del fin de semana con tres frases en pasado.', 'Did ya es pasado: el verbo va «desnudo».'],
    errores=['*I didn’t played.', '*They was.', '*studyed.'],
    videos=[('7oVxxDkyMFg', 'Verbos regulares e irregulares: el past simple', 'Easy English Now')],
    mas=r'''<p>Escribe una postal en inglés contando una excursión. En el siguiente tema verás los verbos irregulares, que no llevan -ed.</p>''',
)
