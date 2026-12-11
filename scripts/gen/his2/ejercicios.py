from ej import *

E = {
    1: [
        orden('Ordena cronológicamente.', ['Atapuerca (Paleolítico)', 'El Argar (Edad del Bronce)', 'Fundación de Qart Hadasht (h. 227 a. C.)', 'Conversión de Recaredo (589)'], ['Del más antiguo al más reciente.'], ['Atapuerca → El Argar → Qart Hadasht → Recaredo.']),
        rel('Une cada rey visigodo con su obra.', [('Leovigildo', 'unificación territorial'), ('Recaredo', 'conversión al catolicismo (589)')], ['III Concilio de Toledo.'], ['Leovigildo territorio; Recaredo religión.']),
        vf('Elementos de la romanización:', [('latín', True), ('calzadas', True), ('derecho romano', True), ('el islam', False)], ['El islam llega en 711.'], ['Latín, ciudades, calzadas, derecho y cristianismo.']),
    ],
    2: [
        orden('Ordena las etapas de al-Ándalus.', ['Emirato dependiente (711)', 'Emirato independiente (756)', 'Califato de Córdoba (929)', 'Reino nazarí de Granada (1238-1492)'], ['Abderramán III proclama el califato.'], ['711 → 756 → 929 → nazarí.']),
        num('Año del Tratado de Alcaraz (protectorado castellano sobre Murcia).', 1243, ['Siglo XIII.'], ['1243.']),
        rel('¿Corona de Aragón o de Castilla?', [('pactismo con las Cortes', 'Aragón'), ('monarquía más autoritaria', 'Castilla')], ['Pactismo: el rey pacta.'], ['Aragón pactista; Castilla más autoritaria.']),
    ],
    3: [
        vf('Hechos de 1492:', [('conquista de Granada', True), ('expulsión de los judíos', True), ('llegada de Colón a América', True), ('batalla de Lepanto', False)], ['Lepanto es de 1571.'], ['Granada, expulsión de los judíos y Colón.']),
        opc('El matrimonio de los Reyes Católicos supuso…', ['una unión dinástica: cada reino conservó sus leyes', 'la unificación legal de España', 'la anexión de Portugal'], 0, ['No hubo unificación.'], ['Unión dinástica.']),
        orden('Ordena.', ['Comunidades de Castilla (1520-1521)', 'Lepanto (1571)', 'Unión con Portugal (1580)', 'Crisis de 1640'], ['Carlos I y Felipe II, luego los Austrias menores.'], ['1520 → 1571 → 1580 → 1640.']),
    ],
    4: [
        num('Año de la Paz de Utrecht.', 1713, ['Fin de la guerra de Sucesión en Europa.'], ['1713.']),
        opc('Los decretos de Nueva Planta suprimieron…', ['las instituciones propias de la Corona de Aragón', 'los fueros de Navarra', 'la Inquisición'], 0, ['Navarra y el País Vasco conservaron fueros.'], ['Las instituciones de la Corona de Aragón.']),
        opc('El conde de Floridablanca, ministro de Carlos III, era…', ['murciano', 'aragonés', 'francés'], 0, ['José Moñino.'], ['Murciano.']),
    ],
    5: [
        orden('Ordena los hechos.', ['Motín de Aranjuez (1808)', 'Batalla de Bailén (1808)', 'Constitución de Cádiz (1812)', 'Pragmática Sanción (1830)'], ['Aranjuez, antes que Bailén.'], ['Aranjuez → Bailén → Cádiz → Pragmática.']),
        vf('Principios de la Constitución de 1812:', [('soberanía nacional', True), ('división de poderes', True), ('libertad de cultos', False), ('sufragio universal masculino indirecto', True)], ['Confesional católica.'], ['Soberanía nacional, división de poderes, sufragio indirecto; no libertad de cultos.']),
        opc('La Pragmática Sanción (1830) está en el origen de…', ['el carlismo', 'la Gloriosa', 'el turnismo'], 0, ['Isabel frente a Carlos María Isidro.'], ['El carlismo.']),
    ],
    6: [
        rel('Une cada desamortización.', [('Mendizábal (1836)', 'bienes del clero'), ('Madoz (1855)', 'también bienes municipales')], ['Madoz es la general.'], ['Mendizábal clero; Madoz también municipales.']),
        rel('Une cada constitución.', [('1837', 'progresista'), ('1845', 'moderada, sufragio censitario muy restringido'), ('1869', 'sufragio universal masculino y libertad de cultos')], ['1869: tras la Gloriosa.'], ['1837, 1845 y 1869.']),
        opc('El cantón más duradero de la I República fue el de…', ['Cartagena', 'Sevilla', 'Valencia'], 0, ['Resistió hasta 1874.'], ['Cartagena.']),
    ],
    7: [
        num('Año de la Constitución de la Restauración.', 1876, ['Cánovas.'], ['1876.']),
        rel('Une cada término.', [('turno pacífico', 'alternancia pactada de conservadores y liberales'), ('encasillado', 'reparto previo de escaños'), ('pucherazo', 'manipulación del recuento de votos')], ['Caciquismo.'], ['Turno, encasillado y pucherazo.']),
        orden('Ordena.', ['Desastre del 98', 'Semana Trágica (1909)', 'Annual (1921)', 'Dictadura de Primo de Rivera (1923)'], ['Annual precipita el golpe.'], ['1898 → 1909 → 1921 → 1923.']),
    ],
    8: [
        rel('Une cada región con su industria del XIX.', [('Cataluña', 'textil'), ('País Vasco', 'siderurgia'), ('Asturias', 'carbón'), ('Sierra de Cartagena-La Unión', 'minería de plomo y cinc')], ['Altos hornos vascos.'], ['Textil, siderurgia, carbón y minería.']),
        num('Año de la primera línea de ferrocarril peninsular (Barcelona-Mataró).', 1848, ['Mediados del XIX.'], ['1848.']),
        rel('Une cada organización obrera.', [('PSOE (1879)', 'socialismo'), ('UGT (1888)', 'socialismo'), ('CNT (1910)', 'anarquismo')], ['La CNT es anarcosindicalista.'], ['PSOE y UGT socialistas; CNT anarquista.']),
    ],
    9: [
        num('Día de abril de 1931 en que se proclamó la II República.', 14, ['Tras las municipales del 12.'], ['14 de abril.']),
        vf('Constitución de 1931:', [('voto femenino', True), ('Estado laico', True), ('autonomías regionales', True), ('monarquía parlamentaria', False)], ['República.'], ['Voto femenino, laicidad, autonomías.']),
        orden('Ordena las etapas.', ['Bienio reformista (Azaña)', 'Bienio radical-cedista', 'Frente Popular (1936)'], ['La CEDA gana en 1933.'], ['Reformista → radical-cedista → Frente Popular.']),
    ],
    10: [
        rel('Ayuda exterior en la Guerra Civil.', [('Alemania e Italia', 'sublevados'), ('URSS', 'República'), ('Brigadas Internacionales', 'República')], ['Comité de No Intervención.'], ['Alemania e Italia con Franco; URSS y Brigadas con la República.']),
        orden('Ordena las fases.', ['Avance hacia Madrid', 'Campaña del Norte (Guernica)', 'Batalla del Ebro', 'Caída de Cataluña y fin'], ['El Ebro es de 1938.'], ['Madrid → Norte → Ebro → Cataluña.']),
        opc('Durante la guerra, Cartagena fue…', ['base de la flota republicana hasta el final', 'tomada en 1936 por los sublevados', 'neutral'], 0, ['Murcia, republicana.'], ['Base republicana.']),
    ],
    11: [
        orden('Ordena las etapas de la política exterior franquista.', ['Aislamiento (1946)', 'Concordato y acuerdos con EE. UU. (1953)', 'Ingreso en la ONU (1955)'], ['Guerra Fría.'], ['1946 → 1953 → 1955.']),
        num('Año del Plan de Estabilización.', 1959, ['Fin de la autarquía.'], ['1959.']),
        vf('Pilares del franquismo:', [('ejército', True), ('Iglesia', True), ('partido único', True), ('elecciones libres', False)], ['Nacionalcatolicismo.'], ['Ejército, Iglesia y Movimiento.']),
    ],
    12: [
        orden('Ordena la Transición.', ['Juan Carlos I rey (1975)', 'Ley para la Reforma Política (1976)', 'Primeras elecciones (15-J 1977)', 'Constitución (1978)'], ['El referéndum de la Constitución es en diciembre.'], ['1975 → 1976 → 1977 → 1978.']),
        num('Año del intento de golpe del 23-F.', 1981, ['Pocos años tras la Constitución.'], ['1981.']),
        num('Año de entrada en la CEE.', 1986, ['1 de enero.'], ['1986.']),
    ],
}
