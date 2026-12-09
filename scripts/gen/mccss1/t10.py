from svgs import *
from ._fig import tabla

XS = [2, 4, 6, 8, 10]
YS = [3, 5, 6, 9, 10]


def figs():
    P = Plot(420, 290, (0, 12), (0, 12), pad=36)
    P.axes(xt=[2, 4, 6, 8, 10], yt=[2, 4, 6, 8, 10], xl='horas', yl='nota')
    for x, y in zip(XS, YS):
        P.dot(x, y, AC, 5)
    P.curve(lambda x: 0.9 * x + 1.2, 0.5, 11.5, c=C4, w=2.5)
    P.dot(6, 6.6, C6, 6, label='(6; 6,6)', dx=8, dy=16)
    P.label(11.5, 11.4, 'y = 0,9x + 1,2', C4, 13, 'end')
    f1 = P.render('Horas de estudio semanales y nota, con la recta de regresión')
    rows = [('r ≈ 1', 'correlación positiva fuerte', C6), ('r ≈ −1', 'correlación negativa fuerte', C4), ('r ≈ 0', 'sin relación lineal', MU),
            ('0,5 < |r| < 0,8', 'correlación moderada', C3), ('|r| > 0,8', 'predicciones fiables (dentro del rango)', AC)]
    f2 = tabla(rows, x2=150, size=13, label='Interpretación del coeficiente de correlación')
    return [('Nube de puntos', f1, 'La recta de regresión resume la tendencia y pasa por el punto medio (x̄, ȳ).'),
            ('Interpretar r', f2, 'El signo de r da el sentido de la relación; su valor absoluto, la fuerza.')]


T = dict(
    n=10, id='bidimensional', titulo='Estadística bidimensional', bloque='Estadística', saberes=['D2'],
    objetivo='Representar datos de dos variables en una nube de puntos, calcular covarianza y coeficiente de correlación, obtener la recta de regresión y hacer predicciones valorando su fiabilidad.',
    flash=[
        r'\(s_{xy}=\frac{\sum x_iy_i}{n}-\bar x\bar y\).',
        r'\(r=\frac{s_{xy}}{s_xs_y}\in[-1,1]\).',
        r'Regresión de \(y\) sobre \(x\): \(y-\bar y=\frac{s_{xy}}{s_x^2}(x-\bar x)\).',
        'Para predecir x a partir de y, usa la recta de x sobre y.',
        'Correlación no es causalidad.',
    ],
    cero=[
        'A veces dos variables van juntas: más horas de estudio, mejores notas.',
        'Dibujar cada individuo como un punto (x, y) da una nube que muestra la relación.',
        'La recta que mejor se ajusta a la nube sirve para hacer estimaciones.',
    ],
    fondo=[
        ('Nube de puntos y correlación', r'''<p>En una nube de puntos se ve si la relación es <b>positiva</b> (suben juntas), <b>negativa</b> (una sube y la otra baja) o inexistente, y si es fuerte (puntos muy alineados) o débil (muy dispersos). La <b>covarianza</b> \(s_{xy}\) da el signo, pero depende de las unidades; el <b>coeficiente de Pearson</b> \(r=\frac{s_{xy}}{s_xs_y}\) no tiene unidades y está entre −1 y 1.</p>'''),
        ('Recta de regresión', r'''<p>Es la recta que minimiza la suma de los cuadrados de las distancias verticales de los puntos a ella. La de \(y\) sobre \(x\) tiene pendiente \(\frac{s_{xy}}{s_x^2}\) y pasa por \((\bar x,\bar y)\). Con los datos de horas de estudio (2, 4, 6, 8, 10) y notas (3, 5, 6, 9, 10): \(\bar x=6\), \(\bar y=6{,}6\), \(s_{xy}=7{,}2\), \(s_x^2=8\), pendiente 0,9; recta \(y=0{,}9x+1{,}2\).</p>'''),
        ('Predicciones', r'''<p>Con \(r\approx0{,}99\), predecir la nota de quien estudia 7 h (\(0{,}9\cdot7+1{,}2=7{,}5\)) es razonable. Predecir para 20 h (\(19{,}2\)) no tiene sentido: está fuera del rango y además la nota máxima es 10. Cuanto más cerca de 1 está \(|r|\) y más dentro del rango, más fiable.</p>'''),
        ('Sentido crítico', r'''<p>Que dos variables estén correlacionadas no significa que una cause la otra: puede haber una tercera variable (en verano suben la venta de helados y los incendios por el calor) o ser casualidad. Los titulares que dicen «X provoca Y» a partir de una correlación deben leerse con cuidado.</p>
<div class="box trap"><b>Cuidado</b> La pendiente se divide entre la <b>varianza</b> \(s_x^2\), no entre la desviación \(s_x\).</div>'''),
    ],
    reel='c1-t10-regresion', sim=('regresion', 'Nube de puntos y recta de regresión', 'Mueve los puntos: verás cómo cambian la covarianza, la correlación y la recta de regresión.'),
    ejemplos=[
        dict(t='Correlación', enun='Horas de estudio x: 2, 4, 6, 8, 10; nota y: 3, 5, 6, 9, 10. Calcula la covarianza y r.',
             sol=r'''<p>\(\bar x=6\), \(\bar y=6{,}6\). \(\sum xy=6+20+36+72+100=234\Rightarrow s_{xy}=46{,}8-39{,}6=7{,}2\).</p><p>\(s_x^2=8\), \(s_y^2=50{,}2-43{,}56=6{,}64\). \(r=\frac{7{,}2}{\sqrt{8}\sqrt{6{,}64}}\approx0{,}988\).</p><p class="sol-ok">Correlación positiva muy fuerte.</p>'''),
        dict(t='Recta y predicción', enun='Con esos datos, halla la recta de regresión de y sobre x y estima la nota con 7 horas.',
             sol=r'''<p>Pendiente \(\frac{7{,}2}{8}=0{,}9\). \(y-6{,}6=0{,}9(x-6)\Rightarrow y=0{,}9x+1{,}2\).</p><p class="sol-ok">\(y(7)=7{,}5\). Fiable: r ≈ 0,99 y 7 está dentro del rango.</p>'''),
        dict(t='Interpretar', enun='Un estudio encuentra r = 0,85 entre el número de bibliotecas de una ciudad y su número de delitos. ¿Las bibliotecas causan delitos?',
             sol=r'''<p>No: las dos variables dependen del tamaño de la ciudad (variable oculta). Más habitantes, más de todo.</p>'''),
    ],
    test=[
        dict(q='r = 0,95 indica…', o=[('correlación positiva fuerte', True, 'Cerca de 1.'), ('correlación negativa', False, 'Es positivo.'), ('independencia', False, 'No.'), ('causalidad', False, 'Nunca por sí solo.')]),
        dict(q='La recta de regresión de y sobre x pasa siempre por…', o=[(r'\((\bar x,\bar y)\)', True, 'El centro de gravedad.'), ('(0, 0)', False, 'No.'), ('el primer punto', False, 'No.'), ('(x̄, 0)', False, 'No.')]),
        dict(q='La pendiente de la recta de y sobre x es…', o=[(r'\(s_{xy}/s_x^2\)', True, 'Covarianza entre varianza de x.'), (r'\(s_{xy}/s_x\)', False, 'Falta el cuadrado.'), (r'\(r\)', False, 'Solo si las desviaciones son iguales.'), (r'\(s_x/s_y\)', False, 'No.')]),
        dict(q='Predecir con r = 0,3…', o=[('es poco fiable', True, 'Correlación débil.'), ('es muy fiable', False, 'No.'), ('es imposible', False, 'Se puede, con poca fiabilidad.'), ('da siempre 0', False, 'No.')]),
    ],
    trucos=['Tabla con columnas x, y, x², y², xy.', 'Comprueba que |r| ≤ 1.', 'Dibuja la nube antes de calcular.'],
    errores=['Dividir entre sx en lugar de sx².', 'Predecir fuera del rango.', 'Confundir correlación y causalidad.'],
    videos=[('mj3Y4i1z9tM', 'Estadística bidimensional: coeficiente de Pearson y recta de regresión', 'Mates en pijama')],
    mas=r'''<p>Las hojas de cálculo dibujan la nube y añaden la «línea de tendencia» con su ecuación y R² (que es r²). Recoge datos de tu clase (por ejemplo, horas de sueño y nota) y calcula su correlación.</p>''',
)
