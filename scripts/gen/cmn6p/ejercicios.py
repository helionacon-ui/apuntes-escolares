from ej import *

E = {
    1: [
        orden('Ordena el método científico.', ['Pregunta', 'Hipótesis', 'Experimento', 'Datos', 'Conclusión'], ['La hipótesis es una posible respuesta.'], ['Pregunta → hipótesis → experimento → datos → conclusión.']),
        opc('En un experimento sobre si la sal hace flotar un huevo, el grupo de control es…', ['un vaso con agua sin sal', 'un vaso con mucha sal', 'ningún vaso'], 0,
            ['El grupo de control no cambia.'], ['Sirve para comparar: el mismo huevo en agua sin sal.']),
        vf('Seguridad en el laboratorio.', [('No pruebo las sustancias.', True), ('Huelo de cerca los productos.', False), ('Aviso a un adulto si algo se rompe.', True)], ['Seguridad primero.'], ['No probar, no oler de cerca, avisar.']),
    ],
    2: [
        rel('Une cada parte de la célula.', [('núcleo', 'guarda la información y dirige la célula'), ('membrana', 'envuelve la célula'), ('cloroplastos', 'hacen la fotosíntesis'), ('pared celular', 'capa rígida de las células vegetales')],
            ['Los cloroplastos solo están en las vegetales.'], ['Núcleo: dirige.', 'Membrana: envuelve.', 'Cloroplastos: fotosíntesis.', 'Pared celular: rígida, vegetal.']),
        rel('Une cada ser vivo con su reino.', [('seta', 'hongos'), ('pino', 'plantas'), ('lince', 'animales'), ('bacteria de un yogur', 'bacterias')], ['Las setas no son plantas.'], ['Seta: hongos.', 'Pino: plantas.', 'Lince: animales.', 'Bacteria: bacterias.']),
        vf('Funciones vitales…', [('nutrición', True), ('relación', True), ('reproducción', True), ('fotografía', False)], ['Son tres.'], ['Nutrición, relación y reproducción.']),
    ],
    3: [
        orden('Ordena el recorrido de la comida.', ['boca', 'esófago', 'estómago', 'intestino delgado', 'intestino grueso'], ['Empieza en la boca.'], ['Boca → esófago → estómago → intestino delgado → grueso.']),
        rel('Une cada órgano con su aparato.', [('pulmones', 'respiratorio'), ('corazón', 'circulatorio'), ('riñones', 'excretor'), ('estómago', 'digestivo')], ['Excretor: elimina desechos.'], ['Pulmones: respiratorio.', 'Corazón: circulatorio.', 'Riñones: excretor.', 'Estómago: digestivo.']),
        opc('¿Qué lleva la sangre a las células?', ['nutrientes y oxígeno', 'solo agua', 'aire y comida sin digerir'], 0, ['Viene de los pulmones y del intestino.'], ['Nutrientes del digestivo y oxígeno del respiratorio.']),
    ],
    4: [
        orden('Ordena cómo respondemos a un estímulo.', ['órgano de los sentidos', 'nervios', 'cerebro', 'respuesta (músculos)'], ['El estímulo entra por los sentidos.'], ['Sentidos → nervios → cerebro → respuesta.']),
        num('¿Cuántos huesos tiene un adulto aproximadamente?', 206, ['Más de 200.'], ['206 huesos.']),
        opc('La pubertad es…', ['la etapa en que el cuerpo cambia para hacerse adulto', 'una enfermedad', 'la vejez'], 0, ['Empieza hacia los 10-14 años.'], ['El cuerpo cambia para hacerse adulto.']),
    ],
    5: [
        orden('Ordena la cadena alimentaria.', ['posidonia', 'salpa (pez)', 'dentón', 'delfín'], ['Empieza por el productor.'], ['Posidonia (productor) → salpa → dentón → delfín.']),
        rel('Une cada espacio protegido de la Región.', [('Sierra Espuña', 'bosque de montaña'), ('Calblanque', 'costa y dunas'), ('Salinas de San Pedro', 'salinas con flamencos')], ['Calblanque está en Cartagena.'], ['Sierra Espuña: montaña.', 'Calblanque: costa.', 'Salinas de San Pedro: flamencos.']),
        opc('La biodiversidad es…', ['la variedad de seres vivos', 'un tipo de planta', 'la contaminación'], 0, ['Bio = vida; diverso = variado.'], ['Variedad de seres vivos.']),
    ],
    6: [
        rel('Une cada mezcla con cómo separarla.', [('arena y agua', 'filtrar'), ('agua y aceite', 'decantar'), ('sal disuelta en agua', 'evaporar'), ('limaduras de hierro y arena', 'imantar')],
            ['El hierro lo atrae un imán.'], ['Arena y agua: filtrar.', 'Agua y aceite: decantar.', 'Sal en agua: evaporar.', 'Hierro y arena: imán.']),
        opc('¿Cuál es un cambio químico?', ['un clavo que se oxida', 'el hielo que se derrite', 'romper un papel'], 0, ['Se forma una sustancia nueva.'], ['El óxido es una sustancia nueva: cambio químico.']),
        opc('El agua con sal disuelta es una mezcla…', ['homogénea', 'heterogénea', 'sólida'], 0, ['¿Se distinguen sus componentes?'], ['No se distinguen: homogénea.']),
    ],
    7: [
        rel('¿Qué transformación de energía?', [('una bombilla', 'eléctrica → luminosa'), ('una placa solar', 'luminosa → eléctrica'), ('un ventilador', 'eléctrica → movimiento')], ['¿Qué entra y qué sale?'], ['Bombilla: eléctrica → luz.', 'Placa: luz → eléctrica.', 'Ventilador: eléctrica → movimiento.']),
        vf('¿Es renovable?', [('eólica', True), ('carbón', False), ('solar', True), ('gas natural', False)], ['Renovable: no se agota.'], ['Eólica y solar: renovables.', 'Carbón y gas: no renovables.']),
        opc('Oír tu voz rebotada en una montaña es…', ['el eco', 'la refracción', 'la luz'], 0, ['El sonido rebota.'], ['Eco: reflexión del sonido.']),
    ],
    8: [
        opc('En un circuito en <b>serie</b>, si se funde una bombilla…', ['se apagan todas', 'las demás siguen encendidas', 'brillan más'], 0, ['Hay un solo camino.'], ['Un solo camino: se corta y se apagan todas.']),
        vf('¿Es conductor de la electricidad?', [('cobre', True), ('plástico', False), ('aluminio', True), ('madera', False)], ['Los metales conducen.'], ['Cobre y aluminio: conductores.', 'Plástico y madera: aislantes.']),
        opc('Si el interruptor está abierto, el circuito…', ['no deja pasar la corriente', 'deja pasar más corriente', 'explota'], 0, ['Abierto = cortado.'], ['Circuito abierto: no pasa corriente.']),
    ],
    9: [
        orden('Ordena las fases de un proyecto.', ['Problema', 'Diseño', 'Construcción', 'Prueba'], ['Primero hay que saber qué resolver.'], ['Problema → diseño → construcción → prueba.']),
        rel('Une cada concepto.', [('bucle', 'repetir instrucciones'), ('condicional', 'si… entonces…'), ('secuencia', 'instrucciones en orden')], ['Bucle = repetir.'], ['Bucle: repetir.', 'Condicional: si…', 'Secuencia: en orden.']),
        opc('¿Qué contraseña es más segura?', ['Gato!Luna27#', '123456', 'mi nombre'], 0, ['Mezcla letras, números y símbolos.'], ['Larga y con mayúsculas, números y símbolos.']),
    ],
    10: [
        rel('Une cada movimiento.', [('rotación', 'día y noche (24 h)'), ('traslación', 'año y estaciones (365 días)')], ['Rotar = girar sobre sí misma.'], ['Rotación: día/noche.', 'Traslación: año.']),
        opc('«Mañana lloverá en Murcia» habla del…', ['tiempo', 'clima', 'paisaje'], 0, ['El tiempo es lo de un día concreto.'], ['Tiempo: hoy o mañana. Clima: lo habitual durante muchos años.']),
        orden('Ordena las 3 R de más a menos importante.', ['Reducir', 'Reutilizar', 'Reciclar'], ['Lo mejor es no generar residuos.'], ['Reducir, reutilizar y, por último, reciclar.']),
    ],
    11: [
        orden('Ordena estos hechos en el tiempo.', ['711: llegada de los musulmanes (al-Ándalus)', '1266: Murcia pasa a Castilla', '1492: viaje de Colón a América', '1812: Constitución de Cádiz', '1978: Constitución actual'],
              ['Fíjate en los años.'], ['711, 1266, 1492, 1812, 1978.']),
        num('¿En qué año se aprobó la Constitución española actual?', 1978, ['Tres años después de 1975.'], ['1978.']),
        opc('En el siglo XVIII se construyó en Cartagena…', ['el Arsenal', 'el Teatro Romano', 'la catedral de Murcia'], 0, ['Es una base naval.'], ['El Arsenal de Cartagena (s. XVIII).']),
    ],
    12: [
        rel('Une cada poder del Estado.', [('legislativo', 'hace las leyes (Cortes)'), ('ejecutivo', 'gobierna (Gobierno)'), ('judicial', 'juzga (jueces)')], ['Legislar = hacer leyes.'], ['Legislativo: leyes.', 'Ejecutivo: gobierna.', 'Judicial: juzga.']),
        rel('Une cada trabajo con su sector.', [('agricultora', 'primario'), ('obrero de una fábrica', 'secundario'), ('camarera', 'terciario')], ['Primario: de la naturaleza.'], ['Agricultura: primario.', 'Industria: secundario.', 'Servicios: terciario.']),
        num('¿Cuántas comunidades autónomas tiene España?', 17, ['Más 2 ciudades autónomas.'], ['17 comunidades y 2 ciudades autónomas (Ceuta y Melilla).']),
    ],
}
