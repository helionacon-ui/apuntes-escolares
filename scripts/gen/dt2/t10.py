from svgs import *
from ._fig import poly, tabla, math


def _iso(o, s):
    c, k = math.cos(math.radians(30)), math.sin(math.radians(30))
    return lambda x, y, z: (o[0] + (y - x) * c * s, o[1] + (x + y) * k * s - z * s)


def _cubo(P, col):
    V = {(x, y, z): P(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)}
    b = poly([V[(0, 0, 1)], V[(1, 0, 1)], V[(1, 1, 1)], V[(0, 1, 1)]], col, 1.8, col, .18)
    b += poly([V[(1, 0, 0)], V[(1, 1, 0)], V[(1, 1, 1)], V[(1, 0, 1)]], col, 1.8, col, .10)
    b += poly([V[(0, 1, 0)], V[(1, 1, 0)], V[(1, 1, 1)], V[(0, 1, 1)]], col, 1.8, col, .05)
    for e in (((0, 0, 0), (1, 0, 0)), ((0, 0, 0), (0, 1, 0)), ((0, 0, 0), (0, 0, 1))):
        b += line(*V[e[0]], *V[e[1]], col, 1, '3 3')
    return b


def figs():
    s = 80
    P1 = _iso((110, 120), s * .816)
    P2 = _iso((320, 115), s)
    b = _cubo(P1, AC) + _cubo(P2, C4)
    o1, o2 = P1(0, 0, 0), P2(0, 0, 0)
    for P, o in ((P1, o1), (P2, o2)):
        for v, l in (((1.6, 0, 0), 'x'), ((0, 1.6, 0), 'y'), ((0, 0, 1.6), 'z')):
            q = P(*v)
            b += line(*o, *q, MU, 1, '6 3') + txt(q[0] + (-8 if l == 'x' else 6), q[1] + (4 if l != 'z' else -2), l, MU, 12, 'middle', True)
    b += txt(110, 255, 'Perspectiva isométrica', AC, 12, 'middle', True) + txt(110, 270, 'coeficiente 0,816', MU, 11, 'middle')
    b += txt(320, 255, 'Dibujo isométrico', C4, 12, 'middle', True) + txt(320, 270, 'medidas sin reducir (escala 1,22:1)', MU, 11, 'middle')
    f1 = svg(440, 280, b, 'Un mismo cubo en perspectiva isométrica reducida y en dibujo isométrico')
    rows = [('Isométrica', 'ejes a 120° · coef. 0,816 en los tres', AC), ('Dimétrica', 'dos coeficientes iguales', C4),
            ('Trimétrica', 'tres coeficientes distintos', C6), ('Caballera', 'plano XZ frontal en VM · eje y 135°, coef. 0,5 típico', C3),
            ('Militar', 'plano XY horizontal en VM · alturas en VM o reducidas', C5)]
    f2 = tabla(rows, x2=120, size=11.5, label='Tipos de axonometría y coeficientes de reducción')
    return [('Isométrica: perspectiva y dibujo', f1, 'La perspectiva isométrica reduce las medidas al 81,6 %; el dibujo isométrico las lleva sin reducir, por comodidad, y queda algo más grande.'),
            ('Tipos de axonometría', f2, 'Ortogonales (isométrica, dimétrica, trimétrica) y oblicuas (caballera y militar).')]


T = dict(
    n=10, id='axonometria', titulo='Sistema axonométrico: isométrica, caballera y militar', bloque='Sistemas de representación', saberes=['B5'],
    objetivo='Distinguir los tipos de axonometría, calcular coeficientes y escalas axonométricas y dibujar piezas en isométrica y en caballera a partir de sus vistas.',
    flash=[
        'Axonometría ortogonal: proyección perpendicular sobre un plano oblicuo a los tres ejes; triángulo de trazas.',
        'Isométrica: ángulos de 120° entre ejes; coeficiente de reducción 0,816 (√(2/3)) en los tres.',
        'Dibujo isométrico: medidas sin reducir; la figura sale 1,22 veces mayor que la perspectiva.',
        'Caballera: cara frontal en verdadera magnitud; eje y oblicuo (por ejemplo, a 135°) con coeficiente de reducción (0,5 es habitual).',
        'Circunferencias: en isométrica se ven como elipses (se trazan con óvalos o por puntos).',
    ],
    cero=[
        'Una axonometría es un dibujo en «3D» que se puede medir: las tres direcciones del espacio se dibujan con ángulos y reducciones fijas.',
        'La isométrica reparte igual las tres direcciones; la caballera deja la cara de delante sin deformar, como en los dibujos de muebles.',
        'En la PAU suelen darte las vistas de una pieza y pedir su perspectiva.',
    ],
    fondo=[
        ('Fundamentos', r'''<p>En la <b>axonometría ortogonal</b> se proyecta el triedro de referencia (ejes X, Y, Z) ortogonalmente sobre un plano que corta a los tres ejes; sus intersecciones forman el <b>triángulo de trazas</b>, cuyo ortocentro es la proyección del origen. Como los ejes están inclinados, las medidas se reducen: el <b>coeficiente de reducción</b> de cada eje es el coseno del ángulo que forma con el plano de cuadro. Cumplen u² + v² + w² = 2. Si los tres son iguales, <b>isométrica</b> (ejes a 120°, triángulo de trazas equilátero, coeficiente √(2/3) ≈ 0,816); si dos son iguales, <b>dimétrica</b>; si los tres distintos, <b>trimétrica</b>. Los coeficientes se obtienen gráficamente abatiendo los triángulos formados por dos ejes y el lado correspondiente del triángulo de trazas.</p>'''),
        ('Isométrica práctica', r'''<p>Se distingue la <b>perspectiva isométrica</b> (medidas multiplicadas por 0,816, con la <b>escala isométrica</b>) del <b>dibujo isométrico</b> (medidas en verdadera magnitud sobre los ejes, mucho más rápido; la pieza queda un 22 % mayor). Las líneas paralelas a los ejes se miden directamente; las no paralelas se trazan uniendo puntos obtenidos por coordenadas (método del <b>encajado</b>: primero el prisma envolvente, después se recorta). Las circunferencias situadas en planos paralelos a los coordenados se ven como <b>elipses</b>; en dibujo isométrico se aproximan con un <b>óvalo</b> de cuatro centros inscrito en el rombo que representa al cuadrado circunscrito.</p>'''),
        ('Axonometrías oblicuas', r'''<p>En la <b>perspectiva caballera</b>, el plano de cuadro es paralelo a un plano coordenado (XZ): las figuras frontales se ven en <b>verdadera magnitud</b> y el eje Y (de profundidad) se dibuja oblicuo, con un ángulo (habitualmente 135° respecto a X) y un <b>coeficiente de reducción</b> (0,5; 2/3; 3/4). Las circunferencias frontales son circunferencias. En la <b>perspectiva militar</b> (o planimétrica) el plano horizontal está en verdadera magnitud: se gira la planta y se levantan las alturas; es muy usada en arquitectura y urbanismo.</p>
<div class="box trap"><b>Cuidado</b> Indica siempre si dibujas perspectiva isométrica (reducida) o dibujo isométrico: los enunciados de la PAU suelen especificarlo.</div>'''),
    ],
    reel='d-t10-axonometria', sim=('axono', 'Calculadora axonométrica', 'Elige el tipo de axonometría y una medida real: el simulador calcula la medida en el dibujo para cada eje y dibuja un prisma con esas dimensiones.'),
    ejemplos=[
        dict(t='Calcula', enun=r'''<p>Una arista mide 50 mm. ¿Cuánto medirá en perspectiva isométrica? ¿Y en dibujo isométrico?</p>''',
             sol=r'''<p>Perspectiva: 50 · 0,816 ≈ <b>40,8 mm</b>. Dibujo isométrico: <b>50 mm</b> (sin reducción). Comprueba: 50 / 40,8 ≈ 1,22.</p>'''),
        dict(t='Calcula', enun=r'''<p>En caballera con coeficiente 0,5 y eje y a 135°, un prisma mide 60 × 40 × 30 (x, y, z). ¿Qué medidas se llevan?</p>''',
             sol=r'''<p>x = <b>60 mm</b> y z = <b>30 mm</b> en verdadera magnitud (cara frontal). y = 40 · 0,5 = <b>20 mm</b> sobre el eje oblicuo.</p>'''),
        dict(t='Razona', enun=r'''<p>¿Por qué en isométrica u = v = w = √(2/3)?</p>''',
             sol=r'''<p>Se cumple u² + v² + w² = 2. Si los tres son iguales, 3u² = 2 → u = √(2/3) ≈ 0,816.</p>'''),
    ],
    test=[
        dict(q='El coeficiente de reducción isométrico es…', o=[('0,816', True, '√(2/3).'), ('0,5', False, 'Típico de caballera.'), ('1', False, 'Dibujo isométrico.'), ('0,707', False, 'No.')]),
        dict(q='En caballera, la cara frontal se ve…', o=[('En verdadera magnitud', True, 'Plano de cuadro paralelo a XZ.'), ('Reducida a la mitad', False, 'Eso es el eje y.'), ('Como elipse', False, 'No.'), ('Deformada', False, 'No.')]),
        dict(q='En la militar está en verdadera magnitud…', o=[('El plano horizontal', True, 'La planta.'), ('El alzado', False, 'Caballera.'), ('Nada', False, 'No.'), ('El perfil', False, 'No.')]),
        dict(q='u² + v² + w² vale en axonometría ortogonal…', o=[('2', True, 'Relación fundamental.'), ('1', False, 'No.'), ('3', False, 'No.'), ('0', False, 'No.')]),
    ],
    trucos=['Dibuja primero el prisma envolvente («la caja») y luego recorta.', 'Las paralelas en la pieza siguen paralelas en la axonometría: úsalo para comprobar.', 'Óvalo isométrico: dos centros en los vértices obtusos del rombo y los otros dos donde las rectas que unen esos vértices con los puntos medios de los lados opuestos cortan a la diagonal mayor.'],
    errores=['Medir con coeficiente en una arista que no es paralela a ningún eje.', 'Mezclar perspectiva isométrica y dibujo isométrico en la misma pieza.', 'Dibujar circunferencias como círculos en isométrica.'],
    videos=[('VmpbWYCvEhk', 'Ejercicio de sistema axonométrico isométrico resuelto', 'Di.Técnico')],
    mas=r'''<p>Practica el paso de vistas a perspectiva en <a href="https://www.geogebra.org/3d" rel="noopener" target="_blank">GeoGebra 3D</a>, sin registro: crea un prisma, gíralo hasta la posición isométrica y compara con tu dibujo.</p>''',
)
