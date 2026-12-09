from svgs import *
from ._fig import tabla, eje


def figs():
    ev = [(1900, 'emigración a América', AC, 0), (1955, 'éxodo rural', C4, 1), (1960, 'emigración a Europa', C5, 2), (1975, 'fin de la emigración', MU, 3),
          (2000, 'gran inmigración', C6, 0), (2008, 'crisis: retornos', C3, 1), (2022, 'nuevo auge inmigrante', C6, 2)]
    f1 = eje(ev, 1890, 2030, w=540, label='Etapas migratorias de España')
    rows = [('Densidad media', 'unos 97 hab/km² en España', AC), ('Litoral y Madrid', 'densidades altas, crecen', C6), ('Interior', 'baja densidad, envejece', C4),
            ('España vaciada', 'zonas < 10 hab/km² (Serranía Celtibérica)', C5), ('Murcia', 'más de 1,5 millones · unos 135-140 hab/km²', C3)]
    f2 = tabla(rows, x2=140, size=12, label='Distribución de la población')
    return [('Un siglo de migraciones', f1, 'España pasó de ser un país de emigrantes a uno de inmigración a finales del siglo XX.'),
            ('Distribución de la población', f2, 'La población se concentra en la periferia y Madrid; el interior se vacía.')]


T = dict(
    n=8, id='migraciones', titulo='Migraciones, distribución y despoblación', bloque='La ordenación del territorio', saberes=['C2'],
    objetivo='Explicar las etapas de las migraciones exteriores e interiores de España, la inmigración actual y sus efectos, la distribución desigual de la población y el problema de la despoblación rural.',
    flash=[
        'Migraciones exteriores: a América (hasta 1930), a Europa (1960-1975); desde finales del siglo XX, España recibe inmigración.',
        'Migraciones interiores: éxodo rural (1950-1975) hacia Madrid, Barcelona, País Vasco y el litoral; hoy movimientos entre ciudades y hacia las coronas metropolitanas.',
        'Inmigración actual: de Latinoamérica, Marruecos, Europa del Este y jubilados del norte de Europa en el litoral; rejuvenece la población y aporta trabajo.',
        'Densidad = población / superficie. Desigual: alta en el litoral, Madrid y las islas; muy baja en el interior (España vaciada).',
        'Murcia: gran inmigración ligada a la agricultura intensiva, la construcción y los servicios; alta proporción de población extranjera.',
    ],
    cero=[
        'Las personas se mueven buscando trabajo, seguridad o una vida mejor.',
        'Durante muchos años, los españoles se fueron a otros países; ahora España recibe gente de fuera.',
        'Dentro de España, la gente se fue de los pueblos a las ciudades, y muchos pueblos casi se han vaciado.',
    ],
    fondo=[
        ('Migraciones exteriores', r'''<p>Entre finales del siglo XIX y 1930, muchos españoles (gallegos, asturianos, canarios) emigraron a <b>América</b> (Argentina, Cuba, Brasil, Venezuela). Entre 1960 y 1975 la emigración se dirigió a <b>Europa</b> (Francia, Alemania, Suiza), favorecida por el Plan de Estabilización y la demanda de mano de obra europea; las remesas ayudaron al desarrollo. La crisis de 1973 frenó esta corriente y hubo retornos. Desde los años noventa y, sobre todo, entre 2000 y 2008, España se convirtió en un gran país de <b>inmigración</b>; la crisis de 2008 provocó retornos y emigración de jóvenes cualificados, y desde mediados de la década de 2010 la inmigración vuelve a crecer y explica casi todo el aumento de población.</p>'''),
        ('Migraciones interiores', r'''<p>El <b>éxodo rural</b> (1950-1975) llevó a millones de personas del campo (Andalucía, Castilla, Extremadura, Galicia) a las áreas industriales y urbanas (Madrid, Barcelona, País Vasco, Valencia). Causas: mecanización agraria, pobreza rural, oferta de empleo industrial. Efectos: crecimiento urbano desordenado (barrios periféricos), envejecimiento y despoblación de las zonas de salida. Hoy predominan los movimientos <b>intraurbanos</b> y hacia las <b>coronas metropolitanas</b> (por el precio de la vivienda), los desplazamientos diarios de trabajo (commuting) y algunos retornos al medio rural, incluido el teletrabajo.</p>'''),
        ('La inmigración actual', r'''<p>Los inmigrantes llegan sobre todo de <b>Latinoamérica</b>, <b>Marruecos</b> y otros países africanos, <b>Europa del Este</b> y, como residentes jubilados, del norte de Europa (litoral mediterráneo, Canarias, Baleares). Las causas son económicas (diferencias de renta, demanda de trabajo en agricultura, construcción, hostelería y cuidados), familiares y políticas. Efectos: rejuvenecen la población, aumentan la natalidad y la población activa y sostienen sectores enteros; plantean retos de integración, vivienda y servicios, y a veces sufren precariedad y discriminación. La <b>Región de Murcia</b> es una de las comunidades con mayor proporción de población extranjera, muy ligada a la agricultura intensiva del Campo de Cartagena, el Valle del Guadalentín y la Vega del Segura.</p>'''),
        ('Distribución y despoblación', r'''<p>La <b>densidad de población</b> es el número de habitantes por km². España tiene una densidad media de unos 97 hab/km², pero muy desigual: alta en el <b>litoral</b>, <b>Madrid</b>, el valle del Guadalquivir y las islas; muy baja en el <b>interior</b>, especialmente en Castilla y León, Castilla-La Mancha, Aragón y Extremadura. En amplias zonas (como la Serranía Celtibérica) hay menos de 10 hab/km²: es la llamada <b>España vaciada</b>, con envejecimiento, falta de servicios y abandono del territorio. Factores: relieve y clima, historia económica (industrialización periférica), éxodo rural, red de transportes y servicios. Las respuestas incluyen servicios públicos, conectividad digital, incentivos fiscales y estrategias contra el reto demográfico.</p>
<div class="box trap"><b>Cuidado</b> Densidad alta no significa mucha población total: es población por unidad de superficie.</div>'''),
    ],
    reel='g-t8-migraciones', sim=('densidad', 'Densidad y saldo migratorio', 'Compara la densidad de varios territorios y simula la evolución de un pueblo durante diez años según su crecimiento natural y su saldo migratorio.'),
    ejemplos=[
        dict(t='Densidad', enun=r'''<p>Un municipio del noroeste murciano tiene 3 200 habitantes y 640 km². Otro del litoral, 32 000 habitantes y 64 km². Calcula sus densidades y coméntalas.</p>''',
             sol=r'''<p>Interior: 3 200 / 640 = <b>5 hab/km²</b>, densidad muy baja, propia de zonas de montaña en riesgo de despoblación. Litoral: 32 000 / 64 = <b>500 hab/km²</b>, densidad alta por la concentración de actividades (turismo, agricultura intensiva, servicios). Ilustra el contraste interior-litoral también dentro de la Región de Murcia.</p>'''),
        dict(t='Éxodo rural', enun=r'''<p>Explica las causas y consecuencias del éxodo rural en España entre 1950 y 1975.</p>''',
             sol=r'''<p><b>Causas</b>: mecanización del campo (sobra mano de obra), bajos ingresos agrarios, industrialización y oferta de empleo en las ciudades, atracción de la vida urbana. <b>Consecuencias en el origen</b>: despoblación, envejecimiento, abandono de cultivos y de pueblos. <b>En el destino</b>: crecimiento urbano rápido y desordenado, chabolismo y barrios de bloques en la periferia, aumento de la población activa industrial.</p>'''),
        dict(t='Inmigración', enun=r'''<p>Valora los efectos de la inmigración en la Región de Murcia.</p>''',
             sol=r'''<p><b>Positivos</b>: mano de obra para la agricultura intensiva, la construcción y los servicios; rejuvenecimiento de la población y aumento de la natalidad; contribución a la Seguridad Social; diversidad cultural. <b>Retos</b>: integración y aprendizaje del idioma, vivienda digna, precariedad laboral y temporalidad en el campo, necesidad de más servicios educativos y sanitarios, y prevención de la discriminación.</p>'''),
    ],
    test=[
        dict(q='La emigración española a Europa fue máxima entre…', o=[
            ('1960 y 1975', True, 'Francia, Alemania, Suiza.'),
            ('1900 y 1930', False, 'Esa fue hacia América.'),
            ('2000 y 2008', False, 'Etapa de inmigración.'),
            ('1939 y 1950', False, 'No.')]),
        dict(q='La densidad de población se calcula…', o=[
            ('Habitantes / km²', True, 'hab/km².'),
            ('km² / habitantes', False, 'Al revés.'),
            ('Nacimientos / población', False, 'Es la TBN.'),
            ('Habitantes / municipios', False, 'No.')]),
        dict(q='El éxodo rural llevó población hacia…', o=[
            ('Madrid, Barcelona, País Vasco y el litoral', True, 'Áreas industriales.'),
            ('El interior de Castilla', False, 'Era zona de salida.'),
            ('América', False, 'Eso es emigración exterior.'),
            ('Las montañas', False, 'No.')]),
        dict(q='«España vaciada» se refiere a…', o=[
            ('Zonas del interior con muy baja densidad', True, 'Despoblación.'),
            ('Las costas en invierno', False, 'No.'),
            ('Las ciudades dormitorio', False, 'No.'),
            ('Los embalses', False, 'No.')]),
    ],
    trucos=['Migración: causas (expulsión y atracción), etapas con fechas, efectos en origen y destino.', 'Densidad: divide habitantes entre km² y compara con la media española (≈ 97).', 'Ejemplo propio: inmigración y agricultura intensiva en Murcia.'],
    errores=['Decir que España sigue siendo un país de emigrantes.', 'Confundir éxodo rural (interior) con emigración exterior.', 'Dar una densidad sin unidades.'],
    videos=[('rKJNYe0URZI', 'Distribución territorial de la población española', 'Carmen Plutón · Profe online')],
    mas=r'''<p>El <a href="https://econet.carm.es/" rel="noopener" target="_blank">CREM</a> publica la población extranjera por municipios de la Región de Murcia. Busca qué municipios tienen más porcentaje y relaciónalo con su actividad económica.</p>''',
)
