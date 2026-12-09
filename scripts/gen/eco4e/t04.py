from svgs import *
from ._fig import rejilla, flujo


def figs():
    f1 = flujo([('Aprovisionamiento', ['comprar', 'materiales'], C5), ('Producción', ['fabricar o', 'prestar el servicio'], C4), ('Comercial', ['vender y', 'marketing'], C2),
                ('Finanzas', ['conseguir y', 'controlar dinero'], C6), ('Recursos humanos', ['personas'], AC)], label='Áreas funcionales de la empresa')
    filas = [('Socios', ['1', '1 o más', '3 o más']), ('Capital mínimo', ['no hay', 'desde 1 €', 'según estatutos']), ('Responsabilidad', ['ilimitada', 'limitada', 'limitada']),
             ('Para quién', ['negocio pequeño', 'pymes', 'agricultura, trabajo'])]
    f2 = rejilla(['Autónomo', 'S. limitada', 'Cooperativa'], filas, w0=110, cw=120, rh=28, size=11.5, label='Formas jurídicas frecuentes')
    return [('Áreas', f1, 'Toda empresa, grande o pequeña, realiza estas funciones.'),
            ('Formas jurídicas', f2, 'La forma elegida decide quién responde de las deudas.')]


T = dict(
    n=4, id='empresa', titulo='La empresa: funciones y formas jurídicas', bloque='Conocimiento económico', saberes=['B2'],
    objetivo='Describir las funciones y áreas de la empresa, clasificar empresas por sector, tamaño y propiedad, y comparar las formas jurídicas más frecuentes según socios, capital y responsabilidad.',
    flash=[
        'Empresa: organiza factores para producir bienes o servicios y obtener beneficio.',
        'Sectores: primario (agricultura, pesca), secundario (industria), terciario (servicios).',
        'Tamaño: micro, pequeña, mediana (pyme) y grande.',
        'Formas jurídicas: autónomo, SL, SA, cooperativa, sociedad laboral.',
        'Responsabilidad ilimitada: se responde con el patrimonio personal.',
    ],
    cero=[
        'Una empresa produce algo que la gente necesita y lo vende.',
        'Hay empresas de una persona y otras con miles de trabajadores.',
        'Al crearla hay que elegir una forma legal.',
    ],
    fondo=[
        ('Qué hace una empresa', r'''<p>La empresa combina factores productivos para crear bienes o servicios que satisfacen necesidades, y busca un beneficio. Genera empleo, paga impuestos e innova. Se organiza en áreas: aprovisionamiento, producción, comercial, financiera y recursos humanos.</p>'''),
        ('Tipos de empresas', r'''<p>Por <b>sector</b>: primario (huerta, pesca en San Pedro del Pinatar), secundario (refinería de Escombreras, conserveras de Molina de Segura) y terciario (turismo, comercio). Por <b>tamaño</b>: la mayoría de las empresas españolas son micro o pequeñas. Por <b>propiedad</b>: privadas, públicas o mixtas.</p>'''),
        ('Formas jurídicas', r'''<p>El <b>autónomo</b> (empresario individual) es sencillo de crear, pero responde de las deudas con todo su patrimonio (<b>responsabilidad ilimitada</b>). La <b>sociedad limitada</b> separa el patrimonio de la empresa y el de los socios; desde 2022 puede constituirse con 1 € de capital. La <b>sociedad anónima</b> exige 60 000 €. La <b>cooperativa</b> funciona con un voto por socio y es muy común en el campo murciano.</p>
<div class="box trap"><b>Cuidado</b> «Limitada» se refiere a la responsabilidad de los socios, no al tamaño de la empresa.</div>'''),
    ],
    reel='ee4-t4-empresa', sim=('forma', 'Elige la forma jurídica', 'Compara autónomo, sociedad limitada, anónima, cooperativa y laboral: socios, capital, responsabilidad y ejemplos.'),
    ejemplos=[
        dict(t='Sector', enun='Clasifica por sectores: una almazara de aceite, un huerto de brócoli y una academia de idiomas.',
             sol='<p>Almazara: secundario (transforma). Huerto: primario. Academia: terciario.</p><p class="sol-ok">Secundario, primario, terciario.</p>'),
        dict(t='Forma jurídica', enun='Tres amigos quieren montar una tienda online sin arriesgar su casa si el negocio va mal. ¿Qué forma les conviene?',
             sol='<p>Una sociedad limitada: responsabilidad limitada al capital aportado y capital mínimo muy bajo.</p><p class="sol-ok">SL.</p>'),
        dict(t='Áreas', enun='¿A qué área pertenece decidir el precio y la publicidad de un producto?',
             sol='<p>Al área comercial (marketing).</p><p class="sol-ok">Comercial.</p>'),
    ],
    test=[
        dict(q='Una conservera pertenece al sector…', o=[
            ('secundario', True, 'Transforma materias primas.'),
            ('primario', False, 'No cultiva ni pesca.'),
            ('terciario', False, 'No es un servicio.'),
            ('cuaternario', False, 'No.')]),
        dict(q='El autónomo tiene responsabilidad…', o=[
            ('ilimitada', True, 'Responde con su patrimonio.'),
            ('limitada', False, 'Eso es en las sociedades de capital.'),
            ('nula', False, 'No.'),
            ('compartida con el Estado', False, 'No.')]),
        dict(q='En una cooperativa, cada socio tiene…', o=[
            ('un voto', True, 'Gestión democrática.'),
            ('votos según el capital', False, 'Eso es en la SA.'),
            ('ningún voto', False, 'No.'),
            ('dos votos', False, 'No.')]),
        dict(q='Pyme significa…', o=[
            ('pequeña y mediana empresa', True, 'La mayoría de las empresas.'),
            ('empresa pública', False, 'No.'),
            ('empresa del primer sector', False, 'No.'),
            ('empresa multinacional', False, 'No.')]),
    ],
    trucos=['Primario saca, secundario transforma, terciario sirve.', 'Limitada = arriesgas lo que aportas.', 'Cooperativa = un socio, un voto.'],
    errores=['Pensar que «limitada» significa pequeña.', 'Clasificar una fábrica como terciario.', 'Olvidar los riesgos del autónomo.'],
    videos=[('sDkvQWefEm8', 'Tipos de empresas y sociedades según su forma jurídica en España', 'Borja Pascual - Emprendedores')],
    mas=r'''<p>Busca una cooperativa agrícola de la Región de Murcia: ¿cuántos socios tiene, qué produce y a qué países exporta?</p>''',
)
