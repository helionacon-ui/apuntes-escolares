from svgs import *
from ._fig import tabla


def figs():
    rows = [('I am', 'going to visit my granny', AC), ('He / She is', 'going to play tennis', C2), ('We / They are', 'going to travel', C3), ('Negativa', 'I’m not going to study', C4), ('Pregunta', 'Are you going to swim?', C5)]
    f1 = tabla(rows, x2=140, size=15, label='Be going to')
    rows2 = [('31st October', 'Halloween', C4), ('5th November', 'Bonfire Night (UK)', C2), ('4th Thursday Nov.', 'Thanksgiving (USA)', C3), ('25th December', 'Christmas Day', C6), ('17th March', 'St Patrick’s Day (Ireland)', AC)]
    f2 = tabla(rows2, x2=170, size=14.5, label='Festivals')
    return [('Plans for the summer', f1, 'be going to + verbo: planes que ya has decidido.'),
            ('Celebrations', f2, 'Cada país tiene sus fiestas. ¿Qué fiesta de tu pueblo explicarías en inglés?')]


T = dict(
    n=12, id='plans-festivals', titulo='Holidays, plans and festivals', bloque='Culture', saberes=['A4', 'A2', 'C1', 'C2', 'B2'],
    objetivo='Hablar de planes con be going to, escribir un mensaje breve sobre las vacaciones y conocer fiestas de los países de habla inglesa comparándolas con las de la Región de Murcia.',
    flash=[
        'I’m going to + verbo.',
        'tomorrow, next week, next summer.',
        'Halloween, Bonfire Night, Thanksgiving, Christmas.',
        'Mensaje: Hi…! · texto · See you soon!',
        'Explica tus fiestas: Bando de la Huerta, Carthagineses y Romanos.',
    ],
    cero=[
        'Los planes del verano se cuentan con going to.',
        'Muchas fiestas británicas tienen comida típica, como las nuestras.',
        'Un diccionario ilustrado online sin registro te ayuda con palabras nuevas.',
    ],
    fondo=[
        ('Be going to', r'''<p>Para planes: <b>am / is / are + going to + verbo</b>.</p>
<p><i>Next summer I’m going to visit London. My parents are going to rent a boat in Mazarrón.</i></p>
<p>Pregunta: <i>What are you going to do this weekend?</i></p>'''),
        ('Festivals', r'''<p><b>Halloween</b> (31 de octubre): disfraces y <i>trick or treat</i>. <b>Bonfire Night</b> (5 de noviembre, Reino Unido): hogueras y fuegos artificiales. <b>Thanksgiving</b> (Estados Unidos): comida en familia. <b>Christmas</b>: los niños esperan regalos el 25 de diciembre.</p>
<p>En Cartagena se celebran <b>Carthagineses y Romanos</b> en septiembre, y en Murcia el <b>Bando de la Huerta</b> en primavera. <i>In the Bando de la Huerta people wear traditional clothes.</i></p>'''),
        ('Write a message', r'''<p><i>Hi Emma! Summer is coming! I’m going to go to the beach every day and I’m going to learn to sail. What are you going to do? See you soon! Love, Carla.</i></p>
<div class="box key"><b>Idea clave</b> Saludo, plan, pregunta y despedida: un mensaje completo.</div>'''),
    ],
    reel='i6p-t12-plans', sim=('futuro', 'Plans and predictions', 'Elige quién y qué va a hacer y forma la frase con going to.'),
    ejemplos=[
        dict(t='Going to', enun='Write a plan: «Mañana voy a jugar al fútbol».',
             sol='<p>I’m going to + play.</p><p class="sol-ok">Tomorrow I’m going to play football.</p>'),
        dict(t='Pregunta', enun='Ask your friend about his plans for Saturday.',
             sol='<p>What + are you going to do…?</p><p class="sol-ok">What are you going to do on Saturday?</p>'),
        dict(t='Mediación', enun='Explain in English to a visitor: «El Bando de la Huerta es una fiesta de Murcia con trajes tradicionales».',
             sol='<p>Frases cortas y sencillas.</p><p class="sol-ok">The Bando de la Huerta is a festival in Murcia. People wear traditional clothes.</p>'),
    ],
    test=[
        dict(q='We ___ going to visit the zoo.', o=[
            ('are', True, 'we → are.'),
            ('is', False, 'Con we es are.'),
            ('am', False, 'Solo con I.'),
            ('go', False, 'Falta be.')]),
        dict(q='She’s going ___ a cake.', o=[
            ('to make', True, 'going to + verbo.'),
            ('make', False, 'Falta to.'),
            ('to makes', False, 'Sin -s.'),
            ('making', False, 'No.')]),
        dict(q='Halloween is on…', o=[
            ('31st October', True, 'La víspera de Todos los Santos.'),
            ('25th December', False, 'Es Navidad.'),
            ('5th November', False, 'Es Bonfire Night.'),
            ('17th March', False, 'Es San Patricio.')]),
        dict(q='How do you finish a friendly message?', o=[
            ('See you soon!', True, 'Despedida informal.'),
            ('Dear Sir', False, 'Es un saludo formal.'),
            ('Once upon a time', False, 'Empieza un cuento.'),
            ('Turn left', False, 'Es una indicación.')]),
    ],
    trucos=['Next + tiempo = futuro: next week, next year.', 'Compara siempre las fiestas de allí con las de aquí.'],
    errores=['*I going to…', '*She’s going to plays.', 'Olvidar los signos de las preguntas.'],
    videos=[('Y-Idcas93f8', 'Months of the year song', 'FreddiesVilleVideos')],
    mas=r'''<p>Prepara una presentación en inglés sobre una fiesta de tu pueblo para un amigo extranjero. En ESO verás will para predicciones y el presente continuo para citas.</p>''',
)
