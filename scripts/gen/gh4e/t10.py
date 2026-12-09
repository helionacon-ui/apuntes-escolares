from svgs import *
from ._fig import eje, tabla


def figs():
    f1 = eje([(1939.7, 'Invasión de Polonia', C4, 0), (1940.5, 'Cae Francia', C2, 1), (1941.5, 'Ataque a la URSS', C4, 2), (1941.95, 'Pearl Harbor', C5, 3),
              (1943.1, 'Stalingrado', AC, 0), (1944.4, 'Normandía', C2, 1), (1945.35, 'Rendición alemana', C6, 2), (1945.6, 'Hiroshima', MU, 3)],
             1939, 1946.5, w=560, label='Segunda Guerra Mundial (1939-1945)')
    rows = [('Eje', 'Alemania, Italia, Japón', C4), ('Aliados', 'Reino Unido, Francia, URSS, EE. UU., China', C2),
            ('Holocausto', 'exterminio de unos 6 millones de judíos', MU), ('Víctimas', 'entre 50 y 60 millones de muertos', AC),
            ('Paz', 'ONU (1945), juicios de Núremberg', C6)]
    f2 = tabla(rows, x2=110, size=12.5, label='Bandos y consecuencias')
    return [('Cronología', f1, 'Del avance del Eje (1939-1942) a la victoria aliada (1943-1945).'),
            ('Bandos y balance', f2, 'La guerra más mortífera de la historia.')]


T = dict(
    n=10, id='segunda-guerra', titulo='La Segunda Guerra Mundial y el Holocausto', bloque='Sociedades y territorios', saberes=['B4', 'C1'],
    objetivo='Explicar las causas, fases y consecuencias de la Segunda Guerra Mundial, el Holocausto como genocidio y la creación de la ONU, valorando la memoria de las víctimas.',
    flash=[
        'Causas: Versalles, crisis de 1929, expansionismo nazi, política de apaciguamiento.',
        '1 de septiembre de 1939: Alemania invade Polonia.',
        '1939-1942: avance del Eje; 1942-1945: victoria aliada (Stalingrado, Normandía).',
        'Holocausto: genocidio planificado de unos 6 millones de judíos, además de gitanos y otros grupos.',
        'Consecuencias: ONU (1945), bombas atómicas, división del mundo en bloques.',
    ],
    cero=[
        'Alemania nazi quiso dominar Europa y en 1939 empezó una guerra mundial.',
        'Murieron más civiles que soldados.',
        'Los nazis asesinaron de forma sistemática a millones de personas en campos de exterminio.',
    ],
    fondo=[
        ('Causas y primeras fases', r'''<p>Hitler rompió el Tratado de Versalles, se anexionó Austria y los Sudetes; Francia y Reino Unido cedieron (<b>apaciguamiento</b>, Múnich 1938). Tras el pacto germano-soviético, Alemania invadió Polonia en 1939. La <b>guerra relámpago</b> le dio Francia en 1940; Reino Unido resistió. En 1941 Alemania atacó la URSS y Japón atacó <b>Pearl Harbor</b>, lo que metió a EE. UU. en la guerra.</p>'''),
        ('Victoria aliada', r'''<p>Desde 1942-1943 el Eje retrocede: <b>Stalingrado</b>, El Alamein, Midway. En junio de 1944 los aliados desembarcan en <b>Normandía</b>. Alemania se rinde en mayo de 1945; Japón, en agosto, tras las bombas atómicas de <b>Hiroshima y Nagasaki</b>. España, oficialmente no beligerante, envió la División Azul a luchar contra la URSS.</p>'''),
        ('Holocausto y consecuencias', r'''<p>El nazismo persiguió a judíos, gitanos, discapacitados, homosexuales y opositores. Desde 1942 aplicó la «solución final»: campos de exterminio como <b>Auschwitz</b>. Unos 6 millones de judíos fueron asesinados. Miles de republicanos españoles murieron en el campo de Mauthausen. Tras la guerra se juzgó a los dirigentes nazis en <b>Núremberg</b>, se creó la <b>ONU</b> (1945) y en 1948 se aprobó la Declaración Universal de los Derechos Humanos.</p>
<div class="box trap"><b>Cuidado</b> El Holocausto no fue un efecto secundario de la guerra: fue un genocidio planificado por un Estado.</div>'''),
    ],
    reel='gh4-t10-mundial', sim=('frentes', 'Ordena la guerra', 'Pon en orden los grandes acontecimientos de 1938 a 1945 y descubre su importancia.'),
    ejemplos=[
        dict(t='Causas', enun='¿Qué fue la política de apaciguamiento y por qué fracasó?',
             sol='<p>Ceder ante Hitler para evitar la guerra (Múnich, 1938). Fracasó porque Hitler siguió expandiéndose e invadió Polonia.</p><p class="sol-ok">Las concesiones animaron la agresión.</p>'),
        dict(t='Giro', enun='¿Por qué Stalingrado se considera un punto de inflexión?',
             sol='<p>Fue la primera gran derrota alemana en el Este (1943); desde entonces la URSS avanzó hacia Berlín.</p><p class="sol-ok">Cambio de tendencia.</p>'),
        dict(t='Memoria', enun='¿Por qué es importante estudiar el Holocausto hoy?',
             sol='<p>Para recordar a las víctimas, entender a dónde llevan el racismo y el odio, y defender los derechos humanos.</p><p class="sol-ok">Memoria y prevención.</p>'),
    ],
    test=[
        dict(q='La Segunda Guerra Mundial empezó con la invasión de…', o=[
            ('Polonia', True, '1 de septiembre de 1939.'),
            ('Francia', False, 'Fue en 1940.'),
            ('la URSS', False, 'Fue en 1941.'),
            ('Austria', False, 'Anexión en 1938, sin guerra.')]),
        dict(q='EE. UU. entró en la guerra tras…', o=[
            ('el ataque a Pearl Harbor', True, 'Diciembre de 1941.'),
            ('el desembarco de Normandía', False, 'Ya estaba en guerra.'),
            ('Stalingrado', False, 'No.'),
            ('la caída de Francia', False, 'No.')]),
        dict(q='Auschwitz fue…', o=[
            ('un campo de exterminio nazi', True, 'En la Polonia ocupada.'),
            ('una batalla', False, 'No.'),
            ('un tratado', False, 'No.'),
            ('una ciudad japonesa', False, 'No.')]),
        dict(q='Al terminar la guerra se creó…', o=[
            ('la ONU', True, 'En 1945.'),
            ('la Sociedad de Naciones', False, 'En 1919.'),
            ('la Unión Europea', False, 'Mucho después.'),
            ('la Triple Entente', False, 'Primera Guerra Mundial.')]),
    ],
    trucos=['Dos mitades: avance del Eje y victoria aliada; la bisagra es 1942-1943.', 'Asocia 1941 con la entrada de URSS y EE. UU.', 'Recuerda 1945 = ONU.'],
    errores=['Pensar que España combatió oficialmente.', 'Reducir el Holocausto a una cifra sin entender su planificación.', 'Confundir Hiroshima con Pearl Harbor.'],
    videos=[('8WgyyDfEc60', 'La Segunda Guerra Mundial explicada en 17 minutos', 'Clases Particulares en Ávila')],
    mas=r'''<p>Investiga a los republicanos de la Región de Murcia deportados a Mauthausen: hay listados públicos y estudios de memoria histórica sobre ellos.</p>''',
)
