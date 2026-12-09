from svgs import *
from ._fig import tabla


def figs():
    P = Plot(400, 320, (-4, 5), (-3, 5), pad=34)
    P.axes(xt=[-3, -2, -1, 1, 2, 3, 4], yt=[-2, -1, 1, 2, 3, 4], xl='Re', yl='Im')
    P.seg(0, 0, 3, 4, AC, 3, arrow=True)
    P.seg(3, 0, 3, 4, MU, 1.5, '4 4'); P.seg(0, 4, 3, 4, MU, 1.5, '4 4')
    P.dot(3, 4, AC, 5, label='z = 3 + 4i', dx=8, dy=-6)
    P.seg(0, 0, 3, -4, C4, 2.5, arrow=True)
    P.dot(3, -4 + 1.2, C4, 0, label='z̄ = 3 − 4i', dx=10, dy=34)
    P.label(1.1, 2.6, '|z| = 5', AC, 13)
    P.label(1.15, 0.45, 'α ≈ 53,1°', C2, 12)
    f1 = P.render('Número complejo 3 + 4i en el plano y su conjugado')
    rows = [('Binómica', 'z = a + bi', AC), ('Polar', 'z = r_α   (r = |z|, α = argumento)', C2), ('Trigonométrica', 'z = r(cos α + i sen α)', C3),
            ('Producto', 'r_α · s_β = (r·s)_(α+β)', C4), ('Cociente', 'r_α / s_β = (r/s)_(α−β)', C5), ('Potencia', '(r_α)ⁿ = (rⁿ)_(n·α)', C6)]
    f2 = tabla(rows, x2=140, size=13, label='Formas y operaciones de los complejos')
    return [('El plano complejo', f1, 'Cada complejo es un punto (o un vector): la parte real en horizontal y la imaginaria en vertical.'),
            ('Formas y operaciones', f2, 'Suma y resta en binómica; producto, cociente y potencias, mejor en polar.')]


T = dict(
    n=2, id='complejos', titulo='Números complejos', bloque='Números', saberes=['A2'],
    objetivo='Entender por qué se amplían los reales con la unidad imaginaria, operar con complejos en forma binómica y polar, representarlos y calcular potencias y raíces sencillas.',
    flash=[
        r'\(i=\sqrt{-1}\), \(i^2=-1\), \(i^3=-i\), \(i^4=1\): las potencias de \(i\) se repiten cada 4.',
        r'\(z=a+bi\): parte real \(a\), parte imaginaria \(b\); conjugado \(\bar z=a-bi\).',
        r'Módulo \(|z|=\sqrt{a^2+b^2}\); argumento \(\alpha\) con \(\tan\alpha=b/a\) (mirando el cuadrante).',
        r'Producto en polar: se multiplican módulos y se suman argumentos.',
        r'Raíces \(n\)-ésimas: \(n\) soluciones con módulo \(\sqrt[n]r\) y argumentos \(\frac{\alpha+360^\circ k}{n}\).',
    ],
    cero=[
        'La ecuación x² + 1 = 0 no tiene solución real: ningún número al cuadrado da negativo.',
        'Se inventa un número nuevo, i, con i² = −1, y con él todas las ecuaciones de segundo grado tienen solución.',
        'Un complejo es como un punto del plano: dos coordenadas, la parte real y la imaginaria.',
    ],
    fondo=[
        ('Forma binómica', r'''<p>Un complejo es \(z=a+bi\) con \(a,b\in\mathbb R\). Si \(b=0\) es real; si \(a=0\) es imaginario puro. Se opera como con polinomios recordando que \(i^2=-1\): \((2+3i)(1-i)=2-2i+3i-3i^2=5+i\). Para <b>dividir</b> se multiplica arriba y abajo por el conjugado del denominador: \(\frac{1+2i}{3-i}=\frac{(1+2i)(3+i)}{9+1}=\frac{1+7i}{10}\). Además \(z\cdot\bar z=a^2+b^2\), siempre real. Las ecuaciones de segundo grado con discriminante negativo tienen dos soluciones complejas conjugadas: \(x^2-4x+13=0\Rightarrow x=\frac{4\pm\sqrt{-36}}{2}=2\pm3i\).</p>'''),
        ('Forma polar', r'''<p>El complejo \(a+bi\) es el punto \((a,b)\) del plano. Su <b>módulo</b> \(r=\sqrt{a^2+b^2}\) es la distancia al origen y su <b>argumento</b> \(\alpha\) es el ángulo con el semieje real positivo. Se escribe \(r_\alpha\) o \(r(\cos\alpha+i\,\mathrm{sen}\,\alpha)\). Para pasar de polar a binómica: \(a=r\cos\alpha\), \(b=r\,\mathrm{sen}\,\alpha\). Cuidado con el cuadrante: \(-1-i\) tiene \(\tan\alpha=1\), pero \(\alpha=225^\circ\), no \(45^\circ\).</p>'''),
        ('Producto, potencias y raíces', r'''<p>En polar, \(r_\alpha\cdot s_\beta=(rs)_{\alpha+\beta}\): multiplicar por \(i=1_{90^\circ}\) es <b>girar 90°</b>. Las potencias siguen la fórmula de De Moivre: \((r_\alpha)^n=(r^n)_{n\alpha}\). Así \((1+i)^8=(\sqrt2_{45^\circ})^8=16_{360^\circ}=16\). Las <b>raíces</b> \(n\)-ésimas de \(r_\alpha\) son \(n\) números de módulo \(\sqrt[n]r\) y argumentos \(\frac{\alpha+360^\circ k}{n}\), \(k=0,\dots,n-1\): forman un polígono regular centrado en el origen.</p>'''),
        ('Para qué sirven', r'''<p>Los complejos son la herramienta natural de la corriente alterna (impedancias), de las señales y del control (en 2.º de Tecnología verás las funciones de transferencia) y de la mecánica cuántica. También explican los fractales como el conjunto de Mandelbrot.</p>
<div class="box trap"><b>Cuidado</b> El argumento depende del cuadrante: calcula \(\arctan(b/a)\) y corrígelo sumando 180° si \(a<0\).</div>'''),
    ],
    reel='m1-t2-complejos', sim=('complejo', 'Complejos en el plano', 'Mueve la parte real e imaginaria de dos complejos: verás su suma, su producto, el módulo y el argumento.'),
    ejemplos=[
        dict(t='Dividir', enun=r'Calcula \(\dfrac{3+i}{1-2i}\).',
             sol=r'''<p>\(\frac{(3+i)(1+2i)}{(1-2i)(1+2i)}=\frac{3+6i+i+2i^2}{1+4}=\frac{1+7i}{5}\).</p><p class="sol-ok">\(\frac15+\frac75i\).</p>'''),
        dict(t='Polar', enun=r'Pasa \(z=-\sqrt3+i\) a forma polar y calcula \(z^6\).',
             sol=r'''<p>\(r=\sqrt{3+1}=2\). \(\tan\alpha=-\frac{1}{\sqrt3}\), segundo cuadrante: \(\alpha=150^\circ\). \(z=2_{150^\circ}\).</p><p>\(z^6=64_{900^\circ}=64_{180^\circ}=-64\).</p><p class="sol-ok">\(z=2_{150^\circ}\), \(z^6=-64\).</p>'''),
        dict(t='Raíces', enun=r'Calcula las raíces cúbicas de \(-8\).',
             sol=r'''<p>\(-8=8_{180^\circ}\). Módulo \(\sqrt[3]8=2\); argumentos \(\frac{180^\circ+360^\circ k}{3}\): 60°, 180°, 300°.</p><p class="sol-ok">\(2_{60^\circ}=1+\sqrt3\,i\), \(2_{180^\circ}=-2\), \(2_{300^\circ}=1-\sqrt3\,i\).</p>'''),
    ],
    test=[
        dict(q=r'\(i^{27}\) es…', o=[
            (r'\(-i\)', True, r'27 = 4·6 + 3 e \(i^3=-i\).'),
            (r'\(i\)', False, 'Mira el resto de dividir entre 4.'),
            ('1', False, 'Sería con resto 0.'),
            ('−1', False, 'Sería con resto 2.')]),
        dict(q=r'El módulo de \(-6+8i\) es…', o=[
            ('10', True, r'\(\sqrt{36+64}\).'),
            ('14', False, 'No se suman.'),
            ('2', False, 'No.'),
            (r'\(\sqrt{28}\)', False, 'Los cuadrados se suman: 36 + 64.')]),
        dict(q=r'Multiplicar un complejo por \(i\)…', o=[
            ('lo gira 90° alrededor del origen', True, r'\(i=1_{90^\circ}\).'),
            ('lo refleja en el eje real', False, 'Eso es conjugar.'),
            ('duplica su módulo', False, '|i| = 1.'),
            ('lo hace real', False, 'Solo a veces.')]),
        dict(q=r'Las soluciones de \(x^2+2x+5=0\) son…', o=[
            (r'\(-1\pm2i\)', True, r'\(\frac{-2\pm\sqrt{-16}}{2}\).'),
            (r'\(1\pm2i\)', False, 'Revisa el signo de −b.'),
            (r'\(-1\pm4i\)', False, 'Falta dividir entre 2.'),
            ('No tiene', False, 'En los complejos, sí.')]),
    ],
    trucos=['Para dividir, multiplica por el conjugado del denominador.', 'Dibuja el complejo antes de dar el argumento: el cuadrante salta a la vista.', 'Potencias altas: pasa a polar.'],
    errores=[r'Escribir \(i^2=1\).', 'Dar el argumento sin mirar el cuadrante.', 'Olvidar raíces: hay n raíces n-ésimas.'],
    videos=[('jKRZKFX8AKo', '¿Qué es un número complejo? Representación y forma binómica', 'La Web del Profe de Mates')],
    mas=r'''<p>El conjunto de Mandelbrot se dibuja iterando \(z\mapsto z^2+c\) con complejos. Busca un explorador del conjunto de Mandelbrot en la web y haz zoom: la frontera es infinitamente detallada.</p>''',
)
