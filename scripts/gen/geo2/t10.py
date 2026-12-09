from svgs import *
from ._fig import tabla, caja


def figs():
    W, H = 460, 230
    b = ''
    b += caja(10, 10, 210, 210, 'Agricultura tradicional', ['policultivo, autoconsumo', 'poca mecanización', 'mucha mano de obra', 'bajos rendimientos', 'secano y huertas'], C4, 11.5)
    b += caja(240, 10, 210, 210, 'Agricultura de mercado', ['especialización, exportación', 'mecanización y riego', 'invernaderos, fertilizantes', 'altos rendimientos', 'agroindustria y logística'], C6, 11.5)
    f1 = svg(W, H, b, 'Agricultura tradicional y de mercado')
    rows = [('Oceánico', 'prados, ganadería bovina, minifundio', AC), ('Mediterráneo interior', 'cereal, viñedo, olivo en secano', C4), ('Litoral mediterráneo', 'regadío intensivo, frutales, hortalizas', C6),
            ('Montaña', 'ganadería extensiva, bosque', C3), ('Canario', 'plátano, tomate, cultivos de exportación', C5)]
    f2 = tabla(rows, x2=160, size=12, label='Paisajes agrarios de España')
    return [('Dos modelos agrarios', f1, 'El Campo de Cartagena y la Vega del Segura son ejemplos de agricultura de mercado: regadío, especialización y exportación.'),
            ('Paisajes agrarios', f2, 'Cada dominio climático tiene sus usos: prados en el norte, trilogía mediterránea en el interior, regadío en el litoral.')]


T = dict(
    n=10, id='rural', titulo='Los espacios rurales y el sector primario', bloque='La ordenación del territorio', saberes=['C4'],
    objetivo='Explicar los factores y elementos del paisaje agrario, los paisajes agrarios de España, las transformaciones del medio rural y la PAC, y analizar la ganadería, la pesca y la silvicultura, con atención al regadío murciano.',
    flash=[
        'Factores físicos (relieve, clima, suelos, agua) y humanos (historia, población, técnica, mercado, políticas como la PAC).',
        'Elementos del paisaje agrario: parcela (tamaño, forma, límites: openfield o bocage), propiedad (latifundio, minifundio), poblamiento (concentrado o disperso), sistemas de cultivo (secano/regadío, intensivo/extensivo).',
        'Paisajes: oceánico (prados), mediterráneo interior (cereal, vid, olivo), litoral mediterráneo (regadío intensivo), montaña, canario.',
        'Transformaciones: mecanización, éxodo rural, especialización, agroindustria; hoy, agricultura ecológica y nuevas funciones del medio rural (turismo, energía).',
        'PAC (desde 1986 en España): ayudas a la renta, desarrollo rural, condicionalidad ambiental. Pesca: Política Pesquera Común, cuotas, acuicultura.',
    ],
    cero=[
        'El sector primario obtiene recursos directamente de la naturaleza: agricultura, ganadería, pesca y bosques.',
        'Hoy emplea a poca gente, pero ocupa la mayor parte del territorio y alimenta a toda la población.',
        'En Murcia la agricultura de regadío es una de las bases de la economía y de la exportación.',
    ],
    fondo=[
        ('Factores y elementos', r'''<p>Entre los <b>factores físicos</b>, el relieve (altitud y pendiente), el clima (aridez, heladas) y el agua (disponibilidad para riego) son decisivos; entre los <b>humanos</b>, la historia de la propiedad (latifundios del sur procedentes de la Reconquista y las desamortizaciones; minifundios del norte), la población, la tecnología, el mercado y la <b>PAC</b>. Los <b>elementos</b> del paisaje son la <b>parcela</b> (grande o pequeña; regular o irregular; abierta, <b>openfield</b>, o cercada, <b>bocage</b>), la <b>propiedad</b> y su explotación (directa, arrendamiento), el <b>poblamiento</b> (concentrado en pueblos o disperso en caseríos, como en la huerta de Murcia) y los <b>usos</b> del suelo: agrícola, ganadero y forestal.</p>'''),
        ('Paisajes agrarios', r'''<p><b>Oceánico</b> (norte): relieve accidentado y lluvias abundantes; predominan los <b>prados</b> y la ganadería bovina (leche y carne), con minifundio y poblamiento disperso; también bosques. <b>Mediterráneo de interior</b>: <b>trilogía mediterránea</b> (cereal, vid y olivo) en <b>secano</b>, con grandes parcelas en la Meseta y latifundios en el sur; ganadería ovina extensiva y dehesas en el oeste. <b>Litoral mediterráneo y valles</b>: <b>regadío intensivo</b> de frutales, cítricos y hortalizas, con huertas tradicionales y modernas explotaciones con riego por goteo e invernaderos (Almería, Campo de Cartagena); muy orientado a la <b>exportación</b>. <b>Montaña</b>: ganadería extensiva y aprovechamiento forestal. <b>Canario</b>: cultivos de exportación (plátano, tomate) en la costa y agricultura tradicional en las medianías.</p>'''),
        ('El regadío murciano', r'''<p>La Región de Murcia es una gran productora y exportadora de <b>hortalizas</b> (lechuga, brócoli, pimiento), <b>frutas</b> (cítricos como el limón, frutas de hueso, uva de mesa) y productos transformados por la <b>agroindustria</b> (conservas, zumos). La <b>huerta tradicional</b> del Segura, con acequias de origen medieval, convive con el <b>regadío moderno</b> del Campo de Cartagena y el Guadalentín, que depende de acuíferos, del trasvase Tajo-Segura, de la desalación y de la reutilización. Es muy productivo y crea empleo, pero plantea retos: escasez de agua, contaminación por nitratos (Mar Menor), temporalidad y condiciones laborales, y competencia internacional.</p>'''),
        ('Ganadería, pesca, bosques y PAC', r'''<p>La <b>ganadería</b> se ha intensificado (porcino en granjas, muy importante en Murcia, Aragón y Cataluña; avicultura) frente a la extensiva tradicional. La <b>pesca</b> española es de las más importantes de la UE (Galicia); afronta el agotamiento de caladeros y se regula por la <b>Política Pesquera Común</b> (cuotas, paradas biológicas); crece la <b>acuicultura</b> (en Murcia, dorada y lubina, y el engorde de atún rojo). La <b>silvicultura</b> aprovecha madera, corcho y resina. La <b>PAC</b> ha modernizado el campo, pero también ha generado excedentes y desigualdades; hoy combina ayudas a la renta, desarrollo rural (programas LEADER) y exigencias ambientales. El medio rural busca nuevas funciones: turismo rural, energías renovables, productos de calidad (denominaciones de origen).</p>
<div class="box trap"><b>Cuidado</b> Intensivo no es lo mismo que regadío: hay ganadería intensiva y secanos extensivos. Intensivo = mucha producción por unidad de superficie.</div>'''),
    ],
    reel='g-t10-rural', sim=('agrario', '¿Qué paisaje agrario es?', 'Lee la descripción de un paisaje (parcelas, cultivos, poblamiento, clima) y decide a qué paisaje agrario español corresponde.'),
    ejemplos=[
        dict(t='Comparar', enun=r'''<p>Compara el paisaje agrario de la Meseta norte con el del Campo de Cartagena.</p>''',
             sol=r'''<p><b>Meseta norte</b>: clima continentalizado, <b>secano</b> extensivo de cereal en grandes parcelas abiertas, mecanizado, con poca mano de obra y poblamiento concentrado en pueblos que pierden población. <b>Campo de Cartagena</b>: clima seco pero suave, <b>regadío intensivo</b> de hortalizas (con agua del trasvase, acuíferos y desalación), alta inversión y tecnología, mucha mano de obra (gran parte inmigrante) y orientación a la exportación; problemas ambientales (Mar Menor).</p>'''),
        dict(t='PAC', enun=r'''<p>Explica dos efectos positivos y dos negativos de la PAC en España.</p>''',
             sol=r'''<p><b>Positivos</b>: sostiene la renta de los agricultores y ganaderos; ha financiado la modernización y el desarrollo rural (infraestructuras, diversificación, programas LEADER). <b>Negativos</b>: el reparto ha favorecido a las grandes explotaciones; en algunas etapas incentivó la sobreproducción y la intensificación con efectos ambientales; y genera burocracia y dependencia de las ayudas.</p>'''),
        dict(t='Huerta', enun=r'''<p>¿Qué elementos caracterizan el paisaje de la huerta tradicional de Murcia?</p>''',
             sol=r'''<p>Parcelas <b>pequeñas</b> e irregulares; red de <b>acequias</b> y azarbes de origen medieval que distribuyen el agua del Segura; policultivo de hortalizas y frutales; <b>poblamiento disperso</b> (casas aisladas y pedanías); gran densidad de población. Hoy sufre la presión urbana y el abandono de parcelas, aunque tiene valor patrimonial y ambiental.</p>'''),
    ],
    test=[
        dict(q='La trilogía mediterránea está formada por…', o=[
            ('Cereal, vid y olivo', True, 'En secano.'),
            ('Arroz, cítricos y hortalizas', False, 'Regadío.'),
            ('Prados, maíz y patata', False, 'Norte.'),
            ('Plátano, tomate y papa', False, 'Canarias.')]),
        dict(q='El bocage es un paisaje de parcelas…', o=[
            ('Cercadas con setos o muros', True, 'Típico del norte.'),
            ('Abiertas', False, 'Openfield.'),
            ('Inundadas', False, 'No.'),
            ('En terrazas', False, 'No.')]),
        dict(q='La PAC se aplica en España desde…', o=[
            ('1986', True, 'Entrada en la CEE.'),
            ('1957', False, 'Tratado de Roma.'),
            ('1975', False, 'No.'),
            ('2002', False, 'No.')]),
        dict(q='La acuicultura consiste en…', o=[
            ('Criar peces y otros organismos acuáticos', True, 'Granjas marinas o de agua dulce.'),
            ('Pescar en alta mar', False, 'No.'),
            ('Regar con agua de mar', False, 'No.'),
            ('Cultivar en invernadero', False, 'No.')]),
    ],
    trucos=['Paisaje agrario: factores + elementos (parcela, propiedad, poblamiento, usos) + problemas.', 'Secano/regadío y extensivo/intensivo son ejes distintos.', 'Ejemplos propios: huerta del Segura, Campo de Cartagena, porcino, acuicultura.'],
    errores=['Decir que el regadío murciano solo usa agua del trasvase.', 'Confundir latifundio (gran propiedad) con openfield (parcela abierta).', 'Olvidar las nuevas funciones del medio rural.'],
    videos=[('exaC9DH-UuY', 'Tutorial de los paisajes agrarios de España', 'José Luis Redondo')],
    mas=r'''<p>El <a href="https://www.mapa.gob.es/" rel="noopener" target="_blank">Ministerio de Agricultura, Pesca y Alimentación</a> publica el Anuario de Estadística Agraria. Busca la superficie de regadío de la Región de Murcia y compárala con la de otra comunidad.</p>''',
)
