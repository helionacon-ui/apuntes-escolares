from svgs import *
from ._fig import tabla


def equilibrio():
    P = Plot(400, 280, (0, 100), (0, 55), 40)
    P.axes([20, 40, 60, 80], [10, 20, 30, 40, 50], 'cantidad', 'precio')
    P.curve(lambda q: 50 - q / 2, 0, 100, AC, 3)
    P.curve(lambda q: 10 + q / 2, 0, 90, C4, 3)
    P.curve(lambda q: 60 - q / 2, 20, 100, AC, 2, dash='6 4')
    P.seg(0, 30, 40, 30, MU, 1, '4 3').seg(40, 0, 40, 30, MU, 1, '4 3')
    P.dot(40, 30, C6, 6, 'E (40, 30)', 6, 16)
    P.dot(50, 35, C6, 5, 'E′', 6, -8)
    P.label(96, 4, 'D', AC, 14, 'end', True).label(88, 50, 'O', C4, 14, 'end', True).label(98, 15, 'D′', AC, 13, 'end', True)
    return P.render('Equilibrio de mercado')


def figs():
    rows = [('Demanda ↑', 'sube la renta, sube un sustitutivo', AC), ('', 'baja un complementario, moda a favor', AC),
            ('Oferta ↑', 'mejor tecnología, factores más baratos', C4), ('', 'más empresas, buen clima, subvenciones', C4),
            ('Precio del bien', 'movimiento a lo largo de la curva', MU)]
    return [('Oferta, demanda y equilibrio', equilibrio(), 'D: p = 50 − q/2; O: p = 10 + q/2. Si la demanda sube a D′ (p = 60 − q/2), el nuevo equilibrio E′ tiene más cantidad y precio más alto.'),
            ('Qué desplaza las curvas', tabla(rows, x2=170, size=11.5, label='Desplazamientos de oferta y demanda'), 'Un cambio en el precio del propio bien no desplaza la curva: mueve el punto sobre ella.')]


T = dict(
    n=4, id='mercado', titulo='El mercado: oferta, demanda y equilibrio', bloque='La realidad económica', saberes=['B2'],
    objetivo='Construir las curvas de demanda y oferta, distinguir movimientos a lo largo de la curva de desplazamientos, calcular el equilibrio y analizar qué ocurre con excesos de oferta o demanda y con precios máximos y mínimos.',
    flash=[
        'Ley de la demanda: si sube el precio, baja la cantidad demandada. Ley de la oferta: si sube el precio, sube la cantidad ofrecida.',
        'Equilibrio: cantidad demandada = cantidad ofrecida.',
        'Precio por encima del equilibrio → exceso de oferta; por debajo → exceso de demanda.',
        'Desplazan la demanda: renta, precios de sustitutivos y complementarios, gustos, expectativas, población.',
        'Desplazan la oferta: costes, tecnología, número de empresas, clima, impuestos y subvenciones.',
    ],
    cero=[
        'Un mercado es cualquier lugar, físico o digital, donde compradores y vendedores se ponen de acuerdo.',
        'Los compradores quieren más cuando algo es barato; los vendedores ofrecen más cuando está caro.',
        'El precio se ajusta hasta que lo que unos quieren comprar coincide con lo que otros quieren vender.',
    ],
    fondo=[
        ('La demanda', r'''<p>La <b>demanda</b> es la cantidad de un bien que los consumidores quieren y pueden comprar a cada precio. Por la <b>ley de la demanda</b>, cuando sube el precio baja la cantidad demandada (la curva tiene pendiente negativa). Otros factores <b>desplazan</b> toda la curva: la <b>renta</b> (si sube, se demanda más de los bienes normales y menos de los inferiores), el precio de los bienes <b>sustitutivos</b> (si sube el aceite de girasol, aumenta la demanda de aceite de oliva) y <b>complementarios</b> (si sube la gasolina, baja la demanda de coches de gasolina), los gustos y modas, las expectativas y el tamaño de la población.</p>'''),
        ('La oferta', r'''<p>La <b>oferta</b> es la cantidad que los productores quieren vender a cada precio; por la <b>ley de la oferta</b> crece con el precio (pendiente positiva), porque un precio más alto compensa producir más. La curva se desplaza con los <b>costes</b> de producción (si sube el agua de riego o los fertilizantes, la oferta de hortalizas baja), la <b>tecnología</b>, el número de empresas, el clima (una helada en la huerta reduce la oferta), los impuestos y las subvenciones.</p>
<div class="box trap"><b>Cuidado</b> «Sube la demanda» (la curva se desplaza) no es lo mismo que «sube la cantidad demandada» (te mueves por la curva porque bajó el precio).</div>'''),
        ('El equilibrio', r'''<p>En el <b>precio de equilibrio</b> la cantidad demandada es igual a la ofrecida: no sobra ni falta. Si el precio está por encima, hay <b>exceso de oferta</b> (sobran productos) y los vendedores bajan precios; si está por debajo, hay <b>exceso de demanda</b> (escasez, colas) y el precio sube. Para calcularlo se igualan las funciones: con Qd = 100 − 2p y Qo = −20 + 2p, 100 − 2p = −20 + 2p → p = 30, q = 40. Cuando una curva se desplaza, se calcula el nuevo equilibrio: si sube la demanda, suben precio y cantidad; si sube la oferta, baja el precio y sube la cantidad.</p>'''),
        ('Precios intervenidos', r'''<p>A veces el Estado fija precios. Un <b>precio máximo</b> por debajo del de equilibrio (por ejemplo, un tope a un alquiler) protege a los compradores, pero genera exceso de demanda: falta de producto, listas de espera, mercado negro o peor calidad. Un <b>precio mínimo</b> por encima del equilibrio (un precio garantizado a un producto agrario, o el salario mínimo en el mercado de trabajo) protege a los vendedores, pero puede generar excedentes que alguien tiene que comprar o almacenar. Valorar estas medidas exige comparar sus beneficios con esos efectos.</p>'''),
    ],
    reel='eco1-t4-mercado', sim=('mercado', 'Oferta y demanda', 'Desplaza las curvas de oferta y demanda y fija, si quieres, un precio máximo o mínimo: calcula el equilibrio y el exceso de oferta o de demanda.'),
    ejemplos=[
        dict(t='Calcular el equilibrio', enun=r'''<p>En el mercado de sandías de una lonja: Qd = 100 − 2p y Qo = −20 + 2p (miles de kg y céntimos/kg). Halla el equilibrio y qué ocurre si el precio es 40.</p>''',
             sol=r'''<p>100 − 2p = −20 + 2p → 4p = 120 → <b>p = 30</b>, q = <b>40</b>. Con p = 40: Qd = 20, Qo = 60 → <b>exceso de oferta de 40</b> mil kg; el precio tenderá a bajar.</p>'''),
        dict(t='Desplazamiento', enun=r'''<p>Una ola de calor aumenta la demanda de sandías: ahora Qd = 120 − 2p. ¿Nuevo equilibrio?</p>''',
             sol=r'''<p>120 − 2p = −20 + 2p → <b>p = 35</b>, q = <b>50</b>. Sube el precio y la cantidad intercambiada, como predice un aumento de la demanda.</p>'''),
        dict(t='Precio máximo', enun=r'''<p>Con las funciones iniciales, el ayuntamiento fija un precio máximo de 25. ¿Qué ocurre?</p>''',
             sol=r'''<p>Qd = 100 − 50 = 50; Qo = −20 + 50 = 30. <b>Exceso de demanda de 20</b>: solo se venden 30 (la cantidad menor) y quedan compradores sin sandía. Aparecen colas o venta fuera del mercado.</p>'''),
    ],
    test=[
        dict(q='Si sube el precio de la mantequilla, la demanda de margarina (sustitutivo)…', o=[
            ('Aumenta: la curva se desplaza a la derecha', True, 'Se pasan al sustitutivo.'),
            ('Disminuye', False, 'Eso pasaría con un complementario.'),
            ('No cambia', False, 'Cambia.'),
            ('Se mueve a lo largo de la curva', False, 'Ha cambiado el precio de otro bien: se desplaza.')]),
        dict(q='Por debajo del precio de equilibrio hay…', o=[
            ('Exceso de demanda', True, 'Se quiere comprar más de lo que se ofrece.'),
            ('Exceso de oferta', False, 'Eso es por encima.'),
            ('Equilibrio', False, 'No.'),
            ('Inflación', False, 'No.')]),
        dict(q='Una mejora tecnológica en la producción de móviles…', o=[
            ('Desplaza la oferta a la derecha: baja el precio y sube la cantidad', True, 'Producir es más barato.'),
            ('Desplaza la demanda a la izquierda', False, 'No afecta a la demanda directamente.'),
            ('Sube el precio', False, 'Lo baja.'),
            ('No afecta', False, 'Afecta.')]),
        dict(q='Un precio mínimo por encima del de equilibrio provoca…', o=[
            ('Excedentes (exceso de oferta)', True, 'Se ofrece más de lo que se compra.'),
            ('Escasez', False, 'Eso lo provoca un precio máximo.'),
            ('Un nuevo equilibrio a ese precio', False, 'No hay equilibrio.'),
            ('Nada', False, 'Sí tiene efecto.')]),
    ],
    trucos=['Para el equilibrio, iguala Qd y Qo y despeja p; luego sustituye en cualquiera.', 'Ante un cambio, pregúntate: ¿afecta a compradores (demanda) o a vendedores (oferta)?', 'Con precios intervenidos, la cantidad vendida es la menor de Qd y Qo.'],
    errores=['Confundir desplazamiento de la curva con movimiento a lo largo de ella.', 'Decir que un precio máximo por encima del equilibrio tiene efecto: no lo tiene.', 'Sustituir el precio en la función equivocada.'],
    videos=[('jXQAUUsTOSs', 'Ejercicio de equilibrio de mercado y exceso de oferta o demanda', 'Libertelia')],
    mas=r'''<p>Visita un mercado de abastos (por ejemplo, el de Santa Florentina en Cartagena o el de Verónicas en Murcia) en dos temporadas distintas y apunta el precio de una fruta. Explica la diferencia con oferta y demanda.</p>''',
)
