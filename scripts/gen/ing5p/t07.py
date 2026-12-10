from svgs import *
from ._fig import tabla


def figs():
    rows = [('I am', 'wearing a T-shirt', AC), ('He / She is', 'wearing a coat', C2), ('We / They are', 'wearing shorts', C3), ('Negativa', 'I’m not wearing a hat', C4), ('Pregunta', 'Are you wearing a scarf?', C5)]
    f1 = tabla(rows, x2=140, size=15, label='Present continuous')
    rows2 = [('sunny ☀', 'T-shirt, shorts, cap', C4), ('rainy 🌧', 'raincoat, boots, umbrella', C2), ('cold ❄', 'coat, scarf, gloves', AC), ('windy 🌬', 'jacket', C3), ('hot', 'sandals, sunglasses', C5)]
    f2 = tabla(rows2, x2=120, size=15, label='Weather and clothes')
    return [('Right now!', f1, 'be + verbo-ing: lo que está pasando ahora.'),
            ('What’s the weather like?', f2, 'It’s sunny in Cartagena most days of the year!')]


T = dict(
    n=7, id='clothes-weather', titulo='Clothes and weather', bloque='The world around us', saberes=['A4', 'A5', 'A6'],
    objetivo='Describir el tiempo atmosférico y la ropa y contar lo que alguien está haciendo o llevando en este momento con el presente continuo.',
    flash=[
        'What’s the weather like? It’s sunny / rainy / cloudy / windy / cold / hot.',
        'Present continuous: am / is / are + -ing.',
        'I’m wearing jeans and a jumper.',
        'run → running · swim → swimming · dance → dancing.',
        'Seasons: spring, summer, autumn, winter.',
    ],
    cero=[
        'Present simple = siempre. Present continuous = ahora mismo.',
        'En verano en Murcia it’s very hot.',
        'Jumper es jersey en inglés británico.',
    ],
    fondo=[
        ('The weather', r'''<p><i>It’s sunny. It’s cloudy. It’s raining. It’s windy. It’s snowing. It’s hot. It’s cold.</i></p>
<p>En la Región de Murcia hay muchos días de sol, pero a veces llega la gota fría con mucha lluvia: <i>It’s raining heavily</i>.</p>'''),
        ('Present continuous', r'''<p>Para lo que pasa <b>ahora</b>: <b>am / is / are + verbo-ing</b>.</p>
<p><i>Look! It’s raining. My brother is playing football. We are watching a film.</i></p>
<p>Ortografía: <i>make → making</i> (quita la e), <i>swim → swimming</i> (dobla la consonante), <i>play → playing</i>.</p>
<div class="box trap"><b>Cuidado</b> No olvides el verbo be: *She wearing → <i>She is wearing</i>.</div>'''),
        ('Clothes', r'''<p><i>T-shirt, shirt, jumper, jacket, coat, dress, skirt, trousers, jeans, shorts, socks, shoes, trainers, boots, hat, cap, scarf, gloves.</i></p>
<p><i>Today it’s cold, so I’m wearing a coat, a scarf and gloves.</i></p>'''),
    ],
    reel='i5p-t7-weather', sim=('now', 'What are they doing?', 'Elige el sujeto y el verbo y forma la frase en presente continuo.'),
    ejemplos=[
        dict(t='Weather', enun='Translate: «Hoy hace viento y está nublado».',
             sol='<p>It’s + adjetivo.</p><p class="sol-ok">Today it’s windy and cloudy.</p>'),
        dict(t='-ing', enun='Write the -ing form: run, dance, read.',
             sol='<p>Dobla n; quita e; añade -ing.</p><p class="sol-ok">running, dancing, reading.</p>'),
        dict(t='Now', enun='Describe what you are wearing now.',
             sol='<p>I’m wearing + ropa.</p><p class="sol-ok">I’m wearing jeans, a blue jumper and trainers.</p>'),
    ],
    test=[
        dict(q='Look! The children ___ in the park.', o=[
            ('are playing', True, 'Ahora mismo: are + -ing.'),
            ('play', False, 'Eso es rutina.'),
            ('is playing', False, 'Children es plural.'),
            ('playing', False, 'Falta are.')]),
        dict(q='It’s cold. Put on your ___.', o=[
            ('coat', True, 'Abrigo.'),
            ('shorts', False, 'Son para el calor.'),
            ('sandals', False, 'Son para el calor.'),
            ('sunglasses', False, 'Son para el sol.')]),
        dict(q='swim → ___', o=[
            ('swimming', True, 'Se dobla la m.'),
            ('swiming', False, 'Falta una m.'),
            ('swimeing', False, 'No.'),
            ('swimms', False, 'No.')]),
        dict(q='What’s the weather like? —', o=[
            ('It’s sunny.', True, 'Describe el tiempo.'),
            ('It’s Monday.', False, 'Eso es el día.'),
            ('It’s three o’clock.', False, 'Eso es la hora.'),
            ('I’m fine.', False, 'Eso responde a How are you?')]),
    ],
    trucos=['Look! y now te avisan de que va presente continuo.', 'Mira por la ventana cada mañana y di el tiempo en inglés.'],
    errores=['Olvidar am/is/are.', '*swiming, *danceing.', 'Confundir weather (tiempo atmosférico) con time (hora).'],
    videos=[('GuxXMrFR3rc', 'What are you wearing? Clothes song', 'Easy Vocabulary Song'), ('rD6FRDd9Hew', "How's the weather?", 'Super Simple Songs - Kids Songs')],
    mas=r'''<p>Presenta el tiempo de la semana como en la tele, con un mapa de la Región. En ESO compararás el presente simple y el continuo.</p>''',
)
