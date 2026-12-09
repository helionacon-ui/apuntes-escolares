from svgs import *
from ._fig import tabla, caja
import math


def figs():
    W, H = 460, 240
    b = arrow_defs()
    x0, y0, x1, y1 = 40, 200, 440, 20
    b += line(x0, y0, x1, y0, FG, 1.5, None, True) + line(x0, y0, x0, y1, FG, 1.5, None, True)
    b += txt(x1, y0 + 16, 'tiempo', MU, 11, 'end') + txt(x0 + 6, y1 + 4, 'ventas', MU, 11, 'start')
    pts = []
    for i in range(101):
        t = i / 100
        v = math.exp(-((t - .55) / .22) ** 2) * (1 if t > .05 else t / .05)
        pts.append((x0 + 10 + t * 380, y0 - 8 - v * 150))
    b += '<path d="M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + f'" fill="none" stroke="{AC}" stroke-width="3"/>'
    for xs, t, c in [(130, 'Introducción', C3), (215, 'Crecimiento', C6), (305, 'Madurez', AC), (395, 'Declive', C5)]:
        b += txt(xs, y0 + 32, t, c, 11, 'middle', True)
    for xs in (172, 258, 352):
        b += line(xs, y0, xs, 30, LN, 1, '3 3')
    f1 = svg(W, H, b, 'Ciclo de vida del producto')
    rows = [('Producto', 'calidad, marca, envase, gama, servicio', AC), ('Precio', 'coste, competencia, demanda', C4), ('Distribución', 'canales, intermediarios, logística', C6),
            ('Comunicación', 'publicidad, promoción, redes, RR. PP.', C5)]
    f2 = tabla(rows, x2=130, size=12, label='Marketing mix: las cuatro P')
    return [('Ciclo de vida del producto', f1, 'En la introducción hay pérdidas; en la madurez, ventas estables y máxima competencia; en el declive, hay que renovar o retirar.'),
            ('El marketing mix', f2, 'Las cuatro variables se combinan: un precio alto exige un producto y una comunicación coherentes.')]


T = dict(
    n=7, id='marketing', titulo='El marketing y el marketing mix', bloque='Las áreas funcionales', saberes=['C1'],
    objetivo='Explicar la función comercial y el enfoque de marketing, aplicar las variables del marketing mix (producto, precio, distribución, comunicación), interpretar el ciclo de vida del producto y conocer el marketing digital.',
    flash=[
        'Marketing: proceso para conocer las necesidades del cliente y satisfacerlas mejor que la competencia, de forma rentable.',
        'Marketing mix: producto, precio, distribución (place) y comunicación (promotion). Hoy se añaden personas, procesos y evidencias en servicios.',
        'Ciclo de vida: introducción, crecimiento, madurez y declive. Cada fase pide un mix distinto.',
        'Precio: por costes (coste + margen), por competencia o por demanda. Estrategias: descremado, penetración, psicológicos.',
        'Marketing digital: web, redes sociales, posicionamiento en buscadores, marketing de contenidos, analítica.',
    ],
    cero=[
        'Marketing no es solo publicidad: empieza por saber qué quiere el cliente.',
        'Las cuatro P son las palancas que mueve la empresa: qué vende, a cuánto, dónde y cómo lo cuenta.',
        'Los productos nacen, crecen, maduran y mueren, como los seres vivos.',
    ],
    fondo=[
        ('La función comercial', r'''<p>El enfoque ha evolucionado de la <b>producción</b> (vender lo que se fabrica) a las <b>ventas</b> (convencer al cliente) y al <b>marketing</b> (fabricar lo que el cliente necesita). Hoy se habla de <b>marketing social</b> y <b>sostenible</b>, que tiene en cuenta el bienestar de la sociedad, y de <b>marketing relacional</b>, que busca relaciones duraderas con el cliente. El <b>plan de marketing</b> analiza la situación, fija objetivos, define la estrategia (segmento y posicionamiento) y combina el mix.</p>'''),
        ('Producto y ciclo de vida', r'''<p>El <b>producto</b> es todo lo que se ofrece para satisfacer una necesidad: el bien o servicio básico, sus atributos (calidad, diseño, <b>marca</b>, <b>envase</b>, etiqueta) y los servicios añadidos (garantía, instalación). La <b>gama</b> es el conjunto de productos de una empresa. El <b>ciclo de vida</b> tiene cuatro fases: <b>introducción</b> (ventas bajas, costes altos, pérdidas; se informa), <b>crecimiento</b> (las ventas suben rápido, llegan competidores; beneficios), <b>madurez</b> (ventas estables y máximas, mucha competencia; se busca diferenciar y fidelizar) y <b>declive</b> (las ventas caen; se renueva, se reposiciona o se retira).</p>'''),
        ('Precio', r'''<p>El <b>precio</b> es la única variable que genera ingresos. Métodos: basado en el <b>coste</b> (coste unitario + margen), en la <b>competencia</b> (por encima, igual o por debajo) y en la <b>demanda</b> (lo que el cliente está dispuesto a pagar; elasticidad). Estrategias: <b>descremado</b> (precio alto al lanzar un producto innovador y bajada posterior), <b>penetración</b> (precio bajo para ganar cuota rápido), precios <b>psicológicos</b> (9,99 €), precios de <b>paquete</b>, precios <b>dinámicos</b> según la demanda (hoteles, vuelos) y precios diferenciados por segmento (descuento joven).</p>'''),
        ('Distribución y comunicación', r'''<p>La <b>distribución</b> pone el producto a disposición del cliente. El canal puede ser <b>directo</b> (sin intermediarios: venta online propia, tienda de fábrica) o <b>indirecto</b>, corto (un intermediario: minorista) o largo (mayorista y minorista). Estrategias: intensiva (en todas partes), selectiva o exclusiva. La <b>comunicación</b> informa y persuade: <b>publicidad</b> (mensaje pagado en medios), <b>promoción de ventas</b> (descuentos, 2×1, muestras), <b>relaciones públicas</b> (patrocinio, prensa), <b>venta personal</b> y <b>marketing digital</b> (redes sociales, posicionamiento en buscadores, correo, colaboraciones con creadores de contenido). La publicidad está regulada: no puede ser engañosa ni dirigirse de forma abusiva a menores.</p>
<div class="box trap"><b>Cuidado</b> Promoción de ventas (incentivos a corto plazo) no es lo mismo que publicidad.</div>'''),
    ],
    reel='e-t7-marketing', sim=('precio', 'Fija el precio', 'Introduce el coste unitario, el margen y el tipo de IVA: el simulador calcula el precio de venta y compara el margen sobre coste con el margen sobre precio.'),
    ejemplos=[
        dict(t='Precio por coste', enun=r'''<p>Un taller de Lorca fabrica mochilas con un coste unitario de 20 €. Quiere un margen del 40 % sobre el coste. Calcula el precio sin IVA y con IVA del 21 %.</p>''',
             sol=r'''<p>Precio sin IVA = 20 × 1,40 = <b>28 €</b>. Con IVA = 28 × 1,21 = <b>33,88 €</b>. Si el margen del 40 % fuera <b>sobre el precio</b>, sería p = 20 / (1 − 0,40) = 33,33 € sin IVA: no es lo mismo.</p>'''),
        dict(t='Ciclo de vida', enun=r'''<p>Un refresco de una marca murciana lleva veinte años con ventas estables y mucha competencia. ¿En qué fase está y qué le recomiendas?</p>''',
             sol=r'''<p>Está en <b>madurez</b>. Recomendaciones: diferenciar (nuevos sabores, versión sin azúcar), renovar el envase, buscar nuevos usos o mercados (exportación), fidelizar (promociones) y cuidar costes. Si las ventas empezaran a caer de forma continua, entraría en declive.</p>'''),
        dict(t='Mix completo', enun=r'''<p>Diseña el marketing mix de una nueva crema solar mineral fabricada en Cartagena para deportistas de playa.</p>''',
             sol=r'''<p><b>Producto</b>: crema resistente al agua y al sudor, envase reciclado, marca que evoque el Mediterráneo. <b>Precio</b>: algo superior a las marcas blancas (diferenciación), con pack familiar. <b>Distribución</b>: farmacias y tiendas de deporte de la costa, web propia. <b>Comunicación</b>: patrocinio de competiciones de vela y vóley playa, redes sociales con deportistas locales, muestras en eventos. Todo coherente con el segmento elegido.</p>'''),
    ],
    test=[
        dict(q='Lanzar un móvil innovador a precio alto para bajarlo después es…', o=[
            ('Descremado', True, 'Se «desnata» el mercado.'),
            ('Penetración', False, 'Precio bajo al principio.'),
            ('Precio psicológico', False, 'No.'),
            ('Precio de paquete', False, 'No.')]),
        dict(q='En la fase de introducción del ciclo de vida, lo normal es…', o=[
            ('Ventas bajas y pérdidas', True, 'Costes de lanzamiento.'),
            ('Ventas máximas', False, 'Madurez.'),
            ('Ventas en caída', False, 'Declive.'),
            ('Muchos competidores', False, 'Llegan en crecimiento.')]),
        dict(q='Una tienda de fábrica es un canal…', o=[
            ('Directo', True, 'Sin intermediarios.'),
            ('Corto', False, 'Tiene un intermediario.'),
            ('Largo', False, 'Mayorista y minorista.'),
            ('Exclusivo', False, 'Eso es una estrategia.')]),
        dict(q='Un 2×1 es…', o=[
            ('Promoción de ventas', True, 'Incentivo a corto plazo.'),
            ('Publicidad', False, 'Mensaje pagado en medios.'),
            ('Relaciones públicas', False, 'No.'),
            ('Precio de descremado', False, 'No.')]),
    ],
    trucos=['Margen sobre coste: p = c(1 + m). Margen sobre precio: p = c / (1 − m).', 'Para cada fase del ciclo, di qué pasa con ventas, beneficios y competencia.', 'En un mix, cuida la coherencia entre las 4 P y el segmento.'],
    errores=['Confundir publicidad y promoción.', 'Calcular el IVA sobre el coste en lugar de sobre el precio.', 'Decir que el canal corto no tiene intermediarios: tiene uno.'],
    videos=[('Wxsn73DnQwc', 'El marketing mix (las 4 P) explicado con ejemplos', 'Economía con Inma')],
    mas=r'''<p>La <a href="https://www.autocontrol.es/" rel="noopener" target="_blank">Asociación para la Autorregulación de la Comunicación Comercial (Autocontrol)</a> resuelve reclamaciones sobre anuncios. Lee alguna resolución y piensa qué norma se incumplía.</p>''',
)
