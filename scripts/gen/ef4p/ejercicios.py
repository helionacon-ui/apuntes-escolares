from ej import *

E = {
    1: [
        num('¿Cuántos minutos al día, como mínimo, conviene moverse a tu edad?', 60, ['Al menos una hora.'], ['Una hora al día = 60 minutos.'], u='min'),
        vf('Moverse cada día…', [('fortalece el corazón y los huesos', True), ('pone de buen humor', True), ('solo sirve si haces deporte federado', False)],
           ['Jugar, andar o ir en bici también cuenta.'], ['Corazón, huesos, músculos y buen humor.', 'Todo movimiento cuenta.']),
        opc('¿Qué ayuda a estar menos tiempo sentado?', ['Ir andando o en bici al cole', 'Ver más series', 'Jugar a la consola'], 0, ['Moverse en el día a día.'], ['Ir andando o en bici suma movimiento.']),
    ],
    2: [
        rel('Une cada habilidad con un ejemplo.', [('desplazamiento', 'correr'), ('salto', 'saltar a la comba'), ('giro', 'voltereta'), ('lanzamiento', 'tirar a canasta')], ['Piensa en el gesto.'], ['Correr: desplazamiento.', 'Comba: salto.', 'Voltereta: giro.', 'Canasta: lanzamiento.']),
        opc('Para recibir un balón con dos manos…', ['amortiguo llevando las manos hacia el cuerpo', 'pongo las manos rígidas', 'cierro los ojos'], 0, ['Como si fuera un huevo.'], ['Recibir y llevar hacia el cuerpo amortigua.']),
        opc('Coordinar es…', ['mover a la vez varias partes del cuerpo con orden', 'estar quieto', 'correr rápido'], 0, ['Brazos y piernas a la vez.'], ['Coordinación: movimientos ordenados.']),
    ],
    3: [
        rel('Une cada capacidad con un ejemplo.', [('resistencia', 'correr 10 minutos seguidos'), ('fuerza', 'empujar un compañero en un juego'), ('velocidad', 'una carrera de 20 metros'), ('flexibilidad', 'tocar las puntas de los pies')],
            ['Resistencia: aguantar mucho tiempo.'], ['Resistencia: aguantar.', 'Fuerza: empujar.', 'Velocidad: rápido.', 'Flexibilidad: estirar.']),
        num('Cuento <b>20 latidos en 15 segundos</b>. ¿Cuántas pulsaciones son por minuto?', 80, ['Un minuto son 4 veces 15 segundos.'], ['20 × 4 = 80 pulsaciones por minuto.'], u='ppm'),
        opc('Al hacer ejercicio, el corazón late…', ['más rápido', 'más lento', 'igual'], 0, ['Tócate el cuello después de correr.'], ['Late más rápido para llevar más sangre a los músculos.']),
    ],
    4: [
        orden('Ordena las partes de una sesión.', ['Calentamiento', 'Parte principal', 'Vuelta a la calma'], ['Primero preparamos el cuerpo.'], ['Calentamiento, parte principal y vuelta a la calma.']),
        vf('Higiene y postura…', [('Llevo zapatillas atadas.', True), ('Después me lavo y me cambio de camiseta.', True), ('Hago deporte con chanclas.', False)], ['Seguridad y limpieza.'], ['Zapatillas atadas, lavarse y cambiarse.']),
        opc('En la vuelta a la calma…', ['bajamos el ritmo y estiramos', 'hacemos un sprint', 'saltamos muy alto'], 0, ['El cuerpo se relaja.'], ['Bajar el ritmo y estirar.']),
    ],
    5: [
        opc('¿Cuál es un almuerzo saludable?', ['fruta y un bocadillo casero', 'bollería y refresco', 'patatas fritas de bolsa'], 0, ['Casero y con fruta.'], ['Fruta y bocadillo casero.']),
        vf('Agua y deporte.', [('Bebo agua antes, durante y después.', True), ('Las bebidas azucaradas son lo mejor para beber.', False), ('Solo bebo cuando me mareo.', False)], ['El agua es la mejor bebida.'], ['Agua antes, durante y después. Bebidas azucaradas, casi nunca.']),
        num('¿Cuántas horas conviene dormir a tu edad, más o menos?', 10, ['Dormir es parte del entrenamiento.'], ['Unas 10 horas.'], tol=1, u='horas'),
    ],
    6: [
        rel('Une cada juego con su material.', [('canicas', 'bolitas de cristal'), ('peonza', 'peonza y cordel'), ('rayuela', 'tiza y una piedra'), ('comba', 'cuerda larga')], ['Juegos con material sencillo.'], ['Canicas: bolitas.', 'Peonza: peonza y cordel.', 'Rayuela: tiza y piedra.', 'Comba: cuerda.']),
        opc('Los juegos tradicionales se aprenden…', ['de los mayores', 'en un manual oficial', 'en la tele'], 0, ['Abuelos y padres los jugaban.'], ['Se transmiten de mayores a pequeños.']),
        opc('Cada cultura…', ['tiene sus propios juegos', 'juega a lo mismo', 'no tiene juegos'], 0, ['Hay juegos de todo el mundo.'], ['Cada cultura tiene sus juegos.']),
    ],
    7: [
        rel('¿Atacamos o defendemos?', [('mi equipo tiene el balón', 'atacamos'), ('el balón lo tiene el otro equipo', 'defendemos')], ['¿Quién tiene el balón?'], ['Con balón: atacar. Sin balón: defender.']),
        opc('Desmarcarse es…', ['buscar un sitio libre para recibir', 'quedarse quieto', 'tirar el balón fuera'], 0, ['Sin rival al lado.'], ['Moverse a un espacio libre.']),
        opc('¿A quién paso el balón?', ['al compañero que está libre', 'al que tiene un rival encima', 'al público'], 0, ['Que nadie se lo quite.'], ['Al que está libre.']),
    ],
    8: [
        rel('Une cada prueba con su tipo.', [('100 metros', 'carrera'), ('salto de longitud', 'salto'), ('lanzar una jabalina de espuma', 'lanzamiento'), ('relevos', 'carrera')], ['Correr, saltar o lanzar.'], ['100 m y relevos: carreras.', 'Longitud: salto.', 'Jabalina: lanzamiento.']),
        opc('En los relevos se pasa…', ['el testigo', 'la pelota', 'la jabalina'], 0, ['Un tubo corto.'], ['Se pasa el testigo.']),
        opc('En atletismo, «compite contigo» significa…', ['intentar mejorar tu propia marca', 'ganar a todos siempre', 'no correr'], 0, ['Tu marca de ayer.'], ['Mejorar tu propia marca.']),
    ],
    9: [
        num('La música de baile se cuenta en grupos de…', 8, ['«Cinco, seis, siete, ¡ocho!»'], ['Se cuenta de 8 en 8.']),
        rel('¿Qué emoción?', [('saltos y brazos arriba', 'alegría'), ('hombros caídos y paso lento', 'tristeza'), ('cuerpo encogido y mirada asustada', 'miedo')], ['Mira el cuerpo.'], ['Saltos: alegría.', 'Hombros caídos: tristeza.', 'Encogido: miedo.']),
        opc('La expresión corporal es comunicar…', ['con el cuerpo, sin palabras', 'por teléfono', 'escribiendo'], 0, ['Gestos y movimientos.'], ['Con el cuerpo y el gesto.']),
    ],
    10: [
        vf('En la mochila de senderismo llevo…', [('agua', True), ('gorra y crema', True), ('almuerzo', True), ('la consola', False)], ['Lo necesario para caminar.'], ['Agua, gorra, crema y almuerzo.']),
        opc('Para orientarnos podemos usar…', ['mapa, brújula y el Sol', 'un reloj de cocina', 'una pelota'], 0, ['La brújula señala el norte.'], ['Mapa, brújula y el Sol.']),
        opc('La basura en el monte…', ['vuelve conmigo', 'la dejo bajo una piedra', 'la quemo'], 0, ['El monte no tiene papeleras.'], ['Me la llevo.']),
    ],
    11: [
        orden('Ordena la conducta PAS.', ['Proteger', 'Avisar', 'Socorrer'], ['P-A-S.'], ['Proteger, Avisar y Socorrer.']),
        num('Teléfono de emergencias:', 112, ['Uno, uno, dos.'], ['112.']),
        opc('Para montar en bici o patinete…', ['me pongo casco', 'voy sin casco si voy cerca', 'llevo chanclas'], 0, ['Protege la cabeza.'], ['Siempre con casco.']),
    ],
    12: [
        vf('Juego limpio es…', [('respetar las normas y a los rivales', True), ('saber perder', True), ('hacer trampas si nadie mira', False), ('dejar jugar a todos', True)], ['Respeto y deportividad.'], ['Normas, respeto, saber ganar y perder, y que todos jueguen.']),
        opc('Me enfado porque vamos perdiendo. ¿Qué hago?', ['Respiro hondo y sigo jugando', 'Grito al árbitro', 'Me voy del juego'], 0, ['Controlar las emociones.'], ['Respirar ayuda a calmarse.']),
        opc('En el patio, un compañero nuevo no juega con nadie. ¿Qué hago?', ['Le invito a jugar', 'Le ignoro', 'Me río de él'], 0, ['Todos juegan.'], ['Invitarle a jugar.']),
    ],
}
