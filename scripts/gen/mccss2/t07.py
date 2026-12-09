from svgs import *


def figs():
    b = ''
    cab = ['', 'Deporte', 'No deporte', 'Total']
    filas = [['Chicas', '70', '50', '120'], ['Chicos', '30', '50', '80'], ['Total', '100', '100', '200']]
    for j, c in enumerate(cab):
        b += txt(60 + j * 95, 30, c, AC, 14, bold=True)
    for i, r in enumerate(filas):
        y = 62 + i * 38
        b += f'<rect x="12" y="{y - 24}" width="386" height="32" rx="8" fill="{AC if i < 2 else FG}" opacity="{.06 if i < 2 else .1}"/>'
        for j, c in enumerate(r):
            b += txt(60 + j * 95, y, c, FG if j else AC, 15, bold=(j == 0 or (i == 0 and j == 1)))
    b += f'<rect x="108" y="38" width="90" height="32" rx="8" fill="none" stroke="{C4}" stroke-width="2.5"/>'
    b += txt(205, 190, 'P(chica | deporte) = 70 / 100 = 0,7', C4, 15, bold=True)
    f1 = svg(410, 205, b, 'Tabla de contingencia de 200 estudiantes por sexo y práctica de deporte')
    b = arrow_defs() + f'<circle cx="26" cy="130" r="6" fill="{FG}"/>'
    for nm, p, q, y in (('M1', .45, .02, 40), ('M2', .35, .03, 130), ('M3', .20, .05, 220)):
        b += line(32, 130, 130, y, AC, 2) + txt(76, (130 + y) / 2 - 6, nf(p, 2), AC, 13, bold=True)
        b += f'<rect x="130" y="{y - 15}" width="46" height="30" rx="8" fill="{AC}" opacity=".15" stroke="{AC}"/>' + txt(153, y + 5, nm, FG, 14, bold=True)
        b += line(176, y, 262, y - 18, C4, 2) + txt(218, y - 16, nf(q, 2), C4, 12, bold=True) + txt(268, y - 14, f'D → {nf(p * q, 4)}', C4, 13, 'start', True)
        b += line(176, y, 262, y + 18, C6, 1.6) + txt(268, y + 23, 'no D', C6, 13, 'start')
    b += txt(205, 278, 'P(D) = 0,009 + 0,0105 + 0,01 = 0,0295', FG, 14, bold=True)
    f2 = svg(410, 290, b, 'Árbol de tres máquinas y piezas defectuosas')
    return [('Tabla de contingencia', f1, 'La condicionada se lee dentro de una fila o columna: el total de esa fila o columna es el nuevo «todo».'),
            ('Árbol de probabilidad total', f2, 'Multiplica por las ramas y suma los caminos que acaban en D. Bayes: un camino entre el total.')]


T = dict(
    n=7, id='probabilidad', titulo='Probabilidad: tablas, árboles y Bayes', bloque='Estadística y probabilidad', saberes=['B4', 'E1', 'F3'],
    objetivo='Calcular probabilidades con tablas de contingencia y diagramas de árbol, usar la probabilidad condicionada y la independencia, y aplicar los teoremas de la probabilidad total y de Bayes.',
    flash=[
        'Laplace: favorables / posibles. \\(P(\\bar A)=1-P(A)\\).',
        '\\(P(A\\cup B)=P(A)+P(B)-P(A\\cap B)\\).',
        '\\(P(A|B)=\\frac{P(A\\cap B)}{P(B)}\\). En una tabla: casilla / total de la fila o columna de B.',
        'Independientes \\(\\iff P(A\\cap B)=P(A)P(B)\\).',
        'Total: \\(P(B)=\\sum P(A_i)P(B|A_i)\\). Bayes: \\(P(A_k|B)=\\frac{P(A_k)P(B|A_k)}{P(B)}\\).',
    ],
    cero=[
        'Una encuesta en un instituto de Cartagena cruza dos preguntas: chica o chico, y si practica deporte. Con la tabla de resultados se pueden calcular muchas probabilidades sin fórmulas complicadas: basta con contar.',
        'La clave del tema es la probabilidad condicionada: cuánto cambia la probabilidad de algo cuando sabemos que ha pasado otra cosa. No es lo mismo «la probabilidad de ser chica» que «la probabilidad de ser chica sabiendo que hace deporte».',
        'Cuando los datos vienen en porcentajes por etapas (qué máquina fabricó la pieza y si salió defectuosa), el diagrama de árbol ordena las cuentas, y el teorema de Bayes permite ir «hacia atrás»: si la pieza es defectuosa, ¿qué máquina es la sospechosa?',
    ],
    fondo=[
        ('Sucesos y reglas básicas', r'''<div class="eqd">\[P(A\cup B)=P(A)+P(B)-P(A\cap B)\qquad P(\bar A)=1-P(A)\qquad P(\bar A\cap\bar B)=1-P(A\cup B)\]</div>
<p>La última es una ley de De Morgan: «ni A ni B» es lo contrario de «A o B».</p>'''),
        ('Tablas de contingencia', r'''<p>Completa siempre la tabla con totales de filas y columnas. Probabilidades: casilla / total general. Condicionadas: casilla / total de su fila o columna.</p>
<div class="box key"><b>Idea clave</b> «Sabiendo que…» o «entre los que…» indican una condicionada: cambia el denominador.</div>'''),
        ('Condicionada e independencia', r'''<div class="eqd">\[P(A|B)=\frac{P(A\cap B)}{P(B)}\qquad A,B\ \text{independientes}\iff P(A\cap B)=P(A)\,P(B)\]</div>
<div class="box trap"><b>Cuidado</b> Incompatibles (\(A\cap B=\varnothing\)) no es lo mismo que independientes.</div>'''),
        ('Árboles, probabilidad total y Bayes', r'''<p>Cada rama lleva una probabilidad condicionada; un camino se multiplica; un suceso es la suma de sus caminos.</p>
<div class="eqd">\[P(B)=\sum_iP(A_i)P(B|A_i)\qquad P(A_k|B)=\frac{P(A_k)P(B|A_k)}{P(B)}\]</div>
<p>Thomas Bayes (s. XVIII) dejó el teorema sin publicar; lo dio a conocer su amigo Richard Price.</p>'''),
    ],
    reel='mc-t7-tablas', sim=('bayes', 'Árbol de Bayes con deslizadores', 'Mueve las probabilidades de las ramas: el simulador recalcula la probabilidad total y la de Bayes.'),
    ejemplos=[
        dict(t='Tabla de contingencia', enun=r'En un IES de Cartagena hay 200 estudiantes: 120 chicas y 80 chicos. Practican deporte 70 chicas y 30 chicos. Se elige uno al azar. Calcula \(P(\text{deporte})\), \(P(\text{chica}|\text{deporte})\), \(P(\text{deporte}|\text{chica})\) y di si «chica» y «deporte» son independientes.',
             sol=r'''<p>\(P(D)=\frac{100}{200}=0{,}5\). \(P(Ch|D)=\frac{70}{100}=0{,}7\). \(P(D|Ch)=\frac{70}{120}\approx0{,}5833\).</p>
<p>\(P(Ch\cap D)=0{,}35\) y \(P(Ch)P(D)=0{,}6\cdot0{,}5=0{,}3\): distintos.</p><p class="sol-ok">0,5 · 0,7 · 0,5833 · no son independientes.</p>'''),
        dict(t='Conservera de Molina de Segura (Bayes)', enun=r'Tres máquinas fabrican el 45 %, 35 % y 20 % de las latas, con un 2 %, 3 % y 5 % de defectuosas. Calcula la probabilidad de que una lata sea defectuosa y, si lo es, la de que venga de la tercera máquina.',
             sol=r'''<p>\(P(D)=0{,}45\cdot0{,}02+0{,}35\cdot0{,}03+0{,}20\cdot0{,}05=0{,}009+0{,}0105+0{,}01=0{,}0295\).</p>
<p>\(P(M_3|D)=\frac{0{,}01}{0{,}0295}\approx0{,}3390\).</p><p class="sol-ok">0,0295 y ≈ 0,339.</p>'''),
        dict(t='Unión e independencia', enun=r'\(P(A)=0{,}4\), \(P(B)=0{,}5\), \(P(A\cup B)=0{,}7\). Halla \(P(A\cap B)\), di si son independientes y calcula \(P(\bar A\cap\bar B)\).',
             sol=r'''<p>\(P(A\cap B)=0{,}4+0{,}5-0{,}7=0{,}2=0{,}4\cdot0{,}5\): independientes.</p><p>\(P(\bar A\cap\bar B)=1-P(A\cup B)=0{,}3\).</p><p class="sol-ok">0,2 · sí · 0,3.</p>'''),
    ],
    test=[
        dict(q='En la tabla del ejemplo 1, \\(P(\\text{chico}|\\text{no deporte})\\) es…', o=[
            ('0,5', True, '50 chicos de los 100 que no hacen deporte.'),
            ('0,25', False, 'Eso es 50/200: falta condicionar.'),
            ('0,625', False, 'Es \\(P(\\text{no deporte}|\\text{chico})=50/80\\).'),
            ('0,4', False, 'Es \\(P(\\text{chico})\\).')]),
        dict(q='\\(P(A\\cap B)=P(A)P(B)\\) significa que A y B son…', o=[
            ('Independientes', True, 'Es la definición.'),
            ('Incompatibles', False, 'Incompatibles es \\(P(A\\cap B)=0\\).'),
            ('Contrarios', False, 'Contrarios son \\(B=\\bar A\\).'),
            ('Iguales', False, 'No.')]),
        dict(q='Bayes calcula…', o=[
            ('La probabilidad de una causa conocido el efecto', True, '«Vuelta atrás» en el árbol.'),
            ('La probabilidad del efecto', False, 'Eso es la probabilidad total.'),
            ('La probabilidad de la unión', False, 'Es otra fórmula.'),
            ('El número de ramas', False, 'No.')]),
        dict(q='«Ni A ni B» es…', o=[
            ('\\(\\bar A\\cap\\bar B=\\overline{A\\cup B}\\)', True, 'Ley de De Morgan.'),
            ('\\(\\bar A\\cup\\bar B\\)', False, 'Eso es «no ocurren los dos a la vez».'),
            ('\\(A\\cap B\\)', False, 'Es que ocurren los dos.'),
            ('\\(\\bar A\\)', False, 'Falta B.')]),
    ],
    trucos=['Completa la tabla de contingencia entera antes de responder.', 'Escribe con letras cada suceso y lo que se pide: «P(Ch | D)».', 'Reto en grupo: haced una encuesta de dos preguntas en clase y calculad condicionadas con vuestros datos.'],
    errores=['Dividir entre el total general en una condicionada.', 'Confundir \\(P(A|B)\\) con \\(P(B|A)\\).', 'Sumar probabilidades de sucesos que no son incompatibles.'],
    videos=[('KrP1yKuYVn4', 'Probabilidad: tablas de contingencia', 'Mates con Andrés'),
            ('C5lQifk9ygE', 'Teorema de Bayes y probabilidad total: problema de selectividad', 'profesor10demates')],
    mas=r'''<p>Las tablas de contingencia son la herramienta básica de la sociología y la medicina para buscar relaciones entre variables. En la universidad aprenderás la prueba \(\chi^2\) (ji cuadrado), que decide si las diferencias de una tabla son reales o fruto del azar.</p>''',
)
