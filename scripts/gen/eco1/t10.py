from svgs import *
from ._fig import tabla

TRAMOS = [(0, 10000, 0), (10000, 20000, 20), (20000, 40000, 30), (40000, 80000, 40)]


def progresivo():
    P = Plot(420, 260, (0, 80), (0, 45), 44)
    P.axes([10, 20, 40, 60, 80], [10, 20, 30, 40], 'renta (miles de €)', 'tipo (%)')
    for a, b, t in TRAMOS:
        P.rect(a / 1000, 0, (b - a) / 1000, t, C4, .3)

    def medio(r):
        c = sum((min(r, b) - a) * t / 100 for a, b, t in TRAMOS if r > a)
        return 100 * c / r
    P.curve(lambda x: medio(x * 1000), 1, 80, AC, 3)
    P.label(60, 42, 'tipo marginal (barras)', C4, 11.5, 'middle', True).label(66, 22, 'tipo medio', AC, 12, 'middle', True)
    return P.render('Impuesto progresivo con tramos ficticios')


def figs():
    rows = [('Directos', 'gravan la renta o el patrimonio: IRPF, sociedades', AC), ('Indirectos', 'gravan el consumo: IVA, impuestos especiales', C4),
            ('IVA', 'general 21 % · reducido 10 % · superreducido 4 %', C3), ('Especiales', 'carburantes, alcohol, tabaco, electricidad', C5),
            ('Cotizaciones', 'financian pensiones y prestaciones', C2), ('Saldo', 'ingresos − gastos: superávit o déficit', C6)]
    return [('Ingresos públicos', tabla(rows, x2=120, size=12, label='Impuestos y saldo presupuestario'), 'Los impuestos directos pueden ser progresivos; los indirectos pagan el mismo tipo sea cual sea la renta del comprador.'),
            ('Impuesto progresivo', progresivo(), 'Tramos inventados para entender el mecanismo: cada tipo se aplica solo a la parte de la renta dentro de su tramo. Por eso el tipo medio siempre queda por debajo del marginal.')]


T = dict(
    n=10, id='fiscal', titulo='El sector público y la política fiscal', bloque='Las políticas económicas', saberes=['D1'],
    objetivo='Describir las funciones del sector público y el Estado del bienestar, distinguir impuestos directos e indirectos, progresivos y proporcionales, calcular el tipo medio y el marginal, interpretar el saldo presupuestario y la deuda, y explicar la política fiscal expansiva y restrictiva.',
    flash=[
        'Funciones: asignar (bienes públicos, corregir fallos), redistribuir y estabilizar la economía.',
        'Impuesto progresivo: el tipo medio sube con la renta (IRPF). Proporcional: tipo fijo.',
        'Tipo marginal: el del último euro ganado. Tipo medio: impuesto total / renta.',
        'Déficit: gastos > ingresos; se financia con deuda pública.',
        'Política fiscal expansiva: más gasto o menos impuestos. Restrictiva: al revés.',
    ],
    cero=[
        'El sector público son el Estado, las comunidades autónomas, los ayuntamientos y la Seguridad Social.',
        'Se financia sobre todo con impuestos y ofrece servicios como la sanidad o la educación.',
        'Decide cuánto gasta y cuánto cobra: eso es la política fiscal.',
    ],
    fondo=[
        ('Funciones del sector público', r'''<p>El sector público <b>asigna</b> recursos donde el mercado falla (bienes públicos, externalidades, competencia), <b>redistribuye</b> la renta con impuestos progresivos, pensiones, prestaciones y servicios gratuitos, y <b>estabiliza</b> la economía suavizando el ciclo. En España se organiza en Administración central, comunidades autónomas (como la Región de Murcia, que gestiona sanidad y educación), entidades locales y Seguridad Social. El <b>Estado del bienestar</b> garantiza servicios básicos universales: sanidad, educación, pensiones, protección por desempleo y dependencia.</p>'''),
        ('Presupuestos e impuestos', r'''<p>Los <b>Presupuestos Generales</b> recogen cada año los ingresos y gastos previstos y los aprueban las Cortes. Los ingresos son sobre todo <b>impuestos</b> y <b>cotizaciones sociales</b>. Los <b>directos</b> gravan la renta o el patrimonio (IRPF, impuesto sobre sociedades); los <b>indirectos</b>, el consumo (IVA y especiales sobre carburantes, alcohol, tabaco o electricidad). Un impuesto es <b>progresivo</b> si quien más gana paga un porcentaje mayor (el IRPF, por tramos), <b>proporcional</b> si el porcentaje es fijo y <b>regresivo</b> si pesa más en las rentas bajas (los indirectos lo son en la práctica, porque las familias con menos renta gastan casi todo lo que ingresan).</p>
<div class="box trap"><b>Cuidado</b> «Pasar al tramo siguiente» no hace que pagues más por toda la renta: el tipo más alto solo se aplica a los euros que caen en ese tramo.</div>'''),
        ('Saldo y deuda', r'''<p>El <b>saldo presupuestario</b> es ingresos menos gastos: si es positivo hay <b>superávit</b>; si es negativo, <b>déficit</b>, que se financia emitiendo <b>deuda pública</b> (letras, bonos y obligaciones del Tesoro). La deuda acumulada se mide en porcentaje del PIB; si crece mucho, los intereses consumen recursos y la confianza de los inversores puede caer. La Unión Europea fija reglas fiscales para sus miembros sobre déficit y deuda.</p>'''),
        ('Política fiscal', r'''<p>La <b>política fiscal</b> usa el gasto público y los impuestos para influir en la economía. En una recesión se aplica una política <b>expansiva</b> (más inversión pública, ayudas, bajadas de impuestos) para estimular la demanda, aunque aumente el déficit. Cuando la economía se recalienta o la deuda es alta, una política <b>restrictiva</b> (menos gasto o más impuestos). Hay además <b>estabilizadores automáticos</b>: en las crisis, sin que nadie decida nada, se recauda menos y se paga más en prestaciones por desempleo, lo que amortigua la caída. En la zona euro la política fiscal la decide cada país, mientras que la monetaria es común.</p>'''),
    ],
    reel='eco1-t10-fiscal', sim=('impuesto', 'Impuesto progresivo por tramos', 'Cambia la renta y los tipos de unos tramos inventados: calcula el impuesto, el tipo medio y el marginal, y compáralo con un impuesto proporcional.'),
    ejemplos=[
        dict(t='Impuesto por tramos', enun=r'''<p>Con los tramos ficticios de la figura (0 % hasta 10 000 €; 20 % de 10 000 a 20 000; 30 % de 20 000 a 40 000; 40 % desde 40 000), ¿cuánto paga una renta de 30 000 €? ¿Tipos medio y marginal?</p>''',
             sol=r'''<p>Tramo 1: 0. Tramo 2: 10 000 · 0,20 = 2000. Tramo 3: 10 000 · 0,30 = 3000. Total = <b>5000 €</b>. Tipo medio = 5000 / 30 000 = <b>16,7 %</b>. Tipo marginal = <b>30 %</b>.</p>'''),
        dict(t='IVA', enun=r'''<p>Una familia compra en un mes 400 € de alimentos básicos al 4 %, 200 € de otros alimentos y transporte al 10 % y 500 € de otros productos al 21 % (precios sin IVA). ¿Cuánto IVA paga?</p>''',
             sol=r'''<p>16 + 20 + 105 = <b>141 €</b>, un 12,8 % de lo gastado sin IVA. Si esa familia ingresa 1500 € al mes, el IVA supone el 9,4 % de su renta; para una familia que ingresa el doble y ahorra parte, el porcentaje sobre la renta es menor.</p>'''),
        dict(t='Saldo presupuestario', enun=r'''<p>Un ayuntamiento ingresa 48 millones y gasta 52, de los cuales 2 son intereses de su deuda. Calcula el saldo y el saldo primario (sin intereses).</p>''',
             sol=r'''<p>Saldo = 48 − 52 = <b>−4 millones</b> (déficit). Saldo primario = 48 − 50 = <b>−2 millones</b>. Aunque no pagara intereses, seguiría gastando más de lo que ingresa.</p>'''),
    ],
    test=[
        dict(q='El IVA es un impuesto…', o=[
            ('Indirecto, sobre el consumo', True, 'Lo paga quien compra.'),
            ('Directo, sobre la renta', False, 'Eso es el IRPF.'),
            ('Progresivo', False, 'Tiene tipos según el producto, no según la renta.'),
            ('Sobre el patrimonio', False, 'No.')]),
        dict(q='En un impuesto progresivo, el tipo medio…', o=[
            ('Sube con la renta y es menor que el marginal', True, 'Los primeros euros pagan menos.'),
            ('Es igual para todos', False, 'Eso es proporcional.'),
            ('Es mayor que el marginal', False, 'Al revés.'),
            ('Baja con la renta', False, 'Eso sería regresivo.')]),
        dict(q='Una bajada de impuestos en plena recesión es política fiscal…', o=[
            ('Expansiva', True, 'Estimula la demanda.'),
            ('Restrictiva', False, 'Al revés.'),
            ('Monetaria', False, 'No la hace el BCE.'),
            ('Neutral', False, 'No.')]),
        dict(q='El déficit público se financia sobre todo…', o=[
            ('Emitiendo deuda pública', True, 'Bonos, letras, obligaciones.'),
            ('Imprimiendo billetes el Gobierno', False, 'En la zona euro no puede.'),
            ('Con el IVA', False, 'El IVA es un ingreso ordinario.'),
            ('No se financia', False, 'Hay que pagarlo.')]),
    ],
    trucos=['En los impuestos por tramos, calcula tramo a tramo y suma.', 'Tipo medio = impuesto / renta; marginal = el del último tramo alcanzado.', 'Expansiva = más gasto o menos impuestos.'],
    errores=['Aplicar el tipo del último tramo a toda la renta.', 'Confundir déficit (un año) con deuda (acumulada).', 'Mezclar política fiscal (Gobierno) y monetaria (BCE).'],
    videos=[('F_2liBXOWYA', 'Impuestos directos e indirectos explicados con ejemplos', 'Contabilidad para Todos')],
    mas=r'''<p>Los Presupuestos de la Región de Murcia se publican cada año en la web de la Comunidad. Busca qué porcentaje del gasto va a sanidad y a educación y compáralo con lo que imaginabas.</p>''',
)
