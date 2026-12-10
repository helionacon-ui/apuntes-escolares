from ej import *

E = {
    1: [
        rel('¿Moral o ética?', [('las normas que sigue un grupo', 'moral'), ('la reflexión sobre por qué algo es bueno', 'ética')], ['La ética piensa sobre la moral.'], ['Moral: normas; ética: reflexión racional.']),
        opc('Un dilema moral es…', ['una situación en la que chocan dos valores', 'una norma de tráfico', 'una pregunta de matemáticas'], 0, ['No hay salida sin coste.'], ['Choque de dos valores.']),
        opc('La dignidad significa que…', ['toda persona tiene valor en sí misma', 'vale más quien tiene más dinero', 'solo los adultos importan'], 0, ['No es un precio.'], ['Toda persona vale por sí misma.']),
    ],
    2: [
        rel('¿Respuesta pasiva, agresiva o asertiva? (Un amigo te pide los deberes para copiar)', [('«Vale…» (aunque no quieres)', 'pasiva'), ('«¡Eres un vago, déjame!»', 'agresiva'), ('«Prefiero no dejártelos, pero te explico cómo los hice.»', 'asertiva')], ['Asertiva: respeta a los dos.'], ['Pasiva, agresiva y asertiva.']),
        vf('En una relación sana hay…', [('confianza', True), ('respeto', True), ('control del móvil de la pareja', False), ('libertad', True)], ['El control no es amor.'], ['Confianza, respeto y libertad.']),
        opc('Regular una emoción es…', ['expresarla de forma adecuada', 'ocultarla siempre', 'dejarla salir de cualquier manera'], 0, ['No es reprimir.'], ['Expresarla de forma adecuada.']),
    ],
    3: [
        rel('¿Norma moral, jurídica o social?', [('no mentir a un amigo', 'moral'), ('no saltarse un semáforo', 'jurídica'), ('saludar al entrar', 'social')], ['Jurídica: la ley la castiga.'], ['Moral, jurídica y social.']),
        rel('Une cada teoría ética.', [('Aristóteles', 'virtud y felicidad'), ('Kant', 'deber y dignidad'), ('utilitarismo', 'las consecuencias: el mayor bien para el mayor número')], ['Kant: no usar a nadie como medio.'], ['Aristóteles, Kant y utilitarismo.']),
        opc('Actuar bien solo porque te pueden castigar es…', ['heteronomía', 'autonomía', 'asertividad'], 0, ['La norma viene de fuera.'], ['Heteronomía.']),
    ],
    4: [
        opc('Quieres subir una foto de grupo. ¿Qué haces?', ['Pedir permiso a quienes salen', 'Subirla sin más', 'Subirla y etiquetar a todos'], 0, ['Privacidad ajena.'], ['Pedir permiso.']),
        rel('Une cada concepto.', [('huella digital', 'rastro de lo que publicamos'), ('bulo', 'información falsa difundida a propósito'), ('ciberacoso', 'humillar o amenazar de forma repetida en la red')], ['Bulo = fake.'], ['Huella digital, bulo y ciberacoso.']),
        orden('Antes de compartir una noticia sorprendente…', ['Leerla entera, no solo el titular', 'Comprobar la fuente y la fecha', 'Buscarla en otros medios fiables', 'Decidir si compartirla'], ['No compartas sin verificar.'], ['Leer, comprobar fuente, contrastar y decidir.']),
    ],
    5: [
        num('¿En qué año se aprobó la Declaración Universal de los Derechos Humanos?', 1948, ['Tras la Segunda Guerra Mundial.'], ['10 de diciembre de 1948.']),
        num('¿Cuántos artículos tiene la Declaración Universal?', 30, ['Una treintena.'], ['30 artículos.']),
        vf('Los derechos humanos son…', [('universales', True), ('inalienables', True), ('solo para ciudadanos de un país', False), ('indivisibles', True)], ['Toda persona por serlo.'], ['Universales, inalienables, indivisibles e interdependientes.']),
    ],
    6: [
        rel('Une cada poder con su función.', [('legislativo', 'hace las leyes (Cortes)'), ('ejecutivo', 'gobierna (Gobierno)'), ('judicial', 'juzga (jueces)')], ['Montesquieu.'], ['Legislativo, ejecutivo y judicial.']),
        num('¿En qué año se aprobó la Constitución española?', 1978, ['6 de diciembre.'], ['1978.']),
        num('¿En qué año se aprobó el Estatuto de Autonomía de la Región de Murcia?', 1982, ['Pocos años después de la Constitución.'], ['1982.']),
    ],
    7: [
        num('¿En qué año votaron las mujeres en España por primera vez (aprobación del voto femenino)?', 1931, ['II República.'], ['1931.']),
        rel('Une cada concepto.', [('brecha salarial', 'diferencia de sueldo entre hombres y mujeres'), ('techo de cristal', 'barrera invisible para llegar a puestos directivos'), ('estereotipo', 'idea simplificada sobre cómo deben ser chicos y chicas')], ['Techo: arriba.'], ['Brecha salarial, techo de cristal y estereotipo.']),
        num('¿Qué número gratuito atiende la violencia de género?', 16, ['Empieza por 0.'], ['016 (no deja rastro en la factura).'], tt='Escribe el número'),
    ],
    8: [
        orden('Ordena la cadena de la discriminación.', ['Estereotipo', 'Prejuicio', 'Discriminación'], ['Idea → juicio → acción.'], ['Estereotipo → prejuicio → discriminación.']),
        opc('Poner una rampa para que todo el alumnado entre al aula es…', ['inclusión', 'integración forzosa', 'discriminación'], 0, ['Adaptar el entorno.'], ['Inclusión.']),
        num('¿Qué artículo de la Constitución prohíbe la discriminación?', 14, ['Está al principio del título I.'], ['Artículo 14.']),
    ],
    9: [
        opc('En la mediación…', ['una tercera persona neutral ayuda a llegar a un acuerdo', 'un adulto castiga al culpable', 'gana el más fuerte'], 0, ['Neutral.'], ['Una tercera persona neutral facilita el acuerdo.']),
        vf('Rasgos del acoso escolar:', [('se repite en el tiempo', True), ('desequilibrio de poder', True), ('intención de dañar', True), ('una discusión puntual entre iguales', False)], ['Un conflicto puntual no es acoso.'], ['Repetición, desequilibrio e intención.']),
        vf('Un testigo activo…', [('no se ríe', True), ('apoya a la víctima', True), ('avisa a un adulto', True), ('graba y comparte', False)], ['Compartir es participar.'], ['No reír, apoyar y avisar.']),
    ],
    10: [
        rel('¿Igualdad o equidad?', [('dar a todos la misma ayuda', 'igualdad'), ('dar más apoyo a quien más lo necesita', 'equidad')], ['Las cajas para ver el partido.'], ['Igualdad: lo mismo; equidad: según necesidad.']),
        rel('¿Impuesto directo o indirecto?', [('IRPF', 'directo'), ('IVA', 'indirecto')], ['El IVA lo pagas al comprar.'], ['IRPF directo, IVA indirecto.']),
        vf('Pilares del Estado del bienestar:', [('educación pública', True), ('sanidad pública', True), ('pensiones', True), ('videojuegos gratis', False)], ['Servicios públicos.'], ['Educación, sanidad, pensiones y servicios sociales.']),
    ],
    11: [
        rel('¿Mitigación o adaptación?', [('instalar placas solares', 'mitigación'), ('plantar árboles para dar sombra en las calles', 'adaptación'), ('usar el transporte público', 'mitigación'), ('preparar planes ante DANA', 'adaptación')], ['Mitigar: reducir emisiones.'], ['Placas y transporte: mitigación; sombra y planes DANA: adaptación.']),
        opc('La Ley 19/2022 reconoció al Mar Menor como…', ['sujeto de derechos', 'parque nacional', 'puerto comercial'], 0, ['Pionero en Europa.'], ['Sujeto de derechos.']),
        opc('La ética de la responsabilidad pide actuar pensando en…', ['las generaciones futuras', 'solo en hoy', 'solo en mí'], 0, ['Hans Jonas.'], ['Las generaciones futuras.']),
    ],
    12: [
        orden('Ordena las «R» de más a menos prioritaria.', ['Reducir', 'Reutilizar', 'Reparar', 'Reciclar'], ['Lo mejor es no generar residuo.'], ['Reducir → reutilizar → reparar → reciclar.']),
        num('¿En qué año aprobó la ONU la Agenda 2030?', 2015, ['15 años antes de 2030.'], ['2015.']),
        opc('La ley española considera a los animales…', ['seres sintientes', 'cosas', 'personas'], 0, ['Sienten.'], ['Seres sintientes.']),
    ],
}
