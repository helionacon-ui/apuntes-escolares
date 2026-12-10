from svgs import *
from ._fig import tabla


def figs():
    rows = [('Producto', 'aᵐ · aⁿ = aᵐ⁺ⁿ', AC), ('Cociente', 'aᵐ : aⁿ = aᵐ⁻ⁿ', C2), ('Potencia', '(aᵐ)ⁿ = aᵐ·ⁿ', C3),
            ('Exponente 0', 'a⁰ = 1  (a ≠ 0)', C6), ('Negativo', 'a⁻ⁿ = 1 / aⁿ', C4), ('Fraccionario', 'a^(m/n) = ⁿ√(aᵐ)', C5)]
    f1 = tabla(rows, x2=140, size=13, label='Propiedades de las potencias')
    rows2 = [('Definición', 'logₐ x = y  ⇔  aʸ = x', AC), ('Producto', 'log(x·y) = log x + log y', C2), ('Cociente', 'log(x/y) = log x − log y', C3),
             ('Potencia', 'log(xⁿ) = n · log x', C4), ('Cambio de base', 'logₐ x = log x / log a', C5)]
    f2 = tabla(rows2, x2=150, size=13, label='Propiedades de los logaritmos')
    return [('Potencias', f1, 'Todas las reglas salen de contar factores: a³·a² son 5 aes multiplicadas.'),
            ('Logaritmos', f2, 'El logaritmo es la operación inversa de la potencia: pregunta a qué exponente hay que elevar la base.')]


T = dict(
    n=2, id='potencias', titulo='Potencias, radicales y logaritmos', bloque='Números', saberes=['A2'],
    objetivo='Operar con potencias de exponente entero y fraccionario, simplificar y operar radicales, racionalizar y calcular logaritmos sencillos con sus propiedades.',
    flash=[
        r'\(a^{-n}=\frac1{a^n}\) y \(a^{m/n}=\sqrt[n]{a^m}\).',
        r'Sacar factores: \(\sqrt{50}=\sqrt{25\cdot2}=5\sqrt2\).',
        r'Solo se suman radicales semejantes: \(3\sqrt2+5\sqrt2=8\sqrt2\), pero \(\sqrt2+\sqrt3\) no se simplifica.',
        r'Racionalizar: \(\frac{1}{\sqrt3}=\frac{\sqrt3}{3}\); con binomios, multiplicar por el conjugado.',
        r'\(\log_a x=y \iff a^y=x\); \(\log 1000=3\), \(\log_2 32=5\).',
    ],
    cero=[
        'Una potencia es una multiplicación repetida: 2⁵ = 2·2·2·2·2 = 32.',
        'Una raíz deshace una potencia: la raíz cúbica de 8 es 2 porque 2³ = 8.',
        'Un logaritmo responde a «¿a qué exponente?»: log₂ 8 = 3 porque 2³ = 8.',
    ],
    fondo=[
        ('Potencias de exponente entero', r'''<p>Las reglas \(a^m\cdot a^n=a^{m+n}\), \(a^m:a^n=a^{m-n}\) y \((a^m)^n=a^{mn}\) obligan a definir \(a^0=1\) y \(a^{-n}=\frac1{a^n}\). Así \(2^{-3}=\frac18\) y \(\left(\frac23\right)^{-2}=\frac94\). Cuidado con los signos: \((-2)^4=16\) pero \(-2^4=-16\), porque la potencia va antes que el signo.</p>'''),
        ('Radicales', r'''<p>\(\sqrt[n]{a}=a^{1/n}\). Para <b>simplificar</b>, se descompone en factores y se saca todo lo que forma grupos de \(n\): \(\sqrt[3]{54}=\sqrt[3]{27\cdot2}=3\sqrt[3]{2}\). Para <b>sumar</b>, primero se simplifica y luego se juntan los semejantes: \(\sqrt{12}+\sqrt{27}=2\sqrt3+3\sqrt3=5\sqrt3\). Para <b>multiplicar</b> radicales del mismo índice, se multiplican los radicandos: \(\sqrt6\cdot\sqrt{3}=\sqrt{18}=3\sqrt2\).</p><p><b>Racionalizar</b> es quitar raíces del denominador: \(\frac{6}{\sqrt2}=\frac{6\sqrt2}{2}=3\sqrt2\). Si hay un binomio, se multiplica por el conjugado: \(\frac{1}{\sqrt5-1}=\frac{\sqrt5+1}{5-1}=\frac{\sqrt5+1}{4}\).</p>'''),
        ('Logaritmos', r'''<p>\(\log_a x\) (con \(a>0\), \(a\ne1\), \(x>0\)) es el exponente al que hay que elevar \(a\) para obtener \(x\). \(\log\) sin base es base 10, y \(\ln\) es base \(e\approx2,718\). Propiedades: \(\log(xy)=\log x+\log y\), \(\log\frac xy=\log x-\log y\), \(\log x^n=n\log x\). Para calcular en otra base con la calculadora: \(\log_2 10=\frac{\log10}{\log2}\approx3,32\).</p><p>Los logaritmos aparecen en escalas que abarcan muchos órdenes de magnitud: el pH, los decibelios o la magnitud de los terremotos.</p>
<div class="box trap"><b>Cuidado</b> \(\log(x+y)\) no es \(\log x+\log y\).</div>'''),
    ],
    reel='m4-t2-potencias', sim=('logs', 'Potencias, raíces y logaritmos', 'Cambia la base, el número y el índice y observa la relación entre potencia, raíz y logaritmo.'),
    ejemplos=[
        dict(t='Potencias', enun=r'Simplifica \(\dfrac{2^5\cdot4^{-1}}{8^2}\).',
             sol=r'''<p>Todo en base 2: \(\frac{2^5\cdot2^{-2}}{2^6}=2^{5-2-6}=2^{-3}\).</p><p class="sol-ok">\(\frac18\).</p>'''),
        dict(t='Radicales', enun=r'Calcula \(2\sqrt{18}-\sqrt{50}+\sqrt8\).',
             sol=r'''<p>\(2\cdot3\sqrt2-5\sqrt2+2\sqrt2=(6-5+2)\sqrt2\).</p><p class="sol-ok">\(3\sqrt2\).</p>'''),
        dict(t='Logaritmos', enun=r'Sabiendo que \(\log2\approx0,301\), calcula \(\log 40\).',
             sol=r'''<p>\(\log40=\log(4\cdot10)=2\log2+\log10\approx0,602+1\).</p><p class="sol-ok">\(\log40\approx1,602\).</p>'''),
    ],
    test=[
        dict(q=r'\(27^{2/3}\) vale…', o=[
            ('9', True, r'\(\sqrt[3]{27}=3\) y \(3^2=9\).'),
            ('18', False, 'No se multiplica 27 por 2/3.'),
            ('3', False, 'Falta elevar al cuadrado.'),
            ('81', False, 'Revisa: raíz cúbica y luego cuadrado.')]),
        dict(q=r'\(\sqrt{2}+\sqrt{8}\) es igual a…', o=[
            (r'\(3\sqrt2\)', True, r'\(\sqrt8=2\sqrt2\).'),
            (r'\(\sqrt{10}\)', False, 'Las raíces no se suman así.'),
            (r'\(4\)', False, r'\(\sqrt{16}=4\) sería el producto.'),
            (r'\(2\sqrt{10}\)', False, 'No.')]),
        dict(q=r'\(\log_3 81\) vale…', o=[
            ('4', True, r'\(3^4=81\).'),
            ('27', False, 'Eso es 81 : 3.'),
            ('3', False, r'\(3^3=27\).'),
            ('9', False, r'\(9^2=81\), pero la base es 3.')]),
        dict(q=r'Racionalizando \(\frac{10}{\sqrt5}\) se obtiene…', o=[
            (r'\(2\sqrt5\)', True, r'\(\frac{10\sqrt5}{5}\).'),
            (r'\(\frac{\sqrt5}{10}\)', False, 'Se ha dado la vuelta a la fracción.'),
            (r'\(5\sqrt2\)', False, 'No.'),
            (r'\(\sqrt{2}\)', False, 'No.')]),
    ],
    trucos=['Pasa todo a la misma base antes de operar potencias.', 'Descompón en factores primos para simplificar raíces.', 'Para estimar un log en base 10, cuenta las cifras: log 5000 está entre 3 y 4.'],
    errores=[r'Escribir \(\sqrt{a+b}=\sqrt a+\sqrt b\).', r'Confundir \((-2)^4\) con \(-2^4\).', r'Aplicar \(\log(x+y)=\log x+\log y\).'],
    videos=[('4RV5iXc4SaY', 'Aprender bien logaritmos desde cero', 'shurprofe')],
    mas=r'''<p>La escala de magnitud de los terremotos es logarítmica: cada punto más supone unas 32 veces más energía liberada. El terremoto de Lorca de 2011 fue de magnitud 5,1. Calcula cuántas veces más energía libera uno de magnitud 7,1.</p>''',
)
