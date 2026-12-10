from ej import *

E = {
    2: [
        orden('Ordena del más grande al más pequeño.', ['Universo', 'Galaxia (Vía Láctea)', 'Sistema Solar', 'Tierra'], ['La Vía Láctea es nuestra galaxia.'], ['Universo → Vía Láctea → Sistema Solar → Tierra.']),
        orden('Ordena los planetas desde el Sol.', ['Mercurio', 'Venus', 'Tierra', 'Marte', 'Júpiter', 'Saturno', 'Urano', 'Neptuno'], ['«Mi Vieja Tía María…».'], ['Mercurio, Venus, Tierra, Marte, Júpiter, Saturno, Urano, Neptuno.']),
        rel('Une cada movimiento con su consecuencia.', [('rotación', 'el día y la noche'), ('traslación + eje inclinado', 'las estaciones')], ['Rotación: 24 h.'], ['Rotación: día y noche; traslación con eje inclinado: estaciones.']),
    ],
    3: [
        orden('Ordena las capas de la Tierra desde fuera.', ['Corteza', 'Manto', 'Núcleo'], ['El núcleo es el centro.'], ['Corteza → manto → núcleo.']),
        rel('Une cada roca con su tipo.', [('granito', 'magmática'), ('caliza', 'sedimentaria'), ('mármol', 'metamórfica')], ['El mármol procede de la caliza transformada.'], ['Granito magmática, caliza sedimentaria, mármol metamórfica.']),
        opc('En la escala de Mohs, el mineral más duro (10) es…', ['el diamante', 'el talco', 'el cuarzo'], 0, ['El talco es el 1.'], ['Diamante.']),
    ],
    4: [
        num('¿Qué porcentaje del aire es nitrógeno?', 78, ['El gas más abundante.'], ['78 % nitrógeno, 21 % oxígeno.'], u='%'),
        opc('La capa de ozono está en la…', ['estratosfera', 'troposfera', 'exosfera'], 0, ['Encima de la troposfera.'], ['Estratosfera.']),
        orden('Ordena el ciclo del agua empezando por el mar.', ['Evaporación', 'Condensación', 'Precipitación', 'Escorrentía'], ['Se forman nubes y llueve.'], ['Evaporación → condensación → precipitación → escorrentía.']),
    ],
    5: [
        vf('¿Es una función vital?', [('nutrición', True), ('relación', True), ('reproducción', True), ('fotografía', False)], ['Son tres.'], ['Nutrición, relación y reproducción.']),
        rel('¿Célula procariota o eucariota?', [('bacteria', 'procariota'), ('neurona', 'eucariota'), ('célula de una hoja', 'eucariota')], ['Procariota: sin núcleo.'], ['Bacteria procariota; neurona y célula vegetal eucariotas.']),
        vf('Solo tiene la célula vegetal:', [('pared celular', True), ('cloroplastos', True), ('núcleo', False), ('membrana', False)], ['Lo que tienen las dos no cuenta.'], ['Pared celular, cloroplastos y vacuola grande.']),
    ],
    6: [
        orden('Ordena las categorías taxonómicas de mayor a menor.', ['Reino', 'Filo', 'Clase', 'Orden', 'Familia', 'Género', 'Especie'], ['«Rey Felipe Come Ostras Frescas…».'], ['Reino → filo → clase → orden → familia → género → especie.']),
        opc('¿Cómo se escribe bien el nombre científico del ser humano?', ['<i>Homo sapiens</i>', '<i>homo Sapiens</i>', 'HOMO SAPIENS'], 0, ['Género con mayúscula, especie con minúscula, en cursiva.'], ['<i>Homo sapiens</i>.']),
        vf('¿Es uno de los cinco reinos?', [('moneras', True), ('hongos', True), ('virus', False), ('protoctistas', True)], ['Los virus no son células.'], ['Moneras, protoctistas, hongos, plantas y animales.']),
    ],
    7: [
        opc('Tienes gripe (un virus). ¿Sirven los antibióticos?', ['No, solo actúan contra bacterias', 'Sí, siempre', 'Sí, si son fuertes'], 0, ['Antibiótico: contra bacterias.'], ['No: no actúan contra virus.']),
        rel('Une cada organismo con su grupo.', [('levadura', 'hongo'), ('ameba', 'protozoo'), ('alga', 'protoctista autótrofo'), ('E. coli', 'bacteria')], ['La levadura hace subir el pan.'], ['Hongo, protozoo, alga y bacteria.']),
        opc('Los virus…', ['no son células y necesitan otra célula para reproducirse', 'son bacterias pequeñas', 'hacen la fotosíntesis'], 0, ['Parásitos obligados.'], ['No son células; parásitos obligados.']),
    ],
    8: [
        huecos('Fotosíntesis: agua + [[CO₂|dióxido de carbono]] + luz → glucosa + [[O₂|oxígeno]].', ['La planta toma CO₂ y libera O₂.'], ['agua + CO₂ + luz → glucosa + O₂.'], sel=True),
        orden('Ordena la reproducción sexual de una planta con flor.', ['Polinización', 'Fecundación', 'Formación del fruto', 'Germinación de la semilla'], ['El polen llega al pistilo.'], ['Polinización → fecundación → fruto → germinación.']),
        rel('¿Esporas o semillas?', [('helecho', 'esporas'), ('musgo', 'esporas'), ('pino', 'semillas'), ('naranjo', 'semillas')], ['Helechos y musgos no tienen flores.'], ['Helecho y musgo: esporas; pino y naranjo: semillas.']),
    ],
    9: [
        rel('¿Cuántas patas tiene?', [('insecto', '6'), ('arácnido', '8'), ('crustáceo', '10 o más')], ['La araña tiene 8.'], ['Insectos 6, arácnidos 8, crustáceos 10 o más.']),
        rel('Une cada animal con su grupo.', [('caracol', 'molusco'), ('mariposa', 'artrópodo (insecto)'), ('lombriz', 'anélido'), ('medusa', 'cnidario')], ['Molusco: cuerpo blando y concha.'], ['Molusco, artrópodo, anélido y cnidario.']),
        num('¿Qué porcentaje aproximado de las especies animales son invertebrados (mínimo)?', 95, ['Más del…'], ['Más del 95 %.'], tol=3, u='%'),
    ],
    10: [
        rel('Une cada grupo con su rasgo.', [('peces', 'branquias y aletas'), ('anfibios', 'piel húmeda y metamorfosis'), ('reptiles', 'escamas córneas y huevos con cáscara'), ('aves', 'plumas y pico'), ('mamíferos', 'pelo y glándulas mamarias')], ['La rana sufre metamorfosis.'], ['Peces, anfibios, reptiles, aves y mamíferos.']),
        opc('El murciélago es…', ['un mamífero', 'un ave', 'un reptil'], 0, ['Tiene pelo y amamanta.'], ['Mamífero.']),
        opc('Todos los vertebrados tienen…', ['columna vertebral', 'plumas', 'branquias'], 0, ['Por eso se llaman así.'], ['Esqueleto interno con columna vertebral.']),
    ],
}
