from svgs import *
from ._fig import tabla


def figs():
    rows = [('Hello! / Hi!', 'hola', AC), ('Goodbye! / Bye!', 'adiós', C3), ('Good morning!', 'buenos días', C4), ('Good night!', 'buenas noches', C6)]
    f1 = tabla([(a, b, c) for a, b, c in rows], w=360, x2=174, size=16, label='Greetings')
    rows2 = [('What’s your name?', 'I’m Ana.', AC), ('How are you?', 'I’m fine, thank you.', C3), ('How old are you?', 'I’m seven.', C4)]
    f2 = tabla([(a, b, c) for a, b, c in rows2], w=403, x2=193, size=16, label='Questions')
    return [('Greetings', f1, 'Saluda siempre con una sonrisa.'),
            ('Questions', f2, 'Pregunta y responde con frases cortas.')]


T = dict(
    n=1, id='hello', titulo='Hello! What’s your name?', bloque='Me', saberes=['A3', 'A4', 'A1', 'A2'],
    objetivo='Saludar y despedirse en inglés, decir el nombre, cómo estás y la edad.',
    flash=[
        'Hello! = ¡Hola!',
        'Goodbye! = ¡Adiós!',
        'What’s your name? — I’m…',
        'How are you? — I’m fine.',
        'How old are you? — I’m seven.',
    ],
    cero=[
        'En inglés, «hi» es un saludo corto y amistoso.',
        'Thank you = gracias. Please = por favor.',
        'Muchas personas en el mundo hablan inglés.',
    ],
    fondo=[
        ('Greetings', '<p>Para saludar decimos <i>Hello!</i> o <i>Hi!</i>. Por la mañana: <i>Good morning!</i> Para despedirnos: <i>Goodbye!</i> o <i>Bye!</i> Antes de dormir: <i>Good night!</i></p>'),
        ('My name is…', '<p>Para preguntar el nombre: <i>What’s your name?</i> Respondemos: <i>I’m Pablo</i> o <i>My name is Pablo</i>. Para preguntar cómo estás: <i>How are you?</i> — <i>I’m fine, thank you.</i></p>'),
        ('How old are you?', '<p>Para decir la edad: <i>How old are you?</i> — <i>I’m seven.</i> (tengo siete años). ¡En inglés se dice «soy siete»!</p>\n<div class="box tip"><b>Juego</b> Saluda en inglés a tu familia por la mañana durante una semana.</div>'),
    ],
    reel='i2p-t1-hello', sim=('hello', 'Hello!', 'Elige qué dirías en inglés en cada situación.'),
    ejemplos=[
        dict(t='Name', enun='Responde: What’s your name?',
             sol='<p>I’m + tu nombre.</p><p class="sol-ok">I’m Lucía.</p>'),
        dict(t='Age', enun='Responde: How old are you?',
             sol='<p>I’m + edad.</p><p class="sol-ok">I’m seven.</p>'),
        dict(t='Goodbye', enun='¿Qué dices al salir del cole?',
             sol='<p>Despedida.</p><p class="sol-ok">Goodbye! / Bye!</p>'),
    ],
    test=[
        dict(q='«Hello» significa…', o=[
            ('hola', True, 'Saludo.'),
            ('adiós', False, 'Es goodbye.'),
            ('gracias', False, 'Es thank you.'),
            ('por favor', False, 'Es please.')]),
        dict(q='How are you? —', o=[
            ('I’m fine, thank you.', True, 'Bien, gracias.'),
            ('I’m Ana.', False, 'Es tu nombre.'),
            ('I’m seven.', False, 'Es tu edad.'),
            ('Goodbye.', False, 'Es adiós.')]),
        dict(q='«Good night» se dice…', o=[
            ('antes de dormir', True, 'Buenas noches.'),
            ('al despertar', False, 'Es good morning.'),
            ('al comer', False, 'No.'),
            ('en clase', False, 'No.')]),
        dict(q='«How old are you?» pregunta…', o=[
            ('la edad', True, 'Cuántos años.'),
            ('el nombre', False, 'Es what’s your name.'),
            ('el color', False, 'No.'),
            ('la hora', False, 'No.')]),
    ],
    trucos=['I’m + nombre. I’m + edad.', 'Hello al llegar, goodbye al irte.'],
    errores=['Decir «I have seven years» para la edad.', 'Confundir good morning y good night.', 'Olvidar «thank you».'],
    videos=[('arlp4bhjHn8', "Hello! What's your name? (song)", 'ABC KIDS')],
    mas='<p>Aprende una canción de saludo en inglés y cántala con tu familia.</p>',
)
