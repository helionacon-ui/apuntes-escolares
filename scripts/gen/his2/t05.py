from svgs import *
from ._fig import tabla, eje


def figs():
    f1 = eje([(1808, 'Aranjuez · Bayona · 2 de mayo', C4, 0), (1810, 'Cortes de Cádiz', AC, 1), (1812, 'Constitución', AC, 2), (1814, 'vuelve Fernando VII', C5, 3),
              (1820, 'Riego: Trienio', C6, 2), (1823, 'Cien Mil Hijos', C5, 1), (1830, 'Pragmática Sanción', MU, 0), (1833, 'muere Fernando VII', MU, 3)], 1805, 1836,
             label='Línea de tiempo de 1808 a 1833')
    rows = [('Soberanía', 'nacional (art. 3)', AC), ('Poderes', 'división: Cortes con el rey, rey, tribunales', C6),
            ('Sufragio', 'universal masculino indirecto', C3), ('Religión', 'católica, única y oficial (art. 12)', C4),
            ('Derechos', 'libertad de imprenta, igualdad ante la ley, propiedad', C5), ('Territorio', 'españoles «de ambos hemisferios»', MU)]
    f2 = tabla(rows, x2=110, size=11.5, label='Principios de la Constitución de 1812')
    return [('Veinticinco años decisivos', f1, 'Guerra, revolución liberal y vuelta al absolutismo: el péndulo de 1808-1833.'),
            ('La Constitución de 1812', f2, 'Primera constitución española elaborada por representantes de la nación: liberal, pero confesional.')]


T = dict(
    n=5, id='cadiz', titulo='Crisis del Antiguo Régimen (1808-1833): guerra, Cádiz y Fernando VII', bloque='Siglo XIX', saberes=['A4', 'A1'],
    objetivo='Explicar la guerra de la Independencia, la obra de las Cortes de Cádiz y la Constitución de 1812, y la alternancia entre absolutismo y liberalismo en el reinado de Fernando VII; comentar fuentes de la época.',
    flash=[
        '1808: motín de Aranjuez (cae Godoy), abdicaciones de Bayona (el trono pasa a José Bonaparte), levantamiento del 2 de mayo.',
        'Guerra de la Independencia (1808-1814): Bailén, guerrillas, apoyo británico.',
        'Cortes de Cádiz (1810) y Constitución de 1812: soberanía nacional, división de poderes, sufragio universal masculino indirecto.',
        'Fernando VII: Manifiesto de los Persas y decreto de Valencia (1814) → absolutismo; Riego (1820) → Trienio Liberal; 1823 → Década Ominosa.',
        'Pragmática Sanción (1830): permite reinar a Isabel; origen del carlismo.',
    ],
    cero=[
        'En 1808 Napoleón aprovechó la crisis de la monarquía para colocar a su hermano José en el trono. La población se levantó y empezó una guerra de seis años.',
        'Mientras tanto, en Cádiz, diputados de toda España y América redactaron la primera Constitución: el rey ya no era el dueño del poder, sino la nación.',
        'Cuando volvió Fernando VII, anuló esa Constitución. Durante veinte años se alternaron absolutismo y liberalismo.',
    ],
    fondo=[
        ('1808: guerra y revolución', r'''<p>Tras el Tratado de Fontainebleau (1807), tropas francesas entraron en España. El <b>motín de Aranjuez</b> (marzo de 1808) provocó la caída de Godoy y la abdicación de Carlos IV en su hijo Fernando. En <b>Bayona</b> Napoleón obligó a ambos a cederle el trono, que entregó a <b>José I</b>, con una carta otorgada (Estatuto de Bayona). El <b>2 de mayo</b> Madrid se levantó; surgieron <b>juntas</b> provinciales que asumieron la soberanía y se coordinaron en la Junta Suprema Central. La guerra tuvo victorias españolas como <b>Bailén</b> (1808), una dura ocupación, guerrillas y la ayuda del ejército británico de Wellington. Terminó en 1814 tras el Tratado de Valençay.</p>'''),
        ('Las Cortes de Cádiz', r'''<p>Reunidas desde 1810 en la ciudad sitiada, las Cortes proclamaron la <b>soberanía nacional</b> y aprobaron leyes que desmontaban el Antiguo Régimen: libertad de imprenta, abolición de los señoríos jurisdiccionales y de la Inquisición. La <b>Constitución de 1812</b> («la Pepa», 19 de marzo) estableció la soberanía nacional, la <b>división de poderes</b>, el sufragio universal masculino indirecto, derechos individuales y la confesionalidad católica. Los diputados se dividieron entre <b>liberales</b> y <b>absolutistas</b> (o «serviles»).</p>'''),
        ('El reinado de Fernando VII', r'''<p>En 1814, apoyado por el <b>Manifiesto de los Persas</b> (firmado por 69 diputados absolutistas), Fernando VII anuló con el <b>decreto de Valencia</b> la obra de Cádiz y restauró el absolutismo (<b>Sexenio absolutista</b>, 1814-1820). El pronunciamiento de <b>Riego</b> (1820) le obligó a jurar la Constitución: <b>Trienio Liberal</b> (1820-1823). La intervención de la Santa Alianza (<b>Cien Mil Hijos de San Luis</b>) devolvió el poder absoluto: <b>Década Ominosa</b> (1823-1833), con dura represión. Mientras tanto se independizaron casi todas las colonias americanas (1810-1824). Con la <b>Pragmática Sanción</b> (1830) Fernando permitió reinar a su hija Isabel; su hermano Carlos no lo aceptó: origen del <b>carlismo</b>.</p>
<div class="box trap"><b>Cuidado</b> La Constitución de 1812 es liberal pero no establece la libertad religiosa: el artículo 12 prohíbe cualquier religión distinta de la católica.</div>'''),
    ],
    reel='h-t5-cadiz', sim=('comentario', 'Comentario guiado: la Constitución de 1812', 'Lee unos artículos de la Constitución de 1812 y avanza por los pasos del comentario (clasificación, ideas, contexto, valoración). En cada paso escribe tu respuesta y compárala con un modelo.'),
    ejemplos=[
        dict(t='Pregunta corta', enun=r'''<p>¿Qué fue el Manifiesto de los Persas?</p>''',
             sol=r'''<p>Documento firmado en abril de 1814 por 69 diputados absolutistas y dirigido a Fernando VII a su regreso a España. Criticaba la obra de las Cortes de Cádiz y pedía al rey que restableciera la monarquía absoluta. Fernando VII se apoyó en él para anular la Constitución de 1812 con el decreto de Valencia (4 de mayo de 1814) e iniciar el Sexenio absolutista.</p>'''),
        dict(t='Fuente', enun=r'''<blockquote class="texto"><p>«Art. 3. La soberanía reside esencialmente en la Nación, y por lo mismo pertenece a ésta exclusivamente el derecho de establecer sus leyes fundamentales.»</p><p class="muted">Constitución política de la Monarquía española, Cádiz, 1812.</p></blockquote><p>Explica la idea principal y su importancia.</p>''',
             sol=r'''<p>El artículo establece la <b>soberanía nacional</b>: el poder supremo pertenece a la nación (el conjunto de los ciudadanos) y no al rey. Es la base del liberalismo político y rompe con el absolutismo, en el que la soberanía residía en el monarca por derecho divino. Por eso Fernando VII anuló la Constitución en 1814.</p>'''),
        dict(t='Causas y consecuencias', enun=r'''<p>Explica las causas y consecuencias del Trienio Liberal.</p>''',
             sol=r'''<p><b>Causa</b>: el pronunciamiento del comandante Riego en Cabezas de San Juan (1 de enero de 1820), con tropas que debían embarcar hacia América, obligó al rey a jurar la Constitución de 1812. <b>Consecuencias</b>: se restablecieron las reformas de Cádiz, los liberales se dividieron en moderados y exaltados, hubo oposición absolutista (Regencia de Urgel) y, en 1823, la intervención francesa de los Cien Mil Hijos de San Luis repuso el absolutismo.</p>'''),
    ],
    test=[
        dict(q='En las abdicaciones de Bayona (1808) la corona pasó a…', o=[
            ('Napoleón, que la entregó a su hermano José', True, 'José I Bonaparte.'),
            ('Fernando VII', False, 'Fernando también abdicó.'),
            ('Godoy', False, 'Había caído en Aranjuez.'),
            ('Las Cortes', False, 'No.')]),
        dict(q='La Constitución de 1812 estableció…', o=[
            ('Soberanía nacional y división de poderes', True, 'Base del liberalismo.'),
            ('Soberanía compartida rey-Cortes', False, 'Eso es moderantismo (1845).'),
            ('Libertad de cultos', False, 'Era confesional católica.'),
            ('Sufragio femenino', False, 'Llegó en 1931.')]),
        dict(q='El Trienio Liberal empezó con…', o=[
            ('El pronunciamiento de Riego (1820)', True, 'En Cabezas de San Juan.'),
            ('Los Cien Mil Hijos de San Luis', False, 'Lo terminaron, en 1823.'),
            ('El decreto de Valencia', False, 'Restauró el absolutismo en 1814.'),
            ('La Pragmática Sanción', False, 'Es de 1830.')]),
        dict(q='La Pragmática Sanción de 1830…', o=[
            ('Permitía reinar a las mujeres: Isabel heredaría el trono', True, 'Origen del conflicto carlista.'),
            ('Abolía la Inquisición', False, 'No.'),
            ('Era una constitución', False, 'No.'),
            ('Daba la independencia a América', False, 'No.')]),
    ],
    trucos=['1808-1814-1820-1823-1833: cada fecha cambia el régimen.', 'Comentario de fuente: clasifica, extrae ideas, contextualiza, valora.', 'Cita el número del artículo cuando comentes una constitución.'],
    errores=['Confundir la soberanía nacional (1812) con la soberanía compartida (1845, 1876).', 'Decir que la Constitución de 1812 permitía la libertad religiosa.', 'Olvidar la independencia de América en el contexto.'],
    videos=[('qZDBt8tSYDg', 'La crisis del Antiguo Régimen (1788-1833)', 'La cuna de Halicarnaso'), ('O74lqDTVRBc', 'Las Cortes de Cádiz y la Constitución de 1812', 'La cuna de Halicarnaso')],
    mas=r'''<p>La <a href="https://www.cervantesvirtual.com/" rel="noopener" target="_blank">Biblioteca Virtual Miguel de Cervantes</a> reúne el texto completo de las constituciones españolas y de muchos documentos del siglo XIX.</p>''',
)
