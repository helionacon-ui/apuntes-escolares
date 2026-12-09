from svgs import *
from ._fig import tabla


def figs():
    P = Plot(420, 230, (0, 10), (0, 1000), pad=40)
    P.axes(xt=[2, 4, 6, 8, 10], yt=[250, 500, 750, 1000], xl='años', yl='€ de hoy')
    for r, c, t in [(0.02, C6, '2 %'), (0.05, C5, '5 %'), (0.10, C4, '10 %')]:
        P.curve(lambda x, r=r: 1000 / (1 + r) ** x, 0, 10, c)
        P.label(10, 1000 / (1 + r) ** 10 + 25, t, c, 12, 'end', True)
    f1 = P.render('Poder adquisitivo de 1 000 euros guardados en casa según la inflación anual')
    rows = [('Dinero', 'medio de pago, unidad de cuenta, depósito de valor', AC), ('Inflación', 'subida general y continuada de precios', C4), ('IPC', 'mide la inflación con una cesta de productos', C2),
            ('Deflación', 'bajada general de precios', C5), ('BCE', 'controla la inflación en la zona euro (objetivo 2 %)', C6)]
    f2 = tabla(rows, x2=110, size=12.5, label='Dinero e inflación')
    return [('Poder adquisitivo', f1, 'Con inflación, el mismo dinero compra cada vez menos.'),
            ('Conceptos', f2, 'El Banco Central Europeo vigila los precios del euro.')]


T = dict(
    n=6, id='dinero', titulo='El dinero, los bancos y la inflación', bloque='Conocimiento económico', saberes=['B3'],
    objetivo='Explicar las funciones del dinero y su evolución, el papel de los bancos y del Banco Central Europeo, y calcular cómo afecta la inflación al poder adquisitivo.',
    flash=[
        'Funciones del dinero: medio de pago, unidad de cuenta y depósito de valor.',
        'Del trueque a las monedas, los billetes y el dinero digital.',
        'Bancos: guardan depósitos y conceden préstamos.',
        'Inflación: subida generalizada de precios; se mide con el IPC.',
        'El BCE busca una inflación cercana al 2 % a medio plazo.',
    ],
    cero=[
        'El dinero sirve para comprar y para ahorrar.',
        'Si los precios suben, con el mismo dinero compras menos.',
        'Los bancos guardan dinero y lo prestan.',
    ],
    fondo=[
        ('El dinero', r'''<p>Con el <b>trueque</b> había que encontrar a alguien que quisiera justo lo que ofrecías. El dinero resolvió el problema: sirve como <b>medio de pago</b>, <b>unidad de cuenta</b> (para comparar precios) y <b>depósito de valor</b> (para ahorrar). Ha evolucionado desde las monedas de metal —en Cartagena se acuñaron monedas en época cartaginesa y romana— a los billetes, las tarjetas y los pagos con el móvil.</p>'''),
        ('Bancos y BCE', r'''<p>Los <b>bancos</b> reciben depósitos y conceden préstamos cobrando intereses. El <b>Banco Central Europeo</b> controla la cantidad de dinero en la zona euro y fija los tipos de interés oficiales para mantener los precios estables. En España, el Banco de España supervisa a los bancos.</p>'''),
        ('La inflación', r'''<p>La <b>inflación</b> es la subida general y continuada de los precios. El INE la mide con el <b>índice de precios de consumo</b> (IPC), que sigue el precio de una cesta de productos. Con inflación, el dinero pierde <b>poder adquisitivo</b>: si los precios suben un 5 % y tu paga sigue igual, compras menos. Puede deberse a un exceso de demanda o a la subida de costes, como la energía.</p>
<div class="box trap"><b>Cuidado</b> La inflación no es que suba un producto: es que suben los precios en general.</div>'''),
    ],
    reel='ee4-t6-dinero', sim=('ipc', 'Inflación y poder adquisitivo', 'Ajusta la inflación anual, los años y el interés que te dan por tus ahorros: mira cuánto vale de verdad tu dinero y cuál es el interés real.'),
    ejemplos=[
        dict(t='Poder adquisitivo', enun='Guardas 200 € en una hucha un año con una inflación del 4 %. ¿Cuánto «valen» al final, en euros de hoy?',
             sol='<p>200 / 1,04 ≈ 192 €. Has perdido unos 8 € de poder de compra.</p><p class="sol-ok">≈ 192 €.</p>'),
        dict(t='Funciones', enun='¿Qué función del dinero usas al comparar el precio de dos móviles?',
             sol='<p>Unidad de cuenta.</p><p class="sol-ok">Unidad de cuenta.</p>'),
        dict(t='Interés real', enun='El banco te paga un 1 % por tus ahorros y la inflación es del 3 %. ¿Ganas o pierdes?',
             sol='<p>Interés real ≈ 1 − 3 = −2 %: pierdes poder adquisitivo.</p><p class="sol-ok">Pierdes un 2 % aprox.</p>'),
    ],
    test=[
        dict(q='La inflación se mide en España con…', o=[
            ('el IPC', True, 'Lo calcula el INE.'),
            ('el PIB', False, 'Mide la producción.'),
            ('la EPA', False, 'Mide el empleo.'),
            ('el IDH', False, 'Desarrollo.')]),
        dict(q='Con inflación, el poder adquisitivo del dinero…', o=[
            ('baja', True, 'Compras menos.'),
            ('sube', False, 'No.'),
            ('no cambia', False, 'No.'),
            ('se duplica', False, 'No.')]),
        dict(q='El organismo que controla la política monetaria del euro es…', o=[
            ('el Banco Central Europeo', True, 'Con sede en Fráncfort.'),
            ('el Gobierno regional', False, 'No.'),
            ('cada banco comercial', False, 'No.'),
            ('el INE', False, 'Solo mide.')]),
        dict(q='El trueque es…', o=[
            ('intercambiar bienes sin dinero', True, 'Exige que coincidan los deseos.'),
            ('pagar con tarjeta', False, 'No.'),
            ('un tipo de impuesto', False, 'No.'),
            ('un préstamo', False, 'No.')]),
    ],
    trucos=['Interés real ≈ interés nominal − inflación.', 'IPC = cesta de la compra.', 'Tres funciones: pagar, contar, guardar.'],
    errores=['Confundir subida de un precio con inflación.', 'Pensar que guardar dinero en casa no tiene coste.', 'Creer que el BCE es un banco comercial.'],
    videos=[('lIGXci_NXHQ', 'Qué es el IPC: la medición de la inflación', 'ECONOSUBLIME')],
    mas=r'''<p>Busca en el INE la inflación del último año y calcula cuánto debería subir tu paga para no perder poder adquisitivo.</p>''',
)
