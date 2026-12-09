from svgs import *
from ._fig import tabla, eje


def figs():
    ev = [(1850, 'Cataluña y País Vasco', AC, 0), (1939, 'autarquía', C5, 1), (1959, 'Plan de Estabilización', C6, 0), (1964, 'polos de desarrollo', C3, 3),
          (1975, 'crisis y reconversión', C4, 2), (1986, 'entrada en la CEE', AC, 1), (2008, 'crisis financiera', C5, 0), (2020, 'transición verde', C6, 3)]
    f1 = eje(ev, 1840, 2030, w=540, label='Etapas de la industrialización española')
    rows = [('Renovables', 'eólica, solar, hidráulica: más de la mitad de la electricidad', C6), ('Gas natural', 'importado, centrales de ciclo combinado', AC), ('Nuclear', 'cierre previsto de las centrales', C3),
            ('Petróleo', 'importado; refinería de Escombreras', C4), ('Carbón', 'centrales casi todas cerradas', MU)]
    f2 = tabla(rows, x2=120, size=12, label='Fuentes de energía en España')
    return [('Etapas de la industria', f1, 'Industrialización tardía y concentrada, crecimiento en los años sesenta, crisis y reconversión, y modernización dentro de la UE.'),
            ('El modelo energético', f2, 'España depende del exterior en petróleo y gas, pero lidera la electricidad renovable: en 2024 más de la mitad de la generación fue renovable según Red Eléctrica.')]


T = dict(
    n=11, id='industria', titulo='La industria y la energía', bloque='La ordenación del territorio', saberes=['C5'],
    objetivo='Explicar los factores y etapas de la industria española, las áreas industriales actuales y la industria de la Región de Murcia, y analizar el modelo energético y la transición hacia las renovables.',
    flash=[
        'Factores de localización industrial: materias primas y energía, mano de obra, capital, mercado, transporte, políticas públicas; hoy, tecnología y conocimiento.',
        'Etapas: industrialización tardía (siglo XIX, Cataluña y País Vasco), autarquía, desarrollismo (1959-1975, polos de desarrollo), crisis y reconversión (1975-1985), integración en la CEE y globalización.',
        'Áreas: desarrolladas (Madrid, Barcelona, País Vasco), ejes en expansión (Mediterráneo, Ebro), áreas en declive y de industrialización inducida.',
        'Murcia: agroalimentaria (conservas, zumos), química y energía (Escombreras), naval (Cartagena) y mueble (Yecla).',
        'Energía: alta dependencia exterior de petróleo y gas; fuerte crecimiento de eólica y solar; transición energética y descarbonización.',
    ],
    cero=[
        'La industria transforma materias primas en productos: de la naranja al zumo, del petróleo a la gasolina.',
        'En España llegó más tarde que en otros países europeos y se concentró en pocas regiones.',
        'Hoy el reto es producir con energía limpia y con más tecnología.',
    ],
    fondo=[
        ('Factores y etapas', r'''<p>Los factores clásicos de localización son las <b>materias primas</b> y la <b>energía</b>, la <b>mano de obra</b>, el <b>capital</b>, el <b>mercado</b> y el <b>transporte</b>; hoy pesan más la tecnología, la cualificación, las comunicaciones y el entorno empresarial. La industrialización española fue <b>tardía</b> y <b>desigual</b>: en el siglo XIX se concentró en la industria textil catalana y la siderurgia vasca, mientras la minería (también la de la Sierra de Cartagena-La Unión) se explotaba a menudo con capital extranjero. Tras la Guerra Civil, la <b>autarquía</b> (INI) aisló la economía. El <b>Plan de Estabilización</b> (1959) abrió el país y dio paso al <b>desarrollismo</b> (1960-1975), con polos de desarrollo y fuerte crecimiento. La crisis del petróleo de 1973 golpeó a la siderurgia y a los astilleros: llegó la <b>reconversión industrial</b> (años ochenta). Con la entrada en la <b>CEE</b> (1986) la industria se modernizó y recibió inversión extranjera; la crisis de 2008 y la globalización provocaron <b>deslocalizaciones</b>.</p>'''),
        ('La industria actual', r'''<p>La industria aporta en torno al 15 % del PIB y busca más <b>innovación</b>, digitalización (industria 4.0) y <b>sostenibilidad</b>. Por sectores destacan la automoción, la agroalimentaria, la química y farmacéutica, la energía y los bienes de equipo. Espacialmente hay <b>áreas desarrolladas</b> (Madrid, Barcelona, País Vasco), <b>ejes de expansión</b> (corredor mediterráneo y valle del Ebro), áreas industriales en <b>declive</b> (antiguas zonas mineras y siderúrgicas) y áreas de industrialización inducida o escasa (interior). Los <b>parques tecnológicos</b> y los clústeres unen empresas, universidades y centros de investigación.</p>'''),
        ('La industria en la Región de Murcia', r'''<p>Destaca la <b>agroalimentaria</b> (conservas vegetales, zumos, transformados de frutas y hortalizas, en la Vega del Segura y Molina de Segura), ligada al regadío; el complejo <b>químico y energético</b> del valle de Escombreras en Cartagena (refinería, centrales eléctricas, terminal de gas natural licuado); la industria <b>naval</b> de Cartagena; y otras ramas como el mueble de Yecla. La Sierra Minera dejó una herencia de pasivos ambientales que se están recuperando.</p>'''),
        ('Energía y transición', r'''<p>España tiene escasos recursos fósiles y <b>depende del exterior</b> para el petróleo y el gas natural. El <b>carbón</b> nacional prácticamente se ha abandonado; la <b>nuclear</b> tiene un calendario de cierre; el <b>gas</b> alimenta centrales de ciclo combinado. Las <b>renovables</b> (hidráulica, eólica, solar fotovoltaica y termosolar) han crecido con fuerza: en 2024 aportaron más de la mitad de la electricidad. La <b>transición energética</b> (Plan Nacional Integrado de Energía y Clima) busca reducir emisiones, ganar autonomía y crear empleo; plantea retos de almacenamiento, redes eléctricas y efectos sobre el paisaje. El sureste, con muchas horas de sol, es muy apto para la fotovoltaica.</p>
<div class="box trap"><b>Cuidado</b> Que la electricidad sea mayoritariamente renovable no significa que lo sea toda la energía: el transporte sigue dependiendo del petróleo.</div>'''),
    ],
    reel='g-t11-industria', sim=('energia', 'Mezcla eléctrica', 'Reparte la generación eléctrica entre fuentes y observa el porcentaje renovable y una estimación de las emisiones de CO₂.'),
    ejemplos=[
        dict(t='Etapas', enun=r'''<p>Explica la reconversión industrial de los años ochenta y su efecto en Cartagena.</p>''',
             sol=r'''<p>La crisis del petróleo (1973) y la competencia internacional dejaron sin rentabilidad a sectores como la siderurgia, la construcción naval y algunas químicas. La <b>reconversión</b> reestructuró esas empresas: cierres, reducción de plantillas, ayudas públicas y zonas de urgente reindustrialización. En <b>Cartagena</b>, la crisis afectó a la industria química, a la metalurgia y a la minería de la Sierra (que cerró en 1991), con conflictos sociales; después la ciudad se ha apoyado en el puerto, la energía de Escombreras, la industria naval, la universidad y el turismo cultural.</p>'''),
        dict(t='Localización', enun=r'''<p>¿Por qué se concentra en Escombreras la industria energética?</p>''',
             sol=r'''<p>Por su <b>puerto de aguas profundas</b>, que permite descargar petróleo y gas natural licuado; la disponibilidad de <b>suelo</b> industrial en un valle apartado; la tradición industrial y la mano de obra especializada de Cartagena; y las conexiones con la red de transporte y eléctrica. Es un ejemplo de localización ligada al transporte marítimo de materias primas energéticas.</p>'''),
        dict(t='Energía', enun=r'''<p>Señala dos ventajas y dos retos de la expansión de la energía solar en la Región de Murcia.</p>''',
             sol=r'''<p><b>Ventajas</b>: abundante radiación solar, reducción de emisiones y de la dependencia exterior, ingresos para municipios y propietarios. <b>Retos</b>: ocupación de suelo agrícola y efecto en el paisaje, necesidad de redes de evacuación y de almacenamiento (baterías, bombeo) para cubrir las horas sin sol.</p>'''),
    ],
    test=[
        dict(q='El Plan de Estabilización es de…', o=[
            ('1959', True, 'Fin de la autarquía.'),
            ('1975', False, 'No.'),
            ('1986', False, 'Entrada en la CEE.'),
            ('1939', False, 'No.')]),
        dict(q='La reconversión industrial afectó sobre todo a…', o=[
            ('Siderurgia y astilleros', True, 'Sectores maduros.'),
            ('Informática', False, 'No.'),
            ('Turismo', False, 'No.'),
            ('Agroalimentaria', False, 'No.')]),
        dict(q='En 2024 la electricidad renovable en España fue…', o=[
            ('Más de la mitad', True, 'Según Red Eléctrica.'),
            ('Menos del 10 %', False, 'No.'),
            ('Toda', False, 'No.'),
            ('Un 20 %', False, 'No.')]),
        dict(q='La industria de Molina de Segura es sobre todo…', o=[
            ('Agroalimentaria (conservas)', True, 'Ligada a la huerta.'),
            ('Siderúrgica', False, 'No.'),
            ('Naval', False, 'Cartagena.'),
            ('Del automóvil', False, 'No.')]),
    ],
    trucos=['Etapas con fecha: 1959, 1973-1985, 1986, 2008.', 'Localización: pregunta «¿qué necesita esta industria y dónde lo encuentra?».', 'Energía: distingue electricidad y energía total.'],
    errores=['Decir que la industria española se desarrolló igual que la británica.', 'Confundir reconversión con deslocalización.', 'Olvidar la dependencia energética exterior.'],
    videos=[('2A7GX0PQNRU', 'El sector secundario en España (2º Bachillerato)', 'Academia Nuevo Futuro')],
    mas=r'''<p><a href="https://www.ree.es/es/datos" rel="noopener" target="_blank">Red Eléctrica</a> muestra en tiempo real con qué fuentes se genera la electricidad. Consulta la mezcla a mediodía y por la noche y explica la diferencia.</p>''',
)
