from svgs import *
from ._fig import tabla


def figs():
    P = Plot(430, 290, (0, 25), (0, 110), pad=38)
    P.axes(xt=[5, 10, 15, 20], yt=[20, 40, 60, 80, 100], xl='semanas', yl='%')
    P.curve(lambda t: 90 * t / (t + 4), 0, 24.5, c=AC)
    P.seg(0, 90, 25, 90, C4, 1.8, '6 5'); P.label(24.5, 96, 'y = 90 (asíntota)', C4, 12.5, 'end')
    f1 = P.render('Porcentaje aprendido de un idioma: se acerca a 90 % sin llegar')
    rows = [('k/0', '±∞: asíntota vertical', AC), ('0/0', 'factoriza y simplifica', C2), ('∞/∞ (polinomios)', 'compara grados', C3),
            ('Mismo grado', 'cociente de coeficientes principales', C4), ('Grado mayor abajo', 'el límite es 0', C6)]
    f2 = tabla(rows, x2=170, size=13, label='Cómo calcular límites')
    return [('Asíntota horizontal', f1, 'Muchas magnitudes sociales se estabilizan: el límite en el infinito da el valor de saturación.'),
            ('Cálculo de límites', f2, 'Primero sustituye; si sale una indeterminación, opera.')]


T = dict(
    n=7, id='limites', titulo='Límites y continuidad', bloque='Funciones', saberes=['B1', 'E1'],
    objetivo='Calcular límites de funciones en un punto y en el infinito, interpretar asíntotas como tendencias de fenómenos sociales y estudiar la continuidad de funciones, también definidas a trozos.',
    flash=[
        'Límite: valor al que se acerca f(x) cuando x se acerca a a (por la izquierda y por la derecha).',
        r'\(\frac{k}{0}\Rightarrow\pm\infty\); \(\frac00\Rightarrow\) factorizar; \(\frac\infty\infty\Rightarrow\) comparar grados.',
        'Asíntota horizontal y = L: tendencia a largo plazo.',
        'Continua en a: f(a) existe, el límite existe y son iguales.',
        'Saltos en funciones a trozos: los límites laterales no coinciden.',
    ],
    cero=[
        'El límite describe hacia dónde va una función, aunque no llegue nunca.',
        'Una función continua no tiene saltos ni agujeros.',
        'Las tarifas por tramos suelen tener saltos: son funciones discontinuas.',
    ],
    fondo=[
        ('Límites en un punto', r'''<p>Si la función es elemental y está definida en \(a\), basta sustituir. Si sale \(\frac k0\), el límite es infinito y hay que mirar los <b>laterales</b>: \(\lim_{x\to2^+}\frac{1}{x-2}=+\infty\), \(\lim_{x\to2^-}\frac1{x-2}=-\infty\). Si sale \(\frac00\), se factoriza: \(\lim_{x\to1}\frac{x^2-1}{x-1}=\lim_{x\to1}(x+1)=2\).</p>'''),
        ('Límites en el infinito', r'''<p>En cocientes de polinomios se comparan los grados: si el de arriba es mayor, \(\pm\infty\); si son iguales, el cociente de los coeficientes principales; si el de abajo es mayor, 0. Así, \(\lim_{t\to\infty}\frac{90t}{t+4}=90\): un modelo de aprendizaje en el que el porcentaje dominado se acerca al 90 % con el tiempo. Las exponenciales: \(\lim_{x\to\infty}0{,}5^x=0\) y \(\lim_{x\to\infty}2^x=\infty\).</p>'''),
        ('Asíntotas', r'''<p><b>Vertical</b> \(x=a\) cuando la función se dispara al acercarse a \(a\). <b>Horizontal</b> \(y=L\) cuando se estabiliza al crecer \(x\). En economía, el coste medio \(\frac{C(x)}{x}=\frac{500+2x}{x}\) tiende a 2 € cuando se producen muchas unidades: los costes fijos se reparten.</p>'''),
        ('Continuidad', r'''<p>Una función es continua en \(a\) si \(\lim_{x\to a}f(x)=f(a)\). En funciones a trozos se estudian los puntos de unión: si los límites laterales son distintos hay un <b>salto</b> (como en las tarifas postales por peso). Si no sale a la primera, no pasa nada: revisa el planteamiento y prueba valores cercanos con la calculadora; equivocarse es parte del aprendizaje.</p>
<div class="box trap"><b>Cuidado</b> Que \(f(a)\) no exista no impide que exista el límite en \(a\).</div>'''),
    ],
    reel='c1-t7-limites', sim=('limite', 'Acércate al punto y mira el límite', 'Elige una función y acerca x al punto: los valores a ambos lados se acercan al límite. Debajo, Bolzano parte un intervalo para encontrar una raíz.'),
    ejemplos=[
        dict(t='0/0', enun=r'Calcula \(\displaystyle\lim_{x\to-2}\frac{x^2+5x+6}{x+2}\).',
             sol=r'''<p>\(\frac{(x+2)(x+3)}{x+2}=x+3\to1\).</p><p class="sol-ok">1.</p>'''),
        dict(t='Coste medio', enun=r'El coste de producir \(x\) unidades es \(C(x)=500+2x\) €. Calcula el límite del coste medio cuando \(x\to\infty\) e interprétalo.',
             sol=r'''<p>\(\frac{500+2x}{x}\to2\) (mismo grado: 2/1).</p><p class="sol-ok">El coste por unidad se acerca a 2 €: los 500 € fijos se diluyen.</p>'''),
        dict(t='A trozos', enun=r'Estudia la continuidad de \(f(x)=\begin{cases}2x+1 & x<2\\ x^2 & x\ge2\end{cases}\) en \(x=2\).',
             sol=r'''<p>Izquierda: \(5\). Derecha y \(f(2)\): \(4\).</p><p class="sol-ok">Discontinuidad de salto finito en \(x=2\) (salto de 1).</p>'''),
    ],
    test=[
        dict(q=r'\(\displaystyle\lim_{x\to\infty}\frac{3x+1}{x^2}\) es…', o=[('0', True, 'Grado mayor abajo.'), ('3', False, 'No es el mismo grado.'), ('∞', False, 'No.'), ('1', False, 'No.')]),
        dict(q=r'\(f(x)=\frac{4}{x-5}\) tiene asíntota vertical…', o=[(r'\(x=5\)', True, 'Anula el denominador.'), (r'\(x=4\)', False, 'No.'), (r'\(y=0\)', False, 'Es horizontal.'), ('no tiene', False, 'Sí.')]),
        dict(q='Una función con límites laterales 3 y 5 en x = 1…', o=[('tiene un salto en x = 1', True, 'Laterales distintos.'), ('es continua', False, 'No.'), ('tiene asíntota', False, 'Son finitos.'), ('tiene límite 4', False, 'No existe.')]),
        dict(q=r'\(\displaystyle\lim_{x\to\infty}\frac{6x^2}{2x^2-1}\) es…', o=[('3', True, '6/2.'), ('6', False, 'Divide entre 2.'), ('∞', False, 'Mismo grado.'), ('0', False, 'No.')]),
    ],
    trucos=['Sustituye primero.', 'En el infinito, quédate con los términos de mayor grado.', 'Interpreta el resultado en el contexto.'],
    errores=['Decir 0/0 = 0.', 'Olvidar los laterales con k/0.', 'Confundir asíntota vertical con horizontal.'],
    videos=[('6NHot-6oThY', 'Límites de funciones: indeterminaciones 0/0 y k/0', 'profesor10demates')],
    mas=r'''<p>El modelo logístico, que crece deprisa y se satura, describe la adopción de nuevas tecnologías (móviles, internet) y la propagación de rumores. Busca datos de usuarios de internet en España por años y observa la forma de S.</p>''',
)
