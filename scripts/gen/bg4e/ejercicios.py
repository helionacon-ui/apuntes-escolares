from ej import *

E = {
    1: [
        rel('En un experimento sobre si la temperatura afecta a la germinación, identifica…', [('temperatura', 'variable independiente'), ('número de semillas germinadas', 'variable dependiente'), ('cantidad de agua y tipo de semilla', 'variables controladas')],
            ['Independiente: la que cambio. Dependiente: la que mido.'], ['Cambio la temperatura: independiente.', 'Mido la germinación: dependiente.', 'Lo demás igual: controladas.']),
        opc('¿Cuál es una pregunta investigable?', ['¿Crece más rápido el trigo con más horas de luz?', '¿Es bonito el trigo?', '¿Qué opina el trigo?'], 0, ['Se puede responder con datos medibles.'], ['Se mide el crecimiento con distintas horas de luz.']),
        opc('Repetir el experimento varias veces sirve para…', ['que el resultado sea fiable', 'perder tiempo', 'cambiar la hipótesis'], 0, ['Una sola prueba puede salir por casualidad.'], ['Aumenta la fiabilidad.']),
    ],
    2: [
        rel('Une cada orgánulo con su función.', [('mitocondria', 'obtiene energía (respiración celular)'), ('ribosoma', 'fabrica proteínas'), ('cloroplasto', 'fotosíntesis'), ('núcleo', 'contiene el ADN')], ['La mitocondria es la «central energética».'], ['Mitocondria: energía.', 'Ribosoma: proteínas.', 'Cloroplasto: fotosíntesis.', 'Núcleo: ADN.']),
        opc('Una bacteria es una célula…', ['procariota', 'eucariota animal', 'eucariota vegetal'], 0, ['No tiene núcleo.'], ['Sin núcleo definido: procariota.']),
        opc('Metes una célula animal en agua destilada. ¿Qué pasa?', ['entra agua y se hincha (puede estallar)', 'pierde agua y se arruga', 'nada'], 0, ['El agua va hacia donde hay más sales.'], ['Dentro hay más sales: entra agua por ósmosis y se hincha.']),
    ],
    3: [
        orden('Ordena las fases de la mitosis.', ['Profase', 'Metafase', 'Anafase', 'Telofase'], ['«PMAT».'], ['Profase → metafase → anafase → telofase.']),
        num('¿Cuántos cromosomas tiene un espermatozoide humano?', 23, ['Es haploide (n).'], ['46 / 2 = 23.']),
        rel('Compara mitosis y meiosis.', [('mitosis', '2 células iguales con 2n'), ('meiosis', '4 células con n y variadas')], ['La meiosis forma gametos.'], ['Mitosis: 2 células 2n.', 'Meiosis: 4 células n.']),
    ],
    4: [
        txt('Escribe la cadena complementaria de <b>ATGCCA</b>.', ['TACGGT'], ['A ↔ T y G ↔ C.'], ['A→T, T→A, G→C, C→G, C→G, A→T.', 'TACGGT.']),
        orden('Ordena del más pequeño al más grande.', ['nucleótido', 'gen', 'cromosoma'], ['Un gen es un trozo de ADN.'], ['Nucleótido < gen < cromosoma.']),
        rel('Une cada proceso.', [('replicación', 'ADN → ADN'), ('transcripción', 'ADN → ARNm'), ('traducción', 'ARNm → proteína')], ['Traducir: del «idioma» de los nucleótidos al de los aminoácidos.'], ['Replicación: copia.', 'Transcripción: ARNm.', 'Traducción: proteína.']),
    ],
    5: [
        num('Cruce Aa × Aa. ¿Qué fracción de hijos muestra el carácter recesivo? (fracción)', 0.25, ['Haz el cuadro de Punnett.'], ['Hijos: AA, Aa, Aa, aa.', 'Solo aa muestra el recesivo: 1/4.'], tol=1e-4),
        opc('Cruzas una planta AA (amarilla) con una aa (verde). Los hijos son…', ['todos Aa y amarillos', 'la mitad verdes', 'todos verdes'], 0, ['1.ª ley de Mendel.'], ['Todos Aa: muestran el dominante (amarillo).']),
        txt('Proporción fenotípica del cruce AaBb × AaBb (escribe con dos puntos, p. ej. 3:1).', ['9:3:3:1'], ['3.ª ley de Mendel.'], ['Caracteres independientes: 9:3:3:1.']),
    ],
    6: [
        opc('El daltonismo es más frecuente en varones porque…', ['es recesivo ligado al X y ellos solo tienen un X', 'está en el cromosoma Y', 'es dominante'], 0, ['Las mujeres tienen dos X.'], ['Con un solo X, un alelo recesivo basta en los varones.']),
        opc('Un padre del grupo AB y una madre del grupo 0. ¿Qué grupos pueden tener los hijos?', ['A o B', 'AB o 0', 'solo 0'], 0, ['El padre da A o B; la madre siempre 0.'], ['A0 → grupo A; B0 → grupo B.']),
        opc('El síndrome de Down (trisomía 21) es una mutación…', ['genómica', 'génica', 'de un solo nucleótido'], 0, ['Afecta al número de cromosomas.'], ['Genómica: un cromosoma de más.']),
    ],
    7: [
        rel('Une cada idea con su autor.', [('herencia de caracteres adquiridos', 'Lamarck'), ('selección natural', 'Darwin'), ('evolución química en el laboratorio (1953)', 'Miller')], ['Lamarck: la jirafa estira el cuello.'], ['Lamarck: adquiridos.', 'Darwin: selección natural.', 'Miller: experimento.']),
        num('¿Hace cuántos millones de años se formó la Tierra, aproximadamente?', 4600, ['Unos 4 600 millones.'], ['Unos 4 600 millones de años.'], tol=100),
        opc('Las bacterias resistentes a un antibiótico aumentan porque…', ['el antibiótico elimina a las sensibles y sobreviven las resistentes', 'las bacterias aprenden', 'el antibiótico las hace fuertes'], 0, ['Selección natural.'], ['La variación previa + selección: sobreviven las resistentes.']),
    ],
    8: [
        opc('Según el principio de superposición, los estratos de abajo son…', ['más antiguos', 'más modernos', 'de la misma edad'], 0, ['Se depositan unos sobre otros.'], ['Los de abajo se depositaron antes.']),
        rel('Une cada era con su fauna típica.', [('Paleozoico', 'trilobites'), ('Mesozoico', 'dinosaurios y ammonites'), ('Cenozoico', 'mamíferos y humanos')], ['Meso = medio.'], ['Paleozoico: trilobites.', 'Mesozoico: dinosaurios.', 'Cenozoico: mamíferos.']),
        num('Un isótopo tiene un periodo de semidesintegración de <b>5 730 años</b>. ¿Qué fracción queda tras <b>11 460 años</b>? (fracción)', 0.25, ['11 460 = 2 periodos.'], ['Tras 1 periodo queda 1/2; tras 2, 1/4.'], tol=1e-4),
    ],
    9: [
        opc('Las ondas S no atraviesan el núcleo externo porque…', ['es líquido', 'es sólido', 'está vacío'], 0, ['Las S solo pasan por sólidos.'], ['El núcleo externo es líquido.']),
        rel('Une cada discontinuidad.', [('Mohorovičić', 'corteza-manto'), ('Gutenberg', 'manto-núcleo')], ['Moho es la más superficial.'], ['Moho: corteza-manto.', 'Gutenberg: manto-núcleo.']),
        opc('En el modelo dinámico, la capa rígida externa es…', ['la litosfera', 'el núcleo', 'la astenosfera'], 0, ['Está dividida en placas.'], ['Litosfera.']),
    ],
    10: [
        rel('Une cada borde de placa.', [('divergente', 'dorsal oceánica'), ('convergente', 'subducción y cordilleras'), ('transformante', 'placas que se deslizan lateralmente')], ['Divergir = separarse.'], ['Divergente: dorsal.', 'Convergente: subducción.', 'Transformante: deslizamiento.']),
        opc('Los terremotos de Murcia (Lorca, 2011) se deben a…', ['el choque de las placas africana y euroasiática', 'un volcán', 'la erosión'], 0, ['Cordilleras Béticas.'], ['Convergencia África-Eurasia.']),
        vf('Pruebas de Wegener…', [('el encaje de las costas de África y Sudamérica', True), ('fósiles iguales en continentes separados', True), ('los satélites GPS de 1912', False)], ['Wegener propuso la deriva en 1912.'], ['Encaje de costas y fósiles; el GPS es moderno.']),
    ],
    11: [
        orden('Ordena los procesos externos.', ['Meteorización', 'Erosión', 'Transporte', 'Sedimentación'], ['Primero la roca se rompe.'], ['Meteorización → erosión → transporte → sedimentación.']),
        opc('Riesgo = …', ['peligrosidad × exposición × vulnerabilidad', 'solo peligrosidad', 'número de volcanes'], 0, ['Tres factores.'], ['Peligrosidad × exposición × vulnerabilidad.']),
        opc('Un riesgo geológico muy relevante en Murcia es…', ['las inundaciones por DANA', 'los tsunamis frecuentes', 'los glaciares'], 0, ['Lluvias torrenciales de otoño.'], ['Inundaciones por DANA.']),
    ],
    12: [
        num('Si los productores fijan <b>10 000 kJ</b>, ¿cuánta energía llega aproximadamente a los consumidores secundarios? (regla del 10 %)', 100, ['Pasa un 10 % a cada nivel.'], ['10 000 → 1 000 (primarios) → 100 (secundarios).'], u='kJ'),
        rel('Une cada término.', [('biocenosis', 'conjunto de seres vivos'), ('biotopo', 'medio físico'), ('eutrofización', 'exceso de nutrientes que agota el oxígeno')], ['Bio = vida; topos = lugar.'], ['Biocenosis: seres vivos.', 'Biotopo: medio.', 'Eutrofización: exceso de nutrientes.']),
        opc('En un ecosistema…', ['la materia se recicla y la energía fluye y se pierde', 'la energía se recicla', 'ni la materia ni la energía cambian'], 0, ['Ciclos de materia; flujo de energía.'], ['La materia circula en ciclos; la energía se pierde como calor.']),
    ],
}
