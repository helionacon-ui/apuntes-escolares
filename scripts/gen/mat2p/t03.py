from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Juntar', ['3 + 4'], AC), ('Contar', ['todos'], C3), ('Resultado', ['7'], C6)], label='Sumar es juntar', bw=110, gap=30, h=64, size=16)
    rows = [('1 4 7', '', MU), ('+ 2 3 8', '', MU), ('3 8 5', '7 + 8 = 15: escribo 5 y me llevo 1', C4)]
    f2 = tabla(rows, w=420, x2=110, size=16, label='Suma con llevada')
    return [('Qué es sumar', f1, 'Los números que se suman se llaman sumandos; el resultado, suma.'),
            ('En columna', f2, 'Unidades debajo de unidades y decenas debajo de decenas.')]


T = dict(
    n=3, id='suma', titulo='La suma', bloque='Números', saberes=['A2', 'F1'],
    objetivo='Sumar juntando cantidades, hacer sumas mentales sencillas y sumar en columna números de hasta tres cifras con llevadas.',
    flash=[
        'Sumar es juntar o añadir.',
        'Sumandos + sumandos = suma.',
        'En columna: unidades con unidades.',
        'Si pasa de 9, «me llevo una».',
        'El orden no cambia el resultado.',
    ],
    cero=[
        'Tienes 5 canicas y te dan 3: ahora tienes 8.',
        '7 + 3 = 10: ¡los amigos del 10!',
        '20 + 30 es como 2 + 3, pero con decenas.',
    ],
    fondo=[
        ('Sumar', '<p><b>Sumar</b> es juntar o añadir. 4 + 5 = 9. Los números que sumamos son los <b>sumandos</b> y el resultado es la <b>suma</b>. Da igual el orden: 4 + 5 = 5 + 4.</p>'),
        ('Cálculo mental', '<p>Aprende los <b>amigos del 10</b>: 1 + 9, 2 + 8, 3 + 7, 4 + 6, 5 + 5. Para sumar decenas: 30 + 40 = 70 (3 + 4 = 7, y añadimos el 0).</p>'),
        ('Sumar en columna', '<p>Colocamos <b>unidades debajo de unidades</b> y <b>decenas debajo de decenas</b>. Empezamos por las unidades. Si salen 10 o más, escribimos las unidades y <b>nos llevamos una</b> a la columna de la izquierda.</p>\n<div class="box tip"><b>Truco</b> Escribe la llevada pequeñita arriba para no olvidarla.</div>'),
    ],
    reel='m2p-t3-sumar', sim=('suma', 'Suma en columna', 'Escribe dos números y mira la suma en columna con las llevadas en rojo.'),
    ejemplos=[
        dict(t='Mental', enun='¿Cuánto es 6 + 4 + 5?',
             sol='<p>Primero los amigos del 10: 6 + 4 = 10.</p><p class="sol-ok">10 + 5 = 15</p>'),
        dict(t='Columna', enun='Suma: 256 + 127.',
             sol='<p>6 + 7 = 13: escribo 3 y me llevo 1. 5 + 2 + 1 = 8. 2 + 1 = 3.</p><p class="sol-ok">383</p>'),
        dict(t='Problema', enun='En el autobús van 23 niños y suben 15 más. ¿Cuántos van ahora?',
             sol='<p>Juntar: sumar.</p><p class="sol-ok">23 + 15 = 38 niños.</p>'),
    ],
    test=[
        dict(q='8 + 2 =', o=[
            ('10', True, 'Amigos del 10.'),
            ('9', False, 'No.'),
            ('11', False, 'No.'),
            ('6', False, 'Eso es restar.')]),
        dict(q='40 + 30 =', o=[
            ('70', True, '4 + 3 = 7 decenas.'),
            ('7', False, 'Falta el 0.'),
            ('43', False, 'No.'),
            ('700', False, 'No.')]),
        dict(q='Al sumar 8 + 5 en las unidades, escribo…', o=[
            ('3 y me llevo 1', True, '8 + 5 = 13.'),
            ('13', False, 'Solo cabe una cifra.'),
            ('1 y me llevo 3', False, 'Al revés.'),
            ('5', False, 'No.')]),
        dict(q='El resultado de una suma se llama…', o=[
            ('suma', True, 'O total.'),
            ('resta', False, 'No.'),
            ('sumando', False, 'Son los números que se suman.'),
            ('diferencia', False, 'Es de la resta.')]),
    ],
    trucos=['Amigos del 10: 1+9, 2+8, 3+7, 4+6, 5+5.', 'Empieza siempre por las unidades.'],
    errores=['Olvidar la llevada.', 'Colocar mal las columnas.', 'Empezar por la izquierda.'],
    videos=[('obyObKSixaE', 'Suma llevando para niños', 'Karla M.')],
    mas='<p>Cuando vayas a comprar, suma con tu familia el precio de dos cosas.</p>',
)
