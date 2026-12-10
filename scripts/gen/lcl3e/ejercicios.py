from ej import *

E = {
    4: [
        rel('¿Qué tipo de argumento es?', [('«Según la OMS, dormir poco perjudica la memoria.»', 'de autoridad'), ('«El 70 % de los alumnos usa el móvil a diario.»', 'de datos'), ('«Mi primo dejó el móvil y aprobó todo.»', 'de ejemplo'), ('«Todo el mundo sabe que madrugar es sano.»', 'de sentir general')], ['Autoridad: experto o institución.'], ['Autoridad, datos, ejemplo y sentir general.']),
        rel('Une cada falacia.', [('«No le hagas caso, es un pesado.»', 'ataque personal'), ('«O estás conmigo o contra mí.»', 'falso dilema'), ('«Dos chicos de mi clase copian: los jóvenes son tramposos.»', 'falsa generalización')], ['Falso dilema: solo dos opciones.'], ['Ataque personal, falso dilema y falsa generalización.']),
        orden('Ordena el proceso de escritura.', ['Planificar (esquema)', 'Redactar', 'Revisar'], ['Revisar va al final.'], ['Planificar → redactar → revisar.']),
    ],
    7: [
        rel('Clase de oración compuesta.', [('«Estudia y aprobarás.»', 'coordinada copulativa'), ('«Quería ir, pero llovía.»', 'coordinada adversativa'), ('«Llegué tarde; no había nadie.»', 'yuxtapuesta'), ('«Me dijo que vendría.»', 'subordinada sustantiva')], ['Yuxtapuesta: sin nexo.'], ['Copulativa (y), adversativa (pero), yuxtapuesta y sustantiva (que = eso).']),
        opc('En «El libro <b>que me prestaste</b> es genial», la subordinada es…', ['de relativo (adjetiva)', 'sustantiva', 'adverbial de causa'], 0, ['«que» se refiere a «libro».'], ['De relativo: el antecedente es «libro».']),
        rel('Subordinada adverbial: ¿de qué tipo?', [('«Si estudias, aprobarás.»', 'condicional'), ('«Aunque llueva, saldré.»', 'concesiva'), ('«Vine para ayudarte.»', 'final'), ('«No fui porque estaba enfermo.»', 'causal')], ['Fíjate en el nexo.'], ['Condicional, concesiva, final y causal.']),
    ],
    8: [
        rel('Une cada obra con su género.', [('Jarchas', 'lírica tradicional mozárabe'), ('Cantar de mio Cid', 'épica (mester de juglaría)'), ('Milagros de Nuestra Señora', 'mester de clerecía'), ('Coplas por la muerte de su padre', 'poesía del siglo XV')], ['Berceo: clerecía.'], ['Jarchas, Cid, Berceo y Manrique.']),
        opc('La cuaderna vía es…', ['estrofa de 4 alejandrinos monorrimos', 'romance octosílabo', 'soneto'], 0, ['Mester de clerecía.'], ['Cuatro versos de 14 sílabas con la misma rima consonante.']),
        orden('Ordena cronológicamente.', ['Jarchas (s. XI)', 'Cantar de mio Cid (h. 1200)', 'Coplas de Manrique (s. XV)', 'La Celestina (1499)'], ['Las jarchas son las primeras.'], ['Jarchas → Cid → Manrique → Celestina.']),
    ],
    9: [
        rel('Une cada autor con su obra o rasgo.', [('Garcilaso', 'introduce el soneto italiano'), ('fray Luis de León', '«Vida retirada» (ascética)'), ('san Juan de la Cruz', '«Noche oscura» (mística)')], ['Ascética: perfeccionarse; mística: unión con Dios.'], ['Garcilaso, fray Luis y san Juan.']),
        vf('Sobre el Lazarillo de Tormes:', [('es anónimo', True), ('está narrado en primera persona', True), ('es una novela de caballerías', False), ('Lázaro sirve a varios amos', True)], ['Picaresca.'], ['Anónimo, autobiográfico, realista y crítico.']),
        opc('El tópico «beatus ille» elogia…', ['la vida retirada en el campo', 'la guerra', 'la vida en la corte'], 0, ['«Dichoso aquel».'], ['La vida sencilla y retirada.']),
    ],
    10: [
        num('¿En qué año se publicó la primera parte del Quijote?', 1605, ['Comienzos del siglo XVII.'], ['1605 (la segunda, 1615).']),
        opc('La intención declarada del Quijote es…', ['parodiar los libros de caballerías', 'contar la historia de España', 'defender la vida religiosa'], 0, ['Don Quijote enloquece leyéndolos.'], ['Parodiar los libros de caballerías.']),
        rel('Une cada personaje con lo que representa.', [('don Quijote', 'el idealismo'), ('Sancho Panza', 'el realismo')], ['Gigantes o molinos.'], ['Quijote idealista, Sancho realista.']),
    ],
    11: [
        rel('¿Culteranismo o conceptismo?', [('Góngora', 'culteranismo'), ('Quevedo', 'conceptismo')], ['Culto: lenguaje oscuro y sensorial.'], ['Góngora culterano, Quevedo conceptista.']),
        rel('Une cada obra con su autor.', [('Fuenteovejuna', 'Lope de Vega'), ('La vida es sueño', 'Calderón de la Barca'), ('El Buscón', 'Quevedo'), ('Soledades', 'Góngora')], ['Segismundo es de Calderón.'], ['Lope, Calderón, Quevedo y Góngora.']),
        vf('Rasgos del Barroco:', [('pesimismo y desengaño', True), ('contraste y exageración', True), ('equilibrio y serenidad clásicos', False)], ['Siglo XVII, época de crisis.'], ['Pesimismo, desengaño, contraste.']),
    ],
    12: [
        rel('¿Ilustración o Romanticismo?', [('Moratín', 'Ilustración (Neoclasicismo)'), ('Espronceda', 'Romanticismo'), ('Feijoo', 'Ilustración (Neoclasicismo)'), ('Bécquer', 'Romanticismo')], ['Bécquer es posromántico, pero se estudia aquí.'], ['Moratín y Feijoo: Ilustración. Espronceda y Bécquer: Romanticismo.']),
        opc('«El sí de las niñas» critica…', ['los matrimonios concertados', 'la Inquisición', 'la guerra'], 0, ['Doña Francisca y don Diego.'], ['Los matrimonios concertados.']),
        opc('En «Don Juan Tenorio», don Juan se salva…', ['por el amor de doña Inés', 'por su valentía', 'no se salva'], 0, ['Final romántico.'], ['Por el amor de doña Inés.']),
    ],
}
