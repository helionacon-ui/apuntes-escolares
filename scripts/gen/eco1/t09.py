from svgs import *
from ._fig import tabla, flujo


def figs():
    rows = [('Medio de cambio', 'se acepta en los pagos', AC), ('Unidad de cuenta', 'sirve para medir y comparar precios', C2), ('Depósito de valor', 'guarda poder de compra en el tiempo', C3),
            ('Inflación', 'subida general y continuada de precios (IPC)', C4), ('Deflación', 'bajada general y continuada', C5), ('Tipo de interés real', '≈ tipo nominal − inflación', C6)]
    f2 = flujo([('BCE sube', ['los tipos', 'de interés'], C4), ('Créditos', ['más caros'], C3), ('Menos', ['consumo e', 'inversión'], AC), ('Menos', ['demanda'], C2), ('Baja la', ['inflación'], C6)],
               'Transmisión de la política monetaria', bw=90, gap=18, h=62, size=11)
    return [('Dinero e inflación', tabla(rows, x2=150, size=12, label='Dinero e inflación'), 'El euro es dinero fiduciario: vale porque la gente confía en él y porque es de curso legal, no porque esté respaldado por oro.'),
            ('Política monetaria', f2, 'Para frenar una economía demasiado caliente, el BCE encarece el dinero; para animarla, lo abarata. El efecto tarda meses en notarse.')]


T = dict(
    n=9, id='dinero', titulo='El dinero, la inflación y la política monetaria', bloque='La macroeconomía', saberes=['C3'],
    objetivo='Explicar las funciones del dinero y cómo lo crean los bancos, medir la inflación con el IPC, calcular la pérdida de poder adquisitivo y el tipo de interés real, describir el sistema financiero y entender cómo actúa el Banco Central Europeo.',
    flash=[
        'Funciones del dinero: medio de cambio, unidad de cuenta y depósito de valor.',
        'Inflación: subida general y continuada de precios; en España se mide con el IPC del INE.',
        'Poder adquisitivo: con un 3 % de inflación, 100 € compran lo que antes 97,1 €.',
        'Tipo de interés real ≈ tipo nominal − inflación.',
        'BCE: objetivo de inflación del 2 % a medio plazo; instrumento principal, los tipos de interés oficiales.',
    ],
    cero=[
        'Antes del dinero se intercambiaban cosas: trueque. El dinero lo hace mucho más fácil.',
        'Cuando los precios suben, el mismo billete compra menos: eso es la inflación.',
        'Un banco central vigila que los precios no suban ni demasiado ni demasiado poco.',
    ],
    fondo=[
        ('El dinero y su creación', r'''<p>El <b>dinero</b> es cualquier medio de pago generalmente aceptado. Sustituyó al trueque, que exige una doble coincidencia de deseos. Cumple tres funciones: <b>medio de cambio</b>, <b>unidad de cuenta</b> y <b>depósito de valor</b>. Ha pasado de mercancías (sal, metales) a monedas, billetes y, hoy, sobre todo <b>dinero bancario</b>: los saldos de las cuentas. El euro es dinero <b>fiduciario</b>, basado en la confianza. Los bancos crean dinero al conceder préstamos: cuando prestan, abren un depósito al prestatario, y como solo guardan como reserva una pequeña parte de los depósitos, ese dinero vuelve a prestarse varias veces (<b>multiplicador bancario</b>).</p>'''),
        ('La inflación', r'''<p>La <b>inflación</b> es una subida general y continuada del nivel de precios. Se mide con el <b>índice de precios de consumo</b> (IPC), que el INE calcula con una «cesta» representativa de bienes y servicios ponderados según el gasto de los hogares; la tasa de inflación es la variación del IPC. Causas: <b>de demanda</b> (se gasta más de lo que se puede producir), <b>de costes</b> (sube la energía o las materias primas, como pasó con el gas y la electricidad en 2022) y <b>expectativas</b> (si todos esperan subidas, piden más salario y suben precios). Efectos: pierde <b>poder adquisitivo</b> quien tiene rentas fijas o ahorros en efectivo; ganan los deudores, cuya deuda pesa menos; aumenta la incertidumbre y se pierde competitividad frente a otros países. La <b>deflación</b> también es mala: la gente retrasa compras esperando precios menores y la economía se frena.</p>
<div class="box trap"><b>Cuidado</b> Que baje la inflación no significa que bajen los precios: significa que suben más despacio.</div>'''),
        ('El sistema financiero', r'''<p>El <b>sistema financiero</b> canaliza el ahorro de quienes tienen excedentes hacia quienes necesitan financiación. Lo forman <b>intermediarios</b> (bancos, cooperativas de crédito, aseguradoras, fondos), <b>mercados</b> (de dinero a corto plazo, de bonos, la bolsa) y <b>activos</b> (depósitos, préstamos, acciones, bonos). Lo supervisan el Banco de España, el Banco Central Europeo y la Comisión Nacional del Mercado de Valores (CNMV). El <b>Fondo de Garantía de Depósitos</b> protege los depósitos bancarios hasta 100 000 € por titular y entidad.</p>'''),
        ('La política monetaria', r'''<p>En la zona euro la dirige el <b>Banco Central Europeo</b>, independiente de los gobiernos, con el objetivo principal de la <b>estabilidad de precios</b>: una inflación del 2 % a medio plazo. Su instrumento principal son los <b>tipos de interés oficiales</b> a los que presta a los bancos. Si la inflación es alta, aplica una política <b>restrictiva</b>: sube los tipos, los créditos y las hipotecas se encarecen, se gasta menos y los precios se moderan. Si la economía está débil y la inflación baja, aplica una política <b>expansiva</b>: baja los tipos e incluso compra deuda para inyectar liquidez. Usa también las reservas mínimas y las operaciones de mercado abierto.</p>'''),
    ],
    reel='eco1-t9-dinero', sim=('ipc', 'Inflación y poder adquisitivo', 'Ajusta la inflación anual, los años y el interés que te dan por tus ahorros: mira cuánto vale de verdad tu dinero y cuál es el interés real.'),
    ejemplos=[
        dict(t='Tasa de inflación', enun=r'''<p>El IPC pasa de 112,0 a 115,4 en un año. Calcula la inflación.</p>''',
             sol=r'''<p>(115,4 − 112,0) / 112,0 · 100 = <b>3,04 %</b>.</p>'''),
        dict(t='Poder adquisitivo', enun=r'''<p>Tu abuela guarda 1000 € en casa durante 5 años con una inflación del 3 % anual. ¿Cuánto valen en euros de hoy?</p>''',
             sol=r'''<p>Los precios suben 1,03⁵ = 1,159. Valor real = 1000 / 1,159 ≈ <b>863 €</b>: ha perdido casi un 14 % de poder de compra sin tocar el dinero.</p>'''),
        dict(t='Interés real', enun=r'''<p>Un depósito da un 2,5 % anual y la inflación es del 3,5 %. ¿Ganas o pierdes?</p>''',
             sol=r'''<p>Tipo real ≈ 2,5 − 3,5 = <b>−1 %</b> (exacto: 1,025 / 1,035 − 1 = −0,97 %). En euros tienes más, pero <b>pierdes poder adquisitivo</b>.</p>'''),
    ],
    test=[
        dict(q='La inflación en España se mide con…', o=[
            ('El IPC', True, 'Índice de precios de consumo, del INE.'),
            ('El PIB', False, 'Mide producción.'),
            ('La EPA', False, 'Mide empleo.'),
            ('El IBEX', False, 'Es un índice bursátil.')]),
        dict(q='Si el BCE sube los tipos de interés, lo esperable es que…', o=[
            ('Se encarezcan los créditos y baje la inflación', True, 'Política restrictiva.'),
            ('Suba el consumo', False, 'Baja.'),
            ('Suba la inflación', False, 'Baja.'),
            ('Bajen las hipotecas variables', False, 'Suben.')]),
        dict(q='Con la inflación, ¿quién sale ganando?', o=[
            ('Quien tiene deudas a tipo fijo', True, 'La deuda pesa menos en términos reales.'),
            ('Quien guarda efectivo', False, 'Pierde.'),
            ('Quien cobra una renta fija', False, 'Pierde.'),
            ('Nadie', False, 'Los deudores ganan.')]),
        dict(q='El objetivo de inflación del BCE es…', o=[
            ('2 % a medio plazo', True, 'Estabilidad de precios.'),
            ('0 %', False, 'Demasiado cerca de la deflación.'),
            ('5 %', False, 'No.'),
            ('El que fije cada gobierno', False, 'Es independiente.')]),
    ],
    trucos=['Para valores a varios años usa potencias: (1 + i)ⁿ, no i · n.', 'Interés real ≈ nominal − inflación: si sale negativo, pierdes poder de compra.', 'Inflación baja = precios que suben poco, no que bajan.'],
    errores=['Restar la inflación de varios años sumando porcentajes.', 'Confundir inflación con precios altos.', 'Pensar que el Gobierno fija los tipos del BCE.'],
    videos=[('lIGXci_NXHQ', 'Qué es el IPC: la medición de la inflación', 'ECONOSUBLIME')],
    mas=r'''<p>El INE ofrece una calculadora de variación del IPC entre dos fechas. Comprueba cuánto han subido los precios desde el año en que naciste y calcula cuánto tendría que valer hoy tu paga para comprar lo mismo.</p>''',
)
