from ej import *

E = {
    1: [
        num('¿Cuántas emociones básicas hay (alegría, tristeza, miedo, enfado, asco y sorpresa)?', 6, ['Cuéntalas.'], ['Son 6 emociones básicas.']),
        orden('Ordena los pasos para gestionar una emoción fuerte.', ['Para', 'Respira', 'Nombra lo que sientes', 'Elige qué hacer'], ['Primero, parar.'], ['Para, respira, nombra y elige.']),
        opc('Ponerse en el lugar del otro se llama…', ['empatía', 'egoísmo', 'timidez'], 0, ['Sentir con el otro.'], ['Empatía.']),
    ],
    2: [
        opc('Encuentras una cartera con dinero en el patio. ¿Qué valor te ayuda a decidir?', ['honestidad: entregarla', 'ganas de comprar', 'nada'], 0, ['¿Qué te gustaría que hicieran con la tuya?'], ['Honestidad y regla de oro: devolverla.']),
        orden('Ordena cómo pensar un dilema.', ['¿Qué pasa?', '¿Qué opciones tengo?', '¿Qué consecuencias tiene cada una?', 'Decido'], ['Primero, entender la situación.'], ['Qué pasa, opciones, consecuencias, decisión.']),
        opc('La regla de oro dice…', ['trata a los demás como quieres que te traten', 'gana siempre', 'no hables con nadie'], 0, ['Es muy antigua.'], ['Trata a los demás como quieres que te traten.']),
    ],
    3: [
        rel('Une cada derecho con su deber.', [('derecho a la educación', 'deber de estudiar y respetar la clase'), ('derecho a jugar en el patio', 'deber de cuidar el material'), ('derecho a opinar', 'deber de escuchar a los demás')],
            ['Cada derecho va unido a un deber.'], ['Educación ↔ estudiar.', 'Jugar ↔ cuidar.', 'Opinar ↔ escuchar.']),
        rel('Une cada norma con su tipo.', [('no saltarse un semáforo', 'ley'), ('recoger mi cuarto', 'norma de casa'), ('levantar la mano para hablar', 'norma del cole'), ('no tocar el balón con la mano en fútbol', 'regla de juego')], ['Las leyes valen para todos.'], ['Semáforo: ley.', 'Cuarto: casa.', 'Mano: cole.', 'Fútbol: regla de juego.']),
        opc('Una norma justa…', ['protege a todos por igual', 'beneficia solo a unos pocos', 'se cambia cuando quiere uno'], 0, ['Igualdad.'], ['Protege a todos por igual.']),
    ],
    4: [
        vf('¿Es seguro?', [('Compartir mi dirección en un juego online', False), ('Decir a un adulto si alguien me molesta', True), ('Publicar fotos de otros sin permiso', False), ('Usar contraseñas que no conozca nadie', True)], ['Tus datos son tuyos.'], ['Ni dirección ni fotos de otros. Sí avisar y contraseñas privadas.']),
        opc('Mensajes de burla repetidos a un compañero en un grupo de chat son…', ['ciberacoso', 'una broma', 'normal'], 0, ['Burlas repetidas por internet.'], ['Ciberacoso: se cuenta a un adulto.']),
        opc('Un bulo es…', ['una noticia falsa que se difunde para engañar', 'una noticia verdadera', 'un juego'], 0, ['Antes de compartir, comprueba.'], ['Noticia falsa.']),
    ],
    5: [
        rel('Une cada documento con su año.', [('Declaración Universal de los Derechos Humanos', '1948'), ('Convención sobre los Derechos del Niño', '1989')], ['La Declaración es la más antigua.'], ['DUDH: 1948.', 'Convención del Niño: 1989.']),
        vf('Derechos de la infancia…', [('educación', True), ('juego', True), ('salud', True), ('trabajar en una fábrica', False)], ['Los niños no deben trabajar.'], ['Educación, juego, salud, protección y opinión.']),
        opc('Una niña que no puede ir al colegio porque tiene que trabajar…', ['ve vulnerado su derecho a la educación', 'está bien', 'tiene suerte'], 0, ['Es un derecho básico.'], ['Se vulnera su derecho a la educación.']),
    ],
    6: [
        rel('Une cada poder.', [('legislativo', 'hace las leyes'), ('ejecutivo', 'gobierna'), ('judicial', 'juzga')], ['Separación de poderes.'], ['Legislativo: leyes.', 'Ejecutivo: gobierna.', 'Judicial: juzga.']),
        num('¿Año de la Constitución española?', 1978, ['Después de 1975.'], ['1978.']),
        opc('En democracia, el poder viene de…', ['la ciudadanía, que vota', 'una sola persona', 'el más fuerte'], 0, ['Demo = pueblo.'], ['De la ciudadanía.']),
    ],
    7: [
        opc('«Las chicas no saben jugar al fútbol» es…', ['un estereotipo', 'un hecho', 'una ley'], 0, ['Idea fija sobre cómo «deben» ser.'], ['Es un estereotipo falso.']),
        opc('La corresponsabilidad en casa significa…', ['repartir las tareas entre todos', 'que las haga mamá', 'no hacer nada'], 0, ['Co = juntos.'], ['Repartir las tareas.']),
        num('¿Qué día de marzo es el Día Internacional de la Mujer?', 8, ['Principios de marzo.'], ['8 de marzo.']),
    ],
    8: [
        orden('Ordena de idea a acción.', ['Estereotipo (idea fija)', 'Prejuicio (opinión negativa)', 'Discriminación (trato injusto)'], ['De pensar a actuar.'], ['Estereotipo → prejuicio → discriminación.']),
        opc('Inclusión es…', ['que todos puedan participar', 'que jueguen solo los mejores', 'separar a los diferentes'], 0, ['Nadie se queda fuera.'], ['Todos participan.']),
        vf('Sobre las familias…', [('Hay familias de muchos tipos.', True), ('Solo hay un tipo de familia válido.', False), ('Todas merecen respeto.', True)], ['Diversidad.'], ['Muchos tipos y todas merecen respeto.']),
    ],
    9: [
        orden('Ordena cómo resolver un conflicto.', ['Calmarse', 'Escuchar', 'Pensar qué necesita cada uno', 'Acordar'], ['Sin calma no hay diálogo.'], ['Calmarse, escuchar, pensar y acordar.']),
        opc('La mediación es…', ['una tercera persona que ayuda a dialogar', 'un castigo', 'una pelea'], 0, ['Un mediador está en medio.'], ['Ayuda a dialogar.']),
        vf('Es acoso escolar si…', [('el daño se repite', True), ('hay abuso de poder', True), ('es una discusión de un día entre iguales', False)], ['Repetición y abuso.'], ['Acoso: repetido y con abuso de poder.']),
    ],
    10: [
        rel('¿Igualdad o equidad?', [('dar a todos el mismo libro', 'igualdad'), ('dar gafas solo a quien no ve bien', 'equidad')], ['Equidad: a cada uno lo que necesita.'], ['Mismo para todos: igualdad.', 'Según necesidad: equidad.']),
        opc('Los servicios públicos (colegios, hospitales) se pagan con…', ['los impuestos de todos', 'el dinero del director', 'nada'], 0, ['Todos aportamos.'], ['Los impuestos.']),
        opc('Ayudar a quien lo necesita sin esperar nada a cambio es…', ['solidaridad', 'egoísmo', 'competición'], 0, ['Voluntariado.'], ['Solidaridad.']),
    ],
    11: [
        vf('Efectos del cambio climático en la Región…', [('más calor', True), ('sequías', True), ('lluvias torrenciales', True), ('inviernos con nieve todos los días', False)], ['Clima mediterráneo más extremo.'], ['Más calor, sequías y DANAs.']),
        opc('¿Qué acción reduce tu huella de carbono?', ['ir andando o en bici', 'ir en coche a todo', 'dejar luces encendidas'], 0, ['Menos gases.'], ['Moverse a pie o en bici.']),
        opc('¿Qué espacio de la Región necesita especial protección?', ['el Mar Menor', 'la Luna', 'el Polo Norte'], 0, ['Es una laguna salada.'], ['El Mar Menor.']),
    ],
    12: [
        vf('Consumo responsable…', [('comprar lo necesario', True), ('productos cercanos y de temporada', True), ('mucho envase de plástico', False)], ['Pensar en el planeta.'], ['Lo necesario, cercano y con poco envase.']),
        opc('Un anuncio dice «¡Todos tus amigos ya lo tienen!». Quiere…', ['convencerte para comprar', 'informarte con datos', 'nada'], 0, ['Técnicas de publicidad.'], ['Quiere convencerte; piensa antes.']),
        opc('Abandonar un animal es…', ['maltrato', 'normal en verano', 'legal'], 0, ['Los animales sienten.'], ['Es maltrato.']),
    ],
}
