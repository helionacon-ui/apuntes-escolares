from svgs import *
from ._fig import tabla, caja


def figs():
    W, H = 460, 270
    b = arrow_defs()
    x0, y0 = 50, 230
    sx, sy = 380 / 20000, 200 / 60000
    X = lambda q: x0 + q * sx
    Y = lambda e: y0 - e * sy
    b += line(x0, y0, x0 + 395, y0, FG, 1.5, None, True) + line(x0, y0, x0, 18, FG, 1.5, None, True)
    b += txt(x0 + 395, y0 + 16, 'Q (helados)', MU, 11, 'end') + txt(x0 + 4, 14, '€', MU, 11, 'start')
    b += line(X(0), Y(18000), X(20000), Y(18000), C3, 2, '5 4') + txt(X(20000), Y(18000) - 6, 'CF', C3, 11, 'end', True)
    b += line(X(0), Y(18000), X(20000), Y(18000 + 1.2 * 20000), C4, 2.5) + txt(X(20000) - 2, Y(42000) + 28, 'CT = CF + cv·Q', C4, 11, 'end', True)
    b += line(X(0), Y(0), X(20000), Y(60000), AC, 2.5) + txt(X(18500), Y(55500) - 8, 'IT = p·Q', AC, 11, 'end', True)
    b += f'<circle cx="{X(10000):.1f}" cy="{Y(30000):.1f}" r="5" fill="{C5}"/>' + line(X(10000), Y(30000), X(10000), y0, C5, 1, '3 3')
    b += txt(X(10000), y0 + 16, 'Q* = 10 000', C5, 11, 'middle', True) + txt(X(10000) - 8, Y(30000) - 10, 'punto muerto', C5, 11, 'end', True)
    b += txt(X(19800), Y(49000), 'beneficio', C6, 11, 'end') + txt(X(7300), Y(22300), 'pérdida', C5, 10, 'middle')
    b += txt(x0 - 4, Y(18000) + 4, '18 000', MU, 10, 'end') + txt(x0 - 4, Y(30000) + 4, '30 000', MU, 10, 'end')
    f1 = svg(W, H, b, 'Gráfico del umbral de rentabilidad')
    rows = [('Productividad', 'producción / cantidad de un factor', AC), ('Prod. global', 'valor producción / coste factores', C4), ('Eficiencia técnica', 'no se puede producir lo mismo con menos', C6),
            ('Eficiencia económica', 'la opción de menor coste', C3), ('Coste medio', 'CT / Q', C5)]
    f2 = tabla(rows, x2=150, size=12, label='Conceptos de producción')
    return [('El umbral de rentabilidad', f1, 'Con CF = 18 000 €, p = 3 € y cv = 1,20 €, la empresa empieza a ganar dinero a partir de 10 000 helados.'),
            ('Conceptos clave de producción', f2, 'La productividad mide la eficiencia de un factor; la global, de todos a la vez en euros.')]


T = dict(
    n=9, id='produccion', titulo='Producción: productividad, costes y umbral de rentabilidad', bloque='Las áreas funcionales', saberes=['C3'],
    objetivo='Calcular productividades y su variación, clasificar los costes, calcular el umbral de rentabilidad y el beneficio, decidir entre producir o comprar y explicar la gestión de inventarios.',
    flash=[
        'Productividad de un factor = producción / cantidad de factor (ej.: unidades por hora). Tasa de variación = (P₁ − P₀) / P₀ × 100.',
        'Productividad global = valor de la producción / coste de los factores (∑ p·Q / ∑ precio·factor).',
        'Costes fijos (no dependen de Q) y variables (dependen de Q). CT = CF + cv·Q. Coste medio = CT / Q.',
        'Umbral de rentabilidad o punto muerto: Q* = CF / (p − cv). Beneficio = (p − cv)·Q − CF.',
        'Producir o comprar: comprar si Q < CF / (precio de compra − cv); producir si Q es mayor.',
    ],
    cero=[
        'Producir es transformar recursos en algo que vale más.',
        'Algunos costes se pagan aunque no vendas nada (alquiler): son fijos. Otros crecen con cada unidad (materia prima): son variables.',
        'El punto muerto es cuántas unidades tienes que vender para no perder dinero.',
    ],
    fondo=[
        ('La función de producción', r'''<p>La <b>producción</b> transforma factores (trabajo, capital, materias primas) en bienes y servicios con más valor. Los sistemas productivos pueden ser por <b>proyecto</b>, por <b>lotes</b>, en <b>serie</b> o en <b>continuo</b>. La <b>eficiencia técnica</b> consiste en no desperdiciar factores; la <b>económica</b>, en elegir entre las técnicamente eficientes la de menor coste. La <b>productividad</b> de un factor es la producción obtenida por unidad de ese factor; la del trabajo se mide en unidades por trabajador o por hora. La <b>productividad global</b> compara el valor de la producción con el coste de todos los factores. Mejora con tecnología, formación, organización y motivación; es clave para la competitividad y los salarios.</p>'''),
        ('Costes', r'''<p>Los <b>costes fijos</b> (CF) no dependen de la cantidad producida a corto plazo: alquiler, seguros, amortización de máquinas, sueldos fijos. Los <b>variables</b> (CV) aumentan con la producción: materias primas, energía de las máquinas, comisiones. <b>CT = CF + CV</b>; si el coste variable por unidad es constante, <b>CV = cv·Q</b>. El <b>coste medio</b> o unitario es CT / Q y baja al aumentar Q porque los fijos se reparten entre más unidades (economías de escala). También se distinguen costes <b>directos</b> e <b>indirectos</b> según se asignen o no a un producto concreto.</p>'''),
        ('Umbral de rentabilidad', r'''<p>El <b>umbral de rentabilidad</b> o <b>punto muerto</b> es la cantidad para la que los ingresos igualan a los costes y el beneficio es cero: p·Q = CF + cv·Q, de donde <b>Q* = CF / (p − cv)</b>. La diferencia <b>p − cv</b> es el <b>margen de contribución</b> unitario: lo que aporta cada unidad a cubrir los costes fijos. Por encima de Q* hay beneficio; por debajo, pérdidas. Se puede expresar en euros: ventas en el umbral = p·Q*. La misma lógica sirve para la decisión de <b>producir o comprar</b>: si fabricar cuesta CF + cv·Q y comprar cuesta pc·Q, la cantidad de indiferencia es Q = CF / (pc − cv).</p>'''),
        ('Inventarios y calidad', r'''<p>Los <b>inventarios</b> (existencias de materias primas, productos en curso y terminados) evitan roturas de stock pero tienen costes de almacenamiento y de capital. Se gestiona el <b>stock de seguridad</b> y el <b>punto de pedido</b>; el modelo de Wilson calcula el tamaño óptimo del pedido, y el <b>just in time</b> intenta reducir el inventario al mínimo. La <b>calidad total</b> y la mejora continua buscan eliminar defectos y despilfarros. La sostenibilidad pide además reducir residuos, energía y agua en todo el proceso.</p>
<div class="box trap"><b>Cuidado</b> La productividad del trabajo se mide en unidades físicas por hora o por trabajador; la global, en euros. No mezcles.</div>'''),
    ],
    reel='e-t9-produccion', sim=('umbral', 'Umbral de rentabilidad', 'Mueve los costes fijos, el precio y el coste variable unitario: el simulador dibuja ingresos y costes, calcula el punto muerto y el beneficio para la cantidad que elijas.'),
    ejemplos=[
        dict(t='Punto muerto', enun=r'''<p>Una heladería de Cartagena tiene unos costes fijos de 18 000 € al año. Vende cada helado a 3 € y su coste variable es 1,20 €. Calcula el umbral de rentabilidad y el beneficio si vende 14 000 helados.</p>''',
             sol=r'''<p>Q* = CF / (p − cv) = 18 000 / (3 − 1,20) = 18 000 / 1,80 = <b>10 000 helados</b> (30 000 € de ventas). Beneficio con 14 000: (3 − 1,20) × 14 000 − 18 000 = 25 200 − 18 000 = <b>7 200 €</b>.</p>'''),
        dict(t='Productividad', enun=r'''<p>Una conservera de la Vega del Segura produjo 52 800 latas con 6 trabajadores, 8 horas al día durante 220 días. Al año siguiente, con 7 trabajadores y la misma jornada, produjo 67 760 latas. Calcula la productividad por hora de cada año y su variación.</p>''',
             sol=r'''<p>Año 1: horas = 6 × 8 × 220 = 10 560; P₀ = 52 800 / 10 560 = <b>5 latas/hora</b>. Año 2: horas = 7 × 8 × 220 = 12 320; P₁ = 67 760 / 12 320 = <b>5,5 latas/hora</b>. Variación = (5,5 − 5) / 5 × 100 = <b>+10 %</b>. Cada hora de trabajo rinde un 10 % más.</p>'''),
        dict(t='Producir o comprar', enun=r'''<p>Una empresa puede fabricar una pieza con 6 000 € de costes fijos y 4 € de coste variable, o comprarla a 7 €. ¿A partir de cuántas piezas conviene fabricar? ¿Qué haría si necesita 1 500?</p>''',
             sol=r'''<p>Indiferencia: 6 000 + 4Q = 7Q → Q = 6 000 / 3 = <b>2 000 piezas</b>. Por encima de 2 000 conviene fabricar; por debajo, comprar. Con 1 500: fabricar cuesta 6 000 + 6 000 = 12 000 €; comprar, 10 500 €. Le conviene <b>comprar</b>.</p>'''),
    ],
    test=[
        dict(q='El punto muerto se calcula como…', o=[
            ('CF / (p − cv)', True, 'Margen de contribución.'),
            ('CF / p', False, 'Faltan los variables.'),
            ('(p − cv) / CF', False, 'Al revés.'),
            ('CT / Q', False, 'Coste medio.')]),
        dict(q='El alquiler de la nave es un coste…', o=[
            ('Fijo', True, 'No depende de Q.'),
            ('Variable', False, 'No.'),
            ('Directo siempre', False, 'Depende.'),
            ('Marginal', False, 'No.')]),
        dict(q='Si la productividad pasa de 20 a 25 unidades por hora, varía un…', o=[
            ('25 %', True, '(25 − 20) / 20.'),
            ('20 %', False, 'Sería dividir entre 25.'),
            ('5 %', False, 'Es la diferencia absoluta.'),
            ('125 %', False, 'No.')]),
        dict(q='Si la empresa vende por debajo del punto muerto…', o=[
            ('Tiene pérdidas', True, 'Los ingresos no cubren los costes.'),
            ('Tiene beneficios', False, 'Por encima.'),
            ('Su beneficio es cero', False, 'Solo justo en Q*.'),
            ('No tiene costes fijos', False, 'No.')]),
    ],
    trucos=['Beneficio = (p − cv)·Q − CF: vale para cualquier Q.', 'Variación porcentual: (nuevo − viejo) / viejo × 100.', 'En «producir o comprar», compara las dos funciones de coste.'],
    errores=['Dividir CF entre el precio sin restar el coste variable.', 'Calcular la productividad por trabajador cuando piden por hora.', 'Dar el punto muerto con decimales: si salen, redondea hacia arriba en unidades.'],
    videos=[('3qqa_ZIYsvY', 'El punto muerto en Empresa y Diseño de Modelos de Negocio', 'Escuela PCE'), ('UXTmsRoPTQw', 'Productividad global (PAU)', 'Economicus David Pérez Fernández')],
    mas=r'''<p>El <a href="https://www.ine.es/" rel="noopener" target="_blank">INE</a> publica la productividad por hora trabajada en la Contabilidad Nacional. Compara su evolución con la de los salarios y piensa por qué suelen ir relacionadas.</p>''',
)
