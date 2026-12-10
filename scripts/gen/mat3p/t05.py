from svgs import *
from ._fig import tabla


def figs():
    b = ''
    for k in range(4):
        b += f'<rect x="{20 + k * 70}" y="20" width="70" height="40" fill="{AC if k < 3 else "none"}" fill-opacity=".45" stroke="{FG}"/>'
    b += txt(330, 47, '3/4', AC, 22, 'middle', True)
    b += txt(150, 85, 'numerador 3: partes que cojo', FG, 13) + txt(150, 105, 'denominador 4: partes iguales en total', FG, 13)
    f1 = svg(380, 118, b, 'Tres cuartos')
    rows = [('1/2', 'un medio (la mitad)', AC), ('1/3', 'un tercio', C2), ('1/4', 'un cuarto', C3), ('1/5', 'un quinto', C4), ('1/10', 'un décimo', C5)]
    f2 = tabla(rows, x2=80, size=15, label='Cómo se leen')
    return [('Partes de un todo', f1, 'Las partes tienen que ser iguales.'),
            ('Nombres de las fracciones', f2, 'A partir del 11 se dice «onceavos», «doceavos»…')]


T = dict(
    n=5, id='fracciones', titulo='Las fracciones', bloque='Números', saberes=['A4'],
    objetivo='Leer, escribir y representar fracciones sencillas, compararlas con dibujos y calcular la fracción de una cantidad.',
    flash=[
        'Una fracción indica partes iguales de un todo.',
        'Numerador arriba (las que cojo), denominador abajo (las que hay).',
        '1/2 un medio, 1/3 un tercio, 1/4 un cuarto.',
        'Con el mismo denominador, es mayor la de mayor numerador.',
        'Fracción de una cantidad: divide entre el denominador y multiplica por el numerador.',
    ],
    cero=[
        'Si partes una pizza en 8 trozos y te comes 3, has comido 3/8.',
        'Media hora es 1/2 de hora: 30 minutos.',
        'Un cuarto de kilo de tomates son 250 gramos.',
    ],
    fondo=[
        ('Qué es una fracción', r'''<p>Una <b>fracción</b> indica cuántas <b>partes iguales</b> cogemos de un todo. En <b>3/4</b>, el <b>denominador</b> (4) dice en cuántas partes se divide y el <b>numerador</b> (3), cuántas cogemos. Se lee «tres cuartos».</p>'''),
        ('Comparar', r'''<p>Con el <b>mismo denominador</b>, es mayor la que tiene mayor numerador: 3/5 &gt; 2/5. Con el <b>mismo numerador</b>, es mayor la de menor denominador: 1/3 &gt; 1/5, porque si repartes entre menos, toca más. Si el numerador y el denominador son iguales, la fracción vale <b>1</b>: 4/4 es la unidad entera.</p>'''),
        ('Fracción de una cantidad', r'''<p>Para calcular <b>3/4 de 20</b>: divide 20 entre 4 = 5 (un cuarto) y multiplica por 3 = <b>15</b>.</p>
<div class="box tip"><b>Truco</b> Dibuja una barra y pártela: casi todos los problemas de fracciones se ven mejor.</div>'''),
    ],
    reel='m3p-t5-fracciones', sim=('compara', 'Compara dos fracciones', 'Mueve los deslizadores y mira qué fracción es mayor en las barras.'),
    ejemplos=[
        dict(t='Leer', enun='Una tableta tiene 12 onzas y te comes 5. ¿Qué fracción has comido? ¿Cuánto queda?',
             sol='<p>5 de 12 partes.</p><p class="sol-ok">5/12; quedan 7/12.</p>'),
        dict(t='Cantidad', enun='En una clase de 24 alumnos, 1/3 va al comedor. ¿Cuántos son?',
             sol='<p>24 : 3 = 8.</p><p class="sol-ok">8 alumnos.</p>'),
        dict(t='Comparar', enun='¿Qué es más: 1/2 de una pizza o 1/4 de la misma pizza?',
             sol='<p>Mismo numerador: menor denominador, trozo mayor.</p><p class="sol-ok">1/2 es más.</p>'),
    ],
    test=[
        dict(q='En 2/5, el denominador es…', o=[
            ('5', True, 'Las partes en total.'),
            ('2', False, 'Es el numerador.'),
            ('7', False, 'No.'),
            ('10', False, 'No.')]),
        dict(q='¿Qué fracción es mayor?', o=[
            ('4/6', True, 'Mismo denominador, más partes.'),
            ('1/6', False, 'Menor.'),
            ('2/6', False, 'Menor.'),
            ('3/6', False, 'Menor.')]),
        dict(q='La mitad de 18 es…', o=[
            ('9', True, '18 : 2.'),
            ('6', False, 'Es un tercio.'),
            ('36', False, 'Es el doble.'),
            ('8', False, 'No.')]),
        dict(q='3/3 es igual a…', o=[
            ('1 unidad entera', True, 'Todas las partes.'),
            ('0', False, 'No.'),
            ('3', False, 'No.'),
            ('la mitad', False, 'No.')]),
    ],
    trucos=['Denominador = «de cuántas», numerador = «cuántas cojo».', 'Fracción de un número: divide abajo, multiplica arriba.'],
    errores=['Dibujar partes desiguales.', 'Pensar que 1/5 es mayor que 1/3 porque 5 es mayor.', 'Confundir numerador y denominador.'],
    videos=[('Y-gx7CReA4E', 'Las fracciones para niños', 'Smile and Learn - Español')],
    mas=r'''<p>En la cocina, busca recetas con «medio litro» o «un cuarto de kilo» y averigua cuánto es.</p>''',
)
