from svgs import *
from ._fig import tabla


def figs():
    P = Plot(420, 240, (0, 10), (0, 10), pad=34)
    P.axes(xt=[], yt=[], xl='cantidad', yl='precio')
    P.curve(lambda q: 9 - 0.8 * q, 0.5, 10, C2)
    P.curve(lambda q: 1 + 0.8 * q, 0.5, 10, C4)
    P.dot(5, 5, AC, 6, label='equilibrio', dx=10, dy=-6)
    P.label(0.8, 9.2, 'demanda', C2, 12, 'start', True)
    P.label(9.6, 9.4, 'oferta', C4, 12, 'end', True)
    f1 = P.render('Curvas de oferta y demanda y punto de equilibrio')
    rows = [('Sube el precio', 'baja la cantidad demandada', C2), ('Sube el precio', 'sube la cantidad ofrecida', C4), ('Precio alto', 'exceso de oferta → el precio baja', C5),
            ('Precio bajo', 'exceso de demanda → el precio sube', C6), ('Moda, renta', 'desplazan la demanda', AC), ('Costes, tecnología', 'desplazan la oferta', MU)]
    f2 = tabla(rows, x2=150, size=12.5, label='Ley de la oferta y la demanda')
    return [('Equilibrio', f1, 'El precio de equilibrio iguala lo que se quiere comprar y vender.'),
            ('Reglas', f2, 'Movimiento sobre la curva frente a desplazamiento de la curva.')]


T = dict(
    n=3, id='mercado', titulo='El mercado y los precios', bloque='Conocimiento económico', saberes=['B2'],
    objetivo='Explicar cómo se forman los precios en un mercado a partir de la oferta y la demanda, distinguir movimientos y desplazamientos de las curvas y analizar casos cercanos.',
    flash=[
        'Mercado: lugar (físico o digital) donde se encuentran compradores y vendedores.',
        'Demanda: a mayor precio, menos cantidad demandada.',
        'Oferta: a mayor precio, más cantidad ofrecida.',
        'Equilibrio: precio al que coinciden oferta y demanda.',
        'Cambios en renta, gustos o costes desplazan las curvas.',
    ],
    cero=[
        'El precio de las cosas sube o baja según cuánta gente quiere comprar y cuánto hay para vender.',
        'Si hay poco de algo muy deseado, se encarece.',
        'Si sobra, se abarata.',
    ],
    fondo=[
        ('Oferta y demanda', r'''<p>La <b>demanda</b> es la cantidad que los compradores quieren adquirir a cada precio: cuanto más caro, menos se compra. La <b>oferta</b> es la cantidad que los vendedores quieren vender: cuanto más caro, más quieren vender. Donde se cruzan está el <b>equilibrio</b>.</p>'''),
        ('Cambios en el mercado', r'''<p>Si cambia el precio, nos movemos <b>a lo largo</b> de la curva. Si cambia otra cosa, la curva se <b>desplaza</b>. La demanda aumenta con la renta, la moda o si sube el precio de un sustituto; la oferta aumenta si bajan los costes o mejora la tecnología. Ejemplo: una helada en el campo murciano reduce la oferta de limones y su precio sube.</p>'''),
        ('Tipos de mercado', r'''<p>En la <b>competencia perfecta</b> hay muchos vendedores de un producto igual y nadie controla el precio (un mercado de frutas y verduras se le parece). En el <b>monopolio</b> hay un solo vendedor; en el <b>oligopolio</b>, unos pocos (telefonía, energía). La competencia suele bajar los precios y mejorar la calidad; por eso hay organismos que la vigilan.</p>
<div class="box trap"><b>Cuidado</b> Si sube el precio de un producto, no se desplaza su curva de demanda: nos movemos sobre ella.</div>'''),
    ],
    reel='ee4-t3-mercado', sim=('mercado', 'Oferta y demanda', 'Desplaza las curvas de oferta y demanda y fija, si quieres, un precio máximo o mínimo: calcula el equilibrio y el exceso de oferta o demanda.'),
    ejemplos=[
        dict(t='Desplazamiento', enun='En verano llegan muchos turistas a La Manga. ¿Qué pasa con la demanda y el precio de los apartamentos?',
             sol='<p>La demanda se desplaza a la derecha; el precio de equilibrio sube.</p><p class="sol-ok">Más demanda, precio más alto.</p>'),
        dict(t='Oferta', enun='Una nueva máquina abarata la fabricación de conservas. ¿Qué ocurre?',
             sol='<p>La oferta se desplaza a la derecha: más cantidad y precio más bajo.</p><p class="sol-ok">Más oferta, precio más bajo.</p>'),
        dict(t='Exceso', enun='Un concierto fija entradas a 10 € y quieren ir 5 000 personas para 2 000 plazas. ¿Qué hay?',
             sol='<p>Exceso de demanda de 3 000 entradas: aparece la reventa a precios más altos.</p><p class="sol-ok">Exceso de demanda.</p>'),
    ],
    test=[
        dict(q='Si el precio de un producto sube, su cantidad demandada…', o=[
            ('baja', True, 'Ley de la demanda.'),
            ('sube', False, 'No.'),
            ('no cambia', False, 'Normalmente cambia.'),
            ('se duplica', False, 'No.')]),
        dict(q='Un aumento de los costes de producción…', o=[
            ('reduce la oferta', True, 'La curva se desplaza a la izquierda.'),
            ('aumenta la demanda', False, 'No.'),
            ('baja el precio', False, 'Lo sube.'),
            ('no influye', False, 'Sí influye.')]),
        dict(q='En el equilibrio…', o=[
            ('coinciden cantidad ofrecida y demandada', True, 'No sobra ni falta.'),
            ('sobra producto', False, 'Exceso de oferta.'),
            ('falta producto', False, 'Exceso de demanda.'),
            ('el precio es cero', False, 'No.')]),
        dict(q='Un mercado con un único vendedor es un…', o=[
            ('monopolio', True, 'Mono = uno.'),
            ('oligopolio', False, 'Unos pocos.'),
            ('mercado competitivo', False, 'Muchos.'),
            ('trueque', False, 'No.')]),
    ],
    trucos=['Precio cambia → me muevo; otra causa → desplazo.', 'Demanda baja hacia la derecha; oferta sube.', 'Exceso de demanda = colas y reventa.'],
    errores=['Desplazar la curva cuando solo cambia el precio.', 'Confundir demanda con cantidad demandada.', 'Pensar que el precio lo fija el vendedor a su gusto en competencia.'],
    videos=[('jXQAUUsTOSs', 'Ejercicio de equilibrio de mercado y exceso de oferta o demanda', 'Libertelia')],
    mas=r'''<p>Anota durante un mes el precio del kilo de limones o de tomates en un mercado de tu localidad y relaciona los cambios con la temporada.</p>''',
)
