from svgs import *


def figs():
    # 1. árbol del Mar Menor
    b = arrow_defs()
    b += f'<circle cx="30" cy="150" r="7" fill="{FG}"/>'
    zonas = [('A', .5, .10, 50), ('B', .3, .20, 150), ('C', .2, .40, 250)]
    for z, p, q, y in zonas:
        b += line(36, 150, 140, y, AC, 2.2) + txt(80, (150 + y) / 2 - 6, nf(p, 1), AC, 14, bold=True)
        b += f'<rect x="140" y="{y - 16}" width="46" height="32" rx="9" fill="{AC}" fill-opacity=".15" stroke="{AC}"/>' + txt(163, y + 6, z, FG, 16, bold=True)
        b += line(186, y, 280, y - 22, C4, 2) + line(186, y, 280, y + 22, C6, 2)
        b += txt(232, y - 18, nf(q, 1), C4, 13, bold=True) + txt(232, y + 30, nf(1 - q, 1), C6, 13, bold=True)
        b += txt(286, y - 17, f'N  → {nf(p * q, 2)}', C4, 14, 'start', True) + txt(286, y + 27, 'no N', C6, 14, 'start')
    b += txt(210, 296, 'P(N) = 0,05 + 0,06 + 0,08 = 0,19', FG, 16, bold=True)
    f1 = svg(420, 310, b, 'Diagrama de árbol: tres zonas y la probabilidad de exceso de nitratos en cada una')
    # 2. Venn condicionada
    b = f'<rect x="10" y="10" width="380" height="220" rx="14" fill="none" stroke="{LN}" stroke-width="2"/>'
    b += f'<circle cx="150" cy="120" r="80" fill="{AC}" fill-opacity=".18" stroke="{AC}" stroke-width="2"/>'
    b += f'<circle cx="250" cy="120" r="80" fill="{C4}" fill-opacity=".18" stroke="{C4}" stroke-width="2"/>'
    b += txt(110, 125, 'A', AC, 22, bold=True) + txt(290, 125, 'B', C4, 22, bold=True) + txt(200, 125, 'A∩B', FG, 16, bold=True)
    b += txt(200, 262, 'P(A | B) = P(A∩B) / P(B): «dentro de B, qué parte es A»', FG, 14, bold=True)
    f2 = svg(400, 275, b, 'Diagrama de Venn: la probabilidad condicionada mira solo dentro de B')
    return [('Árbol: probabilidad total', f1, 'Se multiplica a lo largo de cada rama y se suman las ramas que acaban en el suceso buscado.'),
            ('Probabilidad condicionada', f2, 'Saber que ha ocurrido \\(B\\) reduce el «universo» a \\(B\\). La condicionada es la parte de \\(B\\) que también es \\(A\\).')]


T = dict(
    n=11, id='probabilidad', titulo='Probabilidad: condicionada, total y Bayes', bloque='Estadística y probabilidad', saberes=['B4', 'E1', 'E2', 'F3'],
    objetivo='Calcular probabilidades en experimentos compuestos con diagramas de árbol y tablas de contingencia, usar la probabilidad condicionada y la independencia, y aplicar los teoremas de la probabilidad total y de Bayes.',
    flash=[
        'Laplace: \\(P(A)=\\frac{\\text{casos favorables}}{\\text{casos posibles}}\\) si todos son equiprobables.',
        '\\(P(A\\cup B)=P(A)+P(B)-P(A\\cap B)\\); \\(P(\\bar A)=1-P(A)\\).',
        '\\(P(A|B)=\\frac{P(A\\cap B)}{P(B)}\\). Independientes \\(\\iff P(A\\cap B)=P(A)P(B)\\).',
        'Probabilidad total: \\(P(B)=\\sum P(A_i)P(B|A_i)\\).',
        'Bayes: \\(P(A_i|B)=\\frac{P(A_i)P(B|A_i)}{P(B)}\\): «vuelta atrás» en el árbol.',
    ],
    cero=[
        'La probabilidad es un número entre 0 y 1 que mide lo esperable que es algo. Cuando todos los resultados son igual de probables, es tan sencillo como contar: casos favorables entre casos posibles.',
        'La idea más importante del tema es que la información cambia las probabilidades. No es lo mismo la probabilidad de que llueva en Cartagena un día cualquiera que la de que llueva sabiendo que el cielo está completamente cubierto. Eso es la probabilidad condicionada.',
        'El teorema de Bayes da la vuelta a la pregunta: si una muestra de agua del Mar Menor tiene exceso de nitratos, ¿de qué zona es más probable que venga? Es la forma matemática de razonar como un detective, de los efectos a las causas.',
    ],
    fondo=[
        ('Sucesos y reglas básicas', r'''<p>\(A\cup B\) (ocurre alguno), \(A\cap B\) (ocurren los dos), \(\bar A\) (contrario). Leyes de De Morgan: \(\overline{A\cup B}=\bar A\cap\bar B\), \(\overline{A\cap B}=\bar A\cup\bar B\).</p>
<div class="eqd">\[P(A\cup B)=P(A)+P(B)-P(A\cap B)\qquad P(\bar A)=1-P(A)\]</div>
<p>Incompatibles: \(A\cap B=\varnothing\). No confundir con independientes.</p>'''),
        ('Probabilidad condicionada e independencia', r'''<div class="eqd">\[P(A|B)=\frac{P(A\cap B)}{P(B)}\qquad P(A\cap B)=P(B)\,P(A|B)\]</div>
<p>\(A\) y \(B\) son <b>independientes</b> si saber uno no cambia la probabilidad del otro: \(P(A|B)=P(A)\), o lo que es lo mismo, \(P(A\cap B)=P(A)P(B)\).</p>
<div class="box trap"><b>Cuidado</b> Incompatibles (no pueden ocurrir a la vez) e independientes (uno no influye en el otro) son ideas distintas. Dos sucesos incompatibles con probabilidad positiva nunca son independientes.</div>'''),
        ('Diagramas de árbol y tablas de contingencia', r'''<p>En un árbol, cada rama lleva una probabilidad condicionada. La probabilidad de un camino es el <b>producto</b> de sus ramas; la de un suceso, la <b>suma</b> de los caminos que acaban en él. En una tabla de doble entrada, las probabilidades condicionadas se leen dividiendo entre el total de la fila o columna.</p>
<p><b>Con o sin reemplazamiento</b>: si no se devuelve lo extraído, las probabilidades de la segunda extracción cambian.</p>'''),
        ('Probabilidad total y teorema de Bayes', r'''<p>Si \(A_1,\dots,A_n\) forman un sistema completo (no se solapan y cubren todo):</p>
<div class="eqd">\[P(B)=\sum_{i}P(A_i)\,P(B|A_i)\qquad P(A_k|B)=\frac{P(A_k)\,P(B|A_k)}{P(B)}\]</div>
<p>Bayes actualiza una probabilidad inicial (a priori) con una observación para dar una probabilidad a posteriori. Thomas Bayes, pastor y matemático inglés del siglo XVIII, no llegó a publicarlo: su amigo Richard Price lo dio a conocer tras su muerte.</p>
<div class="box key"><b>Idea clave</b> Bayes = (la rama que te interesa) / (todas las ramas que acaban en lo observado).</div>'''),
    ],
    reel='m2-t11-bayes', sim=('bayes', 'Árbol de Bayes con deslizadores', 'Mueve las probabilidades de las ramas: el árbol recalcula la probabilidad total y la de Bayes, y el cuadrado de áreas te deja verlo.'),
    ejemplos=[
        dict(t='¿Independientes?', enun=r'Sabemos que \(P(A)=0{,}5\), \(P(B)=0{,}4\) y \(P(A\cap B)=0{,}2\). Calcula \(P(A\cup B)\), \(P(A|B)\) y di si \(A\) y \(B\) son independientes.',
             sol=r'''<p>\(P(A\cup B)=0{,}5+0{,}4-0{,}2=0{,}7\). \(P(A|B)=\frac{0{,}2}{0{,}4}=0{,}5\).</p><p class="sol-ok">Como \(P(A|B)=P(A)\) (o \(0{,}5\cdot0{,}4=0{,}2\)), son independientes.</p>'''),
        dict(t='Nitratos en el Mar Menor (Bayes)', enun=r'Un laboratorio analiza muestras de tres zonas del Mar Menor: el 50 % de la zona A, el 30 % de la B y el 20 % de la C. Presentan exceso de nitratos el 10 %, el 20 % y el 40 % de las muestras de cada zona. a) ¿Qué probabilidad hay de que una muestra tenga exceso? b) Si una muestra tiene exceso, ¿qué probabilidad hay de que sea de la zona C?',
             sol=r'''<p>a) Probabilidad total: \(P(N)=0{,}5\cdot0{,}1+0{,}3\cdot0{,}2+0{,}2\cdot0{,}4=0{,}05+0{,}06+0{,}08=0{,}19\).</p>
<p>b) Bayes: \(P(C|N)=\dfrac{0{,}08}{0{,}19}\approx0{,}4211\).</p><p class="sol-ok">a) 0,19. b) ≈ 0,42: aunque C aporta solo el 20 % de las muestras, es la zona más probable si hay exceso.</p>'''),
        dict(t='Sin reemplazamiento', enun=r'Una urna tiene 4 bolas rojas y 6 azules. Se sacan dos sin devolver. Halla la probabilidad de que las dos sean rojas y de que sean de distinto color.',
             sol=r'''<p>Dos rojas: \(\frac{4}{10}\cdot\frac{3}{9}=\frac{12}{90}=\frac{2}{15}\).</p><p>Distinto color: \(RA\) o \(AR\): \(\frac{4}{10}\cdot\frac69+\frac{6}{10}\cdot\frac49=\frac{48}{90}=\frac{8}{15}\).</p>
<p class="sol-ok">\(P(RR)=\frac{2}{15}\approx0{,}133\); \(P(\text{distinto})=\frac{8}{15}\approx0{,}533\).</p>'''),
    ],
    test=[
        dict(q='Si \\(A\\) y \\(B\\) son incompatibles con \\(P(A),P(B)>0\\), entonces…', o=[
            ('No son independientes', True, '\\(P(A\\cap B)=0\\neq P(A)P(B)\\).'),
            ('Son independientes', False, 'Si ocurre A, seguro que no ocurre B: hay mucha influencia.'),
            ('\\(P(A\\cup B)=P(A)P(B)\\)', False, 'Para incompatibles, \\(P(A\\cup B)=P(A)+P(B)\\).'),
            ('\\(P(A|B)=P(A)\\)', False, 'Es 0, porque no pueden ocurrir a la vez.')]),
        dict(q='En un árbol, la probabilidad de un camino se obtiene…', o=[
            ('Multiplicando las probabilidades de sus ramas', True, 'Regla del producto: \\(P(A\\cap B)=P(A)P(B|A)\\).'),
            ('Sumando las probabilidades de sus ramas', False, 'Se suman caminos distintos, no las ramas de un mismo camino.'),
            ('Con la última rama solamente', False, 'La última rama es condicionada; falta multiplicar por las anteriores.'),
            ('Dividiendo entre el número de ramas', False, 'Eso supondría que todo es equiprobable.')]),
        dict(q='\\(P(A|B)\\) y \\(P(B|A)\\)…', o=[
            ('En general son distintas', True, 'Confundirlas es el error que Bayes corrige: \\(P(A|B)=P(B|A)P(A)/P(B)\\).'),
            ('Siempre son iguales', False, 'Solo coinciden si \\(P(A)=P(B)\\) (o si \\(P(A\\cap B)=0\\)).'),
            ('Suman 1', False, 'No son sucesos contrarios.'),
            ('Son las dos \\(P(A\\cap B)\\)', False, 'Hay que dividir entre \\(P(B)\\) o \\(P(A)\\).')]),
        dict(q='Bayes sirve para calcular…', o=[
            ('La probabilidad de una causa sabiendo el efecto', True, 'Es la «vuelta atrás» del árbol.'),
            ('La probabilidad del efecto sumando causas', False, 'Eso es la probabilidad total (que Bayes usa en el denominador).'),
            ('La probabilidad de la unión', False, 'Para eso está la fórmula de la unión.'),
            ('La media de una variable', False, 'Es otra cosa: tema 12.')]),
    ],
    trucos=['Define los sucesos con letras al principio: la mitad de la puntuación es el planteamiento.',
            'Dibuja el árbol aunque no lo pidan: total y Bayes se leen directamente en él.',
            'Reto en grupo: inventad un problema de Bayes con datos de vuestro instituto y resolvedlo en árbol y en tabla.'],
    errores=['Confundir \\(P(A|B)\\) con \\(P(B|A)\\).', 'Confundir incompatibles con independientes.', 'Olvidar que sin reemplazamiento cambian las probabilidades.', 'En Bayes, dividir entre 1 en lugar de entre \\(P(B)\\).'],
    videos=[('C5lQifk9ygE', 'Teorema de Bayes y probabilidad total: problema de selectividad', 'profesor10demates'),
            ('6Ct_r2-mQSI', 'Diagrama de árbol, probabilidad total y teorema de Bayes (EBAU)', 'Mates con Andrés')],
    mas=r'''<p>El razonamiento bayesiano está en los filtros de correo basura, en los diagnósticos médicos (un test con un 99 % de acierto puede dar muchos falsos positivos si la enfermedad es rara) y en la inteligencia artificial. En la universidad verás la probabilidad con más rigor (axiomas de Kolmogórov) y la <b>inferencia estadística</b>: cómo sacar conclusiones fiables a partir de muestras.</p>''',
)
