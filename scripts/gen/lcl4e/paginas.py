"""Páginas fijas de la guía de Lengua Castellana y Literatura (4.º ESO)."""
from paginas_comunes import paginas
from . import curriculo

CHULETA = [
    ('Variedades', '01', ['Cooficiales: catalán/valenciano, gallego, euskera, aranés', 'Variedades geográficas, sociales y situacionales · habla murciana: -ico, bajoca, zagal']),
    ('Comprensión', '02', ['Tema: frase nominal · resumen: 25 %, palabras propias, sin opinión', 'Estructura deductiva, inductiva, encuadrada, paralela']),
    ('Argumentación', '03', ['Tesis + argumentos (autoridad, datos, ejemplo, causa, analogía)', 'Falacias: ad hominem, generalización, falso dilema, popularidad']),
    ('Cohesión', '04', ['Sinónimos, hiperónimos, pronombres, elipsis, deícticos', 'Conectores de adición, oposición, causa, consecuencia, orden']),
    ('Léxico', '05', ['Derivación, composición, parasíntesis, siglas, acrónimos, préstamos', 'Sinonimia, antonimia, polisemia, homonimia, hiperonimia']),
    ('Oración simple', '06', ['S concuerda · CD lo/la · CI le · Atributo lo (ser/estar/parecer)', 'C. Pred. concuerda · C. Rég. preposición exigida · impersonales']),
    ('Coordinación y sustantivas', '07', ['Copulativas, disyuntivas, adversativas, explicativas · yuxtapuestas', 'Sustantivas: prueba de «eso» · S, CD, Atrib., C. Rég., CN']),
    ('Relativo y adverbiales', '08', ['Relativo con función · especificativas sin comas, explicativas con comas', 'Causa, fin, condición, concesión, consecuencia, comparación']),
    ('Siglo XIX', '09', ['Romanticismo: Espronceda, Zorrilla, Rivas; Bécquer, Rosalía', 'Realismo: Galdós, Clarín, Pardo Bazán (Naturalismo)']),
    ('Modernismo y 98', '10', ['Darío: belleza, exotismo, musicalidad', 'Unamuno, Machado, Baroja, Azorín, Valle-Inclán (esperpento)']),
    ('El 27', '11', ['Homenaje a Góngora · tradición + vanguardia · Lorca, Alberti, Cernuda…', 'Miguel Hernández (Orihuela): vida, amor y muerte']),
    ('Desde 1939', '12', ['40 angustia · 50 realismo social · 60 experimentación', 'Boom: García Márquez, Vargas Llosa, Cortázar · desde 1975, variedad']),
]

PAGINAS = paginas(dict(cur=curriculo, pau=None, chuleta=CHULETA,
                       para='Para la Lengua Castellana y Literatura de 4.º de ESO: variedades, comprensión y argumentación, cohesión, léxico, sintaxis de la oración simple y compuesta, y literatura de los siglos XIX al XXI.',
                       pills=['▶ 12 reels', '🎛 12 simuladores', '✎ 36 ejemplos resueltos', '✔ Test en cada tema']))
