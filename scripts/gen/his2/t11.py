from svgs import *
from ._fig import tabla, eje


def figs():
    f1 = eje([(1939, 'fin de la guerra', C4, 0), (1945, 'Fuero de los Españoles', MU, 1), (1953, 'Concordato · bases EE. UU.', AC, 2), (1955, 'ONU', AC, 3),
              (1959, 'Plan de Estabilización', C6, 0), (1962, 'Múnich', C5, 1), (1969, 'Juan Carlos sucesor', MU, 2), (1973, 'Carrero Blanco', C5, 3), (1975, 'muere Franco', C4, 0)], 1936, 1978,
             label='Línea de tiempo del franquismo')
    b = ''
    cols = [('Autarquía (1939-1959)', ['Autosuficiencia y aislamiento', 'Racionamiento y estraperlo', 'INI: industria estatal', 'Salarios bajos, hambre'], C4, 10),
            ('Desarrollismo (1959-1975)', ['Plan de Estabilización (1959)', 'Inversión extranjera y turismo', 'Emigración a Europa y éxodo rural', 'Crecimiento rápido y desigual'], C6, 214)]
    for n, items, c, x in cols:
        b += f'<rect x="{x}" y="8" width="196" height="30" rx="6" fill="{c}" opacity=".15"/>' + txt(x + 98, 28, n, c, 13, 'middle', True)
        for k, it in enumerate(items):
            b += f'<rect x="{x}" y="{46 + k * 38}" width="196" height="32" rx="6" fill="{c}" opacity=".06" stroke="{c}"/>' + txt(x + 98, 66 + k * 38, it, FG, 11, 'middle')
    f2 = svg(420, 206, b, 'Comparación entre la autarquía y el desarrollismo')
    return [('Casi cuarenta años de dictadura', f1, 'Del aislamiento de la posguerra a la integración en el bloque occidental y la crisis final.'),
            ('Dos modelos económicos', f2, 'El Plan de Estabilización de 1959 marca el giro de la autarquía a la apertura.')]


T = dict(
    n=11, id='franquismo', titulo='El franquismo (1939-1975)', bloque='Siglo XX', saberes=['A9', 'B1'],
    objetivo='Explicar los fundamentos ideológicos e institucionales de la dictadura, la represión, la evolución de la política exterior, el paso de la autarquía al desarrollismo y la oposición al régimen.',
    flash=[
        'Dictadura personal de Franco: ejército, Iglesia (nacionalcatolicismo) y partido único (Movimiento).',
        'Leyes Fundamentales en lugar de constitución (Fuero del Trabajo 1938 … Ley Orgánica del Estado 1967).',
        'Represión: ejecuciones, cárceles, depuraciones, exilio; Ley de Responsabilidades Políticas (1939).',
        'Exterior: aislamiento (1946) → Concordato y acuerdos con EE. UU. (1953) → ONU (1955).',
        'Economía: autarquía (1939-1959) → Plan de Estabilización (1959) → desarrollismo, turismo y emigración.',
    ],
    cero=[
        'Tras la guerra, Franco concentró todo el poder: no había partidos, ni elecciones libres, ni libertad de prensa. Quien había apoyado a la República podía acabar en la cárcel o en el exilio.',
        'Los años cuarenta fueron de hambre: cartillas de racionamiento y mercado negro. En los sesenta el país cambió rápido: turismo, fábricas, coches, emigración a las ciudades y a Europa.',
        'La economía se modernizó, pero el régimen siguió siendo una dictadura hasta la muerte de Franco en 1975.',
    ],
    fondo=[
        ('Naturaleza del régimen', r'''<p>Franco era jefe del Estado, del Gobierno, del ejército y del partido único (<b>Movimiento Nacional</b>). El régimen se apoyaba en el <b>ejército</b>, la <b>Iglesia</b> católica (nacionalcatolicismo) y la Falange, y en distintas «familias» (militares, falangistas, católicos, monárquicos, tecnócratas) que Franco equilibraba. En lugar de constitución hubo <b>Leyes Fundamentales</b>: Fuero del Trabajo (1938), Ley Constitutiva de las Cortes (1942), Fuero de los Españoles y Ley de Referéndum (1945), Ley de Sucesión (1947), Principios del Movimiento (1958) y Ley Orgánica del Estado (1967). Las Cortes no eran elegidas libremente. La <b>represión</b> fue masiva en la posguerra: ejecuciones, campos de concentración, cárceles, depuración de funcionarios y maestros, y un exilio de cientos de miles de personas.</p>'''),
        ('Política exterior y economía', r'''<p>En la Segunda Guerra Mundial España pasó de la neutralidad a la no beligerancia (entrevista de Hendaya con Hitler, 1940; División Azul) y volvió a la neutralidad. Tras la derrota del Eje, la ONU recomendó retirar a los embajadores (1946): <b>aislamiento</b>. La Guerra Fría cambió la situación: <b>Concordato</b> con el Vaticano y <b>acuerdos con EE. UU.</b> (bases militares) en 1953, y entrada en la <b>ONU</b> en 1955. La <b>autarquía</b> llevó al estancamiento; en 1959 los tecnócratas aprobaron el <b>Plan de Estabilización</b>, que abrió la economía. En los años sesenta llegó el <b>desarrollismo</b>, con Planes de Desarrollo, turismo masivo, inversión extranjera y remesas de los emigrantes.</p>'''),
        ('Oposición y crisis final', r'''<p>Tras la guerrilla (maquis) de los años cuarenta, la oposición se reorganizó: huelgas (Barcelona 1951, Asturias 1962), protestas universitarias (1956), reunión de Múnich (1962), sindicato clandestino <b>Comisiones Obreras</b>, partidos en la clandestinidad (PCE, PSOE) y nacionalismos. <b>ETA</b> inició el terrorismo. En los años setenta el régimen entró en crisis: Proceso de Burgos (1970), asesinato de <b>Carrero Blanco</b> por ETA (1973), crisis del petróleo, últimas ejecuciones (septiembre de 1975) y conflicto del Sáhara. Franco murió el 20 de noviembre de 1975; Juan Carlos, designado sucesor en 1969, fue proclamado rey.</p>
<div class="box trap"><b>Cuidado</b> El crecimiento de los años sesenta no fue un «milagro» del régimen solo: influyeron la expansión europea, el turismo, las remesas de los emigrantes y el giro de 1959 que el propio régimen había evitado durante veinte años.</div>'''),
    ],
    reel='h-t11-franquismo', sim=('franquismo', 'Etapas del franquismo', 'Elige una etapa de la dictadura: el simulador compara política, economía, sociedad y relaciones internacionales en ese momento.'),
    ejemplos=[
        dict(t='Concepto', enun=r'''<p>Define autarquía.</p>''',
             sol=r'''<p>Política económica del primer franquismo (1939-1959) basada en la autosuficiencia: reducir al mínimo las importaciones, fuerte intervención del Estado (precios, racionamiento, INI) e industrialización dirigida. Provocó escasez, mercado negro (estraperlo), hambre y estancamiento económico.</p>'''),
        dict(t='Pregunta corta', enun=r'''<p>Explica el Plan de Estabilización de 1959.</p>''',
             sol=r'''<p>Conjunto de medidas de los ministros tecnócratas, con apoyo del FMI y la OCDE, para frenar la inflación y abrir la economía: devaluación de la peseta, liberalización del comercio y de la inversión extranjera, control del gasto público. Tras un breve ajuste, permitió el fuerte crecimiento de los años sesenta (desarrollismo).</p>'''),
        dict(t='Pregunta corta', enun=r'''<p>¿Cómo salió España del aislamiento internacional?</p>''',
             sol=r'''<p>Con la Guerra Fría, el anticomunismo del régimen lo hizo útil para Occidente. En 1953 firmó el <b>Concordato</b> con la Santa Sede y los <b>Pactos de Madrid</b> con EE. UU. (bases militares a cambio de ayuda económica y militar). En 1955 ingresó en la <b>ONU</b> y en 1959 el presidente Eisenhower visitó Madrid. Pero no fue admitido en la Comunidad Económica Europea por no ser una democracia.</p>'''),
    ],
    test=[
        dict(q='La autarquía fue…', o=[
            ('La política de autosuficiencia económica de 1939-1959', True, 'Con racionamiento y estraperlo.'),
            ('El sistema de partidos del franquismo', False, 'Había partido único.'),
            ('Un pacto con EE. UU.', False, 'Eso fue en 1953.'),
            ('El turismo de los años sesenta', False, 'Eso es desarrollismo.')]),
        dict(q='España entró en la ONU en…', o=[
            ('1955', True, 'En plena Guerra Fría.'),
            ('1945', False, 'Fue excluida.'),
            ('1975', False, 'No.'),
            ('1986', False, 'Es la entrada en la CEE.')]),
        dict(q='¿Qué NO era un pilar del régimen?', o=[
            ('Los partidos políticos libres', True, 'Estaban prohibidos.'),
            ('El ejército', False, 'Sí lo era.'),
            ('La Iglesia católica', False, 'Sí: nacionalcatolicismo.'),
            ('El Movimiento Nacional', False, 'Partido único.')]),
        dict(q='Carrero Blanco fue asesinado por ETA en…', o=[
            ('1973', True, 'Era presidente del Gobierno.'),
            ('1959', False, 'Plan de Estabilización.'),
            ('1981', False, '23-F.'),
            ('1969', False, 'Designación de Juan Carlos.')]),
    ],
    trucos=['Dos etapas económicas: autarquía / desarrollismo, con 1959 en medio.', 'Exterior: 1946 aislamiento, 1953 pactos, 1955 ONU.', 'Leyes Fundamentales: no es una constitución.'],
    errores=['Llamar «constitución» a las Leyes Fundamentales.', 'Atribuir el desarrollo solo a la acción del régimen.', 'Olvidar la represión y el exilio.'],
    videos=[('vO2sW48YNuk', 'El franquismo (1939-1975)', 'La cuna de Halicarnaso'), ('RuenhGh8aZs', 'El franquismo: resumen fundamental', 'La cuna de Halicarnaso')],
    mas=r'''<p>Pregunta en tu familia cómo fueron los años sesenta: muchas familias murcianas emigraron a Cataluña, Madrid, Francia o Alemania. La historia oral es una fuente histórica.</p>''',
)
