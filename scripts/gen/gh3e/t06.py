from svgs import *
from ._fig import tabla


def figs():
    rows = [('Comercio', 'interior y exterior; tiendas, internet', AC), ('Transporte', 'carretera, ferrocarril, marítimo (puerto de Cartagena), aéreo', C2), ('Turismo', 'sol y playa, cultural, rural, de congresos', C3),
            ('Servicios públicos', 'educación, sanidad, justicia, seguridad', C4), ('Finanzas', 'bancos y seguros', C5), ('TIC', 'telecomunicaciones e internet', C6)]
    f1 = tabla(rows, x2=140, size=12.5, label='El sector terciario')
    rows2 = [('Globalización', 'el mundo como un mercado conectado', AC), ('Causas', 'transporte barato, internet, acuerdos comerciales', C2), ('Ventajas', 'más intercambio, tecnología e información', C6),
             ('Inconvenientes', 'desigualdad, deslocalización, impacto ambiental', C4), ('Indicadores', 'PIB por habitante e IDH (salud, educación, renta)', C5), ('Agenda 2030', '17 Objetivos de Desarrollo Sostenible', C3)]
    f2 = tabla(rows2, x2=130, size=12.5, label='Globalización y desarrollo')
    return [('Servicios', f1, 'El sector terciario es hoy el principal en empleo y riqueza en España.'),
            ('Un mundo conectado', f2, 'El IDH combina esperanza de vida, educación y renta.')]


T = dict(
    n=6, id='servicios-globalizacion', titulo='Servicios, turismo y globalización', bloque='Retos del mundo actual', saberes=['A1', 'A4'],
    objetivo='Clasificar las actividades del sector terciario, analizar el turismo y el transporte en España y en la Región, explicar la globalización y medir las desigualdades con indicadores como el IDH.',
    flash=[
        'Terciario: comercio, transporte, turismo, servicios públicos, finanzas, TIC.',
        'España recibió más de 90 millones de turistas internacionales en 2024.',
        'Globalización: economías interconectadas por el comercio, las finanzas y la información.',
        'IDH: índice de desarrollo humano (salud, educación y renta).',
        'ODS: 17 objetivos de la ONU para 2030.',
    ],
    cero=[
        'Los servicios no fabrican objetos: atienden necesidades de las personas.',
        'Tu móvil se diseña en un país, se monta en otro y se vende en todo el mundo.',
        'No todos los países se benefician igual de la globalización.',
    ],
    fondo=[
        ('Comercio y transporte', r'''<p>El comercio exterior de la Región se apoya en el <b>puerto de Cartagena</b> (graneles, petróleo, contenedores) y en el transporte por carretera de frutas y hortalizas a Europa. El <b>comercio electrónico</b> crece y cambia el pequeño comercio. El aeropuerto internacional de la Región está en Corvera.</p>'''),
        ('Turismo', r'''<p>España es una potencia turística mundial. En la Región predominan el turismo de <b>sol y playa</b> (La Manga, Mazarrón, Águilas), el <b>cultural</b> (Cartagena, Murcia, Lorca, Caravaca de la Cruz, ciudad santa con año jubilar) y el <b>rural</b>. El turismo crea empleo, pero también estacionalidad, presión sobre el agua y la costa y subida del precio de la vivienda.</p>'''),
        ('Globalización y desigualdad', r'''<p>La <b>globalización</b> se acelera desde 1990 con internet, el transporte en contenedores y la apertura de mercados. Aumenta la riqueza total, pero también las desigualdades entre países y dentro de ellos. El <b>IDH</b> mide el desarrollo de forma más completa que el PIB. Organismos como la ONU, la OMC o el FMI y la Unión Europea intentan regularla; el <b>comercio justo</b> y el consumo responsable son respuestas ciudadanas.</p>
<div class="box trap"><b>Cuidado</b> Un PIB alto no garantiza que toda la población viva bien: hay que mirar también la distribución.</div>'''),
    ],
    reel='gh3-t6-servicios', sim=('turismo', 'Índice de función turística', 'Escribe las plazas turísticas y los habitantes de un municipio: verás su índice de función turística y la presión en temporada alta.'),
    ejemplos=[
        dict(t='Clasificar', enun='Clasifica en el sector terciario: médico del hospital Virgen de la Arrixaca, conductor de camión, guía turística, programadora de videojuegos.',
             sol='<p>Todos prestan servicios.</p><p class="sol-ok">Servicios públicos (sanidad), transporte, turismo y TIC (algunos lo incluyen en el cuaternario).</p>'),
        dict(t='Globalización', enun='Pon un ejemplo de producto globalizado que uses a diario y explica por qué lo es.',
             sol='<p>Diseño, fabricación y venta en países distintos.</p><p class="sol-ok">Unas zapatillas: diseñadas en EE. UU., fabricadas en Vietnam con materiales de varios países y vendidas en todo el mundo.</p>'),
        dict(t='IDH', enun='¿Por qué el IDH es mejor indicador de desarrollo que el PIB por habitante?',
             sol='<p>Incluye más dimensiones.</p><p class="sol-ok">Porque añade la salud (esperanza de vida) y la educación a la renta.</p>'),
    ],
    test=[
        dict(q='El turismo pertenece al sector…', o=[
            ('terciario', True, 'Es un servicio.'),
            ('primario', False, 'No.'),
            ('secundario', False, 'No.'),
            ('cuaternario', False, 'No.')]),
        dict(q='El IDH tiene en cuenta…', o=[
            ('salud, educación y renta', True, 'Tres dimensiones.'),
            ('solo el PIB', False, 'No.'),
            ('el número de turistas', False, 'No.'),
            ('la superficie', False, 'No.')]),
        dict(q='Una consecuencia negativa del turismo masivo es…', o=[
            ('la subida del precio de la vivienda', True, 'Pisos turísticos y segunda residencia.'),
            ('más empleo', False, 'Es positiva.'),
            ('conservar el patrimonio', False, 'Es positiva.'),
            ('nada', False, 'Tiene impactos.')]),
        dict(q='Los ODS son…', o=[
            ('17 objetivos de la ONU para 2030', True, 'Agenda 2030.'),
            ('impuestos europeos', False, 'No.'),
            ('empresas multinacionales', False, 'No.'),
            ('organismos financieros', False, 'No.')]),
    ],
    trucos=['Servicio = no se fabrica, se presta.', 'Ventajas e inconvenientes siempre en pareja.', 'PIB mide riqueza; IDH, bienestar.'],
    errores=['Pensar que la globalización solo es económica.', 'Confundir PIB y PIB por habitante.', 'Olvidar los servicios públicos.'],
    videos=[('p7Hwvx9HqFs', 'La globalización: concepto, tipos, ventajas e inconvenientes', 'Geo Mundo')],
    mas=r'''<p>Elige un producto de tu casa y rastrea su origen (etiqueta, web del fabricante). Dibuja en un mapa el recorrido de sus componentes y escribe una conclusión sobre la globalización.</p>''',
)
