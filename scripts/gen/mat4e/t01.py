from svgs import *
from ._fig import tabla


def figs():
    b = ''
    rows = [('ℕ naturales', '0, 1, 2, 3…', C6), ('ℤ enteros', '…, −2, −1, 0, 1, 2…', C3), ('ℚ racionales', 'fracciones: 3/4, −0,5, 0,333…', AC),
            ('𝕀 irracionales', 'decimales infinitos no periódicos: √2, π', C4), ('ℝ reales', 'racionales e irracionales juntos', C5)]
    f1 = tabla(rows, x2=150, size=13, label='Conjuntos numéricos')
    P = Plot(440, 120, (-4, 5), (-1, 1), pad=24)
    P.seg(-4, 0, 5, 0, MU, 1.5)
    for k in range(-4, 6):
        P.seg(k, -.12, k, .12, MU, 1); P.label(k, -.55, str(k), MU, 12)
    P.seg(-1, 0, 3, 0, AC, 6)
    P.raw(f'<circle cx="{P.X(-1)}" cy="{P.Y(0)}" r="6" fill="{AC}"/>')
    P.hole(3, 0, AC, 6)
    P.label(1, .6, '[−1, 3)  ⇔  −1 ≤ x < 3', AC, 14, bold=True)
    f2 = P.render('Intervalo semiabierto de −1 a 3')
    return [('Conjuntos de números', f1, 'Cada conjunto contiene al anterior: ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ. Los irracionales completan la recta.'),
            ('Un intervalo en la recta', f2, 'Punto relleno: el extremo entra (corchete). Punto hueco: no entra (paréntesis).')]


T = dict(
    n=1, id='reales', titulo='Números reales', bloque='Números', saberes=['A1'],
    objetivo='Distinguir números racionales e irracionales, representarlos en la recta, usar intervalos, aproximar con el error adecuado y manejar la notación científica.',
    flash=[
        'Racional: se puede escribir como fracción; su decimal es exacto o periódico.',
        r'Irracional: decimal infinito no periódico, como \(\sqrt2\), \(\pi\) o \(\sqrt5\).',
        r'Intervalo \([a,b)\): \(a\le x<b\). Corchete incluye, paréntesis excluye; con \(\infty\), siempre paréntesis.',
        'Error absoluto = |valor real − aproximación|; error relativo = error absoluto / valor real.',
        r'Notación científica: \(a\cdot10^n\) con \(1\le|a|<10\).',
    ],
    cero=[
        'Las fracciones no llenan la recta: hay puntos, como √2, que no son ninguna fracción.',
        'Juntando racionales e irracionales tenemos los números reales: a cada punto de la recta le corresponde uno.',
        'Un intervalo es un trozo de recta: todos los números entre dos extremos.',
    ],
    fondo=[
        ('Racionales e irracionales', r'''<p>Un número es <b>racional</b> si se puede escribir como \(\frac pq\) con \(p,q\) enteros y \(q\ne0\). Su expresión decimal es <b>exacta</b> (0,75) o <b>periódica</b> (0,333… o 1,2454545…). Cualquier periódico se pasa a fracción: si \(x=0,\overline{36}\), entonces \(100x=36,\overline{36}\) y restando \(99x=36\), \(x=\frac{36}{99}=\frac4{11}\).</p><p>Un número es <b>irracional</b> si su decimal es infinito y no periódico. Son irracionales las raíces no exactas (\(\sqrt2\), \(\sqrt[3]{5}\)), \(\pi\) o el número \(e\). La diagonal de un cuadrado de lado 1 mide \(\sqrt2\): los griegos ya sabían que no es una fracción.</p>'''),
        ('La recta real e intervalos', r'''<p>Los números reales \(\mathbb R\) ocupan toda la recta. Un <b>intervalo</b> es el conjunto de los números entre dos extremos:</p><ul><li>\((a,b)\): abierto, \(a<x<b\).</li><li>\([a,b]\): cerrado, \(a\le x\le b\).</li><li>\([a,b)\) o \((a,b]\): semiabiertos.</li><li>\((a,+\infty)\), \((-\infty,b]\)…: semirrectas.</li></ul><p>El <b>valor absoluto</b> \(|x|\) es la distancia de \(x\) al 0. Así, \(|x|<3\) es el intervalo \((-3,3)\) y \(|x-2|\le1\) es \([1,3]\): números a distancia como mucho 1 del 2.</p>'''),
        ('Aproximaciones y errores', r'''<p>Para trabajar con irracionales usamos aproximaciones. <b>Truncar</b> es cortar las cifras; <b>redondear</b> es mirar la siguiente cifra: si es 5 o más, se sube. \(\pi\approx3,1416\) redondeando a diezmilésimas y \(3,1415\) truncando.</p><p>El <b>error absoluto</b> es \(|x-\tilde x|\) y el <b>error relativo</b> es \(\frac{|x-\tilde x|}{|x|}\), que se suele dar en %. Equivocarse en 1 m al medir el Mar Menor (unos 135 km² de superficie) no es grave; equivocarse en 1 m al medir una mesa sí: el relativo lo deja claro.</p>'''),
        ('Notación científica', r'''<p>Un número está en notación científica si se escribe \(a\cdot10^n\) con \(1\le|a|<10\) y \(n\) entero. La distancia de la Tierra al Sol es unos \(1,5\cdot10^8\) km; el diámetro de un glóbulo rojo, unos \(7\cdot10^{-6}\) m. Para multiplicar, se multiplican las mantisas y se suman los exponentes: \((3\cdot10^5)(4\cdot10^{-2})=12\cdot10^3=1,2\cdot10^4\). Para sumar hay que igualar primero los exponentes.</p>
<div class="box trap"><b>Cuidado</b> \(12\cdot10^3\) no está en notación científica: la mantisa debe estar entre 1 y 10.</div>'''),
    ],
    reel='m4-t1-reales', sim=('intervalo', 'Intervalos en la recta', 'Elige los extremos y el tipo de intervalo, y comprueba si un número pertenece a él.'),
    ejemplos=[
        dict(t='Periódico a fracción', enun=r'Expresa \(2,1\overline{6}\) como fracción.',
             sol=r'''<p>\(x=2,1666…\). \(100x=216,66…\) y \(10x=21,66…\). Restando: \(90x=195\).</p><p class="sol-ok">\(x=\frac{195}{90}=\frac{13}{6}\).</p>'''),
        dict(t='Intervalos', enun=r'Escribe como intervalo los números que cumplen \(|x+1|\le4\).',
             sol=r'''<p>Distancia al −1 como mucho 4: \(-4\le x+1\le4\), es decir \(-5\le x\le3\).</p><p class="sol-ok">\([-5,3]\).</p>'''),
        dict(t='Errores', enun=r'En una carrera popular por Cartagena, un reloj marca 10,2 km y la distancia real es 10 km. Calcula los errores.',
             sol=r'''<p>Error absoluto: \(|10-10,2|=0,2\) km. Error relativo: \(\frac{0,2}{10}=0,02\).</p><p class="sol-ok">0,2 km y un 2 %.</p>'''),
    ],
    test=[
        dict(q='¿Cuál de estos números es irracional?', o=[
            (r'\(\sqrt{12}\)', True, r'12 no es cuadrado perfecto: \(\sqrt{12}=2\sqrt3\).'),
            (r'\(\sqrt{16}\)', False, 'Es 4.'),
            ('0,121212…', False, 'Es periódico: racional.'),
            (r'\(\frac{22}{7}\)', False, 'Es una fracción, aunque se parezca a π.')]),
        dict(q=r'El intervalo \((-2,5]\) corresponde a…', o=[
            (r'\(-2<x\le5\)', True, 'Paréntesis: excluye; corchete: incluye.'),
            (r'\(-2\le x<5\)', False, 'Al revés.'),
            (r'\(-2\le x\le5\)', False, 'El −2 no entra.'),
            (r'\(x>5\)', False, 'No.')]),
        dict(q=r'\(0,00045\) en notación científica es…', o=[
            (r'\(4,5\cdot10^{-4}\)', True, 'La coma se mueve 4 lugares a la derecha.'),
            (r'\(45\cdot10^{-5}\)', False, 'La mantisa debe estar entre 1 y 10.'),
            (r'\(4,5\cdot10^{4}\)', False, 'Es un número pequeño: exponente negativo.'),
            (r'\(4,5\cdot10^{-3}\)', False, 'Cuenta otra vez los lugares.')]),
        dict(q=r'Redondeando \(\sqrt2=1,41421…\) a centésimas se obtiene…', o=[
            ('1,41', True, 'La siguiente cifra es 4 < 5.'),
            ('1,42', False, 'La cifra siguiente no llega a 5.'),
            ('1,4', False, 'Eso son décimas.'),
            ('1,414', False, 'Eso son milésimas.')]),
    ],
    trucos=['Dibuja siempre el intervalo en la recta: los extremos se ven enseguida.', 'Para un periódico, multiplica por potencias de 10 que pongan el periodo justo detrás de la coma y resta.', 'El error relativo permite comparar precisiones de medidas muy distintas.'],
    errores=[r'Poner corchete junto a \(\infty\).', 'Pensar que todo decimal infinito es irracional (los periódicos son racionales).', r'Dejar la mantisa fuera de \([1,10)\).'],
    videos=[('cplP827VMSg', 'Clasificación de los números reales', 'Matemáticas con Daniel')],
    mas=r'''<p>Hay «más» irracionales que racionales: si eliges un punto de la recta al azar, la probabilidad de que sea racional es 0. Busca «argumento diagonal de Cantor» para ver cómo se demuestra que hay infinitos de distinto tamaño.</p>''',
)
