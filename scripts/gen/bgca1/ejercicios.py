from ej import *

E = {
    1: [
        rel('Experimento: ¿influye la luz en el crecimiento de una planta?', [('cantidad de luz', 'variable independiente'), ('altura de la planta', 'variable dependiente'), ('tipo de suelo y agua', 'variables controladas')], ['La independiente es la que tú cambias.'], ['Luz independiente, altura dependiente, suelo y agua controladas.']),
        opc('Para qué sirve el grupo control:', ['comparar con un grupo al que no se aplica el factor estudiado', 'tener más datos', 'repetir la hipótesis'], 0, ['Comparación justa.'], ['Sirve de referencia sin el factor.']),
        opc('Los municipios con más heladerías tienen más ahogamientos. Eso demuestra que…', ['nada: hay correlación, pero puede haber una tercera causa (el calor)', 'los helados causan ahogamientos', 'los ahogamientos causan heladerías'], 0, ['Correlación ≠ causalidad.'], ['La causa común es el verano.']),
    ],
    2: [
        num('Los productores fijan 10 000 kcal. ¿Cuánta energía llega a los consumidores secundarios? (regla del 10 %)', 100, ['Dos saltos.'], ['10 000 → 1 000 → 100 kcal.'], u='kcal'),
        rel('Tipo de relación.', [('abeja y flor', 'mutualismo'), ('garrapata y perro', 'parasitismo'), ('lince y conejo', 'depredación'), ('rémora y tiburón', 'comensalismo')], ['Mutualismo: ganan los dos.'], ['Mutualismo, parasitismo, depredación y comensalismo.']),
        opc('En un ecosistema…', ['la energía fluye y la materia se recicla', 'la energía se recicla', 'ni una ni otra cambian'], 0, ['La energía se pierde como calor.'], ['Energía fluye; materia circula.']),
    ],
    3: [
        vf('¿Gas de efecto invernadero?', [('CO₂', True), ('metano', True), ('óxido nitroso', True), ('nitrógeno (N₂)', False)], ['El N₂ es el 78 % del aire y no retiene calor.'], ['CO₂, metano y óxido nitroso.']),
        opc('El efecto invernadero natural…', ['es necesario para la vida (unos 15 °C de media)', 'es siempre perjudicial', 'lo causan solo las fábricas'], 0, ['El problema es su intensificación.'], ['Es beneficioso; su intensificación causa el cambio climático.']),
        opc('La huella ecológica mide…', ['la superficie necesaria para sostener nuestro consumo', 'las pisadas en un parque', 'la cantidad de especies'], 0, ['Hectáreas.'], ['Superficie productiva necesaria.']),
    ],
    4: [
        num('Edad aproximada de la Tierra (millones de años).', 4540, ['Unos 4 500.'], ['≈ 4 540 Ma.'], tol=50, u='Ma'),
        num('Una roca conserva el 25 % de un isótopo con semivida de 1 000 años. ¿Edad?', 2000, ['100 → 50 → 25.'], ['Dos semividas: 2 000 años.'], u='años'),
        orden('Ordena las eras.', ['Precámbrico', 'Paleozoico', 'Mesozoico', 'Cenozoico'], ['Los dinosaurios son del Mesozoico.'], ['Precámbrico → Paleozoico → Mesozoico → Cenozoico.']),
    ],
    5: [
        rel('Une cada discontinuidad.', [('Mohorovičić', 'corteza / manto'), ('Gutenberg', 'manto / núcleo'), ('Lehmann', 'núcleo externo / interno')], ['Las ondas S no pasan de Gutenberg.'], ['Moho, Gutenberg y Lehmann.']),
        opc('Las ondas S no atraviesan el núcleo externo porque…', ['es líquido', 'es muy denso', 'está muy frío'], 0, ['Las S solo viajan por sólidos.'], ['Es líquido.']),
        rel('¿Método directo o indirecto?', [('sondeo', 'directo'), ('estudio de ondas sísmicas', 'indirecto'), ('análisis de meteoritos', 'indirecto'), ('rocas volcánicas', 'directo')], ['Directo: muestras de la Tierra.'], ['Sondeos y volcanes directos; sísmico y meteoritos indirectos.']),
    ],
    6: [
        rel('Tipo de borde de placa.', [('dorsal atlántica', 'divergente'), ('Andes (subducción)', 'convergente'), ('falla de San Andrés', 'transformante'), ('Himalaya', 'convergente')], ['Divergente: se separan.'], ['Dorsal divergente; Andes e Himalaya convergentes; San Andrés transformante.']),
        num('¿En qué año propuso Wegener la deriva continental?', 1912, ['Principios del siglo XX.'], ['1912.']),
        vf('Pruebas de la deriva continental:', [('encaje de los continentes', True), ('fósiles iguales en continentes separados', True), ('paleomagnetismo', True), ('el color de los océanos', False)], ['Pangea.'], ['Encaje, fósiles, rocas, paleoclimas, paleomagnetismo.']),
    ],
    7: [
        rel('Clasifica la roca.', [('granito', 'magmática plutónica'), ('basalto', 'magmática volcánica'), ('arenisca', 'sedimentaria'), ('pizarra', 'metamórfica')], ['Plutónica: se enfría lento en profundidad.'], ['Granito, basalto, arenisca y pizarra.']),
        orden('Ordena los procesos geológicos externos.', ['Meteorización', 'Erosión', 'Transporte', 'Sedimentación'], ['Primero se altera la roca in situ.'], ['Meteorización → erosión → transporte → sedimentación.']),
        rel('Mineral de la Sierra Minera de Cartagena-La Unión.', [('galena', 'PbS (plomo)'), ('blenda', 'ZnS (cinc)')], ['Pb = plomo.'], ['Galena PbS; blenda ZnS.']),
    ],
    8: [
        rel('¿Magnitud o intensidad?', [('energía liberada (escala de momento)', 'magnitud'), ('daños observados (escala EMS)', 'intensidad')], ['La intensidad cambia según el lugar.'], ['Magnitud: energía; intensidad: daños.']),
        num('Magnitud del terremoto de Lorca de 2011.', 5.1, ['Moderada, pero muy superficial.'], ['5,1.'], tol=0.05),
        opc('Riesgo = peligrosidad × exposición × …', ['vulnerabilidad', 'magnitud', 'temperatura'], 0, ['Qué daño puede sufrir lo expuesto.'], ['Vulnerabilidad.']),
    ],
    9: [
        rel('Producto de excreción nitrogenada.', [('peces', 'amoniaco'), ('mamíferos', 'urea'), ('aves', 'ácido úrico')], ['El amoniaco necesita mucha agua.'], ['Amoniaco, urea y ácido úrico.']),
        rel('Tipo de respiración.', [('insecto', 'traqueal'), ('pez', 'branquial'), ('lombriz', 'cutánea'), ('mamífero', 'pulmonar')], ['Tráqueas: tubos.'], ['Traqueal, branquial, cutánea y pulmonar.']),
        opc('La circulación doble (aves, mamíferos) significa que la sangre…', ['pasa dos veces por el corazón en cada vuelta', 'va por dos corazones', 'no se mezcla nunca con el agua'], 0, ['Circuito pulmonar y general.'], ['Pasa dos veces por el corazón.']),
    ],
    10: [
        orden('Ordena la función de relación.', ['Receptores', 'Coordinación (nervioso y endocrino)', 'Efectores'], ['Estímulo → respuesta.'], ['Receptores → coordinación → efectores.']),
        rel('¿Nerviosa u hormonal?', [('rápida y breve', 'nerviosa'), ('lenta y duradera', 'hormonal')], ['Las hormonas viajan por la sangre.'], ['Nerviosa rápida; hormonal lenta.']),
        opc('La reproducción sexual tiene la ventaja de…', ['generar variabilidad genética', 'ser más rápida', 'producir clones'], 0, ['Mezcla de genes.'], ['Variabilidad.']),
    ],
    11: [
        rel('Une cada tejido conductor.', [('xilema', 'savia bruta (raíz → hojas)'), ('floema', 'savia elaborada')], ['Bruta: agua y sales.'], ['Xilema savia bruta; floema elaborada.']),
        rel('Une cada hormona vegetal.', [('auxinas', 'crecimiento y fototropismo'), ('etileno', 'maduración del fruto'), ('ácido abscísico', 'cierre de estomas y latencia')], ['El plátano maduro acelera a los demás.'], ['Auxinas, etileno y abscísico.']),
        opc('La fase oscura de la fotosíntesis (ciclo de Calvin) ocurre en…', ['el estroma', 'los tilacoides', 'el núcleo'], 0, ['Fuera de los tilacoides.'], ['Estroma.']),
    ],
    12: [
        vf('Usos de los microorganismos:', [('pan y vino', True), ('yogur', True), ('insulina recombinante', True), ('fabricar acero', False)], ['Biotecnología.'], ['Alimentos, fármacos, depuración.']),
        opc('Los antibióticos actúan contra…', ['bacterias', 'virus', 'todos los microbios'], 0, ['Resistencias por mal uso.'], ['Solo bacterias.']),
        opc('En el ciclo lisogénico, el virus…', ['integra su ADN en el de la célula sin destruirla de inmediato', 'destruye la célula al instante', 'no entra en la célula'], 0, ['Queda latente.'], ['Se integra y queda latente.']),
    ],
}
