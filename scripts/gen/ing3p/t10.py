from svgs import *
from ._fig import tabla


def figs():
    rows = [('play', 'football, basketball, tennis', AC), ('go', 'swimming, cycling, skating', C3), ('do', 'karate, gymnastics', C4), ('ride', 'a bike, a horse', C6)]
    f1 = tabla(rows, x2=80, size=15, label='Sports')
    rows2 = [('always', '100 %', AC), ('usually', '80 %', C2), ('often', '60 %', C3), ('sometimes', '40 %', C4), ('never', '0 %', C6)]
    f2 = tabla(rows2, w=300, x2=130, size=15, label='How often?')
    return [('Play, go or do?', f1, 'Deportes con pelota: play. Terminados en -ing: go.'),
            ('Adverbs of frequency', f2, 'I always play football on Saturday.')]


T = dict(
    n=10, id='free-time', titulo='Sports and free time', bloque='Daily life', saberes=['A3', 'A4', 'A5', 'B1'],
    objetivo='Nombrar deportes y aficiones con play, go y do, decir con qué frecuencia los haces y hablar de lo que te gusta hacer.',
    flash=[
        'play football · go swimming · do karate.',
        'I like playing tennis.',
        'always, usually, often, sometimes, never.',
        'I never play golf. She sometimes goes cycling.',
        'What do you do at the weekend?',
    ],
    cero=[
        'Muchas palabras de deportes se parecen: tennis, golf, basketball.',
        'En verano en La Manga: we go swimming.',
        'Hobbies: reading, drawing, dancing, playing video games.',
    ],
    fondo=[
        ('Play, go, do', r'''<p><b>Play</b> + deportes con pelota: <i>play football, play tennis</i>. <b>Go</b> + deportes en -ing: <i>go swimming, go cycling</i>. <b>Do</b> + otros: <i>do karate, do gymnastics</i>.</p>'''),
        ('How often?', r'''<p>Los adverbios de frecuencia van <b>delante del verbo</b>: <i>I <b>always</b> play football on Saturday. My sister <b>never</b> watches TV in the morning.</i></p>'''),
        ('Free time', r'''<p>Para decir lo que te gusta hacer: <i>I like / love + verbo-ing</i>: <i>I love dancing. I don’t like running.</i> Pregunta: <i>What do you like doing?</i></p>
<div class="box tip"><b>Palabras parecidas</b> Muchos deportes se dicen casi igual en inglés y en español: son «cognados».</div>'''),
    ],
    reel='i3p-t10-sports', sim=('frecuencia', 'How often?', 'Construye frases con un adverbio de frecuencia en su sitio y escúchalas.'),
    ejemplos=[
        dict(t='Play / go / do', enun='Complete: ___ basketball, ___ skating, ___ judo.',
             sol='<p>Pelota, -ing, otros.</p><p class="sol-ok">play basketball, go skating, do judo</p>'),
        dict(t='Frequency', enun='Order: football / I / play / always.',
             sol='<p>El adverbio, delante del verbo.</p><p class="sol-ok">I always play football.</p>'),
        dict(t='Likes', enun='Write what you love doing.',
             sol='<p>love + -ing.</p><p class="sol-ok">I love drawing and swimming.</p>'),
    ],
    test=[
        dict(q='I ___ swimming on Sunday.', o=[
            ('go', True, 'Deporte en -ing: go.'),
            ('play', False, 'No.'),
            ('do', False, 'No.'),
            ('make', False, 'No.')]),
        dict(q='She ___ karate.', o=[
            ('does', True, 'Do → does.'),
            ('plays', False, 'No.'),
            ('goes', False, 'No.'),
            ('do', False, 'Falta -es.')]),
        dict(q='«Nunca» is…', o=[
            ('never', True, '0 %.'),
            ('always', False, 'Siempre.'),
            ('often', False, 'A menudo.'),
            ('sometimes', False, 'A veces.')]),
        dict(q='Choose the correct order:', o=[
            ('He often plays tennis.', True, 'Adverbio delante del verbo.'),
            ('He plays often tennis.', False, 'No.'),
            ('Often he tennis plays.', False, 'No.'),
            ('He plays tennis often always.', False, 'No.')]),
    ],
    trucos=['Pelota → play. -ing → go. Lo demás → do.', 'Always…never: delante del verbo.'],
    errores=['Decir *play swimming.', 'Decir *I play always.', 'Olvidar la -s: *She play.'],
    videos=[('tZdNh5p0WBw', 'Sports in English: vocabulary for beginners and children', 'Baby Nenes')],
    mas=r'''<p>Haz una tabla con lo que hace tu familia en su tiempo libre y con qué frecuencia.</p>''',
)
