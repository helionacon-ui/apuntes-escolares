from svgs import *
from ._fig import tabla


def figs():
    rows = [('It’s sunny.', 'hace sol', AC), ('It’s rainy.', 'llueve', C3), ('It’s windy.', 'hace viento', C4), ('It’s cold.', 'hace frío', C6)]
    f1 = tabla([(a, b, c) for a, b, c in rows], w=360, x2=135, size=16, label='Weather')
    rows2 = [('T-shirt', 'camiseta', AC), ('coat', 'abrigo', C3), ('shoes', 'zapatos', C4), ('hat · cap', 'sombrero · gorra', C6)]
    f2 = tabla([(a, b, c) for a, b, c in rows2], w=360, x2=116, size=16, label='Clothes')
    return [('Weather', f1, 'En Cartagena hay muchos días sunny.'),
            ('Clothes', f2, 'Si hace sol, ponte cap.')]


T = dict(
    n=10, id='weather', titulo='Clothes and weather', bloque='Weather', saberes=['A5', 'A3', 'A4'],
    objetivo='Decir qué tiempo hace en inglés y nombrar la ropa que nos ponemos según el tiempo.',
    flash=[
        'sunny, rainy, windy, cloudy, snowy',
        'hot, cold',
        'T-shirt, shorts, trousers, coat',
        'shoes, hat, cap, scarf',
        'I’m wearing a coat.',
    ],
    cero=[
        'What’s the weather like? = ¿qué tiempo hace?',
        'En verano llevamos shorts.',
        'En invierno, coat y scarf.',
    ],
    fondo=[
        ('The weather', '<p><i>What’s the weather like?</i> — <i>It’s sunny</i> (hace sol), <i>rainy</i> (llueve), <i>cloudy</i> (nublado), <i>windy</i> (viento), <i>snowy</i> (nieva), <i>hot</i> (calor), <i>cold</i> (frío).</p>'),
        ('Clothes', '<p><i>T-shirt</i> (camiseta), <i>shorts</i> (pantalón corto), <i>trousers</i> (pantalón), <i>dress</i> (vestido), <i>jumper</i> (jersey), <i>coat</i> (abrigo), <i>shoes</i> (zapatos), <i>hat</i>, <i>cap</i>, <i>scarf</i> (bufanda).</p>'),
        ('I’m wearing…', '<p>Para decir qué llevas puesto: <i>I’m wearing a T-shirt and shorts.</i> Si llueve: <i>a raincoat and boots</i>.</p>\n<div class="box tip"><b>Rutina</b> Cada mañana mira por la ventana y di qué tiempo hace en inglés.</div>'),
    ],
    reel='i1p-t10-weather', sim=('weather', 'What’s the weather like?', 'Elige el tiempo y mira qué ropa te pones.'),
    ejemplos=[
        dict(t='Weather', enun='Hace sol. ¿Cómo lo dices?',
             sol='<p>It’s…</p><p class="sol-ok">It’s sunny.</p>'),
        dict(t='Clothes', enun='Llueve. ¿Qué te pones?',
             sol='<p>Ropa para la lluvia.</p><p class="sol-ok">a raincoat and boots</p>'),
        dict(t='Wearing', enun='Di: «Llevo una camiseta».',
             sol='<p>I’m wearing…</p><p class="sol-ok">I’m wearing a T-shirt.</p>'),
    ],
    test=[
        dict(q='«Rainy» es…', o=[
            ('lluvioso', True, 'Rain = lluvia.'),
            ('soleado', False, 'Es sunny.'),
            ('ventoso', False, 'Es windy.'),
            ('frío', False, 'Es cold.')]),
        dict(q='Abrigo es…', o=[
            ('coat', True, 'Para el frío.'),
            ('cap', False, 'Gorra.'),
            ('shoes', False, 'Zapatos.'),
            ('dress', False, 'Vestido.')]),
        dict(q='It’s hot. Me pongo…', o=[
            ('shorts', True, 'Ropa fresca.'),
            ('a scarf', False, 'Es para el frío.'),
            ('a coat', False, 'Es para el frío.'),
            ('gloves', False, 'Para el frío.')]),
        dict(q='«I’m wearing» significa…', o=[
            ('llevo puesto', True, 'Ropa.'),
            ('me gusta', False, 'No.'),
            ('tengo frío', False, 'No.'),
            ('compro', False, 'No.')]),
    ],
    trucos=['It’s + tiempo.', 'I’m wearing + ropa.'],
    errores=['Decir «It’s sun» en vez de «It’s sunny».', 'Confundir cap (gorra) y coat (abrigo).', 'Decir «a trousers»: trousers va sin «a».'],
    videos=[('rD6FRDd9Hew', "How's the weather?", 'Super Simple Songs - Kids Songs'), ('GuxXMrFR3rc', 'What are you wearing? Clothes song', 'Easy Vocabulary Song')],
    mas='<p>Haz un calendario del tiempo de una semana y dibuja el tiempo cada día con su palabra en inglés.</p>',
)
