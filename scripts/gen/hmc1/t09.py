from svgs import *
from ._fig import tabla, eje


def figs():
    f1 = eje([(1939.7, 'Polonia', C5, 0), (1940.4, 'Francia cae', C5, 1), (1941.5, 'ataque a la URSS', C4, 2), (1941.9, 'Pearl Harbor', C2, 3),
              (1943.1, 'Stalingrado', AC, 0), (1944.4, 'Normandía', AC, 1), (1945.35, 'Alemania se rinde', C6, 2), (1945.6, 'Hiroshima', C3, 3)], 1939, 1946,
             label='Cronología de la Segunda Guerra Mundial')
    rows = [('Muertos', 'unos 60 millones, la mitad civiles', C5), ('Holocausto', 'unos 6 millones de judíos asesinados', C4), ('ONU', '1945, Carta de San Francisco', AC),
            ('Núremberg', 'juicio a dirigentes nazis', C3), ('Mundo bipolar', 'EE. UU. frente a URSS', C2)]
    f2 = tabla(rows, x2=120, size=13, label='Consecuencias de la guerra')
    return [('Cronología', f1, 'De la guerra relámpago alemana al giro de 1942-1943.'),
            ('Consecuencias', f2, 'La guerra más mortífera de la historia.')]


T = dict(
    n=9, id='segunda-guerra', titulo='La Segunda Guerra Mundial y el Holocausto', bloque='Sociedades en el tiempo', saberes=['A7', 'C1'],
    objetivo='Explicar las causas, fases y consecuencias de la Segunda Guerra Mundial, conocer el Holocausto y valorar la memoria de las víctimas y los derechos humanos.',
    flash=[
        'Causas: Versalles, crisis, expansionismo nazi, política de apaciguamiento.',
        '1 de septiembre de 1939: Alemania invade Polonia.',
        '1942-1943: giro (Midway, El Alamein, Stalingrado).',
        '1945: rendición de Alemania (mayo) y de Japón tras Hiroshima y Nagasaki (agosto-septiembre).',
        'Holocausto: genocidio planificado de unos seis millones de judíos.',
    ],
    cero=[
        'Hitler quería expandir Alemania por Europa.',
        'Fue una guerra mundial con frentes en Europa, África y el Pacífico.',
        'Los nazis asesinaron sistemáticamente a millones de personas.',
    ],
    fondo=[
        ('Causas', r'''<p>El revanchismo por Versalles, la crisis de 1929 y la ideología expansionista nazi (el «espacio vital»). Hitler rearmó Alemania, se anexionó Austria (1938) y los Sudetes checos (Acuerdos de Múnich): Francia y Reino Unido practicaron el <b>apaciguamiento</b>. En agosto de 1939 firmó un pacto de no agresión con Stalin y el 1 de septiembre invadió Polonia.</p>'''),
        ('Las victorias del Eje (1939-1941)', r'''<p>Con la <b>guerra relámpago</b> (Blitzkrieg) Alemania ocupó Polonia, Dinamarca, Noruega, los Países Bajos y Francia (1940). Gran Bretaña resistió en la batalla de Inglaterra. En junio de 1941 Hitler atacó la URSS. En diciembre de 1941 Japón bombardeó <b>Pearl Harbor</b> y EE. UU. entró en la guerra.</p>'''),
        ('El giro y el final (1942-1945)', r'''<p>En 1942-1943 los Aliados frenaron al Eje en Midway (Pacífico), El Alamein (África) y <b>Stalingrado</b> (la gran derrota alemana). Los Aliados desembarcaron en Italia (1943) y en <b>Normandía</b> (6 de junio de 1944). Alemania se rindió en mayo de 1945. EE. UU. lanzó bombas atómicas sobre <b>Hiroshima</b> y Nagasaki (agosto de 1945) y Japón se rindió.</p>'''),
        ('El Holocausto y la posguerra', r'''<p>Los nazis persiguieron a judíos, gitanos, homosexuales, discapacitados y opositores. Desde 1942 aplicaron la «solución final»: el exterminio en campos como <b>Auschwitz</b>. Unos seis millones de judíos fueron asesinados (la Shoá). Miles de republicanos españoles murieron en Mauthausen. Tras la guerra: juicios de <b>Núremberg</b>, creación de la <b>ONU</b> (1945) y Declaración Universal de Derechos Humanos (1948).</p>
<div class="box trap"><b>Cuidado</b> El Holocausto fue un genocidio planificado por el Estado, no un efecto secundario de la guerra.</div>'''),
    ],
    reel='hm1-t9-segunda', sim=('frentes', 'Ordena la guerra', 'Pon en orden los grandes acontecimientos de 1938 a 1945 y descubre su importancia.'),
    ejemplos=[
        dict(t='Apaciguamiento', enun='¿Qué fue la política de apaciguamiento y por qué fracasó?',
             sol=r'''<p class="sol-ok">Ceder ante las exigencias de Hitler (Austria, Sudetes) para evitar la guerra; fracasó porque animó su expansión.</p>'''),
        dict(t='Giro', enun='¿Por qué Stalingrado fue un punto de inflexión?',
             sol=r'''<p class="sol-ok">Fue la primera gran derrota alemana: un ejército entero capturado; desde entonces la URSS avanzó hacia Berlín.</p>'''),
        dict(t='Memoria', enun='¿Por qué es importante el Día de la Memoria del Holocausto (27 de enero)?',
             sol=r'''<p class="sol-ok">Recuerda a las víctimas el día de la liberación de Auschwitz (1945) y nos alerta contra el odio y el racismo.</p>'''),
    ],
    test=[
        dict(q='La guerra empezó con la invasión de…', o=[('Polonia', True, '1 de septiembre de 1939.'), ('Francia', False, '1940.'), ('la URSS', False, '1941.'), ('Austria', False, 'Anexión de 1938.')]),
        dict(q='EE. UU. entró en la guerra tras…', o=[('Pearl Harbor', True, 'Diciembre de 1941.'), ('Stalingrado', False, 'No.'), ('Normandía', False, 'Lo hizo él.'), ('Múnich', False, 'No.')]),
        dict(q='El desembarco de Normandía fue en…', o=[('junio de 1944', True, 'Día D.'), ('1942', False, 'No.'), ('1945', False, 'No.'), ('1943', False, 'Italia.')]),
        dict(q='La ONU se creó en…', o=[('1945', True, 'San Francisco.'), ('1919', False, 'Sociedad de Naciones.'), ('1948', False, 'DUDH.'), ('1957', False, 'Roma.')]),
    ],
    trucos=['Tres fases: Eje gana (39-41), giro (42-43), Aliados ganan (44-45).', 'Une Holocausto con DUDH y ONU.', 'Fechas clave: 1-9-1939 y 1945.'],
    errores=['Decir que la guerra empezó en 1941.', 'Olvidar el frente del Pacífico.', 'Minimizar el Holocausto.'],
    videos=[('8WgyyDfEc60', 'La Segunda Guerra Mundial explicada en 17 minutos', 'Clases Particulares en Ávila')],
    mas=r'''<p>Lee fragmentos del <i>Diario de Ana Frank</i> o busca la historia de los españoles deportados a Mauthausen.</p>''',
)
