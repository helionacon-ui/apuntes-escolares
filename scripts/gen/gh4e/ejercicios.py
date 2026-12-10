from ej import *

E = {
    1: [
        rel('Une cada ilustrado con su idea.', [('Montesquieu', 'división de poderes'), ('Rousseau', 'soberanía nacional y contrato social'), ('Voltaire', 'tolerancia religiosa')], ['Montesquieu escribió El espíritu de las leyes.'], ['Montesquieu: división de poderes.', 'Rousseau: soberanía nacional.', 'Voltaire: tolerancia.']),
        vf('En la sociedad estamental…', [('La nobleza y el clero eran privilegiados.', True), ('El tercer estado no pagaba impuestos.', False), ('Se nacía en un estamento.', True)], ['Los privilegiados no pagaban.'], ['Nobleza y clero: privilegios.', 'El tercer estado pagaba casi todo.']),
        opc('«Todo para el pueblo, pero sin el pueblo» resume…', ['el despotismo ilustrado', 'la democracia', 'el feudalismo'], 0, ['Reyes reformistas absolutos.'], ['Despotismo ilustrado (Carlos III en España).']),
    ],
    2: [
        orden('Ordena estos hechos.', ['Independencia de EE. UU.', 'Toma de la Bastilla', 'El Terror', 'Napoleón emperador'], ['1776, 1789, 1793, 1804.'], ['1776 → 1789 → 1793-94 → 1804.']),
        num('¿Año de la toma de la Bastilla?', 1789, ['Finales del siglo XVIII.'], ['14 de julio de 1789.']),
        vf('Principios del liberalismo…', [('soberanía nacional', True), ('división de poderes', True), ('derechos individuales', True), ('privilegios de la nobleza', False)], ['Contra el Antiguo Régimen.'], ['Soberanía nacional, división de poderes, derechos y constitución.']),
    ],
    3: [
        orden('Ordena.', ['Guerra de la Independencia', 'Constitución de Cádiz', 'Muerte de Fernando VII y guerras carlistas', 'Sexenio Democrático'], ['1808, 1812, 1833, 1868.'], ['1808 → 1812 → 1833 → 1868-1874.']),
        opc('La primera constitución española (1812) se llama popularmente…', ['La Pepa', 'La Isabelina', 'La Gloriosa'], 0, ['Se aprobó el día de San José.'], ['La Pepa (19 de marzo).']),
        opc('En 1873, durante la I República, en Cartagena se proclamó…', ['el Cantón de Cartagena', 'la capital de España', 'un reino independiente'], 0, ['Movimiento cantonal.'], ['El Cantón de Cartagena.']),
    ],
    4: [
        opc('¿Dónde empezó la Revolución industrial?', ['Gran Bretaña', 'España', 'Rusia'], 0, ['Hacia 1760.'], ['Gran Bretaña.']),
        rel('Une cada corriente obrera.', [('ludismo', 'destruir máquinas'), ('marxismo', 'lucha de clases y partido obrero'), ('anarquismo', 'eliminar el Estado')], ['Los ludistas rompían telares.'], ['Ludismo: máquinas.', 'Marxismo: partido y lucha de clases.', 'Anarquismo: sin Estado.']),
        rel('Une cada región con su industria en el XIX.', [('Cataluña', 'textil'), ('País Vasco', 'siderurgia'), ('La Unión', 'minería')], ['La Unión: plomo y plata.'], ['Cataluña: textil.', 'País Vasco: siderurgia.', 'La Unión: minería.']),
    ],
    5: [
        opc('La Conferencia de Berlín (1884-1885) sirvió para…', ['repartir África', 'acabar la I Guerra Mundial', 'crear la ONU'], 0, ['Potencias europeas.'], ['Repartir África entre las potencias.']),
        vf('España perdió en 1898…', [('Cuba', True), ('Puerto Rico', True), ('Filipinas', True), ('Canarias', False)], ['El «Desastre del 98».'], ['Cuba, Puerto Rico y Filipinas.']),
        rel('Une cada causa del imperialismo.', [('materias primas y mercados', 'económica'), ('exceso de población', 'demográfica'), ('creerse superiores', 'ideológica')], ['Racismo y «misión civilizadora».'], ['Económica, demográfica e ideológica.']),
    ],
    6: [
        opc('El «turno pacífico» de la Restauración alternaba en el gobierno a…', ['conservadores y liberales', 'republicanos y carlistas', 'socialistas y anarquistas'], 0, ['Cánovas y Sagasta.'], ['Conservadores (Cánovas) y liberales (Sagasta).']),
        orden('Ordena las crisis.', ['Desastre del 98', 'Semana Trágica', 'Crisis de 1917', 'Desastre de Annual'], ['1898, 1909, 1917, 1921.'], ['1898 → 1909 → 1917 → 1921.']),
        opc('El caciquismo era…', ['el control de los votos por personas influyentes', 'un partido', 'un impuesto'], 0, ['Fraude electoral.'], ['Control y fraude del voto.']),
    ],
    7: [
        opc('Detonante de la I Guerra Mundial:', ['atentado de Sarajevo (1914)', 'invasión de Polonia', 'crac de 1929'], 0, ['Asesinato del archiduque.'], ['Sarajevo, 28 de junio de 1914.']),
        vf('1917 fue clave porque…', [('EE. UU. entró en la guerra', True), ('Rusia salió tras la revolución', True), ('terminó la guerra', False)], ['El armisticio fue en 1918.'], ['Entra EE. UU., sale Rusia; la guerra acaba en 1918.']),
        opc('El Tratado de Versalles (1919) culpó de la guerra a…', ['Alemania', 'Francia', 'EE. UU.'], 0, ['Duras reparaciones.'], ['Alemania.']),
    ],
    8: [
        opc('El crac de la bolsa de Nueva York fue en…', ['1929', '1919', '1939'], 0, ['Jueves negro.'], ['24 de octubre de 1929.']),
        rel('Une cada totalitarismo con su líder.', [('fascismo', 'Mussolini'), ('nazismo', 'Hitler'), ('estalinismo', 'Stalin')], ['Italia, Alemania, URSS.'], ['Fascismo: Mussolini.', 'Nazismo: Hitler.', 'Estalinismo: Stalin.']),
        opc('El New Deal de Roosevelt fue…', ['un plan de intervención del Estado contra la crisis', 'una alianza militar', 'un partido fascista'], 0, ['Obras públicas y ayudas.'], ['Intervención estatal frente a la Gran Depresión.']),
    ],
    9: [
        num('¿En qué año se proclamó la Segunda República?', 1931, ['14 de abril.'], ['1931.']),
        vf('La Constitución de 1931…', [('reconoció el voto femenino', True), ('estableció un Estado laico', True), ('restauró la monarquía absoluta', False)], ['Muy avanzada para su época.'], ['Voto femenino, laicidad y autonomías.']),
        orden('Ordena las etapas.', ['Bienio reformista', 'Bienio radical-cedista', 'Frente Popular', 'Guerra Civil'], ['1931, 1933, 1936, 1936-1939.'], ['Reformista → radical-cedista → Frente Popular → Guerra.']),
    ],
    10: [
        opc('La II Guerra Mundial empezó con…', ['la invasión alemana de Polonia (1939)', 'Pearl Harbor', 'el atentado de Sarajevo'], 0, ['1 de septiembre de 1939.'], ['Invasión de Polonia.']),
        opc('El Holocausto fue…', ['el genocidio planificado de unos 6 millones de judíos y otros grupos', 'una batalla', 'un tratado de paz'], 0, ['Exterminio nazi.'], ['Genocidio planificado.']),
        rel('Une cada batalla o hecho con su consecuencia.', [('Stalingrado', 'comienzo del retroceso alemán en el este'), ('Normandía', 'desembarco aliado en Francia'), ('1945', 'creación de la ONU')], ['El Día D fue en 1944.'], ['Stalingrado: retroceso.', 'Normandía: desembarco.', '1945: ONU.']),
    ],
    11: [
        rel('Une cada crisis de la Guerra Fría.', [('1961', 'construcción del muro de Berlín'), ('1962', 'crisis de los misiles de Cuba'), ('1989', 'caída del muro de Berlín')], ['El muro duró 28 años.'], ['1961: muro.', '1962: Cuba.', '1989: cae el muro.']),
        rel('Une cada etapa del franquismo.', [('años 40', 'autarquía y represión'), ('años 60', 'desarrollismo y turismo')], ['Tras los Planes de Estabilización (1959).'], ['40: autarquía.', '60: desarrollismo.']),
        opc('La India logró la independencia en…', ['1947', '1898', '1975'], 0, ['Gandhi.'], ['1947.']),
    ],
    12: [
        orden('Ordena la Transición.', ['Muerte de Franco', 'Primeras elecciones democráticas', 'Constitución', 'Estatuto de Autonomía de Murcia', 'Entrada en la CEE'], ['1975, 1977, 1978, 1982, 1986.'], ['1975 → 1977 → 1978 → 1982 → 1986.']),
        opc('La Asamblea Regional de Murcia tiene su sede en…', ['Cartagena', 'Murcia', 'Lorca'], 0, ['Ciudad portuaria.'], ['Cartagena.']),
        num('¿En qué año entró España en la CEE?', 1986, ['Mediados de los 80.'], ['1 de enero de 1986.']),
    ],
}
