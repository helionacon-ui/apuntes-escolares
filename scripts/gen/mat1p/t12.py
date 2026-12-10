from svgs import *
from ._fig import tabla, flujo


def figs():
    rows = [('Perro', '■■■■■■ · 6', AC), ('Gato', '■■■■ · 4', C4), ('Pez', '■■ · 2', C2), ('Pájaro', '■■■ · 3', C6)]
    f1 = tabla(rows, w=380, x2=90, size=15, label='Pictograma: mascota favorita')
    rows2 = [('Seguro', 'siempre pasa: mañana saldrá el sol', AC), ('Posible', 'puede pasar: sacar un 6 en el dado', C3), ('Imposible', 'nunca pasa: sacar un 7 en un dado', C4)]
    f2 = tabla(rows2, w=430, x2=100, size=15, label='¿Pasará?')
    return [('Contar y dibujar los datos', f1, 'Cada cuadradito es un voto.'),
            ('Seguro, posible o imposible', f2, 'En los juegos de dados casi todo es posible.')]


T = dict(
    n=12, id='datos', titulo='Datos y gráficos', bloque='Datos y azar', saberes=['E1', 'E2', 'F2'],
    objetivo='Hacer preguntas a la clase, contar las respuestas, anotarlas en tablas, pictogramas y gráficos de barras sencillos, y distinguir sucesos seguros, posibles e imposibles.',
    flash=[
        'Pregunta → cuenta → tabla → gráfico.',
        'Pictograma: dibujos para contar.',
        'Gráfico de barras: la más alta gana.',
        'Seguro, posible, imposible.',
        'Cada voto cuenta igual.',
    ],
    cero=[
        'Podéis votar en clase el juego del recreo.',
        'Cuantos más dibujos, más votos.',
        'Sacar un 7 en un dado normal es imposible.',
    ],
    fondo=[
        ('Recoger datos', '<p>Hacemos una <b>pregunta</b> a la clase («¿cuál es tu fruta favorita?») y <b>contamos</b> las respuestas con palitos: IIII. Después las ponemos en una <b>tabla</b>.</p>'),
        ('Gráficos', '<p>En un <b>pictograma</b>, cada dibujo es un voto. En un <b>gráfico de barras</b>, cada barra sube tanto como votos tiene. Así vemos rápido qué tiene <b>más</b> y qué tiene <b>menos</b>.</p>'),
        ('¿Pasará?', '<p>Un suceso es <b>seguro</b> si siempre pasa, <b>posible</b> si puede pasar o no, e <b>imposible</b> si nunca pasa.</p>\n<div class="box tip"><b>Encuesta</b> Pregunta a tu familia su color favorito y haz un pictograma.</div>'),
    ],
    reel='m1p-t12-datos', sim=('datos', 'Votamos mascota', 'Cambia los votos de cada mascota y mira el gráfico de barras.'),
    ejemplos=[
        dict(t='Leer', enun='En el pictograma, ¿qué mascota tiene más votos?',
             sol='<p>Cuenta los dibujos.</p><p class="sol-ok">El perro, con 6.</p>'),
        dict(t='Total', enun='¿Cuántos votos hay en total? (6, 4, 2 y 3)',
             sol='<p>Suma todos.</p><p class="sol-ok">6 + 4 + 2 + 3 = 15 votos.</p>'),
        dict(t='Azar', enun='Lanzas una moneda. ¿Es seguro, posible o imposible que salga cara?',
             sol='<p>Puede salir cara o cruz.</p><p class="sol-ok">Posible.</p>'),
    ],
    test=[
        dict(q='En un pictograma, cada dibujo es…', o=[
            ('un voto', True, 'Se cuentan.'),
            ('un color', False, 'No.'),
            ('un número al azar', False, 'No.'),
            ('nada', False, 'No.')]),
        dict(q='En un gráfico de barras, la barra más alta…', o=[
            ('tiene más votos', True, 'Sube más.'),
            ('tiene menos', False, 'Al revés.'),
            ('no importa', False, 'Sí importa.'),
            ('es la primera', False, 'No siempre.')]),
        dict(q='Sacar un 9 en un dado normal es…', o=[
            ('imposible', True, 'El dado llega al 6.'),
            ('seguro', False, 'No.'),
            ('posible', False, 'No.'),
            ('fácil', False, 'No.')]),
        dict(q='Que mañana amanezca es…', o=[
            ('seguro', True, 'Siempre pasa.'),
            ('imposible', False, 'No.'),
            ('posible', False, 'Pasa seguro.'),
            ('raro', False, 'No.')]),
    ],
    trucos=['Pregunta, cuenta, dibuja.', 'Barra más alta = más votos.'],
    errores=['Contar dos veces el mismo voto.', 'Dibujos de distinto tamaño en el pictograma.', 'Confundir posible y seguro.'],
    videos=[('ytExXjzYY8Q', 'Organizar datos: gráfico de barras y pictograma', 'Patico De Hule')],
    mas='<p>Haz una encuesta en tu familia sobre la comida favorita y dibuja un gráfico de barras.</p>',
)
