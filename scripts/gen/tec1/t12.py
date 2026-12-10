from svgs import *
from ._fig import tabla, flujo


def figs():
    rows = [('Solar fotovoltaica', 'luz → electricidad en células de silicio', C3), ('Eólica', 'viento → turbina → generador', C2),
            ('Hidráulica', 'agua embalsada → turbina; también almacena (bombeo)', AC), ('Ciclo combinado', 'gas natural: turbina de gas + de vapor', C4),
            ('Nuclear', 'fisión del uranio → vapor → turbina', C5), ('Biomasa', 'restos orgánicos → combustión o biogás', C6)]
    f1 = tabla(rows, x2=158, size=12, label='Fuentes de energía eléctrica')
    f2 = flujo([('Generación', ['centrales', '6–20 kV'], C4), ('Elevación', ['subestación', 'transformador'], C3), ('Transporte', ['400 y 220 kV'], AC),
                ('Distribución', ['media tensión', '(p. ej. 20 kV)'], C2), ('Consumo', ['230 / 400 V'], C6)], 'Del generador al enchufe', bw=96, gap=20, h=62, size=11)
    return [('Fuentes de energía', f1, 'Las renovables no se agotan a escala humana y apenas emiten CO₂ al funcionar, pero algunas dependen del tiempo: hace falta almacenamiento y una red flexible.'),
            ('Red eléctrica', f2, 'Se transporta a muy alta tensión para que la intensidad sea pequeña y se pierda poca energía por efecto Joule en los cables.')]


T = dict(
    n=12, id='energia', titulo='Energía: sistemas, mercado y consumo responsable', bloque='Tecnología sostenible', saberes=['G1'],
    objetivo='Describir cómo se genera, transporta y distribuye la energía eléctrica, comparar fuentes renovables y no renovables, entender la factura eléctrica y la etiqueta energética, y calcular consumos y ahorros en una vivienda.',
    flash=[
        'Energía (kWh) = potencia (kW) × tiempo (h). La factura cobra la potencia contratada y la energía consumida.',
        'Rendimiento η = energía útil / energía consumida.',
        'Transporte a alta tensión (400 y 220 kV): menos intensidad, menos pérdidas (P = I² · R).',
        'Etiqueta energética: de A (más eficiente) a G.',
        'Ahorro: aislar, apagar el modo de espera, usar LED y bombas de calor, desplazar consumos a horas baratas.',
    ],
    cero=[
        'La electricidad que usas se produce en centrales y viaja por la red hasta tu casa.',
        'Cada aparato gasta según su potencia y el tiempo que está encendido.',
        'Ahorrar energía es ahorrar dinero y reducir emisiones.',
    ],
    fondo=[
        ('Fuentes y centrales', r'''<p>Casi todas las centrales mueven un <b>generador</b> con una turbina: de vapor (carbón, nuclear, biomasa, solar térmica), de gas, hidráulica o eólica. La <b>fotovoltaica</b> es la excepción: convierte la luz directamente en corriente continua, que un inversor pasa a alterna. Las fuentes <b>no renovables</b> (carbón, petróleo, gas, uranio) se agotan y las fósiles emiten CO₂; las <b>renovables</b> (sol, viento, agua, biomasa) se regeneran. La Región de Murcia tiene mucha radiación solar y numerosas plantas fotovoltaicas, y en el valle de Escombreras, en Cartagena, hay centrales de ciclo combinado de gas. Como el sol y el viento varían, la red necesita <b>almacenamiento</b> (bombeo hidráulico, baterías) y centrales que puedan ajustar su producción.</p>'''),
        ('Transporte, distribución y mercado', r'''<p>Los generadores producen a media tensión; en la subestación de la central un transformador la eleva a <b>400 o 220 kV</b> para el transporte: para la misma potencia, a más tensión menos intensidad y menos pérdidas (P pérdidas = I² · R). Cerca de los consumidores se reduce por escalones hasta la <b>distribución</b> en media tensión y, en los transformadores de barrio, a <b>230 V</b> (monofásica) o <b>400 V</b> (trifásica). En España la red de transporte la gestiona un operador del sistema que equilibra en cada instante producción y demanda. La electricidad se compra y vende en un <b>mercado mayorista</b> diario por horas: por eso su precio cambia a lo largo del día.</p>'''),
        ('La factura y la instalación de casa', r'''<p>La factura tiene un <b>término de potencia</b> (los kW contratados, que se pagan aunque no se consuma; si se supera, salta el interruptor de control de potencia) y un <b>término de energía</b> (los kWh consumidos, con precios que pueden variar por tramos horarios), más el impuesto eléctrico, el alquiler del contador y el IVA. La instalación interior parte del cuadro general con el <b>interruptor general</b>, el <b>diferencial</b> (protege a las personas: corta si hay fugas a tierra) y los <b>magnetotérmicos</b> (protegen cada circuito de sobrecargas y cortocircuitos). Otros suministros domésticos son el agua y el gas, con sus propios contadores y facturas.</p>
<div class="box trap"><b>Cuidado</b> Un aparato de 2000 W encendido media hora consume 1 kWh, lo mismo que uno de 100 W encendido 10 horas: importa la potencia y también el tiempo.</div>'''),
        ('Consumo responsable y eficiencia', r'''<p>La <b>etiqueta energética</b> europea clasifica los electrodomésticos de A (más eficiente) a G e indica el consumo anual estimado. Medidas de ahorro: iluminación <b>LED</b> (consume mucho menos que una incandescente para la misma luz), <b>bomba de calor</b> para climatizar (da más energía térmica que la eléctrica que consume), buen <b>aislamiento</b> y ventanas, evitar el modo de espera, lavar en frío, ajustar el termostato (cada grado de más en calefacción o de menos en refrigeración se nota) y desplazar consumos a las horas baratas. El <b>autoconsumo</b> fotovoltaico, en tejados de viviendas o comunidades, aprovecha el sol de la Región para producir parte de la electricidad que se usa.</p>'''),
    ],
    reel='tec1-t12-energia', sim=('factura', 'Consumo de una vivienda', 'Ajusta las horas de uso de cada aparato y el precio del kWh: calcula la energía mensual, el coste aproximado y la potencia si todo funcionara a la vez.'),
    ejemplos=[
        dict(t='Consumo mensual', enun=r'''<p>En una casa: frigorífico (consumo medio 40 W las 24 h), 6 bombillas LED de 8 W durante 5 h, televisor de 90 W durante 3 h y horno de 2200 W media hora. Calcula la energía al mes (30 días) y el coste a 0,15 €/kWh (precio orientativo).</p>''',
             sol=r'''<p>Frigorífico: 0,96 kWh/día. LED: 6 · 8 · 5 = 0,24 kWh. Tele: 0,27 kWh. Horno: 1,1 kWh. Total: 2,57 kWh/día → <b>77,1 kWh/mes</b>. Coste del término de energía ≈ <b>11,57 €</b> (sin potencia, impuestos ni IVA).</p>'''),
        dict(t='Cambiar a LED', enun=r'''<p>Se cambian 10 bombillas incandescentes de 60 W por LED de 8 W que dan la misma luz. Si están encendidas 4 h al día, ¿cuánto se ahorra al año a 0,15 €/kWh? Cada LED cuesta 3 €.</p>''',
             sol=r'''<p>Ahorro de potencia: 10 · 52 = 520 W. Al año: 0,52 · 4 · 365 = <b>759 kWh</b> → ≈ <b>114 €</b>. La inversión (30 €) se recupera en unos 3 meses.</p>'''),
        dict(t='Pérdidas en el transporte', enun=r'''<p>Se quieren transportar 100 MW por una línea de 5 Ω de resistencia. Compara las pérdidas a 20 kV y a 400 kV (cálculo simplificado, P = V · I).</p>''',
             sol=r'''<p>A 20 kV: I = 100·10⁶ / 20·10³ = 5000 A; pérdidas = 5 · 5000² = 125 MW: ¡más que lo transportado, imposible! A 400 kV: I = 250 A; pérdidas = 5 · 250² = <b>0,31 MW</b> (0,3 %). Por eso se eleva la tensión.</p>'''),
    ],
    test=[
        dict(q='Un aparato de 1500 W funcionando 2 horas consume…', o=[
            ('3 kWh', True, '1,5 kW · 2 h.'),
            ('3000 kWh', False, 'Son Wh.'),
            ('750 Wh', False, 'Has dividido.'),
            ('1,5 kWh', False, 'Falta multiplicar por 2 h.')]),
        dict(q='¿Por qué se transporta la electricidad a muy alta tensión?', o=[
            ('Para que la intensidad y las pérdidas sean pequeñas', True, 'P = I² · R.'),
            ('Porque así va más rápida', False, 'No.'),
            ('Porque las centrales generan a 400 kV', False, 'Generan a media tensión y se eleva.'),
            ('Por seguridad', False, 'La alta tensión es más peligrosa.')]),
        dict(q='En el cuadro eléctrico, el diferencial…', o=[
            ('Corta si hay una fuga de corriente a tierra', True, 'Protege a las personas.'),
            ('Mide el consumo', False, 'Eso es el contador.'),
            ('Protege de sobrecargas', False, 'Eso es el magnetotérmico.'),
            ('Eleva la tensión', False, 'No.')]),
        dict(q='En la factura, el término de potencia se paga…', o=[
            ('Aunque no se consuma nada', True, 'Por tener la potencia disponible.'),
            ('Solo si se supera la potencia', False, 'Se paga siempre.'),
            ('Por cada kWh', False, 'Eso es el término de energía.'),
            ('Una vez al año', False, 'Va en cada factura.')]),
    ],
    trucos=['Pasa los W a kW antes de multiplicar por las horas.', 'Para comparar aparatos, calcula los kWh al año: así ves qué pesa más en la factura.', 'Recuerda: el que más consume no es siempre el más potente, sino el que más horas funciona.'],
    errores=['Confundir kW (potencia) con kWh (energía).', 'Pensar que la potencia contratada es lo que se consume.', 'Olvidar los consumos continuos, como el frigorífico o el modo de espera.'],
    videos=[('aINlFT1m-sM', 'Tipos de energías: renovables y no renovables', 'Smile and Learn - Español')],
    mas=r'''<p>Busca la etiqueta energética del frigorífico o la lavadora de tu casa y calcula cuánto cuestan al año con el consumo que indica. Con un medidor de consumo de enchufe (barato y sin conexión a internet) puedes medir lo que gasta de verdad un aparato en modo de espera.</p>''',
)
