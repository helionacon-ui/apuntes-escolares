from ej import *

E = {
    1: [
        num('¿Cuántas letras tiene el alfabeto griego?', 24, ['Alfa a omega.'], ['24.']),
        rel('¿Vocal breve o larga?', [('ε', 'breve'), ('η', 'larga'), ('ο', 'breve'), ('ω', 'larga')], ['Ómicron: o pequeña; omega: o grande.'], ['ε y ο breves; η y ω largas.']),
        opc('El signo «;» en un texto griego es…', ['el signo de interrogación', 'un punto y coma', 'un acento'], 0, ['Cuidado al leer.'], ['Interrogación.']),
    ],
    2: [
        rel('Transcribe.', [('φ', 'f'), ('θ', 't'), ('ου', 'u'), ('αι', 'e')], ['φιλοσοφία > filosofía.'], ['f, t, u, e.']),
        opc('La koiné es…', ['el griego común desde Alejandro Magno', 'un dialecto dórico', 'el griego moderno'], 0, ['Siglo IV a. C.'], ['El griego común helenístico.']),
        vf('¿Lengua indoeuropea?', [('griego', True), ('latín', True), ('sánscrito', True), ('euskera', False)], ['El euskera no lo es.'], ['Griego, latín y sánscrito sí.']),
    ],
    3: [
        rel('Artículo.', [('ὁ', 'masculino'), ('ἡ', 'femenino'), ('τό', 'neutro')], ['ὁ λόγος, ἡ χώρα, τὸ δῶρον.'], ['ὁ, ἡ, τό.']),
        opc('El griego no tiene ablativo; sus funciones las asumen…', ['el genitivo y el dativo', 'el acusativo', 'el vocativo'], 0, ['Reparto de funciones.'], ['Genitivo y dativo.']),
        opc('Plural de los neutros en nominativo y acusativo:', ['-α', '-οι', '-ες'], 0, ['τὰ δῶρα.'], ['-α.']),
    ],
    4: [
        opc('En «ὁ ἀγαθὸς ἀνήρ», el adjetivo es…', ['atributivo: el hombre bueno', 'predicativo: el hombre es bueno', 'sustantivado'], 0, ['Dentro del bloque artículo-nombre.'], ['Atributivo.']),
        opc('«οἱ ἀγαθοί» significa…', ['los buenos', 'el bueno', 'bueno'], 0, ['El artículo sustantiva.'], ['Los buenos.']),
        opc('ἄδικος, -ον es un adjetivo de…', ['dos terminaciones', 'tres terminaciones', 'una terminación'], 0, ['Masculino y femenino iguales.'], ['Dos terminaciones.']),
    ],
    5: [
        rel('Presente de λύω.', [('λύω', '1.ª sg'), ('λύεις', '2.ª sg'), ('λύομεν', '1.ª pl'), ('λύουσι', '3.ª pl')], ['-ω, -εις, -ει, -ομεν, -ετε, -ουσι.'], ['1.ª sg, 2.ª sg, 1.ª pl, 3.ª pl.']),
        rel('Presente de εἰμί.', [('εἰμί', 'soy'), ('ἐστί', 'es'), ('ἐσμέν', 'somos'), ('εἰσί', 'son')], ['ἐστί: es.'], ['soy, es, somos, son.']),
        opc('Con εἰμί, el atributo va en…', ['nominativo', 'acusativo', 'dativo'], 0, ['Como en latín.'], ['Nominativo.']),
    ],
    6: [
        rel('Tiempo.', [('ἔλυον', 'imperfecto'), ('λύσω', 'futuro'), ('ἔλυσα', 'aoristo')], ['Aumento + σα: aoristo.'], ['Imperfecto, futuro, aoristo.']),
        rel('Aspecto.', [('imperfecto', 'acción en curso: desataba'), ('aoristo', 'acción puntual: desató')], ['Aspecto, no solo tiempo.'], ['Imperfecto durativo; aoristo puntual.']),
        opc('La -σ- entre tema y desinencia indica…', ['futuro o aoristo', 'presente', 'perfecto'], 0, ['Sigma.'], ['Futuro o aoristo sigmático.']),
    ],
    7: [
        opc('La 3.ª declinación se reconoce por el genitivo singular en…', ['-ος', '-ου', '-ης'], 0, ['φύλακ-ος.'], ['-ος.']),
        rel('Gutural, labial o dental + σ.', [('κ, γ, χ + σ', 'ξ'), ('π, β, φ + σ', 'ψ'), ('τ, δ, θ + σ', 'la dental cae')], ['φύλαξ = φύλακ-ς.'], ['ξ, ψ y caída de la dental.']),
        txt('Tema de φύλαξ, φύλακος (escríbelo con letras latinas: phylak-).', ['phylak-', 'phylak', 'fylak', 'fylak-'], ['Genitivo sin -ος.'], ['φύλακ- (phylak-).']),
    ],
    8: [
        rel('Pronombre personal.', [('ἐγώ', 'yo'), ('σύ', 'tú'), ('ἡμεῖς', 'nosotros'), ('ὑμεῖς', 'vosotros')], ['Ego.'], ['yo, tú, nosotros, vosotros.']),
        opc('«οὗτος ὁ ἀνήρ» significa…', ['este hombre', 'el hombre es este', 'aquel hombre'], 0, ['Demostrativo en predicativa.'], ['Este hombre.']),
        opc('El relativo ὅς, ἥ, ὅ toma el caso de…', ['su función en la oración de relativo', 'su antecedente', 'el verbo principal'], 0, ['Género y número del antecedente.'], ['Su función.']),
    ],
    9: [
        rel('Preposición.', [('εἰς + acusativo', 'hacia (dirección)'), ('ἐν + dativo', 'en (lugar)'), ('ἐκ + genitivo', 'desde (origen)'), ('ὑπό + genitivo', 'por (agente)')], ['ὑπό con pasiva.'], ['εἰς, ἐν, ἐκ y ὑπό.']),
        opc('«μέν… δέ» expresa…', ['contraste: por un lado… por otro', 'causa', 'finalidad'], 0, ['Correlación.'], ['Contraste.']),
        opc('«τε… καί» significa…', ['tanto… como', 'ni… ni', 'o… o'], 0, ['Copulativa correlativa.'], ['Tanto… como.']),
    ],
    10: [
        rel('Significado de la raíz.', [('bio-', 'vida'), ('geo-', 'tierra'), ('crono-', 'tiempo'), ('fono-', 'sonido')], ['Cronómetro.'], ['vida, tierra, tiempo, sonido.']),
        rel('Significado de la palabra.', [('cronología', 'estudio del tiempo'), ('geografía', 'descripción de la tierra'), ('hidrofobia', 'miedo al agua'), ('biología', 'estudio de la vida')], ['-fobia: miedo.'], ['Cronología, geografía, hidrofobia, biología.']),
        rel('Prefijo.', [('hiper-', 'encima, exceso'), ('hipo-', 'debajo'), ('syn-', 'con'), ('anti-', 'contra')], ['Síntesis: poner junto.'], ['hiper, hipo, syn, anti.']),
    ],
    11: [
        orden('Ordena las guerras.', ['Guerras médicas (490-479 a. C.)', 'Guerra del Peloponeso (431-404 a. C.)', 'Alejandro Magno (336-323 a. C.)'], ['Persia primero.'], ['Médicas → Peloponeso → Alejandro.']),
        rel('¿Atenas o Esparta?', [('democracia de Clístenes', 'Atenas'), ('dos reyes y éforos', 'Esparta'), ('Pericles', 'Atenas'), ('educación militar', 'Esparta')], ['Éforos: magistrados espartanos.'], ['Clístenes y Pericles: Atenas; reyes y éforos: Esparta.']),
        num('Año de las reformas de Clístenes (a. C., aprox.).', 508, ['Finales del siglo VI.'], ['508/507 a. C.'], tol=1),
    ],
    12: [
        rel('Fiesta o lugar.', [('Olimpia', 'juegos en honor de Zeus'), ('Delfos', 'oráculo de Apolo'), ('Dionisias', 'origen del teatro')], ['Pitia en Delfos.'], ['Olimpia, Delfos y Dionisias.']),
        num('Año aproximado de fundación de Emporion (a. C.).', 575, ['Siglo VI.'], ['Hacia el 575 a. C.'], tol=10),
        num('¿Cuántos dioses olímpicos principales había?', 12, ['El Olimpo.'], ['12.']),
    ],
}
