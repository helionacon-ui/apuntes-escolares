from svgs import *
from ._fig import flujo, tabla


def figs():
    f1 = flujo([('Población 16+', ['en edad', 'de trabajar'], MU), ('Activos', ['trabajan o', 'buscan empleo'], AC), ('Ocupados', ['tienen', 'empleo'], C6), ('Parados', ['buscan y', 'no encuentran'], C4)],
               label='Clasificación de la población (EPA)', bw=110)
    rows = [('PIB', 'valor de lo producido en un año', AC), ('PIB per cápita', 'PIB / población', C2), ('Tasa de paro', 'parados / activos · 100', C4),
            ('Tasa de actividad', 'activos / población 16+ · 100', C5), ('Inactivos', 'estudiantes, jubilados… (no buscan)', MU)]
    f2 = tabla(rows, x2=150, size=12.5, label='Indicadores')
    return [('Población', f1, 'Solo son parados quienes buscan empleo activamente.'),
            ('Indicadores', f2, 'Medir la economía permite comparar y decidir.')]


T = dict(
    n=5, id='produccion-empleo', titulo='Producción, crecimiento y empleo', bloque='Conocimiento económico', saberes=['B3'],
    objetivo='Explicar qué mide el PIB y sus límites, distinguir crecimiento y desarrollo, y calcular e interpretar las tasas de actividad y de paro a partir de datos.',
    flash=[
        'PIB: valor de los bienes y servicios finales producidos en un territorio en un año.',
        'PIB per cápita: PIB dividido entre la población.',
        'Crecimiento ≠ desarrollo (salud, educación, igualdad, ambiente).',
        'Activos = ocupados + parados.',
        'Tasa de paro = parados / activos · 100.',
    ],
    cero=[
        'Para saber cómo va la economía se mide cuánto se produce.',
        'También importa cuánta gente tiene trabajo.',
        'Producir más no siempre significa vivir mejor.',
    ],
    fondo=[
        ('El PIB', r'''<p>El <b>producto interior bruto</b> suma el valor de los bienes y servicios finales producidos en un territorio en un año. Si crece, decimos que la economía crece. Dividido entre la población da el <b>PIB per cápita</b>, útil para comparar países o regiones. Tiene límites: no cuenta el trabajo doméstico ni el voluntariado, ni descuenta la contaminación.</p>'''),
        ('Crecimiento y desarrollo', r'''<p>El <b>desarrollo</b> incluye salud, educación, igualdad y calidad ambiental. El <b>Índice de Desarrollo Humano</b> (IDH) combina esperanza de vida, educación y renta. Un crecimiento que destruya recursos como el Mar Menor no es sostenible.</p>'''),
        ('El empleo', r'''<p>La <b>Encuesta de Población Activa</b> (EPA, del INE) clasifica a la población de 16 años o más en <b>activos</b> (ocupados y parados) e <b>inactivos</b> (estudiantes, jubilados, personas que no buscan empleo). La <b>tasa de paro</b> es el porcentaje de parados entre los activos. Hay paro estacional (turismo, campañas agrícolas), estructural y por crisis.</p>
<div class="box trap"><b>Cuidado</b> Un estudiante que no busca trabajo no es parado: es inactivo.</div>'''),
    ],
    reel='ee4-t5-empleo', sim=('epa', 'Calculadora de la EPA', 'Ajusta ocupados, parados e inactivos de una región imaginaria: calcula las tasas y mira qué pasa con la tasa de paro si parados desanimados dejan de buscar.'),
    ejemplos=[
        dict(t='Tasa de paro', enun='Una ciudad tiene 80 000 ocupados y 20 000 parados. ¿Tasa de paro?',
             sol='<p>Activos = 100 000; 20 000 / 100 000 · 100 = 20 %.</p><p class="sol-ok">20 %.</p>'),
        dict(t='Clasificar', enun='Clasifica: una jubilada, un chico que busca su primer empleo y una camarera.',
             sol='<p>Inactiva, parado y ocupada.</p><p class="sol-ok">Inactivo, parado, ocupado.</p>'),
        dict(t='PIB per cápita', enun='Un país tiene un PIB de 50 000 millones de euros y 2 millones de habitantes. ¿PIB per cápita?',
             sol='<p>50 000 000 000 / 2 000 000 = 25 000 €.</p><p class="sol-ok">25 000 € por persona.</p>'),
    ],
    test=[
        dict(q='El PIB mide…', o=[
            ('el valor de la producción de un año', True, 'Bienes y servicios finales.'),
            ('el dinero ahorrado', False, 'No.'),
            ('la población', False, 'No.'),
            ('los impuestos', False, 'No.')]),
        dict(q='Activos son…', o=[
            ('ocupados más parados', True, 'Quienes trabajan o buscan.'),
            ('solo los ocupados', False, 'Faltan los parados.'),
            ('toda la población', False, 'No.'),
            ('los inactivos', False, 'No.')]),
        dict(q='Un estudiante que no busca trabajo es…', o=[
            ('inactivo', True, 'No está en el mercado laboral.'),
            ('parado', False, 'No busca empleo.'),
            ('ocupado', False, 'No trabaja.'),
            ('activo', False, 'No.')]),
        dict(q='El IDH tiene en cuenta…', o=[
            ('salud, educación y renta', True, 'Desarrollo humano.'),
            ('solo el PIB', False, 'No.'),
            ('solo el paro', False, 'No.'),
            ('la inflación', False, 'No.')]),
    ],
    trucos=['Paro sobre activos, no sobre población total.', 'Inactivo = no busca.', 'Per cápita = por persona.'],
    errores=['Calcular la tasa de paro sobre toda la población.', 'Contar a los estudiantes como parados.', 'Creer que más PIB siempre es más bienestar.'],
    videos=[('6lXfSzYRah0', 'Problema de tasas de actividad, empleo y paro', 'Economia con Inma')],
    mas=r'''<p>Consulta en la web del INE la tasa de paro de la Región de Murcia en la última EPA y compárala con la de España.</p>''',
)
