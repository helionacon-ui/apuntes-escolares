from svgs import *
from ._fig import tabla

XS = [1, 2, 3, 4, 5, 6, 7, 8]
YS = [52, 55, 61, 63, 68, 70, 76, 79]


def figs():
    n = len(XS); mx = sum(XS) / n; my = sum(YS) / n
    sxy = sum(x * y for x, y in zip(XS, YS)) / n - mx * my; sx2 = sum(x * x for x in XS) / n - mx * mx
    m = sxy / sx2
    P = Plot(420, 290, (0, 9), (45, 85), pad=38)
    P.axes(xt=[1, 2, 3, 4, 5, 6, 7, 8], yt=[50, 60, 70, 80], xl='horas', yl='nota')
    for x, y in zip(XS, YS):
        P.dot(x, y, AC, 5)
    P.curve(lambda x: my + m * (x - mx), 0.5, 8.6, c=C4, w=2.5)
    P.dot(mx, my, C6, 6, label='(x̄, ȳ)', dx=8, dy=16)
    P.label(8.6, 82, f'y = {nf(m, 2)}x + {nf(my - m * mx, 2)}', C4, 13, 'end')
    f1 = P.render('Nube de puntos de horas de estudio y nota, con su recta de regresión')
    rows = [('Covarianza', 'sxy = Σxy/n − x̄·ȳ', AC), ('Correlación', 'r = sxy / (sx·sy),  −1 ≤ r ≤ 1', C2), ('Regresión y sobre x', 'y − ȳ = (sxy/sx²)(x − x̄)', C3),
            ('Regresión x sobre y', 'x − x̄ = (sxy/sy²)(y − ȳ)', C4), ('Fiabilidad', '|r| cerca de 1 y dentro del rango de datos', C6)]
    f2 = tabla(rows, x2=160, size=13, label='Fórmulas de estadística bidimensional')
    return [('Nube de puntos y regresión', f1, 'La recta de regresión pasa siempre por el centro de gravedad (x̄, ȳ).'),
            ('Fórmulas', f2, 'La covarianza da el signo de la relación; r, su fuerza.')]


T = dict(
    n=12, id='bidimensional', titulo='Estadística bidimensional', bloque='Estadística', saberes=['E1', 'E2'],
    objetivo='Organizar datos de dos variables, interpretar la nube de puntos, calcular covarianza y coeficiente de correlación, obtener las rectas de regresión y hacer predicciones valorando su fiabilidad.',
    flash=[
        r'Covarianza \(s_{xy}=\frac{\sum x_iy_i}{n}-\bar x\bar y\): signo de la relación.',
        r'Correlación \(r=\frac{s_{xy}}{s_xs_y}\in[-1,1]\): \(|r|\) cerca de 1, relación lineal fuerte.',
        r'Recta de \(y\) sobre \(x\): \(y-\bar y=\frac{s_{xy}}{s_x^2}(x-\bar x)\).',
        'Predecir solo dentro del rango de los datos y con |r| alto.',
        'Correlación no implica causalidad.',
    ],
    cero=[
        'A veces se miden dos cosas a la vez de cada individuo: horas de estudio y nota, altura y peso…',
        'Al dibujar cada pareja como un punto aparece una nube que muestra si las variables van juntas.',
        'Si los puntos se agrupan en torno a una recta, esa recta sirve para predecir.',
    ],
    fondo=[
        ('Variables bidimensionales', r'''<p>Una variable bidimensional \((X,Y)\) recoge dos características de cada individuo. Los datos se organizan en una tabla de pares o en una <b>tabla de doble entrada</b> con frecuencias. La <b>nube de puntos</b> (diagrama de dispersión) muestra el tipo de relación: lineal creciente, decreciente, no lineal o ninguna.</p>'''),
        ('Covarianza y correlación', r'''<p>La <b>covarianza</b> \(s_{xy}\) es positiva si las variables tienden a crecer juntas y negativa si una crece cuando la otra baja. Depende de las unidades, así que para medir la fuerza se usa el <b>coeficiente de correlación de Pearson</b> \(r=\frac{s_{xy}}{s_xs_y}\), sin unidades y entre −1 y 1. \(r=\pm1\): todos los puntos en una recta; \(r\approx0\): sin relación lineal. Como orientación, \(|r|>0{,}8\) indica una relación fuerte.</p>'''),
        ('Rectas de regresión', r'''<p>La recta de regresión de \(y\) sobre \(x\) es la que mejor se ajusta a la nube minimizando los cuadrados de las distancias verticales (mínimos cuadrados): \(y-\bar y=\frac{s_{xy}}{s_x^2}(x-\bar x)\). Pasa por \((\bar x,\bar y)\). Para estimar \(x\) a partir de \(y\) se usa la otra recta, la de \(x\) sobre \(y\). Las dos se cortan en \((\bar x,\bar y)\) y coinciden solo si \(|r|=1\).</p>'''),
        ('Predicciones y sentido crítico', r'''<p>Una predicción es fiable si \(|r|\) es alto y el valor está dentro del rango de los datos (interpolación). Fuera del rango (extrapolación) el modelo puede fallar. Y, sobre todo, <b>correlación no es causalidad</b>: las ventas de helados y los golpes de calor en La Manga crecen juntos en verano, pero uno no causa el otro; los dos dependen de la temperatura. Las hojas de cálculo calculan \(r\) y la recta con las funciones COEF.DE.CORREL y PENDIENTE.</p>
<div class="box trap"><b>Cuidado</b> En la recta de \(y\) sobre \(x\) se divide entre \(s_x^2\) (varianza de \(x\)), no entre \(s_x\).</div>'''),
    ],
    reel='m1-t12-regresion', sim=('regresion', 'Nube de puntos y recta de regresión', 'Mueve los puntos de la nube: verás cómo cambian la covarianza, el coeficiente de correlación y la recta de regresión.'),
    ejemplos=[
        dict(t='Correlación', enun=r'Con los datos \(x\): 1, 2, 3, 4, 5 e \(y\): 2, 4, 5, 4, 5, calcula \(s_{xy}\) y \(r\).',
             sol=r'''<p>\(\bar x=3\), \(\bar y=4\). \(\sum xy=2+8+15+16+25=66\Rightarrow s_{xy}=\frac{66}5-12=1{,}2\).</p><p>\(s_x^2=\frac{55}5-9=2\); \(s_y^2=\frac{86}5-16=1{,}2\). \(r=\frac{1{,}2}{\sqrt2\cdot\sqrt{1{,}2}}\approx0{,}775\).</p><p class="sol-ok">\(s_{xy}=1{,}2\); \(r\approx0{,}77\): correlación positiva moderada.</p>'''),
        dict(t='Recta y predicción', enun=r'Con los mismos datos, halla la recta de \(y\) sobre \(x\) y estima \(y\) para \(x=3{,}5\).',
             sol=r'''<p>\(m=\frac{1{,}2}{2}=0{,}6\). \(y-4=0{,}6(x-3)\Rightarrow y=0{,}6x+2{,}2\).</p><p class="sol-ok">\(y(3{,}5)=4{,}3\). Es una interpolación, pero con \(r\approx0{,}77\) la fiabilidad es moderada.</p>'''),
        dict(t='Interpretar', enun='En un estudio, r = −0,92 entre la distancia a la que vive un alumno del instituto y los minutos libres por la tarde. ¿Qué significa?',
             sol=r'''<p>Correlación lineal <b>negativa y fuerte</b>: a más distancia, menos tiempo libre. Puede haber causa (más tiempo de transporte), pero la correlación por sí sola no lo demuestra.</p>'''),
    ],
    test=[
        dict(q=r'\(r=-0{,}05\) indica…', o=[('casi ninguna relación lineal', True, 'r cerca de 0.'), ('relación negativa fuerte', False, 'Sería cerca de −1.'), ('relación perfecta', False, 'No.'), ('que hay un error', False, 'No.')]),
        dict(q='La recta de regresión siempre pasa por…', o=[(r'\((\bar x,\bar y)\)', True, 'El centro de gravedad.'), ('el origen', False, 'No.'), ('el primer dato', False, 'No.'), ('el punto más alto', False, 'No.')]),
        dict(q='Si sxy < 0, la pendiente de la recta de y sobre x es…', o=[('negativa', True, r'\(m=s_{xy}/s_x^2\).'), ('positiva', False, 'No.'), ('cero', False, 'No.'), ('indefinida', False, 'No.')]),
        dict(q='Predecir muy lejos del rango de los datos…', o=[('es poco fiable', True, 'Extrapolación.'), ('es más fiable', False, 'Al contrario.'), ('es igual de fiable', False, 'No.'), ('es imposible', False, 'Se puede, con cuidado.')]),
    ],
    trucos=['Organiza una tabla con columnas x, y, x², y², xy.', 'Comprueba que |r| ≤ 1: si no, hay un error de cálculo.', 'Dibuja la nube antes de calcular.'],
    errores=['Dividir entre sx en lugar de sx² en la pendiente.', 'Usar la recta de y sobre x para estimar x.', 'Confundir correlación con causalidad.'],
    videos=[('mj3Y4i1z9tM', 'Estadística bidimensional: coeficiente de Pearson y recta de regresión', 'Mates en pijama')],
    mas=r'''<p>Descarga datos abiertos del Centro Regional de Estadística de Murcia (por ejemplo, temperatura y consumo eléctrico por meses) y calcula su correlación con una hoja de cálculo. Busca también ejemplos de «correlaciones espurias»: variables que coinciden por casualidad.</p>''',
)
