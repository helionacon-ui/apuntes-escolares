from ej import *

E = {
    1: [
        rel('Transcribe al castellano.', [('θ', 't'), ('φ', 'f'), ('χ', 'c / qu'), ('υ', 'i')], ['θέατρον > teatro.'], ['θ > t, φ > f, χ > c/qu, υ > i.']),
        opc('El espíritu áspero (῾) sobre una vocal inicial se transcribe como…', ['h', 'nada', 's'], 0, ['ἱστορία > historia.'], ['h.']),
        opc('La iota suscrita (ᾳ, ῃ, ῳ) aparece casi siempre en…', ['el dativo singular', 'el nominativo plural', 'el acusativo'], 0, ['τῷ λόγῳ.'], ['Dativo singular.']),
    ],
    2: [
        num('¿Cuántos casos tiene el griego clásico?', 5, ['No tiene ablativo.'], ['5.']),
        rel('Declinación.', [('ἡ χώρα', '1.ª'), ('ὁ λόγος', '2.ª'), ('τὸ δῶρον', '2.ª (neutro)'), ('ἡ γνώμη', '1.ª')], ['-ος/-ον: 2.ª.'], ['χώρα y γνώμη 1.ª; λόγος y δῶρον 2.ª.']),
        opc('«τὰ ζῷα τρέχει»: el verbo va en singular porque…', ['el sujeto es neutro plural', 'es un error', 'ζῷα es singular'], 0, ['Regla del neutro plural.'], ['Neutro plural con verbo en singular: «los animales corren».']),
    ],
    3: [
        opc('El tema de un nombre de la 3.ª declinación se obtiene…', ['del genitivo singular quitando -ος', 'del nominativo', 'del dativo plural'], 0, ['φύλαξ, φύλακ-ος.'], ['Del genitivo sin -ος.']),
        rel('Comparación irregular de ἀγαθός.', [('comparativo', 'ἀμείνων'), ('superlativo', 'ἄριστος')], ['Aristocracia.'], ['ἀμείνων, ἄριστος.']),
        rel('Tipo de tema.', [('πόλις, -εως', 'tema en -ι'), ('βασιλεύς, -έως', 'tema en -ευ'), ('γένος, -ους', 'tema en -σ')], ['Formas contractas.'], ['πόλις -ι, βασιλεύς -ευ, γένος -σ.']),
    ],
    4: [
        rel('Valor de αὐτός.', [('ὁ αὐτὸς ἀνήρ (atributivo)', 'el mismo hombre'), ('αὐτὸς ὁ ἀνήρ (predicativo)', 'el hombre mismo'), ('casos oblicuos sin artículo', 'él, lo, le')], ['Depende de la posición.'], ['Atributivo «el mismo»; predicativo «mismo»; oblicuo «él».']),
        rel('Une cada demostrativo.', [('οὗτος', 'este (lo dicho)'), ('ὅδε', 'este (lo que sigue)'), ('ἐκεῖνος', 'aquel')], ['ὅδε anuncia.'], ['οὗτος, ὅδε, ἐκεῖνος.']),
        opc('τις, τι sin acento propio es…', ['indefinido (alguien, algo)', 'interrogativo', 'relativo'], 0, ['Enclítico.'], ['Indefinido.']),
    ],
    5: [
        rel('Analiza las formas de λύω.', [('λύσω', 'futuro'), ('ἔλυσα', 'aoristo sigmático'), ('ἔλυον', 'imperfecto'), ('λέλυκα', 'perfecto')], ['Aumento: pasado; σ: futuro/aoristo.'], ['Futuro, aoristo, imperfecto y perfecto.']),
        opc('El aumento ἐ- aparece…', ['solo en tiempos pasados del indicativo', 'en todos los modos', 'en el futuro'], 0, ['Indica pasado.'], ['Solo en el indicativo pasado.']),
        opc('La característica del optativo es…', ['-οι-', 'vocal larga', '-σ-'], 0, ['λύοιμι.'], ['-οι-.']),
    ],
    6: [
        opc('ἐλύθην es…', ['aoristo pasivo: fui desatado', 'futuro activo', 'presente medio'], 0, ['-θη-.'], ['Aoristo pasivo.']),
        opc('Un verbo deponente como βούλομαι tiene…', ['forma media o pasiva y significado activo', 'forma activa y significado pasivo', 'solo infinitivo'], 0, ['«quiero».'], ['Forma media, significado activo.']),
        rel('Contracción.', [('ε + ε', 'ει'), ('ο + ε', 'ου'), ('α + ε', 'α')], ['ποιέ-ετε > ποιεῖτε.'], ['ει, ου, α.']),
    ],
    7: [
        opc('Traduce «τοῦ ἡλίου δύνοντος».', ['al ponerse el sol', 'el sol se puso', 'del sol que se pone siempre'], 0, ['Genitivo absoluto.'], ['«Al ponerse el sol».']),
        rel('Valor temporal del participio.', [('presente', 'simultáneo'), ('aoristo', 'anterior'), ('futuro', 'posterior (a menudo final)')], ['Respecto del verbo principal.'], ['Presente simultáneo, aoristo anterior, futuro posterior.']),
        opc('«ἔλαθε φυγών» significa…', ['huyó sin ser visto', 'casualmente huyó', 'quiso huir'], 0, ['λανθάνω + participio predicativo.'], ['Huyó a escondidas.']),
    ],
    8: [
        rel('Preposición y caso.', [('ἐν', '+ dativo: en'), ('εἰς', '+ acusativo: hacia'), ('ἐκ / ἀπό', '+ genitivo: desde')], ['ἐν τῇ πόλει.'], ['ἐν + D, εἰς + Ac, ἐκ/ἀπό + G.']),
        opc('«σοφὸς ὁ ἀνήρ» es una oración…', ['nominal: «el hombre es sabio»', 'interrogativa', 'sin sujeto'], 0, ['Se omite εἰμί.'], ['Nominal pura.']),
        rel('Valor del caso.', [('dativo con εἰμί', 'posesivo'), ('genitivo tras comparativo', 'de comparación'), ('acusativo de duración', 'extensión en el tiempo')], ['ἔστι μοι: tengo.'], ['Posesivo, comparación y extensión.']),
    ],
    9: [
        rel('Valor de la conjunción.', [('ἵνα + subjuntivo', 'final'), ('ὅτι + indicativo', 'completiva o causal'), ('ὥστε + infinitivo', 'consecutiva'), ('ἐάν + subjuntivo', 'condicional eventual')], ['ἵνα: para que.'], ['Final, completiva/causal, consecutiva y condicional.']),
        opc('Partículas como δέ, γάρ, οὖν son pospositivas: van…', ['en segunda posición', 'al principio', 'al final'], 0, ['Nunca encabezan.'], ['En segunda posición.']),
        opc('εἰ + optativo… ἄν + optativo expresa una condición…', ['potencial', 'real', 'irreal'], 0, ['Posible.'], ['Potencial.']),
    ],
    10: [
        rel('Significado del componente.', [('demo-', 'pueblo'), ('-cracia', 'poder'), ('cali-', 'bello'), ('-grafía', 'escritura')], ['Democracia, caligrafía.'], ['demo pueblo, cracia poder, cali bello, grafía escritura.']),
        rel('Sufijo.', [('-itis', 'inflamación'), ('-ismo', 'doctrina'), ('-ista', 'agente'), ('-ico', 'relativo a')], ['Apendicitis.'], ['-itis, -ismo, -ista, -ico.']),
        rel('Prefijo.', [('a(n)-', 'sin'), ('anti-', 'contra'), ('hipo-', 'debajo'), ('peri-', 'alrededor')], ['Anónimo: sin nombre.'], ['a- sin, anti- contra, hipo- debajo, peri- alrededor.']),
    ],
    11: [
        num('¿Cuántos cantos tiene cada poema homérico?', 24, ['Uno por letra.'], ['24.']),
        rel('Une cada obra o autor.', [('Ilíada', 'la cólera de Aquiles'), ('Odisea', 'el regreso de Odiseo'), ('Safo', 'lírica monódica'), ('Píndaro', 'lírica coral (epinicios)')], ['Epinicio: canto de victoria.'], ['Ilíada, Odisea, Safo y Píndaro.']),
        vf('Rasgos de la fábula esópica:', [('animales con rasgos humanos', True), ('moraleja', True), ('relato breve en prosa', True), ('24 cantos en hexámetros', False)], ['Esopo.'], ['Animales, brevedad, prosa y moraleja.']),
    ],
    12: [
        rel('Une cada autor con su género.', [('Sófocles', 'tragedia'), ('Aristófanes', 'comedia antigua'), ('Heródoto', 'historiografía'), ('Demóstenes', 'oratoria')], ['Filípicas: Demóstenes.'], ['Sófocles, Aristófanes, Heródoto y Demóstenes.']),
        opc('La tragedia nace del culto a…', ['Dioniso', 'Zeus', 'Atenea'], 0, ['Dionisias.'], ['Dioniso.']),
        opc('La catarsis es…', ['la purificación de las emociones del espectador', 'un tipo de verso', 'el coro'], 0, ['Aristóteles, Poética.'], ['Purificación de las pasiones.']),
    ],
}
