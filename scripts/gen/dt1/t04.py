from svgs import *
from ._fig import circ, pt, recta, poly, tabla, math


def figs():
    O = (40, 200)
    T = [(90, 170), (140, 170), (100, 120)]
    k = 2.2
    T2 = [(O[0] + k * (x - O[0]), O[1] + k * (y - O[1])) for x, y in T]
    b = pt(*O, 'O', FG, -6, 18)
    for p in T2:
        b += line(*O, *p, MU, 1, '4 3')
    b += poly(T, AC, 2.2, AC, .15) + poly(T2, C4, 2.2, C4, .1)
    for (p, q, n) in zip(T, T2, 'ABC'):
        b += pt(*p, n, AC, -14, -2, 12) + pt(*q, n + '′', C4, 6, -4, 12)
    b += txt(250, 40, 'OA′ = k · OA   (k = 2,2)', FG, 12, 'middle', True)
    f1 = svg(380, 230, b, 'Homotecia de centro O y razón positiva')
    rows = [('Traslación', 'vector: dirección, sentido, módulo', AC), ('Giro', 'centro y ángulo', C4), ('Simetría axial', 'respecto a un eje: inversa', C3),
            ('Simetría central', 'giro de 180°', C2), ('Homotecia', 'centro y razón k: cambia el tamaño', C5)]
    f2 = tabla(rows, x2=140, size=13, label='Transformaciones en el plano')
    return [('Homotecia', f1, 'La figura homotética es semejante y sus lados son paralelos.'),
            ('Tipos', f2, 'Traslación, giro y simetría conservan el tamaño (isometrías).')]


T = dict(
    n=4, id='transformaciones', titulo='Transformaciones geométricas', bloque='Fundamentos geométricos', saberes=['A3'],
    objetivo='Aplicar traslaciones, giros, simetrías y homotecias a figuras planas y reconocerlas en mosaicos, logotipos y elementos arquitectónicos.',
    flash=[
        'Isometrías (conservan forma y tamaño): traslación, giro, simetría.',
        'Homotecia: centro O y razón k; transforma en una figura semejante.',
        'k > 1 amplía, 0 < k < 1 reduce, k < 0 invierte al otro lado de O.',
        'Simetría axial: el eje es la mediatriz de cada par de puntos simétricos.',
        'Los mosaicos se generan con isometrías.',
    ],
    cero=[
        'Mover, girar, reflejar o ampliar una figura son transformaciones.',
        'Los azulejos y alicatados repiten un motivo con estas reglas.',
        'Un logotipo suele tener simetrías.',
    ],
    fondo=[
        ('Isometrías', r'''<p><b>Traslación</b>: cada punto se desplaza según un mismo vector. <b>Giro</b>: cada punto gira un ángulo alrededor de un centro; se construye con arcos y el transportador o con el ángulo copiado. <b>Simetría axial</b>: cada punto y su simétrico están en una perpendicular al eje y a la misma distancia; invierte la orientación (como un espejo). <b>Simetría central</b>: equivale a un giro de 180°.</p>'''),
        ('Homotecia', r'''<p>Dados un centro O y una razón k, el homólogo de A es A′ en la recta OA con \(OA' = k \cdot OA\). Las figuras homotéticas son <b>semejantes</b> y tienen los lados homólogos paralelos. Si k es negativo, A′ queda al otro lado de O. Se usa para ampliar o reducir dibujos.</p>'''),
        ('Composición', r'''<p>Aplicar dos simetrías de ejes paralelos equivale a una traslación; si los ejes se cortan, a un giro de doble ángulo. Una homotecia seguida de un giro da una semejanza.</p>'''),
        ('Aplicaciones', r'''<p>Los <b>mosaicos</b> (de la Alhambra o de los alicatados de muchas casas de la Región) se generan repitiendo un motivo con traslaciones, giros y simetrías. Los diseñadores usan simetrías en logotipos y los arquitectos en fachadas.</p>
<div class="box trap"><b>Cuidado</b> La simetría axial cambia la orientación: una figura y su simétrica no se superponen solo deslizándolas.</div>'''),
    ],
    reel='dt1-t4-transformaciones', sim=('transformaciones', 'Transforma la figura', 'Aplica una traslación, un giro, una simetría o una homotecia a un triángulo y ajusta sus parámetros.'),
    ejemplos=[
        dict(t='Homotecia', enun='Un triángulo de lados 3, 4 y 5 cm se transforma por una homotecia de razón 1,5. ¿Cuánto miden los nuevos lados?',
             sol=r'''<p class="sol-ok">4,5; 6 y 7,5 cm.</p>'''),
        dict(t='Simetría', enun='¿Cómo hallas el eje de simetría entre un punto A y su simétrico A′?',
             sol=r'''<p class="sol-ok">Es la mediatriz del segmento AA′.</p>'''),
        dict(t='Composición', enun='¿Qué transformación resulta de aplicar dos giros de 90° con el mismo centro?',
             sol=r'''<p class="sol-ok">Un giro de 180° (simetría central).</p>'''),
    ],
    test=[
        dict(q='Es una isometría…', o=[('el giro', True, 'Conserva el tamaño.'), ('la homotecia de k = 2', False, 'Cambia el tamaño.'), ('la ampliación', False, 'No.'), ('la proyección', False, 'No.')]),
        dict(q='Con k = −1, la homotecia equivale a…', o=[('una simetría central', True, 'Giro de 180°.'), ('una traslación', False, 'No.'), ('una simetría axial', False, 'No.'), ('la identidad', False, 'k = 1.')]),
        dict(q='En una homotecia, los lados homólogos son…', o=[('paralelos', True, 'Propiedad clave.'), ('perpendiculares', False, 'No.'), ('iguales', False, 'Solo si k = ±1.'), ('secantes en O', False, 'No.')]),
        dict(q='Dos simetrías de ejes paralelos equivalen a…', o=[('una traslación', True, 'De doble distancia.'), ('un giro', False, 'Ejes secantes.'), ('una homotecia', False, 'No.'), ('nada', False, 'No.')]),
    ],
    trucos=['Isometrías: forma y tamaño iguales.', 'Homotecia: une con O y multiplica por k.', 'Simetría: perpendicular al eje, misma distancia.'],
    errores=['Olvidar que k negativo invierte la figura.', 'Confundir simetría axial y central.', 'Girar en sentido equivocado (el positivo es el antihorario).'],
    videos=[('DALC1_aTSPU', 'Giro, traslación y simetría: transformaciones geométricas', 'aisanchez222')],
    mas=r'''<p>Fotografía un alicatado o un suelo hidráulico y localiza su motivo mínimo y las transformaciones que lo repiten.</p>''',
)
