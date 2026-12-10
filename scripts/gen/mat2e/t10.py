from svgs import *
from ._fig import tabla


def figs():
    rows = [('Prisma', 'V = A_base · h', AC), ('Cilindro', 'V = π r² h · A_lat = 2π r h', C2), ('Pirámide', 'V = A_base · h / 3', C3),
            ('Cono', 'V = π r² h / 3', C4), ('Esfera', 'V = 4/3 π r³ · A = 4π r²', C5), ('Unidades', '1 dm³ = 1 L · 1 m³ = 1000 L', MU)]
    f1 = tabla(rows, x2=120, size=13, label='Volúmenes de los cuerpos geométricos')
    b = ''
    tri = lambda dx, dy, c, o: f'<polygon points="{40 + dx},{150 + dy} {100 + dx},{150 + dy} {40 + dx},{90 + dy}" fill="{c}" opacity="{o}" stroke="{c}" stroke-width="2"/>'
    b += tri(0, 0, AC, .3) + tri(120, -40, AC, .15)
    b += line(70, 130, 180, 92, MU, 1.5, arrow=True) + txt(70, 178, 'traslación', AC, 12.5)
    b += line(260, 30, 260, 170, MU, 1.2, dash=True)
    b += f'<polygon points="200,150 240,150 200,100" fill="{C2}" opacity=".3" stroke="{C2}" stroke-width="2"/>' + f'<polygon points="320,150 280,150 320,100" fill="{C2}" opacity=".15" stroke="{C2}" stroke-width="2"/>'
    b += txt(260, 190, 'simetría axial', C2, 12.5)
    b += f'<polygon points="380,150 420,150 380,110" fill="{C4}" opacity=".3" stroke="{C4}" stroke-width="2"/>' + f'<polygon points="380,150 380,190 420,150" fill="{C4}" opacity=".12" stroke="{C4}" stroke-width="2" stroke-dasharray="4 3"/>'
    b += f'<circle cx="380" cy="150" r="3" fill="{FG}"/>' + txt(390, 206, 'giro de 90° con centro •', C4, 12.5)
    f2 = svg(440, 214, b, 'Movimientos en el plano')
    return [('Volúmenes', f1, 'Prisma y cilindro: base por altura. Pirámide y cono: un tercio de eso.'),
            ('Movimientos', f2, 'Traslaciones, simetrías y giros cambian la posición de una figura, pero no su forma ni su tamaño.')]


T = dict(
    n=10, id='cuerpos', titulo='Movimientos y cuerpos geométricos', bloque='Geometría', saberes=['C1', 'B1'],
    objetivo='Reconocer traslaciones, giros y simetrías en mosaicos y frisos, y calcular áreas y volúmenes de prismas, pirámides, cilindros, conos y esferas, también en problemas reales.',
    flash=[
        'Movimientos: traslación (vector), giro (centro y ángulo), simetría (eje o centro).',
        'Conservan forma y tamaño: las figuras son congruentes.',
        'Prisma y cilindro: V = área de la base × altura.',
        'Pirámide y cono: V = (área de la base × altura) / 3.',
        r'Esfera: \(V=\frac43\pi r^3\), \(A=4\pi r^2\). 1 L = 1 dm³.',
    ],
    cero=[
        'El volumen mide el espacio que ocupa un cuerpo; se mide en cm³, m³ o litros.',
        'El área total es la suma de las caras: piensa en el cuerpo desplegado (su desarrollo plano).',
        'Un cono cabe tres veces en el cilindro de la misma base y altura.',
    ],
    fondo=[
        ('Movimientos en el plano', r'''<p>Una <b>traslación</b> desplaza todos los puntos según un vector. Un <b>giro</b> rota la figura alrededor de un centro un ángulo dado. Una <b>simetría axial</b> refleja la figura respecto a una recta, como un espejo. Los mosaicos de la Alhambra y muchos azulejos de fachadas modernistas de Cartagena combinan estos movimientos para cubrir el plano sin huecos.</p>'''),
        ('Áreas de cuerpos', r'''<p>El área de un prisma es la suma de sus dos bases y sus caras laterales. Un cilindro desplegado es dos círculos y un rectángulo de lados \(2\pi r\) y \(h\): \(A=2\pi r^2+2\pi rh\). La esfera tiene \(A=4\pi r^2\): exactamente cuatro veces su círculo máximo.</p>'''),
        ('Volúmenes', r'''<p>Un depósito cilíndrico de 2 m de radio y 3 m de altura guarda \(\pi\cdot4\cdot3\approx37,7\) m³, unos 37 700 L. Un cucurucho cónico de 3 cm de radio y 10 cm de altura: \(\frac{\pi\cdot9\cdot10}{3}\approx94\) cm³. Una pelota de 11 cm de radio: \(\frac43\pi\cdot11^3\approx5575\) cm³ ≈ 5,6 L.</p>
<div class="box trap"><b>Cuidado</b> Si duplicas las dimensiones de un cuerpo, su volumen se multiplica por 8.</div>'''),
    ],
    reel='m2-t10-cuerpos', sim=('volumen', 'Calcula el volumen', 'Elige un cuerpo y sus medidas: verás el volumen, el área y los litros que caben dentro.'),
    ejemplos=[
        dict(t='Prisma', enun='Una piscina de 10 × 5 m tiene 1,6 m de profundidad. ¿Cuántos litros caben?',
             sol=r'''<p>\(V=10\cdot5\cdot1,6=80\) m³ y 1 m³ = 1000 L.</p><p class="sol-ok">80 000 L.</p>'''),
        dict(t='Cono', enun='Un montón de sal en las salinas de San Pedro del Pinatar tiene forma de cono de 4 m de radio y 3 m de altura. ¿Qué volumen tiene?',
             sol=r'''<p>\(V=\frac{\pi\cdot16\cdot3}{3}=16\pi\).</p><p class="sol-ok">\(\approx50,3\) m³.</p>'''),
        dict(t='Movimiento', enun='El punto A(2, 1) se traslada con el vector (3, −4) y después se refleja respecto al eje X. ¿Dónde acaba?',
             sol=r'''<p>Traslación: (5, −3). Simetría respecto al eje X: cambia el signo de y.</p><p class="sol-ok">(5, 3).</p>'''),
    ],
    test=[
        dict(q='Volumen de un cubo de 3 cm de arista:', o=[
            ('27 cm³', True, r'\(3^3\).'),
            ('9 cm³', False, 'Eso es el área de una cara.'),
            ('54 cm³', False, 'Eso es el área total en cm².'),
            ('18 cm³', False, 'No.')]),
        dict(q='Un cono y un cilindro con igual base y altura. El volumen del cono es…', o=[
            ('la tercera parte', True, 'V = πr²h/3.'),
            ('la mitad', False, 'No.'),
            ('igual', False, 'No.'),
            ('el doble', False, 'No.')]),
        dict(q='1 m³ equivale a…', o=[
            ('1000 L', True, '1 m³ = 1000 dm³.'),
            ('100 L', False, 'Son 1000.'),
            ('10 L', False, 'No.'),
            ('1 L', False, '1 L es 1 dm³.')]),
        dict(q='Una simetría axial…', o=[
            ('conserva forma y tamaño', True, 'Es un movimiento.'),
            ('duplica el tamaño', False, 'Eso sería una homotecia.'),
            ('cambia la forma', False, 'No.'),
            ('reduce el área', False, 'No.')]),
    ],
    trucos=['Escribe las fórmulas en tu chuleta con un dibujo al lado.', 'Pasa todas las medidas a la misma unidad.', 'Para litros, calcula en dm³.'],
    errores=['Olvidar dividir entre 3 en pirámides y conos.', 'Usar el diámetro en lugar del radio.', 'Mezclar cm y m en la misma fórmula.'],
    videos=[('DALC1_aTSPU', 'Giro, traslación y simetría: transformaciones geométricas', 'aisanchez222')],
    mas=r'''<p>Calcula cuántos litros de agua caben en un vaso, una botella y la bañera de tu casa midiendo sus dimensiones. Compara con lo que indica la etiqueta o con una jarra medidora.</p>''',
)
