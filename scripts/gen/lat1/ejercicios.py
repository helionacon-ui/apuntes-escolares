from ej import *

E = {
    1: [
        vf('¿Lengua romance (derivada del latín)?', [('castellano', True), ('francés', True), ('rumano', True), ('inglés', False)], ['El inglés es germánico.'], ['Castellano, francés y rumano sí; inglés no.']),
        rel('Pronunciación clásica.', [('c', '/k/ siempre'), ('v', '/u/'), ('ae', '/ai/'), ('qu', '/kw/')], ['Cicero = /kikero/.'], ['c /k/, v /u/, ae /ai/, qu /kw/.']),
        opc('Las palabras latinas de dos sílabas llevan el acento…', ['en la primera', 'en la última', 'donde sea'], 0, ['ROsa.'], ['En la primera (penúltima).']),
    ],
    2: [
        num('¿Cuántos casos tiene el latín?', 6, ['Nom., voc., ac., gen., dat., abl.'], ['6.']),
        rel('Forma de «rosa, -ae» (1.ª).', [('rosam', 'acusativo singular'), ('rosarum', 'genitivo plural'), ('rosis', 'dativo/ablativo plural'), ('rosa', 'nominativo/vocativo/ablativo singular')], ['-am acusativo.'], ['rosam Ac sg; rosarum G pl; rosis D/Ab pl; rosa N/V/Ab sg.']),
        txt('3.ª persona del plural del presente de «sum».', ['sunt'], ['sum, es, est, sumus, estis…'], ['sunt.']),
    ],
    3: [
        rel('Forma de «dominus, -i» (2.ª).', [('domine', 'vocativo singular'), ('dominum', 'acusativo singular'), ('domini', 'genitivo singular / nominativo plural'), ('dominos', 'acusativo plural')], ['Vocativo en -e.'], ['domine, dominum, domini, dominos.']),
        opc('Nominativo plural de «templum».', ['templa', 'templi', 'templos'], 0, ['Neutro plural en -a.'], ['templa.']),
        opc('«Puellae bonae» concuerda en…', ['género, número y caso', 'solo número', 'solo género'], 0, ['Concordancia completa.'], ['Género, número y caso.']),
    ],
    4: [
        rel('Conjugación según el infinitivo.', [('amare', '1.ª'), ('monere', '2.ª'), ('regere', '3.ª'), ('audire', '4.ª')], ['-āre, -ēre, -ĕre, -īre.'], ['1.ª, 2.ª, 3.ª y 4.ª.']),
        txt('Imperfecto de «amo», 1.ª persona del singular.', ['amabam'], ['Tema + -ba- + -m.'], ['amabam.']),
        opc('«reges» puede ser futuro de «rego» (tú regirás) porque en la 3.ª el futuro usa…', ['-am, -es, -et', '-bo, -bis, -bit', '-ba-'], 0, ['3.ª y 4.ª.'], ['-am, -es, -et.']),
    ],
    5: [
        opc('El genitivo singular de la 3.ª declinación termina en…', ['-is', '-ae', '-i'], 0, ['rex, regis.'], ['-is.']),
        txt('Acusativo singular de «rex, regis».', ['regem'], ['Raíz reg- + -em.'], ['regem.']),
        opc('Genitivo plural de «civis» (tema en -i).', ['civium', 'civum', 'civis'], 0, ['-ium.'], ['civium.']),
    ],
    6: [
        rel('Declinación.', [('manus, -us', '4.ª'), ('res, rei', '5.ª'), ('dies, diei', '5.ª'), ('exercitus, -us', '4.ª')], ['-ei: 5.ª.'], ['manus y exercitus 4.ª; res y dies 5.ª.']),
        rel('¿Preposición de acusativo o de ablativo?', [('ad', 'acusativo'), ('per', 'acusativo'), ('cum', 'ablativo'), ('ex', 'ablativo')], ['cum: con.'], ['ad y per acusativo; cum y ex ablativo.']),
        opc('«in urbem» significa…', ['a la ciudad (hacia)', 'en la ciudad', 'desde la ciudad'], 0, ['in + acusativo: dirección.'], ['Hacia la ciudad.']),
    ],
    7: [
        txt('Tema de perfecto de «amo, amas, amare, amavi, amatum».', ['amav-', 'amav'], ['4.ª forma sin -i.'], ['amav-.']),
        rel('Tiempo verbal.', [('amavit', 'perfecto: amó / ha amado'), ('amaverat', 'pluscuamperfecto: había amado'), ('amaverit', 'futuro perfecto: habrá amado')], ['-era- pluscuamperfecto.'], ['Perfecto, pluscuamperfecto y futuro perfecto.']),
        opc('El relativo concuerda con su antecedente en…', ['género y número', 'caso', 'todo'], 0, ['El caso, según su función.'], ['Género y número.']),
    ],
    8: [
        orden('Ordena el método de traducción.', ['Localizar el verbo', 'Buscar el sujeto en nominativo', 'Identificar los complementos', 'Traducir en orden castellano'], ['El verbo da la persona.'], ['Verbo → sujeto → complementos → traducir.']),
        opc('En el diccionario buscas «regem» como…', ['rex, regis', 'regem', 'rego'], 0, ['Por el enunciado.'], ['rex, regis.']),
        opc('Traduce «Puella rosam amat».', ['La niña ama la rosa.', 'La rosa ama a la niña.', 'Las niñas aman las rosas.'], 0, ['Puella nominativo; rosam acusativo.'], ['La niña ama la rosa.']),
    ],
    9: [
        rel('¿Patrimonial o cultismo?', [('ojo', 'patrimonial'), ('ocular', 'cultismo'), ('llave', 'patrimonial'), ('clave', 'cultismo')], ['Los cultismos apenas cambian.'], ['ojo y llave patrimoniales; ocular y clave cultismos.']),
        opc('«llave / clave» es un ejemplo de…', ['doblete', 'latinismo', 'préstamo griego'], 0, ['Mismo étimo, dos vías.'], ['Doblete.']),
        opc('¿De qué forma latina procede «rey»?', ['regem (acusativo)', 'rex (nominativo)', 'regis (genitivo)'], 0, ['El castellano parte del acusativo.'], ['regem.']),
    ],
    10: [
        orden('Ordena las etapas de Roma.', ['Monarquía (753 a. C.)', 'República (509 a. C.)', 'Imperio (27 a. C.)'], ['Augusto, primer emperador.'], ['Monarquía → República → Imperio.']),
        num('¿Cuántos cónsules gobernaban cada año en la República?', 2, ['Colegialidad.'], ['Dos.']),
        num('Año del fin del Imperio romano de Occidente.', 476, ['Rómulo Augústulo.'], ['476.']),
    ],
    11: [
        rel('Partes del nombre de Marcus Tullius Cicero.', [('Marcus', 'praenomen'), ('Tullius', 'nomen (familia)'), ('Cicero', 'cognomen')], ['Tria nomina.'], ['Praenomen, nomen y cognomen.']),
        rel('Lugar de ocio.', [('carreras de carros', 'circo'), ('gladiadores', 'anfiteatro'), ('comedias y tragedias', 'teatro'), ('baños', 'termas')], ['Circo Máximo.'], ['Circo, anfiteatro, teatro y termas.']),
        opc('Los lares y penates eran…', ['dioses protectores del hogar', 'magistrados', 'esclavos'], 0, ['Culto doméstico.'], ['Dioses del hogar.']),
    ],
    12: [
        num('Año del desembarco romano en Ampurias (a. C.).', 218, ['Segunda guerra púnica.'], ['218 a. C.']),
        num('Año en que Escipión toma Carthago Nova (a. C.).', 209, ['Pocos años después.'], ['209 a. C.']),
        vf('Elementos de una ciudad romana:', [('foro', True), ('teatro', True), ('acueducto', True), ('catedral gótica', False)], ['El gótico es medieval.'], ['Foro, templos, teatro, termas, acueducto.']),
    ],
}
