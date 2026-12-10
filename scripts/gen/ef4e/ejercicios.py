from ej import *

E = {
    1: [
        num('Según la OMS, ¿cuántos minutos diarios de media de actividad moderada a vigorosa necesitas entre 5 y 17 años?', 60, ['Una hora.'], ['60 minutos de media al día.'], u='min'),
        num('Un adulto debe hacer al menos <b>150 min</b> semanales moderados. Si sale <b>5 días</b>, ¿cuántos minutos cada día?', 30, ['150 / 5.'], ['30 minutos diarios.'], u='min'),
        opc('Entrenar 1 hora y pasar el resto del día sentado…', ['sigue siendo perjudicial por el sedentarismo', 'compensa todo', 'es lo ideal'], 0, ['El tiempo sentado cuenta aparte.'], ['El sedentarismo perjudica aunque hagas deporte.']),
    ],
    2: [
        rel('Une cada principio del entrenamiento.', [('progresión', 'aumentar la carga poco a poco'), ('especificidad', 'entrenar lo que quieres mejorar'), ('recuperación', 'descansar para asimilar'), ('continuidad', 'no dejar largos parones')], ['Sin descanso no hay mejora.'], ['Progresión, especificidad, recuperación y continuidad.']),
        opc('La supercompensación ocurre…', ['tras el esfuerzo y un descanso adecuado', 'durante el esfuerzo', 'sin descanso'], 0, ['El cuerpo se adapta al recuperarse.'], ['Tras esfuerzo + descanso.']),
        vf('¿Capacidad física básica?', [('resistencia', True), ('fuerza', True), ('equilibrio', False), ('flexibilidad', True)], ['El equilibrio es coordinativa.'], ['Básicas: resistencia, fuerza, velocidad, flexibilidad.']),
    ],
    3: [
        num('FC máxima estimada para <b>15 años</b>.', 205, ['220 − edad.'], ['220 − 15 = 205 ppm.'], u='ppm'),
        num('Karvonen: FC reposo <b>65</b>, FC máx <b>205</b>. FC objetivo al <b>70 %</b> de la reserva.', 163, ['FC = reposo + 0,7 · (máx − reposo).'], ['Reserva: 205 − 65 = 140.', '0,7 · 140 = 98.', '65 + 98 = 163 ppm.'], u='ppm'),
        rel('Une cada método.', [('carrera continua', 'ritmo constante y largo'), ('fartlek', 'cambios de ritmo libres'), ('interválico', 'series con pausas fijas')], ['Fartlek: juego de velocidades.'], ['Continua, fartlek e interválico.']),
    ],
    4: [
        rel('Une cada contracción.', [('subir en una sentadilla', 'concéntrica'), ('bajar despacio en una sentadilla', 'excéntrica'), ('aguantar una plancha', 'isométrica')], ['Isométrica: sin movimiento.'], ['Concéntrica, excéntrica e isométrica.']),
        rel('Une cada tipo de fuerza.', [('levantar el máximo peso una vez', 'máxima'), ('saltar lo más alto posible', 'explosiva'), ('hacer muchas flexiones seguidas', 'de resistencia')], ['Explosiva: rápida.'], ['Máxima, explosiva y de resistencia.']),
        vf('Técnica segura…', [('espalda neutra', True), ('rodillas alineadas con los pies', True), ('aguantar la respiración siempre', False)], ['Respira durante el esfuerzo.'], ['Espalda neutra, rodillas alineadas y respiración.']),
    ],
    5: [
        orden('Ordena un calentamiento.', ['Activación suave (trote)', 'Movilidad articular', 'Estiramientos dinámicos', 'Parte específica del deporte'], ['De menos a más.'], ['Activación, movilidad, dinámicos, específico.']),
        num('¿Cuántos segundos se mantiene un estiramiento estático?', 25, ['Entre 20 y 30 s.'], ['Unos 20-30 s.'], tol=5, u='s'),
        opc('En el calentamiento se usan estiramientos…', ['dinámicos', 'estáticos largos', 'ninguno'], 0, ['Preparan el movimiento.'], ['Dinámicos; los estáticos al final.']),
    ],
    6: [
        rel('Une cada letra de FITT.', [('F', 'frecuencia'), ('I', 'intensidad'), ('T (1.ª)', 'tiempo'), ('T (2.ª)', 'tipo')], ['Cuántas veces, cuánto esfuerzo, cuánto rato y qué.'], ['Frecuencia, intensidad, tiempo y tipo.']),
        opc('¿Qué objetivo es SMART?', ['Correr 5 km seguidos antes del 1 de junio, 3 días por semana', 'Ponerme en forma', 'Ser el mejor'], 0, ['Específico, medible, con plazo.'], ['El primero es concreto, medible y con plazo.']),
        opc('En la escala RPE de 0 a 10, un 9 es…', ['un esfuerzo casi máximo', 'reposo', 'un paseo'], 0, ['Esfuerzo percibido.'], ['Casi máximo.']),
    ],
    7: [
        huecos('Plato saludable: [[½|1/2|la mitad]] verduras y frutas, [[¼|1/4|un cuarto]] cereales integrales y ¼ proteínas.', ['La mayor parte, verduras y frutas.'], ['Mitad verduras y frutas, un cuarto cereales, un cuarto proteínas.'], sel=True),
        opc('Las bebidas energéticas en adolescentes…', ['no se recomiendan', 'son ideales para entrenar', 'sustituyen al agua'], 0, ['Cafeína y azúcar.'], ['No recomendadas.']),
        opc('¿Cuántas horas de sueño necesitas a tu edad?', ['8-10', '4-5', '12-14'], 0, ['Descanso = entrenamiento.'], ['8-10 horas.']),
    ],
    8: [
        num('¿A qué ritmo (compresiones por minuto, mínimo) se hacen las compresiones torácicas?', 100, ['Entre 100 y 120.'], ['100-120 por minuto.'], tol=20),
        orden('Una persona no responde y no respira con normalidad. Ordena.', ['Proteger la zona', 'Llamar al 112 y pedir un DEA', 'Empezar compresiones en el centro del pecho'], ['PAS.'], ['Proteger, avisar al 112 y compresiones (DEA si llega).']),
        opc('Respira pero no responde: le colocas en…', ['posición lateral de seguridad', 'boca arriba con las piernas en alto', 'sentado'], 0, ['Para que no se ahogue.'], ['Posición lateral de seguridad.']),
    ],
    9: [
        rel('¿Principio de ataque o de defensa?', [('desmarque', 'ataque'), ('repliegue', 'defensa'), ('amplitud', 'ataque'), ('marcaje', 'defensa')], ['¿Quién tiene el balón?'], ['Desmarque y amplitud: ataque.', 'Repliegue y marcaje: defensa.']),
        opc('En bádminton, después de golpear conviene…', ['volver a la posición base', 'quedarse en la red', 'salir del campo'], 0, ['Cubrir el campo.'], ['Recuperar la posición base.']),
        opc('La «lógica interna» de un deporte incluye…', ['compañeros, adversarios, espacio y forma de puntuar', 'el color de la camiseta', 'el precio de la entrada'], 0, ['Lo que define cómo se juega.'], ['Compañeros, adversarios, espacio y puntuación.']),
    ],
    10: [
        rel('Une cada recurso coreográfico.', [('unísono', 'todos hacen lo mismo a la vez'), ('canon', 'el mismo movimiento con retraso'), ('espejo', 'uno refleja al otro'), ('pregunta-respuesta', 'un grupo hace y el otro contesta')], ['Canon: como en música.'], ['Unísono, canon, espejo y pregunta-respuesta.']),
        num('Una coreografía tiene <b>6 frases de 8 tiempos</b>. ¿Cuántos tiempos?', 48, ['6 · 8.'], ['48 tiempos.']),
        vf('Danzas tradicionales de Murcia…', [('jota', True), ('malagueña', True), ('parranda', True), ('vals vienés', False)], ['Folclore murciano.'], ['Jotas, malagueñas y parrandas.']),
    ],
    11: [
        num('En un mapa <b>1:25 000</b> mides <b>4 cm</b>. ¿Cuántos metros reales?', 1000, ['1 cm = 250 m.'], ['4 · 250 = 1 000 m.'], u='m'),
        opc('Curvas de nivel muy juntas indican…', ['pendiente fuerte', 'terreno llano', 'un río'], 0, ['Mucho desnivel en poca distancia.'], ['Pendiente fuerte.']),
        opc('Antes de leer el mapa con brújula…', ['orientas el mapa al norte', 'lo doblas', 'lo pones al revés'], 0, ['Norte del mapa = norte de la brújula.'], ['Orientar el mapa.']),
    ],
    12: [
        vf('Problemas del deporte actual…', [('dopaje', True), ('violencia en las gradas', True), ('apuestas', True), ('ocio activo en el barrio', False)], ['El ocio activo es positivo.'], ['Dopaje, violencia, apuestas y presión.']),
        orden('Ante una frustración en un partido…', ['Respirar', 'Nombrar la emoción', 'Centrarme en lo que depende de mí'], ['Primero, calmarse.'], ['Respirar, nombrar y centrarse en lo controlable.']),
        opc('Deporte adaptado es…', ['el que se modifica para que puedan practicarlo personas con discapacidad', 'un deporte más fácil para todos', 'un deporte prohibido'], 0, ['Inclusión.'], ['Adaptado a personas con discapacidad (p. ej., baloncesto en silla).']),
    ],
}
