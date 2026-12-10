from svgs import *
from ._fig import tabla


def figs():
    P = Plot(420, 260, (-4, 6), (-3, 9), 34)
    P.axes([-4, -2, 2, 4, 6], [-2, 2, 4, 6, 8])
    P.curve(lambda x: 1.5 * x, -2, 6, AC)
    P.curve(lambda x: -x + 4, -4, 6, C4)
    P.curve(lambda x: 0.5 * x + 1, -4, 6, C6)
    P.label(4.6, 8.2, 'y = 1,5x', AC)
    P.label(-3.2, 6.8, 'y = −x + 4', C4)
    P.label(4.8, 2.4, 'y = 0,5x + 1', C6)
    f1 = P.render('Rectas: pendiente y ordenada')
    rows = [('Función', 'a cada x le corresponde un único y', AC), ('Formas', 'enunciado, tabla, gráfica y expresión', C2), ('Lineal', 'y = mx: pasa por el origen (proporcional)', C3),
            ('Afín', 'y = mx + n: corta al eje Y en n', C4), ('Pendiente m', 'cuánto sube y al avanzar 1 en x', C5), ('Creciente', 'm > 0; decreciente si m < 0; constante si m = 0', C6)]
    f2 = tabla(rows, x2=120, size=12.5, label='Funciones y rectas')
    return [('Tres rectas', f1, 'Cuanto mayor es |m|, más inclinada es la recta.'),
            ('Vocabulario', f2, 'Una función se puede dar de cuatro formas distintas que cuentan lo mismo.')]


T = dict(
    n=7, id='funciones', titulo='Funciones y rectas', bloque='Funciones', saberes=['D3', 'D4'],
    objetivo='Reconocer funciones dadas por enunciados, tablas, gráficas o expresiones, interpretar sus características y representar e interpretar funciones lineales y afines, calculando su pendiente y su ordenada en el origen.',
    flash=[
        'Función: relación en la que cada x tiene un único valor de y.',
        'Variable independiente (x) y dependiente (y).',
        'Lineal: y = mx (proporcionalidad directa).',
        'Afín: y = mx + n; n es la ordenada en el origen.',
        r'Pendiente: \(m=\frac{y_2-y_1}{x_2-x_1}\).',
    ],
    cero=[
        'El precio de la gasolina depende de los litros: es una función.',
        'Una gráfica cuenta una historia: lee lo que pasa en cada tramo.',
        'Las rectas son las funciones más sencillas.',
    ],
    fondo=[
        ('Qué es una función', r'''<p>Una <b>función</b> relaciona dos magnitudes de forma que a cada valor de la variable independiente \(x\) le corresponde <b>un único</b> valor de la dependiente \(y\). Se puede expresar con un enunciado, una tabla, una gráfica o una fórmula. En una gráfica se lee si la función <b>crece</b> o <b>decrece</b>, dónde tiene <b>máximos</b> y <b>mínimos</b> y dónde corta a los ejes. Por ejemplo, la temperatura de un día de julio en Murcia crece por la mañana, alcanza un máximo por la tarde y decrece por la noche.</p>'''),
        ('Lineal y afín', r'''<p>La <b>función lineal</b> \(y=mx\) representa una proporcionalidad directa: su gráfica es una recta que pasa por el origen. La <b>afín</b> \(y=mx+n\) es una recta que corta al eje \(Y\) en \((0,n)\). Ejemplo: un taxi cobra 3 € de bajada de bandera y 1,20 € por km: \(y=1,2x+3\). Para dibujar una recta basta con dos puntos: haz una tabla con \(x=0\) y \(x=1\) (o valores cómodos).</p>'''),
        ('La pendiente', r'''<p>La <b>pendiente</b> \(m\) indica cuánto cambia \(y\) cuando \(x\) aumenta 1. Con dos puntos \((1,5)\) y \((4,11)\): \(m=\frac{11-5}{4-1}=2\), y como \(5=2\cdot1+n\), \(n=3\): la recta es \(y=2x+3\). Si \(m>0\) la recta crece, si \(m<0\) decrece y si \(m=0\) es horizontal. Rectas con la misma pendiente son <b>paralelas</b>.</p>
<div class="box trap"><b>Cuidado</b> Una circunferencia no es la gráfica de una función: a un mismo x le corresponden dos valores de y.</div>'''),
    ],
    reel='m1-t7-funciones', sim=('recta', 'Juega con la recta', 'Mueve m y n y observa cómo cambia la recta y = mx + n: su inclinación, su corte con los ejes y si crece o decrece.'),
    ejemplos=[
        dict(t='Tabla', enun='Una academia cobra 20 € de matrícula y 35 € al mes. Escribe la función, haz una tabla para 0, 1, 2 y 3 meses e indica qué tipo de función es.',
             sol=r'<p>\(y=35x+20\): 20, 55, 90, 125 €.</p><p class="sol-ok">Afín, creciente, con pendiente 35 y ordenada 20.</p>'),
        dict(t='Pendiente', enun=r'Halla la recta que pasa por \((2,1)\) y \((5,-5)\).',
             sol=r'<p>\(m=\frac{-5-1}{5-2}=-2\); \(1=-2\cdot2+n\Rightarrow n=5\).</p><p class="sol-ok">\(y=-2x+5\), decreciente.</p>'),
        dict(t='Leer gráficas', enun='Un ciclista sale de Murcia hacia Alhama, para 20 minutos a descansar y vuelve. ¿Cómo será la gráfica distancia–tiempo?',
             sol='<p>Tres tramos.</p><p class="sol-ok">Creciente mientras va, horizontal en la parada y decreciente al volver hasta distancia 0.</p>'),
    ],
    test=[
        dict(q=r'En \(y=-3x+2\), la pendiente es…', o=[
            ('−3', True, 'El coeficiente de x.'),
            ('2', False, 'Es la ordenada en el origen.'),
            ('3', False, 'Atención al signo.'),
            ('−2', False, 'No.')]),
        dict(q='Una función lineal (y = mx) siempre pasa por…', o=[
            ('el origen (0, 0)', True, 'Porque n = 0.'),
            ('(1, 1)', False, 'No siempre.'),
            ('(0, 1)', False, 'No.'),
            ('ningún punto fijo', False, 'Pasa por el origen.')]),
        dict(q=r'La recta \(y=4\) es…', o=[
            ('horizontal (pendiente 0)', True, 'y no cambia.'),
            ('vertical', False, 'Esa sería x = 4.'),
            ('creciente', False, 'No.'),
            ('decreciente', False, 'No.')]),
        dict(q='Dos rectas son paralelas si tienen…', o=[
            ('la misma pendiente', True, 'Igual inclinación.'),
            ('la misma ordenada', False, 'Se cortan en el eje Y.'),
            ('pendientes opuestas', False, 'No.'),
            ('ningún punto', False, 'Eso es consecuencia, no criterio.')]),
    ],
    trucos=['m: cuánto subes por cada paso a la derecha.', 'n: dónde cortas al eje Y.', 'Dos puntos bastan para dibujar una recta.'],
    errores=['Confundir pendiente y ordenada.', 'Calcular la pendiente con x arriba e y abajo.', 'Unir con una recta puntos de una función que no es lineal.'],
    videos=[('gXWNIX9zsow', 'Funciones: la función afín (2.º y 3.º ESO)', 'Aprueba mates con Encarna')],
    mas=r'''<p>Busca las tarifas de dos compañías de taxi o de alquiler de bicis eléctricas en tu ciudad, escribe sus funciones y dibújalas. ¿A partir de qué distancia conviene una u otra?</p>''',
)
