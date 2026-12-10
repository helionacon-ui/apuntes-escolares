from svgs import *
from ._fig import tabla


def figs():
    b = ''
    W, x0 = 40, 60
    def fila(s, y, c=FG):
        return ''.join(txt(x0 + (5 - len(s) + k) * W + W / 2, y, s[k], c, 26, 'middle', True) for k in range(len(s)))
    b += txt(x0 + 1 * W + W / 2, 22, '1', C4, 14, 'middle', True) + txt(x0 + 2 * W + W / 2, 22, '1', C4, 14, 'middle', True) + txt(x0 + 3 * W + W / 2, 22, '1', C4, 14, 'middle', True)
    b += fila('4386', 56) + fila('2758', 94) + txt(x0 - 4, 94, '+', FG, 26, 'middle', True)
    b += line(x0 - 20, 106, x0 + 5 * W, 106, FG, 2) + fila('7144', 142, AC)
    b += txt(330, 60, 'llevadas', C4, 13, 'start', True) + txt(330, 142, 'suma o total', AC, 13, 'start', True) + txt(330, 80, 'sumandos', MU, 13, 'start')
    f1 = svg(450, 160, b, 'Sumar en columna')
    rows = [('Minuendo', '7 144', AC), ('Sustraendo', '− 2 758', C4), ('Diferencia', '4 386', C6), ('Prueba', '4 386 + 2 758 = 7 144', C3)]
    f2 = tabla(rows, x2=140, size=15, label='Partes de la resta')
    return [('Unidades con unidades', f1, 'Se empieza por las unidades, a la derecha. Si pasa de 9, te llevas una a la columna siguiente.'),
            ('Restar y comprobar', f2, 'Para comprobar una resta, suma la diferencia y el sustraendo: debe dar el minuendo.')]


T = dict(
    n=2, id='suma-resta', titulo='Sumar y restar', bloque='Números', saberes=['A2', 'F1'],
    objetivo='Sumar y restar números de hasta seis cifras con llevadas, calcular mentalmente, estimar el resultado y comprobar las restas.',
    flash=[
        'Se colocan unidades debajo de unidades.',
        'Se empieza por la derecha.',
        'Si una columna pasa de 9, te llevas 1.',
        'Resta: minuendo − sustraendo = diferencia.',
        'Prueba de la resta: diferencia + sustraendo = minuendo.',
    ],
    cero=[
        'Si tienes 35 € y te gastas 12 €, te quedan 23 €.',
        'Para sumar 298 + 150, piensa 300 + 150 − 2.',
        'Antes de calcular, estima: 4 386 + 2 758 es más o menos 4 400 + 2 800 = 7 200.',
    ],
    fondo=[
        ('Sumar en columna', r'''<p>Coloca los números con las <b>unidades debajo de las unidades</b>. Suma de derecha a izquierda. Si una columna da 10 o más, escribe las unidades y <b>llévate</b> la decena a la columna siguiente.</p>
<p>La suma tiene propiedades útiles: el orden no cambia el resultado (<b>conmutativa</b>) y puedes agrupar como quieras (<b>asociativa</b>): 25 + 38 + 75 = (25 + 75) + 38 = 138.</p>'''),
        ('Restar con llevadas', r'''<p>En la resta, si arriba hay una cifra menor que abajo, <b>pides prestada</b> una decena: el 4 de arriba se convierte en 14 y, en la columna siguiente, restas una más. Para comprobar, suma la diferencia y el sustraendo.</p>'''),
        ('Cálculo mental y estimación', r'''<p>Redondear ayuda: 498 + 237 ≈ 500 + 237 = 737, y quitas 2: 735. <b>Estimar</b> antes de calcular te avisa si te has equivocado mucho.</p>
<div class="box tip"><b>Ánimo</b> Equivocarse es parte de aprender: revisa columna a columna sin prisa.</div>'''),
    ],
    reel='m4p-t2-sumar', sim=('suma', 'Suma y resta en columna', 'Escribe dos números y elige suma o resta. Verás la operación en columna con las llevadas en rojo.'),
    ejemplos=[
        dict(t='Problema', enun='Un tren lleva 1 275 viajeros. En Murcia suben 348. ¿Cuántos van ahora?',
             sol='<p>Suben: sumamos. 1 275 + 348.</p><p class="sol-ok">1 623 viajeros.</p>'),
        dict(t='Resta', enun='Calcula 5 030 − 1 476 y compruébalo.',
             sol='<p>Con llevadas: 5 030 − 1 476 = 3 554.</p><p class="sol-ok">3 554. Prueba: 3 554 + 1 476 = 5 030 ✓</p>'),
        dict(t='Mental', enun='Calcula de cabeza 199 + 245.',
             sol='<p>199 es casi 200: 200 + 245 = 445, y quitamos 1.</p><p class="sol-ok">444.</p>'),
    ],
    test=[
        dict(q='2 468 + 1 357 =', o=[
            ('3 825', True, 'Con tres llevadas.'),
            ('3 715', False, 'Faltan llevadas.'),
            ('3 815', False, 'Revisa las decenas.'),
            ('4 825', False, 'No.')]),
        dict(q='9 000 − 3 250 =', o=[
            ('5 750', True, 'Prueba: 5 750 + 3 250 = 9 000.'),
            ('6 750', False, 'Revisa los millares.'),
            ('5 850', False, 'No.'),
            ('6 250', False, 'No.')]),
        dict(q='En la resta, el número que se quita es el…', o=[
            ('sustraendo', True, 'Va abajo.'),
            ('minuendo', False, 'Es el de arriba.'),
            ('cociente', False, 'Es de la división.'),
            ('producto', False, 'Es de la multiplicación.')]),
        dict(q='La mejor estimación de 3 980 + 2 010 es…', o=[
            ('unos 6 000', True, '4 000 + 2 000.'),
            ('unos 5 000', False, 'No.'),
            ('unos 7 000', False, 'No.'),
            ('unos 600', False, 'No.')]),
    ],
    trucos=['Estima antes, comprueba después.', 'Sumar 99 es sumar 100 y quitar 1.'],
    errores=['Colocar mal las columnas.', 'Olvidar la llevada.', 'Restar la cifra pequeña a la grande en cada columna, sin pedir prestado.'],
    videos=[('obyObKSixaE', 'Suma llevando para niños', 'Karla M.')],
    mas=r'''<p>En el supermercado, intenta calcular de cabeza el total de tres productos antes de llegar a la caja.</p>''',
)
