from svgs import *
from ._fig import tabla, rejilla


def figs():
    cab = ['1 t lechugas', '1 máquina', 'Coste de 1 máquina']
    filas = [('País A', ['1 h', '4 h', '4 t de lechugas']), ('País B', ['2 h', '3 h', '1,5 t de lechugas'])]
    f1 = rejilla(cab, filas, w0=70, cw=130, rh=30, size=12.5, label='Ventaja comparativa')
    rows = [('Balanza por c/c', 'bienes, servicios (turismo), rentas y transferencias', AC), ('Balanza de capital', 'transferencias de capital (fondos europeos)', C2),
            ('Balanza financiera', 'inversiones, préstamos, compra de activos', C3), ('Tipo de cambio', 'precio de una moneda en otra: €/$', C4),
            ('Globalización', 'integración mundial de mercados, empresas y personas', C5), ('Unión Europea', 'mercado único y euro: libre circulación', C6)]
    f2 = tabla(rows, x2=150, size=12, label='Economía abierta')
    return [('Ventaja comparativa', f1, 'A tarda menos en lechugas y B en máquinas, pero lo decisivo es el coste de oportunidad: B renuncia a menos lechugas por cada máquina, así que conviene que B haga máquinas y A lechugas. Funcionaría igual aunque A fuera más rápido en las dos cosas.'),
            ('Economía abierta', f2, 'Las cuentas con el exterior se recogen en la balanza de pagos. El turismo extranjero en la costa murciana cuenta como exportación de servicios.')]


T = dict(
    n=11, id='global', titulo='Comercio internacional, globalización y retos', bloque='La economía abierta', saberes=['D2', 'E2'],
    objetivo='Explicar por qué comercian los países con la ventaja comparativa, interpretar la balanza de pagos y el tipo de cambio, valorar la globalización y la integración europea, y analizar los grandes retos económicos: desigualdad, sostenibilidad y la economía de la Región de Murcia.',
    flash=[
        'Ventaja comparativa: especializarse en lo que se produce con menor coste de oportunidad.',
        'Balanza de pagos: cuenta corriente (bienes, servicios, rentas), de capital y financiera.',
        'Si el euro se aprecia, nuestras exportaciones se encarecen fuera y las importaciones se abaratan.',
        'Proteccionismo: aranceles, cuotas, barreras técnicas. Librecambio: menos barreras.',
        'Retos: desigualdad (índice de Gini), cambio climático, economía circular, despoblación, agua.',
    ],
    cero=[
        'Casi nada de lo que usas se ha fabricado entero en un solo país.',
        'Los países comercian porque especializarse permite producir más entre todos.',
        'La globalización trae oportunidades y también problemas que hay que gestionar.',
    ],
    fondo=[
        ('Por qué se comercia', r'''<p>Adam Smith explicó la <b>ventaja absoluta</b>: si un país produce algo con menos recursos que otro, conviene que se especialice en ello. David Ricardo fue más allá con la <b>ventaja comparativa</b>: aunque un país sea mejor en todo, ambos ganan si cada uno se especializa en aquello en lo que su <b>coste de oportunidad</b> es menor y luego intercambian. A eso se suman las economías de escala, la variedad de productos y la competencia. La Región de Murcia, por clima y saber hacer, tiene ventaja en frutas y hortalizas, que exporta sobre todo a Europa; el puerto de Cartagena mueve grandes volúmenes de graneles energéticos.</p>'''),
        ('Balanza de pagos y tipo de cambio', r'''<p>La <b>balanza de pagos</b> registra las transacciones de un país con el exterior: la <b>cuenta corriente</b> (exportaciones e importaciones de bienes, servicios como el turismo, rentas y transferencias), la <b>cuenta de capital</b> (transferencias de capital, como algunos fondos europeos) y la <b>cuenta financiera</b> (inversiones y préstamos). El <b>tipo de cambio</b> es el precio de una moneda en otra; el del euro con el dólar lo fijan la oferta y la demanda. Si el euro se <b>aprecia</b>, los productos europeos se encarecen para los compradores de fuera y los importados se abaratan; si se <b>deprecia</b>, al revés.</p>
<div class="box trap"><b>Cuidado</b> El turismo extranjero es una exportación de servicios aunque el turista consuma aquí: entra dinero del exterior.</div>'''),
        ('Proteccionismo, globalización e integración', r'''<p>El <b>proteccionismo</b> limita el comercio con aranceles (impuestos a las importaciones), cuotas o barreras técnicas para proteger a la industria nacional, pero encarece los productos y provoca represalias. La Organización Mundial del Comercio promueve reducir barreras. La <b>globalización</b> integra mercados de bienes, capitales, información y personas: ha sacado a millones de personas de la pobreza y abaratado productos, pero también ha deslocalizado empleos, ha aumentado la desigualdad dentro de algunos países y hace que las crisis se contagien. La <b>Unión Europea</b> es un caso de integración profunda: mercado único con libre circulación de bienes, servicios, personas y capitales, y unión monetaria (el euro) en parte de sus miembros.</p>'''),
        ('Los grandes retos', r'''<p><b>Desigualdad</b>: se mide con el <b>índice de Gini</b> (0 = todos igual; 1 = una persona lo tiene todo) o comparando la renta del 20 % más rico con la del 20 % más pobre. <b>Sostenibilidad</b>: el crecimiento debe respetar los límites del planeta (Objetivos de Desarrollo Sostenible, transición energética, <b>economía circular</b> que reutiliza y recicla). En la Región de Murcia, los grandes desafíos económicos incluyen el <b>agua</b> (de la que dependen la agricultura y el turismo), la recuperación del <b>Mar Menor</b>, la productividad y la formación, y el aprovechamiento de su sol para la energía renovable. Otros retos generales: el envejecimiento y las pensiones, la digitalización y la vivienda.</p>'''),
    ],
    reel='eco1-t11-global', sim=('ventaja', 'Ventaja comparativa', 'Cambia las horas que necesita cada país para producir cada bien: descubre quién debe especializarse en qué y cuánto se gana comerciando.'),
    ejemplos=[
        dict(t='Ventaja comparativa', enun=r'''<p>A tarda 1 h en una tonelada de lechugas y 4 h en una máquina; B tarda 2 h y 3 h. ¿En qué debe especializarse cada uno?</p>''',
             sol=r'''<p>Coste de oportunidad de 1 máquina: en A, 4 t de lechugas; en B, 1,5 t. B tiene ventaja comparativa en <b>máquinas</b>; A, en <b>lechugas</b> (en A una tonelada cuesta 0,25 máquinas; en B, 0,67). Cualquier relación de intercambio entre 1,5 y 4 t por máquina beneficia a ambos.</p>'''),
        dict(t='Tipo de cambio', enun=r'''<p>Un exportador de Murcia vende cajas de limones a 20 € a un cliente de EE. UU. Si el cambio pasa de 1,05 $/€ a 1,15 $/€, ¿qué le pasa al precio en dólares?</p>''',
             sol=r'''<p>Antes: 20 · 1,05 = 21 $. Después: 20 · 1,15 = <b>23 $</b>. El euro se ha <b>apreciado</b> y los limones son un 9,5 % más caros para el cliente: puede comprar menos o buscar otro proveedor.</p>'''),
        dict(t='Arancel', enun=r'''<p>Un país pone un arancel del 25 % a las bicicletas importadas, que costaban 400 €. ¿Quién gana y quién pierde?</p>''',
             sol=r'''<p>La bicicleta importada pasa a costar <b>500 €</b>. Ganan los fabricantes nacionales (menos competencia) y el Estado (recaudación). Pierden los consumidores (pagan más) y quizá los exportadores del país si los demás responden con represalias.</p>'''),
    ],
    test=[
        dict(q='Según la ventaja comparativa, un país debe especializarse en…', o=[
            ('Lo que produce con menor coste de oportunidad', True, 'Ricardo.'),
            ('Lo que produce más rápido que todos', False, 'Eso es ventaja absoluta.'),
            ('Todo lo que pueda', False, 'No.'),
            ('Lo que más importa', False, 'No.')]),
        dict(q='Si el euro se aprecia frente al dólar…', o=[
            ('Las exportaciones europeas se encarecen en EE. UU.', True, 'Hacen falta más dólares por euro.'),
            ('Las importaciones de EE. UU. se encarecen', False, 'Se abaratan.'),
            ('No cambia nada', False, 'Cambian los precios relativos.'),
            ('Baja el turismo europeo a EE. UU.', False, 'Más bien sube.')]),
        dict(q='Un turista alemán que pasa una semana en La Manga es, para España,…', o=[
            ('Una exportación de servicios', True, 'Entra dinero del exterior.'),
            ('Una importación', False, 'Al revés.'),
            ('Una inversión extranjera', False, 'No.'),
            ('No cuenta', False, 'Sí cuenta.')]),
        dict(q='Un índice de Gini más alto indica…', o=[
            ('Más desigualdad', True, '1 sería la desigualdad máxima.'),
            ('Más renta', False, 'No mide el nivel.'),
            ('Más crecimiento', False, 'No.'),
            ('Menos desigualdad', False, 'Al revés.')]),
    ],
    trucos=['Coste de oportunidad de X = horas de X / horas de Y (en unidades de Y).', 'Euro fuerte: viajar fuera es barato, exportar es difícil.', 'Pregunta siempre: ¿entra dinero del exterior (exportación) o sale (importación)?'],
    errores=['Confundir ventaja absoluta y comparativa.', 'Pensar que el comercio solo beneficia al país más eficiente.', 'Contar el turismo extranjero como importación.'],
    videos=[('p7Hwvx9HqFs', 'La globalización: concepto, tipos, ventajas e inconvenientes', 'Geo Mundo')],
    mas=r'''<p>Mira las etiquetas de diez cosas de tu casa (ropa, móvil, comida) y apunta dónde se fabricaron. Después piensa qué exporta la Región de Murcia al mundo. ¿Por qué crees que es así?</p>''',
)
