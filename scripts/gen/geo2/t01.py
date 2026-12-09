from svgs import *
from ._fig import tabla, caja


def figs():
    W, H = 460, 230
    b = arrow_defs()
    niveles = [(150, 8, 160, 'Estado', ['Constitución de 1978'], AC), (150, 68, 160, 'Comunidades autónomas', ['17 + Ceuta y Melilla'], C3),
               (150, 128, 160, 'Provincias', ['50'], C4), (150, 188, 160, 'Municipios', ['más de 8 100'], C6)]
    for x, y, w, t, l, c in niveles:
        b += caja(x, y, w, 50 if y < 188 else 40, t, l, c, 11)
    for y in (58, 118, 178):
        b += line(230, y, 230, y + 10, MU, 1.5, None, True)
    b += caja(338, 50, 116, 92, 'Unión Europea', ['desde 1986', '27 Estados', 'fondos, euro'], C5, 10.5)
    b += line(312, 33, 336, 70, MU, 1.2, '3 3')
    b += caja(8, 70, 124, 84, 'Región de Murcia', ['uniprovincial', '45 municipios', 'Estatuto de 1982'], C2, 10.5)
    b += line(134, 100, 148, 94, MU, 1.2, '3 3')
    f1 = svg(W, H, b, 'Niveles de la organización territorial')
    rows = [('FEDER', 'infraestructuras y empresas en regiones', AC), ('FSE+', 'empleo, formación, inclusión', C3), ('Fondo de Cohesión', 'transporte y medio ambiente', C4),
            ('PAC', 'ayudas a la agricultura y al desarrollo rural', C6), ('NextGenerationEU', 'recuperación tras la pandemia', C5)]
    f2 = tabla(rows, x2=150, size=12, label='Fondos y políticas europeas')
    return [('La organización territorial', f1, 'La Constitución organiza el territorio en municipios, provincias y comunidades autónomas; España forma parte además de la Unión Europea.'),
            ('Políticas europeas con efecto territorial', f2, 'La política de cohesión intenta reducir las diferencias de desarrollo entre regiones europeas.')]


T = dict(
    n=1, id='espana', titulo='España en Europa y en el mundo: organización territorial', bloque='España, Europa y la globalización', saberes=['A1', 'A2'],
    objetivo='Situar España en Europa y en el mundo, explicar su organización territorial según la Constitución de 1978, describir la integración en la Unión Europea y sus políticas territoriales, y manejar las herramientas básicas de la geografía.',
    flash=[
        'España: unos 506 000 km², en el sur de Europa, entre el Atlántico y el Mediterráneo; incluye la Península (con Portugal), Baleares, Canarias, Ceuta y Melilla.',
        'Organización (Constitución de 1978, título VIII): municipios, provincias y comunidades autónomas; 17 comunidades y 2 ciudades autónomas, 50 provincias.',
        'La Región de Murcia es uniprovincial, tiene 45 municipios y su Estatuto de Autonomía es de 1982.',
        'España entró en las Comunidades Europeas el 1 de enero de 1986. La UE tiene 27 Estados; políticas clave: cohesión (FEDER, FSE+, Fondo de Cohesión), PAC, euro.',
        'Herramientas: mapas (escala, proyección, leyenda), gráficos, imágenes de satélite, SIG y fuentes estadísticas (INE, CREM, Eurostat).',
    ],
    cero=[
        'La geografía estudia el espacio: dónde están las cosas, por qué están ahí y cómo cambian.',
        'España se organiza como un puzle con piezas de tres tamaños: municipios, provincias y comunidades.',
        'Y es una pieza de un puzle mayor, la Unión Europea, que también reparte dinero y normas.',
    ],
    fondo=[
        ('Situación y rasgos', r'''<p>España ocupa la mayor parte de la <b>península ibérica</b>, los archipiélagos <b>balear</b> y <b>canario</b> y las ciudades de <b>Ceuta</b> y <b>Melilla</b> en el norte de África. Su posición entre dos continentes y dos mares la convierte en <b>encrucijada</b>: puente entre Europa y África, y entre el Mediterráneo y el Atlántico (estrecho de Gibraltar). Es un territorio de gran <b>diversidad</b> natural (relieve, climas, paisajes) y humana. La Península es maciza, con costas poco recortadas y una altitud media elevada.</p>'''),
        ('Organización territorial', r'''<p>La <b>Constitución de 1978</b> (título VIII) organiza el Estado en <b>municipios</b> (gobernados por ayuntamientos), <b>provincias</b> (diputaciones; base de las circunscripciones electorales; la división provincial procede de 1833) y <b>comunidades autónomas</b> (con Estatuto de Autonomía, parlamento y gobierno propios). Hay 17 comunidades autónomas y 2 ciudades autónomas. El modelo combina <b>unidad</b>, <b>autonomía</b> y <b>solidaridad</b> entre territorios; el Fondo de Compensación Interterritorial intenta corregir desequilibrios. La <b>Región de Murcia</b> es una comunidad uniprovincial con capital en Murcia; la Asamblea Regional tiene su sede en Cartagena.</p>'''),
        ('España en la Unión Europea', r'''<p>España ingresó en las Comunidades Europeas en <b>1986</b>, junto con Portugal. La integración trajo fondos estructurales, la apertura de mercados, la libre circulación y el <b>euro</b> (en circulación desde 2002). La <b>política regional o de cohesión</b> reparte fondos (FEDER, FSE+, Fondo de Cohesión) según el nivel de desarrollo de las regiones, medido sobre todo por el PIB por habitante. La <b>PAC</b> apoya la renta agraria y el desarrollo rural. Tras la pandemia, el plan <b>NextGenerationEU</b> financia transición verde y digital. Las <b>instituciones</b> principales son el Parlamento Europeo, el Consejo Europeo, el Consejo de la UE, la Comisión y el Tribunal de Justicia.</p>'''),
        ('Globalización y herramientas', r'''<p>La <b>globalización</b> integra economías y culturas a escala mundial gracias al transporte y las tecnologías de la información; aumenta los intercambios, pero también la competencia y las desigualdades entre territorios. Para estudiar el espacio, la geografía usa <b>mapas</b> (topográficos y temáticos; con escala, orientación, proyección y leyenda), <b>gráficos</b> (climogramas, pirámides, barras), <b>imágenes</b> aéreas y de satélite, <b>Sistemas de Información Geográfica</b> (capas de datos georreferenciados) y fuentes estadísticas como el INE, el CREM o Eurostat.</p>
<div class="box trap"><b>Cuidado</b> Escala 1:50 000 significa que 1 cm del mapa son 50 000 cm (500 m) de la realidad. A mayor denominador, menor escala y menos detalle.</div>'''),
    ],
    reel='g-t1-espana', sim=('escala', 'Calculadora de escalas', 'Elige la escala del mapa y mide una distancia en centímetros: el simulador calcula la distancia real y te dice si es un mapa de gran o pequeña escala.'),
    ejemplos=[
        dict(t='Escala', enun=r'''<p>En un mapa topográfico a escala 1:50 000, la distancia entre el Arsenal de Cartagena y el castillo de la Concepción mide 1,6 cm. ¿Cuál es la distancia real?</p>''',
             sol=r'''<p>1,6 cm × 50 000 = 80 000 cm = <b>800 m</b> en línea recta. Recuerda pasar de centímetros a metros (÷ 100) o a kilómetros (÷ 100 000).</p>'''),
        dict(t='Organización', enun=r'''<p>Explica qué niveles de administración intervienen en la gestión de una playa de La Manga.</p>''',
             sol=r'''<p><b>Estado</b>: el dominio público marítimo-terrestre y la Ley de Costas. <b>Comunidad autónoma</b>: ordenación del territorio, turismo y medio ambiente (el Mar Menor). <b>Municipio</b> (Cartagena o San Javier, según el tramo): limpieza, socorrismo, servicios de playa. <b>Unión Europea</b>: directivas ambientales (calidad de aguas de baño) y fondos. Es un buen ejemplo de cómo se reparten competencias.</p>'''),
        dict(t='Cohesión', enun=r'''<p>¿Por qué la Región de Murcia ha recibido fondos europeos de cohesión? Pon dos ejemplos de inversiones posibles.</p>''',
             sol=r'''<p>Porque su <b>PIB por habitante</b> ha estado por debajo de la media europea, y la política de cohesión destina más recursos a las regiones menos desarrolladas. Ejemplos de inversiones que financian estos fondos: infraestructuras de transporte y agua, depuración y medio ambiente, apoyo a pymes e innovación, formación y empleo.</p>'''),
    ],
    test=[
        dict(q='¿Cuántas comunidades autónomas tiene España?', o=[
            ('17, además de 2 ciudades autónomas', True, 'Ceuta y Melilla.'),
            ('19', False, 'Ceuta y Melilla son ciudades autónomas.'),
            ('50', False, 'Son las provincias.'),
            ('15', False, 'No.')]),
        dict(q='España entró en las Comunidades Europeas en…', o=[
            ('1986', True, 'Junto con Portugal.'),
            ('1978', False, 'Año de la Constitución.'),
            ('2002', False, 'Llegada del euro en monedas y billetes.'),
            ('1992', False, 'Tratado de Maastricht.')]),
        dict(q='Un mapa 1:10 000 frente a uno 1:200 000 es de…', o=[
            ('Mayor escala y más detalle', True, 'Menor denominador.'),
            ('Menor escala', False, 'Al revés.'),
            ('Igual escala', False, 'No.'),
            ('Escala gráfica', False, 'No tiene que ver.')]),
        dict(q='El FEDER es un fondo de la política…', o=[
            ('De cohesión o regional', True, 'Reduce desequilibrios.'),
            ('Agraria', False, 'Esa es la PAC.'),
            ('Monetaria', False, 'No.'),
            ('Exterior', False, 'No.')]),
    ],
    trucos=['Escala: multiplica por el denominador y luego cambia de unidad.', 'Constitución, título VIII: municipios, provincias y comunidades.', 'Cohesión = reducir diferencias entre regiones.'],
    errores=['Decir que Ceuta y Melilla son comunidades autónomas: son ciudades autónomas.', 'Confundir el Consejo Europeo (jefes de Estado o de Gobierno) con el Consejo de Europa (otra organización).', 'Pensar que una escala «grande» abarca más territorio: abarca menos, con más detalle.'],
    videos=[('VcPBtWtIrhs', 'Geografía 2.º Bachillerato. La organización territorial de España (1.ª parte)', 'Rocío Quintano')],
    mas=r'''<p>El visor <a href="https://www.ign.es/iberpix/visor/" rel="noopener" target="_blank">Iberpix del Instituto Geográfico Nacional</a> permite ver mapas topográficos y fotos aéreas de cualquier lugar. Busca tu municipio y compara la ortofoto actual con una antigua.</p>''',
)
