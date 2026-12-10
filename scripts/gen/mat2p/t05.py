from svgs import *
from ._fig import tabla, flujo


def figs():
    rows = [('2 × 3', '2 + 2 + 2 = 6', AC), ('5 × 2', '5 + 5 = 10', C3), ('10 × 4', '10 + 10 + 10 + 10 = 40', C6)]
    f1 = tabla(rows, w=380, x2=90, size=16, label='Multiplicar es sumar lo mismo')
    rows2 = [('× 2', '2, 4, 6, 8, 10, 12, 14, 16, 18, 20', AC), ('× 5', '5, 10, 15, 20, 25, 30, 35, 40, 45, 50', C4), ('× 10', '10, 20, 30, 40, 50, 60, 70, 80, 90, 100', C6)]
    f2 = tabla(rows2, w=440, x2=60, size=14, label='Tablas fáciles')
    return [('Sumas repetidas', f1, 'Se lee «tres veces dos» o «dos por tres».'),
            ('Tres tablas para empezar', f2, 'La del 10: añade un 0. La del 5: acaba en 0 o en 5.')]


T = dict(
    n=5, id='multiplicacion', titulo='Empezamos a multiplicar', bloque='Números', saberes=['A3', 'D1'],
    objetivo='Entender la multiplicación como suma de números iguales, usar el signo ×, aprender las tablas del 2, 3, 4, 5 y 10 y resolver problemas sencillos.',
    flash=[
        'Multiplicar es sumar el mismo número varias veces.',
        '3 veces 2 = 2 + 2 + 2 = 3 × 2 = 6.',
        'Signo: × (por).',
        'Tablas del 2, 5 y 10: las más fáciles.',
        'El orden no cambia el resultado.',
    ],
    cero=[
        'Un triciclo tiene 3 ruedas; 2 triciclos, 6 ruedas.',
        'Tus dos manos tienen 2 × 5 = 10 dedos.',
        'Las monedas de 10 céntimos se cuentan de 10 en 10.',
    ],
    fondo=[
        ('Sumar lo mismo', '<p>Si sumamos el mismo número varias veces, podemos <b>multiplicar</b>: 4 + 4 + 4 = <b>3 × 4</b> = 12. Se lee «tres por cuatro». El signo es <b>×</b>.</p>'),
        ('Las tablas', '<p>Las <b>tablas</b> son series: la del 2 va de 2 en 2, la del 5 de 5 en 5 y la del 10 de 10 en 10. Después vienen la del 3 y la del 4. Se aprenden contando, cantando y jugando.</p>'),
        ('Filas y columnas', '<p>Si colocamos objetos en <b>filas</b> iguales, multiplicamos para contarlos rápido: 3 filas de 5 = 3 × 5 = 15. Y da igual el orden: 5 × 3 también es 15.</p>\n<div class="box tip"><b>Truco</b> La tabla del 10: pon un 0 detrás. 7 × 10 = 70.</div>'),
    ],
    reel='m2p-t5-multiplicar', sim=('tablas', 'Filas y tablas', 'Cambia las filas y cuántos hay en cada una. Mira la suma y la multiplicación. Luego haz el reto.'),
    ejemplos=[
        dict(t='Suma a multiplicación', enun='Escribe como multiplicación: 5 + 5 + 5 + 5.',
             sol='<p>Cuatro veces cinco.</p><p class="sol-ok">4 × 5 = 20</p>'),
        dict(t='Tabla', enun='¿Cuánto es 6 × 2?',
             sol='<p>Seis veces dos: 2, 4, 6, 8, 10, 12.</p><p class="sol-ok">12</p>'),
        dict(t='Problema', enun='Hay 4 coches y cada uno tiene 4 ruedas. ¿Cuántas ruedas hay?',
             sol='<p>4 veces 4.</p><p class="sol-ok">4 × 4 = 16 ruedas.</p>'),
    ],
    test=[
        dict(q='3 + 3 + 3 + 3 es igual a…', o=[
            ('4 × 3', True, 'Cuatro veces tres.'),
            ('3 × 3', False, 'Hay cuatro treses.'),
            ('3 + 4', False, 'No.'),
            ('4 + 3', False, 'No.')]),
        dict(q='5 × 10 =', o=[
            ('50', True, 'Añade un 0.'),
            ('15', False, 'Eso es sumar.'),
            ('510', False, 'No.'),
            ('5', False, 'No.')]),
        dict(q='2 × 8 =', o=[
            ('16', True, 'Ocho veces dos.'),
            ('10', False, 'Eso es 2 + 8.'),
            ('28', False, 'No.'),
            ('14', False, 'Es 2 × 7.')]),
        dict(q='El signo de multiplicar es…', o=[
            ('×', True, 'Se lee «por».'),
            ('+', False, 'Es sumar.'),
            ('−', False, 'Es restar.'),
            ('=', False, 'Es igual.')]),
    ],
    trucos=['×10: pon un 0.', '×5: acaba en 0 o en 5.'],
    errores=['Sumar en vez de multiplicar: 3 × 4 = 7.', 'Saltarse un número al contar la tabla.', 'Pensar que 2 × 5 y 5 × 2 dan distinto.'],
    videos=[('WES-u3UPDRA', 'La multiplicación: aprende a multiplicar con el aprendiz de brujo', 'Smile and Learn - Español')],
    mas='<p>Canta con tu familia la tabla del 2 mientras subís las escaleras de dos en dos.</p>',
)
