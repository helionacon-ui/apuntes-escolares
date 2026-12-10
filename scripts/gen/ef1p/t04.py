from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = tabla([('Mirar', 'a dónde quiero lanzar', AC), ('Brazo atrás', 'para coger fuerza', C3), ('Soltar', 'hacia el objetivo', C4)], w=360, x2=135, size=16, label='Lanzar')
    f2 = tabla([('Mirar la pelota', 'siempre', AC), ('Manos preparadas', 'como una cesta', C3), ('Abrazar', 'la pelota al pecho', C6)], w=367, x2=183, size=16, label='Atrapar')
    return [('Lanzar', f1, 'Mide la fuerza: ni mucha ni poca.'),
            ('Atrapar', f2, 'Empieza con pelotas blandas.')]


T = dict(
    n=4, id='lanzar', titulo='Lanzar y atrapar', bloque='Habilidades', saberes=['C1', 'C2'],
    objetivo='Lanzar pelotas y otros objetos midiendo la fuerza y la dirección, y atraparlos con las manos.',
    flash=[
        'Mira el objetivo.',
        'Brazo atrás y suelta.',
        'Mide la fuerza.',
        'Atrapa con las manos como una cesta.',
        'Pasar a un compañero.',
    ],
    cero=[
        'Lanzar bolas de papel a una papelera.',
        'Jugar a pasarse la pelota en la playa.',
        'Los bolos: lanzar rodando.',
    ],
    fondo=[
        ('Lanzar', '<p>Para <b>lanzar</b>, primero <b>miramos</b> a dónde queremos que llegue, llevamos el <b>brazo atrás</b> y <b>soltamos</b> la pelota hacia el objetivo. Podemos lanzar con una mano o con dos, por arriba o rodando.</p>'),
        ('Atrapar', '<p>Para <b>atrapar</b>, <b>miramos la pelota</b> todo el rato, ponemos las manos como una <b>cesta</b> y la <b>abrazamos</b> contra el pecho.</p>'),
        ('Pasar', '<p>Al <b>pasar</b> la pelota a un compañero, la lanzamos <b>suave</b> y a sus manos. Así el juego es más divertido para todos.</p>\n<div class="box tip"><b>Juego</b> Pon una cesta en el suelo y prueba a encestar calcetines enrollados desde distintas distancias.</div>'),
    ],
    reel='e1p-t4-lanzar', sim=('lanzar', 'Encesta la pelota', 'Cambia la fuerza y la altura del lanzamiento hasta meterla en la cesta.'),
    ejemplos=[
        dict(t='Fuerza', enun='Tu lanzamiento se queda corto. ¿Qué cambias?',
             sol='<p>Más lejos.</p><p class="sol-ok">Lanzo con un poco más de fuerza.</p>'),
        dict(t='Atrapar', enun='¿Cómo pones las manos para atrapar?',
             sol='<p>Forma.</p><p class="sol-ok">Como una cesta, mirando la pelota.</p>'),
        dict(t='Pasar', enun='¿Cómo pasas la pelota a un compañero pequeño?',
             sol='<p>Sin hacer daño.</p><p class="sol-ok">Suave y a las manos.</p>'),
    ],
    test=[
        dict(q='Antes de lanzar, miro…', o=[
            ('el objetivo', True, 'A dónde va.'),
            ('el cielo', False, 'No.'),
            ('mis pies', False, 'No.'),
            ('nada', False, 'No.')]),
        dict(q='Para atrapar, miro…', o=[
            ('la pelota', True, 'Todo el rato.'),
            ('a otro lado', False, 'No.'),
            ('al suelo', False, 'No.'),
            ('al público', False, 'No.')]),
        dict(q='Si se pasa de largo, lanzo…', o=[
            ('más suave', True, 'Menos fuerza.'),
            ('más fuerte', False, 'No.'),
            ('con los ojos cerrados', False, 'No.'),
            ('igual', False, 'No.')]),
        dict(q='Un pase bueno es…', o=[
            ('suave y a las manos', True, 'Fácil de atrapar.'),
            ('muy fuerte a la cara', False, 'No.'),
            ('lejos del compañero', False, 'No.'),
            ('al suelo', False, 'No.')]),
    ],
    trucos=['Mira, brazo atrás, suelta.', 'Manos como una cesta.'],
    errores=['Cerrar los ojos al atrapar.', 'Lanzar demasiado fuerte.', 'Lanzar sin mirar si hay alguien.'],
    videos=[('ecQQpPaN2qA', 'Educación física: lanzar y atrapar', 'Kenyo Jumpa')],
    mas='<p>Juega con tu familia a pasaros una pelota contando cuántos pases seguidos hacéis sin que caiga.</p>',
)
