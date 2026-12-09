from svgs import *
from ._fig import pt, lt, poly, tabla, math


def figs():
    a, y0 = 120, 115
    R = a / math.sqrt(3)
    h = a * math.sqrt(2 / 3)
    O = (150, y0 + 30 + R)
    V = [(O[0] + R * math.cos(math.radians(t)), O[1] - R * math.sin(math.radians(t))) for t in (90, 210, 330)]
    b = lt(20, 300, y0)
    b += poly(V, AC, 2, AC, .08)
    for v in V:
        b += line(*v, *O, AC, 1.4)
    b += pt(*O, "D′", AC, 6, 14)
    for v, l in zip(V, 'ABC'):
        b += line(v[0], v[1], v[0], y0, MU, .8, '2 3') + pt(*v, l + '′', AC, 6 if l != 'B' else -22, 4 if l != 'A' else -6)
    D2 = (O[0], y0 - h)
    xs = sorted(set(round(v[0], 1) for v in V))
    b += line(min(xs), y0, max(xs), y0, C4, 2.4)
    b += line(V[1][0], y0, D2[0], D2[1], C4, 2) + line(V[2][0], y0, D2[0], D2[1], C4, 2) + line(V[0][0], y0, D2[0], D2[1], C4, 1.4, '5 3')
    b += line(D2[0], D2[1], O[0], O[1], MU, .8, '2 3')
    b += pt(*D2, "D″", C4, 6, -4)
    b += line(250, y0, 250, D2[1], C6, 1.2) + txt(256, (y0 + D2[1]) / 2 + 4, 'h = a·√(2/3)', C6, 11, 'start', True)
    f1 = svg(360, 310, b, 'Tetraedro regular apoyado por una cara en el plano horizontal, en planta y alzado')
    rows = [('Tetraedro', '4 caras triangulares · h = a·√(2/3) ≈ 0,816a', AC),
            ('Hexaedro (cubo)', '6 cuadrados · diagonal = a·√3', C4),
            ('Octaedro', '8 triángulos · diagonal = a·√2', C6),
            ('Sección principal', 'plano por una arista y el punto medio de la opuesta', C3),
            ('Sección por un plano', 'intersecciones de aristas · VM por abatimiento', C5)]
    f2 = tabla(rows, x2=150, size=11.5, label='Poliedros regulares de la PAU: relaciones métricas y secciones')
    return [('Tetraedro en diédrico', f1, 'La planta es un triángulo equilátero con sus medianas; el vértice superior está sobre el centro, a altura h.'),
            ('Relaciones métricas', f2, 'Con la sección principal (un triángulo con lados a, la altura de cara y la altura de cara) se obtiene la altura del tetraedro.')]


T = dict(
    n=8, id='poliedros', titulo='Poliedros regulares en sistema diédrico y sus secciones', bloque='Sistemas de representación', saberes=['B3', 'B2'],
    objetivo='Representar tetraedro, hexaedro y octaedro en diédrico apoyados por una cara, una arista o un vértice, determinar sus relaciones métricas y hallar secciones planas en verdadera magnitud.',
    flash=[
        'Cinco poliedros regulares (sólidos platónicos); en la PAU: tetraedro, hexaedro (cubo) y octaedro.',
        'Tetraedro apoyado en una cara: planta = triángulo equilátero con medianas; altura h = a·√(2/3).',
        'Sección principal del tetraedro: triángulo isósceles con lados a, ha, ha (ha = a·√3/2, altura de cara).',
        'Octaedro con una diagonal vertical: planta = cuadrado de lado a; altura total = a·√2.',
        'Sección plana: intersección de cada arista con el plano; verdadera magnitud por abatimiento o cambio de plano.',
    ],
    cero=[
        'Un dado de rol de cuatro caras es un tetraedro; el de ocho, un octaedro. Todas sus caras y aristas son iguales.',
        'Dibujarlos en planta y alzado exige conocer su altura real, que no se ve directamente: se obtiene con una sección auxiliar.',
        'Después, el examen suele pedir cortarlos con un plano y dibujar la sección en verdadera magnitud.',
    ],
    fondo=[
        ('Los sólidos platónicos', r'''<p>Un <b>poliedro regular</b> tiene todas sus caras polígonos regulares iguales y en cada vértice concurren las mismas caras. Solo hay cinco: tetraedro (4 triángulos), hexaedro o cubo (6 cuadrados), octaedro (8 triángulos), dodecaedro (12 pentágonos) e icosaedro (20 triángulos). Cumplen la <b>fórmula de Euler</b>: C + V = A + 2. El tetraedro es <b>autodual</b>; el cubo y el octaedro son <b>duales</b> entre sí (los centros de las caras de uno son los vértices del otro).</p>'''),
        ('Representación', r'''<p><b>Tetraedro apoyado por una cara</b> en el PH: la planta es el triángulo equilátero ABC con el vértice D′ en su centro (las aristas laterales se ven como medianas). La altura se halla con la <b>sección principal</b>: el triángulo formado por una arista (a), y las dos alturas de cara (a·√3/2); su altura es h = a·√(2/3). En el alzado se marca D″ a cota h. <b>Cubo apoyado por una cara</b>: planta y alzado cuadrados. Si se apoya por una arista o se pide con una diagonal vertical, se usa la sección diagonal (rectángulo de lados a y a·√2). <b>Octaedro con una diagonal vertical</b>: planta cuadrada de lado a con sus diagonales; los vértices superior e inferior están sobre el centro a distancia a·√2/2 del plano medio. Apoyado por una cara, su planta es un hexágono regular con dos triángulos equiláteros superpuestos.</p>'''),
        ('Secciones planas', r'''<p>Para cortar un poliedro con un plano α se halla la intersección de cada arista con el plano (recta-plano) o, más rápido, se usan las propiedades de la <b>homología</b> (pirámide) o la <b>afinidad</b> (prisma). Si el plano es proyectante, la sección se ve directamente en una proyección como un segmento y basta con trasladar los puntos a la otra. Se dibuja la sección en ambas proyecciones con la visibilidad correcta y luego su <b>verdadera magnitud</b> por abatimiento o cambio de plano. Sección clásica: un cubo cortado por un plano perpendicular a una diagonal por su punto medio da un <b>hexágono regular</b>.</p>
<div class="box trap"><b>Cuidado</b> La arista oculta del tetraedro o del octaedro se dibuja discontinua: la visibilidad puntúa en la PAU.</div>'''),
    ],
    reel='d-t8-poliedros', sim=('poliedros', 'Calculadora de poliedros', 'Elige poliedro y arista: el simulador calcula altura, diagonales, radios de las esferas inscrita y circunscrita, y comprueba la fórmula de Euler.'),
    ejemplos=[
        dict(t='Calcula', enun=r'''<p>Un tetraedro regular de arista 60 mm se apoya por una cara. ¿Qué cota tiene el vértice superior?</p>''',
             sol=r'''<p>h = a·√(2/3) = 60 · 0,8165 ≈ <b>49 mm</b>. Gráficamente: dibuja la sección principal, triángulo de lados 60, 52 y 52 mm (52 ≈ 60·√3/2), y mide su altura.</p>'''),
        dict(t='Calcula', enun=r'''<p>Un octaedro de arista 50 mm tiene una diagonal vertical. ¿Cuál es su altura total?</p>''',
             sol=r'''<p>La diagonal del octaedro es la diagonal del cuadrado ecuatorial: a·√2 = 50·1,414 ≈ <b>70,7 mm</b>. Los vértices superior e inferior están a 35,4 mm del plano del cuadrado.</p>'''),
        dict(t='Razona', enun=r'''<p>¿Qué sección produce en un cubo un plano perpendicular a una diagonal por su punto medio?</p>''',
             sol=r'''<p>Corta a seis aristas en sus puntos medios: es un <b>hexágono regular</b> de lado a·√2/2. Se obtiene fácilmente si el cubo se coloca con la diagonal de punta (tras dos cambios de plano), porque el plano queda frontal.</p>'''),
    ],
    test=[
        dict(q='La altura de un tetraedro regular de arista a es…', o=[('a·√(2/3)', True, '≈ 0,816a.'), ('a·√3/2', False, 'Altura de cada cara.'), ('a·√2', False, 'Diagonal del cuadrado.'), ('a', False, 'No.')]),
        dict(q='¿Qué poliedros son duales entre sí?', o=[('Cubo y octaedro', True, '6 caras ↔ 6 vértices.'), ('Tetraedro y cubo', False, 'No.'), ('Octaedro y tetraedro', False, 'No.'), ('Cubo y dodecaedro', False, 'Dodecaedro e icosaedro son duales.')]),
        dict(q='Fórmula de Euler:', o=[('C + V = A + 2', True, 'Cubo: 6 + 8 = 12 + 2.'), ('C + A = V + 2', False, 'No.'), ('C = V', False, 'No.'), ('A = C + V', False, 'No.')]),
        dict(q='La sección de un prisma por un plano y su base se relacionan por…', o=[('Afinidad', True, 'Dirección: aristas.'), ('Inversión', False, 'No.'), ('Homología de centro el vértice', False, 'Eso es la pirámide.'), ('Ninguna relación', False, 'No.')]),
    ],
    trucos=['Memoriza: h tetraedro ≈ 0,82a; diagonal del cubo a√3; diagonal del octaedro a√2.', 'Dibuja siempre la sección principal al margen: te da la altura con precisión.', 'Nombra los vértices igual en planta y alzado y usa líneas de referencia finas.'],
    errores=['Usar la altura de la cara como altura del tetraedro.', 'Olvidar la arista oculta.', 'No llevar la sección a verdadera magnitud cuando se pide.'],
    videos=[('SscK9NgEwMA', 'Sección de un tetraedro por un plano oblicuo (Selectividad de Murcia 2002)', 'Dibujo Técnico por un Tubo')],
    mas=r'''<p>Construye los cinco sólidos platónicos recortando sus desarrollos. En <a href="https://www.geogebra.org/3d" rel="noopener" target="_blank">GeoGebra 3D</a> puedes crearlos con los comandos Tetraedro[], Cubo[] y Octaedro[] y cortarlos con planos.</p>''',
)
