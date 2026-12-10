from svgs import *
from ._fig import tabla


def curvas():
    P = Plot(400, 270, (0, 16), (0, 40), 40)
    P.axes([4, 8, 12, 16], [10, 20, 30, 40], 'q', '€ por unidad')
    cme = lambda q: 100 / q + 10 - q + .1 * q * q
    cmg = lambda q: 10 - 2 * q + .3 * q * q
    cvme = lambda q: 10 - q + .1 * q * q
    P.curve(cme, 3.2, 16, AC, 3)
    P.curve(cmg, .5, 13.8, C4, 3)
    P.curve(cvme, .5, 16, C2, 2, dash='6 4')
    P.label(15.6, cme(15.6) + 3, 'CMe', AC, 13, 'end', True)
    P.label(13.4, 38, 'CMg', C4, 13, 'end', True)
    P.label(15.8, cvme(15.8) - 3, 'CVMe', C2, 12, 'end', True)
    return P.render('Curvas de costes')


def figs():
    rows = [('Coste fijo (CF)', 'no depende de q: alquiler, seguros, amortización', AC), ('Coste variable (CV)', 'crece con q: materias primas, energía', C2),
            ('Coste total', 'CT = CF + CV', C3), ('Coste medio', 'CMe = CT / q', C5), ('Coste marginal', 'CMg = lo que cuesta una unidad más', C4),
            ('Beneficio', 'B = IT − CT = p · q − CT', C6), ('Productividad', 'producción / cantidad de factor', MU)]
    return [('Costes y producción', tabla(rows, x2=160, size=12, label='Costes de la empresa'), 'El coste medio baja al principio porque el coste fijo se reparte entre más unidades.'),
            ('Curvas de costes', curvas(), 'El coste marginal corta al coste medio en su mínimo: mientras la unidad extra cuesta menos que la media, la media baja.')]


T = dict(
    n=3, id='produccion', titulo='La producción: factores, productividad y costes', bloque='La realidad económica', saberes=['B1'],
    objetivo='Describir la función de producción, calcular la productividad, distinguir costes fijos y variables, medios y marginales, y obtener el beneficio y el umbral de rentabilidad de una empresa sencilla.',
    flash=[
        'Factores: tierra (recursos naturales), trabajo, capital (máquinas, edificios) y capacidad empresarial.',
        'Productividad del trabajo = producción / horas (o trabajadores).',
        'Rendimientos decrecientes: con un factor fijo, cada trabajador extra aporta cada vez menos.',
        'CT = CF + CV; CMe = CT / q; CMg = ΔCT / Δq.',
        'Umbral de rentabilidad: q* = CF / (p − CVu).',
    ],
    cero=[
        'Producir es transformar recursos en bienes y servicios que alguien quiere.',
        'Para producir, las empresas pagan: unas cosas siempre (alquiler) y otras según cuánto producen (materiales).',
        'Una empresa gana dinero cuando lo que ingresa supera a lo que le cuesta.',
    ],
    fondo=[
        ('Producción y productividad', r'''<p>La <b>función de producción</b> relaciona las cantidades de factores con la producción máxima que se obtiene. A corto plazo algún factor es fijo (la nave, las máquinas); si se añaden trabajadores, al principio la producción crece mucho, pero llega un momento en que cada uno aporta menos (se estorban, no hay más máquinas): es la <b>ley de los rendimientos decrecientes</b>. La <b>productividad</b> mide la eficiencia: producción por hora de trabajo, por trabajador o por euro invertido. Mejora con formación, tecnología, organización e inversión, y es la base de los salarios altos y del crecimiento a largo plazo.</p>'''),
        ('Costes', r'''<p>Los <b>costes fijos</b> no cambian con la cantidad producida (alquiler, seguros, amortización de la maquinaria) y se pagan aunque no se produzca nada. Los <b>costes variables</b> crecen con la producción (materias primas, envases, energía de las máquinas). El <b>coste medio</b> (CMe = CT / q) es lo que cuesta, de media, cada unidad; el <b>coste marginal</b> es lo que cuesta producir una unidad más. El coste medio suele tener forma de U: baja al repartir los costes fijos y sube cuando aparecen los rendimientos decrecientes. A largo plazo todos los factores son variables y aparecen las <b>economías de escala</b>: producir mucho abarata cada unidad.</p>'''),
        ('Ingresos y beneficio', r'''<p>El <b>ingreso total</b> es precio por cantidad: IT = p · q. El <b>beneficio</b> es B = IT − CT. El <b>umbral de rentabilidad</b> (o punto muerto) es la cantidad a partir de la cual la empresa empieza a ganar: q* = CF / (p − CVu), donde CVu es el coste variable por unidad y (p − CVu) el <b>margen de contribución</b> de cada unidad. Una empresa de manipulado de lechugas del Campo de Cartagena, por ejemplo, tiene costes fijos altos (naves frigoríficas, líneas de envasado) y necesita volumen para cubrirlos.</p>
<div class="box trap"><b>Cuidado</b> El umbral se calcula con el coste variable <b>por unidad</b>, no con el coste variable total.</div>'''),
        ('La empresa y sus decisiones', r'''<p>Una empresa decide qué producir, con qué tecnología (más intensiva en trabajo o en capital) y cuánto. Si compara alternativas, debe tener en cuenta los costes de oportunidad, no solo los gastos contables. A corto plazo puede interesar seguir produciendo aunque haya pérdidas si los ingresos cubren al menos los costes variables, porque los fijos se pagan de todas formas; a largo plazo, si no hay beneficio, la empresa acaba cerrando o cambiando de actividad.</p>'''),
    ],
    reel='eco1-t3-produccion', sim=('costes', 'Costes, ingresos y umbral', 'Ajusta los costes fijos, el coste variable unitario y el precio: mira dónde se cruzan ingresos y costes y cuánto se gana con cada cantidad.'),
    ejemplos=[
        dict(t='Productividad', enun=r'''<p>Un taller fabrica 1200 piezas al mes con 4 trabajadores a 160 h cada uno. Tras comprar una máquina, fabrica 1500 con los mismos trabajadores. ¿Cuánto ha mejorado la productividad por hora?</p>''',
             sol=r'''<p>Horas: 4 · 160 = 640. Antes: 1200 / 640 = 1,875 piezas/h. Después: 1500 / 640 = 2,34 piezas/h. Mejora: (2,34 − 1,875) / 1,875 = <b>25 %</b>.</p>'''),
        dict(t='Umbral de rentabilidad', enun=r'''<p>Una heladería artesanal tiene 3000 € de costes fijos al mes; cada helado cuesta 0,80 € de ingredientes y envase y se vende a 2,80 €. ¿Cuántos helados debe vender al mes para no perder?</p>''',
             sol=r'''<p>q* = 3000 / (2,80 − 0,80) = <b>1500 helados</b>. Con 2000 helados: B = 2000 · 2 − 3000 = <b>1000 €</b>.</p>'''),
        dict(t='Coste medio y marginal', enun=r'''<p>Con CF = 100 €, producir 4 unidades cuesta CT = 140 € y producir 5 unidades, CT = 150 €. Calcula el coste medio con 5 y el marginal de la quinta.</p>''',
             sol=r'''<p>CMe(5) = 150 / 5 = <b>30 €</b>. CMg = 150 − 140 = <b>10 €</b>. Como el marginal (10) es menor que el medio, producir más aún hace bajar el coste medio.</p>'''),
    ],
    test=[
        dict(q='¿Cuál es un coste fijo?', o=[
            ('El alquiler del local', True, 'Se paga produzca lo que produzca.'),
            ('La harina de una panadería', False, 'Variable.'),
            ('La electricidad de las máquinas', False, 'Variable en buena parte.'),
            ('Los envases', False, 'Variable.')]),
        dict(q='CF = 2000 €, p = 15 €, CVu = 5 €. El umbral de rentabilidad es…', o=[
            ('200 unidades', True, '2000 / 10.'),
            ('133 unidades', False, 'Has usado p sin restar CVu.'),
            ('400 unidades', False, 'Has usado CVu solo.'),
            ('100 unidades', False, 'No.')]),
        dict(q='La ley de los rendimientos decrecientes dice que…', o=[
            ('Con un factor fijo, cada unidad extra de otro factor aporta cada vez menos', True, 'A corto plazo.'),
            ('Los costes siempre bajan', False, 'No.'),
            ('Producir más siempre da más beneficio', False, 'No.'),
            ('La productividad siempre sube', False, 'No.')]),
        dict(q='El coste marginal es…', o=[
            ('El coste de producir una unidad más', True, 'ΔCT / Δq.'),
            ('El coste total entre las unidades', False, 'Eso es el medio.'),
            ('El coste fijo', False, 'No.'),
            ('El precio de venta', False, 'No.')]),
    ],
    trucos=['En el umbral, divide el coste fijo entre lo que deja cada unidad (p − CVu).', 'Si CMg < CMe, la media baja; si CMg > CMe, sube.', 'Productividad: siempre «producción entre factor».'],
    errores=['Usar el coste variable total en lugar del unitario en el umbral.', 'Confundir producción con productividad.', 'Pensar que los costes fijos desaparecen si no se produce.'],
    videos=[('ebGR8HaYowo', 'Coste medio, marginal, fijo y variable paso a paso', 'SubeLaMedia')],
    mas=r'''<p>Imagina un pequeño negocio para el verano (un puesto de limonada, clases particulares, reparación de bicis). Haz una lista de costes fijos y variables, fija un precio y calcula tu umbral de rentabilidad. ¿Es realista llegar a él?</p>''',
)
