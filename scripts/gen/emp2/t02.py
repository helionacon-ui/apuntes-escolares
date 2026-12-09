from svgs import *
from ._fig import tabla, caja


def figs():
    W, H = 440, 272
    b = ''
    q = [(10, 30, 'FORTALEZAS', ['internas, positivas', 'ej.: buen producto'], C6), (225, 30, 'DEBILIDADES', ['internas, negativas', 'ej.: poca liquidez'], C5),
         (10, 160, 'OPORTUNIDADES', ['externas, positivas', 'ej.: más turistas'], AC), (225, 160, 'AMENAZAS', ['externas, negativas', 'ej.: nueva ley'], C4)]
    for x, y, t, l, c in q:
        b += caja(x, y, 205, 105, t, l, c, 12)
    b += txt(220, 18, 'Análisis interno', MU, 11, 'middle', True) + txt(220, 152, 'Análisis externo', MU, 11, 'middle', True)
    f1 = svg(W, H, b, 'Matriz DAFO')
    W2, H2 = 440, 250
    b = arrow_defs()
    b += caja(160, 100, 120, 50, 'Rivalidad', ['en el sector'], AC)
    fz = [(140, 8, 'Nuevos competidores', C4), (140, 192, 'Productos sustitutivos', C3), (8, 100, 'Proveedores', C6), (312, 100, 'Clientes', C5)]
    for x, y, t, c in fz:
        b += caja(x, y, 160 if x == 140 else 120, 50, t, ['poder / amenaza'], c, 11)
    b += line(220, 58, 220, 98, MU, 1.5, None, True) + line(220, 192, 220, 152, MU, 1.5, None, True) + line(128, 125, 158, 125, MU, 1.5, None, True) + line(312, 125, 282, 125, MU, 1.5, None, True)
    f2 = svg(W2, H2, b, 'Las cinco fuerzas competitivas de Porter')
    return [('La matriz DAFO', f1, 'Lo interno (fortalezas y debilidades) depende de la empresa; lo externo (oportunidades y amenazas), del entorno.'),
            ('Las cinco fuerzas de Porter', f2, 'Cuanto más fuertes son las fuerzas, menos atractivo y rentable es el sector.')]


T = dict(
    n=2, id='entorno', titulo='El entorno, la estrategia y la responsabilidad social', bloque='La empresa y su entorno', saberes=['A2'],
    objetivo='Distinguir entorno general y específico, analizarlos con PESTEL y las cinco fuerzas de Porter, hacer un DAFO, elegir una estrategia competitiva y valorar la responsabilidad social corporativa.',
    flash=[
        'Entorno general: factores que afectan a todas las empresas (PESTEL: político, económico, social, tecnológico, ecológico, legal).',
        'Entorno específico: el sector de la empresa; Porter lo analiza con cinco fuerzas: rivalidad, nuevos competidores, sustitutivos, poder de proveedores y de clientes.',
        'DAFO: debilidades y fortalezas (internas), amenazas y oportunidades (externas). De él salen estrategias.',
        'Estrategias competitivas de Porter: liderazgo en costes, diferenciación y enfoque (o segmentación).',
        'RSC: compromiso voluntario con la sociedad y el medio ambiente más allá de la ley; se mide con memorias de sostenibilidad y se relaciona con los ODS.',
    ],
    cero=[
        'Una heladería no decide el tiempo que hace, el precio de la leche ni las leyes: eso es su entorno.',
        'Pero sí decide su receta, su local y su precio: eso es lo interno, lo que controla.',
        'La estrategia consiste en aprovechar lo que hace bien para sacar partido de lo que pasa fuera.',
    ],
    fondo=[
        ('Entorno general: PESTEL', r'''<p>El <b>entorno</b> es el conjunto de factores externos que influyen en la empresa. El <b>general</b> afecta a todas las empresas de un territorio y se estudia con el análisis <b>PESTEL</b>: <b>P</b>olítico (estabilidad, ayudas públicas), <b>E</b>conómico (crecimiento, inflación, tipos de interés, paro), <b>S</b>ocial (demografía, hábitos, nivel educativo), <b>T</b>ecnológico (digitalización, inteligencia artificial), <b>E</b>cológico (clima, sequía, normas ambientales) y <b>L</b>egal (leyes laborales, fiscales, de consumo). Para una empresa agrícola del Campo de Cartagena, el agua y la protección del Mar Menor son factores ecológicos y legales clave.</p>'''),
        ('Entorno específico: las cinco fuerzas', r'''<p>El <b>específico</b> es el del <b>sector</b>. Michael <b>Porter</b> lo analiza con cinco fuerzas que determinan la rentabilidad media: <b>rivalidad</b> entre competidores (alta si hay muchos, el sector crece poco o los productos son parecidos), <b>amenaza de nuevos competidores</b> (baja si hay barreras de entrada: inversión alta, patentes, marca, economías de escala), <b>amenaza de productos sustitutivos</b> (satisfacen la misma necesidad de otra forma), <b>poder negociador de los proveedores</b> (alto si son pocos o el insumo es único) y <b>poder negociador de los clientes</b> (alto si son pocos y compran mucho o pueden cambiar fácilmente).</p>'''),
        ('DAFO y estrategias', r'''<p>El <b>DAFO</b> une análisis interno y externo. Se usa para diseñar estrategias: <b>ofensivas</b> (fortalezas + oportunidades), <b>defensivas</b> (fortalezas frente a amenazas), de <b>reorientación</b> (corregir debilidades para aprovechar oportunidades) y de <b>supervivencia</b> (debilidades + amenazas). Porter propone tres <b>estrategias competitivas</b>: <b>liderazgo en costes</b> (producir más barato que nadie), <b>diferenciación</b> (ofrecer algo que el cliente percibe como único y por lo que paga más) y <b>enfoque</b> (centrarse en un segmento concreto con coste o diferenciación). Quien no elige ninguna corre el riesgo de quedarse «atascado en el medio».</p>'''),
        ('Responsabilidad social corporativa', r'''<p>La <b>RSC</b> es la integración voluntaria de preocupaciones sociales y ambientales en la actividad de la empresa y en su relación con los grupos de interés. Incluye condiciones laborales dignas, igualdad, conciliación, ahorro de energía y agua, economía circular, compras a proveedores locales o transparencia. Las grandes empresas publican <b>informes de sostenibilidad</b>; muchas alinean su estrategia con los <b>Objetivos de Desarrollo Sostenible</b> de la ONU. Se habla de <b>triple balance</b>: económico, social y ambiental. La RSC puede ser una ventaja competitiva, pero hay que distinguirla del <b>greenwashing</b> (aparentar ser sostenible sin serlo).</p>
<div class="box trap"><b>Cuidado</b> La RSC va <b>más allá</b> de la ley: cumplir la ley es una obligación, no responsabilidad social.</div>'''),
    ],
    reel='e-t2-entorno', sim=('dafo', 'Clasifica en el DAFO', 'Lee cada situación de una empresa de la Región de Murcia y decide si es fortaleza, debilidad, oportunidad o amenaza.'),
    ejemplos=[
        dict(t='PESTEL', enun=r'''<p>Clasifica en el PESTEL estos factores para un hotel de La Manga: subida de tipos de interés; nueva ley de vivienda turística; turistas que buscan experiencias sostenibles; reservas con inteligencia artificial; olas de calor.</p>''',
             sol=r'''<p>Tipos de interés: <b>económico</b>. Ley de vivienda turística: <b>legal</b> (y político). Turismo sostenible: <b>social</b>. Reservas con IA: <b>tecnológico</b>. Olas de calor: <b>ecológico</b>. Fíjate en que la misma noticia puede tocar dos factores: justifica el que elijas.</p>'''),
        dict(t='Porter', enun=r'''<p>Analiza la amenaza de nuevos competidores y de sustitutivos para una academia de repaso de Cartagena.</p>''',
             sol=r'''<p><b>Nuevos competidores</b>: amenaza <b>alta</b>; las barreras de entrada son bajas (basta un local pequeño y profesorado) y no hace falta mucha inversión. <b>Sustitutivos</b>: amenaza <b>alta</b>; clases particulares a domicilio, plataformas online y vídeos gratuitos satisfacen la misma necesidad. Conclusión: es un sector con mucha competencia; la academia debe diferenciarse (resultados, horarios, atención personalizada) o especializarse (enfoque).</p>'''),
        dict(t='Estrategia', enun=r'''<p>Una cooperativa de limones de la Vega Baja del Segura quiere competir con limones importados más baratos. ¿Qué estrategia de Porter le recomiendas?</p>''',
             sol=r'''<p>Difícilmente puede ganar en <b>costes</b> a países con salarios más bajos. Le conviene la <b>diferenciación</b>: calidad, frescura, producción cercana y sostenible, certificación ecológica, trazabilidad, marca de origen. También podría usar el <b>enfoque</b> en un segmento que valore esos atributos (tiendas gourmet, exportación de calidad). La diferenciación permite cobrar un precio mayor.</p>'''),
    ],
    test=[
        dict(q='La subida del salario mínimo pertenece al entorno…', o=[
            ('General (económico y legal)', True, 'Afecta a todas las empresas.'),
            ('Específico', False, 'No es propio de un sector.'),
            ('Interno', False, 'La empresa no la controla.'),
            ('Tecnológico', False, 'No.')]),
        dict(q='Una barrera de entrada…', o=[
            ('Reduce la amenaza de nuevos competidores', True, 'Dificulta entrar al sector.'),
            ('Aumenta la rivalidad', False, 'No directamente.'),
            ('Es una debilidad de la empresa', False, 'Protege a las que ya están.'),
            ('Es un producto sustitutivo', False, 'No.')]),
        dict(q='En un DAFO, una deuda bancaria muy alta es…', o=[
            ('Debilidad', True, 'Interna y negativa.'),
            ('Amenaza', False, 'Las amenazas son externas.'),
            ('Oportunidad', False, 'No.'),
            ('Fortaleza', False, 'No.')]),
        dict(q='Vender más barato que nadie gracias a producir en grandes cantidades es…', o=[
            ('Liderazgo en costes', True, 'Economías de escala.'),
            ('Diferenciación', False, 'Eso es ser único.'),
            ('Enfoque', False, 'Eso es centrarse en un segmento.'),
            ('RSC', False, 'No.')]),
    ],
    trucos=['DAFO: D y F miran dentro; A y O, fuera. Si la empresa puede cambiarlo mañana, es interno.', 'PESTEL se recuerda con sus siglas; en el examen da un ejemplo de cada letra.', 'Para Porter, piensa siempre «¿esto sube o baja la rentabilidad del sector?».'],
    errores=['Llamar «amenaza» a algo interno, como una mala gestión.', 'Confundir producto sustitutivo con competidor: el autobús es sustitutivo del taxi; otro taxi es competidor.', 'Decir que la RSC es cumplir la ley.'],
    videos=[('SLFcO2P2R4g', 'Entorno general y específico de una empresa', 'Economía Desde Casa'), ('IbANsg3beUE', 'Modelo de negocio: DAFO, 5 fuerzas de Porter y Canvas', 'Joaquim Deulofeu')],
    mas=r'''<p>Los <a href="https://www.un.org/sustainabledevelopment/es/" rel="noopener" target="_blank">Objetivos de Desarrollo Sostenible</a> de la ONU son 17. Elige una empresa de tu barrio e intenta relacionar tres de sus decisiones con algún ODS.</p>''',
)
