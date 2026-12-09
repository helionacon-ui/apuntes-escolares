from svgs import *
import math


def figs():
    ph = lambda x, m, s: math.exp(-((x - m) / s) ** 2 / 2) / (s * math.sqrt(2 * math.pi))
    P = Plot(400, 280, (130, 200), (-0.002, 0.21), 30).axes([140, 150, 165, 180, 190], [], 'estatura (cm)', '')
    P.curve(lambda x: ph(x, 165, 10), 130, 200, C3, 2.5).curve(lambda x: ph(x, 165, 2), 155, 175, AC, 3)
    P.label(184, 0.04, 'X: σ = 10', C3, 13, bold=True).label(172, 0.17, 'X̄ (n = 25): σ/√n = 2', AC, 13, 'start', True)
    f1 = P.render('La media muestral tiene la misma media que la población pero mucha menos dispersión')
    b = ''
    est = [('1º ESO', 200, 10), ('2º ESO', 180, 9), ('3º ESO', 160, 8), ('4º ESO', 140, 7), ('Bach.', 320, 16)]
    x = 10
    for nm, N, k in est:
        w = N / 1000 * 390
        b += f'<rect x="{x:.1f}" y="30" width="{w - 3:.1f}" height="60" rx="6" fill="{AC}" opacity=".18" stroke="{AC}"/>'
        b += txt(x + w / 2, 58, nm, FG, 12, bold=True) + txt(x + w / 2, 78, str(N), MU, 12)
        b += f'<rect x="{x:.1f}" y="110" width="{w - 3:.1f}" height="40" rx="6" fill="{C6}" opacity=".25"/>' + txt(x + w / 2, 135, str(k), FG, 14, bold=True)
        x += w
    b += txt(205, 20, 'Población: 1000 estudiantes', MU, 13, bold=True) + txt(205, 175, 'Muestra estratificada proporcional de 50', C6, 14, bold=True)
    f2 = svg(410, 190, b, 'Muestreo estratificado: cada curso aporta a la muestra en proporción a su tamaño')
    return [('La media muestral es menos dispersa', f1, 'Las medias de muestras de tamaño \\(n\\) se reparten con desviación \\(\\sigma/\\sqrt n\\): cuanto mayor la muestra, más estrecha la campana.'),
            ('Muestreo estratificado', f2, 'Cada estrato (curso) aporta a la muestra en la misma proporción que tiene en la población.')]


T = dict(
    n=9, id='muestreo', titulo='Muestreo y distribuciones muestrales', bloque='Inferencia estadística', saberes=['E3', 'E4', 'E6'],
    objetivo='Distinguir población y muestra, elegir una técnica de muestreo adecuada y usar la distribución de la media muestral y de la proporción muestral para calcular probabilidades.',
    flash=[
        'Población: todos; muestra: los que se estudian. Debe ser representativa y elegida al azar.',
        'Tipos: aleatorio simple, sistemático, estratificado (proporcional), por conglomerados.',
        'Media muestral: \\(\\bar X\\sim N\\left(\\mu,\\frac{\\sigma}{\\sqrt n}\\right)\\) (si \\(X\\) es normal o \\(n\\ge30\\)).',
        'Proporción muestral: \\(\\hat p\\sim N\\left(p,\\sqrt{\\frac{p(1-p)}{n}}\\right)\\) si \\(n\\) es grande.',
        'Teorema central del límite: con \\(n\\) grande, la media muestral es casi normal sea cual sea la población.',
    ],
    cero=[
        'Para saber qué opinan los 1000 estudiantes de un instituto no hace falta preguntar a todos: basta con una muestra bien elegida. La estadística inferencial estudia cómo sacar conclusiones de la población a partir de la muestra, y con qué fiabilidad.',
        'La muestra tiene que parecerse a la población. Si solo preguntas a los de Bachillerato, la opinión de los de 1º de ESO no estará representada: eso es un sesgo. Por eso se usan técnicas de muestreo, como repartir la muestra por cursos.',
        'Si tomamos muchas muestras distintas, cada una tendrá una media algo diferente. Esas medias no son caóticas: se agrupan alrededor de la media real con una campana más estrecha. Esa regularidad es la que permite hacer estimaciones fiables.',
    ],
    fondo=[
        ('Población, muestra y sesgos', r'''<p>Un <b>parámetro</b> describe la población (\(\mu\), \(\sigma\), \(p\)); un <b>estadístico</b> describe la muestra (\(\bar x\), \(\hat p\)). Una muestra está sesgada si algunos grupos tienen más probabilidad de salir que otros (encuestas solo por internet, voluntarios…).</p>'''),
        ('Técnicas de muestreo', r'''<ul><li><b>Aleatorio simple</b>: todos tienen la misma probabilidad (sorteo).</li><li><b>Sistemático</b>: se elige uno al azar y luego cada \(k=N/n\).</li><li><b>Estratificado</b>: se divide en grupos homogéneos (estratos) y se reparte la muestra, normalmente en proporción a su tamaño: \(n_i=n\cdot\frac{N_i}{N}\).</li><li><b>Por conglomerados</b>: se eligen al azar grupos enteros (aulas, barrios).</li></ul>'''),
        ('Distribución de la media muestral', r'''<div class="eqd">\[\bar X\sim N\left(\mu,\ \frac{\sigma}{\sqrt n}\right)\qquad Z=\frac{\bar X-\mu}{\sigma/\sqrt n}\]</div>
<p>Es exacta si la población es normal, y aproximada si \(n\ge30\) (teorema central del límite).</p>
<div class="box trap"><b>Cuidado</b> Para una persona se divide entre \(\sigma\); para la media de una muestra, entre \(\sigma/\sqrt n\).</div>'''),
        ('Distribución de la proporción muestral', r'''<div class="eqd">\[\hat p\sim N\left(p,\ \sqrt{\frac{p(1-p)}{n}}\right)\]</div><p>Válida si \(np\ge5\) y \(n(1-p)\ge5\).</p>
<div class="box key"><b>Idea clave</b> Al multiplicar el tamaño de la muestra por 4, la desviación de la media o de la proporción se divide entre 2.</div>'''),
    ],
    reel='mc-t9-muestras', sim=('muestras', 'Saca muestras y mira sus medias', 'Pulsa para sacar muestras al azar de una población: el histograma de las medias se va pareciendo a una campana más estrecha cuanto mayor es n.'),
    ejemplos=[
        dict(t='Media muestral', enun=r'La estatura de los estudiantes de un instituto sigue una \(N(165,\,10)\) cm. Se toma una muestra de 25. ¿Qué probabilidad hay de que la media muestral supere 168 cm? ¿Y de que un estudiante supere 168 cm?',
             sol=r'''<p>\(\bar X\sim N(165,\,10/\sqrt{25})=N(165,\,2)\). \(P(\bar X&gt;168)=P(Z&gt;1{,}5)=1-0{,}9332=0{,}0668\).</p>
<p>Un estudiante: \(P(X&gt;168)=P(Z&gt;0{,}3)=1-0{,}6179=0{,}3821\).</p><p class="sol-ok">0,0668 para la media; 0,3821 para una persona. La media es mucho más estable.</p>'''),
        dict(t='Proporción muestral', enun=r'El 40 % de los votantes de un municipio apoya una propuesta. En una muestra de 150, ¿qué probabilidad hay de que más del 45 % la apoye?',
             sol=r'''<p>\(\hat p\sim N\left(0{,}4,\sqrt{\frac{0{,}4\cdot0{,}6}{150}}\right)=N(0{,}4,\ 0{,}04)\).</p><p>\(P(\hat p&gt;0{,}45)=P(Z&gt;1{,}25)=1-0{,}8944=0{,}1056\).</p><p class="sol-ok">≈ 0,1056.</p>'''),
        dict(t='Muestreo estratificado', enun=r'Un instituto tiene 200 alumnos en 1.º ESO, 180 en 2.º, 160 en 3.º, 140 en 4.º y 320 en Bachillerato. Se quiere una muestra de 50 con afijación proporcional. ¿Cuántos de cada curso?',
             sol=r'''<p>Total 1000. \(n_i=50\cdot\frac{N_i}{1000}\): \(10,\ 9,\ 8,\ 7,\ 16\).</p><p class="sol-ok">10, 9, 8, 7 y 16 (suma 50 ✓).</p>'''),
    ],
    test=[
        dict(q='Si \\(\\sigma=12\\) y \\(n=36\\), la desviación típica de \\(\\bar X\\) es…', o=[
            ('2', True, '\\(12/\\sqrt{36}\\).'),
            ('12', False, 'Esa es la de la población.'),
            ('1/3', False, 'Es 12/36: falta la raíz.'),
            ('72', False, 'Se divide, no se multiplica.')]),
        dict(q='Una encuesta en la puerta de un gimnasio sobre hábitos deportivos de la ciudad…', o=[
            ('Está sesgada', True, 'Sobrerrepresenta a quien hace deporte.'),
            ('Es aleatoria simple', False, 'No todos tienen la misma probabilidad de salir.'),
            ('Es estratificada', False, 'No reparte por grupos.'),
            ('Es perfecta si es grande', False, 'Un sesgo no se corrige aumentando n.')]),
        dict(q='El teorema central del límite dice que…', o=[
            ('Con n grande, la media muestral es aproximadamente normal', True, 'Aunque la población no lo sea.'),
            ('Toda población es normal', False, 'No.'),
            ('La media muestral es siempre igual a μ', False, 'Varía alrededor de μ.'),
            ('La desviación de la media crece con n', False, 'Disminuye.')]),
        dict(q='Para reducir a la mitad la desviación de la media muestral hay que…', o=[
            ('Multiplicar n por 4', True, '\\(\\sqrt4=2\\).'),
            ('Multiplicar n por 2', False, 'Divide la desviación entre \\(\\sqrt2\\).'),
            ('Dividir n entre 2', False, 'La aumenta.'),
            ('Cambiar la media', False, 'No influye.')]),
    ],
    trucos=['Pregúntate siempre: ¿me preguntan por una persona o por la media de una muestra?', 'En estratificado, comprueba que la suma de cada estrato da n (redondea con cuidado).', 'Al leer una encuesta en la prensa, busca la ficha técnica: tamaño, tipo de muestreo y error.'],
    errores=['Usar \\(\\sigma\\) en vez de \\(\\sigma/\\sqrt n\\).', 'Pensar que una muestra grande corrige un sesgo.', 'Olvidar comprobar \\(np\\ge5\\) en proporciones.'],
    videos=[('fyfAKebWttk', 'Distribución muestral de la media y teorema central del límite', 'Fernando Sandoya'),
            ('b0u5lhIaAAc', 'Teorema central del límite para proporciones', 'Academia MG&3')],
    mas=r'''<p>En 1936, la revista <i>Literary Digest</i> encuestó a más de dos millones de personas y predijo que Roosevelt perdería; ganó por goleada. La muestra, sacada de listines telefónicos y de dueños de coches, estaba sesgada hacia los más ricos. George Gallup acertó con solo unas miles de entrevistas bien elegidas: nació la encuesta moderna.</p>''',
)
