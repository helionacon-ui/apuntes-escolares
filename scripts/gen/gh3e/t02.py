from svgs import *
from ._fig import tabla, flujo


def figs():
    f1 = flujo([('Factores de expulsión', ['pobreza, guerra,', 'paro, clima'], C4), ('Migración', ['legal o irregular,', 'temporal o definitiva'], AC), ('Factores de atracción', ['trabajo, seguridad,', 'familia, estudios'], C6)],
               label='Por qué se emigra', bw=140, h=74)
    rows = [('Siglo XIX-1930', 'emigración española a América (Argentina, Cuba…)', AC), ('1950-1975', 'éxodo rural y emigración a Europa (Francia, Alemania, Suiza)', C2),
            ('Desde 1995', 'llegada de inmigrantes: Marruecos, Ecuador, Rumanía, Colombia…', C3), ('2008-2014', 'crisis: emigran jóvenes con estudios', C4), ('Hoy', 'nueva llegada de inmigrantes, sobre todo de Hispanoamérica', C5)]
    f2 = tabla(rows, x2=120, size=12.5, label='España: de emigrar a recibir')
    return [('Causas', f1, 'Las migraciones combinan motivos que empujan a salir y motivos que atraen a otro lugar.'),
            ('España', f2, 'En un siglo, España pasó de país de emigrantes a país de inmigrantes.')]


T = dict(
    n=2, id='migraciones', titulo='Las migraciones', bloque='Retos del mundo actual', saberes=['A2', 'C1'],
    objetivo='Clasificar las migraciones, explicar sus causas y consecuencias en los lugares de origen y de destino, conocer la historia migratoria de España y de Murcia y valorar la diversidad cultural combatiendo los prejuicios.',
    flash=[
        'Emigrar: salir de un lugar. Inmigrar: llegar a otro.',
        'Tipos: interiores o exteriores, temporales o definitivas, voluntarias o forzosas.',
        'Refugiados: personas que huyen de guerras o persecución; tienen derecho a protección internacional.',
        'España recibe hoy más inmigrantes de los que salen.',
        'Región de Murcia: en torno al 15 % de residentes extranjeros, muchos en la agricultura.',
    ],
    cero=[
        'Las personas siempre se han desplazado en busca de una vida mejor.',
        'Casi todas las familias españolas tienen algún antepasado que emigró.',
        'Detrás de cada migración hay historias personales.',
    ],
    fondo=[
        ('Causas y tipos', r'''<p>Las causas pueden ser <b>económicas</b> (buscar trabajo), <b>políticas</b> (guerras, persecución), <b>ambientales</b> (sequías, catástrofes, cambio climático), <b>familiares</b> o de <b>estudios</b>. Las migraciones <b>forzosas</b> generan refugiados y desplazados. Los grandes destinos actuales son Europa occidental, Norteamérica y los países del golfo Pérsico.</p>'''),
        ('Consecuencias', r'''<p>En el lugar de <b>origen</b>: pierde población joven, recibe remesas (dinero que envían los emigrantes) y puede envejecer. En el de <b>destino</b>: rejuvenece la población, cubre empleos en el campo, la construcción o los cuidados, aumenta la diversidad cultural y necesita políticas de integración. En el Campo de Cartagena y la vega del Segura, la agricultura depende en gran parte del trabajo de personas inmigrantes.</p>'''),
        ('Prejuicios y derechos', r'''<p>Los <b>bulos</b> sobre inmigración son frecuentes: comprobar los datos en fuentes oficiales (INE, ONU) ayuda a desmontarlos. La Declaración Universal de Derechos Humanos reconoce el derecho a salir de cualquier país y a pedir asilo. La convivencia se construye con respeto, aprendizaje de la lengua y participación.</p>
<div class="box trap"><b>Cuidado</b> Un refugiado no es lo mismo que un migrante económico: huye de un peligro para su vida o su libertad.</div>'''),
    ],
    reel='gh3-t2-migraciones', sim=('densidad', 'Densidad y futuro de un municipio', 'Cambia habitantes, superficie, crecimiento natural y saldo migratorio: verás la densidad y la población dentro de diez años.'),
    ejemplos=[
        dict(t='Clasificar', enun='Clasifica: a) una familia de Lorca se muda a Barcelona en 1965; b) una persona huye de una guerra; c) una estudiante de Murcia hace un Erasmus en Francia.',
             sol='<p>Interior/exterior, forzosa/voluntaria, temporal/definitiva.</p><p class="sol-ok">a) interior, voluntaria, definitiva · b) exterior y forzosa (refugiada) · c) exterior, voluntaria y temporal.</p>'),
        dict(t='Consecuencias', enun='Cita dos consecuencias positivas de la inmigración para la Región de Murcia.',
             sol='<p>Piensa en la población y la economía.</p><p class="sol-ok">Rejuvenece la población y aporta trabajadores a la agricultura y los servicios; también enriquece la cultura.</p>'),
        dict(t='Datos', enun='Si un municipio tiene 30 000 habitantes y 4500 son extranjeros, ¿qué porcentaje representan?',
             sol=r'''<p>\(4500/30\,000\cdot100\).</p><p class="sol-ok">15 %.</p>'''),
    ],
    test=[
        dict(q='Una persona que huye de una guerra y pide protección es…', o=[
            ('refugiada', True, 'Migración forzosa.'),
            ('turista', False, 'No.'),
            ('emigrante temporal voluntaria', False, 'No es voluntaria.'),
            ('residente', False, 'No.')]),
        dict(q='Las remesas son…', o=[
            ('dinero que envían los emigrantes a su país', True, 'Muy importantes en muchas economías.'),
            ('un tipo de visado', False, 'No.'),
            ('impuestos de aduanas', False, 'No.'),
            ('barcos', False, 'No.')]),
        dict(q='Entre 1950 y 1975 muchos españoles emigraron a…', o=[
            ('Europa occidental', True, 'Francia, Alemania, Suiza.'),
            ('Asia', False, 'No.'),
            ('África', False, 'No.'),
            ('Oceanía', False, 'Muy pocos.')]),
        dict(q='Un factor de atracción es…', o=[
            ('la oferta de empleo', True, 'Atrae a los migrantes.'),
            ('una guerra', False, 'Es de expulsión.'),
            ('una sequía', False, 'Es de expulsión.'),
            ('el paro', False, 'Es de expulsión.')]),
    ],
    trucos=['Origen y destino: analiza siempre los dos lados.', 'Comprueba datos en fuentes oficiales.', 'Recuerda que España fue país de emigrantes.'],
    errores=['Confundir emigrar e inmigrar.', 'Generalizar a partir de un caso.', 'Llamar «ilegal» a una persona: lo irregular es su situación administrativa.'],
    videos=[('BS6Un6D1cdE', 'Tipos de migraciones en el mundo', 'Profe Carlos Chaves')],
    mas=r'''<p>Entrevista a un familiar mayor: ¿alguien de la familia emigró o llegó de otro lugar? Escribe su historia en una página y compártela con tu clase.</p>''',
)
