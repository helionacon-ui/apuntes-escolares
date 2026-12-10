from svgs import *
from ._fig import tabla, flujo


def figs():
    rows = [('4', 'decenas → 40', AC), ('3', 'unidades → 3', C6)]
    f1 = tabla(rows, w=300, x2=50, size=16, label='El número 43')
    rows2 = [('1.º', 'primero', AC), ('2.º', 'segundo', C2), ('3.º', 'tercero', C3), ('4.º', 'cuarto', C4), ('5.º', 'quinto', C5)]
    f2 = tabla(rows2, w=240, x2=60, size=16, label='Ordinales')
    return [('Decenas y unidades', f1, '10 unidades hacen 1 decena.'),
            ('Para decir el puesto', f2, 'Si llegas el segundo, tu puesto es el 2.º.')]


T = dict(
    n=1, id='numeros', titulo='Los números hasta el 99', bloque='Números', saberes=['A1', 'D1'],
    objetivo='Contar, leer y escribir números hasta el 99, saber cuántas decenas y unidades tienen y usar los números ordinales.',
    flash=[
        '10 unidades = 1 decena.',
        '43 = 4 decenas y 3 unidades.',
        'Se lee: cuarenta y tres.',
        'Después del 99 viene el 100.',
        'Ordinales: 1.º, 2.º, 3.º…',
    ],
    cero=[
        'Con los dedos de las manos cuentas 1 decena.',
        'Un paquete de 10 cromos es 1 decena.',
        'En la fila del comedor, quien va delante es el 1.º.',
    ],
    fondo=[
        ('Contar de 10 en 10', '<p>Cuando juntamos <b>10 unidades</b>, tenemos <b>1 decena</b>. Con decenas y unidades podemos contar hasta el <b>99</b>. Si al 99 le sumamos 1, llegamos al <b>100</b>.</p>'),
        ('El valor de cada cifra', '<p>En el número <b>43</b>: el 4 son <b>4 decenas</b> (40) y el 3 son <b>3 unidades</b>. Lo leemos: <b>cuarenta y tres</b>. Del 16 al 29 se escriben en una palabra: dieciséis, veintiuno…</p>'),
        ('Los ordinales', '<p>Los <b>ordinales</b> dicen el puesto: primero (1.º), segundo (2.º), tercero (3.º), cuarto (4.º), quinto (5.º)…</p>\n<div class="box tip"><b>Juego</b> Cuenta de 10 en 10 saltando: 10, 20, 30… ¡hasta 100!</div>'),
    ],
    reel='m1p-t1-numeros', sim=('numeros', 'Construye un número', 'Mueve el deslizador y mira el número con bloques: decenas y unidades.'),
    ejemplos=[
        dict(t='Descomponer', enun='¿Cuántas decenas y unidades tiene 58?',
             sol='<p>Mira cada cifra.</p><p class="sol-ok">5 decenas y 8 unidades.</p>'),
        dict(t='Leer', enun='¿Cómo se lee 35?',
             sol='<p>3 decenas y 5 unidades.</p><p class="sol-ok">Treinta y cinco.</p>'),
        dict(t='Escribir', enun='Escribe con cifras: setenta.',
             sol='<p>7 decenas y 0 unidades.</p><p class="sol-ok">70</p>'),
    ],
    test=[
        dict(q='¿Cuántas unidades tiene 1 decena?', o=[
            ('10', True, 'Diez unidades.'),
            ('100', False, 'Son muchas más.'),
            ('1', False, 'No.'),
            ('5', False, 'No.')]),
        dict(q='En 62, el 6 vale…', o=[
            ('60', True, 'Son 6 decenas.'),
            ('6', False, 'No: está en las decenas.'),
            ('2', False, 'No.'),
            ('26', False, 'No.')]),
        dict(q='«Cuarenta y siete» se escribe…', o=[
            ('47', True, '4 decenas y 7 unidades.'),
            ('74', False, 'Al revés.'),
            ('407', False, 'Sobra el 0.'),
            ('40', False, 'Faltan las unidades.')]),
        dict(q='El que llega en tercer lugar es el…', o=[
            ('3.º', True, 'Tercero.'),
            ('1.º', False, 'Es el primero.'),
            ('2.º', False, 'Es el segundo.'),
            ('4.º', False, 'Es el cuarto.')]),
    ],
    trucos=['Las decenas a la izquierda, las unidades a la derecha.', 'Si no hay unidades, pon un 0: 30.'],
    errores=['Escribir 74 en vez de 47.', 'Confundir decenas y unidades.', 'Saltarse números al contar.'],
    videos=[('eC6-OOfx1tQ', 'Unidades, decenas y centenas: el valor posicional', 'Smile and Learn - Español')],
    mas='<p>Busca números en la calle (portales, matrículas, precios) y di cuántas decenas y unidades tienen.</p>',
)
