from svgs import *
from ._fig import tabla, caja


def figs():
    W, H = 460, 220
    b = ''
    reg = [('Pluvial oceánico', [9, 8, 7, 6, 5, 3, 2, 2, 3, 5, 7, 9], AC), ('Nival', [2, 2, 3, 5, 8, 9, 7, 4, 2, 2, 2, 2], C3), ('Mediterráneo', [5, 5, 5, 4, 3, 2, 1, 1, 3, 7, 6, 5], C4)]
    for k, (t, v, c) in enumerate(reg):
        x0 = 10 + k * 150
        b += f'<rect x="{x0}" y="20" width="140" height="160" rx="6" fill="none" stroke="{LN}"/>' + txt(x0 + 70, 14, t, c, 11, 'middle', True)
        for i, q in enumerate(v):
            hh = q * 15
            b += f'<rect x="{x0 + 6 + i * 11}" y="{170 - hh}" width="9" height="{hh}" fill="{c}" opacity=".75"/>' + txt(x0 + 10.5 + i * 11, 194, 'EFMAMJJASOND'[i], FG, 9, 'middle')
    b += txt(230, 214, 'Caudal relativo por meses (esquema, sin datos reales)', MU, 10.5, 'middle')
    f1 = svg(W, H, b, 'Regímenes fluviales esquemáticos')
    rows = [('Cantábrica', 'cortos, caudalosos, regulares', AC), ('Atlántica', 'largos, Duero, Tajo, Guadiana, Guadalquivir', C6), ('Mediterránea', 'cortos e irregulares salvo el Ebro', C4),
            ('Segura', 'muy regulado; trasvase Tajo-Segura', C5)]
    f2 = tabla(rows, x2=120, size=12, label='Vertientes hidrográficas')
    return [('Regímenes fluviales', f1, 'El régimen depende del origen del agua: lluvia, nieve o ambas. Los ríos mediterráneos tienen estiaje muy marcado y crecidas en otoño.'),
            ('Las tres vertientes', f2, 'El Segura pertenece a la vertiente mediterránea: caudal escaso e irregular, muy aprovechado para el regadío.')]


T = dict(
    n=4, id='aguas', titulo='Las aguas: vertientes, ríos y gestión del agua', bloque='La sostenibilidad del medio físico', saberes=['B3'],
    objetivo='Explicar los factores de la hidrografía española, las vertientes y cuencas, los regímenes fluviales, las aguas subterráneas y humedales, y valorar la gestión del agua con el caso de la cuenca del Segura y el Mar Menor.',
    flash=[
        'Factores: clima (cantidad y régimen de lluvias), relieve (pendiente, divisorias), roquedo (permeabilidad), vegetación y acción humana.',
        'Vertientes: cantábrica (ríos cortos, caudalosos y regulares), atlántica (largos, de gran cuenca) y mediterránea (cortos e irregulares, salvo el Ebro).',
        'Régimen fluvial: variación del caudal a lo largo del año. Pluvial (oceánico o mediterráneo), nival, nivopluvial, pluvionival.',
        'Gestión: confederaciones hidrográficas por cuenca, planes hidrológicos, embalses, trasvases (Tajo-Segura, desde 1979), desalación y reutilización.',
        'Mar Menor: laguna costera salada; eutrofización por exceso de nutrientes; en 2022 recibió personalidad jurídica por ley.',
    ],
    cero=[
        'Un río depende de la lluvia que cae en su cuenca y de cómo llega al cauce.',
        'En el norte llueve mucho y regularmente: ríos con agua todo el año. En el sureste, poca y de golpe: ramblas secas que se desbordan.',
        'Por eso en Murcia el agua es un tema clave: se trae, se desala, se reutiliza.',
    ],
    fondo=[
        ('Factores y conceptos', r'''<p>Una <b>cuenca hidrográfica</b> es el territorio cuyas aguas vierten a un río principal; varias cuencas que desembocan en el mismo mar forman una <b>vertiente</b>. El <b>caudal</b> es el volumen de agua que pasa por un punto en un tiempo (m³/s); el <b>régimen</b>, su variación a lo largo del año; el <b>estiaje</b>, el período de caudal mínimo; la <b>crecida</b>, el aumento brusco. Los factores son el <b>clima</b> (sobre todo la precipitación y la evaporación), el <b>relieve</b> (pendiente y disposición de las divisorias), el <b>roquedo</b> (las calizas favorecen la infiltración y los acuíferos), la <b>vegetación</b> (retiene el suelo y regula) y la <b>acción humana</b> (embalses, regadíos, trasvases).</p>'''),
        ('Vertientes y regímenes', r'''<p><b>Cantábrica</b>: ríos cortos, de fuerte pendiente, caudalosos y regulares por las lluvias abundantes (Nalón, Navia, Bidasoa). <b>Atlántica</b>: ríos largos de grandes cuencas que nacen lejos del mar por la inclinación de la Meseta hacia el oeste (Miño, Duero, Tajo, Guadiana, Guadalquivir); estiaje en verano. <b>Mediterránea</b>: ríos cortos y de caudal escaso e irregular, con crecidas violentas en otoño (Segura, Júcar, Turia); el <b>Ebro</b>, largo y con aportes pirenaicos, es la excepción. Junto a ellos, las <b>ramblas</b>: cauces secos casi todo el año que se activan con las lluvias torrenciales. Los regímenes pueden ser <b>pluviales</b> (oceánico, con máximo en invierno; mediterráneo, con máximo en otoño y fuerte estiaje), <b>nivales</b> (máximo en primavera-verano por el deshielo) o <b>mixtos</b>.</p>'''),
        ('Lagos, humedales y acuíferos', r'''<p>Los <b>lagos</b> españoles son escasos y pequeños: glaciares (Sanabria, ibones pirenaicos), kársticos (Banyoles) y endorreicos (Gallocanta). Los <b>humedales</b> tienen gran valor ecológico (Doñana, Tablas de Daimiel, Albufera de Valencia) y muchos han sido desecados o están amenazados. Las <b>albuferas</b> y <b>lagunas costeras</b> se separan del mar por una restinga: el <b>Mar Menor</b>, separado del Mediterráneo por La Manga, es la mayor laguna costera salada de España. Las <b>aguas subterráneas</b> (acuíferos) son esenciales en el sureste; su sobreexplotación provoca descensos de nivel y salinización.</p>'''),
        ('La gestión del agua', r'''<p>España tiene recursos irregulares y mal repartidos: se han construido muchos <b>embalses</b> para regular caudales y abastecer regadíos, ciudades e industria. La gestión se organiza por cuencas en <b>confederaciones hidrográficas</b> (la del Segura, desde 1926) y mediante <b>planes hidrológicos</b>. El <b>trasvase Tajo-Segura</b> (en funcionamiento desde 1979) lleva agua de la cabecera del Tajo al sureste; es objeto de conflicto entre territorios. Otras fuentes son la <b>desalación</b> de agua de mar y la <b>reutilización</b> de aguas depuradas, en la que la Región de Murcia es pionera. En el <b>Mar Menor</b>, la llegada de nutrientes (sobre todo nitratos de origen agrario) y de sedimentos causó episodios graves de <b>eutrofización</b> («sopa verde», mortandad de peces); la <b>Ley 19/2022</b> reconoció personalidad jurídica a la laguna y su cuenca.</p>
<div class="box trap"><b>Cuidado</b> El Ebro es mediterráneo pero no sigue el patrón típico: es largo y caudaloso por los aportes de los Pirineos.</div>'''),
    ],
    reel='g-t4-aguas', sim=('rio', 'Explorador de ríos y regímenes', 'Elige un río o una rambla y observa su vertiente, su régimen esquemático y los rasgos que lo explican.'),
    ejemplos=[
        dict(t='Vertientes', enun=r'''<p>Explica por qué los ríos de la vertiente atlántica son más largos que los de la mediterránea.</p>''',
             sol=r'''<p>Porque la <b>Meseta</b> está <b>inclinada hacia el oeste</b> y las montañas que separan las cuencas (divisoria) están cerca del Mediterráneo (Sistema Ibérico, Béticas). Los ríos atlánticos nacen lejos de su desembocadura y recorren toda la Meseta; los mediterráneos nacen cerca del mar y tienen cuencas pequeñas. El Ebro es la excepción porque su cuenca es una depresión amplia entre Pirineos e Ibérico.</p>'''),
        dict(t='Régimen', enun=r'''<p>Un río tiene caudal máximo en octubre y noviembre, otro máximo menor en primavera y un estiaje muy marcado en julio y agosto. ¿Qué régimen es? ¿Dónde puede estar?</p>''',
             sol=r'''<p>Régimen <b>pluvial mediterráneo</b>: depende de las lluvias, con máximo principal en otoño (DANA, temporales de levante), secundario en primavera y estiaje estival muy acusado por la sequía y la evaporación. Podría ser un río de la vertiente mediterránea, como el Segura en su tramo bajo (aunque los embalses modifican su régimen natural).</p>'''),
        dict(t='Mar Menor', enun=r'''<p>Explica las causas del deterioro del Mar Menor y dos medidas para recuperarlo.</p>''',
             sol=r'''<p><b>Causas</b>: entrada de <b>nutrientes</b> (nitratos y fosfatos) procedentes sobre todo de la agricultura intensiva del Campo de Cartagena, por escorrentía, ramblas y acuíferos; urbanización del litoral; aportes de sedimentos y antiguos residuos mineros en episodios de lluvias torrenciales. El exceso de nutrientes provoca <b>eutrofización</b>: proliferan algas, baja el oxígeno y mueren peces. <b>Medidas</b>: reducir y controlar el uso de fertilizantes y recuperar franjas de vegetación en la cuenca (filtros verdes); restaurar humedales periféricos; depurar y reutilizar aguas; aplicar la Ley 19/2022.</p>'''),
    ],
    test=[
        dict(q='Los ríos cantábricos son…', o=[
            ('Cortos, caudalosos y regulares', True, 'Lluvias abundantes, pendiente fuerte.'),
            ('Largos e irregulares', False, 'No.'),
            ('Cortos e irregulares', False, 'Mediterráneos.'),
            ('Endorreicos', False, 'No.')]),
        dict(q='El trasvase Tajo-Segura funciona desde…', o=[
            ('1979', True, 'Primeras aguas trasvasadas.'),
            ('1926', False, 'Creación de la confederación del Segura.'),
            ('2002', False, 'No.'),
            ('1986', False, 'No.')]),
        dict(q='Una rambla es…', o=[
            ('Un cauce seco que lleva agua con lluvias intensas', True, 'Típica del sureste.'),
            ('Un lago glaciar', False, 'No.'),
            ('Un embalse', False, 'No.'),
            ('Un río nival', False, 'No.')]),
        dict(q='La eutrofización del Mar Menor se debe sobre todo a…', o=[
            ('El exceso de nutrientes', True, 'Nitratos y fosfatos.'),
            ('La falta de sal', False, 'No.'),
            ('Los vientos de poniente', False, 'No.'),
            ('El trasvase', False, 'No directamente.')]),
    ],
    trucos=['Vertiente = mar de desembocadura; cuenca = río principal.', 'Régimen: mira cuándo está el máximo (invierno lluvia oceánica, primavera deshielo, otoño mediterráneo).', 'Usa el Segura como ejemplo propio: regulación, trasvase, desalación, reutilización.'],
    errores=['Decir que el Ebro es atlántico.', 'Confundir caudal absoluto con régimen.', 'Olvidar las aguas subterráneas al hablar del sureste.'],
    videos=[('KvQoF8qi1J0', 'Agua y vegetación. Cuencas y vertientes', 'Carlos Mata')],
    mas=r'''<p>La <a href="https://www.chsegura.es/" rel="noopener" target="_blank">Confederación Hidrográfica del Segura</a> publica el estado de los embalses de la cuenca. Mira cómo cambia su volumen entre la primavera y el final del verano.</p>''',
)
