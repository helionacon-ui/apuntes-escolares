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
    objetivo='Leer y escribir las notas en el pentagrama con clave de sol, conocer las figuras y sus silencios con su duración y leer ritmos sencillos.',
    flash=[
        'El pentagrama tiene 5 líneas y 4 espacios.',
        'Clave de sol: la nota de la segunda línea es Sol.',
        'Notas: Do, Re, Mi, Fa, Sol, La, Si.',
        'Redonda 4, blanca 2, negra 1, corchea ½.',
        'Cada figura tiene su silencio, que dura lo mismo.',
    ],
    cero=[
        'Una partitura es como un mapa de la música: dice qué notas tocar y cuánto dura cada una.',
        'Dos corcheas juntas duran lo mismo que una negra.',
        'El Do grave lleva una rayita debajo: una línea adicional.',
    ],
    fondo=[
        ('El pentagrama', r'''<p>La música se escribe en el <b>pentagrama</b>: 5 líneas y 4 espacios que se cuentan de abajo arriba. Al principio va la <b>clave de sol</b>, que se dibuja empezando en la segunda línea: ahí está la nota <b>Sol</b>.</p>
<p>Las notas suben por orden: Do (en una línea adicional inferior), Re (debajo de la primera línea), Mi (primera línea), Fa (primer espacio), Sol (segunda línea), La, Si, Do…</p>'''),
        ('Figuras y silencios', r'''<p>La forma de la nota indica su <b>duración</b>: <b>redonda</b> (4 tiempos), <b>blanca</b> (2), <b>negra</b> (1), <b>corchea</b> (½) y <b>semicorchea</b> (¼). Cada figura tiene su <b>silencio</b>, que dura lo mismo pero no suena.</p>
<p>Un <b>puntillo</b> detrás de una figura le suma la mitad de lo que vale: una blanca con puntillo dura 3 tiempos.</p>'''),
        ('Leer un ritmo', r'''<p>Para leer un ritmo, da palmadas: una por cada negra, una larga que dura dos pulsos para la blanca y dos rápidas para dos corcheas. Ayuda decir «ta» para la negra y «ti-ti» para dos corcheas.</p>
<div class="box tip"><b>Idea</b> Las notas en línea tienen la línea por el medio; las de espacio están entre dos líneas.</div>'''),
    ],
    reel='a6p-t8-notas', sim=('pentagrama', 'El pentagrama', 'Pulsa las teclas para oír cada nota y ver dónde se escribe. En el modo reto, adivina la nota que aparece.'),
    ejemplos=[
        dict(t='Sumar', enun='¿Cuántos tiempos suman una blanca, una negra y dos corcheas?',
             sol='<p>2 + 1 + ½ + ½.</p><p class="sol-ok">4 tiempos.</p>'),
        dict(t='Leer', enun='Una nota está en la primera línea del pentagrama, en clave de sol. ¿Cuál es?',
             sol='<p>La segunda línea es Sol; bajando: espacio Fa, primera línea Mi.</p><p class="sol-ok">Mi.</p>'),
        dict(t='Puntillo', enun='¿Cuánto dura una negra con puntillo?',
             sol='<p>Negra = 1; el puntillo suma la mitad, ½.</p><p class="sol-ok">1 y ½ tiempos.</p>'),
    ],
    test=[
        dict(q='¿Cuántas líneas tiene el pentagrama?', o=[
            ('5', True, 'Y 4 espacios.'),
            ('4', False, 'Esos son los espacios.'),
            ('6', False, 'No.'),
            ('7', False, 'Son 7 notas, no líneas.')]),
        dict(q='La blanca dura…', o=[
            ('2 tiempos', True, 'La mitad de la redonda.'),
            ('1 tiempo', False, 'Esa es la negra.'),
            ('4 tiempos', False, 'Esa es la redonda.'),
            ('medio tiempo', False, 'Esa es la corchea.')]),
        dict(q='En clave de sol, la segunda línea es…', o=[
            ('Sol', True, 'Por eso se llama así.'),
            ('Do', False, 'No.'),
            ('Mi', False, 'Esa es la primera.'),
            ('La', False, 'Es el segundo espacio.')]),
        dict(q='Dos corcheas duran lo mismo que…', o=[
            ('una negra', True, '½ + ½ = 1.'),
            ('una blanca', False, 'Harían falta cuatro.'),
            ('una redonda', False, 'Harían falta ocho.'),
            ('nada', False, 'No.')]),
    ],
    trucos=['Redonda 4, blanca 2, negra 1: cada figura es la mitad de la anterior.', 'Para Sol, piensa en el remolino de la clave en la segunda línea.'],
    errores=['Contar las líneas de arriba abajo.', 'Olvidar que los silencios también duran.', 'Confundir la blanca (hueca con plica) con la redonda (hueca sin plica).'],
    videos=[('aWAEaBDSjOs', 'La negra, la blanca y la redonda: figuras musicales', 'Smile and Learn - Español')],
    mas=r'''<p>Escribe en el pentagrama el principio de una canción que sepas tocar con la flauta. En ESO aprenderás la clave de fa y las alteraciones (sostenido y bemol).</p>''',
)
