from svgs import *
from ._fig import tabla


def figs():
    rows = [('It’s sunny', 'hace sol', AC), ('It’s rainy', 'llueve', C2), ('It’s windy', 'hace viento', C3), ('It’s cloudy', 'está nublado', C4), ('It’s hot / cold', 'hace calor / frío', C6)]
    f1 = tabla(rows, x2=130, size=15, label='The weather')
    rows2 = [('T-shirt · shorts', 'camiseta · pantalón corto', AC), ('jumper · coat', 'jersey · abrigo', C3), ('trainers · boots', 'deportivas · botas', C4), ('hat · scarf', 'gorro · bufanda', C6)]
    f2 = tabla(rows2, x2=150, size=15, label='Clothes')
    return [('What’s the weather like?', f1, 'En Cartagena casi siempre it’s sunny.'),
            ('What are you wearing?', f2, 'I’m wearing a red jumper.')]


T = dict(
    n=9, id='clothes-weather', titulo='Clothes and weather', bloque='The world around us', saberes=['A4', 'A5', 'A6'],
    objetivo='Hablar del tiempo que hace, nombrar la ropa y decir lo que alguien lleva puesto o está haciendo ahora con el presente continuo.',
    flash=[
        'What’s the weather like? — It’s sunny.',
        'I’m wearing a T-shirt and shorts.',
        'She’s wearing a coat.',
        'am / is / are + -ing = ahora mismo.',
        'Put on your coat! It’s cold.',
    ],
    cero=[
        'En verano en la Región: it’s hot and sunny.',
        'Si llueve: I’m wearing my boots.',
        'Look! It’s raining!',
    ],
    fondo=[
        ('The weather', r'''<p><i>What’s the weather like today?</i> — <i>It’s sunny / cloudy / windy / rainy / snowy. It’s hot / cold.</i> Ahora mismo: <i>It’s raining. It’s snowing.</i></p>'''),
        ('Clothes', r'''<p><i>T-shirt, shirt, jumper, jacket, coat, dress, skirt, trousers, shorts, jeans, socks, shoes, trainers, boots, hat, cap, scarf</i>. Ojo: <i>trousers, shorts, jeans</i> van siempre en plural.</p>'''),
        ('Right now: -ing', r'''<p>Para lo que pasa <b>ahora</b>: <b>am / is / are + verbo-ing</b>. <i>I’m wearing jeans. He’s playing. They’re running.</i> Pregunta: <i>What are you wearing?</i></p>
<div class="box tip"><b>Juego</b> Uno describe la ropa de alguien de la clase: «She’s wearing a blue jumper…» y los demás adivinan.</div>'''),
    ],
    reel='i3p-t9-weather', sim=('now', 'What are you wearing?', 'Elige quién, qué ropa y qué tiempo hace, y escucha la frase en presente continuo.'),
    ejemplos=[
        dict(t='Weather', enun='Translate: «Hoy hace viento y frío».',
             sol='<p>It’s + adjetivo.</p><p class="sol-ok">It’s windy and cold today.</p>'),
        dict(t='Wearing', enun='Say what you are wearing now.',
             sol='<p>I’m wearing…</p><p class="sol-ok">I’m wearing a white T-shirt, jeans and trainers.</p>'),
        dict(t='-ing', enun='Complete: Look! The children ___ (play).',
             sol='<p>They → are + -ing.</p><p class="sol-ok">The children are playing.</p>'),
    ],
    test=[
        dict(q='It’s cold. Put on your…', o=[
            ('coat', True, 'Abrigo.'),
            ('shorts', False, 'Para el calor.'),
            ('sandals', False, 'Para el calor.'),
            ('T-shirt', False, 'No abriga.')]),
        dict(q='She ___ wearing a dress.', o=[
            ('is', True, 'She → is.'),
            ('are', False, 'No.'),
            ('am', False, 'No.'),
            ('has', False, 'No.')]),
        dict(q='«Llueve» is…', o=[
            ('It’s raining', True, 'Ahora mismo.'),
            ('It’s sunny', False, 'Hace sol.'),
            ('It’s windy', False, 'Hace viento.'),
            ('It’s hot', False, 'Hace calor.')]),
        dict(q='What are you ___? — A jumper.', o=[
            ('wearing', True, 'Llevar puesto.'),
            ('wear', False, 'Falta -ing.'),
            ('wears', False, 'No.'),
            ('weather', False, 'Es el tiempo.')]),
    ],
    trucos=['Ahora mismo = am/is/are + -ing.', 'Trousers, siempre plural.'],
    errores=['Decir *She wearing (sin is).', 'Confundir weather y wear.', 'Decir *a trouser.'],
    videos=[('rD6FRDd9Hew', "How's the weather?", 'Super Simple Songs - Kids Songs'), ('GuxXMrFR3rc', 'What are you wearing? Clothes song', 'Easy Vocabulary Song')],
    mas=r'''<p>Mira el tiempo cada mañana durante una semana y apúntalo en inglés en un calendario.</p>''',
)
