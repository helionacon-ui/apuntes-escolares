from svgs import *
from ._fig import tabla


def figs():
    P = Plot(460, 120, (-4.5, 4.5), (-1, 1), pad=24)
    b = line(P.X(-4.5), 60, P.X(4.5), 60, MU, 1.6)
    for k in range(-4, 5):
        b += line(P.X(k), 55, P.X(k), 65, MU, 1.4) + txt(P.X(k), 84, str(k), MU, 12.5)
    b += f'<rect x="{P.X(-2)}" y="52" width="{P.X(3) - P.X(-2)}" height="16" fill="{AC}" opacity=".25"/>'
    b += f'<circle cx="{P.X(-2)}" cy="60" r="6" fill="{AC}"/><circle cx="{P.X(3)}" cy="60" r="6" fill="var(--surface, #fff)" stroke="{AC}" stroke-width="2.5"/>'
    b += txt(P.X(0.5), 36, '[−2, 3) = {x : −2 ≤ x < 3}', AC, 15, bold=True)
    b += txt(P.X(0.5), 108, 'punto lleno: incluido · punto hueco: excluido', MU, 12)
    f1 = svg(460, 120, b, 'Intervalo semiabierto de −2 a 3 en la recta real')
    rows = [('logₐ(x·y)', '= logₐ x + logₐ y', AC), ('logₐ(x/y)', '= logₐ x − logₐ y', C2), ('logₐ(xⁿ)', '= n·logₐ x', C3),
            ('logₐ x', '= ln x / ln a  (cambio de base)', C4), ('logₐ a = 1', 'logₐ 1 = 0', C5), ('aˣ = b', '⇔ x = logₐ b', C6)]
    f2 = tabla(rows, x2=120, size=13, label='Propiedades de los logaritmos')
    return [('Intervalos en la recta real', f1, 'Un intervalo es un trozo de recta: corchete si el extremo entra, paréntesis si no.'),
            ('Propiedades de los logaritmos', f2, 'Los logaritmos convierten productos en sumas y potencias en productos.')]


T = dict(
    n=1, id='reales', titulo='Números reales, radicales y logaritmos', bloque='Números', saberes=['A1', 'F1'],
    objetivo='Situar números reales en la recta, trabajar con intervalos y valor absoluto, operar con radicales (incluida la racionalización) y usar las propiedades de los logaritmos para calcular y resolver.',
    flash=[
        r'Reales = racionales (decimales exactos o periódicos) + irracionales (\(\sqrt2,\ \pi,\ e\)).',
        r'\(|x-a|<r \iff a-r<x<a+r\): intervalo centrado en \(a\) de radio \(r\).',
        r'\(\sqrt[n]{a^m}=a^{m/n}\). Racionalizar: multiplicar por el conjugado \(\sqrt a+\sqrt b\ \leftrightarrow\ \sqrt a-\sqrt b\).',
        r'\(\log_a x=y \iff a^y=x\) (con \(a>0,\ a\neq1,\ x>0\)).',
        r'\(\log(xy)=\log x+\log y\), \(\log x^n=n\log x\), \(\log_a x=\frac{\ln x}{\ln a}\).',
    ],
    cero=[
        'Los números reales son todos los que puedes poner en una recta: enteros, fracciones y números como √2 o π, que tienen infinitos decimales sin repetir.',
        'Un logaritmo responde a una pregunta: ¿a qué número hay que elevar la base para obtener otro? log₂ 8 = 3 porque 2³ = 8.',
        'Los radicales son potencias de exponente fraccionario: √x = x^(1/2).',
    ],
    fondo=[
        ('Los números reales y la recta', r'''<p>Los <b>racionales</b> \(\mathbb Q\) son los que se escriben como fracción: su expresión decimal es exacta o periódica. Los <b>irracionales</b> tienen infinitas cifras sin periodo: \(\sqrt2\), \(\pi\), \(e\), \(\sqrt[3]{5}\). Juntos forman los <b>reales</b> \(\mathbb R\), que llenan la recta sin huecos. Un <b>intervalo</b> es un conjunto de reales entre dos extremos: \([a,b]\) cerrado, \((a,b)\) abierto, \([a,b)\) semiabierto, \((-\infty,a]\) semirrecta. El <b>valor absoluto</b> \(|x|\) es la distancia de \(x\) al 0; \(|x-a|\) es la distancia entre \(x\) y \(a\). Por eso \(|x-3|\le 2\) significa \(1\le x\le5\): los puntos a distancia como mucho 2 de 3.</p>'''),
        ('Radicales', r'''<p>\(\sqrt[n]{a}=a^{1/n}\) y \(\sqrt[n]{a^m}=a^{m/n}\): todas las reglas de las potencias valen para los radicales. Para <b>simplificar</b> se sacan factores: \(\sqrt{72}=\sqrt{36\cdot2}=6\sqrt2\). Solo se suman radicales <b>semejantes</b> (mismo índice y radicando): \(3\sqrt2+5\sqrt2=8\sqrt2\), pero \(\sqrt2+\sqrt3\) no se simplifica. <b>Racionalizar</b> es quitar raíces del denominador: \(\frac{6}{\sqrt3}=\frac{6\sqrt3}{3}=2\sqrt3\); si hay una suma, se multiplica por el <b>conjugado</b>: \(\frac{1}{\sqrt5-\sqrt3}=\frac{\sqrt5+\sqrt3}{5-3}=\frac{\sqrt5+\sqrt3}{2}\).</p>'''),
        ('Logaritmos', r'''<p>\(\log_a x=y\) significa \(a^y=x\). Solo existen para \(x>0\) y bases \(a>0\), \(a\neq1\). Los más usados son el decimal \(\log x=\log_{10}x\) y el neperiano \(\ln x=\log_e x\). Propiedades: \(\log_a(xy)=\log_a x+\log_a y\); \(\log_a\frac xy=\log_a x-\log_a y\); \(\log_a x^n=n\log_a x\); cambio de base \(\log_a x=\frac{\ln x}{\ln a}\). Sirven para despejar exponentes: si un capital crece un 3 % al año, \(1{,}03^t=2\Rightarrow t=\frac{\ln 2}{\ln 1{,}03}\approx 23{,}4\) años para duplicarse.</p>'''),
        ('Aproximaciones y errores', r'''<p>Al redondear un número se comete un <b>error absoluto</b> \(E_a=|\text{valor real}-\text{aproximación}|\) y un <b>error relativo</b> \(E_r=E_a/|\text{valor real}|\), que suele darse en %. Redondear \(\pi\) a 3,14 da \(E_a\approx0{,}0016\) y \(E_r\approx0{,}05\,\%\). La <b>notación científica</b> \(a\cdot10^n\) con \(1\le a<10\) sirve para números muy grandes o pequeños: la distancia de Cartagena a Murcia, unos 50 km, es \(5\cdot10^4\) m.</p>
<div class="box trap"><b>Cuidado</b> \(\log(a+b)\neq\log a+\log b\). La suma dentro del logaritmo no se separa.</div>'''),
    ],
    reel='m1-t1-reales', sim=('logs', 'Calculadora de logaritmos y radicales', 'Cambia la base y el número: verás el logaritmo, su comprobación como potencia y el cambio de base.'),
    ejemplos=[
        dict(t='Valor absoluto', enun=r'Escribe como intervalo el conjunto de los \(x\) con \(|2x-1|<5\).',
             sol=r'''<p>\(-5<2x-1<5\Rightarrow -4<2x<6\Rightarrow -2<x<3\).</p><p class="sol-ok">\(x\in(-2,\,3)\).</p>'''),
        dict(t='Racionalizar', enun=r'Racionaliza y simplifica \(\dfrac{4}{\sqrt7+\sqrt3}\).',
             sol=r'''<p>Multiplicamos por el conjugado: \(\frac{4(\sqrt7-\sqrt3)}{(\sqrt7)^2-(\sqrt3)^2}=\frac{4(\sqrt7-\sqrt3)}{4}\).</p><p class="sol-ok">\(\sqrt7-\sqrt3\).</p>'''),
        dict(t='Logaritmos', enun=r'Sabiendo que \(\log2\approx0{,}301\) y \(\log3\approx0{,}477\), calcula \(\log 72\) y \(\log_2 3\).',
             sol=r'''<p>\(72=2^3\cdot3^2\Rightarrow\log72=3\log2+2\log3\approx0{,}903+0{,}954=1{,}857\).</p><p>\(\log_2 3=\frac{\log3}{\log2}\approx\frac{0{,}477}{0{,}301}\approx1{,}585\).</p><p class="sol-ok">\(\log72\approx1{,}857\); \(\log_2 3\approx1{,}585\).</p>'''),
    ],
    test=[
        dict(q=r'¿Cuál de estos números es irracional?', o=[
            (r'\(\sqrt{8}\)', True, r'\(\sqrt8=2\sqrt2\), y \(\sqrt2\) es irracional.'),
            (r'\(\sqrt{9}\)', False, 'Vale 3.'),
            (r'\(0{,}\overline{3}\)', False, 'Es 1/3, periódico.'),
            (r'\(\frac{22}{7}\)', False, 'Es una fracción, aunque se parezca a π.')]),
        dict(q=r'\(\log_3 81\) vale…', o=[
            ('4', True, r'\(3^4=81\).'),
            ('27', False, '81/3.'),
            ('3', False, r'\(3^3=27\).'),
            ('9', False, 'Es la raíz cuadrada.')]),
        dict(q=r'\(|x+1|\le 3\) equivale a…', o=[
            (r'\([-4,\,2]\)', True, r'\(-3\le x+1\le3\).'),
            (r'\([-2,\,4]\)', False, 'El centro es −1, no 1.'),
            (r'\((-4,\,2)\)', False, 'Con ≤ los extremos entran.'),
            (r'\((-\infty,2]\)', False, 'Falta la otra cota.')]),
        dict(q=r'\(\sqrt{50}-\sqrt{18}\) es…', o=[
            (r'\(2\sqrt2\)', True, r'\(5\sqrt2-3\sqrt2\).'),
            (r'\(\sqrt{32}\)', False, r'Casualmente \(\sqrt{32}=4\sqrt2\), no coincide.'),
            (r'\(4\sqrt2\)', False, 'Revisa: 5 − 3 = 2.'),
            ('No se puede simplificar', False, 'Saca factores primero.')]),
    ],
    trucos=['Antes de sumar radicales, sácalos factores: así aparecen los semejantes.', r'Para despejar un exponente, toma logaritmos en los dos lados.', 'Comprueba un logaritmo convirtiéndolo en potencia.'],
    errores=[r'Escribir \(\sqrt{a+b}=\sqrt a+\sqrt b\).', r'Separar \(\log(a+b)\).', 'Olvidar que los logaritmos solo existen para números positivos.'],
    videos=[('4RV5iXc4SaY', 'Aprender bien logaritmos desde cero', 'shurprofe')],
    mas=r'''<p>El número \(e\approx2{,}718\) aparece al calcular intereses compuestos cada vez más a menudo: \((1+1/n)^n\to e\). Prueba en una hoja de cálculo con \(n=10,\,100,\,10000\). La historia de los logaritmos (Napier, 1614) es la de una herramienta que ahorró años de cálculo a los astrónomos.</p>''',
)
