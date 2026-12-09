from svgs import *
from ._fig import tabla, caja


def figs():
    W, H = 460, 240
    b = arrow_defs()
    b += caja(160, 92, 140, 56, 'RIESGO', ['peligro × exposición', '× vulnerabilidad'], C5, 12)
    items = [(8, 8, 'Peligro', ['fenómeno: lluvia', 'torrencial, sismo'], C4), (312, 8, 'Exposición', ['personas y bienes', 'en la zona'], AC),
             (8, 176, 'Vulnerabilidad', ['fragilidad: viviendas', 'en ramblas'], C3), (312, 176, 'Prevención', ['ordenar el territorio,', 'alertas, educación'], C6)]
    for x, y, t, l, c in items:
        b += caja(x, y, 140, 56, t, l, c, 11)
    b += line(148, 50, 176, 90, MU, 1.5, None, True) + line(312, 50, 284, 90, MU, 1.5, None, True) + line(148, 190, 176, 150, MU, 1.5, None, True) + line(312, 190, 284, 150, MU, 1.5, None, True)
    f1 = svg(W, H, b, 'Componentes del riesgo')
    rows = [('Inundaciones', 'DANA, ramblas · riada de Santa Teresa (1879)', AC), ('Sequía', 'cíclica en el sureste', C4), ('Terremotos', 'Béticas · Lorca (2011)', C5),
            ('Incendios', 'verano, abandono rural', C3), ('Desertificación', 'erosión y sobreexplotación', C2), ('Olas de calor', 'más frecuentes con el cambio climático', C6)]
    f2 = tabla(rows, x2=135, size=12, label='Riesgos en España y en Murcia')
    return [('Cómo se forma un riesgo', f1, 'Un fenómeno natural se convierte en catástrofe cuando afecta a personas y bienes vulnerables; la prevención reduce el riesgo.'),
            ('Riesgos principales', f2, 'El sureste concentra riesgos de inundación, sequía, terremotos y desertificación.')]


T = dict(
    n=6, id='riesgos', titulo='Riesgos naturales, problemas ambientales y sostenibilidad', bloque='La sostenibilidad del medio físico', saberes=['B5'],
    objetivo='Explicar los riesgos naturales que afectan a España y a la Región de Murcia, los principales problemas ambientales y el cambio climático, y proponer actuaciones de prevención y desarrollo sostenible.',
    flash=[
        'Riesgo = peligro (fenómeno) × exposición × vulnerabilidad. Se reduce con prevención, ordenación del territorio y alerta temprana.',
        'Riesgos climáticos: inundaciones (DANA, ramblas), sequías, olas de calor y de frío, temporales. Geológicos: terremotos (Béticas), volcanes (Canarias), deslizamientos.',
        'Problemas ambientales: contaminación del aire, agua y suelo, sobreexplotación de acuíferos, pérdida de biodiversidad, incendios, desertificación, residuos.',
        'Cambio climático: aumento de temperaturas, más episodios extremos, subida del nivel del mar; mitigación (reducir emisiones) y adaptación.',
        'Desarrollo sostenible: satisfacer las necesidades actuales sin comprometer las futuras (Informe Brundtland, 1987); Agenda 2030 y ODS.',
    ],
    cero=[
        'Una lluvia fuerte en el campo vacío no es una catástrofe; en un barrio construido en una rambla, sí.',
        'Muchos riesgos aumentan por decisiones humanas: dónde construimos y cómo usamos el agua y el suelo.',
        'El cambio climático hace más frecuentes algunos fenómenos extremos.',
    ],
    fondo=[
        ('Riesgos naturales', r'''<p>Un <b>riesgo natural</b> es la probabilidad de que un fenómeno natural cause daños. Depende del <b>peligro</b> (intensidad y frecuencia del fenómeno), de la <b>exposición</b> (personas y bienes en la zona) y de la <b>vulnerabilidad</b> (su fragilidad). Las <b>inundaciones</b> son el riesgo que más daños causa en España: se producen por lluvias torrenciales (DANA otoñales en el levante), crecidas de ramblas y deshielos; la ocupación de cauces y llanuras de inundación las agrava. En Murcia es histórica la <b>riada de Santa Teresa</b> (1879); más recientemente, las DANA de 2019 en la Vega Baja y el Campo de Cartagena, y la de octubre de 2024 en Valencia mostraron su gravedad. La <b>sequía</b> es estructural en el sureste. Los <b>terremotos</b> se concentran en las Béticas y Pirineos: el de <b>Lorca</b> (11 de mayo de 2011) causó víctimas mortales y grandes daños. Canarias tiene riesgo <b>volcánico</b> (erupción de La Palma en 2021).</p>'''),
        ('Problemas ambientales', r'''<p>La <b>contaminación atmosférica</b> afecta a las ciudades (tráfico) y a áreas industriales. El <b>agua</b> sufre sobreexplotación de acuíferos, salinización y contaminación por nitratos (Mar Menor). El <b>suelo</b> padece erosión y <b>desertificación</b>, especialmente en el sureste, por clima árido, lluvias torrenciales, pérdida de vegetación y usos agrícolas intensivos. La <b>biodiversidad</b> se reduce por la destrucción de hábitats, los incendios forestales (agravados por el abandono rural y las olas de calor) y las especies invasoras. Los <b>residuos</b> y la presión urbanística sobre el litoral completan el cuadro. En la Sierra Minera de Cartagena-La Unión quedan residuos de la antigua minería con metales pesados.</p>'''),
        ('Cambio climático', r'''<p>El calentamiento global, causado sobre todo por las emisiones de gases de efecto invernadero (quema de combustibles fósiles), se manifiesta en España con temperaturas más altas, más noches tropicales y olas de calor, más sequías, posible aumento de lluvias torrenciales, subida y calentamiento del mar y retroceso de glaciares pirenaicos. Las respuestas son la <b>mitigación</b> (energías renovables, eficiencia, movilidad sostenible, sumideros de carbono) y la <b>adaptación</b> (gestión del agua, ordenación del litoral, ciudades con más sombra y vegetación). España tiene una Ley de Cambio Climático y Transición Energética (2021) y participa en los compromisos de la UE y del Acuerdo de París.</p>'''),
        ('Desarrollo sostenible', r'''<p>El <b>desarrollo sostenible</b> busca equilibrar crecimiento económico, bienestar social y protección ambiental. Herramientas: <b>evaluación de impacto ambiental</b> de los proyectos, ordenación del territorio (no construir en zonas inundables), espacios protegidos, <b>economía circular</b> (reducir, reutilizar, reciclar), educación ambiental y la <b>Agenda 2030</b> con sus 17 ODS.</p>
<div class="box trap"><b>Cuidado</b> Peligro y riesgo no son lo mismo: el peligro es el fenómeno; el riesgo incluye a quién y cómo afecta.</div>'''),
    ],
    reel='g-t6-riesgos', sim=('riesgo', 'Calcula el riesgo', 'Ajusta el peligro, la exposición y la vulnerabilidad de un barrio junto a una rambla y prueba medidas de prevención para ver cómo baja el riesgo.'),
    ejemplos=[
        dict(t='Inundaciones', enun=r'''<p>Explica por qué las inundaciones son el riesgo natural más grave en el sureste peninsular y propón tres medidas.</p>''',
             sol=r'''<p><b>Causas naturales</b>: lluvias torrenciales de otoño (DANA), relieve con fuertes pendientes cerca del mar, suelos poco protegidos por la vegetación y redes de ramblas que concentran el agua. <b>Causas humanas</b>: ocupación de cauces y llanuras de inundación, impermeabilización del suelo urbano, roturación de laderas. <b>Medidas</b>: no edificar en zonas inundables (mapas de riesgo), restaurar la vegetación de las cuencas y crear zonas de laminación, sistemas de alerta temprana y planes de emergencia, educación de la población.</p>'''),
        dict(t='Desertificación', enun=r'''<p>Define desertificación y explica por qué el sureste es vulnerable.</p>''',
             sol=r'''<p>Es la degradación de las tierras en zonas áridas, semiáridas y subhúmedas secas por factores climáticos y humanos, hasta perder su capacidad productiva. El sureste es vulnerable por su <b>aridez</b>, la <b>torrencialidad</b> de las lluvias, los <b>suelos</b> poco desarrollados, la pérdida histórica de <b>vegetación</b> y la <b>sobreexplotación</b> de acuíferos y suelos por la agricultura intensiva.</p>'''),
        dict(t='Sostenibilidad', enun=r'''<p>Propón tres medidas de adaptación al cambio climático para una ciudad como Murcia.</p>''',
             sol=r'''<p>Más <b>arbolado y zonas verdes</b> para reducir la isla de calor; <b>gestión del agua</b> con reutilización de aguas grises y pavimentos permeables; <b>edificios</b> con aislamiento y sombra, y refugios climáticos en olas de calor; además, mejorar el drenaje urbano ante lluvias torrenciales y fomentar el transporte público y la bicicleta (mitigación).</p>'''),
    ],
    test=[
        dict(q='El riesgo depende del peligro, la exposición y…', o=[
            ('La vulnerabilidad', True, 'Fragilidad de lo expuesto.'),
            ('La latitud', False, 'No.'),
            ('El caudal', False, 'No.'),
            ('La escala del mapa', False, 'No.')]),
        dict(q='En 2011 un terremoto causó graves daños en…', o=[
            ('Lorca', True, '11 de mayo de 2011.'),
            ('Cartagena', False, 'No.'),
            ('Granada', False, 'No.'),
            ('La Palma', False, 'Erupción volcánica en 2021.')]),
        dict(q='La desertificación es…', o=[
            ('La degradación de la tierra en zonas secas', True, 'Por clima y acción humana.'),
            ('El avance del desierto del Sahara', False, 'No exactamente.'),
            ('La falta de lluvia de un año', False, 'Eso es sequía.'),
            ('La salinidad del mar', False, 'No.')]),
        dict(q='Reducir emisiones con energías renovables es una medida de…', o=[
            ('Mitigación', True, 'Ataca la causa.'),
            ('Adaptación', False, 'Adaptarse a los efectos.'),
            ('Exposición', False, 'No.'),
            ('Vulnerabilidad', False, 'No.')]),
    ],
    trucos=['En toda pregunta de riesgos: causas naturales + causas humanas + medidas.', 'Mitigar = reducir causas; adaptar = convivir con los efectos.', 'Usa ejemplos murcianos con fecha: Santa Teresa 1879, Lorca 2011, DANA 2019.'],
    errores=['Decir que las inundaciones son solo naturales.', 'Confundir sequía (falta de agua temporal) con aridez (rasgo permanente).', 'Olvidar las medidas en una pregunta de problemas.'],
    videos=[('NId4Q5OWNBQ', 'Los paisajes naturales y el hombre. Los riesgos naturales', 'Carlos Mata')],
    mas=r'''<p>El <a href="https://www.miteco.gob.es/es/agua/temas/gestion-de-los-riesgos-de-inundacion/snczi.html" rel="noopener" target="_blank">Sistema Nacional de Cartografía de Zonas Inundables</a> muestra las zonas inundables de España. Busca tu municipio y comprueba si hay barrios en zonas de riesgo.</p>''',
)
