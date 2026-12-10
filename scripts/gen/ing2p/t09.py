from svgs import *
from ._fig import tabla


def figs():
    rows = [('ball', 'pelota', AC), ('doll', 'muñeca', C3), ('kite', 'cometa', C4), ('car', 'coche', C6)]
    f1 = tabla([(a, b, c) for a, b, c in rows], w=360, x2=100, size=16, label='Toys')
    rows2 = [('I’ve got a…', 'tengo un…', AC), ('My favourite toy is…', 'mi juguete favorito es…', C3), ('Let’s play!', '¡vamos a jugar!', C6)]
    f2 = tabla([(a, b, c) for a, b, c in rows2], w=459, x2=222, size=16, label='Talk about toys')
    return [('Toys', f1, 'Toy = juguete.'),
            ('Talk about toys', f2, 'Comparte tus juguetes con los demás.')]


T = dict(
    n=9, id='toys', titulo='Toys', bloque='Play', saberes=['A5', 'A3', 'A4'],
    objetivo='Nombrar juguetes en inglés, decir qué juguetes tenemos y cuál es nuestro favorito.',
    flash=[
        'ball, doll, kite, car',
        'train, bike, teddy bear',
        'I’ve got a ball.',
        'My favourite toy is my bike.',
        'Let’s play!',
    ],
    cero=[
        'En la playa puedes volar una kite.',
        'Teddy bear = osito de peluche.',
        'Let’s play together = juguemos juntos.',
    ],
    fondo=[
        ('Toys', '<p><i>ball, doll, kite, car, train, plane, bike, teddy bear, yo-yo, puzzle</i>.</p>'),
        ('I’ve got…', '<p>Para decir lo que tienes: <i>I’ve got a red ball.</i> Para tu favorito: <i>My favourite toy is my teddy bear.</i></p>'),
        ('Let’s play!', '<p>Para invitar a jugar: <i>Let’s play!</i> Para compartir: <i>Here you are</i> (toma). Y para dar las gracias: <i>Thank you!</i></p>\n<div class="box tip"><b>Juego</b> Esconde un juguete y da pistas en inglés: «It’s small. It’s brown».</div>'),
    ],
    reel='i2p-t9-toys', sim=('toys', 'Toys', 'Mira el dibujo, escucha y elige el juguete.'),
    ejemplos=[
        dict(t='I’ve got', enun='Di: «Tengo una bici azul».',
             sol='<p>I’ve got + a + color + cosa.</p><p class="sol-ok">I’ve got a blue bike.</p>'),
        dict(t='Favourite', enun='Di cuál es tu juguete favorito.',
             sol='<p>My favourite toy is…</p><p class="sol-ok">My favourite toy is my ball.</p>'),
        dict(t='Invite', enun='¿Cómo invitas a jugar?',
             sol='<p>Let’s…</p><p class="sol-ok">Let’s play!</p>'),
    ],
    test=[
        dict(q='«Kite» es…', o=[
            ('cometa', True, 'Vuela con el viento.'),
            ('pelota', False, 'Es ball.'),
            ('coche', False, 'Es car.'),
            ('tren', False, 'Es train.')]),
        dict(q='Muñeca es…', o=[
            ('doll', True, 'Juguete.'),
            ('ball', False, 'Pelota.'),
            ('bike', False, 'Bici.'),
            ('car', False, 'Coche.')]),
        dict(q='«Let’s play!» significa…', o=[
            ('¡vamos a jugar!', True, 'Invitar.'),
            ('¡adiós!', False, 'No.'),
            ('¡silencio!', False, 'No.'),
            ('¡gracias!', False, 'No.')]),
        dict(q='«I’ve got a car» significa…', o=[
            ('tengo un coche', True, 'I’ve got = tengo.'),
            ('me gusta el coche', False, 'Es I like.'),
            ('es un coche', False, 'Es It’s a car.'),
            ('no tengo coche', False, 'No.')]),
    ],
    trucos=['I’ve got = tengo.', 'Let’s play!'],
    errores=['Decir «I have a ball» está bien, pero en esta guía usamos «I’ve got».', 'Olvidar «a»: I’ve got ball.', 'Poner el color detrás: a ball red.'],
    videos=[('wMWcBIAHOHY', 'Toys in English for kids', 'Baby Nenes')],
    mas='<p>Haz una lista en inglés de tus juguetes y dibuja tu favorito.</p>',
)
