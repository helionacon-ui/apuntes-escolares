from svgs import *
from ._fig import tabla


def figs():
    b = ''
    base, sp = 120, 12
    for l in range(5):
        b += line(20, base - l * sp, 420, base - l * sp, FG, 1.2)
    b += txt(42, base + 6, '𝄞', FG, 58)
    notas = ['Do', 'Re', 'Mi', 'Fa', 'Sol', 'La', 'Si', 'Do']
    for i, n in enumerate(notas):
        st = i - 2
        x = 95 + i * 42
        y = base - st * sp / 2
        if st == -2:
            b += line(x - 14, base + sp, x + 14, base + sp, FG, 1.2)
        b += f'<ellipse cx="{x}" cy="{y}" rx="8" ry="6" fill="{AC}" transform="rotate(-20 {x} {y})"/>'
        b += txt(x, base + 40, n, AC, 13, 'middle', True)
    f1 = svg(440, 175, b, 'Las notas en clave de sol')
    rows = [('Redonda', '4 tiempos', C4), ('Blanca', '2 tiempos', C3), ('Negra', '1 tiempo', AC), ('Corchea', 'medio tiempo', C2), ('Semicorchea', 'un cuarto de tiempo', C5)]
    f2 = tabla(rows, x2=150, size=15, label='Figuras musicales')
    return [('Notas en el pentagrama', f1, 'Las notas van subiendo: línea, espacio, línea, espacio…'),
            ('Cuánto dura cada figura', f2, 'Cada figura dura la mitad que la anterior. Cada una tiene su silencio.')]


T = dict(
    n=8, id='partitura', titulo='Notas y figuras musicales', bloque='Creación e interpretación', saberes=['B5'],
    objetivo='Conocer el pentagrama y la clave de sol, nombrar las siete notas y leer las figuras redonda, blanca, negra y corchea con sus silencios.',
    flash=[
        'Pentagrama: 5 líneas y 4 espacios.',
        'Clave de sol: el Sol está en la segunda línea.',
        'Do, Re, Mi, Fa, Sol, La, Si.',
        'Redonda 4, blanca 2, negra 1, corchea ½.',
        'Silencio: tiempo en que no se suena.',
    ],
    cero=[
        'Las notas suben como una escalera: línea, espacio, línea…',
        'Dos corcheas duran lo mismo que una negra.',
        'Decimos «ta» para la negra y «ti-ti» para dos corcheas.',
    ],
    fondo=[
        ('El pentagrama', r'''<p>La música se escribe en el <b>pentagrama</b>: cinco líneas y cuatro espacios que se cuentan <b>de abajo arriba</b>. Al principio va la <b>clave de sol</b>, que empieza en la segunda línea: allí está la nota <b>Sol</b>.</p>
<p>Las siete notas son <b>Do, Re, Mi, Fa, Sol, La, Si</b>. Mi está en la primera línea; Fa, en el primer espacio; Sol, en la segunda línea…</p>'''),
        ('Las figuras', r'''<p>La forma de la nota dice cuánto <b>dura</b>: <b>redonda</b> (4 tiempos), <b>blanca</b> (2), <b>negra</b> (1) y <b>corchea</b> (medio). Cada figura tiene su <b>silencio</b>, que dura lo mismo pero no suena.</p>'''),
        ('Leer ritmos', r'''<p>Da una palmada por cada negra («ta»), dos rápidas por dos corcheas («ti-ti») y una palmada sosteniendo dos pulsos por la blanca («ta-a»).</p>
<div class="box tip"><b>Truco</b> «Mi Sol Si Re Fa» son las notas en las líneas, de abajo arriba.</div>'''),
    ],
    reel='a4p-t8-notas', sim=('pentagrama', 'El pentagrama', 'Pulsa las teclas para oír cada nota y ver dónde se escribe. En el modo reto, adivina la nota que aparece.'),
    ejemplos=[
        dict(t='Sumar', enun='¿Cuántos tiempos suman una blanca y dos negras?',
             sol='<p>2 + 1 + 1.</p><p class="sol-ok">4 tiempos.</p>'),
        dict(t='Notas', enun='¿Qué nota va después de Fa?',
             sol='<p>Do, Re, Mi, Fa…</p><p class="sol-ok">Sol.</p>'),
        dict(t='Ritmo', enun='Escribe con «ta» y «ti-ti»: negra, dos corcheas, negra, negra.',
             sol='<p>Una sílaba por sonido.</p><p class="sol-ok">ta, ti-ti, ta, ta.</p>'),
    ],
    test=[
        dict(q='¿Cuántas líneas tiene el pentagrama?', o=[
            ('5', True, 'Y 4 espacios.'),
            ('4', False, 'Son los espacios.'),
            ('7', False, 'Son las notas.'),
            ('3', False, 'No.')]),
        dict(q='La blanca dura…', o=[
            ('2 tiempos', True, 'La mitad que la redonda.'),
            ('1 tiempo', False, 'Es la negra.'),
            ('4 tiempos', False, 'Es la redonda.'),
            ('medio tiempo', False, 'Es la corchea.')]),
        dict(q='En clave de sol, la segunda línea es…', o=[
            ('Sol', True, 'Por eso se llama así.'),
            ('Do', False, 'No.'),
            ('Mi', False, 'Es la primera línea.'),
            ('La', False, 'No.')]),
        dict(q='Dos corcheas duran lo mismo que…', o=[
            ('una negra', True, '½ + ½ = 1.'),
            ('una blanca', False, 'No.'),
            ('una redonda', False, 'No.'),
            ('nada', False, 'No.')]),
    ],
    trucos=['Las líneas: Mi, Sol, Si, Re, Fa.', 'Redonda 4, blanca 2, negra 1.'],
    errores=['Contar las líneas de arriba abajo.', 'Olvidar que el silencio también cuenta.', 'Confundir blanca y redonda.'],
    videos=[('aWAEaBDSjOs', 'La negra, la blanca y la redonda: figuras musicales', 'Smile and Learn - Español')],
    mas=r'''<p>Inventa un ritmo de cuatro tiempos con negras y corcheas y tócalo con palmas y pies.</p>''',
)
