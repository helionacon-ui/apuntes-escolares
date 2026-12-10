from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Tengo', ['9'], AC), ('Quito', ['4'], C4), ('Quedan', ['5'], C6)], label='Restar es quitar', bw=110, gap=30, h=64, size=16)
    rows = [('Minuendo', 'el número grande · 9', AC), ('Sustraendo', 'lo que quito · 4', C4), ('Diferencia', 'lo que queda · 5', C6)]
    f2 = tabla(rows, w=360, x2=130, size=16, label='Partes de la resta')
    return [('Qué es restar', f1, 'Restar también sirve para saber cuánto falta o cuánto más hay.'),
            ('Cada número, su nombre', f2, 'Prueba: diferencia + sustraendo = minuendo.')]


T = dict(
    n=4, id='resta', titulo='La resta', bloque='Números', saberes=['A2', 'F1'],
    objetivo='Restar quitando o comparando cantidades, hacer restas mentales sencillas y restar en columna números de hasta tres cifras, también con llevadas, comprobando el resultado.',
    flash=[
        'Restar es quitar.',
        'Minuendo − sustraendo = diferencia.',
        'El número grande va arriba.',
        'Si arriba hay menos, pido una decena.',
        'Prueba: diferencia + sustraendo = minuendo.',
    ],
    cero=[
        'Tenías 10 cromos y regalas 3: te quedan 7.',
        'Tienes 8 € y el libro cuesta 12 €: te faltan 4 €.',
        '50 − 20 es como 5 − 2, con decenas.',
    ],
    fondo=[
        ('Restar', '<p><b>Restar</b> es quitar. 9 − 4 = 5. El número del que quitamos es el <b>minuendo</b>; lo que quitamos, el <b>sustraendo</b>; y lo que queda, la <b>diferencia</b>. También restamos para saber <b>cuánto falta</b> o <b>cuántos más</b> hay.</p>'),
        ('Restar en columna', '<p>El número mayor va <b>arriba</b>. Empezamos por las unidades. Si arriba hay un número más pequeño, <b>pedimos una decena</b> a la columna de al lado: 10 unidades más arriba y una decena menos en la columna siguiente.</p>'),
        ('Comprobar', '<p>Para saber si una resta está bien, haz la <b>prueba</b>: suma la diferencia y el sustraendo. Tiene que dar el minuendo.</p>\n<div class="box tip"><b>Truco</b> Para restar 9, resta 10 y suma 1: 35 − 9 = 25 + 1 = 26.</div>'),
    ],
    reel='m2p-t4-restar', sim=('resta', 'Resta en columna', 'Escribe dos números y mira la resta en columna con las llevadas y la prueba.'),
    ejemplos=[
        dict(t='Mental', enun='¿Cuánto es 70 − 30?',
             sol='<p>7 − 3 = 4 decenas.</p><p class="sol-ok">40</p>'),
        dict(t='Columna', enun='Resta: 352 − 127.',
             sol='<p>2 − 7 no se puede: pido una decena, 12 − 7 = 5. 4 − 2 = 2. 3 − 1 = 2.</p><p class="sol-ok">225</p>'),
        dict(t='Problema', enun='Había 45 globos y se escapan 12. ¿Cuántos quedan?',
             sol='<p>Quitar: restar.</p><p class="sol-ok">45 − 12 = 33 globos.</p>'),
    ],
    test=[
        dict(q='10 − 4 =', o=[
            ('6', True, 'Amigos del 10: 4 + 6.'),
            ('14', False, 'Eso es sumar.'),
            ('5', False, 'No.'),
            ('4', False, 'No.')]),
        dict(q='En una resta, lo que queda se llama…', o=[
            ('diferencia', True, 'El resultado.'),
            ('suma', False, 'Es de la suma.'),
            ('minuendo', False, 'Es el número grande.'),
            ('sustraendo', False, 'Es lo que quitas.')]),
        dict(q='En columna, el número mayor va…', o=[
            ('arriba', True, 'Es el minuendo.'),
            ('abajo', False, 'No.'),
            ('a la derecha', False, 'No.'),
            ('da igual', False, 'No.')]),
        dict(q='Prueba de 58 − 23 = 35:', o=[
            ('35 + 23 = 58', True, 'Diferencia + sustraendo.'),
            ('35 − 23', False, 'No.'),
            ('58 + 23', False, 'No.'),
            ('35 + 58', False, 'No.')]),
    ],
    trucos=['Grande arriba, pequeño abajo.', 'Comprueba siempre con una suma.'],
    errores=['Restar el pequeño del grande en cada columna sin pedir prestado.', 'Olvidar quitar la decena prestada.', 'Poner el número pequeño arriba.'],
    videos=[('T4kxTtdUuys', 'Las restas llevando para alumnos de Primaria', 'tekman Education')],
    mas='<p>Juega a las tiendas en casa: paga y calcula cuánto dinero te queda.</p>',
)
