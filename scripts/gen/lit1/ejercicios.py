from ej import *

E = {
    1: [
        rel('Une cada obra con su tema.', [('Gilgamesh', 'amistad, muerte e inmortalidad'), ('Ilíada', 'la guerra de Troya y la cólera de Aquiles'), ('Odisea', 'el viaje de regreso de Odiseo')], ['Gilgamesh, el más antiguo.'], ['Gilgamesh, Ilíada y Odisea.']),
        vf('Rasgos de la épica homérica:', [('invocación a la Musa', True), ('epítetos', True), ('intervención de los dioses', True), ('verso libre', False)], ['Hexámetros.'], ['Musa, epítetos, fórmulas y dioses.']),
        opc('La épica narra…', ['hazañas de héroes que representan a un pueblo', 'sentimientos íntimos', 'diálogos teatrales'], 0, ['En verso.'], ['Hazañas heroicas.']),
    ],
    2: [
        rel('Une cada concepto trágico.', [('hybris', 'desmesura, soberbia'), ('anagnórisis', 'reconocimiento de la verdad'), ('peripecia', 'cambio de fortuna'), ('catarsis', 'purificación del espectador')], ['Edipo descubre quién es.'], ['Hybris, anagnórisis, peripecia y catarsis.']),
        rel('Une cada obra con su autor.', [('Edipo rey', 'Sófocles'), ('Medea', 'Eurípides'), ('Orestíada', 'Esquilo'), ('Las nubes', 'Aristófanes')], ['Aristófanes, comedia.'], ['Sófocles, Eurípides, Esquilo y Aristófanes.']),
        opc('El teatro griego nace en las fiestas de…', ['Dioniso', 'Atenea', 'Zeus'], 0, ['Dionisias.'], ['Dioniso.']),
    ],
    3: [
        num('¿En cuántas partes se divide la Divina Comedia?', 3, ['Infierno, Purgatorio y…'], ['Tres.']),
        rel('Relato enmarcado y su marco.', [('Decamerón', 'jóvenes huyen de la peste y cuentan historias'), ('Las mil y una noches', 'Sherezade cuenta cuentos para salvar la vida'), ('Cuentos de Canterbury', 'peregrinos cuentan historias por el camino')], ['Boccaccio, Chaucer.'], ['Decamerón, Mil y una noches y Canterbury.']),
        opc('En el amor cortés, el caballero…', ['sirve a una dama idealizada', 'desprecia el amor', 'se casa por interés'], 0, ['Trovadores provenzales.'], ['Sirve a una dama idealizada.']),
    ],
    4: [
        opc('Petrarca dedica su Cancionero a…', ['Laura', 'Beatriz', 'Dulcinea'], 0, ['Beatriz es de Dante.'], ['Laura.']),
        opc('Montaigne inventó…', ['el ensayo', 'el soneto', 'la novela picaresca'], 0, ['Reflexión personal en prosa.'], ['El ensayo.']),
        num('Versos de un soneto.', 14, ['Endecasílabos.'], ['14.']),
    ],
    5: [
        vf('¿Tragedia de Shakespeare?', [('Hamlet', True), ('Macbeth', True), ('Otelo', True), ('Tartufo', False)], ['Tartufo es de Molière.'], ['Hamlet, Macbeth, Otelo, Lear, Romeo y Julieta.']),
        opc('En el teatro isabelino, los papeles femeninos los hacían…', ['actores varones jóvenes', 'actrices', 'marionetas'], 0, ['Solo hombres.'], ['Hombres jóvenes.']),
        opc('Shakespeare rompe las reglas clásicas porque…', ['mezcla tragedia y comedia, verso y prosa', 'respeta las tres unidades', 'escribe solo en prosa'], 0, ['Libertad formal.'], ['Mezcla géneros y formas.']),
    ],
    6: [
        rel('Une cada obra con su autor.', [('Tartufo', 'Molière'), ('Cándido', 'Voltaire'), ('Robinson Crusoe', 'Defoe'), ('Los viajes de Gulliver', 'Swift')], ['Cándido: sátira del optimismo.'], ['Molière, Voltaire, Defoe y Swift.']),
        num('¿Cuántas unidades defiende el clasicismo francés?', 3, ['Acción, tiempo y lugar.'], ['Tres.']),
        opc('La Enciclopedia es una obra de…', ['la Ilustración', 'el Romanticismo', 'el Renacimiento'], 0, ['Siglo XVIII.'], ['La Ilustración.']),
    ],
    7: [
        rel('Une cada obra con su autor.', [('Las penas del joven Werther', 'Goethe'), ('Frankenstein', 'Mary Shelley'), ('Los miserables', 'Victor Hugo'), ('El cuervo', 'Poe')], ['Poe, terror.'], ['Goethe, Shelley, Hugo y Poe.']),
        vf('Temas románticos:', [('amor imposible', True), ('naturaleza y noche', True), ('pasado medieval', True), ('las tres unidades', False)], ['Libertad frente a reglas.'], ['Amor imposible, naturaleza, muerte, Edad Media, exotismo.']),
        opc('El Romanticismo exalta sobre todo…', ['el sentimiento, la libertad y el yo', 'la razón y el orden', 'la objetividad'], 0, ['Frente a la Ilustración.'], ['Sentimiento, libertad, yo.']),
    ],
    8: [
        rel('Une cada novela con su autor.', [('Madame Bovary', 'Flaubert'), ('Crimen y castigo', 'Dostoievski'), ('Anna Karénina', 'Tolstói'), ('Oliver Twist', 'Dickens')], ['Rusia: Tolstói y Dostoievski.'], ['Flaubert, Dostoievski, Tolstói y Dickens.']),
        opc('El naturalismo de Zola sostiene que el ser humano está determinado por…', ['la herencia y el ambiente', 'los dioses', 'el azar'], 0, ['Determinismo.'], ['Herencia y ambiente.']),
        opc('El Realismo busca…', ['reflejar la sociedad con objetividad y detalle', 'expresar sentimientos', 'evadirse al pasado'], 0, ['Observación.'], ['Reflejar la sociedad.']),
    ],
    9: [
        num('Año de Las flores del mal.', 1857, ['Mediados del XIX.'], ['1857.']),
        rel('Une cada poeta.', [('Baudelaire', 'Las flores del mal'), ('Whitman', 'verso libre, canto al yo'), ('Dickinson', 'poemas breves con guiones')], ['Hojas de hierba.'], ['Baudelaire, Whitman y Dickinson.']),
        opc('El simbolismo busca…', ['sugerir mediante símbolos y musicalidad', 'describir con objetividad', 'narrar hazañas'], 0, ['Verlaine, Rimbaud.'], ['Sugerir.']),
    ],
    10: [
        rel('Une cada autor con su aportación.', [('Proust', 'memoria involuntaria'), ('Kafka', 'lo absurdo y opresivo («kafkiano»)'), ('Joyce', 'monólogo interior (Ulises)'), ('Virginia Woolf', 'flujo de conciencia (La señora Dalloway)')], ['La magdalena.'], ['Proust, Kafka, Joyce y Woolf.']),
        opc('En La metamorfosis, Gregor Samsa…', ['se despierta convertido en un insecto', 'viaja a Troya', 'busca el Grial'], 0, ['Kafka.'], ['Se convierte en insecto.']),
        vf('Técnicas de la novela del XX:', [('ruptura del tiempo lineal', True), ('perspectivismo', True), ('finales abiertos', True), ('narrador siempre omnisciente', False)], ['Renovación.'], ['Tiempo roto, perspectivas, finales abiertos.']),
    ],
    11: [
        rel('Une cada obra con su autor.', [('Casa de muñecas', 'Ibsen'), ('Esperando a Godot', 'Beckett'), ('El extranjero', 'Camus'), ('1984', 'Orwell')], ['Absurdo: Beckett.'], ['Ibsen, Beckett, Camus y Orwell.']),
        opc('El teatro épico de Brecht busca…', ['el distanciamiento: que el espectador juzgue', 'que el público llore', 'respetar las tres unidades'], 0, ['Efecto de extrañamiento.'], ['Distanciamiento crítico.']),
        vf('¿Distopía?', [('Un mundo feliz', True), ('Fahrenheit 451', True), ('1984', True), ('Romeo y Julieta', False)], ['Sociedades opresivas futuras.'], ['Un mundo feliz, Fahrenheit 451 y 1984.']),
    ],
    12: [
        num('Año de Cien años de soledad.', 1967, ['Boom latinoamericano.'], ['1967.']),
        opc('El realismo mágico consiste en…', ['contar lo extraordinario como si fuera natural', 'describir solo la realidad', 'escribir fantasía épica'], 0, ['Macondo.'], ['Lo extraordinario como natural.']),
        rel('Une cada obra con su autor.', [('Todo se desmorona', 'Chinua Achebe'), ('Maus', 'Art Spiegelman'), ('Rayuela', 'Cortázar')], ['Maus: novela gráfica.'], ['Achebe, Spiegelman y Cortázar.']),
    ],
}
