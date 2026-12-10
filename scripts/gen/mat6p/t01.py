from svgs import *
from ._fig import tabla, rejilla


def figs():
    rows = [('3', 'unidades de millón → 3 000 000', AC), ('0', 'centenas de millar → 0', MU), ('4', 'decenas de millar → 40 000', C2), ('8', 'unidades de millar → 8 000', C3),
            ('5', 'centenas → 500', C4), ('1', 'decenas → 10', C5), ('7', 'unidades → 7', C6)]
    f1 = tabla(rows, w=330, x2=50, size=14.5, label='Valor posicional de 3 048 517')
    rows = [('I', '1', AC), ('V', '5', C2), ('X', '10', C3), ('L', '50', C4), ('C', '100', C5), ('D', '500', C6), ('M', '1 000', AC)]
    f2 = tabla(rows, w=300, x2=70, size=14, label='Números romanos')
    return [('Cada cifra vale según su sitio', f1, 'El 4 de 3 048 517 está en las decenas de millar: vale 40 000.'),
            ('Las siete letras romanas', f2, 'XIV = 10 + 4 = 14. Una letra pequeña delante de una mayor resta: IV = 4, IX = 9, XL = 40, XC = 90.')]


T = dict(
    n=1, id='numeros', titulo='Los números grandes', bloque='Números', saberes=['A1'],
    objetivo='Leer, escribir y descomponer números de hasta nueve cifras, redondearlos, compararlos, usar los números romanos y entender los números negativos de la vida diaria.',
    flash=[
        'Las cifras se agrupan de tres en tres: millones, millares y unidades.',
        'El valor de una cifra depende del lugar que ocupa.',
        'Para redondear, mira la cifra de la derecha: si es 5 o más, sube.',
        'Romanos: I, V, X, L, C, D, M.',
        'Los números negativos sirven para el frío, los sótanos y las deudas.',
    ],
    cero=[
        'Un millón son mil veces mil: 1 000 000.',
        'Si en un estadio caben 15 000 personas, hacen falta unos 67 estadios llenos para juntar un millón.',
        'En un ascensor, la planta −1 es el primer sótano.',
    ],
    fondo=[
        ('Leer y escribir números grandes', r'''<p>Separa las cifras en grupos de tres <b>empezando por la derecha</b>. El número 3 048 517 se lee «tres millones cuarenta y ocho mil quinientos diecisiete».</p>
<p>Para <b>descomponerlo</b>, escribe lo que vale cada cifra: 3 000 000 + 40 000 + 8 000 + 500 + 10 + 7.</p>
<p>Para <b>comparar</b> dos números, cuenta primero sus cifras. Si tienen las mismas, compara de izquierda a derecha.</p>'''),
        ('Redondear', r'''<p>Redondear es buscar un número «redondo» que esté cerca. Para redondear a los millares:</p>
<ol><li>Mira la cifra de las <b>centenas</b>.</li><li>Si es 0, 1, 2, 3 o 4, el millar se queda igual.</li><li>Si es 5, 6, 7, 8 o 9, el millar sube uno.</li></ol>
<p>Ejemplo: 48 517 → 49 000, porque la cifra de las centenas es 5.</p>
<div class="box key"><b>Idea clave</b> Redondear sirve para estimar: calcular de forma aproximada y rápida.</div>'''),
        ('Números romanos', r'''<p>Los romanos fundaron Carthago Nova y dejaron sus números en lápidas y edificios. Sus reglas:</p>
<ul><li>Una letra a la derecha de otra mayor o igual <b>suma</b>: VI = 6, XX = 20.</li><li>I, X y C delante de una letra mayor <b>restan</b>: IV = 4, XC = 90.</li><li>No se repite una letra más de tres veces seguidas: 40 es XL, no XXXX.</li></ul>
<p>Ejemplo: MMXXVI = 1 000 + 1 000 + 10 + 10 + 5 + 1 = 2026.</p>'''),
        ('Números negativos', r'''<p>Los números con signo menos son menores que cero. Aparecen en:</p>
<ul><li>Temperaturas: −3 °C es más frío que 2 °C.</li><li>Ascensores: la planta −2 está debajo de la −1.</li><li>Dinero: deber 5 € es tener −5 €.</li></ul>
<div class="box trap"><b>Cuidado</b> Entre los negativos, el que parece «más grande» es el menor: −8 es menor que −3.</div>'''),
    ],
    reel='m6p-t1-numeros', sim=('numeros', 'Explora un número', 'Escribe un número y mira cómo se lee, cómo se descompone, cómo se redondea y cómo lo escribirían los romanos.'),
    ejemplos=[
        dict(t='Descomponer', enun='Descompón 2 706 090.',
             sol='<p>2 000 000 + 700 000 + 6 000 + 90.</p><p class="sol-ok">Dos millones setecientos seis mil noventa.</p>'),
        dict(t='Redondear', enun='Un concierto en Cartagena tuvo 12 486 asistentes. Redondea a los millares.',
             sol='<p>La cifra de las centenas es 4: el millar no sube.</p><p class="sol-ok">Unos 12 000 asistentes.</p>'),
        dict(t='Romanos', enun='¿Qué número es MCMXCII?',
             sol='<p>M = 1 000; CM = 900; XC = 90; II = 2.</p><p class="sol-ok">1992.</p>'),
    ],
    test=[
        dict(q='En 5 307 214, ¿cuánto vale el 3?', o=[
            ('300 000', True, 'Está en las centenas de millar.'),
            ('3 000', False, 'Cuenta bien los lugares desde la derecha.'),
            ('30 000', False, 'Ese lugar lo ocupa el 0.'),
            ('3', False, 'Su valor depende de su lugar.')]),
        dict(q='76 451 redondeado a los millares es…', o=[
            ('76 000', True, 'La cifra de las centenas es 4.'),
            ('77 000', False, 'Solo sube si las centenas son 5 o más.'),
            ('76 500', False, 'Eso es redondear a las centenas.'),
            ('80 000', False, 'Eso es redondear a las decenas de millar.')]),
        dict(q='XL en números romanos es…', o=[
            ('40', True, 'X delante de L resta: 50 − 10.'),
            ('60', False, 'Eso sería LX.'),
            ('15', False, 'No.'),
            ('90', False, 'Eso es XC.')]),
        dict(q='¿Qué temperatura es la más fría?', o=[
            ('−6 °C', True, 'Es la más alejada del cero hacia abajo.'),
            ('−2 °C', False, '−2 es mayor que −6.'),
            ('0 °C', False, 'No.'),
            ('3 °C', False, 'Es la más cálida.')]),
    ],
    trucos=['Pon puntos de colores en cada grupo de tres cifras para leer sin perderte.', 'En romanos, lee de izquierda a derecha y fíjate si la letra siguiente es mayor.'],
    errores=['Olvidar los ceros al escribir: «dos millones seis mil» es 2 006 000.', 'Redondear mirando una cifra equivocada.', 'Pensar que −8 es mayor que −3.'],
    videos=[('eC6-OOfx1tQ', 'Unidades, decenas y centenas: el valor posicional', 'Smile and Learn - Español')],
    mas=r'''<p>Busca en la calle o en un museo una fecha escrita en números romanos y tradúcela. En 1.º de ESO trabajarás con los números enteros, positivos y negativos, y sabrás sumarlos y restarlos.</p>''',
)
