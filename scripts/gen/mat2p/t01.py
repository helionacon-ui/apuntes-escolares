from svgs import *
from ._fig import tabla, flujo


def figs():
    rows = [('2', 'centenas → 200', C4), ('4', 'decenas → 40', AC), ('3', 'unidades → 3', C6)]
    f1 = tabla(rows, w=300, x2=50, size=16, label='El número 243')
    rows2 = [('1.º', 'primero', AC), ('2.º', 'segundo', C2), ('3.º', 'tercero', C3), ('4.º', 'cuarto', C4), ('5.º', 'quinto', C5)]
    f2 = tabla(rows2, w=240, x2=60, size=16, label='Ordinales')
    return [('Centenas, decenas y unidades', f1, '10 unidades hacen 1 decena. 10 decenas hacen 1 centena.'),
            ('Para decir el puesto', f2, 'Si llegas el segundo, tu puesto es el 2.º.')]


T = dict(
    n=1, id='numeros', titulo='Los números hasta el 999', bloque='Números', saberes=['A1', 'D1'],
    objetivo='Contar, leer y escribir números hasta el 999, saber cuántas centenas, decenas y unidades tienen y usar los números ordinales.',
    flash=[
        '10 unidades = 1 decena.',
        '10 decenas = 1 centena.',
        '243 = 2 centenas, 4 decenas y 3 unidades.',
        'Se lee: doscientos cuarenta y tres.',
        'Ordinales: 1.º, 2.º, 3.º…',
    ],
    cero=[
        'Con los dedos de las manos cuentas 1 decena.',
        'Una caja con 100 lápices es 1 centena.',
        'En la fila del comedor, quien va delante es el 1.º.',
    ],
    fondo=[
        ('Contar de 10 en 10', '<p>Cuando juntamos <b>10 unidades</b>, tenemos <b>1 decena</b>. Cuando juntamos <b>10 decenas</b>, tenemos <b>1 centena</b>. Así podemos contar hasta el <b>999</b>.</p>'),
        ('El valor de cada cifra', '<p>En el número <b>243</b>: el 2 son <b>2 centenas</b> (200), el 4 son <b>4 decenas</b> (40) y el 3 son <b>3 unidades</b>. Lo leemos: <b>doscientos cuarenta y tres</b>.</p>'),
        ('Los ordinales', '<p>Los <b>ordinales</b> dicen el puesto: primero (1.º), segundo (2.º), tercero (3.º), cuarto (4.º), quinto (5.º)…</p>\n<div class="box tip"><b>Juego</b> Cuenta de 10 en 10 saltando: 10, 20, 30… ¡hasta 100!</div>'),
    ],
    reel='m2p-t1-numeros', sim=('numeros', 'Construye un número', 'Mueve el deslizador y mira el número con bloques: centenas, decenas y unidades.'),
    ejemplos=[
        dict(t='Descomponer', enun='¿Cuántas centenas, decenas y unidades tiene 508?',
             sol='<p>Mira cada cifra.</p><p class="sol-ok">5 centenas, 0 decenas y 8 unidades.</p>'),
        dict(t='Leer', enun='¿Cómo se lee 315?',
             sol='<p>Centenas, decenas y unidades.</p><p class="sol-ok">Trescientos quince.</p>'),
        dict(t='Escribir', enun='Escribe con cifras: cuatrocientos veinte.',
             sol='<p>4 centenas y 2 decenas.</p><p class="sol-ok">420</p>'),
    ],
    test=[
        dict(q='¿Cuántas unidades tiene 1 decena?', o=[
            ('10', True, 'Diez unidades.'),
            ('100', False, 'Eso es una centena.'),
            ('1', False, 'No.'),
            ('5', False, 'No.')]),
        dict(q='En 362, el 6 vale…', o=[
            ('60', True, 'Son 6 decenas.'),
            ('6', False, 'No: está en las decenas.'),
            ('600', False, 'No.'),
            ('36', False, 'No.')]),
        dict(q='«Doscientos siete» se escribe…', o=[
            ('207', True, '2 centenas y 7 unidades.'),
            ('27', False, 'Falta la centena.'),
            ('270', False, 'Son 7 decenas.'),
            ('2007', False, 'No.')]),
        dict(q='El que llega en tercer lugar es el…', o=[
            ('3.º', True, 'Tercero.'),
            ('1.º', False, 'Es el primero.'),
            ('2.º', False, 'Es el segundo.'),
            ('4.º', False, 'Es el cuarto.')]),
    ],
    trucos=['Las centenas a la izquierda, las unidades a la derecha.', 'Si no hay decenas, pon un 0.'],
    errores=['Escribir 27 en vez de 207.', 'Confundir decenas y unidades.', 'Saltarse números al contar.'],
    videos=[('eC6-OOfx1tQ', 'Unidades, decenas y centenas: el valor posicional', 'Smile and Learn - Español')],
    mas='<p>Busca números en la calle (portales, matrículas, precios) y di cuántas centenas, decenas y unidades tienen.</p>',
)
