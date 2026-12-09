from svgs import *
from ._fig import tabla


def figs():
    P = Plot(420, 240, (0, 100), (0, 2000), pad=44)
    P.axes(xt=[20, 40, 60, 80, 100], yt=[500, 1000, 1500, 2000], xl='unidades vendidas', yl='€')
    P.curve(lambda q: 600 + 6 * q, 0, 100, C4)
    P.curve(lambda q: 18 * q, 0, 100, C6)
    P.dot(50, 900, AC, 6, label='umbral: 50 uds.', dx=10, dy=14)
    P.label(98, 980, 'costes totales', C4, 12, 'end', True)
    P.label(80, 1700, 'ingresos', C6, 12, 'end', True)
    f1 = P.render('Umbral de rentabilidad con costes fijos de 600 euros, coste variable de 6 euros y precio de 18 euros')
    rows = [('Propia', 'ahorros de los socios', C6), ('Familia y amigos', 'préstamos o aportaciones', C3), ('Préstamo bancario', 'devolver con intereses', C4),
            ('Subvenciones', 'ayudas públicas a jóvenes emprendedores', AC), ('Micromecenazgo', 'muchas pequeñas aportaciones', C2)]
    f2 = tabla(rows, x2=140, size=12.5, label='Fuentes de financiación')
    return [('Umbral de rentabilidad', f1, 'A partir de 50 unidades, cada venta deja beneficio.'),
            ('Financiación', f2, 'Combinar fuentes reduce el riesgo.')]


T = dict(
    n=11, id='plan-economico', titulo='El plan económico del proyecto', bloque='El proyecto emprendedor', saberes=['D2'],
    objetivo='Distinguir costes fijos y variables, calcular el beneficio y el umbral de rentabilidad, fijar precios, y comparar fuentes de financiación y acciones de marketing para un proyecto emprendedor.',
    flash=[
        'Costes fijos (no dependen de lo vendido) y variables (por unidad).',
        'Beneficio = ingresos − costes totales.',
        'Umbral de rentabilidad = costes fijos / (precio − coste variable unitario).',
        'Financiación propia y ajena: ahorros, préstamos, subvenciones, micromecenazgo.',
        'Marketing: producto, precio, distribución y comunicación.',
    ],
    cero=[
        'Para saber si un proyecto funciona hay que hacer números.',
        'Hay que vender suficiente para cubrir todos los costes.',
        'El dinero para empezar puede venir de varios sitios.',
    ],
    fondo=[
        ('Costes e ingresos', r'''<p>Los <b>costes fijos</b> se pagan vendas o no (alquiler, seguro, web); los <b>variables</b> dependen de la cantidad (materiales por unidad). Los <b>ingresos</b> son precio por cantidad vendida. El <b>beneficio</b> es la diferencia entre ingresos y costes.</p>'''),
        ('El umbral de rentabilidad', r'''<p>Es la cantidad que hay que vender para no ganar ni perder: Q* = CF / (P − CVu). Por ejemplo, unas camisetas estampadas con 600 € de costes fijos, 6 € de coste por camiseta y precio de 18 €: Q* = 600 / 12 = 50 camisetas. El precio debe cubrir los costes, pero también tener en cuenta a la competencia y lo que el cliente está dispuesto a pagar.</p>'''),
        ('Financiación y marketing', r'''<p>La financiación puede ser <b>propia</b> (ahorros de los socios) o <b>ajena</b> (préstamos, que hay que devolver con intereses). También hay subvenciones públicas y el <b>micromecenazgo</b>. El <b>marketing mix</b> decide el producto, el precio, la distribución (dónde se vende) y la comunicación (cómo se da a conocer), siempre con mensajes honestos.</p>
<div class="box trap"><b>Cuidado</b> Vender mucho no garantiza beneficio si el precio no cubre el coste variable.</div>'''),
    ],
    reel='ee4-t11-plan', sim=('costes', 'Costes, ingresos y umbral', 'Ajusta los costes fijos, el coste variable unitario y el precio: mira dónde se cruzan ingresos y costes y cuánto se gana con cada cantidad.'),
    ejemplos=[
        dict(t='Umbral', enun='Una pastelería escolar tiene 120 € de costes fijos, cada magdalena cuesta 0,40 € y se vende a 1 €. ¿Umbral?',
             sol='<p>Q* = 120 / (1 − 0,40) = 200 magdalenas.</p><p class="sol-ok">200 unidades.</p>'),
        dict(t='Beneficio', enun='Con los datos anteriores, ¿qué beneficio dan 300 magdalenas?',
             sol='<p>Ingresos 300 €; costes 120 + 120 = 240 €; beneficio 60 €.</p><p class="sol-ok">60 €.</p>'),
        dict(t='Clasificar', enun='Clasifica en fijo o variable: alquiler del local, harina, seguro, cajas de envío.',
             sol='<p>Fijos: alquiler y seguro. Variables: harina y cajas.</p><p class="sol-ok">Depende de si cambia con lo vendido.</p>'),
    ],
    test=[
        dict(q='Un coste fijo es…', o=[
            ('el alquiler del local', True, 'No depende de las ventas.'),
            ('la materia prima', False, 'Variable.'),
            ('el envío de cada pedido', False, 'Variable.'),
            ('la comisión por venta', False, 'Variable.')]),
        dict(q='En el umbral de rentabilidad, el beneficio es…', o=[
            ('cero', True, 'Ni se gana ni se pierde.'),
            ('máximo', False, 'No.'),
            ('negativo', False, 'Eso es por debajo.'),
            ('igual a los costes fijos', False, 'No.')]),
        dict(q='Un préstamo bancario es financiación…', o=[
            ('ajena', True, 'Hay que devolverla.'),
            ('propia', False, 'No es de los socios.'),
            ('gratuita', False, 'Tiene intereses.'),
            ('una subvención', False, 'No.')]),
        dict(q='El micromecenazgo consiste en…', o=[
            ('reunir muchas aportaciones pequeñas', True, 'A menudo por internet.'),
            ('pedir un gran préstamo', False, 'No.'),
            ('vender acciones en bolsa', False, 'No.'),
            ('no pagar impuestos', False, 'No.')]),
    ],
    trucos=['Q* = CF / margen unitario.', 'Margen unitario = precio − coste variable.', 'Fijo: ¿lo pago aunque no venda nada?'],
    errores=['Olvidar los costes fijos al fijar el precio.', 'Confundir ingresos con beneficio.', 'No prever cómo devolver un préstamo.'],
    videos=[('vS-RcP6dkmg', 'Umbral de rentabilidad (punto muerto) paso a paso con gráfica', 'ecogaray')],
    mas=r'''<p>Plantea una pequeña venta solidaria en tu instituto: calcula costes, precio y umbral, y decide cómo darla a conocer.</p>''',
)
