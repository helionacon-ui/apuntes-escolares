from svgs import *
from ._fig import tabla


def figs():
    b = ''
    for i in range(4):
        x = 20 + i * 90
        b += f'<rect x="{x}" y="20" width="76" height="70" rx="8" fill="none" stroke="{MU}"/>'
        for k in range(7):
            b += f'<circle cx="{x + 14 + (k % 4) * 16}" cy="{36 + (k // 4) * 18}" r="6" fill="{C3}"/>'
    b += f'<circle cx="390" cy="50" r="6" fill="{C4}"/>'
    b += txt(200, 120, '29 : 4 = 7 y sobra 1', FG, 16, 'middle', True)
    f1 = svg(410, 135, b, 'Repartir 29 galletas en 4 bolsas')
    rows = [('Dividendo', 'lo que se reparte: 29', AC), ('Divisor', 'entre cuántos: 4', C2), ('Cociente', 'lo que toca a cada uno: 7', C3), ('Resto', 'lo que sobra: 1', C4), ('Prueba', '4 × 7 + 1 = 29', C6)]
    f2 = tabla(rows, x2=120, size=15, label='Partes de la división')
    return [('Repartir a partes iguales', f1, 'El resto siempre es menor que el divisor.'),
            ('Cada número tiene su nombre', f2, 'Si el resto es 0, la división es exacta.')]


T = dict(
    n=4, id='division', titulo='La división', bloque='Números', saberes=['A3'],
    objetivo='Entender la división como reparto, dividir entre una cifra, reconocer divisiones exactas y enteras, hacer la prueba y calcular la mitad, el tercio y el cuarto.',
    flash=[
        'Dividir es repartir a partes iguales.',
        'Dividendo : divisor = cociente, y a veces sobra un resto.',
        'Resto 0: división exacta.',
        'El resto es siempre menor que el divisor.',
        'Prueba: divisor × cociente + resto = dividendo.',
    ],
    cero=[
        'Repartir 12 caramelos entre 3 amigos: 4 para cada uno.',
        'La mitad de 30 es 30 : 2 = 15.',
        'Si sobran 2 galletas al repartir entre 4, el resto es 2.',
    ],
    fondo=[
        ('Repartir', r'''<p>Dividir es <b>repartir en partes iguales</b>. En <b>29 : 4</b>, el <b>dividendo</b> es 29, el <b>divisor</b> 4, el <b>cociente</b> 7 y el <b>resto</b> 1. La división es la operación contraria a la multiplicación: si 4 × 7 = 28, entonces 28 : 4 = 7.</p>'''),
        ('Dividir entre una cifra', r'''<p>Para dividir <b>856 : 4</b>: 8 : 4 = 2; bajas el 5: 5 : 4 = 1 y sobra 1; bajas el 6: 16 : 4 = 4. Cociente <b>214</b>, resto 0. Si la primera cifra es menor que el divisor, coge dos cifras: en 156 : 3 empiezas con 15.</p>'''),
        ('Mitad, tercio y cuarto', r'''<p>La <b>mitad</b> es dividir entre 2, el <b>tercio</b> entre 3 y el <b>cuarto</b> entre 4. La mitad de 50 € son 25 €; la cuarta parte de 20 caramelos, 5.</p>
<div class="box tip"><b>Truco</b> Haz siempre la prueba: divisor × cociente + resto debe dar el dividendo.</div>'''),
    ],
    reel='m4p-t4-dividir', sim=('reparto', 'Reparte galletas', 'Elige cuántas galletas y cuántas bolsas. Mira cuántas van en cada bolsa y cuántas sobran.'),
    ejemplos=[
        dict(t='Reparto', enun='Hay 45 alumnos para una excursión a Cartagena y van en grupos de 5. ¿Cuántos grupos?',
             sol='<p>45 : 5.</p><p class="sol-ok">9 grupos (división exacta).</p>'),
        dict(t='Con resto', enun='Reparte 38 cromos entre 6 amigos. ¿Cuántos a cada uno? ¿Sobran?',
             sol='<p>6 × 6 = 36; sobran 2.</p><p class="sol-ok">6 cromos cada uno y sobran 2. Prueba: 6 × 6 + 2 = 38.</p>'),
        dict(t='Larga', enun='Calcula 735 : 5.',
             sol='<p>7 : 5 = 1, sobra 2; 23 : 5 = 4, sobra 3; 35 : 5 = 7.</p><p class="sol-ok">147, resto 0.</p>'),
    ],
    test=[
        dict(q='56 : 7 =', o=[
            ('8', True, 'Porque 7 × 8 = 56.'),
            ('7', False, 'No.'),
            ('9', False, 'No.'),
            ('6', False, 'No.')]),
        dict(q='En 23 : 4, el resto es…', o=[
            ('3', True, '4 × 5 = 20; sobran 3.'),
            ('5', False, 'Eso es el cociente.'),
            ('1', False, 'No.'),
            ('4', False, 'El resto debe ser menor que 4.')]),
        dict(q='La mitad de 64 es…', o=[
            ('32', True, '64 : 2.'),
            ('16', False, 'Es la cuarta parte.'),
            ('128', False, 'Es el doble.'),
            ('30', False, 'No.')]),
        dict(q='Una división es exacta si…', o=[
            ('el resto es 0', True, 'No sobra nada.'),
            ('el cociente es 0', False, 'No.'),
            ('el divisor es 1', False, 'No necesariamente.'),
            ('el resto es grande', False, 'No.')]),
    ],
    trucos=['La división es la multiplicación al revés.', 'Si el resto es mayor que el divisor, cabe una vez más.'],
    errores=['Dejar un resto mayor que el divisor.', 'Olvidar bajar una cifra.', 'Confundir cociente y resto.'],
    videos=[('8QL-Rws-VXM', 'Aprender a dividir: problemas de la división', 'Smile and Learn - Español')],
    mas=r'''<p>Cuando repartáis algo en casa (una pizza, unas galletas), calcula la división antes de repartir.</p>''',
)
