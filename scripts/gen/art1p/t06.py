from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = tabla([('1', 'un dibujo', AC), ('2', 'otro un poco distinto', C3), ('3', 'otro más', C4), ('Muy rápido', '¡parece que se mueve!', C6)], w=360, x2=126, size=16, label='Cómo se mueven los dibujos')
    f2 = tabla([('Sentado', 'en mi sitio', AC), ('En silencio', 'para oír', C3), ('Poco rato', 'las pantallas cansan', C4), ('Con la familia', 'y luego hablamos', C6)], w=366, x2=164, size=16, label='Ver películas')
    return [('Cómo se mueven los dibujos', f1, 'Nuestro ojo junta las imágenes.'),
            ('Ver películas', f2, 'Elige películas para tu edad.')]


T = dict(
    n=6, id='animacion', titulo='Dibujos que se mueven', bloque='Imagen y movimiento', saberes=['B4', 'A1'],
    objetivo='Descubrir que los dibujos animados son muchos dibujos seguidos, crear una animación sencilla y ver películas de forma adecuada.',
    flash=[
        'Los dibujos animados son muchos dibujos.',
        'Cada dibujo cambia un poquito.',
        'Muy rápido: ¡se mueven!',
        'Plastilina foto a foto: stop motion.',
        'Pantallas: poco rato y en familia.',
    ],
    cero=[
        'Un libro de esquinas dibujadas se anima al pasar las hojas.',
        'Algunas películas se hacen con muñecos de plastilina.',
        'En el cine vemos dibujos animados en grande.',
    ],
    fondo=[
        ('Muchos dibujos', '<p>Los <b>dibujos animados</b> son muchos dibujos, cada uno un poquito distinto del anterior. Si los vemos <b>muy rápido</b>, nuestro ojo los junta y ¡parece que se mueven!</p>'),
        ('Haz tu animación', '<p>Dibuja en la esquina de las hojas de un cuaderno una pelota, cada vez un poco más arriba. Pasa las hojas deprisa: ¡la pelota bota! También se pueden hacer fotos a muñecos de plastilina moviéndolos poco a poco: es el <b>stop motion</b>.</p>'),
        ('Ver películas', '<p>Vemos películas para nuestra edad, <b>poco rato</b> y mejor en <b>familia</b>. Después hablamos: ¿qué nos ha gustado?, ¿qué personaje elegirías?</p>\n<div class="box tip"><b>Taller</b> Haz un taumatropo: un círculo con un pájaro en un lado y una jaula en el otro. Gíralo rápido con dos gomas.</div>'),
    ],
    reel='a1p-t6-animacion', sim=('anima', 'Anima el sol', 'Pulsa «Animar» y elige la velocidad. Mira los cinco dibujos debajo.'),
    ejemplos=[
        dict(t='Cómo', enun='¿Por qué parece que se mueven los dibujos animados?',
             sol='<p>Muchos dibujos.</p><p class="sol-ok">Porque vemos muchos dibujos un poco distintos muy rápido.</p>'),
        dict(t='Stop motion', enun='¿Cómo se anima un muñeco de plastilina?',
             sol='<p>Foto a foto.</p><p class="sol-ok">Se mueve un poquito y se hace una foto, muchas veces.</p>'),
        dict(t='Pantallas', enun='¿Cómo vemos películas?',
             sol='<p>Buenas costumbres.</p><p class="sol-ok">Poco rato, para nuestra edad y mejor en familia.</p>'),
    ],
    test=[
        dict(q='Los dibujos animados son…', o=[
            ('muchos dibujos seguidos', True, 'Rápidos.'),
            ('un solo dibujo', False, 'No.'),
            ('fotos de verdad siempre', False, 'No.'),
            ('cuadros quietos', False, 'No.')]),
        dict(q='Para que algo se mueva, cada dibujo…', o=[
            ('cambia un poquito', True, 'Poco a poco.'),
            ('es igual', False, 'No se movería.'),
            ('es muy distinto', False, 'Daría saltos.'),
            ('está en blanco', False, 'No.')]),
        dict(q='El stop motion se hace con…', o=[
            ('fotos de muñecos', True, 'Foto a foto.'),
            ('solo música', False, 'No.'),
            ('pintura en la pared', False, 'No.'),
            ('agua', False, 'No.')]),
        dict(q='Las pantallas…', o=[
            ('poco rato', True, 'Descansa los ojos.'),
            ('todo el día', False, 'No.'),
            ('a oscuras', False, 'No.'),
            ('antes de dormir', False, 'No.')]),
    ],
    trucos=['Muchos dibujos rápidos = movimiento.', 'Cada dibujo cambia un poquito.'],
    errores=['Hacer cambios muy grandes entre dibujos.', 'Ver pantallas mucho rato.', 'Pensar que los dibujos animados se mueven solos.'],
    videos=[('uWA4ZBaVZyA', 'Cómo construir un taumatropo paso a paso', 'Kids & Teens online')],
    mas='<p>Haz un libro animado en la esquina de un cuaderno viejo.</p>',
)
