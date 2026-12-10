from ej import *

E = {
    1: [
        rel('Une cada articulación con dónde está.', [('codo', 'en el brazo'), ('rodilla', 'en la pierna'), ('tobillo', 'junto al pie'), ('hombro', 'arriba del brazo')],
            ['Las articulaciones son donde se dobla el cuerpo.'], ['Codo: brazo.', 'Rodilla: pierna.', 'Tobillo: pie.', 'Hombro: arriba del brazo.']),
        vf('Para cuidar el cuerpo…', [('Me siento con la espalda recta.', True), ('Respiro por la nariz.', True), ('Llevo la mochila colgada de un solo hombro siempre.', False)],
           ['La espalda se cuida.'], ['Espalda recta y la mochila en los dos hombros.']),
        opc('Las partes del cuerpo son cabeza, tronco, brazos y…', ['piernas', 'alas', 'ruedas'], 0, ['¿Con qué andas?'], ['Cabeza, tronco, brazos y piernas.']),
    ],
    2: [
        rel('Une cada forma de moverse.', [('reptar', 'arrastrarse tumbado'), ('cuadrupedia', 'ir a cuatro patas'), ('correr', 'ir rápido con los pies')],
            ['Cuadru- es cuatro.'], ['Reptar: tumbado.', 'Cuadrupedia: a cuatro patas.', 'Correr: rápido de pie.']),
        opc('En un juego de pillar, para no chocar…', ['miro y esquivo', 'cierro los ojos', 'corro hacia atrás sin mirar'], 0, ['Hay que ver a los demás.'], ['Miramos y esquivamos.']),
        opc('Si el profe dice «¡stop!», tengo que…', ['parar a tiempo', 'correr más', 'saltar'], 0, ['Stop = parar.'], ['Paramos rápido y con control.']),
    ],
    3: [
        opc('Al caer de un salto…', ['doblo las rodillas', 'caigo con las piernas rectas', 'caigo de espaldas'], 0, ['Como un muelle.'], ['Doblar las rodillas amortigua la caída.']),
        opc('Saltar con un solo pie se llama…', ['a la pata coja', 'voltereta', 'croqueta'], 0, ['Una pata levantada.'], ['A la pata coja: un solo pie.']),
        opc('La croqueta y la voltereta se hacen…', ['en la colchoneta', 'en la escalera', 'en la calle'], 0, ['Hace falta suelo blando.'], ['En la colchoneta, con seguridad.']),
    ],
    4: [
        orden('Ordena los pasos para lanzar.', ['Miro el objetivo', 'Echo el brazo atrás', 'Suelto la pelota'], ['Antes de lanzar, ¿adónde miras?'], ['Mirar, brazo atrás y soltar.']),
        opc('Para atrapar una pelota pongo las manos…', ['como una cesta', 'en los bolsillos', 'detrás de la espalda'], 0, ['Tienen que recoger la pelota.'], ['Manos juntas en forma de cesta.']),
        opc('Si el compañero está cerca, lanzo…', ['con poca fuerza', 'con toda mi fuerza', 'hacia el techo'], 0, ['Mide la fuerza.'], ['Cerca: poca fuerza; lejos: más fuerza.']),
    ],
    5: [
        opc('Para no caerme al andar por una línea…', ['abro los brazos y miro al frente', 'cierro los ojos', 'corro mucho'], 0, ['Como un equilibrista.'], ['Brazos abiertos y mirada al frente.']),
        opc('Quedarse quieto sin caerse como una estatua es…', ['equilibrio', 'velocidad', 'fuerza'], 0, ['Sin moverse.'], ['Es el equilibrio estático.']),
        opc('Si un reto nuevo me sale mal…', ['lo intento otra vez', 'lo dejo para siempre', 'me enfado con todos'], 0, ['Practicando se aprende.'], ['Volver a intentarlo nos hace mejorar.']),
    ],
    6: [
        rel('Une cada juego con lo que necesita.', [('comba', 'una cuerda'), ('rayuela', 'casillas en el suelo'), ('peonza', 'una cuerda y una peonza'), ('pañuelo', 'un pañuelo y dos equipos')],
            ['Imagínate jugando.'], ['Comba: cuerda.', 'Rayuela: casillas.', 'Peonza: peonza y cuerda.', 'Pañuelo: pañuelo y equipos.']),
        opc('¿Quién jugaba ya a estos juegos?', ['nuestros abuelos', 'solo los robots', 'nadie'], 0, ['Son juegos de siempre.'], ['Son juegos tradicionales: los jugaban los abuelos.']),
        opc('En el escondite, uno cuenta y los demás…', ['se esconden', 'se van a casa', 'cantan'], 0, ['Por eso se llama así.'], ['Los demás se esconden.']),
    ],
    7: [
        vf('Jugar en equipo es…', [('respetar las normas', True), ('dejar jugar a todos', True), ('enfadarse si pierdo', False), ('felicitar al otro equipo', True)],
           ['El juego limpio.'], ['Normas, todos juegan, y ganar o perder es parte del juego.']),
        opc('Al acabar el partido, aunque hayamos perdido…', ['damos la mano y felicitamos', 'nos vamos sin hablar', 'gritamos'], 0, ['Juego limpio.'], ['Felicitamos y damos la mano.']),
        opc('Cooperar es…', ['ayudarnos para conseguir algo juntos', 'jugar solo', 'hacer trampas'], 0, ['Co- = juntos.'], ['Cooperar es ayudarnos.']),
    ],
    8: [
        rel('Une cada música con cómo me muevo.', [('música lenta', 'me muevo despacio'), ('música rápida', 'me muevo deprisa'), ('música fuerte', 'pisadas grandes'), ('música suave', 'pasos de puntillas')],
            ['El cuerpo sigue a la música.'], ['Lenta: despacio.', 'Rápida: deprisa.', 'Fuerte: pisadas grandes.', 'Suave: de puntillas.']),
        opc('Bailar en corro es bailar…', ['en círculo, dados de la mano', 'solo', 'sentados'], 0, ['Como el corro de la patata.'], ['En círculo y de la mano.']),
        opc('La música tiene un…', ['ritmo que podemos seguir', 'sabor', 'olor'], 0, ['Se marca con palmas.'], ['Tiene ritmo y lo seguimos con el cuerpo.']),
    ],
    9: [
        rel('¿Qué emoción expresa?', [('sonrisa grande y saltos', 'alegría'), ('cabeza baja y lágrimas', 'tristeza'), ('ceño fruncido y puños', 'enfado'), ('ojos muy abiertos y temblar', 'miedo')],
            ['Mira la cara y el cuerpo.'], ['Saltos y sonrisa: alegría.', 'Lágrimas: tristeza.', 'Puños: enfado.', 'Temblar: miedo.']),
        opc('La mímica es…', ['contar algo sin hablar, con gestos', 'cantar', 'correr'], 0, ['Sin palabras.'], ['Mímica: con gestos, sin hablar.']),
        opc('Un compañero mueve los brazos como alas y salta. ¿Qué imita?', ['un pájaro', 'una serpiente', 'un pez'], 0, ['¿Quién tiene alas?'], ['Un pájaro que intenta volar.']),
    ],
    10: [
        orden('Ordena las partes de la clase.', ['Calentar', 'Jugar', 'Volver a la calma'], ['Antes de jugar se prepara el cuerpo.'], ['Calentar, jugar y volver a la calma.']),
        vf('Hábitos sanos para hacer deporte…', [('Beber agua', True), ('Llevar zapatillas', True), ('Ir sin desayunar', False), ('Lavarme después', True)],
           ['El cuerpo necesita energía y agua.'], ['Agua, zapatillas, buen desayuno y aseo.']),
        opc('Calentamos para…', ['preparar el cuerpo y no hacernos daño', 'cansarnos', 'tener frío'], 0, ['Antes de jugar fuerte.'], ['Calentar prepara músculos y articulaciones.']),
    ],
    11: [
        vf('Al ir al monte o a la playa…', [('Llevo gorra, agua y crema.', True), ('Me separo del grupo.', False), ('Me llevo mi basura.', True), ('Molesto a los animales.', False)],
           ['Cuidamos la naturaleza y a nosotros.'], ['Gorra, agua y crema; siempre con el grupo; la basura a la bolsa; animales tranquilos.']),
        opc('Si encuentro un nido…', ['lo miro sin tocar', 'me lo llevo', 'lo rompo'], 0, ['Es la casa de un pájaro.'], ['Se mira sin tocar.']),
        opc('¿Qué nos protege del sol?', ['gorra y crema', 'un abrigo', 'una bufanda'], 0, ['Para la cabeza y la piel.'], ['Gorra y crema solar.']),
    ],
    12: [
        num('¿Qué número marcamos en una emergencia?', 112, ['Uno, uno, dos.'], ['El teléfono de emergencias es el 112.']),
        orden('Un compañero se cae y se hace daño. Ordena.', ['Me quedo tranquilo', 'Aviso a un adulto', 'Digo qué pasa y dónde'], ['Primero, calma.'], ['Calma, avisar a un adulto y explicar qué pasa y dónde.']),
        opc('Jugando…', ['no empujo a nadie', 'empujo para ganar', 'tiro el material'], 0, ['Juego seguro.'], ['No empujamos y usamos bien el material.']),
    ],
}
