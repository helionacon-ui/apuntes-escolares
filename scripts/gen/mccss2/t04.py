from svgs import *


def figs():
    f = lambda x: (2 * x + 1) / (x - 3)
    P = Plot(400, 300, (-6, 12), (-8, 12), 32).axes([-4, 4, 8], [-4, 4, 8])
    P.seg(3, -8, 3, 12, C4, 1.8, '6 5').seg(-6, 2, 12, 2, C3, 1.8, '6 5')
    P.curve(f, -6, 2.95).curve(f, 3.05, 12)
    P.label(3.3, 10.6, 'x = 3', C4, 13, 'start', True).label(10.5, 2.8, 'y = 2', C3, 13, 'middle', True)
    f1 = P.render('Función racional con asíntota vertical x igual a 3 y horizontal y igual a 2')
    g = lambda x: x * x + 1 if x < 1 else 3 * x - 1
    P = Plot(400, 280, (-2, 3), (-1, 9), 32).axes([-1, 1, 2], [2, 4, 6, 8])
    P.curve(g, -2, 0.999).curve(g, 1, 3, C6)
    P.dot(1, 2, C4, 6, 'se unen en (1, 2)', 10, 18)
    f2 = P.render('Función a trozos continua en x igual a 1')
    return [('Asíntotas', f1, 'Cerca de \\(x=3\\) la función se dispara (asíntota vertical); muy lejos se acerca a \\(y=2\\) (horizontal).'),
            ('Continuidad de una función a trozos', f2, 'Con \\(a=1\\), los dos trozos llegan al mismo punto: se puede dibujar sin levantar el lápiz.')]


T = dict(
    n=4, id='funciones-limites', titulo='Funciones, límites y continuidad', bloque='Análisis', saberes=['B3', 'D5'],
    objetivo='Estudiar el dominio, los cortes, las asíntotas y la continuidad de funciones (polinómicas, racionales y a trozos) que modelizan situaciones económicas y sociales.',
    flash=[
        'Dominio: quita lo que anula denominadores, lo que hace negativo un radicando par y lo que anula o hace negativo el argumento de un logaritmo.',
        'Asíntota vertical \\(x=a\\): \\(\\lim_{x\\to a}f=\\pm\\infty\\) (ceros del denominador que no anulan el numerador).',
        'Horizontal \\(y=L\\): \\(\\lim_{x\\to\\pm\\infty}f=L\\). En racionales: mismo grado → cociente de coeficientes principales.',
        'Oblicua \\(y=mx+n\\): grado del numerador = grado del denominador + 1. \\(m=\\lim f/x\\), \\(n=\\lim(f-mx)\\).',
        'Continua en \\(a\\): \\(\\lim_{x\\to a^-}f=\\lim_{x\\to a^+}f=f(a)\\).',
    ],
    cero=[
        'Una función describe cómo depende una cantidad de otra: el coste de producir según las unidades, el número de espectadores según la hora, el precio según la demanda.',
        'El límite responde a «¿a qué se acerca la función cuando…?». Por ejemplo, si el coste medio de fabricar \\(x\\) piezas es \\(\\frac{2x+100}{x}\\), cuando se fabrican muchísimas el coste medio se acerca a 2 €: los gastos fijos se reparten.',
        'Una función es continua si su gráfica se puede dibujar sin levantar el lápiz. En las funciones definidas a trozos (tarifas, impuestos por tramos) hay que comprobar que los trozos «encajan» en los puntos de unión.',
    ],
    fondo=[
        ('Dominio y cortes', r'''<p>Polinomios: todo \(\mathbb R\). Racionales: \(\mathbb R\) menos los ceros del denominador. Raíces pares: radicando \(\ge0\). Logaritmos: argumento \(&gt;0\).</p>
<p>Corte con el eje \(Y\): \(f(0)\). Cortes con el eje \(X\): resuelve \(f(x)=0\).</p>'''),
        ('Cálculo de límites', r'''<p>Sustituye. Si sale una indeterminación:</p>
<ul><li>\(\frac{k}{0}\) con \(k\neq0\): el límite es \(\pm\infty\); estudia los laterales.</li><li>\(\frac00\) en racionales: factoriza y simplifica.</li><li>\(\frac\infty\infty\) en racionales: compara grados (mayor arriba → \(\infty\); mayor abajo → 0; iguales → cociente de coeficientes principales).</li></ul>
<div class="eqd">\[\lim_{x\to\infty}\frac{2x+100}{x}=2\qquad \lim_{x\to2}\frac{x^2-4}{x-2}=\lim_{x\to2}(x+2)=4\]</div>'''),
        ('Asíntotas', r'''<p><b>Verticales</b>: \(x=a\) si el límite en \(a\) es infinito. <b>Horizontales</b>: \(y=L\) si \(\lim_{x\to\pm\infty}f=L\). <b>Oblicuas</b>: \(y=mx+n\) cuando no hay horizontal y el grado de arriba supera en 1 al de abajo.</p>
<div class="box key"><b>Idea clave</b> En un contexto real (tiempo, unidades) solo interesa la parte del dominio con sentido: una asíntota horizontal puede ser «el valor al que tiende a largo plazo».</div>'''),
        ('Continuidad', r'''<p>\(f\) es continua en \(a\) si existe \(f(a)\), existen los límites laterales, coinciden y valen \(f(a)\). Tipos de discontinuidad: <b>evitable</b> (los laterales coinciden pero no con \(f(a)\)), <b>de salto</b> (laterales distintos) y <b>esencial/infinita</b> (algún lateral infinito).</p>
<p>En una función a trozos, estudia solo los puntos de unión (dentro de cada trozo, polinomios y racionales con dominio son continuas).</p>'''),
    ],
    reel='mc-t4-limites', sim=('limite', 'Acércate al punto y mira el límite', 'Elige una función y mueve x hacia el punto: verás los valores por la izquierda y por la derecha.'),
    ejemplos=[
        dict(t='Dominio y asíntotas', enun=r'Halla el dominio, los cortes y las asíntotas de \(f(x)=\frac{2x+1}{x-3}\).',
             sol=r'''<p>Dominio \(\mathbb R\setminus\{3\}\). Cortes: \(f(0)=-\frac13\); \(f(x)=0\iff x=-\frac12\).</p>
<p>AV: \(x=3\) (\(\frac{7}{0}\)): \(\lim_{x\to3^-}f=-\infty\), \(\lim_{x\to3^+}f=+\infty\). AH: \(\lim_{x\to\pm\infty}f=\frac21=2\).</p><p class="sol-ok">AV \(x=3\); AH \(y=2\); sin oblicua.</p>'''),
        dict(t='Tarifa por tramos continua', enun=r'Halla \(a\) para que sea continua \(f(x)=\begin{cases}x^2+a&amp;x&lt;1\\3x-1&amp;x\ge1\end{cases}\)',
             sol=r'''<p>\(\lim_{x\to1^-}f=1+a\), \(\lim_{x\to1^+}f=2=f(1)\).</p><p class="sol-ok">Continua si \(1+a=2\iff a=1\).</p>'''),
        dict(t='Coste medio a largo plazo', enun=r'Una imprenta de Murcia tiene un coste de \(C(x)=2x+100\) euros por \(x\) carteles. Halla el coste medio \(\bar C(x)=C(x)/x\) para 50 y 1000 carteles, y su límite cuando \(x\to\infty\).',
             sol=r'''<p>\(\bar C(50)=\frac{200}{50}=4\) €; \(\bar C(1000)=\frac{2100}{1000}=2{,}1\) €.</p><p>\(\lim_{x\to\infty}\frac{2x+100}{x}=2\).</p><p class="sol-ok">El coste medio tiende a 2 € por cartel: los 100 € fijos se reparten entre muchos carteles.</p>'''),
    ],
    test=[
        dict(q='\\(\\lim_{x\\to\\infty}\\frac{3x^2+1}{x^2-5}\\) vale…', o=[
            ('3', True, 'Mismo grado: cociente de coeficientes principales.'),
            ('\\(\\infty\\)', False, 'Solo si el grado de arriba fuera mayor.'),
            ('0', False, 'Solo si el grado de abajo fuera mayor.'),
            ('\\(-\\frac15\\)', False, 'Eso es \\(f(0)\\), no el límite en el infinito.')]),
        dict(q='\\(f(x)=\\frac{x^2-1}{x-1}\\) en \\(x=1\\) tiene…', o=[
            ('Una discontinuidad evitable', True, 'Se simplifica a \\(x+1\\): el límite es 2 pero \\(f(1)\\) no existe.'),
            ('Una asíntota vertical', False, 'El numerador también se anula: es \\(\\frac00\\).'),
            ('Un salto', False, 'Los laterales coinciden.'),
            ('Es continua', False, '\\(f(1)\\) no existe.')]),
        dict(q='Una función racional cuyo numerador tiene grado 3 y el denominador grado 2 tiene…', o=[
            ('Asíntota oblicua', True, 'El grado de arriba supera en 1 al de abajo.'),
            ('Asíntota horizontal', False, 'El límite en el infinito es infinito.'),
            ('Ninguna asíntota', False, 'Tiene oblicua.'),
            ('Siempre asíntota vertical en x = 0', False, 'Depende del denominador.')]),
        dict(q='Para que una función a trozos sea continua en el punto de unión…', o=[
            ('Los dos límites laterales deben coincidir con el valor de la función', True, 'Esa es la definición.'),
            ('Basta con que exista \\(f(a)\\)', False, 'Hacen falta también los laterales.'),
            ('Los dos trozos deben ser iguales', False, 'Solo tienen que encajar en el punto.'),
            ('Las derivadas deben coincidir', False, 'Eso es derivabilidad, no continuidad.')]),
    ],
    trucos=['Escribe el dominio lo primero: muchas preguntas se deciden ahí.', 'En las asíntotas verticales calcula siempre los dos laterales.', 'Interpreta el límite en el contexto con una frase.'],
    errores=['Dar como asíntota vertical un punto donde el numerador también se anula sin comprobarlo.', 'Confundir el valor de la función con su límite.', 'Olvidar la igualdad con \\(f(a)\\) en la continuidad.'],
    videos=[('cEX13KjX4nU', 'Límites de funciones y regla de L’Hôpital', 'lasmatematicas.es'),
            ('Zp7x4IimNb0', 'Continuidad de una función a trozos', 'Mates con Andrés')],
    mas=r'''<p>En economía, los límites describen el comportamiento a largo plazo: el coste medio, la saturación de un mercado o la población máxima que admite un territorio. Las curvas que se acercan a un tope, como las de difusión de una tecnología (curvas logísticas), tienen asíntotas horizontales.</p>''',
)
