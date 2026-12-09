from svgs import *
from ._fig import tabla, caja
import math


def figs():
    W, H = 480, 200
    b = ''
    # irregular
    b += f'<rect x="10" y="20" width="140" height="140" rx="6" fill="none" stroke="{LN}"/>' + txt(80, 14, 'Irregular', C4, 12, 'middle', True)
    for p in ['30,40 70,55 95,45 130,60', '25,90 60,85 90,100 135,95', '40,140 70,120 110,135 130,150', '70,55 60,85 70,120', '95,45 90,100 110,135']:
        b += f'<polyline points="{p}" fill="none" stroke="{C4}" stroke-width="2.5"/>'
    # ortogonal
    b += f'<rect x="170" y="20" width="140" height="140" rx="6" fill="none" stroke="{LN}"/>' + txt(240, 14, 'Ortogonal (cuadrícula)', AC, 12, 'middle', True)
    for i in range(5):
        b += line(180 + i * 30, 30, 180 + i * 30, 150, AC, 2) + line(180, 30 + i * 30, 300, 30 + i * 30, AC, 2)
    # radiocéntrico
    b += f'<rect x="330" y="20" width="140" height="140" rx="6" fill="none" stroke="{LN}"/>' + txt(400, 14, 'Radiocéntrico', C6, 12, 'middle', True)
    for r in (20, 40, 60):
        b += f'<circle cx="400" cy="90" r="{r}" fill="none" stroke="{C6}" stroke-width="2"/>'
    for k in range(8):
        a = k * math.pi / 4
        b += line(400, 90, 400 + 66 * math.cos(a), 90 + 66 * math.sin(a), C6, 2)
    b += txt(80, 180, 'casco medieval', MU, 10.5) + txt(240, 180, 'ensanche', MU, 10.5) + txt(400, 180, 'en torno a un centro', MU, 10.5)
    f1 = svg(W, H, b, 'Tipos de plano urbano')
    rows = [('Casco histórico', 'plano irregular, monumentos, terciarización', C4), ('Ensanche', 'siglo XIX-XX, cuadrícula, burguesía', AC), ('Periferia', 'barrios obreros, polígonos, bloques', C5),
            ('Urbanizaciones', 'baja densidad, chalés, coche', C6), ('Área metropolitana', 'ciudad central y coronas', C3)]
    f2 = tabla(rows, x2=150, size=12, label='Estructura de la ciudad española')
    return [('Tipos de plano', f1, 'El plano refleja la historia: irregular en los cascos medievales (Murcia tiene origen islámico), ortogonal en los ensanches.'),
            ('La estructura urbana', f2, 'Del centro a la periferia, las ciudades españolas muestran sus etapas de crecimiento.')]


T = dict(
    n=9, id='urbano', titulo='El espacio urbano y el sistema de ciudades', bloque='La ordenación del territorio', saberes=['C3'],
    objetivo='Definir la ciudad y el proceso de urbanización, analizar la morfología y la estructura urbana con un plano, explicar los problemas urbanos y la jerarquía del sistema de ciudades español.',
    flash=[
        'Ciudad: criterios cuantitativos (en España, más de 10 000 habitantes) y cualitativos (funciones no agrarias, paisaje denso, modo de vida).',
        'Urbanización: preindustrial (lenta), industrial (1850-1975, rápida por el éxodo rural), postindustrial (desde 1975: crecimiento metropolitano y disperso).',
        'Morfología: emplazamiento, situación, plano (irregular, ortogonal, radiocéntrico, lineal), trama y edificación.',
        'Estructura: casco histórico, ensanche, periferia (barrios obreros, polígonos), urbanizaciones de baja densidad, áreas metropolitanas.',
        'Sistema urbano: jerarquía (Madrid y Barcelona en la cima; metrópolis regionales; ciudades medias) y ejes (Mediterráneo, Ebro, Cantábrico, Madrid).',
    ],
    cero=[
        'En España, la gran mayoría de la población vive en ciudades.',
        'Las ciudades crecen por capas: el centro antiguo, los ensanches, los barrios nuevos.',
        'El plano de una ciudad es como un libro de historia: cada calle cuenta cuándo se hizo.',
    ],
    fondo=[
        ('Ciudad y urbanización', r'''<p>Para el INE son urbanos los municipios con más de <b>10 000 habitantes</b>; pero también cuentan criterios <b>cualitativos</b>: predominio de actividades secundarias y terciarias, alta densidad de edificación, centralidad y modo de vida urbano. La <b>urbanización</b> (proporción de población que vive en ciudades) fue lenta hasta mediados del siglo XIX (<b>etapa preindustrial</b>: ciudades amuralladas, funciones administrativas, comerciales y religiosas). En la <b>etapa industrial</b> (1850-1975) creció con la industria y el <b>éxodo rural</b>: derribo de murallas, ensanches burgueses, barrios obreros y, desde 1960, crecimiento masivo de la periferia. En la <b>etapa postindustrial</b> el crecimiento se frena en las ciudades centrales y se extiende a las <b>áreas metropolitanas</b> y a la ciudad <b>dispersa</b> (urbanizaciones de baja densidad).</p>'''),
        ('Morfología urbana', r'''<p>El <b>emplazamiento</b> es el lugar concreto sobre el que se asienta la ciudad (un cerro defensivo, un puerto natural, un vado); la <b>situación</b>, su posición respecto al entorno (cruce de caminos, costa). <b>Cartagena</b> tiene un emplazamiento de puerto natural protegido entre colinas; <b>Murcia</b>, junto al Segura en una vega fértil. El <b>plano</b> puede ser <b>irregular</b> (calles estrechas y tortuosas, típico de cascos medievales y de origen islámico, como el de Murcia, fundada en el siglo IX), <b>ortogonal</b> o en cuadrícula (ensanches como el de Barcelona de Cerdà), <b>radiocéntrico</b> (en torno a un centro) o <b>lineal</b> (a lo largo de una vía). La <b>trama</b> puede ser cerrada o abierta, y la <b>edificación</b>, en manzana cerrada, bloque abierto o vivienda unifamiliar.</p>'''),
        ('Estructura urbana y problemas', r'''<p>El <b>casco histórico</b> concentra el patrimonio y las funciones administrativas y comerciales; sufre a veces degradación, envejecimiento o <b>gentrificación</b> y presión turística; se rehabilita. Los <b>ensanches</b> (finales del XIX y comienzos del XX) nacieron para la burguesía con plano ortogonal y calles anchas; hoy son centros de negocios. La <b>periferia</b> incluye barrios obreros, polígonos de vivienda, áreas industriales y grandes centros comerciales; y en las últimas décadas, urbanizaciones de baja densidad que dependen del automóvil. <b>Problemas</b>: precio de la vivienda, tráfico y contaminación, segregación social, consumo de suelo, residuos. <b>Soluciones</b>: planeamiento urbanístico (PGOU), transporte público, rehabilitación, ciudad compacta y sostenible.</p>'''),
        ('El sistema urbano español', r'''<p>Las ciudades forman una <b>red jerarquizada</b> según su población y funciones: en la cúspide, <b>Madrid</b> y <b>Barcelona</b>, metrópolis nacionales con proyección internacional; después, <b>metrópolis regionales</b> (Valencia, Sevilla, Bilbao, Zaragoza, Málaga); luego ciudades medias y pequeñas. Los principales <b>ejes</b> son el Mediterráneo, el valle del Ebro, el eje cantábrico, el del Guadalquivir y el radial de Madrid. En la Región de Murcia destacan <b>Murcia</b> (uno de los municipios más poblados de España, cerca de medio millón de habitantes), <b>Cartagena</b> (más de 200 000) y <b>Lorca</b>, articuladas con el corredor mediterráneo.</p>
<div class="box trap"><b>Cuidado</b> Emplazamiento (el sitio concreto) y situación (la relación con el entorno) no son lo mismo.</div>'''),
    ],
    reel='g-t9-urbano', sim=('plano', '¿Qué parte de la ciudad es?', 'Lee la descripción de un barrio y decide si es casco histórico, ensanche, periferia obrera, urbanización de baja densidad o área industrial.'),
    ejemplos=[
        dict(t='Plano', enun=r'''<p>Describe cómo sería un plano de Murcia de su centro a la periferia.</p>''',
             sol=r'''<p>Un <b>casco antiguo</b> junto al Segura, de plano <b>irregular</b> heredado de la ciudad islámica y medieval, con calles estrechas y plazas en torno a la catedral; <b>ensanches</b> y grandes avenidas de los siglos XIX y XX, con trama más regular; <b>barrios periféricos</b> y pedanías en la huerta, con polígonos industriales y centros comerciales en las salidas de las autovías; y nuevas <b>urbanizaciones</b> hacia el norte y el sur. Refleja todas las etapas de la urbanización.</p>'''),
        dict(t='Emplazamiento', enun=r'''<p>Explica el emplazamiento y la situación de Cartagena.</p>''',
             sol=r'''<p><b>Emplazamiento</b>: una bahía profunda y abrigada entre colinas (Molinete, Concepción...), un <b>puerto natural</b> excelente y defendible. <b>Situación</b>: en el sureste peninsular, en la ruta del Mediterráneo occidental hacia el norte de África y el Atlántico; por eso fue fundada por los cartagineses (Qart Hadasht), fue ciudad romana importante y base naval moderna.</p>'''),
        dict(t='Problemas', enun=r'''<p>Señala tres problemas de las ciudades españolas actuales y una solución para cada uno.</p>''',
             sol=r'''<p><b>Acceso a la vivienda</b> (precios y alquileres altos): vivienda pública y de alquiler asequible. <b>Tráfico y contaminación</b>: transporte público, carriles bici, zonas de bajas emisiones. <b>Degradación o turistificación de los cascos históricos</b>: rehabilitación, regulación de pisos turísticos, comercio de proximidad. También: dispersión urbana (ciudad compacta) y segregación social (políticas de barrios).</p>'''),
    ],
    test=[
        dict(q='Un plano en cuadrícula es típico de…', o=[
            ('Los ensanches', True, 'Siglo XIX.'),
            ('Los cascos medievales', False, 'Irregular.'),
            ('Las urbanizaciones dispersas', False, 'No.'),
            ('Los barrios islámicos', False, 'No.')]),
        dict(q='El INE considera urbano un municipio con más de…', o=[
            ('10 000 habitantes', True, 'Criterio estadístico.'),
            ('1 000', False, 'No.'),
            ('100 000', False, 'Grandes ciudades.'),
            ('2 000', False, 'Es el umbral de lo rural.')]),
        dict(q='La gentrificación es…', o=[
            ('La sustitución de población de un barrio por otra de mayor renta', True, 'Sube el precio, se van los vecinos.'),
            ('El derribo de murallas', False, 'No.'),
            ('El éxodo rural', False, 'No.'),
            ('La construcción de polígonos', False, 'No.')]),
        dict(q='En la cúspide del sistema urbano español están…', o=[
            ('Madrid y Barcelona', True, 'Metrópolis nacionales.'),
            ('Murcia y Cartagena', False, 'No.'),
            ('Sevilla y Bilbao', False, 'Metrópolis regionales.'),
            ('Todas las capitales de provincia', False, 'No.')]),
    ],
    trucos=['Comentar un plano: localización, emplazamiento y situación, tipos de plano por zonas, funciones, problemas.', 'Asocia cada etapa histórica con una parte de la ciudad.', 'Usa Murcia y Cartagena como ejemplos.'],
    errores=['Confundir emplazamiento y situación.', 'Llamar «ensanche» a cualquier barrio nuevo.', 'Olvidar las áreas metropolitanas al hablar del crecimiento actual.'],
    videos=[('vw_BCZnMIS4', 'La estructura y el plano de la ciudad', 'Carmen Plutón · Profe online')],
    mas=r'''<p>Con el visor <a href="https://www.ign.es/iberpix/visor/" rel="noopener" target="_blank">Iberpix</a> puedes ver la foto aérea de tu ciudad en distintas fechas. Identifica el casco histórico, el ensanche y la periferia.</p>''',
)
