from svgs import *
import math


def figs():
    # 1. tipos de discontinuidad
    p = Plot(420, 280, (-0.5, 9.5), (-0.5, 4.5), 26).axes([], [], 'x', 'y', grid=False)
    p.curve(lambda x: 1 + 0.5 * x, 0, 2, AC).hole(1, 1.5).dot(1, 3, AC, 4)
    p.label(1, -0.4, 'evitable', AC, 13, bold=True)
    p.curve(lambda x: 1, 3, 4.5, C4).dot(4.5, 1, C4, 4).curve(lambda x: 3, 4.5, 6, C4).hole(4.5, 3, C4)
    p.label(4.5, -0.4, 'de salto', C4, 13, bold=True)
    p.curve(lambda x: 0.4 / abs(x - 8) if abs(x - 8) > 0.09 else None, 6.8, 9.3, C3).seg(8, 0, 8, 4.4, MU, 1.2, '4 4')
    p.label(8, -0.4, 'asintótica', C3, 13, bold=True)
    f1 = p.render('Discontinuidad evitable, de salto finito y asintótica')
    # 2. Bolzano
    f = lambda x: x ** 3 + x - 1
    p = Plot(380, 280, (-0.3, 1.3), (-1.4, 1.4), 30).axes([0.5, 1], [-1, 1])
    p.curve(f, -0.3, 1.25, AC).dot(0, -1, C4, 5, 'f(0) = −1', 8, 18).dot(1, 1, C6, 5, 'f(1) = 1', -8, -10, 'end')
    p.dot(0.6823, 0, FG, 5, 'c ≈ 0,68', 6, -12)
    f2 = p.render('Teorema de Bolzano: la función pasa de negativa a positiva, así que corta al eje entre 0 y 1')
    return [('Tipos de discontinuidad', f1, 'Evitable: existe el límite pero no coincide con el valor (o no hay valor). De salto: los límites laterales son distintos. Asintótica: algún lateral es infinito.'),
            ('Teorema de Bolzano', f2, 'Si una función continua cambia de signo en los extremos de un intervalo, tiene al menos una raíz dentro. Aquí \\(x^3+x-1=0\\) tiene una solución entre 0 y 1.')]


T = dict(
    n=7, id='limites-continuidad', titulo='Límites y continuidad', bloque='Análisis', saberes=['B5', 'B6', 'D2', 'D6', 'F3'],
    objetivo='Calcular límites resolviendo las indeterminaciones (también con L\'Hôpital), estudiar la continuidad de funciones definidas a trozos con parámetros y aplicar el teorema de Bolzano.',
    flash=[
        'Indeterminaciones: \\(\\frac00,\\ \\frac\\infty\\infty,\\ \\infty-\\infty,\\ 0\\cdot\\infty,\\ 1^\\infty,\\ 0^0,\\ \\infty^0\\).',
        'L\'Hôpital: en \\(\\frac00\\) o \\(\\frac\\infty\\infty\\), \\(\\lim\\frac fg=\\lim\\frac{f\'}{g\'}\\) (derivando por separado).',
        '\\(1^\\infty\\): \\(\\lim f^g=e^{\\lim g\\,(f-1)}\\).',
        'Continua en \\(a\\): existe \\(f(a)\\), existe el límite y coinciden.',
        'Bolzano: \\(f\\) continua en \\([a,b]\\) y \\(f(a)f(b)<0\\Rightarrow\\exists c\\in(a,b):f(c)=0\\).',
    ],
    cero=[
        'Un límite responde a la pregunta «¿a qué valor se acerca la función cuando \\(x\\) se acerca a un número, o crece sin parar?». No importa lo que pase justo en ese punto: importa lo que pasa muy cerca. Es como mirar la marea del Mar Menor minuto a minuto para adivinar el nivel al que tiende.',
        'Muchas veces basta sustituir. El problema aparece cuando sustituir da algo sin sentido, como \\(\\frac00\\): ahí hay una «lucha» entre el numerador y el denominador y hay que ver quién gana. Para eso hay trucos algebraicos y una herramienta muy potente, la regla de L\'Hôpital.',
        'La continuidad es la idea de «dibujar sin levantar el lápiz». Una función continua no da saltos, y eso tiene consecuencias: si empieza por debajo del eje y acaba por encima, tiene que cruzarlo. Es el teorema de Bolzano, que sirve para asegurar que una ecuación tiene solución aunque no sepamos calcularla.',
    ],
    fondo=[
        ('Límites y sus indeterminaciones', r'''<ul><li>\(\frac{\infty}{\infty}\) con polinomios: compara los grados (o divide entre la mayor potencia).</li>
<li>\(\frac00\) con polinomios: factoriza y simplifica \((x-a)\). Con raíces: multiplica por el conjugado.</li>
<li>\(\infty-\infty\): opera (resta de fracciones o conjugado) hasta llegar a un cociente.</li>
<li>\(1^\infty\): usa el número \(e\):</li></ul>
<div class="eqd">\[\lim_{x\to a}f(x)^{g(x)}=e^{\lim_{x\to a} g(x)\,[f(x)-1]}\quad\text{si } f\to1,\ g\to\infty\]</div>'''),
        ('Regla de L\'Hôpital', r'''<p>Si \(\lim\frac{f}{g}\) da \(\frac00\) o \(\frac\infty\infty\) y \(f,g\) son derivables cerca del punto:</p>
<div class="eqd">\[\lim_{x\to a}\frac{f(x)}{g(x)}=\lim_{x\to a}\frac{f'(x)}{g'(x)}\]</div>
<p>Se puede aplicar varias veces mientras siga la indeterminación. Para \(0\cdot\infty\) se escribe como cociente: \(f\cdot g=\frac{f}{1/g}\).</p>
<div class="box trap"><b>Cuidado</b> Se deriva numerador y denominador <b>por separado</b>, no el cociente. Y antes de cada aplicación hay que comprobar que la indeterminación sigue.</div>'''),
        ('Continuidad', r'''<p>\(f\) es continua en \(x=a\) si \(\lim_{x\to a}f(x)=f(a)\), lo que exige: que exista \(f(a)\), que existan y coincidan los límites laterales, y que coincidan con \(f(a)\).</p>
<p>Polinomios, exponenciales, senos y cosenos son continuos en todo \(\mathbb R\); los cocientes, salvo donde se anula el denominador; los logaritmos y raíces, en su dominio. En funciones <b>a trozos</b>, lo único que hay que estudiar son los puntos de unión.</p>
<div class="box key"><b>Idea clave</b> Con un parámetro: iguala los límites laterales en el punto de unión y despeja.</div>'''),
        ('Teoremas de Bolzano y de Weierstrass', r'''<p><b>Bolzano.</b> Si \(f\) es continua en \([a,b]\) y \(f(a)\), \(f(b)\) tienen signos opuestos, existe \(c\in(a,b)\) con \(f(c)=0\). Para ver que dos funciones se cortan, aplícalo a \(h=f-g\).</p>
<p><b>Weierstrass.</b> Una función continua en un intervalo <b>cerrado</b> \([a,b]\) alcanza en él un máximo y un mínimo absolutos.</p>
<p>Bernard Bolzano, matemático y sacerdote de Praga, demostró su teorema en 1817 con un rigor nuevo en su época: hasta entonces parecía «evidente» y nadie lo demostraba.</p>'''),
        ('Asíntotas', r'''<ul><li><b>Vertical</b> \(x=a\): si algún límite lateral en \(a\) es \(\pm\infty\) (busca donde se anula un denominador o el argumento de un logaritmo).</li>
<li><b>Horizontal</b> \(y=L\): si \(\lim_{x\to\pm\infty}f(x)=L\).</li>
<li><b>Oblicua</b> \(y=mx+n\): \(m=\lim\frac{f(x)}{x}\), \(n=\lim(f(x)-mx)\), con \(m\neq0\) finito.</li></ul>'''),
    ],
    reel='m2-t7-lhopital', sim=('limite', 'Acércate al punto y mira el límite', 'Elige una función y mueve x hacia el punto: la tabla muestra los valores por la izquierda y por la derecha. Debajo, Bolzano por bisección.'),
    ejemplos=[
        dict(t='L\'Hôpital dos veces', enun=r'Calcula \(\displaystyle\lim_{x\to0}\frac{1-\cos x}{x^2}\).',
             sol=r'''<p>Sustituyendo: \(\frac{0}{0}\). L'Hôpital: \(\lim\frac{\sin x}{2x}\), sigue \(\frac00\). Otra vez: \(\lim\frac{\cos x}{2}=\frac12\).</p><p class="sol-ok">El límite vale \(\frac12\).</p>'''),
        dict(t='Indeterminación \\(1^\\infty\\)', enun=r'Calcula \(\displaystyle\lim_{x\to+\infty}\left(1+\frac2x\right)^{x}\).',
             sol=r'''<p>Base \(\to1\), exponente \(\to\infty\): \(1^\infty\). \(\lim x\left(1+\frac2x-1\right)=\lim x\cdot\frac2x=2\).</p><p class="sol-ok">El límite es \(e^2\approx7{,}39\).</p>'''),
        dict(t='Continuidad con parámetro y Bolzano', enun=r'a) Halla \(a\) para que \(f(x)=\begin{cases}x^2+ax&x\le2\\3x-a&x>2\end{cases}\) sea continua. b) Demuestra que \(x^3+x-1=0\) tiene una solución en \((0,1)\).',
             sol=r'''<p>a) Los dos trozos son polinomios: solo hay que mirar \(x=2\). \(\lim_{x\to2^-}=4+2a\), \(\lim_{x\to2^+}=6-a\). Igualando: \(4+2a=6-a\Rightarrow a=\frac23\).</p>
<p>b) \(g(x)=x^3+x-1\) es continua (polinomio). \(g(0)=-1&lt;0\) y \(g(1)=1&gt;0\). Por Bolzano existe \(c\in(0,1)\) con \(g(c)=0\).</p>
<p class="sol-ok">a) \(a=\frac23\). b) Hay solución en \((0,1)\); además es única porque \(g'(x)=3x^2+1&gt;0\) (la función siempre crece). Vale \(c\approx0{,}68\).</p>'''),
    ],
    test=[
        dict(q='Con \\(\\lim_{x\\to2}\\frac{x^2-4}{x-2}\\), lo correcto es…', o=[
            ('Factorizar: \\(\\frac{(x-2)(x+2)}{x-2}=x+2\\to4\\)', True, 'Es una \\(\\frac00\\) con polinomios: se simplifica el factor común.'),
            ('Decir que no existe porque sale \\(\\frac00\\)', False, '\\(\\frac00\\) es una indeterminación, no un resultado: hay que resolverla.'),
            ('Decir que vale 0', False, 'El numerador y el denominador van a 0 a la vez; el cociente no tiene por qué.'),
            ('Decir que es \\(\\infty\\)', False, 'Infinito saldría con denominador 0 y numerador distinto de 0.')]),
        dict(q='Para aplicar L\'Hôpital a \\(\\frac fg\\) hay que…', o=[
            ('Comprobar \\(\\frac00\\) o \\(\\frac\\infty\\infty\\) y derivar arriba y abajo por separado', True, 'Exactamente: y repetir la comprobación antes de cada nueva aplicación.'),
            ('Derivar el cociente con la regla del cociente', False, 'Es el error típico: L\'Hôpital no usa la derivada del cociente.'),
            ('Aplicarla siempre, sin mirar si hay indeterminación', False, 'Sin indeterminación da resultados falsos.'),
            ('Solo usarla en límites en el infinito', False, 'Sirve en cualquier punto, finito o infinito.')]),
        dict(q='Una función a trozos es continua en el punto de unión si…', o=[
            ('Los límites laterales coinciden entre sí y con el valor de la función', True, 'Es la definición aplicada al punto donde cambian las fórmulas.'),
            ('Cada trozo es un polinomio', False, 'Los trozos pueden ser continuos y aun así «no pegar» en la unión.'),
            ('Está definida en ese punto', False, 'Hace falta, pero no basta.'),
            ('El límite por la derecha existe', False, 'Debe existir también el izquierdo y coincidir.')]),
        dict(q='Bolzano asegura que…', o=[
            ('Hay al menos una raíz en el intervalo', True, 'Puede haber varias; Bolzano solo garantiza una.'),
            ('Hay exactamente una raíz', False, 'Para la unicidad hace falta algo más, por ejemplo monotonía.'),
            ('La raíz está en el punto medio', False, 'No dice dónde, solo que existe.'),
            ('La función es derivable', False, 'Solo pide continuidad.')]),
    ],
    trucos=['Sustituye siempre primero: la mitad de los límites de la PAU no tienen indeterminación.',
            'Con \\(1^\\infty\\), escribe la fórmula del número \\(e\\) antes de operar: es un punto seguro.',
            'En Bolzano, justifica la continuidad por escrito: sin esa frase, se pierde puntuación.'],
    errores=['Aplicar L\'Hôpital sin indeterminación.', 'Derivar el cociente en lugar de numerador y denominador.', 'Olvidar estudiar el punto de unión en funciones a trozos.', 'Afirmar con Bolzano que la raíz es única.'],
    videos=[('cEX13KjX4nU', 'Regla de L’Hôpital: límites de funciones', 'lasmatematicas.es'),
            ('FPin34x6AhE', 'Teorema de Bolzano: ejercicio resuelto', 'Las Matemáticas de Jalón')],
    mas=r'''<p>En la universidad, el límite se define con la famosa definición «épsilon-delta», que precisa qué significa «acercarse». Y el teorema de Bolzano es la base de los métodos numéricos que usan las calculadoras para resolver ecuaciones: el <b>método de bisección</b> (que tienes en el simulador) parte el intervalo por la mitad una y otra vez hasta encerrar la raíz con la precisión que quieras.</p>''',
)
