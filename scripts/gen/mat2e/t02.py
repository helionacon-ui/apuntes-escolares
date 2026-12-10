from svgs import *
from ._fig import tabla


def figs():
    w, b = 440, ''
    for k in range(4):
        x = 20 + k * 100
        b += f'<rect x="{x}" y="20" width="90" height="40" fill="{AC if k < 3 else "none"}" opacity="{.35 if k < 3 else 1}" stroke="{FG}" stroke-width="1.5"/>'
    b += txt(220, 84, '3/4 de la tarta: 3 partes de 4 iguales', FG, 13)
    for k in range(8):
        x = 20 + k * 50
        b += f'<rect x="{x}" y="100" width="45" height="40" fill="{C2 if k < 6 else "none"}" opacity="{.35 if k < 6 else 1}" stroke="{FG}" stroke-width="1.5"/>'
    b += txt(220, 164, '6/8 = 3/4: fracciones equivalentes', FG, 13)
    f1 = svg(w, 176, b, 'Fracciones equivalentes')
    rows = [('Exacto', '0,375 = 375/1000 = 3/8', AC), ('Periódico puro', '0,333… = 3/9 = 1/3', C2), ('Periódico mixto', '0,1666… = (16 − 1)/90 = 1/6', C3),
            ('Irracional', '√2 = 1,41421… (no es fracción)', C4), ('Regla', 'denominador: un 9 por cifra periódica y un 0 por anteperiódica', MU)]
    f2 = tabla(rows, x2=150, size=12.5, label='Decimales y fracción generatriz')
    return [('Qué es una fracción', f1, 'Multiplicar o dividir numerador y denominador por el mismo número no cambia el valor.'),
            ('Del decimal a la fracción', f2, 'Todo decimal exacto o periódico es un número racional: se puede escribir como fracción.')]


T = dict(
    n=2, id='racionales', titulo='Números racionales', bloque='Números', saberes=['A1'],
    objetivo='Operar con fracciones respetando la jerarquía de operaciones, pasar de fracción a decimal y de decimal a fracción, y distinguir los números racionales de los irracionales.',
    flash=[
        r'Equivalentes: \(\frac ab=\frac cd \iff a\cdot d=b\cdot c\). Simplificar: dividir entre el m.c.d.',
        r'Sumar: común denominador (m.c.m.). Multiplicar: en línea. Dividir: en cruz.',
        'Jerarquía: paréntesis, potencias y raíces, multiplicaciones y divisiones, sumas y restas.',
        r'Generatriz: \(0,\overline{6}=\frac69=\frac23\); \(0,1\overline{6}=\frac{16-1}{90}=\frac16\).',
        'Racionales: exactos y periódicos. Irracionales: infinitas cifras sin periodo (π, √2).',
    ],
    cero=[
        'Una fracción reparte una unidad en partes iguales: 3/4 son 3 partes de 4.',
        'El numerador cuenta las partes que tomas; el denominador, en cuántas se divide.',
        'Al dividir el numerador entre el denominador obtienes su expresión decimal.',
    ],
    fondo=[
        ('Operar con fracciones', r'''<p>Para <b>sumar o restar</b>, se reducen a común denominador: \(\frac23+\frac14=\frac8{12}+\frac3{12}=\frac{11}{12}\). Para <b>multiplicar</b>: \(\frac23\cdot\frac45=\frac8{15}\). Para <b>dividir</b>, se multiplica en cruz: \(\frac23:\frac45=\frac{10}{12}=\frac56\). Simplifica siempre el resultado y respeta la jerarquía: \(\frac12+\frac13\cdot\frac34=\frac12+\frac14=\frac34\).</p>'''),
        ('Fracción de una cantidad', r'''<p>Para calcular \(\frac35\) de 40 €: \(40:5\cdot3=24\) €. Al revés, si \(\frac35\) de un depósito son 24 L, el depósito entero tiene \(24:3\cdot5=40\) L. En los problemas de «fracción de lo que queda», calcula lo que queda antes de aplicar la segunda fracción.</p>'''),
        ('Decimales y generatriz', r'''<p>Un decimal <b>exacto</b> se escribe sobre una potencia de 10: \(2,35=\frac{235}{100}=\frac{47}{20}\). Uno <b>periódico puro</b>: \(0,\overline{27}=\frac{27}{99}=\frac3{11}\). Uno <b>periódico mixto</b>: \(1,2\overline3=\frac{123-12}{90}=\frac{111}{90}=\frac{37}{30}\). Los decimales infinitos <b>no periódicos</b> son irracionales: \(\pi\), \(\sqrt2\), \(\sqrt5\).</p>
<div class="box trap"><b>Cuidado</b> \(\frac{2+3}{2}\) no es \(3\): no se puede tachar un sumando.</div>'''),
    ],
    reel='m2-t2-racionales', sim=('fraccion', 'Fracciones en la tarta', 'Cambia numerador y denominador: verás la fracción dibujada, su expresión simplificada y su decimal (exacto o periódico).'),
    ejemplos=[
        dict(t='Operación combinada', enun=r'Calcula \(\frac23-\frac12\cdot\left(1-\frac13\right)\).',
             sol=r'''<p>Paréntesis: \(\frac23\). Producto: \(\frac12\cdot\frac23=\frac13\). Resta: \(\frac23-\frac13\).</p><p class="sol-ok">\(\frac13\).</p>'''),
        dict(t='Problema', enun=r'En un viaje de Murcia a Cartagena (unos 50 km), un autobús ha recorrido \(\frac35\) del trayecto. ¿Cuántos km faltan?',
             sol=r'''<p>Falta \(\frac25\): \(50:5\cdot2\).</p><p class="sol-ok">Faltan 20 km.</p>'''),
        dict(t='Generatriz', enun=r'Escribe como fracción \(2,\overline{4}\) y \(0,3\overline{5}\).',
             sol=r'''<p>\(\frac{24-2}{9}=\frac{22}9\); \(\frac{35-3}{90}=\frac{32}{90}=\frac{16}{45}\).</p><p class="sol-ok">\(\frac{22}9\) y \(\frac{16}{45}\).</p>'''),
    ],
    test=[
        dict(q=r'\(\frac34+\frac16\) es…', o=[
            (r'\(\frac{11}{12}\)', True, r'\(\frac9{12}+\frac2{12}\).'),
            (r'\(\frac4{10}\)', False, 'No se suman numeradores y denominadores.'),
            (r'\(\frac{4}{12}\)', False, 'Revisa la reducción a común denominador.'),
            (r'\(\frac{18}{24}\)', False, 'Eso es solo 3/4 ampliada.')]),
        dict(q=r'\(\frac25:\frac43\) es…', o=[
            (r'\(\frac3{10}\)', True, r'\(\frac{2\cdot3}{5\cdot4}=\frac6{20}\).'),
            (r'\(\frac8{15}\)', False, 'Eso es el producto.'),
            (r'\(\frac{10}{6}\)', False, 'Se ha invertido la primera fracción.'),
            (r'\(\frac{6}{9}\)', False, 'No.')]),
        dict(q='¿Cuál es irracional?', o=[
            (r'\(\sqrt7\)', True, '7 no es cuadrado perfecto: infinitas cifras sin periodo.'),
            (r'\(0,\overline{3}\)', False, 'Es 1/3.'),
            (r'\(\sqrt{49}\)', False, 'Es 7.'),
            ('2,25', False, 'Es 9/4.')]),
        dict(q=r'La generatriz de \(0,\overline{18}\) es…', o=[
            (r'\(\frac2{11}\)', True, r'\(\frac{18}{99}=\frac2{11}\).'),
            (r'\(\frac{18}{100}\)', False, 'Eso es 0,18 exacto.'),
            (r'\(\frac{18}{90}\)', False, 'Es periódico puro: 99.'),
            (r'\(\frac9{50}\)', False, 'Es 0,18 exacto.')]),
    ],
    trucos=['Simplifica antes de multiplicar: cruza factores comunes.', 'Para comparar fracciones, pásalas a decimal o a común denominador.', 'Un 9 por cada cifra del periodo, un 0 por cada cifra del anteperiodo.'],
    errores=[r'Sumar numeradores y denominadores: \(\frac12+\frac13\neq\frac25\).', 'Saltarse la jerarquía de operaciones.', 'Decir que 0,999… es menor que 1: es igual a 1.'],
    videos=[('Dy6r4DCZJUI', 'Fracciones: tipos y números racionales (1.º ESO)', 'cesar bengoechea')],
    mas=r'''<p>Demuestra que \(0,\overline9=1\) con la regla de la generatriz y también razonando: ¿qué número cabría entre los dos?</p>''',
)
