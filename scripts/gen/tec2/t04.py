from svgs import *
from ._fig import tabla


def figs():
    b = arrow_defs()
    X = lambda x: 40 + x * 70
    b += f'<rect x="{X(0)}" y="60" width="{X(6) - X(0)}" height="14" rx="3" fill="{AC}" opacity=".35" stroke="{AC}"/>'
    b += f'<path d="M{X(0)} 74 l-12 20 h24 z" fill="none" stroke="{FG}" stroke-width="2"/><path d="M{X(6)} 74 l-12 20 h24 z" fill="none" stroke="{FG}" stroke-width="2"/>'
    b += f'<circle cx="{X(6) - 6}" cy="98" r="3" fill="none" stroke="{FG}"/><circle cx="{X(6) + 6}" cy="98" r="3" fill="none" stroke="{FG}"/>'
    b += line(X(2), 12, X(2), 58, C4, 3, arrow=True) + txt(X(2) + 8, 22, 'P = 12 kN', C4, 13, 'start', True)
    b += line(X(0), 140, X(0), 100, C6, 3, arrow=True) + txt(X(0), 156, 'R_A = 8 kN', C6, 13, 'middle', True)
    b += line(X(6), 140, X(6), 106, C6, 3, arrow=True) + txt(X(6), 156, 'R_B = 4 kN', C6, 13, 'middle', True)
    b += line(X(0), 118, X(2), 118, MU, 1, '3 3') + txt(X(1), 114, '2 m', MU, 12) + line(X(2), 118, X(6), 118, MU, 1, '3 3') + txt(X(4), 114, '4 m', MU, 12)
    b += txt(X(0) - 4, 50, 'A', FG, 14, 'end', True) + txt(X(6) + 4, 50, 'B', FG, 14, 'start', True)
    f1 = svg(500, 168, b, 'Viga biapoyada con carga puntual')
    P = Plot(460, 300, (0, 6), (-6, 18), pad=40)
    P.axes(xt=[1, 2, 3, 4, 5], yt=[-4, 4, 8, 12, 16], xl='x (m)', yl='')
    P.curve(lambda x: 8 if x < 2 else -4, 0, 6, c=C2)
    P.curve(lambda x: 8 * x if x <= 2 else 16 - 4 * (x - 2), 0, 6, c=C4)
    P.label(0.9, 9.5, 'V (kN)', C2, 13)
    P.dot(2, 16, C4, 5, label='M máx = 16 kN·m', dx=8, dy=-6, size=12)
    f2 = P.render('Diagramas de cortantes y flectores')
    return [('Equilibrio de una viga', f1, 'Apoyo fijo en A (dos reacciones) y móvil en B (solo vertical). Sin cargas horizontales, solo hay reacciones verticales.'),
            ('Cortantes y flectores', f2, 'El momento flector es máximo donde el cortante cambia de signo, bajo la carga puntual.')]


T = dict(
    n=4, id='vigas', titulo='Estructuras: vigas, cortantes y flectores', bloque='Sistemas mecánicos', saberes=['C1'],
    objetivo='Calcular las reacciones de vigas biapoyadas y en voladizo con cargas puntuales y repartidas, dibujar los diagramas de esfuerzos cortantes y momentos flectores y localizar la sección más solicitada.',
    flash=[
        'Equilibrio: ΣFx = 0, ΣFy = 0, ΣM = 0 (en cualquier punto).',
        'Carga repartida q (kN/m) en una longitud L: equivale a q·L en su centro.',
        'Cortante V(x): suma de fuerzas verticales a la izquierda de la sección.',
        'Flector M(x): suma de momentos a la izquierda; dM/dx = V; M es máximo donde V = 0 o cambia de signo.',
        'Voladizo con P en el extremo: M empotramiento = P·L; biapoyada con q: M máx = q·L²/8.',
    ],
    cero=[
        'Una viga es una barra horizontal apoyada que soporta cargas: un puente, una estantería, una grúa.',
        'Primero se calculan las fuerzas que hacen los apoyos (reacciones) para que no se caiga ni gire.',
        'Después se estudia, sección a sección, cuánto la intenta cortar (cortante) y doblar (flector) la carga.',
    ],
    fondo=[
        ('Apoyos y reacciones', r'''<p>Un <b>apoyo móvil</b> (rodillo) da una reacción perpendicular a la superficie; un <b>apoyo fijo</b> (articulación) da dos componentes; un <b>empotramiento</b> da dos fuerzas y un momento. Una estructura es <b>isostática</b> si las ecuaciones de la estática bastan para calcular las reacciones. Se aplican tres ecuaciones: ΣFx = 0, ΣFy = 0 y ΣM = 0; conviene tomar momentos en un apoyo para eliminar su reacción. Una carga repartida uniforme q se sustituye por su resultante q·L aplicada en el centro del tramo cargado.</p>'''),
        ('Esfuerzo cortante', r'''<p>En una sección de la viga a distancia x de A, el <b>esfuerzo cortante</b> V(x) es la suma de las fuerzas verticales a su izquierda (hacia arriba, positivas). Con cargas puntuales el diagrama es escalonado: salta en cada carga o reacción. Con carga repartida es una recta de pendiente −q. En una viga biapoyada con P en a: V = R_A entre A y la carga y V = R_A − P después.</p>'''),
        ('Momento flector', r'''<p>El <b>momento flector</b> M(x) es la suma de los momentos respecto a la sección de las fuerzas a su izquierda (positivo si la viga se curva con la concavidad hacia arriba). Con cargas puntuales M es lineal a tramos; con carga repartida, una parábola. Se cumple dM/dx = V, así que el <b>máximo</b> está donde el cortante se anula o cambia de signo. En los extremos apoyados M = 0. En un voladizo el máximo está en el empotramiento. Ese momento máximo es el que se usa para dimensionar la viga: σ = M/W, siendo W el módulo resistente de la sección.</p>'''),
        ('Esfuerzos en estructuras', r'''<p>Los elementos pueden trabajar a <b>tracción</b> (tirantes, cables), <b>compresión</b> (pilares; riesgo de pandeo si son esbeltos), <b>flexión</b> (vigas), <b>cortadura</b> (remaches, pasadores) y <b>torsión</b> (ejes). Las cerchas trianguladas de las naves industriales o de las grúas del puerto de Cartagena reparten las cargas en barras que solo trabajan a tracción o compresión.</p>
<div class="box trap"><b>Cuidado</b> El momento de una carga repartida se calcula con su resultante q·L por la distancia a su centro, no al extremo.</div>'''),
    ],
    reel='t-t4-vigas', sim=('viga', 'Viga biapoyada', 'Coloca una carga puntual y una repartida y observa las reacciones y los diagramas de cortantes y flectores.'),
    ejemplos=[
        dict(t='Carga puntual', enun=r'''<p>Viga biapoyada de 6 m con una carga de 12 kN a 2 m del apoyo A. Calcula las reacciones y el momento máximo.</p>''',
             sol=r'''<p>ΣM_A = 0: R_B·6 − 12·2 = 0 → R_B = <b>4 kN</b>. ΣFy = 0: R_A = 12 − 4 = <b>8 kN</b>. V = 8 kN entre 0 y 2 m y −4 kN entre 2 y 6 m. M máx (en x = 2 m) = R_A·2 = <b>16 kN·m</b>.</p>'''),
        dict(t='Carga repartida', enun=r'''<p>Viga biapoyada de 4 m con una carga uniforme de 5 kN/m en toda su longitud. Reacciones, cortante y flector máximo.</p>''',
             sol=r'''<p>Resultante 5·4 = 20 kN en el centro: R_A = R_B = <b>10 kN</b>. V(x) = 10 − 5x (se anula en x = 2 m). M(x) = 10x − 2,5x²; M máx = M(2) = 20 − 10 = <b>10 kN·m</b> = qL²/8.</p>'''),
        dict(t='Voladizo', enun=r'''<p>Una ménsula de 2 m empotrada en una pared soporta 3 kN en su extremo. Calcula las reacciones en el empotramiento.</p>''',
             sol=r'''<p>Reacción vertical R = <b>3 kN</b> hacia arriba. Momento de empotramiento M = 3·2 = <b>6 kN·m</b>. El cortante es constante (3 kN) y el flector crece linealmente desde 0 en el extremo libre hasta 6 kN·m (con signo negativo, la viga se curva hacia abajo) en la pared.</p>'''),
    ],
    test=[
        dict(q='Un empotramiento aporta…', o=[
            ('Dos fuerzas y un momento', True, 'Impide desplazarse y girar.'),
            ('Una fuerza', False, 'Apoyo móvil.'),
            ('Dos fuerzas', False, 'Articulación.'),
            ('Solo un momento', False, 'No.')]),
        dict(q='Una carga de 4 kN/m sobre 3 m equivale a…', o=[
            ('12 kN en el centro del tramo', True, 'q·L.'),
            ('12 kN en el extremo', False, 'En el centro.'),
            ('4 kN en el centro', False, 'Falta multiplicar.'),
            ('1,33 kN', False, 'No.')]),
        dict(q='El momento flector es máximo donde…', o=[
            ('El cortante se anula o cambia de signo', True, 'dM/dx = V.'),
            ('El cortante es máximo', False, 'No.'),
            ('Están los apoyos', False, 'En apoyos simples M = 0.'),
            ('Siempre en el centro', False, 'Solo si la carga es simétrica.')]),
        dict(q='M máx en una biapoyada con carga uniforme q en toda la luz L:', o=[
            ('q·L²/8', True, 'En el centro.'),
            ('q·L²/2', False, 'Voladizo con q.'),
            ('q·L/2', False, 'Es la reacción.'),
            ('q·L²/4', False, 'No.')]),
    ],
    trucos=['Toma momentos en un apoyo: desaparece una incógnita.', 'Comprueba siempre que R_A + R_B = cargas totales.', 'Dibuja V primero; M se deduce de las áreas del diagrama de V.'],
    errores=['Olvidar el signo de las cargas en ΣFy.', 'Colocar la resultante de q en el extremo.', 'Poner momento distinto de cero en un apoyo simple.'],
    videos=[('GkIUejAV9Zk', 'Diagramas de cortantes y flectores de una viga biapoyada con carga puntual', 'resistencia_de_materiales')],
    mas=r'''<p>Lee el artículo <a href="https://es.wikipedia.org/wiki/Viga" rel="noopener" target="_blank">Viga</a> de Wikipedia, con los tipos de apoyos y las fórmulas de los casos más frecuentes, y comprueba tus resultados con el simulador de esta página.</p>''',
)
