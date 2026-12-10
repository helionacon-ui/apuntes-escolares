from svgs import *
from ._fig import tabla
import math


def figs():
    P = Plot(340, 320, (-1.4, 1.4), (-1.4, 1.4), pad=28)
    P.axes(xt=[-1, 1], yt=[-1, 1], xl='x', yl='y', grid=False)
    P.curve(lambda x: math.sqrt(max(0, 1 - x * x)), -1, 1, c=LN, w=2); P.curve(lambda x: -math.sqrt(max(0, 1 - x * x)), -1, 1, c=LN, w=2)
    a = math.radians(30); x, y = math.cos(a), math.sin(a)
    P.seg(0, 0, x, y, AC, 2.5); P.seg(x, 0, x, y, C4, 3); P.seg(0, 0, x, 0, C2, 3)
    P.seg(-x, 0, -x, y, C4, 3, '4 3'); P.seg(0, 0, -x, y, AC, 2, '4 3')
    P.dot(x, y, AC, 4, label='30°', dx=6, dy=-6); P.dot(-x, y, AC, 4, label='150°', dx=-38, dy=-6)
    P.label(x + .14, y / 2, 'sen', C4, 12); P.label(x / 2, -.12, 'cos', C2, 12)
    f1 = P.render('Circunferencia goniométrica: 30° y 150° tienen el mismo seno')
    rows = [('sen(a ± b)', '= sen a·cos b ± cos a·sen b', AC), ('cos(a ± b)', '= cos a·cos b ∓ sen a·sen b', C2),
            ('sen 2a', '= 2·sen a·cos a', C3), ('cos 2a', '= cos² a − sen² a', C4), ('tan(a + b)', '= (tan a + tan b)/(1 − tan a·tan b)', C5),
            ('sen²(a/2)', '= (1 − cos a)/2', C6)]
    f2 = tabla(rows, x2=110, size=13, label='Fórmulas trigonométricas')
    return [('Ecuaciones con dos soluciones por vuelta', f1, 'sen x = ½ tiene dos soluciones en cada vuelta: 30° y 150°, más los múltiplos de 360°.'),
            ('Fórmulas', f2, 'Todas salen de la del seno y el coseno de la suma.')]


T = dict(
    n=5, id='formulas', titulo='Fórmulas y ecuaciones trigonométricas', bloque='Geometría', saberes=['D4', 'F2'],
    objetivo='Usar las fórmulas de suma, ángulo doble y ángulo mitad para simplificar y demostrar identidades, y resolver ecuaciones trigonométricas dando todas sus soluciones.',
    flash=[
        r'\(\mathrm{sen}(a+b)=\mathrm{sen}\,a\cos b+\cos a\,\mathrm{sen}\,b\).',
        r'\(\cos(a+b)=\cos a\cos b-\mathrm{sen}\,a\,\mathrm{sen}\,b\).',
        r'\(\mathrm{sen}\,2a=2\,\mathrm{sen}\,a\cos a\); \(\cos2a=\cos^2a-\mathrm{sen}^2a=1-2\mathrm{sen}^2a\).',
        r'\(\mathrm{sen}\,x=k\Rightarrow x=\alpha+360^\circ k\) o \(x=180^\circ-\alpha+360^\circ k\).',
        r'\(\cos x=k\Rightarrow x=\pm\alpha+360^\circ k\).',
    ],
    cero=[
        'Una identidad es una igualdad que se cumple para todos los ángulos; una ecuación, solo para algunos.',
        'Como el seno y el coseno se repiten cada vuelta, una ecuación trigonométrica tiene infinitas soluciones.',
        'Las fórmulas permiten pasar de ángulos dobles o sumas a ángulos simples.',
    ],
    fondo=[
        ('Suma y diferencia', r'''<p>Las fórmulas de la suma permiten calcular razones exactas de ángulos no notables: \(\mathrm{sen}\,75^\circ=\mathrm{sen}(45^\circ+30^\circ)=\frac{\sqrt2}{2}\cdot\frac{\sqrt3}{2}+\frac{\sqrt2}{2}\cdot\frac12=\frac{\sqrt6+\sqrt2}{4}\). Para la diferencia se cambian los signos centrales. De ellas salen todas las demás.</p>'''),
        ('Ángulo doble y mitad', r'''<p>Con \(b=a\): \(\mathrm{sen}\,2a=2\,\mathrm{sen}\,a\cos a\), \(\cos2a=\cos^2a-\mathrm{sen}^2a\). Usando \(\mathrm{sen}^2a+\cos^2a=1\): \(\cos2a=2\cos^2a-1=1-2\,\mathrm{sen}^2a\). Despejando se obtienen las del ángulo mitad: \(\mathrm{sen}\frac a2=\pm\sqrt{\frac{1-\cos a}{2}}\), \(\cos\frac a2=\pm\sqrt{\frac{1+\cos a}{2}}\), con el signo del cuadrante de \(a/2\).</p>'''),
        ('Demostrar identidades', r'''<p>Se parte del lado más complicado y se transforma hasta llegar al otro, usando la fundamental, las fórmulas y pasando tangentes a senos y cosenos. Ejemplo: \(\frac{\mathrm{sen}\,2a}{1+\cos2a}=\frac{2\,\mathrm{sen}\,a\cos a}{2\cos^2a}=\tan a\).</p>'''),
        ('Ecuaciones trigonométricas', r'''<p>Se transforman hasta tener una sola razón de un solo ángulo, se resuelve como ecuación algebraica y se dan <b>todas</b> las soluciones. \(2\cos^2x-\cos x-1=0\): con \(t=\cos x\), \(t=1\) o \(t=-\frac12\). \(\cos x=1\Rightarrow x=360^\circ k\); \(\cos x=-\frac12\Rightarrow x=120^\circ+360^\circ k\) o \(x=240^\circ+360^\circ k\). Si hay \(\mathrm{sen}\,2x\) y \(\mathrm{sen}\,x\), se usa la fórmula del doble y se <b>factoriza</b>; no se divide entre \(\mathrm{sen}\,x\) porque se perderían soluciones.</p>
<div class="box trap"><b>Cuidado</b> \(\mathrm{sen}(a+b)\neq\mathrm{sen}\,a+\mathrm{sen}\,b\). Prueba con 30° + 60°.</div>'''),
    ],
    reel='m1-t5-formulas', sim=('circulo', 'Circunferencia goniométrica', 'Mueve el ángulo: verás su seno, coseno y tangente, el cuadrante y los ángulos que comparten seno o coseno.'),
    ejemplos=[
        dict(t='Valor exacto', enun=r'Calcula \(\cos15^\circ\) sin calculadora.',
             sol=r'''<p>\(\cos(45^\circ-30^\circ)=\cos45^\circ\cos30^\circ+\mathrm{sen}\,45^\circ\,\mathrm{sen}\,30^\circ=\frac{\sqrt2}{2}\cdot\frac{\sqrt3}{2}+\frac{\sqrt2}{2}\cdot\frac12\).</p><p class="sol-ok">\(\cos15^\circ=\frac{\sqrt6+\sqrt2}{4}\approx0{,}966\).</p>'''),
        dict(t='Ecuación con ángulo doble', enun=r'Resuelve \(\mathrm{sen}\,2x=\cos x\) en \([0^\circ,360^\circ)\).',
             sol=r'''<p>\(2\,\mathrm{sen}\,x\cos x-\cos x=0\Rightarrow\cos x\,(2\,\mathrm{sen}\,x-1)=0\).</p><p>\(\cos x=0\Rightarrow x=90^\circ,\,270^\circ\). \(\mathrm{sen}\,x=\frac12\Rightarrow x=30^\circ,\,150^\circ\).</p><p class="sol-ok">\(x\in\{30^\circ,90^\circ,150^\circ,270^\circ\}\).</p>'''),
        dict(t='Identidad', enun=r'Demuestra que \((\mathrm{sen}\,x+\cos x)^2=1+\mathrm{sen}\,2x\).',
             sol=r'''<p>\((\mathrm{sen}\,x+\cos x)^2=\mathrm{sen}^2x+2\,\mathrm{sen}\,x\cos x+\cos^2x=1+\mathrm{sen}\,2x\).</p><p class="sol-ok">Queda demostrada.</p>'''),
    ],
    test=[
        dict(q=r'\(\mathrm{sen}\,2a\) es igual a…', o=[
            (r'\(2\,\mathrm{sen}\,a\cos a\)', True, 'Fórmula del ángulo doble.'),
            (r'\(2\,\mathrm{sen}\,a\)', False, 'No es lineal.'),
            (r'\(\mathrm{sen}^2a\)', False, 'No.'),
            (r'\(\cos^2a-\mathrm{sen}^2a\)', False, r'Eso es \(\cos2a\).')]),
        dict(q=r'Soluciones de \(\mathrm{sen}\,x=-1\) en una vuelta:', o=[
            ('270°', True, 'El punto más bajo de la circunferencia.'),
            ('90°', False, 'Ahí vale 1.'),
            ('180°', False, 'Ahí vale 0.'),
            ('90° y 270°', False, 'Solo una.')]),
        dict(q=r'\(\cos x=\frac{\sqrt2}{2}\) tiene en \([0^\circ,360^\circ)\)…', o=[
            ('45° y 315°', True, r'\(\pm45^\circ\).'),
            ('45° y 135°', False, 'En 135° el coseno es negativo.'),
            ('solo 45°', False, 'Hay dos.'),
            ('45° y 225°', False, 'En 225° es negativo.')]),
        dict(q=r'Al resolver \(\mathrm{sen}\,x\cos x=\mathrm{sen}\,x\), dividir entre \(\mathrm{sen}\,x\)…', o=[
            (r'pierde las soluciones con \(\mathrm{sen}\,x=0\)', True, 'Hay que factorizar.'),
            ('está bien siempre', False, 'No.'),
            ('añade soluciones falsas', False, 'Al revés: las pierde.'),
            ('no cambia nada', False, 'Pierde soluciones.')]),
    ],
    trucos=['Si aparecen ángulos distintos (x y 2x), pásalo todo al mismo ángulo.', 'Factoriza en lugar de dividir.', 'Dibuja la circunferencia para no olvidar la segunda solución.'],
    errores=['Dar solo la solución de la calculadora.', r'Separar \(\mathrm{sen}(a+b)\) como suma.', 'Olvidar los múltiplos de 360°.'],
    videos=[('9SFE4brxiHI', 'Repaso: razones trigonométricas', 'Victor Filippa')],
    mas=r'''<p>Las fórmulas trigonométricas explican los batidos que se oyen al afinar dos guitarras casi iguales: la suma de dos senos de frecuencias próximas es un seno «modulado». Trabajad en pareja: uno demuestra la fórmula de \(\mathrm{sen}\,a+\mathrm{sen}\,b\) y el otro la comprueba con valores.</p>''',
)
