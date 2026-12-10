from svgs import *
from ._fig import tabla


def figs():
    P = Plot(430, 300, (0, 11), (0, 60), pad=38)
    P.axes(xt=[2, 4, 6, 8, 10], yt=[10, 20, 30, 40, 50], xl='m³', yl='€')
    P.curve(lambda x: 8 + 1.2 * x if x <= 5 else (14 + 2.5 * (x - 5) if x <= 10 else 26.5 + 4 * (x - 10)), 0, 10.8, c=AC)
    P.dot(5, 14, C4, 4, label='5 m³', dx=6, dy=16); P.dot(10, 26.5, C4, 4, label='10 m³', dx=-52, dy=-6)
    P.label(0.4, 55, 'cuota fija 8 € + tramos', MU, 12.5, 'start')
    f1 = P.render('Función a trozos de una tarifa de agua por tramos')
    rows = [('Lineal', 'y = mx + n : recta', AC), ('Cuadrática', 'y = ax² + bx + c : parábola', C2), ('Proporc. inversa', 'y = k/x : hipérbola', C3),
            ('Exponencial', 'y = a·bˣ : crecimiento/decrecimiento', C4), ('Logarítmica', 'y = log x : crece despacio', C5), ('A trozos', 'tramos con fórmulas distintas', C6)]
    f2 = tabla(rows, x2=150, size=13, label='Familias de funciones y su forma')
    return [('Una tarifa por tramos', f1, 'Cada tramo tiene su propio precio: la pendiente cambia en los cambios de tramo.'),
            ('Familias de funciones', f2, 'Reconocer la familia ayuda a elegir el modelo adecuado a unos datos.')]


T = dict(
    n=6, id='funciones', titulo='Funciones elementales e interpolación', bloque='Funciones', saberes=['C4'],
    objetivo='Reconocer, representar e interpretar funciones lineales, cuadráticas, de proporcionalidad inversa, exponenciales, logarítmicas y a trozos en contextos sociales, y estimar valores con interpolación lineal.',
    flash=[
        'Dominio: valores de x permitidos; recorrido: valores de y que se obtienen.',
        r'Parábola \(y=ax^2+bx+c\): vértice en \(x_v=-\frac b{2a}\).',
        r'Exponencial \(y=C_0(1+r)^t\): crecimiento porcentual constante.',
        r'Interpolación lineal entre \((x_1,y_1)\) y \((x_2,y_2)\): \(y=y_1+\frac{y_2-y_1}{x_2-x_1}(x-x_1)\).',
        'Funciones a trozos: tarifas, impuestos por tramos, precios por volumen.',
    ],
    cero=[
        'Una función relaciona dos magnitudes: a cada valor de una le corresponde uno de la otra.',
        'Su gráfica permite ver de un vistazo si crece, si tiene máximos o si se estabiliza.',
        'Interpolar es estimar un valor intermedio entre dos datos conocidos.',
    ],
    fondo=[
        ('Conceptos básicos', r'''<p>Una función asigna a cada \(x\) del <b>dominio</b> un único valor \(y=f(x)\). Se describen sus cortes con los ejes, intervalos de crecimiento y decrecimiento, máximos y mínimos, simetrías y tendencias. En contextos sociales el dominio suele estar limitado: no hay cantidades negativas de producto ni más horas que las del día.</p>'''),
        ('Familias de funciones', r'''<p><b>Lineales</b> \(y=mx+n\): coste de un taxi (bajada de bandera más precio por km). <b>Cuadráticas</b>: ingresos \(I(x)=x(50-x)\) con máximo en el vértice \(x=25\). <b>Proporcionalidad inversa</b> \(y=\frac kx\): tiempo para hacer un trabajo según el número de personas. <b>Exponenciales</b> \(y=C_0(1+r)^t\): poblaciones, capitales, contagios. <b>Logarítmicas</b>: escalas que crecen despacio (decibelios, escala de Richter).</p>'''),
        ('Funciones a trozos', r'''<p>Se definen con fórmulas distintas en cada intervalo. Ejemplo de tarifa de agua (inventada): cuota fija de 8 € más 1,20 €/m³ hasta 5 m³, 2,50 €/m³ de 5 a 10 y 4 €/m³ a partir de 10. El tramo más caro penaliza el consumo excesivo. El IRPF también funciona por tramos: cada parte del sueldo paga su porcentaje.</p>'''),
        ('Interpolación lineal', r'''<p>Si en 2020 una ciudad tenía 214 000 habitantes y en 2024, 218 000, se estima 2022 suponiendo crecimiento lineal: \(214000+\frac{218000-214000}{4}\cdot2=216000\). Estimar fuera del intervalo de datos (<b>extrapolar</b>) es mucho menos fiable.</p>
<div class="box trap"><b>Cuidado</b> En una función a trozos, usa en cada valor la fórmula del tramo que le corresponde.</div>'''),
    ],
    reel='c1-t6-funciones', sim=('transforma', 'Transforma una función', 'Elige una función base y mueve a, h y k en y = a·f(x − h) + k: verás cómo se traslada, estira o refleja la gráfica.'),
    ejemplos=[
        dict(t='Tarifa a trozos', enun='Con la tarifa de agua descrita (8 € fijos, 1,20 €/m³ hasta 5, 2,50 €/m³ de 5 a 10, 4 €/m³ desde 10), ¿cuánto se paga por 12 m³?',
             sol=r'''<p>\(8+5\cdot1{,}2+5\cdot2{,}5+2\cdot4=8+6+12{,}5+8\).</p><p class="sol-ok">34,50 €.</p>'''),
        dict(t='Máximo de ingresos', enun=r'Un cine vende \(x\) entradas a \((12-0{,}02x)\) € cada una. ¿Qué número de entradas maximiza los ingresos?',
             sol=r'''<p>\(I(x)=12x-0{,}02x^2\), parábola hacia abajo. Vértice \(x=-\frac{12}{2\cdot(-0{,}02)}=300\).</p><p class="sol-ok">300 entradas a 6 €: ingresos de 1800 €.</p>'''),
        dict(t='Interpolación', enun='Un producto costaba 40 € en 2021 y 46 € en 2024. Estima su precio en 2023 por interpolación lineal.',
             sol=r'''<p>Pendiente \(\frac{46-40}{3}=2\) €/año. \(40+2\cdot2=44\).</p><p class="sol-ok">Unos 44 €.</p>'''),
    ],
    test=[
        dict(q=r'El vértice de \(y=x^2-6x+5\) está en…', o=[(r'\(x=3\)', True, r'\(-\frac{-6}{2}\).'), (r'\(x=-3\)', False, 'Signo.'), (r'\(x=5\)', False, 'Es una raíz.'), (r'\(x=6\)', False, 'No.')]),
        dict(q='Una población que crece un 3 % anual sigue un modelo…', o=[('exponencial', True, 'Crecimiento porcentual constante.'), ('lineal', False, 'Lineal sería sumar lo mismo.'), ('cuadrático', False, 'No.'), ('logarítmico', False, 'No.')]),
        dict(q=r'El dominio de \(y=\frac{5}{x-2}\) es…', o=[(r'\(\mathbb R\setminus\{2\}\)', True, 'No se divide por 0.'), (r'\(\mathbb R\)', False, 'x = 2 falla.'), (r'\((2,\infty)\)', False, 'También vale x < 2.'), (r'\(\mathbb R\setminus\{5\}\)', False, 'No.')]),
        dict(q='Estimar un valor fuera del rango de datos se llama…', o=[('extrapolar', True, 'Menos fiable.'), ('interpolar', False, 'Interpolar es dentro.'), ('derivar', False, 'No.'), ('redondear', False, 'No.')]),
    ],
    trucos=['Haz una tabla con 3 o 4 valores antes de dibujar.', 'En funciones a trozos, dibuja cada tramo solo en su intervalo.', 'Pregúntate qué familia encaja con el fenómeno.'],
    errores=['Aplicar el precio del último tramo a todo el consumo.', 'Olvidar las restricciones del contexto en el dominio.', 'Extrapolar con demasiada confianza.'],
    videos=[('Sz-D2UGqz1w', 'Funciones elementales de 1.º de Bachillerato', 'Profe Mates en Pijama')],
    mas=r'''<p>El Centro Regional de Estadística de Murcia publica series de población por municipios. Elige uno, dibuja su evolución en una hoja de cálculo y decide si se ajusta mejor a un modelo lineal o exponencial.</p>''',
)
