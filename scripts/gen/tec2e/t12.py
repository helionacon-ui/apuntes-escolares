from svgs import *
from ._fig import tabla, rejilla


def figs():
    f1 = rejilla(['Renovable', 'Ejemplo en la Región'], [('Solar fotovoltaica', ['sí', 'huertas solares, tejados']), ('Eólica', ['sí', 'aerogeneradores']), ('Hidráulica', ['sí', 'embalses del Segura']),
                                                          ('Gas natural', ['no', 'ciclo combinado (Escombreras)']), ('Petróleo', ['no', 'refinería (Escombreras)'])],
                 w0=120, cw=150, rh=26, size=12, label='Fuentes de energía')
    rows = [('Reducir', 'consumir menos: LED, apagar en espera', AC), ('Reutilizar', 'dar otra vida a objetos y piezas', C2), ('Reparar', 'alargar la vida útil de los aparatos', C3),
            ('Reciclar', 'RAEE: punto limpio para aparatos eléctricos', C4), ('Ecodiseño', 'pensar en el final del producto desde el principio', C6)]
    f2 = tabla(rows, x2=110, size=12, label='Economía circular')
    return [('Energía', f1, 'Murcia tiene muchas horas de sol: la fotovoltaica crece en tejados y campos.'),
            ('Economía circular', f2, 'El mejor residuo es el que no se genera.')]


T = dict(
    n=12, id='sostenible', titulo='Tecnología sostenible: energía y economía circular', bloque='Tecnología sostenible', saberes=['D1'],
    objetivo='Comparar fuentes de energía renovables y no renovables, calcular el consumo eléctrico de una vivienda, proponer medidas de ahorro y aplicar la economía circular y los ODS a los proyectos tecnológicos.',
    flash=[
        'Renovables: solar, eólica, hidráulica, biomasa. No renovables: petróleo, gas, carbón, nuclear.',
        'Energía consumida E = P · t (kWh).',
        'Ahorro: LED, aparatos eficientes (etiqueta energética), evitar el modo de espera.',
        'Economía circular: reducir, reutilizar, reparar, reciclar.',
        'Residuos electrónicos (RAEE): al punto limpio.',
    ],
    cero=[
        'Toda la tecnología necesita energía y materiales.',
        'Algunas fuentes se agotan y contaminan; otras se renuevan.',
        'Diseñar pensando en el planeta también es tecnología.',
    ],
    fondo=[
        ('Fuentes de energía', r'''<p>Las <b>no renovables</b> (petróleo, gas, carbón, uranio) se agotan y las fósiles emiten CO₂. Las <b>renovables</b> se regeneran: <b>solar</b> fotovoltaica (paneles que convierten la luz en electricidad), <b>eólica</b>, <b>hidráulica</b>, <b>biomasa</b>. La Región de Murcia, con muchas horas de sol, tiene un gran potencial fotovoltaico; en el valle de Escombreras (Cartagena) hay instalaciones energéticas de gas y petróleo.</p>'''),
        ('Consumo responsable', r'''<p>La energía que gasta un aparato es E = P · t. La <b>etiqueta energética</b> (de la A, más eficiente, a la G) ayuda a elegir. Medidas: iluminación LED, apagar en lugar de dejar en espera, ajustar el aire acondicionado a 26 °C en verano, aprovechar las horas en que la electricidad es más barata y el autoconsumo con paneles solares.</p>'''),
        ('Economía circular y ODS', r'''<p>Frente al modelo «usar y tirar», la <b>economía circular</b> mantiene los materiales en uso: <b>ecodiseño</b> (piezas desmontables, materiales reciclables), <b>reparación</b>, <b>reutilización</b> y <b>reciclaje</b>. Los aparatos eléctricos y electrónicos (<b>RAEE</b>) contienen metales valiosos y sustancias contaminantes: van al punto limpio. Los <b>Objetivos de Desarrollo Sostenible</b> (ODS 7, energía asequible y no contaminante; ODS 12, producción y consumo responsables) orientan los proyectos.</p>
<div class="box trap"><b>Cuidado</b> El modo de espera parece no gastar, pero sumando todos los aparatos de una casa puede ser una parte notable de la factura.</div>'''),
    ],
    reel='te2-t12-sostenible', sim=('factura', 'Consumo de una vivienda', 'Ajusta las horas de uso de cada aparato y el precio del kWh: verás la energía mensual, el coste aproximado y qué aparato pesa más.'),
    ejemplos=[
        dict(t='Consumo', enun='Diez bombillas de 60 W se cambian por LED de 8 W. Si están encendidas 4 h al día, ¿cuánta energía se ahorra al mes?',
             sol='<p>Ahorro de potencia: 10 × 52 = 520 W. Energía: 0,52 kW × 4 h × 30 = 62,4 kWh al mes.</p><p class="sol-ok">62,4 kWh.</p>'),
        dict(t='Clasificar', enun='Clasifica: placas solares de un tejado de Lorca, central de ciclo combinado, parque eólico, caldera de gasóleo.',
             sol='<p>Renovables: placas solares y parque eólico. No renovables: ciclo combinado (gas) y caldera de gasóleo.</p><p class="sol-ok">Dos y dos.</p>'),
        dict(t='Circular', enun='Propón tres medidas de economía circular para un móvil viejo.',
             sol='<p>Repararlo (batería, pantalla); reutilizarlo como cámara o reproductor; si no sirve, llevarlo al punto limpio para reciclar sus materiales.</p><p class="sol-ok">Reparar, reutilizar, reciclar.</p>'),
    ],
    test=[
        dict(q='Es una fuente renovable…', o=[
            ('la solar', True, 'Se regenera.'),
            ('el gas natural', False, 'Fósil.'),
            ('el carbón', False, 'Fósil.'),
            ('el uranio', False, 'Se agota.')]),
        dict(q='Un aparato de 2000 W durante 3 horas gasta…', o=[
            ('6 kWh', True, '2 kW × 3 h.'),
            ('6000 kWh', False, 'Unidades.'),
            ('0,6 kWh', False, 'No.'),
            ('2 kWh', False, 'No.'),
        ]),
        dict(q='Los RAEE son…', o=[
            ('residuos de aparatos eléctricos y electrónicos', True, 'Al punto limpio.'),
            ('una fuente de energía', False, 'No.'),
            ('un tipo de batería', False, 'No.'),
            ('envases de plástico', False, 'Van al amarillo.')]),
        dict(q='En la etiqueta energética, la clase más eficiente es…', o=[
            ('A', True, 'De la A a la G.'),
            ('G', False, 'La menos eficiente.'),
            ('D', False, 'Intermedia.'),
            ('Z', False, 'No existe.')]),
    ],
    trucos=['kW × h = kWh.', 'Etiqueta A = mejor.', 'Reducir antes que reciclar.'],
    errores=['Confundir potencia (W) con energía (kWh).', 'Tirar pilas y móviles a la basura normal.', 'Pensar que reciclar lo resuelve todo.'],
    videos=[('aINlFT1m-sM', 'Tipos de energías: renovables y no renovables', 'Smile and Learn - Español')],
    mas=r'''<p>Lee la potencia de los aparatos del aula y propón un plan de ahorro con cálculo del ahorro mensual.</p>''',
)
