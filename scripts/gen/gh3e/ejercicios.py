from ej import *

E = {
    1: [
        num('Un país tiene un crecimiento natural de 20 000 personas y un saldo migratorio de −5 000. ¿Crecimiento real?', 15000, ['Real = natural + migratorio.'], ['20 000 − 5 000 = 15 000.']),
        num('Tasa de natalidad: 9 000 nacimientos en una población de 1 000 000 (en ‰).', 9, ['Nacimientos / población · 1000.'], ['9 000 / 1 000 000 · 1 000 = 9 ‰.'], u='‰'),
        rel('Une cada pirámide con su población.', [('progresiva', 'joven, base ancha'), ('regresiva', 'envejecida, base estrecha'), ('estancada', 'natalidad y mortalidad bajas y estables')], ['España tiene una pirámide regresiva.'], ['Progresiva joven, regresiva envejecida, estancada estable.']),
    ],
    2: [
        rel('Clasifica cada migración.', [('de un pueblo de Murcia a Madrid', 'interior'), ('de Marruecos a España', 'exterior'), ('huir de una guerra', 'forzosa'), ('ir a la vendimia a Francia unos meses', 'temporal')], ['Interior: dentro del mismo país.'], ['Interior, exterior, forzosa y temporal.']),
        opc('Un refugiado es…', ['una persona que huye de guerras o persecución', 'un turista', 'un trabajador de temporada'], 0, ['Protección internacional.'], ['Huye de guerra o persecución.']),
        num('Aproximadamente, ¿qué porcentaje de residentes extranjeros hay en la Región de Murcia?', 15, ['En torno a…'], ['Alrededor del 15 %.'], tol=3, u='%'),
    ],
    3: [
        rel('Une cada parte de la ciudad.', [('casco antiguo', 'calles estrechas e irregulares'), ('ensanche', 'plano en cuadrícula del siglo XIX'), ('periferia', 'barrios, polígonos y zonas residenciales en el borde')], ['El ensanche de Barcelona es un ejemplo.'], ['Casco antiguo, ensanche y periferia.']),
        num('¿Cuántos millones de habitantes debe superar una megaciudad?', 10, ['Tokio o Delhi.'], ['Más de 10 millones.'], u='millones'),
        vf('Medidas de ciudad sostenible:', [('transporte público y bici', True), ('zonas verdes', True), ('más coches en el centro', False), ('energía limpia', True)], ['Menos contaminación.'], ['Transporte público, bici, zonas verdes, energía limpia.']),
    ],
    4: [
        rel('Clasifica en su sector.', [('agricultor', 'primario'), ('fábrica de conservas', 'secundario'), ('hotel', 'terciario'), ('investigación en IA', 'cuaternario')], ['Primario: recursos naturales.'], ['Primario, secundario, terciario y cuaternario.']),
        rel('Une cada agente económico con su papel.', [('familias', 'consumen y aportan trabajo'), ('empresas', 'producen bienes y servicios'), ('Estado', 'regula y presta servicios públicos')], ['Tres agentes.'], ['Familias, empresas y Estado.']),
        opc('Un sistema donde conviven mercado e intervención del Estado es…', ['economía mixta', 'economía planificada', 'trueque'], 0, ['El de España.'], ['Economía mixta.']),
    ],
    5: [
        rel('¿Renovable o no renovable?', [('solar', 'renovable'), ('petróleo', 'no renovable'), ('eólica', 'renovable'), ('uranio', 'no renovable')], ['Renovable: no se agota.'], ['Solar y eólica renovables; petróleo y uranio no.']),
        vf('Fuentes de agua del regadío murciano:', [('trasvase Tajo-Segura', True), ('acuíferos', True), ('desaladoras', True), ('glaciares', False)], ['No hay glaciares en Murcia.'], ['Trasvase, acuíferos y desaladoras.']),
        opc('La principal causa de la degradación del Mar Menor es…', ['el exceso de nitratos de la agricultura intensiva', 'la pesca deportiva', 'el frío'], 0, ['Eutrofización.'], ['Los nitratos (y otros vertidos).']),
    ],
    6: [
        num('¿Cuántos ODS (Objetivos de Desarrollo Sostenible) fijó la ONU para 2030?', 17, ['Menos de 20.'], ['17.']),
        vf('El IDH mide…', [('salud (esperanza de vida)', True), ('educación', True), ('renta', True), ('número de coches', False)], ['Tres dimensiones.'], ['Salud, educación y renta.']),
        opc('La globalización es…', ['la interconexión mundial de economías, información y culturas', 'el cierre de fronteras', 'el turismo de playa'], 0, ['Comercio, finanzas, internet.'], ['Interconexión mundial.']),
    ],
    7: [
        num('¿Hacia qué año inventó Gutenberg la imprenta de tipos móviles?', 1450, ['Mediados del siglo XV.'], ['Hacia 1450.'], tol=10),
        rel('¿Quattrocento o Cinquecento?', [('Brunelleschi', 'Quattrocento (Florencia)'), ('Botticelli', 'Quattrocento (Florencia)'), ('Miguel Ángel', 'Cinquecento (Roma)'), ('Rafael', 'Cinquecento (Roma)')], ['Quattrocento = siglo XV.'], ['Brunelleschi y Botticelli: XV; Miguel Ángel y Rafael: XVI.']),
        opc('El Humanismo pone en el centro…', ['al ser humano (antropocentrismo)', 'a Dios (teocentrismo)', 'al rey'], 0, ['Estudio de los clásicos.'], ['Al ser humano.']),
    ],
    8: [
        orden('Ordena cronológicamente.', ['Llegada de Colón a América (1492)', 'Tratado de Tordesillas (1494)', 'Conquista de México (1521)'], ['Tordesillas reparte el mundo.'], ['1492 → 1494 → 1521.']),
        rel('Une cada cultura con su zona.', [('aztecas (mexicas)', 'centro de México'), ('mayas', 'Yucatán y Centroamérica'), ('incas', 'Andes (Perú)')], ['Cuzco era la capital inca.'], ['Aztecas, mayas e incas.']),
        opc('La Casa de Contratación, que controlaba el comercio con América, estaba en…', ['Sevilla', 'Madrid', 'Cartagena'], 0, ['Puerto fluvial del Guadalquivir.'], ['Sevilla.']),
    ],
    9: [
        rel('Une cada reforma con su idea.', [('Lutero', 'salvación por la fe'), ('Calvino', 'predestinación'), ('Enrique VIII', 'Iglesia anglicana')], ['Calvino en Ginebra.'], ['Lutero, Calvino y Enrique VIII.']),
        num('¿En qué año publicó Lutero sus 95 tesis?', 1517, ['Principios del siglo XVI.'], ['1517.']),
        opc('La respuesta católica a la Reforma se organizó en…', ['el Concilio de Trento', 'la Dieta de Worms', 'la paz de Westfalia'], 0, ['1545-1563.'], ['Concilio de Trento (Contrarreforma).']),
    ],
    10: [
        orden('Ordena.', ['Matrimonio de los Reyes Católicos (1469)', 'Toma de Granada (1492)', 'Carlos I rey (1516)', 'Batalla de Lepanto (1571)'], ['Lepanto, con Felipe II.'], ['1469 → 1492 → 1516 → 1571.']),
        rel('¿Carlos I o Felipe II?', [('Imperio alemán', 'Carlos I'), ('Madrid capital', 'Felipe II'), ('unión con Portugal (1580)', 'Felipe II'), ('Armada Invencible', 'Felipe II')], ['Carlos I fue emperador.'], ['Imperio: Carlos I; lo demás: Felipe II.']),
        opc('El gobierno «polisinodial» se basaba en…', ['consejos', 'parlamentos elegidos', 'un solo ministro'], 0, ['Sínodo = consejo.'], ['Consejos.']),
    ],
    11: [
        opc('«El Estado soy yo» se atribuye a…', ['Luis XIV', 'Felipe IV', 'Carlos II'], 0, ['El Rey Sol.'], ['Luis XIV (absolutismo).']),
        rel('Une cada valido con su rey.', [('duque de Lerma', 'Felipe III'), ('conde-duque de Olivares', 'Felipe IV')], ['Olivares, el de Velázquez.'], ['Lerma-Felipe III; Olivares-Felipe IV.']),
        vf('¿Personaje de la revolución científica?', [('Galileo', True), ('Kepler', True), ('Newton', True), ('Carlomagno', False)], ['Siglos XVI-XVII.'], ['Galileo, Kepler y Newton.']),
    ],
    12: [
        rel('Une cada artista murciano o vinculado a Murcia con su obra.', [('Francisco Salzillo', 'escultura religiosa (pasos de Semana Santa)'), ('Jaime Bort', 'fachada barroca de la catedral de Murcia')], ['Salzillo, imaginero.'], ['Salzillo y Bort.']),
        rel('¿Renacimiento o Barroco?', [('equilibrio y serenidad', 'Renacimiento'), ('movimiento y contrastes de luz', 'Barroco'), ('Velázquez', 'Barroco'), ('Leonardo', 'Renacimiento')], ['Barroco: emoción.'], ['Equilibrio y Leonardo: Renacimiento; movimiento y Velázquez: Barroco.']),
        opc('En el siglo XVIII, Cartagena fue…', ['capital del Departamento Marítimo con su Arsenal', 'capital de España', 'una colonia inglesa'], 0, ['Marina.'], ['Capital del Departamento Marítimo del Mediterráneo.']),
    ],
}
