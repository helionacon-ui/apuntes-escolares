from svgs import *
from ._fig import rejilla, eje


def figs():
    filas = [('Líder', ['EE. UU.', 'URSS']), ('Economía', ['capitalismo, mercado', 'planificación estatal']), ('Política', ['democracias liberales', 'partido único']),
             ('Alianza militar', ['OTAN (1949)', 'Pacto de Varsovia (1955)']), ('Ayuda', ['Plan Marshall', 'COMECON'])]
    f1 = rejilla(['Bloque occidental', 'Bloque soviético'], filas, w0=110, cw=170, rh=28, size=11.5, label='Los dos bloques')
    f2 = eje([(1939, 'Fin de la guerra', MU, 0), (1945, 'Autarquía y aislamiento', C4, 1), (1953, 'Pactos con EE. UU.', C2, 2), (1959, 'Plan de Estabilización', AC, 0),
              (1962, 'Desarrollismo', C5, 1), (1973, 'Muere Carrero Blanco', C4, 2), (1975.9, 'Muere Franco', C6, 3)],
             1937, 1978, w=560, label='El franquismo (1939-1975)')
    return [('Guerra Fría', f1, 'Dos modelos enfrentados sin guerra directa entre las superpotencias.'),
            ('Franquismo', f2, 'De la autarquía al desarrollismo, siempre como dictadura.')]


T = dict(
    n=11, id='guerra-fria', titulo='Guerra Fría, descolonización y franquismo', bloque='Sociedades y territorios', saberes=['B6', 'B5'],
    objetivo='Explicar la Guerra Fría y sus crisis, la descolonización de Asia y África, y las etapas de la dictadura franquista en España y en la Región de Murcia.',
    flash=[
        'Guerra Fría (1947-1991): EE. UU. frente a la URSS, sin guerra directa.',
        'Crisis: Berlín, Corea, Cuba (1962), Vietnam; muro de Berlín (1961-1989).',
        'Descolonización: India (1947), África (años 60); Tercer Mundo y no alineados.',
        'Franquismo: dictadura personal, represión, autarquía (años 40) y desarrollismo (años 60).',
        'Emigración, turismo y éxodo rural transformaron España y Murcia.',
    ],
    cero=[
        'Tras 1945 el mundo se dividió en dos bloques que competían sin llegar a una guerra directa.',
        'Las colonias de Asia y África consiguieron la independencia.',
        'En España, Franco gobernó como dictador hasta su muerte en 1975.',
    ],
    fondo=[
        ('La Guerra Fría', r'''<p>EE. UU. y la URSS lideraron bloques con sistemas opuestos. Europa quedó dividida por el «telón de acero» y Alemania en dos Estados. Hubo carrera de armamentos nucleares y espacial, y conflictos indirectos: Corea, la <b>crisis de los misiles de Cuba</b> (1962), Vietnam, Afganistán. Etapas de tensión alternaron con la coexistencia pacífica. Terminó con la caída del muro de Berlín (1989) y la disolución de la URSS (1991).</p>'''),
        ('La descolonización', r'''<p>Tras la guerra, las metrópolis europeas estaban debilitadas y crecían los movimientos de independencia. La India se independizó en 1947 (Gandhi, no violencia); en África, la mayoría de países lo hizo hacia 1960, algunos tras guerras (Argelia). Muchos nuevos Estados formaron el movimiento de <b>países no alineados</b>, pero heredaron pobreza, fronteras artificiales y dependencia económica (neocolonialismo).</p>'''),
        ('El franquismo', r'''<p>Franco concentró todos los poderes; se prohibieron partidos, sindicatos libres y otras lenguas en la vida pública; hubo represión, cárcel y exilio. Los años 40 fueron de <b>autarquía</b>, cartillas de racionamiento y hambre. Con la Guerra Fría, EE. UU. se alió con el régimen (1953). El <b>Plan de Estabilización</b> (1959) abrió la economía: llegó el turismo (La Manga creció en los 60), la industria (refinería y Escombreras en Cartagena) y miles de murcianos emigraron a Cataluña o a Europa. Creció la oposición obrera y estudiantil.</p>
<div class="box trap"><b>Cuidado</b> El crecimiento económico de los años 60 no trajo libertades: el régimen siguió siendo una dictadura.</div>'''),
    ],
    reel='gh4-t11-bloques', sim=('bloques', '¿Este u Oeste?', 'Clasifica países, organizaciones y líderes según su bloque, y explora las crisis de la Guerra Fría.'),
    ejemplos=[
        dict(t='Concepto', enun='¿Por qué se llama «fría» a esta guerra?',
             sol='<p>Porque EE. UU. y la URSS nunca lucharon directamente; se enfrentaron mediante armamento, propaganda y conflictos en otros países.</p><p class="sol-ok">Enfrentamiento indirecto.</p>'),
        dict(t='Economía', enun='Compara la autarquía de los 40 con el desarrollismo de los 60.',
             sol='<p>Autarquía: economía cerrada, escasez y racionamiento. Desarrollismo: apertura, inversión extranjera, turismo y crecimiento industrial.</p><p class="sol-ok">Del aislamiento a la apertura económica.</p>'),
        dict(t='Región', enun='Cita dos cambios que el desarrollismo trajo a la Región de Murcia.',
             sol='<p>Turismo en La Manga y la costa; industria en el valle de Escombreras; emigración y éxodo rural.</p><p class="sol-ok">Turismo, industria y emigración.</p>'),
    ],
    test=[
        dict(q='La crisis de los misiles fue en…', o=[
            ('Cuba, 1962', True, 'El momento de máxima tensión.'),
            ('Corea, 1950', False, 'Fue la guerra de Corea.'),
            ('Berlín, 1989', False, 'Caída del muro.'),
            ('Vietnam, 1975', False, 'Fin de esa guerra.')]),
        dict(q='La OTAN agrupaba al bloque…', o=[
            ('occidental', True, 'Liderado por EE. UU.'),
            ('soviético', False, 'Era el Pacto de Varsovia.'),
            ('no alineado', False, 'No.'),
            ('del Eje', False, 'No.')]),
        dict(q='La India se independizó en…', o=[
            ('1947', True, 'Del Reino Unido.'),
            ('1914', False, 'No.'),
            ('1960', False, 'Año de muchas independencias africanas.'),
            ('1989', False, 'No.')]),
        dict(q='El Plan de Estabilización de 1959 supuso…', o=[
            ('la apertura de la economía española', True, 'Fin de la autarquía.'),
            ('el fin de la dictadura', False, 'Siguió hasta 1975.'),
            ('la vuelta de los partidos', False, 'No.'),
            ('la entrada en la CEE', False, 'Fue en 1986.')]),
    ],
    trucos=['Piensa en parejas: OTAN-Varsovia, Marshall-COMECON.', 'Franquismo en dos mitades: autarquía y desarrollismo.', 'Descolonización: primero Asia, luego África.'],
    errores=['Pensar que EE. UU. y la URSS lucharon directamente.', 'Creer que España entró en la CEE con Franco.', 'Olvidar la emigración de los años 60.'],
    videos=[('e3aHWoNLZ6g', 'La Guerra Fría, resumen en 5 minutos', 'Clases Particulares en Ávila'), ('vO2sW48YNuk', 'El franquismo (1939-1975)', 'La cuna de Halicarnaso')],
    mas=r'''<p>Pregunta a tus abuelos o a personas mayores cómo era la vida en la Región en los años 50 o 60: trabajo, escuela, emigración. Haz una pequeña entrevista.</p>''',
)
