from svgs import *
from ._fig import tabla


def figs():
    b = ''
    for k in range(5):
        y = 40 + k * 14
        b += line(20, y, 520, y, FG, 1.3)
    b += txt(42, 104, '𝄞', FG, 62, 'middle')
    notas = ['Do', 'Re', 'Mi', 'Fa', 'Sol', 'La', 'Si', 'Do']
    for i, n in enumerate(notas):
        x = 110 + i * 54
        y = 110 - i * 7
        if i == 0:
            b += line(x - 14, 110, x + 14, 110, FG, 1.3)
        b += f'<ellipse cx="{x}" cy="{y}" rx="8" ry="6" fill="{AC}" transform="rotate(-20 {x} {y})"/>' + txt(x, 140, n, AC, 13, 'middle', True)
    f1 = svg(540, 155, b, 'La escala de Do en clave de sol')
    rows = [('Pentagrama', '5 líneas y 4 espacios; se cuentan de abajo arriba', AC), ('Clave de sol', 'nace en la 2.ª línea: esa línea es Sol', C2), ('Clave de fa', 'en 4.ª línea: para sonidos graves', C3),
            ('Líneas adicionales', 'para notas por encima o debajo (Do central)', C4), ('Alteraciones', 'sostenido ♯ sube, bemol ♭ baja, becuadro ♮ anula', C5), ('Intervalo', 'distancia entre dos notas: Do-Mi = 3.ª', C6)]
    f2 = tabla(rows, x2=140, size=12, label='Elementos de la escritura musical')
    return [('Notas en el pentagrama', f1, 'Cuanto más arriba en el pentagrama, más aguda es la nota.'),
            ('Escribir música', f2, 'La clave dice qué nota corresponde a cada línea.')]


T = dict(
    n=2, id='pentagrama', titulo='Pentagrama, notas y claves', bloque='Lenguaje musical', saberes=['B1', 'B2'],
    objetivo='Leer y escribir notas en el pentagrama en clave de sol, conocer la clave de fa, las líneas adicionales y las alteraciones, y calcular intervalos sencillos.',
    flash=[
        'Siete notas: do, re, mi, fa, sol, la, si.',
        'Pentagrama: 5 líneas, 4 espacios, de abajo arriba.',
        'Clave de sol en 2.ª línea; clave de fa en 4.ª.',
        '♯ sube medio tono; ♭ baja medio tono; ♮ anula.',
        'Intervalo: se cuentan las dos notas: Do-Sol = 5.ª.',
    ],
    cero=[
        'Las notas se escriben en una «escalera» de líneas.',
        'Arriba suena agudo; abajo, grave.',
        'Con siete nombres se escribe toda la música.',
    ],
    fondo=[
        ('Pentagrama y clave', r'''<p>El <b>pentagrama</b> tiene cinco líneas y cuatro espacios que se numeran de abajo arriba. La <b>clave</b>, al principio, fija el nombre de una línea: la <b>clave de sol</b> (instrumentos agudos, voz, flauta) indica que la segunda línea es Sol; la <b>clave de fa en cuarta</b> (piano mano izquierda, violonchelo, bajo), que la cuarta línea es Fa. En clave de sol, las líneas son Mi, Sol, Si, Re, Fa y los espacios Fa, La, Do, Mi.</p>'''),
        ('Líneas adicionales y alteraciones', r'''<p>Para notas más agudas o más graves que el pentagrama se añaden <b>líneas adicionales</b>: el <b>Do central</b> va en la primera línea adicional por debajo en clave de sol. Las <b>alteraciones</b> modifican la altura: <b>sostenido</b> (♯) sube un semitono, <b>bemol</b> (♭) lo baja y <b>becuadro</b> (♮) devuelve la nota a su altura natural. Si aparecen al principio forman la <b>armadura</b>.</p>'''),
        ('Intervalos', r'''<p>Un <b>intervalo</b> es la distancia entre dos notas. Se cuenta incluyendo las dos: Do-Re es una 2.ª, Do-Mi una 3.ª, Do-Fa una 4.ª, Do-Sol una 5.ª, Do-Do una 8.ª (octava). Entre Mi-Fa y Si-Do hay un <b>semitono</b>; entre las demás notas seguidas, un <b>tono</b>.</p>
<div class="box trap"><b>Cuidado</b> El intervalo Do-Sol no es una «4.ª» por haber cuatro pasos: se cuentan las notas, Do-Re-Mi-Fa-Sol = 5.ª.</div>'''),
    ],
    reel='mu2-t2-pentagrama', sim=('pentagrama', 'Lee y toca notas', 'Pulsa una nota del teclado: la verás en el pentagrama y la oirás. Luego, prueba el modo reto.'),
    ejemplos=[
        dict(t='Leer', enun='En clave de sol, ¿qué nota hay en la tercera línea? ¿Y en el segundo espacio?',
             sol='<p>Líneas: Mi, Sol, Si, Re, Fa. Espacios: Fa, La, Do, Mi.</p><p class="sol-ok">Tercera línea: Si. Segundo espacio: La.</p>'),
        dict(t='Intervalos', enun='Calcula: Re-La, Mi-Sol, Fa-Fa (agudo).',
             sol='<p>Cuenta incluyendo las dos notas.</p><p class="sol-ok">Re-La: 5.ª. Mi-Sol: 3.ª. Fa-Fa: 8.ª.</p>'),
        dict(t='Alteraciones', enun='¿Qué nota suena igual que Fa♯ en el piano?',
             sol='<p>Fa♯ es la tecla negra entre Fa y Sol.</p><p class="sol-ok">Sol♭ (son notas enarmónicas).</p>'),
    ],
    test=[
        dict(q='La clave de sol se coloca en…', o=[
            ('la 2.ª línea', True, 'Esa línea es Sol.'),
            ('la 4.ª línea', False, 'Esa es la de fa.'),
            ('el 1.º espacio', False, 'No.'),
            ('la 3.ª línea', False, 'No.')]),
        dict(q='El sostenido…', o=[
            ('sube la nota un semitono', True, '♯.'),
            ('baja un semitono', False, 'Eso es el bemol.'),
            ('anula la alteración', False, 'Eso es el becuadro.'),
            ('alarga la nota', False, 'Eso es el puntillo.')]),
        dict(q='Do-Fa es una…', o=[
            ('4.ª', True, 'Do-Re-Mi-Fa.'),
            ('3.ª', False, 'Cuenta las dos notas.'),
            ('5.ª', False, 'Do-Sol.'),
            ('2.ª', False, 'Do-Re.')]),
        dict(q='Entre Mi y Fa hay…', o=[
            ('un semitono', True, 'Como entre Si y Do.'),
            ('un tono', False, 'No.'),
            ('dos tonos', False, 'No.'),
            ('una octava', False, 'No.')]),
    ],
    trucos=['Líneas en clave de sol: Mi-Sol-Si-Re-Fa.', 'Espacios: Fa-La-Do-Mi.', 'Semitonos naturales: Mi-Fa y Si-Do.'],
    errores=['Contar las líneas de arriba abajo.', 'Olvidar contar la primera nota en el intervalo.', 'Confundir ♯ y ♭.'],
    videos=[('aWAEaBDSjOs', 'La negra, la blanca y la redonda: figuras musicales', 'Smile and Learn - Español')],
    mas=r'''<p>Escribe en el pentagrama una melodía de ocho notas que conozcas (por ejemplo, el inicio del «Himno de la alegría») y tócala en el teclado del simulador.</p>''',
)
