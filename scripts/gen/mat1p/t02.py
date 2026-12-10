from svgs import *
from ._fig import tabla, flujo


def figs():
    rows = [('>', 'mayor que · 8 > 5', AC), ('<', 'menor que · 3 < 7', C4), ('=', 'igual que · 4 = 4', C3)]
    f1 = tabla(rows, w=300, x2=60, size=18, label='Signos para comparar')
    rows2 = [('Pares', '0, 2, 4, 6, 8…', C6), ('Impares', '1, 3, 5, 7, 9…', C2)]
    f2 = tabla(rows2, w=300, x2=100, size=17, label='Pares e impares')
    return [('Mayor, menor, igual', f1, 'El pico del signo apunta al número más pequeño.'),
            ('Pares e impares', f2, 'Mira la última cifra: 34 es par, 57 es impar.')]


T = dict(
    n=2, id='comparar', titulo='Comparar, ordenar y series', bloque='Números', saberes=['A1', 'D1'],
    objetivo='Comparar y ordenar números hasta el 99 con los signos >, < e =, distinguir pares e impares y continuar series.',
    flash=[
        '> mayor que · < menor que · = igual.',
        'Compara primero las decenas.',
        'Pares: acaban en 0, 2, 4, 6, 8.',
        'Impares: acaban en 1, 3, 5, 7, 9.',
        'Serie: sigue la regla.',
    ],
    cero=[
        '¿Quién tiene más cromos, Ana con 45 o Luis con 54?',
        'Los números de las casas de un lado de la calle suelen ser pares.',
        '2, 4, 6, 8… es una serie de 2 en 2.',
    ],
    fondo=[
        ('Comparar', '<p>Para comparar dos números, mira primero las <b>decenas</b>. Si son iguales, mira las <b>unidades</b>. 52 &gt; 25 porque tiene más decenas, y 47 &gt; 43 porque tiene más unidades.</p>'),
        ('Ordenar', '<p>Podemos ordenar de <b>menor a mayor</b> (12, 25, 31) o de <b>mayor a menor</b> (31, 25, 12). El número <b>anterior</b> a 40 es 39 y el <b>posterior</b> es 41.</p>'),
        ('Pares, impares y series', '<p>Los <b>pares</b> se pueden repartir en parejas sin que sobre nada. Una <b>serie</b> sigue una regla: 5, 10, 15, 20… (de 5 en 5).</p>\n<div class="box tip"><b>Truco</b> El signo &gt; es como una boca de cocodrilo: siempre se come el número más grande.</div>'),
    ],
    reel='m1p-t2-comparar', sim=('compara', '¿Mayor o menor?', 'Mueve los dos números y mira qué signo va entre ellos y por qué.'),
    ejemplos=[
        dict(t='Comparar', enun='Pon el signo: 45 __ 54.',
             sol='<p>Decenas: 4 y 5.</p><p class="sol-ok">45 < 54</p>'),
        dict(t='Ordenar', enun='Ordena de menor a mayor: 87, 78, 9.',
             sol='<p>Mira cuántas cifras tienen.</p><p class="sol-ok">9, 78, 87</p>'),
        dict(t='Serie', enun='Continúa: 10, 20, 30, __, __.',
             sol='<p>De 10 en 10.</p><p class="sol-ok">40, 50</p>'),
    ],
    test=[
        dict(q='¿Qué signo va? 63 __ 36', o=[
            ('>', True, '63 es mayor.'),
            ('<', False, 'Al revés.'),
            ('=', False, 'No son iguales.'),
            ('+', False, 'No compara.')]),
        dict(q='¿Cuál es par?', o=[
            ('48', True, 'Acaba en 8.'),
            ('37', False, 'Acaba en 7.'),
            ('51', False, 'Acaba en 1.'),
            ('99', False, 'Acaba en 9.')]),
        dict(q='El número posterior a 39 es…', o=[
            ('40', True, '39 + 1.'),
            ('38', False, 'Es el anterior.'),
            ('30', False, 'No.'),
            ('49', False, 'No.')]),
        dict(q='Sigue la serie: 5, 10, 15, …', o=[
            ('20', True, 'De 5 en 5.'),
            ('16', False, 'No.'),
            ('25', False, 'Te saltas uno.'),
            ('51', False, 'No.')]),
    ],
    trucos=['El cocodrilo come el número mayor.', 'Par o impar: mira solo la última cifra.'],
    errores=['Comparar solo la primera cifra sin mirar cuántas cifras hay.', 'Escribir el signo al revés.', 'Pensar que el 0 no es par.'],
    videos=[('EZOw3vk8-h4', 'Comparar números', 'La BiBlioTHeKa')],
    mas='<p>Juega con tu familia a las cartas: cada uno saca una y gana quien tenga el número mayor.</p>',
)
