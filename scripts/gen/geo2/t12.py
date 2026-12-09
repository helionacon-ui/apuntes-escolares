from svgs import *
from ._fig import tabla, caja


def figs():
    W, H = 460, 230
    b = arrow_defs()
    b += caja(170, 85, 120, 60, 'Turismo', ['cerca de 94 M de', 'visitantes (2024)'], C5, 11.5)
    it = [(10, 10, 'Factores', ['clima, costa,', 'patrimonio, precios'], C6), (330, 10, 'Modalidades', ['sol y playa, cultural,', 'rural, congresos'], AC),
          (10, 165, 'Efectos +', ['empleo, divisas,', 'infraestructuras'], C6), (330, 165, 'Efectos −', ['estacionalidad, presión', 'en agua, vivienda, costa'], C4)]
    for x, y, t, l, c in it:
        b += caja(x, y, 120, 56, t, l, c, 10.5)
    b += line(130, 45, 168, 92, MU, 1.5, None, True) + line(330, 45, 292, 92, MU, 1.5, None, True) + line(168, 140, 130, 180, MU, 1.5, None, True) + line(292, 140, 330, 180, MU, 1.5, None, True)
    f1 = svg(W, H, b, 'El turismo en España')
    rows = [('Carretera', 'red radial + autovías; domina personas y mercancías', AC), ('Ferrocarril', 'alta velocidad; AVE a Murcia desde 2022', C6), ('Marítimo', 'puertos: Algeciras, Valencia, Barcelona, Cartagena', C3),
            ('Aéreo', 'Madrid-Barajas; aeropuerto de Corvera (2019)', C5), ('Corredores', 'Mediterráneo y Atlántico (red transeuropea)', C4)]
    f2 = tabla(rows, x2=105, size=12, label='Sistema de transporte')
    return [('El turismo, motor de los servicios', f1, 'España es una de las primeras potencias turísticas del mundo; en 2024 recibió cerca de 94 millones de turistas internacionales.'),
            ('El sistema de transporte', f2, 'La red, tradicionalmente radial desde Madrid, se completa con corredores periféricos como el Mediterráneo.')]


T = dict(
    n=12, id='servicios', titulo='Los servicios, el turismo y los desequilibrios territoriales', bloque='La ordenación del territorio', saberes=['C5', 'A2'],
    objetivo='Explicar la terciarización de la economía española, el sistema de transporte, el comercio y el turismo, y analizar los desequilibrios territoriales y las políticas para corregirlos en España y en la Unión Europea.',
    flash=[
        'Terciarización: el sector servicios concentra la mayor parte del empleo y del PIB (en torno a tres cuartas partes).',
        'Transporte: red radial de carreteras y ferrocarril con centro en Madrid; alta velocidad; puertos y aeropuertos; corredores Mediterráneo y Atlántico.',
        'Turismo: cerca de 94 millones de turistas internacionales en 2024; sol y playa, cultural, rural; problemas de estacionalidad, presión ambiental y turistificación.',
        'Comercio: interior (pequeño comercio, grandes superficies, comercio electrónico) y exterior (UE principal socio; exportación agroalimentaria murciana).',
        'Desequilibrios: diferencias de renta, población y servicios entre comunidades y entre litoral-interior; corrección con políticas de cohesión.',
    ],
    cero=[
        'Los servicios no producen objetos: ofrecen transporte, comercio, sanidad, educación, turismo…',
        'Hoy casi tres de cada cuatro trabajadores en España trabajan en servicios.',
        'Pero no todos los territorios tienen las mismas oportunidades: hay regiones más ricas y otras que se vacían.',
    ],
    fondo=[
        ('Terciarización', r'''<p>La <b>terciarización</b> es el aumento del peso de los servicios en el empleo y la producción. En España el sector terciario supera las tres cuartas partes del empleo. Sus causas son el aumento del nivel de vida, el Estado del bienestar (sanidad, educación, servicios sociales), el turismo, la externalización de servicios por las empresas y las nuevas tecnologías. Se distinguen servicios <b>públicos</b> y <b>privados</b>, a las <b>personas</b> y a las <b>empresas</b>. Su distribución territorial es desigual: se concentran en las grandes ciudades.</p>'''),
        ('Transporte y comercio', r'''<p>La red de transportes española tuvo un trazado <b>radial</b> desde Madrid (carreteras desde el siglo XVIII, ferrocarril desde el XIX), con un ancho de vía distinto del europeo. Desde los años ochenta se han construido autovías y una de las mayores redes de <b>alta velocidad</b> del mundo; la alta velocidad llegó a Murcia en diciembre de 2022. Los <b>puertos</b> mueven la mayor parte del comercio exterior (Algeciras, Valencia y Barcelona en contenedores; Cartagena destaca en graneles energéticos). El <b>aeropuerto</b> internacional de la Región de Murcia, en Corvera, funciona desde 2019. La UE impulsa los <b>corredores</b> Mediterráneo y Atlántico de la red transeuropea. El <b>comercio</b> interior combina pequeño comercio, grandes superficies periféricas y comercio electrónico; el exterior se dirige sobre todo a la <b>UE</b>.</p>'''),
        ('Turismo', r'''<p>El turismo de masas empezó en los años sesenta (sol y playa en el Mediterráneo, Baleares y Canarias). Factores: clima, costas, patrimonio, precios, cercanía a Europa, infraestructuras y seguridad. Hoy España es una de las primeras potencias turísticas mundiales, con modalidades de <b>sol y playa</b>, <b>cultural</b> y urbano, <b>rural</b> y de naturaleza, de congresos, deportivo y de cruceros. En la Región de Murcia destacan La Manga y el Mar Menor, la costa de Águilas y Mazarrón, el patrimonio de Cartagena (Teatro Romano, puerto de cruceros), Murcia, Lorca y Caravaca. <b>Efectos</b>: empleo, entrada de divisas, mejora de infraestructuras; pero también <b>estacionalidad</b>, empleo precario, consumo de agua y de suelo, urbanización del litoral y, en algunas ciudades, <b>turistificación</b> y subida del precio de la vivienda. El turismo sostenible busca desestacionalizar y repartir mejor los beneficios.</p>'''),
        ('Desequilibrios territoriales', r'''<p>Existen grandes <b>desequilibrios</b> entre comunidades (PIB por habitante, paro, población, servicios), entre <b>litoral e interior</b> y entre <b>campo y ciudad</b>. Se explican por factores físicos, la historia económica (industrialización periférica), las infraestructuras y la concentración de servicios. Para corregirlos actúan el <b>Estado</b> (Fondo de Compensación Interterritorial, financiación autonómica, estrategias contra el reto demográfico), las <b>comunidades autónomas</b> y la <b>Unión Europea</b> (política de cohesión, FEDER, desarrollo rural). Medir bien los desequilibrios con datos y mapas es una de las tareas de la geografía.</p>
<div class="box trap"><b>Cuidado</b> Terciarización no es lo mismo que desindustrialización, aunque a veces vayan juntas: los servicios también crecen porque crece el bienestar.</div>'''),
    ],
    reel='g-t12-servicios', sim=('turismo', 'Índice de función turística', 'Introduce plazas turísticas y población de un municipio y calcula su índice de función turística; compara municipios del litoral y del interior.'),
    ejemplos=[
        dict(t='Función turística', enun=r'''<p>Un municipio costero tiene 18 000 habitantes y 45 000 plazas turísticas (hoteles, apartamentos y campings). Calcula el índice de función turística (plazas / habitantes × 100) y coméntalo.</p>''',
             sol=r'''<p>IFT = 45 000 / 18 000 × 100 = <b>250</b>. Hay 2,5 plazas por habitante: municipio de función turística <b>muy alta</b>, dependiente del turismo de sol y playa. En verano la población real se multiplica: presión sobre el agua, los residuos, el tráfico y los servicios; en invierno, muchas viviendas vacías (estacionalidad).</p>'''),
        dict(t='Transporte', enun=r'''<p>¿Por qué es importante el corredor mediterráneo para la Región de Murcia?</p>''',
             sol=r'''<p>Porque conecta por ferrocarril el sureste con el levante, Cataluña y Europa, uniendo zonas muy pobladas y exportadoras. Para Murcia, gran exportadora agroalimentaria, permitiría transportar mercancías en tren hacia Europa con menos costes y emisiones que por carretera, y conectar mejor el puerto de Cartagena. También mejora la movilidad de viajeros y corrige el modelo radial.</p>'''),
        dict(t='Desequilibrios', enun=r'''<p>Explica dos causas de los desequilibrios territoriales en España y dos políticas para corregirlos.</p>''',
             sol=r'''<p><b>Causas</b>: la industrialización se concentró en unas pocas regiones (Cataluña, País Vasco, Madrid) y atrajo población y capital; el interior, con condiciones físicas más duras y mal comunicado, perdió población con el éxodo rural. <b>Políticas</b>: fondos europeos de cohesión (FEDER) y Fondo de Compensación Interterritorial para infraestructuras; estrategias contra la despoblación (servicios públicos, conectividad digital, incentivos a empresas en zonas rurales).</p>'''),
    ],
    test=[
        dict(q='El sector que más empleo genera en España es…', o=[
            ('El terciario', True, 'Servicios.'),
            ('El primario', False, 'No.'),
            ('El secundario', False, 'No.'),
            ('La construcción', False, 'No.')]),
        dict(q='La alta velocidad llegó a Murcia en…', o=[
            ('2022', True, 'Diciembre de 2022.'),
            ('1992', False, 'Madrid-Sevilla.'),
            ('2008', False, 'No.'),
            ('2019', False, 'Apertura del aeropuerto de Corvera.')]),
        dict(q='La estacionalidad turística es…', o=[
            ('La concentración del turismo en unas épocas del año', True, 'Sobre todo verano.'),
            ('La llegada de turistas extranjeros', False, 'No.'),
            ('El turismo de naturaleza', False, 'No.'),
            ('El precio de los hoteles', False, 'No.')]),
        dict(q='El Fondo de Compensación Interterritorial es una política…', o=[
            ('Estatal para reducir desequilibrios', True, 'Recogida en la Constitución.'),
            ('Europea agraria', False, 'Esa es la PAC.'),
            ('Municipal', False, 'No.'),
            ('Turística', False, 'No.')]),
    ],
    trucos=['Turismo: factores, modalidades, efectos positivos y negativos, propuestas sostenibles.', 'Transporte: modelo radial → corredores.', 'Desequilibrios: causas + políticas de España y UE.'],
    errores=['Olvidar los efectos negativos del turismo.', 'Decir que la red de transporte es solo radial: hoy se completan corredores.', 'Confundir comercio interior y exterior.'],
    videos=[('q3gqrm3Ukf4', 'Tutorial del sistema de transporte español', 'José Luis Redondo')],
    mas=r'''<p>El <a href="https://www.ine.es/" rel="noopener" target="_blank">INE</a> publica cada mes la estadística Frontur de llegadas de turistas internacionales. Compara los datos de verano e invierno para ver la estacionalidad.</p>''',
)
