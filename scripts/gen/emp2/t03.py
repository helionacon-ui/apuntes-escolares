from svgs import *
from ._fig import tabla, caja


def figs():
    W, H = 470, 250
    b = arrow_defs()
    b += caja(165, 8, 140, 44, 'CRECER', [], AC, 13)
    b += caja(20, 80, 190, 60, 'Interno', ['con inversiones propias:', 'más capacidad, productos'], C6)
    b += caja(260, 80, 190, 60, 'Externo', ['comprando o uniéndose', 'a otras empresas'], C4)
    b += line(210, 52, 120, 78, MU, 1.5, None, True) + line(260, 52, 350, 78, MU, 1.5, None, True)
    ex = [(250, 160, 'Fusión', 'A + B = C'), (355, 160, 'Absorción', 'A + B = A'), (250, 205, 'Adquisición', 'compra de acciones'), (355, 205, 'Cooperación', 'alianza, franquicia')]
    for x, y, t, s in ex:
        b += caja(x, y, 102, 40, t, [s], C4, 10.5, .07)
    b += caja(20, 160, 190, 85, 'Direcciones', ['especialización', 'integración vertical', 'diversificación', 'internacionalización'], C6, 10.5, .07)
    f1 = svg(W, H, b, 'Formas de crecimiento empresarial')
    rows = [('Coste', 'materias primas, transporte', AC), ('Mercado', 'cerca de los clientes', C3), ('Mano de obra', 'cualificación y salarios', C4),
            ('Infraestructuras', 'puerto, autovía, suelo industrial', C5), ('Ayudas', 'incentivos públicos', C6), ('Entorno', 'clúster, universidad', C2)]
    f2 = tabla(rows, x2=150, size=12, label='Factores de localización')
    return [('Cómo crece una empresa', f1, 'El crecimiento interno es más lento y controlado; el externo, más rápido pero más caro y arriesgado.'),
            ('Factores de localización', f2, 'Una industria pesada busca puerto y suelo (Escombreras); una tienda de ropa, calles con mucho paso.')]


T = dict(
    n=3, id='crecimiento', titulo='Localización, dimensión y crecimiento', bloque='La empresa y su entorno', saberes=['A3'],
    objetivo='Explicar los factores de localización, los criterios para medir el tamaño de una empresa, las ventajas de pymes y grandes empresas, las formas y direcciones del crecimiento y las multinacionales.',
    flash=[
        'Localización: dónde instalarse. Factores: costes, cercanía al mercado y a materias primas, mano de obra, infraestructuras, ayudas públicas, entorno.',
        'Dimensión: se mide por trabajadores, volumen de negocio, balance, capacidad productiva. Pyme europea: menos de 250 trabajadores.',
        'Crecimiento interno: invertir dentro de la empresa. Externo: fusión, absorción, adquisición o cooperación (joint venture, franquicia, subcontratación).',
        'Direcciones (Ansoff): penetración, desarrollo de mercados, desarrollo de productos y diversificación; integración vertical hacia atrás o hacia delante.',
        'Multinacional: empresa con filiales en varios países; ventajas de escala y riesgos (deslocalización, poder frente a los Estados).',
    ],
    cero=[
        'Crecer no es solo vender más: también es abrir tiendas, fabricar productos nuevos o comprar otra empresa.',
        'Ser pequeño tiene ventajas: se cambia rápido y se conoce a cada cliente.',
        'Ser grande también: compras más barato y puedes invertir más en investigación.',
    ],
    fondo=[
        ('Localización', r'''<p>La <b>localización</b> es una decisión a largo plazo difícil de cambiar. En la industria pesan los <b>costes</b> (suelo, transporte, energía) y la cercanía a <b>materias primas</b>, puertos y vías de comunicación: el valle de Escombreras, junto al puerto de Cartagena, concentra industria química y energética. En el comercio y los servicios pesa la cercanía al <b>cliente</b>, el tráfico de personas y la competencia. También influyen la <b>mano de obra</b>, las <b>ayudas públicas</b>, la normativa y la existencia de <b>clústeres</b> (concentraciones de empresas del mismo sector). La globalización ha favorecido la <b>deslocalización</b> (trasladar producción a países con costes más bajos) y hoy también la <b>relocalización</b> cercana para asegurar el suministro.</p>'''),
        ('Dimensión: pymes y grandes empresas', r'''<p>El tamaño se mide por el número de <b>trabajadores</b>, el <b>volumen de negocio</b> (ventas), el total del <b>balance</b>, los recursos propios o la capacidad de producción. Según la recomendación europea, la <b>microempresa</b> tiene menos de 10 trabajadores, la <b>pequeña</b> menos de 50 y la <b>mediana</b> menos de 250 (con límites de facturación y balance). Las <b>pymes</b> son más flexibles, cercanas al cliente y crean mucho empleo; tienen más dificultades para financiarse, innovar y exportar. Las <b>grandes</b> disfrutan de <b>economías de escala</b> (coste medio menor al producir más), poder negociador y acceso a financiación, pero son más rígidas y pueden sufrir deseconomías de escala.</p>'''),
        ('Crecimiento interno y externo', r'''<p>El <b>crecimiento interno u orgánico</b> consiste en aumentar la capacidad con inversiones propias (nuevas máquinas, tiendas, productos). El <b>externo</b> consiste en adquirir o unirse a otras empresas: <b>fusión pura</b> (dos empresas desaparecen y forman una nueva), <b>fusión por absorción</b> (una absorbe a otra, que desaparece), <b>adquisición</b> de una parte suficiente de las acciones para controlarla (crea un <b>grupo</b>: matriz y filiales), y <b>cooperación</b> sin perder independencia: <b>joint venture</b> (empresa conjunta), <b>franquicia</b>, <b>subcontratación</b>, licencias o alianzas. Según la relación entre empresas, la integración es <b>horizontal</b> (mismo nivel), <b>vertical</b> (hacia atrás, con proveedores; hacia delante, con distribuidores) o <b>conglomerado</b> (sin relación).</p>'''),
        ('Estrategias y multinacionales', r'''<p>La matriz de <b>Ansoff</b> combina productos y mercados: <b>penetración</b> (los mismos productos en los mismos mercados), <b>desarrollo de mercados</b> (nuevos mercados), <b>desarrollo de productos</b> (nuevos productos) y <b>diversificación</b> (ambos nuevos). Una <b>multinacional</b> tiene sede en un país y filiales en otros. Se internacionaliza para crecer, reducir costes, acceder a recursos o evitar aranceles. Ventajas: transferencia de tecnología, empleo, inversión. Inconvenientes: puede imponer condiciones, trasladar beneficios a otros países o marcharse.</p>
<div class="box trap"><b>Cuidado</b> En la fusión pura nace una empresa nueva; en la absorción sobrevive una de las dos.</div>'''),
    ],
    reel='e-t3-crecimiento', sim=('crecer', '¿Qué tipo de crecimiento es?', 'Lee cada decisión de una empresa y clasifícala: interno o externo, integración vertical u horizontal, diversificación o cooperación.'),
    ejemplos=[
        dict(t='Localización', enun=r'''<p>¿Qué factores tendría en cuenta una empresa de logística para instalarse en la Región de Murcia?</p>''',
             sol=r'''<p><b>Infraestructuras</b>: autovías, cercanía al puerto de Cartagena y al aeropuerto. <b>Suelo</b> industrial disponible y su precio. <b>Mercado</b>: cercanía a los productores agroalimentarios que exportan. <b>Mano de obra</b> disponible. <b>Ayudas</b> públicas y normativa. Una buena respuesta elige los factores según el tipo de empresa y los justifica.</p>'''),
        dict(t='Integración', enun=r'''<p>Una cadena de supermercados compra una fábrica de conservas que ya le suministraba. ¿Qué tipo de crecimiento es?</p>''',
             sol=r'''<p>Crecimiento <b>externo</b> por <b>adquisición</b>, con <b>integración vertical hacia atrás</b>: la empresa controla una fase anterior de la cadena (su proveedor). Ventajas: asegura el suministro y controla calidad y costes. Inconvenientes: más inversión y menos flexibilidad para cambiar de proveedor.</p>'''),
        dict(t='Ansoff', enun=r'''<p>Una almazara de Jumilla, que vendía aceite en España, empieza a venderlo en Japón. Después lanza una línea de cosmética de aceite. Clasifica ambas estrategias.</p>''',
             sol=r'''<p>Vender el mismo aceite en Japón: <b>desarrollo de mercados</b> (producto actual, mercado nuevo) y, además, <b>internacionalización</b>. Lanzar cosmética de aceite para nuevos clientes: <b>diversificación</b> (producto y mercado nuevos), en este caso relacionada porque aprovecha la materia prima.</p>'''),
    ],
    test=[
        dict(q='Una fusión por absorción supone que…', o=[
            ('Una empresa absorbe a otra, que desaparece', True, 'Sobrevive la absorbente.'),
            ('Las dos desaparecen y nace otra', False, 'Eso es fusión pura.'),
            ('Ninguna desaparece', False, 'Eso es cooperación.'),
            ('Una compra una parte de las acciones', False, 'Adquisición.')]),
        dict(q='Una empresa de zumos que compra una finca de naranjos hace…', o=[
            ('Integración vertical hacia atrás', True, 'Controla a su proveedor.'),
            ('Integración horizontal', False, 'Sería comprar otra de zumos.'),
            ('Integración vertical hacia delante', False, 'Sería abrir tiendas.'),
            ('Diversificación no relacionada', False, 'Está relacionada.')]),
        dict(q='Las economías de escala significan que…', o=[
            ('El coste medio baja al producir más', True, 'Se reparten costes fijos.'),
            ('El precio sube al vender más', False, 'No.'),
            ('Las pymes son más flexibles', False, 'Es cierto, pero no es eso.'),
            ('Se produce en varios países', False, 'No.')]),
        dict(q='Una joint venture es…', o=[
            ('Una empresa conjunta creada por dos o más empresas', True, 'Cooperación.'),
            ('Una fusión pura', False, 'No desaparecen.'),
            ('Una franquicia', False, 'Otra forma de cooperación.'),
            ('Una multinacional', False, 'No.')]),
    ],
    trucos=['Hacia atrás = hacia el proveedor; hacia delante = hacia el cliente.', 'En Ansoff, cuenta lo «nuevo»: cero cosas nuevas, penetración; dos, diversificación.', 'Interno = con lo mío; externo = con otras empresas.'],
    errores=['Llamar fusión a cualquier compra: la adquisición mantiene las dos empresas.', 'Pensar que la franquicia es crecimiento interno: es cooperación con otra empresa (el franquiciado).', 'Olvidar los inconvenientes de las multinacionales en una pregunta de valoración.'],
    videos=[('J5p_PdL7-xQ', 'Crecimiento interno u orgánico vs crecimiento externo o inorgánico', 'ProfeCarlosRomero')],
    mas=r'''<p>El <a href="https://www.ine.es/" rel="noopener" target="_blank">INE</a> publica estadísticas de filiales de empresas extranjeras en España. Piensa qué factores de localización atraen empresas a la Región de Murcia y cuáles la frenan.</p>''',
)
