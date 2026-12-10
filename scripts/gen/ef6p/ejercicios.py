from ej import *

E = {
    1: [
        num('Si haces <b>25 min</b> de bici para ir al cole y <b>25 min</b> para volver, ¿cuántos minutos faltan para llegar a los 60 diarios?', 10, ['25 + 25 = 50.'], ['Ya llevas 50 min.', '60 − 50 = 10 min.'], u='min'),
        vf('Moverse cada día mejora…', [('el corazón', True), ('los huesos', True), ('el ánimo y el sueño', True), ('solo los músculos de las piernas', False)], ['Beneficia a todo el cuerpo.'], ['Corazón, huesos, ánimo y sueño.']),
        num('¿Cuántos días a la semana se recomiendan actividades intensas y de fuerza?', 3, ['Unos pocos días, no todos.'], ['Unos 3 días a la semana.'], u='días'),
    ],
    2: [
        orden('Ordena las fases de un salto.', ['Despegar', 'Volar', 'Caer amortiguando'], ['Primero hay que despegar.'], ['Despegue, vuelo y caída amortiguada.']),
        rel('Une cada habilidad.', [('rueda lateral', 'giro'), ('pase de pecho', 'lanzamiento'), ('atrapar un rebote', 'recepción'), ('zigzag entre conos', 'desplazamiento')], ['Giro: rotar el cuerpo.'], ['Rueda: giro.', 'Pase: lanzamiento.', 'Rebote: recepción.', 'Zigzag: desplazamiento.']),
        opc('La lateralidad es…', ['el lado del cuerpo que dominas (diestro o zurdo)', 'correr de lado', 'la velocidad'], 0, ['Diestro o zurdo.'], ['El lado dominante.']),
    ],
    3: [
        num('Cuentas <b>32 latidos en 15 segundos</b>. ¿Pulsaciones por minuto?', 128, ['Multiplica por 4.'], ['32 × 4 = 128 ppm.'], u='ppm'),
        rel('Une cada prueba con la capacidad.', [('carrera de 12 minutos', 'resistencia'), ('salto horizontal', 'fuerza'), ('reaccionar a una palmada', 'velocidad'), ('sentarse y alcanzar', 'flexibilidad')], ['Aguantar = resistencia.'], ['12 min: resistencia.', 'Salto: fuerza de piernas.', 'Palmada: velocidad de reacción.', 'Alcanzar: flexibilidad.']),
        opc('Si tus pulsaciones están muy altas tras un ejercicio, ese ejercicio fue…', ['intenso', 'suave', 'nulo'], 0, ['A más intensidad, más pulsaciones.'], ['Intenso.']),
    ],
    4: [
        orden('Ordena un calentamiento general.', ['Trote suave', 'Movilidad articular', 'Estiramientos dinámicos', 'Juego activo'], ['De menos a más.'], ['Trote, movilidad, estiramientos dinámicos y juego.']),
        opc('En la vuelta a la calma…', ['caminamos, estiramos suave y respiramos', 'hacemos sprints', 'saltamos a la comba rápido'], 0, ['Bajar pulsaciones.'], ['Caminar, estirar y respirar.']),
        vf('Higiene y seguridad.', [('Zapatillas atadas', True), ('Llevar agua y gorra', True), ('Cambiarse de camiseta después', True), ('Hacer EF con un chicle en la boca', False)], ['Un chicle puede atragantar.'], ['Zapatillas, agua, gorra y aseo. Sin chicle.']),
    ],
    5: [
        vf('¿Mito o realidad? (V = realidad)', [('Hay que beber agua antes, durante y después.', True), ('Las bebidas energéticas son buenas para los niños.', False), ('Desayunar bien da energía.', True), ('Saltarse comidas ayuda a rendir más.', False)],
           ['Las energéticas tienen mucha cafeína.'], ['Agua y buen desayuno: realidad.', 'Energéticas y saltarse comidas: mitos.']),
        opc('¿Qué alimento es típico de la dieta mediterránea?', ['aceite de oliva', 'bollería industrial', 'refrescos'], 0, ['Se produce en nuestra tierra.'], ['Aceite de oliva, legumbres, fruta, verdura, pescado.']),
        opc('¿Cuántas horas de sueño se recomiendan a tu edad?', ['entre 9 y 12', 'entre 4 y 6', 'menos de 5'], 0, ['Más que un adulto.'], ['Entre 9 y 12 horas.']),
    ],
    6: [
        rel('Clasifica cada juego.', [('hacer una torre humana entre todos', 'cooperación'), ('pulso de brazos', 'oposición'), ('el pañuelo por equipos', 'colaboración-oposición')], ['Cooperación: todos juntos sin rival.'], ['Torre: cooperación.', 'Pulso: oposición.', 'Pañuelo: colaboración-oposición.']),
        opc('Las reglas de un juego tradicional…', ['se pactan y se respetan', 'no existen', 'las pone el que gana'], 0, ['Se pueden adaptar entre todos.'], ['Se pactan y se respetan.']),
        vf('¿Es un juego tradicional?', [('chapas', True), ('bolos', True), ('rayuela', True), ('un videojuego online', False)], ['De toda la vida.'], ['Chapas, bolos y rayuela: tradicionales.']),
    ],
    7: [
        rel('¿Atacar o defender?', [('conservar el balón y avanzar', 'atacar'), ('recuperar el balón', 'defender'), ('desmarcarse', 'atacar'), ('proteger la portería', 'defender')], ['¿Tenemos el balón?'], ['Conservar, avanzar y desmarcarse: atacar.', 'Recuperar y proteger: defender.']),
        opc('En bádminton (adversario), conviene enviar el volante…', ['lejos del rival', 'justo a su raqueta', 'fuera del campo'], 0, ['Que le cueste llegar.'], ['Donde el rival no esté.']),
        opc('Mejor opción en ataque:', ['pasar al compañero libre', 'regatear a todos', 'tirar desde muy lejos siempre'], 0, ['Colaborar.'], ['Pasar al libre.']),
    ],
    8: [
        num('Corres <b>60 m</b> en <b>12 s</b>. ¿Velocidad en m/s?', 5, ['velocidad = distancia ÷ tiempo.'], ['60 : 12 = 5 m/s.'], u='m/s'),
        num('Pasa <b>5 m/s</b> a km/h.', 18, ['Multiplica por 3,6.'], ['5 × 3,6 = 18 km/h.'], u='km/h'),
        opc('En los relevos, el testigo se pasa…', ['dentro de la zona marcada', 'donde quieras', 'lanzándolo'], 0, ['Hay una zona de transferencia.'], ['Dentro de la zona marcada.']),
    ],
    9: [
        num('Una coreografía tiene <b>4 bloques de 8 tiempos</b>. ¿Cuántos tiempos dura?', 32, ['4 × 8.'], ['4 × 8 = 32 tiempos.']),
        rel('Une cada elemento con un ejemplo.', [('espacio', 'moverse arriba, abajo, cerca o lejos'), ('tiempo', 'rápido o lento'), ('energía', 'fuerte o suave')], ['Cómo cambia el mensaje.'], ['Espacio: dónde.', 'Tiempo: velocidad.', 'Energía: intensidad.']),
        opc('Para bailar sincronizados en grupo…', ['escuchamos la música y contamos juntos', 'cada uno a su ritmo', 'cerramos los ojos'], 0, ['Contar en ochos.'], ['Escuchar y contar juntos.']),
    ],
    10: [
        num('Un mapa tiene escala <b>1:10 000</b>. Si mides <b>3 cm</b>, ¿cuántos metros son en la realidad?', 300, ['3 cm × 10 000 = 30 000 cm.', '100 cm = 1 m.'], ['3 × 10 000 = 30 000 cm.', '30 000 cm = 300 m.'], u='m'),
        opc('La brújula señala el…', ['norte', 'sur', 'este'], 0, ['La aguja imantada.'], ['Norte.']),
        vf('Antes de una ruta de senderismo…', [('Aviso en casa de la ruta', True), ('Llevo agua y gorra', True), ('Voy solo sin decir nada', False)], ['Seguridad.'], ['Avisar, agua y gorra; nunca solo sin avisar.']),
    ],
    11: [
        orden('Ordena la conducta PAS.', ['Proteger', 'Avisar', 'Socorrer'], ['Primero, que no haya más peligro.'], ['Proteger, Avisar (112) y Socorrer.']),
        opc('Si a un compañero le sangra la nariz…', ['inclina la cabeza hacia delante', 'echa la cabeza hacia atrás', 'se tumba boca arriba'], 0, ['Para no tragar sangre.'], ['Cabeza hacia delante y apretar la nariz.']),
        opc('Ante una torcedura de tobillo…', ['reposo y frío envuelto en un paño', 'seguir corriendo', 'calor muy fuerte'], 0, ['El frío baja la hinchazón.'], ['Reposo y frío envuelto.']),
    ],
    12: [
        orden('Ordena cómo gestionar el enfado.', ['Parar', 'Respirar', 'Pensar', 'Actuar con calma'], ['Primero, parar.'], ['Parar, respirar, pensar y actuar.']),
        vf('Igualdad en el deporte.', [('Chicas y chicos juegan a todo.', True), ('El fútbol es solo para chicos.', False), ('La danza es solo para chicas.', False)], ['Estereotipos.'], ['Todos los deportes son para todos.']),
        opc('Juego limpio también es…', ['respetar al árbitro', 'protestar cada decisión', 'burlarse del rival'], 0, ['Respeto.'], ['Respetar reglas, árbitro y rivales.']),
    ],
}
