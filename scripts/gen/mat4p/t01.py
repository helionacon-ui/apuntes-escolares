from svgs import *
from ._fig import tabla


def figs():
    rows = [('2', 'centenas de millar → 200 000', AC), ('5', 'decenas de millar → 50 000', C2), ('4', 'unidades de millar → 4 000', C3),
            ('3', 'centenas → 300', C4), ('1', 'decenas → 10', C5), ('8', 'unidades → 8', C6)]
    f1 = tabla(rows, w=330, x2=50, size=15, label='Valor posicional de 254 318')
    rows = [('1.º', 'primero', AC), ('2.º', 'segundo', C2), ('3.º', 'tercero', C3), ('10.º', 'décimo', C4), ('20.º', 'vigésimo', C5)]
    f2 = tabla(rows, w=260, x2=70, size=15, label='Números ordinales')
    return [('Cada cifra vale según su sitio', f1, 'Se lee: doscientos cincuenta y cuatro mil trescientos dieciocho.'),
            ('Para ordenar', f2, 'Los ordinales dicen el puesto: el 4.º curso, el 1.º de la fila.')]


T = dict(
    n=1, id='numeros', titulo='Los números hasta 999 999', bloque='Números', saberes=['A1', 'D1'],
    objetivo='Leer, escribir, descomponer, comparar y redondear números de hasta seis cifras, usar los números ordinales y continuar series.',
    flash=[
        'Seis cifras: centenas de millar, decenas de millar, unidades de millar, centenas, decenas y unidades.',
        'Se separan con un espacio cada tres cifras: 254 318.',
        'El valor de una cifra depende de su lugar.',
        'Para comparar, mira primero cuántas cifras tienen.',
        'Para redondear, mira la cifra de la derecha: 5 o más, sube.',
    ],
    cero=[
        'El Estadio Enrique Roca de Murcia tiene unos 31 000 asientos.',
        'En 254 318 el 2 vale 200 000 porque está en las centenas de millar.',
        'Si llegas el tercero en una carrera, tu puesto es el 3.º.',
    ],
    fondo=[
        ('Leer y escribir', r'''<p>Los números de seis cifras se leen en dos partes: primero los <b>miles</b> y luego el resto. <b>254 318</b> se lee «doscientos cincuenta y cuatro <b>mil</b> trescientos dieciocho». Cada cifra tiene un <b>valor posicional</b>: 10 unidades forman una decena, 10 decenas una centena, 10 centenas una unidad de millar… y así hasta las <b>centenas de millar</b>.</p>'''),
        ('Comparar y redondear', r'''<p>Para <b>comparar</b>, el que tiene más cifras es mayor. Si tienen las mismas, compara cifra a cifra desde la izquierda: 254 318 &gt; 249 900 porque 5 decenas de millar es más que 4. Para <b>redondear</b> a los millares, mira la cifra de las centenas: 254 318 → 254 000; 254 718 → 255 000.</p>'''),
        ('Series y ordinales', r'''<p>Una <b>serie</b> sigue una regla: 1 000, 2 000, 3 000… suma 1 000 cada vez. Los <b>ordinales</b> dicen el puesto: primero, segundo, tercero, cuarto, quinto, sexto, séptimo, octavo, noveno, décimo.</p>
<div class="box tip"><b>Truco</b> Lee primero lo que hay antes del espacio y di «mil».</div>'''),
    ],
    reel='m4p-t1-numeros', sim=('numeros', 'Explora un número', 'Escribe un número y mira cómo se lee, cómo se descompone y cómo se redondea.'),
    ejemplos=[
        dict(t='Descomponer', enun='Descompón 408 052.',
             sol='<p>Mira el lugar de cada cifra.</p><p class="sol-ok">400 000 + 8 000 + 50 + 2.</p>'),
        dict(t='Comparar', enun='¿Qué número es mayor: 98 765 o 102 300?',
             sol='<p>98 765 tiene 5 cifras y 102 300 tiene 6.</p><p class="sol-ok">102 300 es mayor.</p>'),
        dict(t='Serie', enun='Continúa: 25 000, 30 000, 35 000, …',
             sol='<p>Cada vez suma 5 000.</p><p class="sol-ok">40 000, 45 000, 50 000.</p>'),
    ],
    test=[
        dict(q='En 365 120, ¿cuánto vale el 6?', o=[
            ('60 000', True, 'Está en las decenas de millar.'),
            ('6', False, 'No.'),
            ('600', False, 'No.'),
            ('6 000', False, 'No.')]),
        dict(q='«Ciento cuatro mil veinte» se escribe…', o=[
            ('104 020', True, 'Ciento cuatro mil · veinte.'),
            ('140 020', False, 'Eso es ciento cuarenta mil.'),
            ('104 200', False, 'No.'),
            ('10 420', False, 'No.')]),
        dict(q='Redondea 73 680 a los millares.', o=[
            ('74 000', True, 'La centena es 6: sube.'),
            ('73 000', False, 'Mira la centena.'),
            ('70 000', False, 'Eso es a las decenas de millar.'),
            ('73 700', False, 'Eso es a las centenas.')]),
        dict(q='El ordinal de 7 es…', o=[
            ('séptimo', True, '7.º'),
            ('sexto', False, 'Es 6.º.'),
            ('octavo', False, 'Es 8.º.'),
            ('setenta', False, 'No es ordinal.')]),
    ],
    trucos=['Más cifras = número mayor.', 'Redondear: 0-4 se queda, 5-9 sube.'],
    errores=['Olvidar los ceros: «ciento cuatro mil veinte» no es 10 420.', 'Comparar solo la última cifra.', 'Leer 254 318 como «doscientos cincuenta y cuatro trescientos…» sin decir «mil».'],
    videos=[('eC6-OOfx1tQ', 'Unidades, decenas y centenas: el valor posicional', 'Smile and Learn - Español')],
    mas=r'''<p>Busca con tu familia cuántos habitantes tiene tu municipio y escríbelo con palabras. En 5.º llegarás a los millones.</p>''',
)
