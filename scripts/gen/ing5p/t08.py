from svgs import *
from ._fig import tabla


def figs():
    b = ''
    F = [('always', 100, AC), ('usually', 80, C2), ('often', 60, C3), ('sometimes', 40, C4), ('never', 0, C5)]
    for i, (w, p, c) in enumerate(F):
        y = 12 + i * 34
        b += f'<rect x="120" y="{y}" width="{max(p * 2.4, 3)}" height="24" rx="4" fill="{c}" opacity=".5"/>' + txt(110, y + 17, w, c, 15, 'end', True) + txt(130 + max(p * 2.4, 3), y + 17, f'{p} %', MU, 12, 'start')
    f1 = svg(420, 185, b, 'Adverbs of frequency')
    rows = [('play', 'football, basketball, tennis', AC), ('go', 'swimming, cycling, sailing', C2), ('do', 'karate, gymnastics, judo', C3), ('like + -ing', 'I like reading comics', C4)]
    f2 = tabla(rows, x2=110, size=15, label='Sports and hobbies')
    return [('How often?', f1, 'El adverbio va antes del verbo (I often swim) pero después de be (She is always happy).'),
            ('Play, go or do?', f2, 'play con pelota, go con -ing, do con artes marciales y gimnasia.')]


T = dict(
    n=8, id='free-time', titulo='Sports and free time', bloque='Daily life', saberes=['A3', 'A4', 'A5', 'B1'],
    objetivo='Hablar de deportes y aficiones con play, go y do, decir con qué frecuencia hacemos las cosas y expresar gustos con like + -ing.',
    flash=[
        'always, usually, often, sometimes, never.',
        'I sometimes go swimming.',
        'play football · go cycling · do karate.',
        'I like / love / don’t like + -ing.',
        'How often do you…? — Twice a week.',
    ],
    cero=[
        'Muchas palabras del deporte son iguales: tennis, golf, judo.',
        'En Cartagena y el Mar Menor se practica mucha vela: sailing.',
        'Once = una vez; twice = dos veces.',
    ],
    fondo=[
        ('Play, go and do', r'''<ul><li><b>play</b> + deportes con pelota y juegos: <i>play football, play chess</i>.</li><li><b>go</b> + actividades en -ing: <i>go swimming, go cycling, go sailing</i>.</li><li><b>do</b> + artes marciales y otros: <i>do karate, do yoga, do gymnastics</i>.</li></ul>'''),
        ('Adverbs of frequency', r'''<p><i>always</i> (siempre) · <i>usually</i> (normalmente) · <i>often</i> (a menudo) · <i>sometimes</i> (a veces) · <i>never</i> (nunca).</p>
<p>Van <b>delante</b> del verbo: <i>I usually play tennis on Saturdays</i>; pero <b>detrás</b> de be: <i>He is never late</i>.</p>
<div class="box trap"><b>Cuidado</b> Con never la frase ya es negativa: *I don’t never…</div>'''),
        ('Likes with -ing', r'''<p><i>I love dancing. My sister likes reading. We don’t like running.</i></p>
<p>Palabras parecidas al español (<b>cognados</b>) te ayudan: <i>basketball, volleyball, gymnastics, music</i>. Pero cuidado con los <b>falsos amigos</b>: <i>carpet</i> es alfombra, no carpeta.</p>'''),
    ],
    reel='i5p-t8-sports', sim=('frecuencia', 'How often?', 'Construye frases con un adverbio de frecuencia en su sitio y escúchalas.'),
    ejemplos=[
        dict(t='Play/go/do', enun='Complete: «I ___ judo and I ___ swimming on Fridays».',
             sol='<p>do + judo; go + swimming.</p><p class="sol-ok">do / go.</p>'),
        dict(t='Frecuencia', enun='Put the adverb in the right place: «She is late (never)».',
             sol='<p>Después de be.</p><p class="sol-ok">She is never late.</p>'),
        dict(t='Gustos', enun='Translate: «Me encanta montar en bici».',
             sol='<p>love + go cycling / riding my bike.</p><p class="sol-ok">I love riding my bike. / I love cycling.</p>'),
    ],
    test=[
        dict(q='I ___ basketball at school.', o=[
            ('play', True, 'Deporte con pelota.'),
            ('go', False, 'go va con -ing.'),
            ('do', False, 'No con basketball.'),
            ('make', False, 'No.')]),
        dict(q='Which sentence is correct?', o=[
            ('I often go swimming.', True, 'Adverbio antes del verbo.'),
            ('I go often swimming.', False, 'El adverbio va delante de go.'),
            ('Often I swimming.', False, 'No.'),
            ('I am often go swimming.', False, 'No.')]),
        dict(q='«Nunca» is…', o=[
            ('never', True, '0 %.'),
            ('always', False, 'Es siempre.'),
            ('sometimes', False, 'Es a veces.'),
            ('often', False, 'Es a menudo.')]),
        dict(q='She likes ___ comics.', o=[
            ('reading', True, 'like + -ing.'),
            ('read', False, 'Mejor con -ing.'),
            ('reads', False, 'No.'),
            ('to reads', False, 'No.')]),
    ],
    trucos=['Pelota → play. ¿Acaba en -ing? → go.', 'Ordena los adverbios del 100 % al 0 %.'],
    errores=['*I play swimming.', '*I go always…', 'Doble negación con never.'],
    videos=[('tZdNh5p0WBw', 'Sports in English: vocabulary for beginners and children', 'Baby Nenes')],
    mas=r'''<p>Haz una encuesta en inglés en clase: How often do you play sport? Dibuja un gráfico con los resultados. En ESO hablarás de tus aficiones con más detalle.</p>''',
)
